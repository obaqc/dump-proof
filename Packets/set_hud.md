# SetHudPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | SetHudPacket | CONFIRMED in archived registrar strings |
| Registry ID | 308 (`0x134`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146aacce0` |
| Metadata constant | `0xCCDCAEA0` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146AACCE0` | VA `0x146aacce0`; RVA `0x6AACCE0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> This packet will toggle the HUD visibility.

CONFIRMED text in the archived registrar extraction at `0x146aacce0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146AAC380` | `../ida-packets.tsv`, string `0x1508184ba`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146AAF1F0` / `0x146aaf1f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146B51A10` / `0x146b51a10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146B51E00` / `0x146b51e00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146AAF330` / `0x146aaf330` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146AAF970` / `0x146aaf970` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146B52CB0` / `0x146b52cb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146aaf1f0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SetHudPacketPayload | `0x150905e24` | UNKNOWN |
| Hud Element | `0x15080e74d` | UNKNOWN |
| Hud Visible | `0x1508d8250` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 25 0 0 48 8D 4E 18 E8 17 4D A 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
