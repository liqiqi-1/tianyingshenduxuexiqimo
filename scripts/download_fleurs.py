"""Download the official, transcribed FLEURS audio for the project's 12 languages."""

from __future__ import annotations

import argparse
import hashlib
import json
import tarfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path, PurePosixPath
from typing import Any
from urllib.error import HTTPError
from urllib.request import Request, urlopen


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = PROJECT_ROOT / "data" / "fleurs_asr_official"
SOURCE_ROOT = DATA_ROOT / "source"
AUDIO_ROOT = DATA_ROOT / "audio"
DATASET_ID = "google/fleurs"
DATASET_REVISION = "70bb2e84b976b7e960aa89f1c648e09c59f894dd"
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
SOURCE_SPLITS = ("train", "dev", "test")
SPLIT_NAMES = {"train": "train", "dev": "valid", "test": "test"}
PROGRESS_LOCK = threading.Lock()
DOWNLOAD_CHUNK_BYTES = 64 * 1024 * 1024


def request_json(url: str) -> Any:
    request = Request(url, headers={"User-Agent": "FLEURS-ASR-downloader/1.0"})
    with urlopen(request, timeout=60) as response:
        return json.load(response)


def remote_file_entries() -> dict[str, dict[str, Any]]:
    entries: dict[str, dict[str, Any]] = {}
    for locale in LANGUAGE_LOCALES.values():
        url = (
            f"https://huggingface.co/api/datasets/{DATASET_ID}/tree/"
            f"{DATASET_REVISION}/data/{locale}?recursive=true&expand=false"
        )
        for entry in request_json(url):
            if entry.get("type") == "file":
                entries[entry["path"]] = entry
    return entries


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_file(entry: dict[str, Any], target: Path) -> Path:
    target.parent.mkdir(parents=True, exist_ok=True)
    expected_size = int(entry["size"])
    expected_sha256 = (entry.get("lfs") or {}).get("oid")
    if target.is_file() and target.stat().st_size == expected_size:
        if not expected_sha256 or sha256_file(target) == expected_sha256:
            return target

    partial = target.with_name(target.name + ".part")
    url = (
        f"https://huggingface.co/datasets/{DATASET_ID}/resolve/"
        f"{DATASET_REVISION}/{entry['path']}"
    )

    while True:
        current_size = partial.stat().st_size if partial.is_file() else 0
        if current_size > expected_size:
            partial.unlink()
            current_size = 0
        if current_size == expected_size:
            break

        for attempt in range(6):
            existing_size = partial.stat().st_size if partial.is_file() else 0
            if existing_size > expected_size:
                partial.unlink()
                existing_size = 0
            if existing_size == expected_size:
                break

            range_end = min(existing_size + DOWNLOAD_CHUNK_BYTES - 1, expected_size - 1)
            expected_chunk_size = range_end - existing_size + 1
            request = Request(
                url,
                headers={
                    "User-Agent": "FLEURS-ASR-downloader/1.0",
                    "Range": f"bytes={existing_size}-{range_end}",
                },
            )
            try:
                with urlopen(request, timeout=120) as response:
                    content_range = response.headers.get("Content-Range", "")
                    expected_range_prefix = f"bytes {existing_size}-{range_end}/"
                    if response.status != 206 or not content_range.startswith(expected_range_prefix):
                        raise ValueError(f"Unexpected range response for {entry['path']}: {content_range}")

                    received = 0
                    mode = "ab" if existing_size else "wb"
                    with partial.open(mode) as destination:
                        while received < expected_chunk_size:
                            chunk = response.read(min(4 * 1024 * 1024, expected_chunk_size - received))
                            if not chunk:
                                raise ValueError(
                                    f"Range ended after {received} of {expected_chunk_size} bytes"
                                )
                            destination.write(chunk)
                            received += len(chunk)

                transferred = partial.stat().st_size
                report_bytes = 256 * 1024 * 1024
                if expected_size > 1024 * 1024 * 1024 and (
                    transferred == expected_size
                    or transferred // report_bytes > existing_size // report_bytes
                ):
                    with PROGRESS_LOCK:
                        print(
                            f"Downloading {Path(entry['path']).name}: "
                            f"{transferred / expected_size:.0%}",
                            flush=True,
                        )
                break
            except (HTTPError, OSError, ValueError) as error:
                if partial.is_file():
                    with partial.open("r+b") as destination:
                        destination.truncate(existing_size)
                if attempt == 5:
                    raise RuntimeError(f"Could not download {entry['path']}: {error}") from error
                time.sleep(min(30, 2**attempt))

    if expected_size == 0 and not partial.exists():
        partial.write_bytes(b"")
    if expected_sha256 and sha256_file(partial) != expected_sha256:
        partial.unlink(missing_ok=True)
        raise ValueError(f"SHA-256 check failed for {entry['path']}")
    partial.replace(target)
    return target


