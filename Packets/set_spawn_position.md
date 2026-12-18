# SetSpawnPositionPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | SetSpawnPositionPacket | CONFIRMED in archived registrar strings |
| Registry ID | 43 (`0x2B`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146ace2d0` |
| Metadata constant | `0xDE58B68D` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146ACE2D0` | VA `0x146ace2d0`; RVA `0x6ACE2D0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> see RespawnPacket

CONFIRMED text in the archived registrar extraction at `0x146ace2d0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146ACDA30` | `../ida-packets.tsv`, string `0x150817b9c`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146AD03B0` / `0x146ad03b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BB5700` / `0x146bb5700` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BB5B00` / `0x146bb5b00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EEF690` / `0x141eef690` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146AD13D0` / `0x146ad13d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BB6920` / `0x146bb6920` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146ad03b0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SpawnPositionType | `0x1508c5359` | UNKNOWN |
| PlayerRespawn | `0x15086a23b` | UNKNOWN |
| SetSpawnPositionPacketPayload | `0x1509055b9` | UNKNOWN |
| Spawn Position Type | `0x1508c6405` | UNKNOWN |
| Block Position | `0x150872230` | UNKNOWN |
| Dimension type | `0x1508c3fb4` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 D0 20 0 0 48 8D 4E 18 E8 17 74 E 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
