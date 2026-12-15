"""Probe every channel in an M3U playlist with ffprobe and report status.

Usage:
    python scripts/probe_playlist.py tr-merged.m3u --workers 10 --timeout 12 --json status.json
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ATTR_RE = re.compile(r'([\w-]+)="([^"]*)"')


def parse_playlist(path: Path) -> list[dict[str, str]]:
    """Parse an M3U playlist into ordered channel dictionaries."""
    entries: list[dict[str, str]] = []
    name: str | None = None
    attrs: dict[str, str] = {}
    with path.open("r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if line.startswith("#EXTINF"):
                header, _, title = line.partition(",")
                name = title.strip()
                attrs = dict(ATTR_RE.findall(header))
            elif line and not line.startswith("#") and name is not None:
                entries.append(
                    {
                        "name": name,
                        "url": line,
                        "logo": attrs.get("tvg-logo", ""),
                        "group": attrs.get("group-title", ""),
                        "tvg_id": attrs.get("tvg-id", ""),
                    }
                )
                name = None
                attrs = {}
    return entries


def probe_entry(entry: dict[str, str], timeout: int) -> dict[str, Any]:
    """Probe a single channel stream URL using ffprobe."""
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-rw_timeout",
        str(timeout * 1_000_000),
        "-show_entries",
        "stream=codec_type,codec_name,width,height",
        "-of",
        "json",
        "-i",
        entry["url"],
    ]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
    except subprocess.TimeoutExpired:
        return {**entry, "status": "timeout", "detail": f">{timeout}s", "video": None}
    except FileNotFoundError:
        return {
            **entry,
            "status": "error",
            "detail": "ffprobe not found on PATH",
            "video": None,
        }

    if result.returncode != 0:
        tail = (result.stderr or "").strip().splitlines()
        detail = tail[-1][:200] if tail else "ffprobe failed"
        return {**entry, "status": "error", "detail": detail, "video": None}

    try:
        payload = json.loads(result.stdout or "{}")
    except json.JSONDecodeError:
        return {
            **entry,
            "status": "error",
            "detail": "unparsable ffprobe output",
            "video": None,
        }

    video = next(
        (s for s in payload.get("streams", []) if s.get("codec_type") == "video"),
        None,
    )
    if video is None:
        return {
            **entry,
            "status": "no-video",
            "detail": "no video stream",
            "video": None,
        }

    return {
        **entry,
        "status": "ok",
        "detail": "",
        "video": {
            "codec": video.get("codec_name"),
            "width": video.get("width"),
            "height": video.get("height"),
        },
    }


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
        description="Probe every channel in an M3U playlist with ffprobe."
    )
    parser.add_argument("playlist", help="Path to source M3U playlist.")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent ffprobe workers.")
    parser.add_argument("--timeout", type=int, default=12, help="Per-stream timeout in seconds.")
    parser.add_argument("--json", dest="json_path", help="Optional JSON output path.")
    args = parser.parse_args(argv)

    playlist_path = Path(args.playlist)
    if not playlist_path.is_file():
        print(
            f"Error: playlist not found: {playlist_path}\n"
            "Why: the input M3U path does not exist.\n"
            "Fix: pass a valid M3U file such as tr-merged.m3u.",
            file=sys.stderr,
        )
        return 2

    entries = parse_playlist(playlist_path)
    if not entries:
        print(
            f"Error: no channels parsed from {playlist_path}\n"
            "Why: the playlist has no valid #EXTINF + URL pairs.\n"
            "Fix: verify the M3U file contains #EXTINF lines followed by stream URLs.",
            file=sys.stderr,
        )
        return 2

    workers = max(1, args.workers)
    print(f"probing {len(entries)} channels with {workers} workers, {args.timeout}s timeout")

    results: list[dict[str, Any] | None] = [None] * len(entries)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(probe_entry, entry, args.timeout): index
            for index, entry in enumerate(entries)
        }
        done = 0
        for future in concurrent.futures.as_completed(futures):
            index = futures[future]
            results[index] = future.result()
            done += 1
            if done % 20 == 0 or done == len(entries):
                print(f"  {done}/{len(entries)}", flush=True)

    ordered = [item for item in results if item is not None]
    for position, result in enumerate(ordered, start=1):
        result["position"] = position

    counts: dict[str, int] = {}
    for result in ordered:
        status = str(result["status"])
        counts[status] = counts.get(status, 0) + 1
    print("\nsummary:", ", ".join(f"{k}={v}" for k, v in sorted(counts.items())))

    for result in ordered:
        if result["status"] != "ok":
            print(
                f"  {result['position']:3d} {result['status']:9s} "
                f"{result['name']} :: {result['detail']}"
            )

    if args.json_path:
        out_path = Path(args.json_path)
        write_atomic_text(
            out_path,
            json.dumps(ordered, indent=2, ensure_ascii=False) + "\n",
        )
        print(f"\nwrote {out_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
