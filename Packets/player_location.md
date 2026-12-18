# PlayerLocationPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PlayerLocationPacket | CONFIRMED in archived registrar strings |
| Registry ID | 326 (`0x146`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143af0550` |
| Metadata constant | `0xF4434B33` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143AF0550` | VA `0x143af0550`; RVA `0x3AF0550` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Sent by PlayerLocationSender when a player position changes beyond a certain angle.

CONFIRMED text in the archived registrar extraction at `0x143af0550`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143AEFA50` | `../ida-packets.tsv`, string `0x150817c98`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143AF1DB0` / `0x143af1db0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143C05240` / `0x143c05240` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143C05630` / `0x143c05630` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EEA5A0` / `0x141eea5a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AF4390` / `0x143af4390` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143C06440` / `0x143c06440` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143af1db0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| PlayerLocationPacketType | `0x1508c4d6d` | UNKNOWN |
| PLAYER_LOCATION_COORDINATES | `0x150b19302` | UNKNOWN |
| PLAYER_LOCATION_HIDE | `0x150b1ebad` | UNKNOWN |
| CoordinatesLocation | `0x15087a7b4` | UNKNOWN |
| Packet Type | `UNKNOWN` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| HiddenLocation | `0x15087a8f8` | UNKNOWN |
| PlayerLocationPacketPayload | `0x150905683` | UNKNOWN |
| Target Actor ID | `0x150b1fcc7` | UNKNOWN |
| Location | `0x15087ab60` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 50 18 0 0 48 8D 4E 18 E8 D7 4C 11 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
