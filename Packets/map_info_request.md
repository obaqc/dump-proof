# MapInfoRequestPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | MapInfoRequestPacket | CONFIRMED in archived registrar strings |
| Registry ID | 68 (`0x44`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14522aab0` |
| Metadata constant | `0x1DDD3566` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14522AAB0` | VA `0x14522aab0`; RVA `0x522AAB0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> If the server finds the map, it sends the data back. If it can't find the map, it creates it and sends the map and data back. 	(the map creation data packet and the map data packet are separate packets). 	The response from the server potentially has to load from disk, just an fyi. 	This packet is fired via map item tick, if the map data we have is invalid, or if the map is placed in an item frame.  	For Client Side Generation when we re-sample pixels from the Client's ChunkSource we need to inform the Server's map about 	these new pixels so that it can save them to LevelStorage. Use this packet to send to the Server the extra pixels

CONFIRMED text in the archived registrar extraction at `0x14522aab0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14522A210` | `../ida-packets.tsv`, string `0x1508171a3`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_14522C950` / `0x14522c950` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145325860` / `0x145325860` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145325C50` / `0x145325c50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14522D710` / `0x14522d710` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14522DD50` / `0x14522dd50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145326B00` / `0x145326b00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

No dedicated payload reflection record has been reliably matched in this page. This does not mean an empty payload.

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
56 48 81 EC A0 0 0 0 48 89 CE E8 90 1E 0 0 48 8D 4E 18 E8 97 AD F 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
