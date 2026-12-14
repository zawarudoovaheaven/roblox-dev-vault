# Note spec (for every note in this vault)

Vault root: the folder that contains `_meta`. Every note that exists is listed in `_meta\manifest.tsv` (folder, title, type, scope). File = `<folder>\<title>.md`.

## Frontmatter (exact shape)
```yaml
---
aliases: [Human Readable Name, other common name]
tags:
  - roblox-dev
  - <category>/<subcategory>
type: <type from manifest>
last_updated: 2026-12-12
status: complete
---
```
Category tags by folder: 01 `luau/...`, 02 `engine/...`, 03 `networking/...` or `security/...`, 04 `ui/...`, 05 `toolchain/...` or `framework/...`, 06 `systems/...`, 07 `performance/...`, 08 `monetization/...` or `compliance/...`, 09 `community/...`. Subcategory = short kebab-case (e.g. `luau/type-system`). One or two category tags.

## Body
```
# <Title with spaces instead of underscores>
> One-sentence summary.

Up: [[<folder MOC>]]

## Overview
## How it works        (or "Key API" for api notes, "Pattern" for code-pattern)
## Example             (Luau code block, ```lua, idiomatic, correct, typed where natural; skip only for pure-concept notes)
## Gotchas and best practices   (bullets; the stuff a senior dev knows)
## Related
- [[Other_Note]] — one clause on how it relates
```
Folder MOCs: 01 MOC_Luau_Core, 02 MOC_Engine_DataModel, 03 MOC_Networking_Security, 04 MOC_UI_UX, 05 MOC_Frameworks_Toolchain, 06 MOC_Game_Systems, 07 MOC_Performance, 08 MOC_Monetization_Compliance, 09 MOC_Resource_Hub.

## Links (hard rules)
- Link ONLY to titles in the manifest, written exactly: `[[Buffer_Library]]`. Display text is fine: `[[Buffer_Library|buffers]]`. Never invent a title.
- 8 to 15 distinct note links per note (the Up MOC link counts), at least 3 of them inline in the prose, and at least 2 pointing to notes in OTHER folders.
- Cross-link generously to notes in other folders that genuinely relate (e.g. Bitpacking -> Bitwise_Operators, Buffer_Library, Network_Bandwidth_Budget, Zap_and_Blink_IDL).

## Content quality
- Length 250-600 words. Dense, practical, senior-level. No filler intros.
- Be accurate. If a detail (exact limit, number, release state) may have changed, say "check current docs" rather than guessing. Do not invent URLs, version numbers, DevForum thread titles or quotes. Allowed URLs: https://create.roblox.com/docs , https://luau.org , https://devforum.roblox.com , https://github.com/luau-lang .
- Mark legacy or archived things honestly (Roact -> React-Lua, ProfileService -> ProfileStore, Knit archived, wait()/spawn() -> task library, BodyMovers -> constraints).
- `forum-archive` notes are synthesized community consensus, not quotes; say so in one line.
- UTF-8, no emoji.
