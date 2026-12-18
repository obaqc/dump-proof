# CommandBlockUpdatePacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | CommandBlockUpdatePacket | CONFIRMED in archived registrar strings |
| Registry ID | 78 (`0x4E`) | CONFIRMED in archived `[cereal:packet]` registration at `0x148982600` |
| Metadata constant | `0x8CAF810E` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_148982600` | VA `0x148982600`; RVA `0x8982600` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Sent when you close the command block screen on the client.

CONFIRMED text in the archived registrar extraction at `0x148982600`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_148981B80` | `../ida-packets.tsv`, string `0x150818078`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_148985FF0` / `0x148985ff0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A687A0` / `0x148a687a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A68B10` / `0x148a68b10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AF9B90` / `0x143af9b90` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148988DC0` / `0x148988dc0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A69870` / `0x148a69870` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_148985ff0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| EntityCommandTarget | `0x150818ef0` | UNKNOWN |
| D | `UNKNOWN` | UNKNOWN |
| Target Runtime ID | `0x150b1ff12` | UNKNOWN |
| Normal | `0x150895b52` | UNKNOWN |
| Repeating | `0x1508a6baf` | UNKNOWN |
| Chain | `UNKNOWN` | UNKNOWN |
| BlockCommandData | `0x15091f151` | UNKNOWN |
| Block Position | `0x150872230` | UNKNOWN |
| Command Block Mode | `0x1508e4c3f` | UNKNOWN |
| Redstone Mode | `0x1508e4c65` | UNKNOWN |
| CommandBlockUpdatePacketPayload | `0x1509059bb` | UNKNOWN |
| Target | `0x150818fa0` | UNKNOWN |
| Command | `UNKNOWN` | UNKNOWN |
| Last Output | `0x1507f8da5` | UNKNOWN |
| Name | `0x1508d0982` | UNKNOWN |
| FilteredName | `0x1508d04ae` | UNKNOWN |
| Track Output | `0x1507f8dc4` | UNKNOWN |
| Execute On First Tick | `0x15089add1` | UNKNOWN |
| Last Output Is Raw Message | `0x1508df178` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 E0 39 0 0 48 8D 4E 18 E8 87 61 E 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
