"""Build FunASR training data from official FLEURS audio and transcripts."""

from __future__ import annotations

import csv
import json
import os
import random
from collections import Counter, defaultdict
from pathlib import Path

import soundfile as sf
from tokenizers import Tokenizer


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = PROJECT_ROOT / "data" / "fleurs_asr_official"
SOURCE_ROOT = DATA_ROOT / "source"
AUDIO_ROOT = DATA_ROOT / "audio"
OUTPUT_DIR = PROJECT_ROOT / "data" / "funasr_asr"
TOKENIZER_PATH = PROJECT_ROOT / "assets" / "qwen3-0.6b" / "tokenizer.json"
LANGUAGE_LOCALES = {
    "cmn": "cmn_hans_cn",
    "deu": "de_de",
    "eng": "en_us",
    "fin": "fi_fi",
    "fra": "fr_fr",
    "ita": "it_it",
    "nld": "nl_nl",
    "pol": "pl_pl",
    "por": "pt_br",
    "rus": "ru_ru",
    "spa": "es_419",
    "swe": "sv_se",
}
SPLIT_NAMES = {"train": "train", "dev": "valid", "test": "test"}
SPLIT_SAMPLE_COUNTS = {"train": 240, "valid": 30, "test": 30}
SAMPLE_SEED = 20261221
DATASET_REVISION = "70bb2e84b976b7e960aa89f1c648e09c59f894dd"


def read_source_rows(language: str, locale: str, source_split: str) -> list[list[str]]:
    source_path = SOURCE_ROOT / locale / f"{source_split}.tsv"
    if not source_path.is_file():
        raise FileNotFoundError(
            f"Official FLEURS metadata is missing: {source_path}. "
            "Run scripts/download_fleurs.py first."
        )

    rows = []
    with source_path.open(encoding="utf-8", newline="") as source:
        for line_number, line in enumerate(source, start=1):
            row = line.rstrip("\r\n").split("\t")
            if len(row) != 7:
                raise ValueError(
                    f"Expected seven FLEURS columns in {source_path}, "
                    f"line {line_number}, found {len(row)}"
                )
            sample_id, file_name, raw_transcription, normalized_transcription, _, sample_count, _ = row
            if not sample_id.isdigit() or Path(file_name).name != file_name:
                raise ValueError(f"Invalid FLEURS audio entry in {source_path}, line {line_number}")
            if not raw_transcription.strip() or not normalized_transcription.strip():
                raise ValueError(f"Empty FLEURS transcript in {source_path}, line {line_number}")
            try:
                sample_count_value = int(sample_count)
            except ValueError as error:
                raise ValueError(
                    f"Invalid FLEURS sample count in {source_path}, line {line_number}"
                ) from error
            if sample_count_value <= 0:
                raise ValueError(f"Non-positive FLEURS sample count in {source_path}, line {line_number}")

            split = SPLIT_NAMES[source_split]
            audio_path = (AUDIO_ROOT / language / split / file_name).resolve()

            rows.append(
                [
                    sample_id,
                    language,
                    locale,
                    split,
                    str(audio_path),
                    " ".join(raw_transcription.split()),
                    " ".join(normalized_transcription.split()),
                    str(sample_count_value),
                ]
            )
    if not rows:
        raise ValueError(f"No FLEURS records found in {source_path}")
    return rows


