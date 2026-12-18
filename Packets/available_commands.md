# AvailableCommandsPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | AvailableCommandsPacket | CONFIRMED in archived registrar strings |
| Registry ID | 76 (`0x4C`) | CONFIRMED in archived `[cereal:packet]` registration at `0x1445a2700` |
| Metadata constant | `0x9D036AEE` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_1445A2700` | VA `0x1445a2700`; RVA `0x45A2700` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1445A1BF0` | `../ida-packets.tsv`, string `0x15081790a`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1445A3F10` / `0x1445a3f10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14470BFF0` / `0x14470bff0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14470C480` / `0x14470c480` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1445A5090` / `0x1445a5090` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14470D1D0` / `0x14470d1d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1445a3f10`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| AvailableCommandsPacketPayload | `0x1509053f6` | UNKNOWN |
| Enum Values | `0x15083522a` | UNKNOWN |
| Chained Subcommand Values | `0x150835250` | UNKNOWN |
| Post Fixes | `0x1508345b1` | UNKNOWN |
| Enum Data | `0x15091f5be` | UNKNOWN |
| Chained Subcommand Data | `0x15091f649` | UNKNOWN |
| Commands | `0x15083c738` | UNKNOWN |
| Soft Enums | `0x15082d3d4` | UNKNOWN |
| Constraints | `0x15081f73c` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 D7 98 16 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
