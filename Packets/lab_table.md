# LabTablePacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | LabTablePacket | CONFIRMED in archived registrar strings |
| Registry ID | 109 (`0x6D`) | CONFIRMED in archived `[cereal:packet]` registration at `0x1451eb1e0` |
| Metadata constant | `0xAB1FE570` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_1451EB1E0` | VA `0x1451eb1e0`; RVA `0x51EB1E0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> The packet can be fired from the client through the UI or from the server during updates.

CONFIRMED text in the archived registrar extraction at `0x1451eb1e0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1451EA990` | `../ida-packets.tsv`, string `0x150818386`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1451ED290` / `0x1451ed290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1452737B0` / `0x1452737b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145273BA0` / `0x145273ba0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1451EE360` / `0x1451ee360` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1451EE9A0` / `0x1451ee9a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145274A50` / `0x145274a50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1451ed290`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| LabTablePacketPayload | `0x150905c87` | UNKNOWN |
| LabTablePacketPayload::Type | `0x1508c61fd` | UNKNOWN |
| StartCombine | `0x1508c831e` | UNKNOWN |
| StartReaction | `0x150875a7c` | UNKNOWN |
| Reset | `0x150815dde` | UNKNOWN |
| Type | `0x1508c6608` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| Reaction | `0x150875a91` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 A0 20 0 0 48 8D 4E 18 E8 B7 85 8 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
