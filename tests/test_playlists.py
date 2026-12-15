"""Unit tests for tr-iptv playlists and tooling."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import make_verified_playlist  # noqa: E402
import probe_playlist  # noqa: E402


class PlaylistArtifactTests(unittest.TestCase):
    """Validate the committed M3U playlists and probe status file."""

    def test_merged_and_verified_playlists_are_valid_m3u_with_lf_endings(self) -> None:
        for filename in ("tr-merged.m3u", "tr-verified.m3u"):
            path = ROOT / filename
            raw = path.read_bytes()
            self.assertNotIn(b"\r\n", raw, f"{filename} must use LF line endings")
            text = raw.decode("utf-8")
            self.assertTrue(
                text.startswith("#EXTM3U\n"), f"{filename} must start with #EXTM3U"
            )
            entries = probe_playlist.parse_playlist(path)
            self.assertGreater(len(entries), 0, f"{filename} must contain channels")
            for entry in entries:
                self.assertTrue(entry["name"], f"{filename} has unnamed channel")
                self.assertTrue(
                    entry["url"].startswith(("http://", "https://")),
                    f"{filename} has invalid URL: {entry['url']}",
                )

    def test_verified_playlist_has_unique_urls_and_matches_status_json(self) -> None:
        merged_entries = probe_playlist.parse_playlist(ROOT / "tr-merged.m3u")
        verified_entries = probe_playlist.parse_playlist(ROOT / "tr-verified.m3u")
        with (ROOT / "status.json").open("r", encoding="utf-8") as handle:
            status = json.load(handle)

        self.assertEqual(len(status), len(merged_entries))
        verified_urls = [entry["url"] for entry in verified_entries]
        self.assertEqual(len(verified_urls), len(set(verified_urls)))

        expected_ok_urls: list[str] = []
        seen: set[str] = set()
        for item in status:
            if item.get("status") == "ok" and item["url"] not in seen:
                expected_ok_urls.append(item["url"])
                seen.add(item["url"])

        self.assertEqual(verified_urls, expected_ok_urls)


class PlaylistToolingTests(unittest.TestCase):
    """Validate parse_playlist and make_verified_playlist behavior offline."""

    def test_parse_playlist_extracts_attributes_and_urls(self) -> None:
        tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(tmpdir.cleanup)
        sample = Path(tmpdir.name) / "sample.m3u"
        sample.write_text(
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="ATV.tr@SD" tvg-logo="https://example.com/a.png" '
            'group-title="Turkey",ATV\n'
            "https://example.com/atv.m3u8\n"
            '#EXTINF:-1 tvg-id="TRT1.tr@HD" group-title="Turkey",TRT 1\n'
            "https://example.com/trt1.m3u8\n",
            encoding="utf-8",
            newline="\n",
        )

        entries = probe_playlist.parse_playlist(sample)
        self.assertEqual(len(entries), 2)
        self.assertEqual(entries[0]["name"], "ATV")
        self.assertEqual(entries[0]["tvg_id"], "ATV.tr@SD")
        self.assertEqual(entries[0]["logo"], "https://example.com/a.png")
        self.assertEqual(entries[0]["group"], "Turkey")
        self.assertEqual(entries[0]["url"], "https://example.com/atv.m3u8")
        self.assertEqual(entries[1]["name"], "TRT 1")

    def test_make_verified_playlist_filters_and_deduplicates_preserving_order(self) -> None:
        tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(tmpdir.cleanup)
        base = Path(tmpdir.name)
        source = base / "source.m3u"
        probe_json = base / "status.json"
        output = base / "verified.m3u"

        source.write_text(
            "#EXTM3U\n"
            '#EXTINF:-1 tvg-id="A",Channel A\n'
            "https://example.com/a.m3u8\n"
            '#EXTINF:-1 tvg-id="B",Channel B\n'
            "https://example.com/b.m3u8\n"
            '#EXTINF:-1 tvg-id="A2",Channel A Dup\n'
            "https://example.com/a.m3u8\n"
            '#EXTINF:-1 tvg-id="C",Channel C\n'
            "https://example.com/c.m3u8\n",
            encoding="utf-8",
            newline="\n",
        )
        probe_json.write_text(
            json.dumps(
                [
                    {"url": "https://example.com/a.m3u8", "status": "ok"},
                    {"url": "https://example.com/b.m3u8", "status": "error"},
                    {"url": "https://example.com/a.m3u8", "status": "ok"},
                    {"url": "https://example.com/c.m3u8", "status": "ok"},
                ]
            ),
            encoding="utf-8",
        )

        exit_code = make_verified_playlist.main(
            [str(source), str(probe_json), str(output)]
        )
        self.assertEqual(exit_code, 0)
        parsed = probe_playlist.parse_playlist(output)
        self.assertEqual([entry["name"] for entry in parsed], ["Channel A", "Channel C"])
        self.assertNotIn(b"\r\n", output.read_bytes())


if __name__ == "__main__":
    unittest.main()
