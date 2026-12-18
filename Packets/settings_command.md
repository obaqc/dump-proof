# SettingsCommandPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | SettingsCommandPacket | CONFIRMED in archived registrar strings |
| Registry ID | 140 (`0x8C`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146adc040` |
| Metadata constant | `0x7CE2C2BD` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146ADC040` | VA `0x146adc040`; RVA `0x6ADC040` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Used when the player changes the world settings like doDayNightCycle or WeatherCycle via the world settings menu

CONFIRMED text in the archived registrar extraction at `0x146adc040`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146ADB7E0` | `../ida-packets.tsv`, string `0x150818534`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146BCF940` / `0x146bcf940` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BD2B80` / `0x146bd2b80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BD38B0` / `0x146bd38b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BD43A0` / `0x146bd43a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BD0C10` / `0x146bd0c10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BD1010` / `0x146bd1010` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460AA0C0` / `0x1460aa0c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146ADDA30` / `0x146adda30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BD1E30` / `0x146bd1e30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146adc040`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SettingsCommandPacketPayload | `0x150905e4f` | UNKNOWN |
| Command | `UNKNOWN` | UNKNOWN |
| Suppress Output? | `0x150b22b9d` | UNKNOWN |
| SettingsCommandPacket | `0x150818534` | UNKNOWN |
| [cereal:packet] | `0x15095282a` | UNKNOWN |
| [cereal:packet_details] | `0x15095f4b2` | UNKNOWN |
| Used when the player changes the world settings like doDayNightCycle or WeatherCycle via the world settings menu | `0x1507f6972` | UNKNOWN |
| Used when the player changes the world  | `UNKNOWN` | UNKNOWN |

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
56 57 48 81 EC A8 0 0 0 48 89 CE 48 8D 79 18 48 89 F9 E8 E8 38 F 0 81 78 60 70 58 C2 D4 75
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
