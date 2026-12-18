# MultiplayerSettingsPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | MultiplayerSettingsPacket | CONFIRMED in archived registrar strings |
| Registry ID | 139 (`0x8B`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143a812f0` |
| Metadata constant | `0x714B3FDE` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143A812F0` | VA `0x143a812f0`; RVA `0x3A812F0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> This is used by EDU for joining players and removing players from your session, 	the settings (there is only one) is an enum for enabling/disabling/refreshing multiplayer join codes. 	Starts on the client, and a response to the client is issued from the server.

CONFIRMED text in the archived registrar extraction at `0x143a812f0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143A80B10` | `../ida-packets.tsv`, string `0x150817810`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143A82BD0` / `0x143a82bd0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AFFBD0` / `0x143affbd0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AFFFB0` / `0x143afffb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143A84030` / `0x143a84030` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143A84670` / `0x143a84670` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B00E60` / `0x143b00e60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143a82bd0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| MultiplayerSettingsPacketType | `0x1508c4d4f` | UNKNOWN |
| EnableMultiplayer | `0x1508481c2` | UNKNOWN |
| DisableMultiplayer | `0x1508481af` | UNKNOWN |
| RefreshJoincode | `0x1508e1892` | UNKNOWN |
| MultiplayerSettingsPacketPayload | `0x150905318` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 D0 18 0 0 48 8D 4E 18 E8 C7 E8 7 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
