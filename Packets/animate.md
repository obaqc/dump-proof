# AnimatePacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | AnimatePacket | CONFIRMED in archived registrar strings |
| Registry ID | 44 (`0x2C`) | CONFIRMED in archived `[cereal:packet]` registration at `0x144593ca0` |
| Metadata constant | `0xB51A7848` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_144593CA0` | VA `0x144593ca0`; RVA `0x4593CA0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Combination of server bound and client bound packets to trigger animations.

CONFIRMED text in the archived registrar extraction at `0x144593ca0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1445931A0` | `../ida-packets.tsv`, string `0x150818019`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1445954B0` / `0x1445954b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446E68F0` / `0x1446e68f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446E6CF0` / `0x1446e6cf0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144597120` / `0x144597120` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144597760` / `0x144597760` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446E7BB0` / `0x1446e7bb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1445954b0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| NoAction | `0x1508760aa` | UNKNOWN |
| Swing | `UNKNOWN` | UNKNOWN |
| WakeUp | `0x150865e52` | UNKNOWN |
| CriticalHit | `0x150812ed4` | UNKNOWN |
| AnimatePacketPayload | `0x150905940` | UNKNOWN |
| Action | `0x1508766ed` | UNKNOWN |
| Data | `0x15091f666` | UNKNOWN |
| Swing Source | `0x1508e619e` | UNKNOWN |
| Hand | `UNKNOWN` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 37 2C 15 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
