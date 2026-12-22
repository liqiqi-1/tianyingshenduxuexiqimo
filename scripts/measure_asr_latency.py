"""Measure transcription latency for the locally running customer-service app."""

from __future__ import annotations

import argparse
import base64
import csv
import json
import math
import statistics
import time
import urllib.error
import urllib.request
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TEST_REFERENCES = PROJECT_ROOT / "data" / "funasr_asr" / "references_test.tsv"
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


def percentile(values: list[float], proportion: float) -> float:
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, math.ceil(len(ordered) * proportion) - 1))
    return ordered[index]


def transcribe(base_url: str, audio_path: Path, language: str, timeout: float) -> dict[str, object]:
    payload = json.dumps(
        {
            "audio_base64": base64.b64encode(audio_path.read_bytes()).decode("ascii"),
            "mime_type": "audio/wav",
            "language": language,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        base_url.rstrip("/") + "/api/transcribe",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8765")
    parser.add_argument("--per-language", type=int, default=5)
    parser.add_argument("--timeout", type=float, default=180)
    parser.add_argument(
        "--output",
        type=Path,
        default=PROJECT_ROOT / "outputs" / "funasr_nano_fleurs" / "asr_latency_results.json",
    )
    args = parser.parse_args()
    if args.per_language < 1 or args.timeout <= 0:
        raise SystemExit("--per-language and --timeout must be positive")
    if not TEST_REFERENCES.is_file():
        raise SystemExit(
            f"FLEURS test references are missing: {TEST_REFERENCES}. "
            "Prepare the training data before measuring inference latency."
        )

    with TEST_REFERENCES.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    selected = []
    for language in LANGUAGE_NAMES:
        language_rows = [row for row in rows if row["language"] == language]
        selected.extend(language_rows[: args.per_language])
    if not selected:
        raise SystemExit("The FLEURS test manifest has no supported language samples.")

    results = []
    try:
        for index, row in enumerate(selected, start=1):
            audio_path = Path(row["audio_path"])
            started = time.perf_counter()
            response = transcribe(args.url, audio_path, row["language"], args.timeout)
            elapsed = time.perf_counter() - started
            transcript = str(response.get("transcript", "")).strip()
            if not transcript:
                raise ValueError(f"The local model returned an empty transcript for {audio_path}")
            results.append(
                {
                    "language": row["language"],
                    "language_name": LANGUAGE_NAMES[row["language"]],
                    "sample_id": row["sample_id"],
                    "audio_path": str(audio_path),
                    "duration_seconds": int(row["sample_count"]) / 16_000,
                    "elapsed_seconds": round(elapsed, 4),
                    "real_time_factor": round(elapsed / (int(row["sample_count"]) / 16_000), 4),
                }
            )
            print(
                f"{index}/{len(selected)} {row['language']} "
                f"{audio_path.name}: {elapsed:.3f}s",
                flush=True,
            )
    except (urllib.error.URLError, TimeoutError) as error:
        raise SystemExit(
            f"The local service request failed: {error}. Start the app with scripts/start_app.ps1 first."
        ) from error

    elapsed_values = [float(row["elapsed_seconds"]) for row in results]
    output = {
        "method": "Local HTTP request to the project service at /api/transcribe",
        "endpoint": args.url.rstrip("/") + "/api/transcribe",
        "model": "models/funasr_nano_asr/model.pt",
        "samples_per_language": args.per_language,
        "sample_count": len(results),
        "summary": {
            "mean_seconds": round(statistics.mean(elapsed_values), 4),
            "median_seconds": round(statistics.median(elapsed_values), 4),
            "p95_seconds": round(percentile(elapsed_values, 0.95), 4),
        },
        "results": results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved local ASR latency results to {args.output}")


if __name__ == "__main__":
    main()
