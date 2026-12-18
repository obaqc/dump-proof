# TextPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | TextPacket | CONFIRMED in archived registrar strings |
| Registry ID | 9 (`0x9`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14607ba10` |
| Metadata constant | `0xE60EFFB6` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14607BA10` | VA `0x14607ba10`; RVA `0x607BA10` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Used for commands, messages, and other info printed to the screen. Most of which are server->client or server broadcasted to all clients, but some cases have a client to other client via the server

CONFIRMED text in the archived registrar extraction at `0x14607ba10`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14607AF10` | `../ida-packets.tsv`, string `0x15081705e`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146072570` / `0x146072570` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14613E6F0` / `0x14613e6f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14613EB20` / `0x14613eb20` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14607D220` / `0x14607d220` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14607D860` / `0x14607d860` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14613F9E0` / `0x14613f9e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146072570`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| TextPacketType | `0x1508c4d2b` | UNKNOWN |
| raw | `UNKNOWN` | UNKNOWN |
| chat | `0x15081c51f` | UNKNOWN |
| translate | `0x1508b94aa` | UNKNOWN |
| popup | `0x15085817d` | UNKNOWN |
| jukeboxPopup | `0x150858183` | UNKNOWN |
| tip | `UNKNOWN` | UNKNOWN |
| systemMessage | `0x1508decf0` | UNKNOWN |
| whisper | `0x15084d010` | UNKNOWN |
| announcement | `0x15080e863` | UNKNOWN |
| textObjectWhisper | `0x15084d018` | UNKNOWN |
| textObject | `0x15081ace0` | UNKNOWN |
| textObjectAnnouncement | `0x15080e870` | UNKNOWN |
| MessageOnly | `0x1507eb736` | UNKNOWN |
| Message Type | `0x150bbe1b8` | UNKNOWN |
| Message | `0x1508df1f1` | UNKNOWN |
| AuthorAndMessage | `0x1508def18` | UNKNOWN |
| Player Name | `0x1508d06cf` | UNKNOWN |
| MessageAndParams | `0x15082f06a` | UNKNOWN |
| Parameter List | `0x150800e02` | UNKNOWN |
| Queue? | `0x150b2318d` | UNKNOWN |
| TextPacketPayload | `0x150904c17` | UNKNOWN |
| Localize? | `0x150b23183` | UNKNOWN |
| Body | `0x1507ee055` | UNKNOWN |
| Sender's XUID | `0x150b1f8b2` | UNKNOWN |
| Platform Id | `0x15090bc80` | UNKNOWN |
| Filtered Message | `0x1508df1be` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 50 6B FF FF 48 8D 4E 18 E8 C7 2C C 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
