# Decisions

Why this project is built the way it is, oldest first. One entry per decision that changes a
contract, a dependency, a data format or the architecture; IDs are consecutive and never reused.

<!-- Entry format:
### ADR-NNN: <decision in one line>
- **Date**: YYYY-MM-DD
- **Status**: Accepted
- **Context**: <what forced the decision>
- **Decision**: <what was decided>
- **Consequences**: <what follows, including what it costs>
-->

### ADR-001: Use MIT for tooling and CC0-1.0 for playlist data instead of AL-1.1
- **Date**: 2026-12-15
- **Status**: Accepted
- **Context**: tr-iptv aggregates public community IPTV stream links ordered by TIAK ratings. Applying AL-1.1 and COMMERCIAL.md across the repository implies commercial licensing over third-party broadcast stream indexes.
- **Decision**: License original scripts, tests, and brand assets under MIT, dedicate playlist and probe index files (tr-merged.m3u, tr-verified.m3u, status.json, status.md) to the public domain under CC0-1.0 via REUSE.toml, and remove COMMERCIAL.md.
- **Consequences**: Broadcasters retain all rights to streams, community users and GPL apps such as ChannelDeck can use and share the playlists freely, and no commercial license is offered for stream indexes.
