# Exact code entry bytes

CONFIRMED raw observations from `Windows Client 26.70.i64`, session `ab1c78d6`, AMD64. [Original capture](../Evidence/core-function-bytes.md). Each row contains the first 32 bytes at its VA, normalized to two-digit hex. Provisional RVA is `VA - 0x140000000`; see [function index](Index.md). Entries may end inside an instruction.

Mask for every row: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`. Each `x` fixes one byte; there are no wildcard positions in these exact observations. This is not a uniqueness or cross-build stability claim. In particular, the two read primitives at `0x141034980` and `0x141110730` have identical first 32 bytes. [Separately generated wildcard patterns](../Evidence/login-patterns.md) are retained with their original per-result status.

| Function VA | Exact bytes |
| --- | --- |
| `0x1452244C0` | `55 41 57 41 56 56 57 53 48 83 EC 68 48 8D 6C 24 60 48 C7 45 00 FE FF FF FF 4D 89 CE 4C 89 C3 48` |
| `0x145225120` | `55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC D8 02 00 00 48 8D AC 24 80 00 00 00 0F 29 B5 40 02` |
| `0x140E014E0` | `55 56 57 48 81 EC 50 01 00 00 48 8D AC 24 80 00 00 00 48 C7 85 C8 00 00 00 FE FF FF FF 48 89 CF` |
| `0x140E01A50` | `55 41 57 41 56 56 57 53 48 81 EC F8 00 00 00 48 8D AC 24 80 00 00 00 48 C7 45 70 FE FF FF FF 48` |
| `0x140E07AC0` | `55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC F8 00 00 00 48 8D AC 24 80 00 00 00 48 C7 45 70 FE` |
| `0x140E09690` | `55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC 88 01 00 00 48 8D AC 24 80 00 00 00 0F 29 B5 F0 00` |
| `0x140E16830` | `55 41 56 56 57 53 48 81 EC C0 01 00 00 48 8D AC 24 80 00 00 00 48 C7 85 38 01 00 00 FE FF FF FF` |
| `0x141033C60` | `48 83 EC 38 48 8B 05 15 16 89 12 48 31 E0 48 89 44 24 30 89 54 24 2C 48 8B 01 48 8B 40 48 48 8D` |
| `0x141034980` | `55 41 56 56 57 53 48 81 EC 30 01 00 00 48 8D AC 24 80 00 00 00 0F 29 B5 A0 00 00 00 48 C7 85 98` |
| `0x141034F60` | `55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC 28 02 00 00 48 8D AC 24 80 00 00 00 48 C7 85 A0 01` |
| `0x141110730` | `55 41 56 56 57 53 48 81 EC 30 01 00 00 48 8D AC 24 80 00 00 00 0F 29 B5 A0 00 00 00 48 C7 85 98` |
| `0x141112350` | `55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC 98 01 00 00 48 8D AC 24 80 00 00 00 0F 29 B5 00 01` |
| `0x141113010` | `55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC B8 02 00 00 48 8D AC 24 80 00 00 00 48 C7 85 30 02` |
| `0x141DC6360` | `55 41 57 41 56 41 55 41 54 56 57 53 48 83 EC 68 48 8D 6C 24 60 48 C7 45 00 FE FF FF FF 44 88 4D` |
| `0x143564FF0` | `55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC 98 00 00 00 48 8D AC 24 80 00 00 00 48 C7 45 10 FE` |
| `0x142319A80` | `55 56 57 48 83 EC 50 48 8D 6C 24 50 48 C7 45 F8 FE FF FF FF 4C 89 45 E8 48 C7 41 10 03 00 00 00` |
| `0x142319CF0` | `55 41 57 41 56 56 57 53 48 81 EC C8 00 00 00 48 8D AC 24 80 00 00 00 48 C7 45 40 FE FF FF FF 4C` |

Follow-up exact 32-byte entries from [dispatch bytes](../Evidence/packet-dispatch-bytes-and-xrefs.md), with the same mask `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` and the same limits above. RVAs and recovered prototypes are in [Index.md](Index.md).

| Function VA | Exact bytes |
| --- | --- |
| `0x142B65520` | `56 48 83 EC 20 48 89 CE 81 FA 70 01 00 00 77 12 89 D0 48 8D 0D 4F 83 85 0D 48 63 04 81 48 01 C8` |
| `0x142B6C910` | `55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC 58 05 00 00 48 8D AC 24 80 00 00 00 0F 29 B5 C0 04` |
| `0x142B96330` | `48 83 EC 38 4C 89 C1 48 8B 05 42 EF D2 10 48 31 E0 48 89 44 24 30 49 8B 01 0F 57 C0 0F 29 44 24` |
| `0x14110F1F0` | `55 56 57 53 48 81 EC 18 01 00 00 48 8D AC 24 80 00 00 00 48 C7 85 90 00 00 00 FE FF FF FF 48 89` |
