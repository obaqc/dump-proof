# Documentation artifact checks — 2026-12-17

Scope: files under `Proof`, excluding `Evidence/Backups`. Source evidence remains the IDA database `Windows Client 26.70.i64`, session `ab1c78d6`. These local checks do not establish binary correctness, server handling, accepted credentials/skins or interoperability. The Minecraft binary was not executed.

| Check | Result |
| --- | --- |
| Individual packet pages, excluding packet index/catalog | 244 |
| Registry rows and unique registry IDs in packet index | 244 rows, 244 unique IDs |
| Relative Markdown links outside fenced code | No broken local targets found at verification |
| Core code byte patterns compared with original IDA JSON | All 17 rows have 32 bytes and exactly match `core-function-bytes.md` |
| JavaScript snippets parsed | Three snippets passed syntax checks |
| Connection-request construction fixtures | Two passed: nonempty and empty second payload; checked LE lengths, exact byte slices, total size and a multibyte UTF-8 input |
| Identity subset behavior | Four checks passed: safe integer representation, omitted/present optional user ID and unsafe-integer rejection |
| Skin construction behavior | Seven checks passed: padded Base64 fixture, empty cape, fractional frames, animation bytes, empty persona array and exact `SkinId` spelling |
| Capture JSON/assembly integrity scan | Found two limited captures: truncated registrar decompiler body and first registrar assembly capture retaining 10 of 2000 reported lines; preserved and superseded by complete paginated assembly |

Commands used Node's local filesystem, parser and `node:assert/strict`; the example bodies were extracted from the Markdown and executed using placeholder values and tiny in-memory buffers. No network service was contacted for example verification. No automated test asserting a guessed packet schema was added.

The legacy registrar captures and their superseding full capture are explicitly identified in [Index.md](Index.md). Full assembly paging checks compare actual returned line-array length with `instruction_count`, require a progressing cursor and finish at `done:true`; the complete capture does not rely on a completion flag alone.
