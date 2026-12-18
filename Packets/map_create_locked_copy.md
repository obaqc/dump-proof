# MapCreateLockedCopyPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | MapCreateLockedCopyPacket | CONFIRMED in archived registrar strings |
| Registry ID | 131 (`0x83`) | CONFIRMED in archived `[cereal:packet]` registration at `0x145227e70` |
| Metadata constant | `0x2978BAF6` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_145227E70` | VA `0x145227e70`; RVA `0x5227E70` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> It sends the original map id and the new map id.  	On the server it follows a similar process to creating a new map, sends the data and the map info to the client.

CONFIRMED text in the archived registrar extraction at `0x145227e70`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_145227670` | `../ida-packets.tsv`, string `0x150817010`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_14A0C4400` / `0x14a0c4400` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14531ECC0` / `0x14531ecc0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145321C10` / `0x145321c10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1453228E0` / `0x1453228e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145323370` / `0x145323370` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14531FCB0` / `0x14531fcb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1453200A0` / `0x1453200a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145229880` / `0x145229880` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145229EC0` / `0x145229ec0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145320F50` / `0x145320f50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_145227e70`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| MapCreateLockedCopyPacketPayload | `0x150904bdb` | UNKNOWN |
| Original Map Id | `0x15090bbf8` | UNKNOWN |
| New Map Id | `0x15090bbed` | UNKNOWN |
| MapCreateLockedCopyPacket | `0x150817010` | UNKNOWN |
| [cereal:packet] | `0x15095282a` | UNKNOWN |
| [cereal:packet_details] | `0x15095f4b2` | UNKNOWN |
|  	It sends the original map id and the new map id.  	On the server it follows a similar process to creating a new map, sends the data and the map info to the client. 	 | `0x150bbb6b6` | UNKNOWN |
|  	It sends the original map id and th | `UNKNOWN` | UNKNOWN |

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
56 57 48 81 EC A8 0 0 0 48 89 CE E8 7F C5 E9 4 48 8D 7E 18 48 89 F9 E8 33 6E F 0 81 78 60
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
