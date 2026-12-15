"""Write a verified M3U playlist containing only channels that passed ffprobe.

Usage:
    python scripts/make_verified_playlist.py tr-merged.m3u status.json tr-verified.m3u
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Any


def build_verified_lines(
    source_text: str, probe_results: list[dict[str, Any]]
) -> tuple[list[str], int]:
    """Filter source M3U text to unique ok URLs while preserving lineup order."""
    ok_urls = {
        str(item["url"])
        for item in probe_results
        if item.get("status") == "ok" and item.get("url")
    }

    lines = ["#EXTM3U"]
    pending: list[str] = []
    written: set[str] = set()
    channel_count = 0

    for raw in source_text.splitlines():
        line = raw.strip()
        if line.startswith("#EXTM3U"):
            continue
        if line.startswith("#EXTINF"):
            pending = [line]
        elif line and not line.startswith("#"):
            if line in ok_urls and line not in written and pending:
                lines.extend(pending)
                lines.append(line)
                written.add(line)
                channel_count += 1
            pending = []

    return lines, channel_count


def write_atomic_text(path: Path, content: str) -> None:
    """Atomically write UTF-8 text with LF endings using temp + fsync + replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent)
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build a verified M3U playlist from a source M3U and probe JSON."
    )
    parser.add_argument("source", help="Source M3U playlist (e.g. tr-merged.m3u).")
    parser.add_argument("probe_json", help="Probe JSON file (e.g. status.json).")
    parser.add_argument("output", help="Output verified M3U path (e.g. tr-verified.m3u).")
    args = parser.parse_args(argv)

    source = Path(args.source)
    probe_path = Path(args.probe_json)
    out = Path(args.output)

    for label, target in (("source playlist", source), ("probe JSON", probe_path)):
        if not target.is_file():
            print(
                f"Error: {label} not found: {target}\n"
                "Why: required input file does not exist.\n"
                "Fix: pass existing paths for <source.m3u> and <status.json>.",
                file=sys.stderr,
            )
            return 2

    with probe_path.open("r", encoding="utf-8") as handle:
        results = json.load(handle)
    with source.open("r", encoding="utf-8") as handle:
        source_text = handle.read()

    lines, count = build_verified_lines(source_text, results)
    write_atomic_text(out, "\n".join(lines) + "\n")
    print(f"wrote {out} with {count} channels")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
