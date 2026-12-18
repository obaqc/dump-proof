# Evidence ledger

Database: `Windows Client 26.70.i64`, adopted GUI session `ab1c78d6` on 2026-12-17. Earlier captures under `../ida-dump/` identify session `a3b56f89`. Session IDs are tool handles, not build identifiers. The whole-image survey timed out this session; the existing base `0x140000000` is used provisionally for RVA arithmetic pending an independent metadata check.

CONFIRMED means directly observed in the cited disassembly, pseudocode, bytes or cross-reference. INFERRED means an interpretation supported by those observations. UNKNOWN means the required path or type has not been established. Decompiler types remain recovered approximations, even when quoted verbatim.

| Capture | Contents | Status |
| --- | --- | --- |
| [login-xrefs.md](login-xrefs.md) | Name getter and registrar incoming xrefs | Live IDA capture |
| [login-patterns.md](login-patterns.md) | IDA-generated masked byte patterns | Live capture; uniqueness concerns the current database only |
| [login-vtable-bytes.md](login-vtable-bytes.md) | Pointer region near Login name getter and previously unrendered skin keys | Live raw bytes |
| [skin-json.md](skin-json.md) | Full `sub_140E07AC0` pseudocode and referenced symbols | Live capture; JSON construction, not a packet wire writer |
| [json-string-constructor.md](json-string-constructor.md) | `sub_140001560` string copying | Live pseudocode |
| [json-unsigned-constructor.md](json-unsigned-constructor.md) | `sub_1400014A0` unsigned number construction | Live pseudocode |
| [skin-byte-encoder.md](skin-byte-encoder.md) | `sub_141DC6360` three-byte to four-character encoding | Live pseudocode; alphabet needs verification |
| `../ida-dump/registrars-0.json` through `registrars-3.json` | 244 historical packet registration records | Archived extraction; not all individually re-audited this session |
| `../ida-dump/payloads-*.json`, `biome-*.json` | Reflection strings, calls and addresses | Archived extraction; string order does not establish wire order |

Backups made before edits are in [Backups/2026-12-17-start](Backups/2026-12-17-start/). No claim here establishes authenticated server interoperability.
