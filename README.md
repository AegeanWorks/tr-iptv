# Turkish IPTV lineup (TIAK ordered)

ChannelDeck's Turkish channel lineup: a single merged M3U playlist ordered by
[TIAK](https://tiak.com.tr/tablolar) monthly viewing shares (highest first), so
ATV, Kanal D, NOW, TRT 1 and Show TV lead the list and niche local channels sit
at the bottom.

## Files

| File | What it is |
|------|------------|
| [`tr-merged.m3u`](tr-merged.m3u) | Full lineup, 237 channels, TIAK rating order |
| [`tr-verified.m3u`](tr-verified.m3u) | 133 channels that passed the latest live check, order preserved |
| [`status.json`](status.json) | Raw probe results for all 237 entries |
| [`status.md`](status.md) | Human-readable probe table |

Sources merged: [iptv-org](https://github.com/iptv-org/iptv) TR, suphero TR,
the zek M3U gist, and Free-TV. Duplicate stream URLs were collapsed to the
first (highest-rated) occurrence.

## Latest probe

Every channel was checked one by one with `ffprobe` (10 workers, 12 s timeout,
2026-12-14, Turkey residential ISP):

| Result | Count |
|--------|-------|
| ok (video stream read) | 134 |
| error (HTTP 4xx/5xx, reset, invalid data) | 88 |
| timeout | 13 |
| no video track | 2 |

Notes:

- Geo-blocked channels (Show TV, TRT Spor, TRT 2, Disney Jr. and friends) often
  answer from Turkish networks even when they fail elsewhere, and vice versa.
- `mn-nl.mncdn.com` (blutv-origin) endpoints reset connections from many
  consumer ISPs; they can work from other networks.
- TRT EBA Ortaokul appeared twice with the same URL; the verified list keeps
  one copy.

## Use in ChannelDeck

On the TV or phone app, add a subscription with the raw URL of the wanted file:

```
https://raw.githubusercontent.com/AegeanWorks/tr-iptv/main/tr-verified.m3u
```

Channel numbers stay fixed while the provider keeps the list order, so
`1` is ATV, `2` is Kanal D, and so on, matching the directory numbering shown
in the app.

## Cold-Start Quick Reference

- **Runtime Prerequisites**: Python 3.10+ (standard library only); `ffprobe` on `PATH` for live stream probing.

- **Canonical Regression Shield Gate**:
```bash
python -m unittest discover -s tests
```

### Re-probing streams

```bash
python scripts/probe_playlist.py tr-merged.m3u --workers 10 --timeout 12 --json status.json
python scripts/make_verified_playlist.py tr-merged.m3u status.json tr-verified.m3u
```

## What's Inside

```text
tr-iptv/
├── .aikit/
├── assets/
├── scripts/
│   ├── make_verified_playlist.py
│   └── probe_playlist.py
├── tests/
│   └── test_playlists.py
├── .gitattributes
├── .gitignore
├── README.md
├── status.json
├── status.md
├── tr-merged.m3u
└── tr-verified.m3u
```

## Legal

Streams are index entries collected from public community playlists; this
repository only re-orders them. Rights belong to the respective broadcasters.
