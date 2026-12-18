# ActorPickRequestPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ActorPickRequestPacket | CONFIRMED in archived registrar strings |
| Registry ID | 35 (`0x23`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14456c2d0` |
| Metadata constant | `0xD256278C` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14456C2D0` | VA `0x14456c2d0`; RVA `0x456C2D0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14456BAA0` | `../ida-packets.tsv`, string `0x150817208`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_144690290` / `0x144690290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144693130` / `0x144693130` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144693E00` / `0x144693e00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144694890` / `0x144694890` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144694E90` / `0x144694e90` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144691270` / `0x144691270` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144691660` / `0x144691660` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14456DE00` / `0x14456de00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144692470` / `0x144692470` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_14456c2d0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ActorPickRequestPacketPayload | `0x150904da7` | UNKNOWN |
| Actor ID | `0x150b1fcf0` | UNKNOWN |
| Max Slots | `0x15081f10d` | UNKNOWN |
| With Data | `0x15091f60b` | UNKNOWN |
| ActorPickRequestPacket | `0x150817208` | UNKNOWN |
| [cereal:packet] | `0x15095282a` | UNKNOWN |
| [cereal:packet_details] | `0x15095f4b2` | UNKNOWN |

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
56 57 48 81 EC A8 0 0 0 48 89 CE 48 8D 79 18 48 89 F9 E8 A8 3F 12 0 81 78 60 70 58 C2 D4 75
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
