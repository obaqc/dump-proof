# LevelSoundEventPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | LevelSoundEventPacket | CONFIRMED in archived registrar strings |
| Registry ID | 123 (`0x7B`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14521ac80` |
| Metadata constant | `0xE03DCD4C` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14521AC80` | VA `0x14521ac80`; RVA `0x521AC80` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Most sounds get launched on server and replicated to clients, but a handful of player initiated sounds are launched on their client and replicated through the network. 	(In most of the codebase 'Event' means telemetry events; this is not the case here, this is how sounds get replicated across the network in vanilla.) 	With support for custom entities. Entity Id is a string and Event Id is an integer.

CONFIRMED text in the archived registrar extraction at `0x14521ac80`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14521A1C0` | `../ida-packets.tsv`, string `0x15081743f`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_14521E0F0` / `0x14521e0f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145303330` / `0x145303330` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145303750` / `0x145303750` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14521F190` / `0x14521f190` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14521F7D0` / `0x14521f7d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145304630` / `0x145304630` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_14521e0f0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| LevelSoundEventPacketPayload | `0x150904f03` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| Data | `0x15091f666` | UNKNOWN |
| Actor Identifier | `0x150851c60` | UNKNOWN |
| Is Baby | `0x1507eec67` | UNKNOWN |
| Actor Unique Id | `0x15090bcf1` | UNKNOWN |
| Fire At Position | `0x1508721ce` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 60 34 0 0 48 8D 4E 18 E8 97 86 E 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
