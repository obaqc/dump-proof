# MovePlayerPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | MovePlayerPacket | CONFIRMED in archived registrar strings |
| Registry ID | 19 (`0x13`) | CONFIRMED in archived `[cereal:packet]` registration at `0x145250790` |
| Metadata constant | `0x1307E655` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_145250790` | VA `0x145250790`; RVA `0x5250790` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Outgoing call from registrar | `sub_1452520A0` / `0x1452520a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1453687D0` / `0x1453687d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145368BD0` / `0x145368bd0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145253A00` / `0x145253a00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1453699F0` / `0x1453699f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1452520a0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| MovePlayerTeleportData | `0x15091dc87` | UNKNOWN |
| Source Actor Type | `0x1508c6358` | UNKNOWN |
| MovePlayerPacketPayload | `0x15090545f` | UNKNOWN |
| Player Runtime ID | `0x150b1ff3c` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| Rotation | `0x150877353` | UNKNOWN |
| Y-Head Rotation | `0x150877327` | UNKNOWN |
| Position Mode | `0x1508e4c07` | UNKNOWN |
| On Ground | `0x1508ed963` | UNKNOWN |
| Riding Runtime ID | `0x150b1ff6f` | UNKNOWN |
| Teleport Data | `0x15091f4c7` | UNKNOWN |
| Tick | `UNKNOWN` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 19 0 0 48 8D 4E 18 E8 27 80 11 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
