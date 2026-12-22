"""Keep a balanced, sentence-aligned 3,600-utterance FLEURS subset."""

from __future__ import annotations

import json
import os
from pathlib import Path

from prepare_asr_data import (
    AUDIO_ROOT,
    DATA_ROOT,
    LANGUAGE_LOCALES,
    SAMPLE_SEED,
    SPLIT_NAMES,
    SPLIT_SAMPLE_COUNTS,
    select_dataset_rows,
    validate_selected_audio,
)


def write_source_split(path: Path, selected_rows: list[list[str]]) -> None:
    selected_files = {Path(row[4]).name for row in selected_rows}
    temporary_path = path.with_name(path.name + ".subset.tmp")
    written = 0
    with path.open(encoding="utf-8", newline="") as source, temporary_path.open(
        "w",
        encoding="utf-8",
        newline="\n",
    ) as destination:
        for line_number, line in enumerate(source, start=1):
            fields = line.rstrip("\r\n").split("\t")
            if len(fields) != 7:
                raise ValueError(
                    f"Expected seven FLEURS columns in {path}, "
                    f"line {line_number}, found {len(fields)}"
                )
            if fields[1] in selected_files:
                destination.write("\t".join(fields) + "\n")
                written += 1
        destination.flush()
        os.fsync(destination.fileno())

    if written != len(selected_files):
        temporary_path.unlink(missing_ok=True)
        raise ValueError(f"Expected {len(selected_files)} selected records in {path}, wrote {written}")
    temporary_path.replace(path)


def main() -> None:
    source_summary_path = DATA_ROOT / "dataset_source.json"
    if not source_summary_path.is_file():
        raise FileNotFoundError(f"FLEURS source summary is missing: {source_summary_path}")

    source_summary = json.loads(source_summary_path.read_text(encoding="utf-8"))
    rows_by_split = select_dataset_rows()
    selected_rows = [row for rows in rows_by_split.values() for row in rows]
    validate_selected_audio(selected_rows)

    selected_by_source: dict[tuple[str, str], list[list[str]]] = {}
    source_split_by_target = {target: source for source, target in SPLIT_NAMES.items()}
    for language, locale in LANGUAGE_LOCALES.items():
        for target_split, expected_count in SPLIT_SAMPLE_COUNTS.items():
            matching_rows = [
                row
                for row in rows_by_split[target_split]
                if row[1] == language
            ]
            if len(matching_rows) != expected_count:
                raise ValueError(
                    f"Expected {expected_count} {language} records in {target_split}, "
                    f"found {len(matching_rows)}"
                )
            source_split = source_split_by_target[target_split]
            selected_by_source[(locale, source_split)] = matching_rows

    original_split_counts = source_summary.get("original_split_counts")
    if original_split_counts is None:
        original_split_counts = source_summary.get("split_counts", {})

    metadata_paths = []
    for (locale, source_split), rows in selected_by_source.items():
        metadata_paths.append((DATA_ROOT / "source" / locale / f"{source_split}.tsv", rows))
    for metadata_path, rows in metadata_paths:
        write_source_split(metadata_path, rows)

    keep_paths = {Path(row[4]).resolve() for row in selected_rows}
    audio_paths = list(AUDIO_ROOT.rglob("*.wav"))
    for audio_path in audio_paths:
        if audio_path.resolve() not in keep_paths:
            audio_path.unlink()

    remaining_paths = {path.resolve() for path in AUDIO_ROOT.rglob("*.wav")}
    missing_paths = keep_paths - remaining_paths
    if missing_paths:
        raise FileNotFoundError(f"Dataset reduction unexpectedly removed {len(missing_paths)} selected audio files")

    source_summary["original_split_counts"] = original_split_counts
    source_summary["split_counts"] = {
        split: {language: count for language in LANGUAGE_LOCALES}
        for split, count in SPLIT_SAMPLE_COUNTS.items()
    }
    source_summary["total_utterances"] = len(selected_rows)
    source_summary["selection"] = {
        "strategy": "shared FLEURS source sentence IDs across all 12 languages, one recording per ID",
        "seed": SAMPLE_SEED,
        "ratio": "8:1:1",
        "per_language": {split: count for split, count in SPLIT_SAMPLE_COUNTS.items()},
        "total_per_language": sum(SPLIT_SAMPLE_COUNTS.values()),
        "audio_files_retained": len(remaining_paths),
    }
    temporary_summary_path = source_summary_path.with_suffix(".json.tmp")
    temporary_summary_path.write_text(
        json.dumps(source_summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary_summary_path.replace(source_summary_path)

    removed_count = len(audio_paths) - len(remaining_paths)
    print(f"Retained {len(remaining_paths):,} WAV files across 12 languages.", flush=True)
    print(f"Removed {removed_count:,} unselected WAV files.", flush=True)
    for split, rows in rows_by_split.items():
        print(f"{split}: {len(rows):,} records, {SPLIT_SAMPLE_COUNTS[split]} per language", flush=True)
    print(f"Selection seed: {SAMPLE_SEED}", flush=True)
    print(f"Updated source manifest: {source_summary_path}", flush=True)


if __name__ == "__main__":
    main()