def select_dataset_rows() -> dict[str, list[list[str]]]:
    rows_by_language_and_split = {}
    for language, locale in LANGUAGE_LOCALES.items():
        for source_split, split in SPLIT_NAMES.items():
            rows_by_language_and_split[(language, split)] = read_source_rows(
                language,
                locale,
                source_split,
            )

    random_generator = random.Random(SAMPLE_SEED)
    selected_rows = {split: [] for split in SPLIT_SAMPLE_COUNTS}
    selected_ids_by_split = {}

    for split, sample_count in SPLIT_SAMPLE_COUNTS.items():
        language_ids = [
            {row[0] for row in rows_by_language_and_split[(language, split)]}
            for language in LANGUAGE_LOCALES
        ]
        common_ids = sorted(set.intersection(*language_ids), key=int)
        if len(common_ids) < sample_count:
            raise ValueError(
                f"Only {len(common_ids)} source sentence IDs are shared across all "
                f"12 languages in {split}, but {sample_count} are required."
            )
        selected_ids = set(random_generator.sample(common_ids, sample_count))
        selected_ids_by_split[split] = selected_ids

        for language in LANGUAGE_LOCALES:
            grouped_rows: dict[str, list[list[str]]] = defaultdict(list)
            for row in rows_by_language_and_split[(language, split)]:
                if row[0] in selected_ids:
                    grouped_rows[row[0]].append(row)
            for sample_id in sorted(selected_ids, key=int):
                matching_rows = grouped_rows.get(sample_id, [])
                if not matching_rows:
                    raise ValueError(f"Missing shared source sentence {sample_id} for {language}")
                selected_rows[split].append(min(matching_rows, key=lambda row: Path(row[4]).name))

    for left, left_ids in selected_ids_by_split.items():
        for right, right_ids in selected_ids_by_split.items():
            if left < right and left_ids & right_ids:
                raise ValueError(f"Source sentence IDs overlap between {left} and {right} splits")

    return selected_rows


def validate_selected_audio(rows: list[list[str]]) -> None:
    for sample_id, language, _, split, audio_path, _, _, sample_count in rows:
        path = Path(audio_path)
        if not path.is_file():
            raise FileNotFoundError(
                f"Missing selected FLEURS audio for {language} {split} sample {sample_id}: {path}. "
                "Run scripts/download_fleurs.py to restore the source audio."
            )
        audio_info = sf.info(str(path))
        if audio_info.samplerate != 16_000 or audio_info.channels != 1:
            raise ValueError(
                f"Expected mono 16 kHz FLEURS audio, found "
                f"{audio_info.samplerate} Hz and {audio_info.channels} channels at {path}"
            )
        if audio_info.frames != int(sample_count):
            raise ValueError(
                f"Audio length does not match official metadata for {path}: "
                f"{audio_info.frames} frames vs {sample_count}"
            )


def build_training_record(row: list[str], tokenizer: Tokenizer) -> dict[str, object]:
    _, language, _, _, audio_path, _, normalized_transcription, sample_count = row
    transcription = " ".join(normalized_transcription.split())
    if language == "cmn":
        transcription = transcription.replace(" ", "")
    speech_length = int((int(sample_count) / 16_000 * 1000 - 25) // 10 + 1)
    return {
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {
                "role": "user",
                "content": f"语音转写：<|startofspeech|>!{Path(audio_path).as_posix()}<|endofspeech|>",
            },
            {"role": "assistant", "content": transcription},
        ],
        "speech_length": speech_length,
        "text_length": len(tokenizer.encode(transcription).ids),
    }


def write_jsonl(path: Path, records: list[dict[str, object]]) -> None:
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    with temporary_path.open("w", encoding="utf-8", newline="\n") as destination:
        for record in records:
            destination.write(json.dumps(record, ensure_ascii=False) + "\n")
        destination.flush()
        os.fsync(destination.fileno())
    temporary_path.replace(path)


