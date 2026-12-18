# AddPlayerPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | AddPlayerPacket | CONFIRMED in archived registrar strings |
| Registry ID | 12 (`0xC`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14457ecf0` |
| Metadata constant | `0xBDB0B035` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14457ECF0` | VA `0x14457ecf0`; RVA `0x457ECF0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> A new player joins the game; the server sends this packet to the other players.

CONFIRMED text in the archived registrar extraction at `0x14457ecf0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14457E1D0` | `../ida-packets.tsv`, string `0x1508179b7`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_144580500` / `0x144580500` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446BE3A0` / `0x1446be3a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446BE710` / `0x1446be710` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144582230` / `0x144582230` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144582870` / `0x144582870` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446BF510` / `0x1446bf510` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_144580500`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| AddPlayerPacketPayload | `0x150905477` | UNKNOWN |
| UUID | `0x150b1f9b4` | UNKNOWN |
| Player Name | `0x1508d06cf` | UNKNOWN |
| Target Runtime ID | `0x150b1ff12` | UNKNOWN |
| Platform Chat Id | `0x15090bb8f` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| Velocity | `UNKNOWN` | UNKNOWN |
| Rotation | `0x150877353` | UNKNOWN |
| Y-Head Rotation | `0x150877327` | UNKNOWN |
| Player Game Type | `0x1508c6566` | UNKNOWN |
| Entity Data | `0x15091f488` | UNKNOWN |
| Abilities Data | `0x15091f541` | UNKNOWN |
| Actor Links | `0x15083058d` | UNKNOWN |
| Passenger Block Data | `0x15091f5f6` | UNKNOWN |
| Device Id | `0x15090bd87` | UNKNOWN |
| Build Platform | `0x1508869e2` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 97 F6 13 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
