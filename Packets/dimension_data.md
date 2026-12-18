# DimensionDataPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | DimensionDataPacket | CONFIRMED in archived registrar strings |
| Registry ID | 180 (`0xB4`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14434b2a0` |
| Metadata constant | `0x37C35D87` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14434B2A0` | VA `0x14434b2a0`; RVA `0x434B2A0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Contains dimension definition data including height bounds and generator type for each dimension.

CONFIRMED text in the archived registrar extraction at `0x14434b2a0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14434AAD0` | `../ida-packets.tsv`, string `0x150818781`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_14434D0C0` / `0x14434d0c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443FF190` / `0x1443ff190` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443FF590` / `0x1443ff590` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14434FF10` / `0x14434ff10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144350550` / `0x144350550` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144400440` / `0x144400440` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_14434d0c0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| DimensionDefinition | `0x150872998` | UNKNOWN |
| Minimum Y | `0x150b16958` | UNKNOWN |
| Height Range | `0x1508dd50f` | UNKNOWN |
| Generator Type | `0x1508c6388` | UNKNOWN |
| Dimension Type | `0x1508c647b` | UNKNOWN |
| Pack Id | `0x15090bcd8` | UNKNOWN |
| Cloud Height | `0x15081418e` | UNKNOWN |
| Render Clouds | `0x15083b702` | UNKNOWN |
| DimensionDataPacketPayload | `0x150906005` | UNKNOWN |
| ions | `UNKNOWN` | UNKNOWN |
| Definitions | `UNKNOWN` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 10 1E 0 0 48 8D 4E 18 E8 D7 3E B 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
