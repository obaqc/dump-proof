# MobArmorEquipmentPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | MobArmorEquipmentPacket | CONFIRMED in archived registrar strings |
| Registry ID | 32 (`0x20`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14522f680` |
| Metadata constant | `0x2D4CF03C` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14522F680` | VA `0x14522f680`; RVA `0x522F680` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> This is related to MobEquipmentPackets, but armor specifically and passes ALL equipment changes at once instead of one slot at a time.

CONFIRMED text in the archived registrar extraction at `0x14522f680`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14522EE40` | `../ida-packets.tsv`, string `0x1508174ca`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_145232230` / `0x145232230` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14532FBB0` / `0x14532fbb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14532FF20` / `0x14532ff20` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1452323D0` / `0x1452323d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145232A10` / `0x145232a10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145330D20` / `0x145330d20` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_145232230`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| MobArmorEquipmentPacketPayload | `0x150904fb1` | UNKNOWN |
| Target Runtime ID | `0x150b1ff12` | UNKNOWN |
| Head | `0x150909865` | UNKNOWN |
| Torso | `0x150866327` | UNKNOWN |
| Legs | `0x150833e8f` | UNKNOWN |
| Feet | `0x1508190e5` | UNKNOWN |
| Body | `0x1507ee055` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 A0 2B 0 0 48 8D 4E 18 E8 17 5 10 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
