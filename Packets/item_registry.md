# ItemRegistryPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ItemRegistryPacket | CONFIRMED in archived registrar strings |
| Registry ID | 162 (`0xA2`) | CONFIRMED in archived `[cereal:packet]` registration at `0x144399ec0` |
| Metadata constant | `0x1AB67331` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_144399EC0` | VA `0x144399ec0`; RVA `0x4399EC0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> This packet needs to be sent immediately after the StartGamePacket for primary clients.

CONFIRMED text in the archived registrar extraction at `0x144399ec0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_144399580` | `../ida-packets.tsv`, string `0x150816fe7`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_14439C320` / `0x14439c320` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1444A65A0` / `0x1444a65a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1444A69A0` / `0x1444a69a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14439D920` / `0x14439d920` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14439DF60` / `0x14439df60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1444A7850` / `0x1444a7850` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_14439c320`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ItemRegistryPacketPayload | `0x150904ba4` | UNKNOWN |
| ItemData | `0x15091e6af` | UNKNOWN |
| Item Name | `0x1508d07c0` | UNKNOWN |
| Item Id | `0x15090bcb4` | UNKNOWN |
| Is Component Based | `0x1508f9640` | UNKNOWN |
| Item Version | `0x15087cc7b` | UNKNOWN |
| Item Component Data | `0x15091f4e0` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 50 24 0 0 48 8D 4E 18 E8 C7 C6 10 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
