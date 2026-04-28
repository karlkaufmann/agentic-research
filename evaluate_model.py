#!/usr/bin/env python3
"""Summarize statistics from a local `run.json` produced by the research CLI.

No datasets or model weights are read from the repository; pass a path to a
JSON file that already lives outside version control (e.g. under ``results/``).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Print high-level statistics from a research-lib run.json (local file only)."
    )
    parser.add_argument(
        "run_json",
        type=Path,
        nargs="?",
        help="Path to run.json (typically gitignored; never commit this file).",
    )
    args = parser.parse_args()
    if args.run_json is None:
        parser.print_help()
        return
    path = args.run_json.expanduser().resolve()
    payload = json.loads(path.read_text(encoding="utf-8"))
    stats = payload.get("statistics") or {}
    summary = {
        "query": payload.get("query"),
        "statistics": stats,
        "sources": payload.get("sources"),
        "analyze_enabled": payload.get("analyze_enabled"),
        "created_at_utc": payload.get("created_at_utc"),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
