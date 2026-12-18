# NpcRequestPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | NpcRequestPacket | CONFIRMED in archived registrar strings |
| Registry ID | 98 (`0x62`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143a97650` |
| Metadata constant | `0xE14BD50D` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143A97650` | VA `0x143a97650`; RVA `0x3A97650` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> A request is made from the client during an interaction with an NPC then the request is processed by the server.  	Actor MUST have the NPCComponent to be handled.  	We currently only use this for EDU, but the goal was to expose the NPC Component to creators.

CONFIRMED text in the archived registrar extraction at `0x143a97650`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143A96D70` | `../ida-packets.tsv`, string `0x150817262`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143A99AF0` / `0x143a99af0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B30A50` / `0x143b30a50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B30E40` / `0x143b30e40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143A9BF10` / `0x143a9bf10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143A9C550` / `0x143a9c550` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B31CE0` / `0x143b31ce0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143a99af0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| NpcRequestPacketPayload RequestType | `0x1508c49cb` | UNKNOWN |
| SetActions | `0x15082bc0a` | UNKNOWN |
| ExecuteAction | `0x1508762ee` | UNKNOWN |
| ExecuteClosingCommands | `0x15083c6d4` | UNKNOWN |
| SetName | `0x1508cfa6d` | UNKNOWN |
| SetSkin | `0x15087ef81` | UNKNOWN |
| SetInteractText | `0x1507f85e4` | UNKNOWN |
| ExecuteOpeningCommands | `0x15083c6eb` | UNKNOWN |
| NpcRequestPacketPayload | `0x150904e1d` | UNKNOWN |
| NPC Runtime ID | `0x150b1ff81` | UNKNOWN |
| Request Type | `0x1508c626f` | UNKNOWN |
| Actions | `0x15082bcac` | UNKNOWN |
| Action Index | `0x1507f2f8c` | UNKNOWN |
| Scene Name | `0x1508d08cb` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 90 24 0 0 48 8D 4E 18 E8 E7 93 9 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