def write_reference_tsv(path: Path, rows: list[list[str]]) -> None:
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    fieldnames = [
        "sample_id",
        "language",
        "locale",
        "split",
        "audio_path",
        "transcription",
        "normalized_transcription",
        "sample_count",
        "label_source",
    ]
    with temporary_path.open("w", encoding="utf-8", newline="") as destination:
        writer = csv.DictWriter(destination, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        for sample_id, language, locale, split, audio_path, transcription, normalized, sample_count in rows:
            writer.writerow(
                {
                    "sample_id": sample_id,
                    "language": language,
                    "locale": locale,
                    "split": split,
                    "audio_path": audio_path,
                    "transcription": transcription,
                    "normalized_transcription": normalized,
                    "sample_count": sample_count,
                    "label_source": f"google/fleurs@{DATASET_REVISION}",
                }
            )
        destination.flush()
        os.fsync(destination.fileno())
    temporary_path.replace(path)


def main() -> None:
    if not TOKENIZER_PATH.is_file():
        raise FileNotFoundError(f"Qwen tokenizer is missing: {TOKENIZER_PATH}")
    source_summary_path = DATA_ROOT / "dataset_source.json"
    if not source_summary_path.is_file():
        raise FileNotFoundError(
            f"FLEURS source summary is missing: {source_summary_path}. "
            "Run scripts/download_fleurs.py first."
        )
    source_summary = json.loads(source_summary_path.read_text(encoding="utf-8"))
    if source_summary.get("dataset") != "google/fleurs":
        raise ValueError(f"Unexpected official FLEURS source summary in {source_summary_path}")
    if source_summary.get("revision") != DATASET_REVISION:
        raise ValueError("FLEURS data revision does not match the pinned training source revision")
    if not source_summary.get("audio_downloaded"):
        raise ValueError("FLEURS audio is not downloaded. Run the dataset downloader without --metadata-only.")

    tokenizer = Tokenizer.from_file(str(TOKENIZER_PATH))
    rows_by_split = select_dataset_rows()
    for split, rows in rows_by_split.items():
        expected_count = SPLIT_SAMPLE_COUNTS[split] * len(LANGUAGE_LOCALES)
        if len(rows) != expected_count:
            raise ValueError(f"Expected {expected_count} selected {split} rows, found {len(rows)}")
        counts = Counter(row[1] for row in rows)
        if any(counts[language] != SPLIT_SAMPLE_COUNTS[split] for language in LANGUAGE_LOCALES):
            raise ValueError(f"The selected {split} split does not have equal language counts: {counts}")
        validate_selected_audio(rows)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    summary = {
        "source_dataset": "google/fleurs",
        "source_revision": DATASET_REVISION,
        "license": "CC-BY-4.0",
        "training_transcript_field": "normalized_transcription",
        "reference_field": "normalized_transcription",
        "selection": {
            "strategy": "shared FLEURS source sentence IDs across all 12 languages, one recording per ID",
            "seed": SAMPLE_SEED,
            "ratio": "8:1:1",
            "per_language": {split: count for split, count in SPLIT_SAMPLE_COUNTS.items()},
            "total_per_language": sum(SPLIT_SAMPLE_COUNTS.values()),
        },
        "language_counts": {},
        "split_counts": {},
        "output_dir": str(OUTPUT_DIR),
    }

    for split, rows in rows_by_split.items():
        counts = Counter(row[1] for row in rows)
        summary["language_counts"][split] = dict(counts)
        summary["split_counts"][split] = len(rows)
        write_reference_tsv(OUTPUT_DIR / f"references_{split}.tsv", rows)
        print(f"references_{split}.tsv: {len(rows):,} official transcripts", flush=True)

    training_records = [build_training_record(row, tokenizer) for row in rows_by_split["train"]]
    validation_records = [build_training_record(row, tokenizer) for row in rows_by_split["valid"]]
    write_jsonl(OUTPUT_DIR / "train.jsonl", training_records)
    write_jsonl(OUTPUT_DIR / "val.jsonl", validation_records)
    summary_path = OUTPUT_DIR / "dataset_summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"train.jsonl: {len(training_records):,} rows", flush=True)
    print(f"val.jsonl: {len(validation_records):,} rows", flush=True)
    print(f"Test references: {len(rows_by_split['test']):,} rows", flush=True)
    print(f"Dataset summary: {summary_path}", flush=True)


if __name__ == "__main__":
    main()
