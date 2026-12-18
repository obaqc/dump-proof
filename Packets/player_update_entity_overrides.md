# PlayerUpdateEntityOverridesPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PlayerUpdateEntityOverridesPacket | CONFIRMED in archived registrar strings |
| Registry ID | 325 (`0x145`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146c4b580` |
| Metadata constant | `0x1910948B` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146C4B580` | VA `0x146c4b580`; RVA `0x6C4B580` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Updates client entity property override data. Sets/removes an override for the indicated property for a specific entity on a client or clears all overrides for that entity.

CONFIRMED text in the archived registrar extraction at `0x146c4b580`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146C4AA80` | `../ida-packets.tsv`, string `0x1508178e8`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146C4CD90` / `0x146c4cd90` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146CC9170` / `0x146cc9170` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146CC9560` / `0x146cc9560` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C50980` / `0x146c50980` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C50FC0` / `0x146c50fc0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146CCA410` / `0x146cca410` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146c4cd90`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| UpdateType | `UNKNOWN` | UNKNOWN |
| ClearOverrides | `0x15083ad6b` | UNKNOWN |
| RemoveOverride | `0x1508e56a4` | UNKNOWN |
| SetIntOverride | `0x1508e5586` | UNKNOWN |
| SetFloatOverride | `0x1508e55ae` | UNKNOWN |
| ClearOverride | `0x1508e5603` | UNKNOWN |
| IntOverride | `UNKNOWN` | UNKNOWN |
| e | `UNKNOWN` | UNKNOWN |
| Value | `UNKNOWN` | UNKNOWN |
| FloatOverride | `UNKNOWN` | UNKNOWN |
| PlayerUpdateEntityOverridesPacketPayload | `0x1509053cd` | UNKNOWN |
| PlayerUpdateEntityOverridesPacketPayloa | `UNKNOWN` | UNKNOWN |
| Target ID | `0x150b1fc8e` | UNKNOWN |
| Property Index | `0x1507f2f30` | UNKNOWN |
| Update | `0x1508babfe` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 D7 DB 7 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
