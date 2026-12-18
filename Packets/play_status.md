# PlayStatusPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PlayStatusPacket | CONFIRMED in archived registrar strings |
| Registry ID | 2 (`0x2`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143ab85d0` |
| Metadata constant | `0x757515E1` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143AB85D0` | VA `0x143ab85d0`; RVA `0x3AB85D0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Used after the Server handles a Login or (Sub)Client Authentication Packet 	If everything is good, then it sends this packet to the client to finish the handshake. 	If everything is not good, it terminates the connection.

CONFIRMED text in the archived registrar extraction at `0x143ab85d0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143AB7DF0` | `../ida-packets.tsv`, string `0x1508175e5`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143ABA900` / `0x143aba900` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B77210` / `0x143b77210` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B7E9A0` / `0x143b7e9a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B7F670` / `0x143b7f670` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B80420` / `0x143b80420` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B781E0` / `0x143b781e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B785C0` / `0x143b785c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AB9F80` / `0x143ab9f80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143ABA5C0` / `0x143aba5c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B79470` / `0x143b79470` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143ab85d0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| PlayStatusPacketPayload | `0x1509050df` | UNKNOWN |
| Status | `0x15081d9a3` | UNKNOWN |
| PlayStatusPacket | `0x1508175e5` | UNKNOWN |
| [cereal:packet] | `0x15095282a` | UNKNOWN |
| [cereal:packet_details] | `0x15095f4b2` | UNKNOWN |
|  	Used after the Server handles a Login or (Sub)Client Authentication Packet 	If everything is good, then it sends this packet to the client to finish the handshake. 	If everything is not good, it terminates the connection. 	 | `0x150bbbe5e` | UNKNOWN |
|  	Used after the Server handles a Log | `UNKNOWN` | UNKNOWN |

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
56 57 48 81 EC A8 0 0 0 48 89 CE E8 1F 23 0 0 48 8D 7E 18 48 89 F9 E8 23 EC B 0 81 78 60
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