def source_rows(path: Path) -> list[list[str]]:
    with path.open(encoding="utf-8", newline="") as source:
        rows = [line.rstrip("\r\n").split("\t") for line in source]
    if not rows:
        raise ValueError(f"FLEURS metadata is empty: {path}")
    for line_number, row in enumerate(rows, start=1):
        if len(row) != 7:
            raise ValueError(
                f"Expected seven FLEURS columns in {path}, line {line_number}, found {len(row)}"
            )
        if not row[0].isdigit() or not row[1].endswith(".wav"):
            raise ValueError(f"Invalid FLEURS metadata row in {path}, line {line_number}")
        if not row[2].strip() or not row[3].strip():
            raise ValueError(f"Empty FLEURS transcript in {path}, line {line_number}")
    return rows


def expected_paths(entries: dict[str, dict[str, Any]]) -> list[tuple[str, str, str]]:
    tasks = []
    for language, locale in LANGUAGE_LOCALES.items():
        for source_split in SOURCE_SPLITS:
            metadata_path = f"data/{locale}/{source_split}.tsv"
            archive_path = f"data/{locale}/audio/{source_split}.tar.gz"
            if metadata_path not in entries:
                raise FileNotFoundError(f"FLEURS source metadata is missing: {metadata_path}")
            if archive_path not in entries:
                raise FileNotFoundError(f"FLEURS source audio is missing: {archive_path}")
            tasks.append((language, locale, source_split))
    return tasks


def extract_audio_archive(archive_path: Path, target_dir: Path, rows: list[list[str]]) -> int:
    expected_names = {row[1] for row in rows}
    target_dir.mkdir(parents=True, exist_ok=True)
    existing_names = {path.name for path in target_dir.glob("*.wav")}
    missing_names = expected_names - existing_names
    if not missing_names:
        return len(expected_names)

    extracted: set[str] = set()
    with tarfile.open(archive_path, mode="r:gz") as archive:
        for member in archive:
            if not member.isfile():
                continue
            name = PurePosixPath(member.name).name
            if name not in missing_names or name in extracted:
                continue
            source = archive.extractfile(member)
            if source is None:
                continue
            destination = target_dir / name
            partial = destination.with_name(destination.name + ".part")
            with source, partial.open("wb") as output:
                while chunk := source.read(1024 * 1024):
                    output.write(chunk)
            partial.replace(destination)
            extracted.add(name)

    missing_names -= extracted
    if missing_names:
        sample = ", ".join(sorted(missing_names)[:5])
        raise FileNotFoundError(
            f"FLEURS archive is missing {len(missing_names)} listed audio files: {sample}"
        )
    return len(expected_names)


