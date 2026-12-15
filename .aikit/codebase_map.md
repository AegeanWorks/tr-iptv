# Codebase Map & Symbol Catalog 🗺️

> **AUTO-GENERATED & VERIFIED BY `aikit update-kb`**
> This document catalogues source modules, types, and exported functions. See Map Coverage for any stack it does not index.

---

## 📊 Codebase Metrics
- **Total Python Modules**: `3`
- **Total Classes**: `2`
- **Total Top-Level Functions**: `7`
- **Total Class Methods**: `4`
- **Total Source Lines**: `452`

## 🧭 Map Coverage
- **Indexed**: python (`3` module(s))
- **Not indexed by this map**: none (all source languages are indexed)

---

## 📦 Modules & Exported Symbols

### [`scripts/make_verified_playlist.py`](scripts/make_verified_playlist.py)
> *Write a verified M3U playlist containing only channels that passed ffprobe.*

**Size**: `103` lines

**Functions:**
- `def build_verified_lines(source_text, probe_results)` - *Filter source M3U text to unique ok URLs while preserving lineup order.*
- `def write_atomic_text(path, content)` - *Atomically write UTF-8 text with LF endings using temp + fsync + replace.*
- `def main(argv)`

---

### [`scripts/probe_playlist.py`](scripts/probe_playlist.py)
> *Probe every channel in an M3U playlist with ffprobe and report status.*

**Size**: `218` lines

**Functions:**
- `def parse_playlist(path)` - *Parse an M3U playlist into ordered channel dictionaries.*
- `def probe_entry(entry, timeout)` - *Probe a single channel stream URL using ffprobe.*
- `def write_atomic_text(path, content)` - *Atomically write UTF-8 text with LF endings using temp + fsync + replace.*
- `def main(argv)`

---

### [`tests/test_playlists.py`](tests/test_playlists.py)
> *Unit tests for tr-iptv playlists and tooling.*

**Size**: `131` lines

**Classes:**
- `class PlaylistArtifactTests` - *Validate the committed M3U playlists and probe status file.*
  - Method `.test_merged_and_verified_playlists_are_valid_m3u_with_lf_endings()`
  - Method `.test_verified_playlist_has_unique_urls_and_matches_status_json()`
- `class PlaylistToolingTests` - *Validate parse_playlist and make_verified_playlist behavior offline.*
  - Method `.test_parse_playlist_extracts_attributes_and_urls()`
  - Method `.test_make_verified_playlist_filters_and_deduplicates_preserving_order()`

---
