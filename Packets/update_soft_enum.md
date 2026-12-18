# UpdateSoftEnumPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | UpdateSoftEnumPacket | CONFIRMED in archived registrar strings |
| Registry ID | 114 (`0x72`) | CONFIRMED in archived `[cereal:packet]` registration at `0x1460b2650` |
| Metadata constant | `0x8186AFAD` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_1460B2650` | VA `0x1460b2650`; RVA `0x60B2650` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> This allows someone to sync between server and client tags and enums on mobs or on the level.

CONFIRMED text in the archived registrar extraction at `0x1460b2650`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1460B1CB0` | `../ida-packets.tsv`, string `0x150817da2`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1460B44C0` / `0x1460b44c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1461B3350` / `0x1461b3350` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1461B3730` / `0x1461b3730` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460B56D0` / `0x1460b56d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460B5D10` / `0x1460b5d10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1461B45C0` / `0x1461b45c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1460b44c0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SoftEnumUpdateType | `0x1508c5b93` | UNKNOWN |
| Remove | `0x1508b1a8a` | UNKNOWN |
| Replace | `0x1508ea855` | UNKNOWN |
| UpdateSoftEnumPacketPayload | `0x150905715` | UNKNOWN |
| Enum Name | `0x1508d07a4` | UNKNOWN |
| Values | `UNKNOWN` | UNKNOWN |
| Update Type | `0x1508c6505` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 60 1E 0 0 48 8D 4E 18 E8 E7 C 10 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
