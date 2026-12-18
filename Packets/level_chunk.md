# LevelChunkPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | LevelChunkPacket | CONFIRMED in archived registrar strings |
| Registry ID | 58 (`0x3A`) | CONFIRMED in archived `[cereal:packet]` registration at `0x145210d30` |
| Metadata constant | `0x18BF6AE2` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_145210D30` | VA `0x145210d30`; RVA `0x5210D30` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Used to start a chunk transaction.

CONFIRMED text in the archived registrar extraction at `0x145210d30`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Outgoing call from registrar | `sub_145212580` / `0x145212580` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1452EC3C0` / `0x1452ec3c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1452EC7B0` / `0x1452ec7b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145213E50` / `0x145213e50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145214490` / `0x145214490` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1452ED650` / `0x1452ed650` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_145212580`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| LevelChunkPacketPayload SubChunkMetadata | `0x15091c86e` | UNKNOWN |
| LevelChunkPacketPayload SubChunkMetadat | `UNKNOWN` | UNKNOWN |
| LevelChunkPacketPayload | `0x1509057ba` | UNKNOWN |
| Chunk Position | `0x1508721fa` | UNKNOWN |
| Dimension Id | `0x15090bc61` | UNKNOWN |
| Sub-chunks Count | `0x150807e8e` | UNKNOWN |
| Client Request SubChunk Limit | `0x15081204f` | UNKNOWN |
| Cache Enabled | `0x150900195` | UNKNOWN |
| Cache Metadata | `0x15091ca4b` | UNKNOWN |
| Serialized Chunk Data | `0x15091f5e0` | UNKNOWN |
| Is Client Biome Update | `0x1508babc6` | UNKNOWN |

## Serialization, deserialization and handling

| Requested detail | Status |
| --- | --- |
| Exact field order and byte encoding | UNKNOWN; no verified wire implementation attached to this record |
| Conditional / optional fields | UNKNOWN; reflection string presence is insufficient |
| Defaults and validation | UNKNOWN; requires constructors and reader branches |
| Packet dispatch and server-side handling | UNKNOWN; no handler assigned merely from registrar references |
| Example packet structure | No wire example yet; the field inventory above is research metadata only |
| C/C++ signature, parameter types, calling convention | UNKNOWN until individually decompiled; `sub_` label is the original IDA name |

## Exact byte pattern

AMD64 function-entry bytes captured from IDA. This is a code-search pattern, not a packet signature on the network. No uniqueness or cross-build stability is claimed.

```text
56 48 81 EC A0 0 0 0 48 89 CE E8 40 18 0 0 48 8D 4E 18 E8 77 B6 D 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
