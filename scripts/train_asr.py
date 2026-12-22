"""Reduce FLEURS to a balanced subset, prepare data, and fine-tune FunASR Nano."""

from __future__ import annotations

import argparse
import json
import logging
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import mkdtemp


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
MODEL_DIR = PROJECT_ROOT / "models" / "funasr_nano_asr"
DATA_DIR = PROJECT_ROOT / "data" / "funasr_asr"
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "funasr_nano_fleurs"
DEFAULT_EPOCHS = 20


def check_cuda() -> None:
    import torch

    print(f"Python: {sys.executable} | PyTorch: {torch.__version__} | CUDA build: {torch.version.cuda}", flush=True)
    try:
        probe = torch.ones(1, device="cuda:0")
        if (probe + probe).item() != 2:
            raise RuntimeError("Unexpected result from the CUDA test operation")
        print(f"Training device: {torch.cuda.get_device_name(0)}", flush=True)
    except (RuntimeError, AssertionError) as error:
        visibility = os.environ.get("CUDA_VISIBLE_DEVICES", "<unset>")
        raise SystemExit(
            f"CUDA initialization failed in the training process (CUDA_VISIBLE_DEVICES={visibility!r}):\n"
            f"{error}"
        ) from None


def training_config(epochs: int, batch_size: int, output_dir: Path) -> dict:
    from funasr.download.download_model_from_hub import download_model

    qwen_dir = PROJECT_ROOT / "assets" / "qwen3-0.6b"
    return download_model(
        model=str(MODEL_DIR),
        device="cuda:0",
        trust_remote_code=False,
        disable_update=True,
        init_param=str(MODEL_DIR / "model.pt"),
        llm_conf={"init_param_path": str(qwen_dir), "use_lora": True, "freeze": True},
        tokenizer_conf={"init_param_path": str(qwen_dir)},
        train_data_set_list=str(DATA_DIR / "train.jsonl"),
        valid_data_set_list=str(DATA_DIR / "val.jsonl"),
        dataset_conf={"batch_size": batch_size},
        train_conf={
            "max_epoch": epochs,
            "log_interval": 50,
            "resume": False,
            "avg_keep_nbest_models_type": "loss",
            "avg_nbest_model": 1,
            "compare_initial_val_loss": True,
            "early_stopping_patience": 5,
        },
        optim_conf={"lr": 0.00002},
        scheduler_conf={"warmup_steps": 300},
        lora_only=True,
        ctc_decoder=None,
        ctc_weight=0.0,
        output_dir=str(output_dir),
    )


def train(epochs: int, batch_size: int) -> None:
    summary = json.loads((DATA_DIR / "dataset_summary.json").read_text(encoding="utf-8"))
    if summary["split_counts"] != {"train": 2880, "valid": 360, "test": 360}:
        raise SystemExit("Expected reduced FLEURS manifests with 2,880 train, 360 validation and 360 test rows.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    run_dir = Path(mkdtemp(prefix="run-", dir=OUTPUT_DIR))
    log = run_dir / "train.log"
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.StreamHandler(sys.stdout), logging.FileHandler(log, encoding="utf-8")],
        force=True,
    )
    logging.info("Training on FLEURS: 2,880 train, 360 validation, 360 test references. Log: %s", log)

    checkpoint = MODEL_DIR / "model.pt"
    backup = MODEL_DIR / "model.pt.before_fleurs_asr"
    try:
        from funasr.bin import train_ds

        if not backup.is_file():
            temporary_backup = run_dir / "model.pt.backup.tmp"
            shutil.copy2(checkpoint, temporary_backup)
            temporary_backup.replace(backup)

        config = training_config(epochs, batch_size, run_dir)
        logging.info(
            "Up to %d additional epochs, early stopping after %d epochs without lower validation loss.",
            epochs,
            config["train_conf"]["early_stopping_patience"],
        )
        improved = train_ds.main(**config)
        if improved is False:
            logging.info("Kept %s because no epoch improved the starting validation loss.", checkpoint)
            return
        averaged_checkpoint = run_dir / "model.pt.avg1"
        if not averaged_checkpoint.is_file() or not averaged_checkpoint.stat().st_size:
            raise RuntimeError(f"Training produced no averaged checkpoint in {run_dir}")
        pending_checkpoint = run_dir / "model.pt.next"
        shutil.copy2(averaged_checkpoint, pending_checkpoint)
        pending_checkpoint.replace(checkpoint)
    except Exception:
        logging.exception("Training failed. See %s", log)
        raise SystemExit(1) from None
    logging.info("Updated the project model at %s", checkpoint)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--epochs", type=int, default=DEFAULT_EPOCHS, help="Maximum number of fine-tuning epochs.")
    parser.add_argument("--batch-size", type=int, default=1500)
    parser.add_argument("--python", type=Path)
    parser.add_argument("--check-only", action="store_true", help="Verify CUDA and exit before data preparation.")
    args = parser.parse_args()
    if args.epochs < 1 or args.batch_size < 1:
        raise SystemExit("epochs and batch-size must be positive integers")

    if args.python and args.python.resolve() != Path(sys.executable).resolve():
        command = [str(args.python.resolve()), str(Path(__file__).resolve()), *sys.argv[1:]]
        raise SystemExit(subprocess.call(command, cwd=PROJECT_ROOT))

    check_cuda()
    if args.check_only:
        return

    os.chdir(PROJECT_ROOT)
    sys.path.insert(0, str(PROJECT_ROOT / "FunASR-main"))
    from prepare_asr_data import main as prepare_data
    from reduce_fleurs_dataset import main as reduce_data

    reduce_data()
    prepare_data()
    train(args.epochs, args.batch_size)


if __name__ == "__main__":
    main()
