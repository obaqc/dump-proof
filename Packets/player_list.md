# PlayerListPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PlayerListPacket | CONFIRMED in archived registrar strings |
| Registry ID | 63 (`0x3F`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143ae9820` |
| Metadata constant | `0x24402070` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143AE9820` | VA `0x143ae9820`; RVA `0x3AE9820` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Sent from the Server at the start of the game or when a player is added to all clients. Lists the players.

CONFIRMED text in the archived registrar extraction at `0x143ae9820`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143AE8D20` | `../ida-packets.tsv`, string `0x1508170af`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143AEB030` / `0x143aeb030` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143BE6980` / `0x143be6980` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143BE6D70` / `0x143be6d70` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AEED60` / `0x143aeed60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AEF3A0` / `0x143aef3a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143BE7C20` / `0x143be7c20` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143aeb030`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| PlayerListPacketType | `0x1508c4d3a` | UNKNOWN |
| Remove | `0x1508b1a8a` | UNKNOWN |
| PlayerListRemoveEntry | `0x1507e6ff9` | UNKNOWN |
| Action | `0x1508766ed` | UNKNOWN |
| UUID | `0x150b1f9b4` | UNKNOWN |
| PlayerListAddEntry | `0x1507e70b8` | UNKNOWN |
| Actor Unique ID | `0x150b1febe` | UNKNOWN |
| Player Name | `0x1508d06cf` | UNKNOWN |
| PlayFab ID | `0x150b20034` | UNKNOWN |
| Platform Online ID | `0x150b1feee` | UNKNOWN |
| Build Platform | `0x1508869e2` | UNKNOWN |
| Is Teacher | `0x150852cdd` | UNKNOWN |
| Is SubClient | `0x15080efc6` | UNKNOWN |
| Player Color | `0x1508472f4` | UNKNOWN |
| PlayerListPacketPayload | `0x150904c84` | UNKNOWN |
| Entries | `0x150839be6` | UNKNOWN |
| ries | `UNKNOWN` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 47 D1 F 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
