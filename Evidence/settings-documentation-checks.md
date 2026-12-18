# RequestNetworkSettings documentation checks

Generated 2026-12-18. Database: `Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`. Provisional base `0x140000000` remains independently unconfirmed.

Checks compare local documentation with saved read-only IDA captures. They do not establish a live send path, runtime handler registration, response identity, cryptographic policy or successful server/Realm interoperability.

| Check | Result |
| --- | --- |
| Complete assembly chains | PASS: 9 functions; 2093 instructions; actual lengths, cursors and unique addresses agree |
| Settings JSON captures | PASS: 21 parse successfully; zero explicit tool truncation markers |
| Identity, tables and factory branch | PASS: literal, packet slots, dispatch/server slot, distinct output interfaces, signed switch entry and call displacement agree |
| Packet-specific patterns | PASS: both 32-byte AMD64 entries match captured bytes; fixed-byte masks documented |
| Payload JavaScript | PASS: Node syntax, 2259 bytes, signed boundary round trips and example API range checks pass; no binary/network execution |
| Inventory and backup | PASS: 244 registry packet pages preserved; 9 documents backed up before settings edits |
| Current Markdown links and edited headings | PASS: 471 current files including this report; zero missing local targets; no empty headings in reviewed architecture/structure/evidence/analysis pages |

Checked complete functions:

| Function | Actual instructions |
| --- | --- |
| Factory | 53 |
| Reader | 609 |
| Wrapper | 211 |
| Writer entry | 50 |
| Dispatch adapter | 6 |
| Local outgoing caller | 58 |
| Independent output primitive | 45 |
| Compatible server handler | 324 |
| Network constructor | 737 |

Captures were inspected through actual instruction arrays, not declared counts alone. Exploratory names do not assign roles: `settings-writer-assembly-0.md` contains reflection-context setup, and `settings-serialization-method.md` includes a state method plus the constructor tail. The corrected switch entry is `0x1503BDB8C`; an earlier exploratory read at `0x1503BDA8C` is excluded from case-193 evidence.

The concrete BE32 output primitive and stream-table installation are independent facts; the actual packet output-argument association remains UNKNOWN. No `RealIntel` or IDB modification was performed.