def download_language_split(
    task: tuple[str, str, str], entries: dict[str, dict[str, Any]], keep_archives: bool
) -> tuple[str, str, int]:
    language, locale, source_split = task
    metadata_entry = entries[f"data/{locale}/{source_split}.tsv"]
    metadata_path = download_file(metadata_entry, SOURCE_ROOT / locale / f"{source_split}.tsv")
    rows = source_rows(metadata_path)

    target_split = SPLIT_NAMES[source_split]
    target_dir = AUDIO_ROOT / language / target_split
    expected_names = {row[1] for row in rows}
    present_names = {path.name for path in target_dir.glob("*.wav")}
    if expected_names <= present_names:
        return language, target_split, len(expected_names)

    archive_entry = entries[f"data/{locale}/audio/{source_split}.tar.gz"]
    archive_path = download_file(
        archive_entry,
        SOURCE_ROOT / locale / "audio" / f"{source_split}.tar.gz",
    )
    count = extract_audio_archive(archive_path, target_dir, rows)
    if not keep_archives:
        archive_path.unlink(missing_ok=True)
    return language, target_split, count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--metadata-only",
        action="store_true",
        help="Download only the official FLEURS TSV transcripts and source metadata.",
    )
    parser.add_argument(
        "--keep-archives",
        action="store_true",
        help="Keep verified source tar files after extracting their audio.",
    )
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    if args.workers < 1 or args.workers > 8:
        raise SystemExit("--workers must be between 1 and 8")

    entries = remote_file_entries()
    tasks = expected_paths(entries)
    DATA_ROOT.mkdir(parents=True, exist_ok=True)
    audio_size = sum(
        int(entries[f"data/{locale}/audio/{split}.tar.gz"]["size"])
        for locale in LANGUAGE_LOCALES.values()
        for split in SOURCE_SPLITS
    )
    print(
        f"Pinned source: {DATASET_ID}@{DATASET_REVISION} | "
        f"12 languages | audio archives {audio_size / (1024 ** 3):.1f} GiB",
        flush=True,
    )

    metadata_jobs = []
    for language, locale, split in tasks:
        entry = entries[f"data/{locale}/{split}.tsv"]
        destination = SOURCE_ROOT / locale / f"{split}.tsv"
        metadata_jobs.append((language, split, entry, destination))

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            executor.submit(download_file, entry, destination): (language, split)
            for language, split, entry, destination in metadata_jobs
        }
        for future in as_completed(futures):
            language, split = futures[future]
            path = future.result()
            print(f"Metadata ready: {language} {split} ({path.stat().st_size:,} bytes)", flush=True)

    if not args.metadata_only:
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            futures = {
                executor.submit(download_language_split, task, entries, args.keep_archives): task
                for task in tasks
            }
            completed = 0
            for future in as_completed(futures):
                language, split, count = future.result()
                completed += 1
                print(
                    f"Audio ready: {completed}/{len(tasks)} {language} {split} "
                    f"({count:,} utterances)",
                    flush=True,
                )

    source_counts: dict[str, dict[str, int]] = {"train": {}, "valid": {}, "test": {}}
    total_audio = 0
    for language, locale in LANGUAGE_LOCALES.items():
        for source_split, target_split in SPLIT_NAMES.items():
            rows = source_rows(SOURCE_ROOT / locale / f"{source_split}.tsv")
            source_counts[target_split][language] = len(rows)
            total_audio += len(rows)
            if not args.metadata_only:
                audio_dir = AUDIO_ROOT / language / target_split
                present = {path.name for path in audio_dir.glob("*.wav")}
                missing = {row[1] for row in rows} - present
                if missing:
                    raise FileNotFoundError(
                        f"{language} {target_split} is missing {len(missing)} extracted audio files"
                    )

    summary = {
        "dataset": DATASET_ID,
        "source_url": "https://huggingface.co/datasets/google/fleurs",
        "revision": DATASET_REVISION,
        "license": "CC-BY-4.0",
        "attribution": "Conneau et al., FLEURS: Few-shot Learning Evaluation of Universal Representations of Speech.",
        "paper_url": "https://arxiv.org/abs/2205.12446",
        "languages": LANGUAGE_LOCALES,
        "split_counts": source_counts,
        "total_utterances": total_audio,
        "official_transcript_fields": {
            "raw_transcription": "column 3",
            "normalized_transcription": "column 4",
        },
        "audio_downloaded": not args.metadata_only,
    }
    summary_path = DATA_ROOT / "dataset_source.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Source metadata summary: {summary_path}")
    if args.metadata_only:
        print("Official transcripts are ready. Run without --metadata-only to download audio.")
    else:
        print(f"Verified official FLEURS audio and metadata for {total_audio:,} utterances.")


if __name__ == "__main__":
    main()
