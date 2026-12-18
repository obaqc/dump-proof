# NpcDialoguePacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | NpcDialoguePacket | CONFIRMED in archived registrar strings |
| Registry ID | 169 (`0xA9`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143a916b0` |
| Metadata constant | `0x2A493F76` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143A916B0` | VA `0x143a916b0`; RVA `0x3A916B0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143A90D20` | `../ida-packets.tsv`, string `0x150817fc1`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143A93FE0` / `0x143a93fe0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B25820` / `0x143b25820` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B25D00` / `0x143b25d00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143A95610` / `0x143a95610` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B26BC0` / `0x143b26bc0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143a93fe0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| NpcDialogueActionType | `0x1508c558d` | UNKNOWN |
| Open | `0x1508818da` | UNKNOWN |
| Close | `0x1508bc9eb` | UNKNOWN |
| NpcDialoguePacketPayload | `0x1509058eb` | UNKNOWN |
| Npc Id Raw Id | `0x15090bac0` | UNKNOWN |
| Npc Dialogue Action Type | `0x1508c6453` | UNKNOWN |
| Dialogue | `0x1508b5605` | UNKNOWN |
| Scene Name | `0x1508d08cb` | UNKNOWN |
| Npc Name | `0x1508d095d` | UNKNOWN |
| Action JSON | `0x150b1b052` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 20 29 0 0 48 8D 4E 18 E8 57 41 9 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
