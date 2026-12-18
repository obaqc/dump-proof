# SetScoreboardIdentityPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | SetScoreboardIdentityPacket | CONFIRMED in archived registrar strings |
| Registry ID | 112 (`0x70`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146aca890` |
| Metadata constant | `0xC688749F` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146ACA890` | VA `0x146aca890`; RVA `0x6ACA890` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Send an update packet for a player identity definition iff a tracked player has logged in with a different display name.

CONFIRMED text in the archived registrar extraction at `0x146aca890`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146AC9D90` | `../ida-packets.tsv`, string `0x150816f37`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146ACC100` / `0x146acc100` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BA5890` / `0x146ba5890` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BA5C80` / `0x146ba5c80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14456AE10` / `0x14456ae10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146ACD7E0` / `0x146acd7e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BA6A90` / `0x146ba6a90` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146acc100`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ScoreboardIdentityPacketType | `0x1508c4d0e` | UNKNOWN |
| Update | `0x1508babfe` | UNKNOWN |
| Remove | `0x1508b1a8a` | UNKNOWN |
| ScoreboardIdentityPacketInfo | `0x150867dc5` | UNKNOWN |
| Scoreboard Id | `0x15090bd91` | UNKNOWN |
| Player Unique Id | `0x15090bd01` | UNKNOWN |
| SetScoreboardIdentityPacketPayload | `0x150904b66` | UNKNOWN |
| Scoreboard Identity Packet Type | `0x1508c62c7` | UNKNOWN |
| Scoreboard Identity Info | `0x150868483` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 60 18 0 0 48 8D 4E 18 E8 E7 AF D 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
