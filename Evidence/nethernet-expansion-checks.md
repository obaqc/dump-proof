# NetherNet expansion: artifact verification

2026-12-18. Reproduce: `python Evidence/verify-nethernet-proof.py`.

The checks validate saved IDA captures, cited operations, byte/name-table arithmetic and documentation targets. They do not execute the analyzed binary, authenticate a session or prove network interoperability.

## Checked complete assembly

| Function VA | Capture series | Instructions | Nonempty pages |
| --- | --- | --- | --- |
| `0x142371EA0` | expanded | 131 | 1 |
| `0x1423720E0` | expanded | 986 | 5 |
| `0x142963F50` | expanded | 23 | 1 |
| `0x142963FC0` | resumed | 140 | 1 |
| `0x1429641A0` | resumed | 25 | 1 |
| `0x142965E70` | expanded | 1,276 | 6 |
| `0x142967CE0` | resumed | 200 | 1 |
| `0x142968060` | resumed | 142 | 1 |
| `0x1429683B0` | resumed | 140 | 1 |
| `0x14296A6A0` | expanded | 118 | 1 |
| `0x14296CC60` | resumed | 247 | 2 |
| `0x142970920` | resumed | 1,739 | 8 |
| `0x142974550` | expanded | 1,944 | 9 |
| `0x1429770F0` | expanded | 218 | 1 |
| `0x142977420` | expanded | 139 | 1 |
| `0x142977630` | expanded | 281 | 2 |
| `0x142982800` | expanded | 316 | 2 |
| `0x142982C80` | expanded | 224 | 1 |
| `0x1429845A0` | expanded | 110 | 1 |
| `0x14298A060` | expanded | 143 | 1 |
| `0x14298A2E0` | expanded | 142 | 1 |
| `0x14298A6D0` | expanded | 113 | 1 |
| `0x14298A870` | expanded | 101 | 1 |
| `0x14298ACD0` | expanded | 153 | 1 |
| `0x14298AF20` | expanded | 313 | 2 |
| `0x14298B390` | expanded | 30 | 1 |
| `0x1429A6370` | resumed | 1,503 | 7 |
| `0x1429A80B0` | resumed | 886 | 4 |
| `0x1429AD2F0` | expanded | 220 | 1 |
| `0x1429AD6A0` | expanded | 189 | 1 |

**30 complete functions; 12,192 instructions.** Actual instruction-array lengths match reported page counts, offsets are contiguous, totals agree and final cursors are done.

## Explicit limits

- Prior expanded LAN dispatcher capture: 240/1,503 instructions, superseded by the complete resumed series.
- One empty out-of-range ordered-receive page is excluded; the offset-zero page already contains all 220 instructions.
- Earlier scoped retry samples contain initial interior-instruction entries; complete resumed sender/retry functions supersede those sample entries.
- Pseudocode-only functions and string/xref navigation are not counted as complete assembly investigations.
- Truncated pseudocode captures: `nethernet-expanded-function-142310840.md`.
- Public source types/enums, service schema/backend, channel creation options, identity-provider trust, LAN configuration defaults and final game-batch association remain open.
- PKCS#7 default selection is INFERRED; the generic finalizer's fill branch is observed but full reset/init/provider-state selection is not audited.

## Additional evidence checks

- Parsed 202 expanded/resumed fenced-JSON captures; checked 68 nonempty assembly pages, including the superseded partial dispatcher page.
- Matched 9 exact critical instructions plus size/deadline constants in saved complete assembly.
- Verified SHA256 descriptor type/output size, AES descriptors/type/block/key/IV sizes, numeric-object-name table stride/pointers, literal algorithm names and four socket wrapper table slots.
- Verified session/multiplexer/adapter base arithmetic, 244 distinct application registry entries, five separate LAN record pages, eight NetherNet pages and thirteen pre-edit document backups.

## Scope of changes

All seven pre-existing NetherNet pages were expanded/reconciled; Discovery.md and five separate LAN record pages were added. README, Architecture, Packets/Index, Functions/Index, Structures/Index and Evidence/Index were updated. Historical recipes remain qualified; the common LAN protocol-version field and session adapter arithmetic were corrected.

## Local links

PASS: 724 current Markdown documents, 1835 local link targets, zero missing targets. Historical backups are excluded because their copied relative links retain their original bases.
