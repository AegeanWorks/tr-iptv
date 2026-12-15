# TR-IPTV

<!-- aegean:media:start -->
<p align="center"><img src="assets/social-preview.svg" alt="TR-IPTV social preview" width="100%"></p>
<p align="center"><a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT%20%2F%20CC0--1.0-2f9e44" alt="License: MIT / CC0-1.0"></a> <a href="https://github.com/AegeanWorks/AIKit"><img src="https://img.shields.io/badge/AIKit-integrated-6f42c1" alt="AIKit Integrated"></a></p>
<!-- aegean:media:end -->

ChannelDeck's Turkish channel lineup: a single merged M3U playlist ordered by [TIAK](https://tiak.com.tr/tablolar) monthly viewing shares (highest first), so ATV, Kanal D, NOW, TRT 1 and Show TV lead the list and niche local channels sit at the bottom.

## ⚡ 30-Second Cold-Start Quick Reference

- **Runtime Prerequisites**: Python 3.10+ (standard library only); `ffprobe` on `PATH` only when re-probing live streams.
- **Canonical Regression Shield Gate**:
```bash
python -m unittest discover -s tests
```
- **Re-probe & rebuild verified playlist**:
```bash
python scripts/probe_playlist.py tr-merged.m3u --workers 10 --timeout 12 --json status.json
python scripts/make_verified_playlist.py tr-merged.m3u status.json tr-verified.m3u
```

### 🛠️ AIKit Commands (run from the AIKit folder)

| Role | Command |
|---|---|
| Status, task and gates | `aikit status tr-iptv` |
| Phase 4: every gate | `aikit check tr-iptv` |
| Repair memory and map, then check | `aikit fix tr-iptv` |
| Resume an interrupted task | `aikit resume tr-iptv` |

## 📦 What's Inside

```text
tr-iptv/
├── .gitattributes                  <- LF line endings for M3U playlists and project files
├── .gitignore                      <- transient AIKit state excluded
├── LICENSE                         <- MIT License for scripts, tests, and assets
├── LICENSES/                       <- REUSE license texts (MIT and CC0-1.0)
├── REUSE.toml                      <- Machine-readable SPDX split (MIT code / CC0-1.0 playlists)
├── README.md
├── assets/                         <- approved brand logo and social preview
├── scripts/
│   ├── probe_playlist.py           <- live ffprobe stream checker with atomic JSON output
│   └── make_verified_playlist.py   <- verified M3U generator preserving TIAK order
├── tests/
│   └── test_playlists.py           <- offline playlist integrity and tooling unit tests
├── tr-merged.m3u                   <- full lineup, 237 channels, TIAK rating order
├── tr-verified.m3u                 <- 152 channels that passed the latest live check
├── status.json                     <- raw probe results for all 237 entries
├── status.md                       <- human-readable probe table
└── .aikit/                         <- this project's memory: record, ledger, decisions, map
```

## 📺 Use in ChannelDeck

On the TV or phone app, add a subscription with the raw URL of the wanted file:

```text
https://raw.githubusercontent.com/AegeanWorks/tr-iptv/main/tr-verified.m3u
```

Channel numbers stay fixed while the provider keeps the list order, so `1` is ATV, `2` is Kanal D, and so on, matching the directory numbering shown in the app.

## 📊 Files & Latest Probe

| File | What it is |
|------|------------|
| [`tr-merged.m3u`](tr-merged.m3u) | Full lineup, 237 channels, TIAK rating order |
| [`tr-verified.m3u`](tr-verified.m3u) | 152 channels that passed the latest live check, order preserved |
| [`status.json`](status.json) | Raw probe results for all 237 entries |
| [`status.md`](status.md) | Human-readable probe table |

Sources merged: [iptv-org](https://github.com/iptv-org/iptv) TR, suphero TR, the zek M3U gist, and Free-TV. Duplicate stream URLs were collapsed to the first (highest-rated) occurrence.

Every channel was tested one by one in ChannelDeck TV's ExoPlayer (Android 13 emulator, 2026-12-15, Turkey residential ISP):

| Result | Count |
|--------|-------|
| ok (video frames decoded in ExoPlayer) | 153 |
| error (HTTP 4xx/5xx, reset, malformed stream) | 69 |
| timeout | 13 |
| no video track | 2 |

Notes:

- Geo-blocked channels (Show TV, TRT Spor, TRT 2, Disney Jr. and friends) often answer from Turkish networks even when they fail elsewhere, and vice versa.
- `mn-nl.mncdn.com` (blutv-origin) endpoints reset connections from many consumer ISPs; they can work from other networks.
- TRT EBA Ortaokul appeared twice with the same URL; the verified list keeps one copy.

## ⚖️ Legal

Streams are index entries collected from public community playlists; this repository only re-orders them. Rights belong to the respective broadcasters.

<!-- aegean:brand-assets:start -->
## 🎨 Brand Assets

> **AI-Generated Brand Artwork.** The banner and logo are **AI-generated brand assets**. They are illustrative and may not literally depict every feature or the full project scope.
<!-- aegean:brand-assets:end -->

## 📜 License

<!-- aegean:license:start -->
- **Tooling, tests, and brand assets** (`scripts/`, `tests/`, `assets/`): licensed under the [MIT License](LICENSE).
- **Playlist and probe index files** (`tr-merged.m3u`, `tr-verified.m3u`, `status.json`, `status.md`): dedicated to the public domain under [CC0 1.0 Universal](LICENSES/CC0-1.0.txt) (see [REUSE.toml](REUSE.toml)).
- **Streams:** Rights to all broadcast streams belong solely to their respective broadcasters; no commercial license is offered for stream links.
<!-- aegean:license:end -->
