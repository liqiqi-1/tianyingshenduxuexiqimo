"""Evaluate FunASR Nano against the official FLEURS test transcripts."""

from __future__ import annotations

import argparse
import json
import random
import sys
import time
import unicodedata
from collections import defaultdict
from pathlib import Path

import numpy as np
import soundfile as sf
import torch


PROJECT_ROOT = Path(__file__).resolve().parents[1]
FUNASR_SOURCE = PROJECT_ROOT / "FunASR-main"
MODEL_DIR = PROJECT_ROOT / "models" / "funasr_nano_asr"
DATA_PATH = PROJECT_ROOT / "data" / "funasr_asr" / "references_test.tsv"
OUTPUT_PATH = PROJECT_ROOT / "outputs" / "funasr_nano_fleurs" / "fleurs_eval_results.json"
LANGUAGE_NAMES = {
    "cmn": "中文",
    "deu": "德语",
    "eng": "英语",
    "fin": "芬兰语",
    "fra": "法语",
    "ita": "意大利语",
    "nld": "荷兰语",
    "pol": "波兰语",
    "por": "葡萄牙语",
    "rus": "俄语",
    "spa": "西班牙语",
    "swe": "瑞典语",
}


def edit_distance(reference: list[str], hypothesis: list[str]) -> int:
    previous = list(range(len(hypothesis) + 1))
    for index, reference_token in enumerate(reference, start=1):
        current = [index]
        for hypothesis_index, hypothesis_token in enumerate(hypothesis, start=1):
            current.append(
                min(
                    previous[hypothesis_index] + 1,
                    current[hypothesis_index - 1] + 1,
                    previous[hypothesis_index - 1] + (reference_token != hypothesis_token),
                )
            )
        previous = current
    return previous[-1]


def metric_tokens(text: str, language: str) -> list[str]:
    normalized_characters = []
    for character in text.casefold():
        category = unicodedata.category(character)
        if category[0] in {"L", "M", "N"}:
            normalized_characters.append(character)
        elif character.isspace() or category[0] in {"P", "S"}:
            normalized_characters.append(" ")
    normalized = " ".join("".join(normalized_characters).split())
    if language == "cmn":
        return [character for character in normalized if not character.isspace()]
    return normalized.split()


def select_rows(rows: list[dict[str, str]], limit: int, seed: int) -> list[dict[str, str]]:
    by_language: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_language[row["language"]].append(row)
    if limit <= 0:
        return rows

    generator = random.Random(seed)
    selected = []
    for language in LANGUAGE_NAMES:
        language_rows = by_language[language]
        selected.extend(generator.sample(language_rows, min(limit, len(language_rows))))
    return selected


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-samples-per-language",
        type=int,
        default=0,
        help="Use a random sample per language for a faster check. Zero evaluates the full test set.",
    )
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.max_samples_per_language < 0:
        raise SystemExit("--max-samples-per-language cannot be negative")
    if not DATA_PATH.is_file():
        raise SystemExit(
            f"Official FLEURS test references are missing: {DATA_PATH}. "
            "Run scripts/download_fleurs.py and scripts/prepare_asr_data.py first."
        )

    sys.path.insert(0, str(FUNASR_SOURCE))
    from funasr import AutoModel

    import csv

    with DATA_PATH.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    if not rows:
        raise SystemExit("The official FLEURS test manifest has no rows.")
    rows = select_rows(rows, args.max_samples_per_language, args.seed)

    model = AutoModel(
        model=str(MODEL_DIR),
        device="cuda:0" if torch.cuda.is_available() else "cpu",
        trust_remote_code=False,
        disable_update=True,
        disable_pbar=True,
        ncpu=4,
        llm_conf={"init_param_path": str(PROJECT_ROOT / "assets" / "qwen3-0.6b")},
        tokenizer_conf={"init_param_path": str(PROJECT_ROOT / "assets" / "qwen3-0.6b")},
        ctc_decoder=None,
        ctc_weight=0.0,
    )

    metrics: dict[str, dict[str, float | int]] = {}
    details = []
    for language in LANGUAGE_NAMES:
        selected = [row for row in rows if row["language"] == language]
        distance = 0
        reference_units = 0
        started = time.perf_counter()
        for index, row in enumerate(selected, start=1):
            audio_path = Path(row["audio_path"])
            audio, sample_rate = sf.read(str(audio_path), dtype="float32", always_2d=False)
            audio = np.asarray(audio, dtype=np.float32)
            if audio.ndim == 2:
                audio = audio.mean(axis=1)
            if sample_rate != 16_000 or audio.ndim != 1 or audio.size == 0:
                raise ValueError(f"Expected non-empty mono 16 kHz audio: {audio_path}")
            result = model.generate(
                input=[str(audio_path)],
                batch_size=1,
                language=LANGUAGE_NAMES[language],
                itn=False,
            )
            hypothesis = result[0].get("text", "") if result else ""
            reference = metric_tokens(row["normalized_transcription"], language)
            prediction = metric_tokens(hypothesis, language)
            edits = edit_distance(reference, prediction)
            distance += edits
            reference_units += len(reference)
            details.append(
                {
                    "language": language,
                    "sample_id": row["sample_id"],
                    "audio_path": row["audio_path"],
                    "reference": row["transcription"],
                    "hypothesis": hypothesis,
                    "edits": edits,
                    "reference_units": len(reference),
                }
            )
            if index % 50 == 0:
                print(f"{language}: evaluated {index}/{len(selected)}", flush=True)

        metric_name = "cer" if language == "cmn" else "wer"
        metrics[language] = {
            "utterances": len(selected),
            metric_name: distance / reference_units if reference_units else 0.0,
            "seconds": round(time.perf_counter() - started, 3),
        }
        print(f"{language}: {metrics[language]}", flush=True)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(
            {
                "source_dataset": "google/fleurs",
                "source_revision": "70bb2e84b976b7e960aa89f1c648e09c59f894dd",
                "reference_field": "official normalized FLEURS transcription",
                "metric_note": "CER for Mandarin and WER for the other 11 languages, after punctuation normalization.",
                "max_samples_per_language": args.max_samples_per_language,
                "seed": args.seed,
                "macro_language_error_rate": sum(
                    float(value.get("cer", value.get("wer", 0.0))) for value in metrics.values()
                )
                / len(metrics),
                "languages": metrics,
                "details": details,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Saved official-reference evaluation to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
