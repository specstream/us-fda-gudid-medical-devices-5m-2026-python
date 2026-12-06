#!/usr/bin/env python3
"""Zero dependency Python CLI to stream and filter the SpecStream us-fda-gudid-medical-devices-5m-2026 dataset."""
import argparse
import csv
import io
import json
import urllib.request

HF_CSV = "https://huggingface.co/datasets/SpecStreamAI/us-fda-gudid-medical-devices-5m-2026/resolve/main/data.csv"


def load_rows(query: str = "", limit: int = 10) -> list[dict]:
    req = urllib.request.Request(HF_CSV, headers={"User-Agent": "specstream-python-cli/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        text = resp.read().decode("utf-8")
    q = query.lower().strip()
    out = []
    for row in csv.DictReader(io.StringIO(text)):
        if q and q not in " ".join(row.values()).lower():
            continue
        out.append(row)
        if len(out) >= limit:
            break
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Stream and filter SpecStream us-fda-gudid-medical-devices-5m-2026 open dataset.")
    ap.add_argument("--query", default="", help="Case insensitive substring filter")
    ap.add_argument("--limit", type=int, default=10, help="Maximum rows to print")
    args = ap.parse_args()
    print(json.dumps(load_rows(args.query, args.limit), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
