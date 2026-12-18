# SetTitlePacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | SetTitlePacket | CONFIRMED in archived registrar strings |
| Registry ID | 88 (`0x58`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146ad4e00` |
| Metadata constant | `0xA119CB5F` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146AD4E00` | VA `0x146ad4e00`; RVA `0x6AD4E00` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> There are 2 commands associated with it: title and titleraw. 	Both of which have functionality to change fade in/out time for titles, sub titles, and action bar text. 	titleraw is using json to format so it will be bigger (i don't have an example)

CONFIRMED text in the archived registrar extraction at `0x146ad4e00`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146AD4450` | `../ida-packets.tsv`, string `0x150818365`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146AD7760` / `0x146ad7760` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BC4F40` / `0x146bc4f40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BC5440` / `0x146bc5440` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146ADA4D0` / `0x146ada4d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146ADAB10` / `0x146adab10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146BC63B0` / `0x146bc63b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146ad7760`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SetTitlePacket TitleType | `0x1508c5d8b` | UNKNOWN |
| Clear | `0x150857784` | UNKNOWN |
| Reset | `0x150815dde` | UNKNOWN |
| Title | `0x1508d3a66` | UNKNOWN |
| Actionbar | `0x150857957` | UNKNOWN |
| Times | `0x150837e88` | UNKNOWN |
| TitleTextObject | `0x15081ad12` | UNKNOWN |
| SubtitleTextObject | `0x15081acff` | UNKNOWN |
| ActionbarTextObject | `0x15081aceb` | UNKNOWN |
| SetTitlePacketPayload | `0x150905c58` | UNKNOWN |
| Title Type | `0x1508c6577` | UNKNOWN |
| Title Text | `0x1507f8b18` | UNKNOWN |
| Fade In Time | `0x1508cab97` | UNKNOWN |
| Stay Time | `0x1508cab4a` | UNKNOWN |
| Fade Out Time | `0x1508cab54` | UNKNOWN |
| Xuid | `0x1508f237b` | UNKNOWN |
| Platform Online Id | `0x15090bd25` | UNKNOWN |
| Filtered Title Message | `0x1508df1a7` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 50 29 0 0 48 8D 4E 18 E8 27 1 F 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
