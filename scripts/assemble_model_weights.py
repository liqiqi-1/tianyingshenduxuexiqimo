from __future__ import annotations

from pathlib import Path

MODEL_DIR = Path(__file__).resolve().parents[1] / "models" / "funasr_nano_asr"
CHECKPOINTS = {
    "model.pt": {
        "parts": ["model.pt.lfs-001", "model.pt.lfs-002"],
        "size": 2_443_265_274,
    },
    "model.pt.before_fleurs_asr": {
        "parts": [
            "model.pt.before_fleurs_asr.lfs-001",
            "model.pt.before_fleurs_asr.lfs-002",
        ],
        "size": 2_141_394_461,
    },
}


def main() -> None:
    for output_name, checkpoint in CHECKPOINTS.items():
        output_path = MODEL_DIR / output_name
        if output_path.exists():
            raise FileExistsError(f"Refusing to overwrite an existing checkpoint: {output_path}")

        part_paths = [MODEL_DIR / name for name in checkpoint["parts"]]
        missing_parts = [path for path in part_paths if not path.is_file()]
        if missing_parts:
            missing = ", ".join(str(path) for path in missing_parts)
            raise FileNotFoundError(f"Checkpoint parts are missing: {missing}")

    temporary_outputs = []
    for output_name, checkpoint in CHECKPOINTS.items():
        output_path = MODEL_DIR / output_name
        temporary_path = output_path.with_name(output_path.name + ".assembling")
        with temporary_path.open("wb") as destination:
            for part_name in checkpoint["parts"]:
                with (MODEL_DIR / part_name).open("rb") as source:
                    while block := source.read(8 * 1024 * 1024):
                        destination.write(block)
        if temporary_path.stat().st_size != checkpoint["size"]:
            temporary_path.unlink(missing_ok=True)
            raise ValueError(f"Unexpected assembled size for {output_name}")
        temporary_outputs.append((temporary_path, output_path, checkpoint["parts"]))

    for temporary_path, output_path, part_names in temporary_outputs:
        temporary_path.replace(output_path)
        print(f"Assembled {output_path.name} ({output_path.stat().st_size:,} bytes)")

    for _, _, part_names in temporary_outputs:
        for part_name in part_names:
            (MODEL_DIR / part_name).unlink()


if __name__ == "__main__":
    main()