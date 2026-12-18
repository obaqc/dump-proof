# DisconnectPacket

CONFIRMED identity update: bytes at `0x15081755B` spell `DisconnectPacket`; registrar `sub_144351570` references them at `0x1443515AC`, loads registry ID `5` at `0x144351608`, and calls the registration helper at `0x144351634`. [Name bytes/xrefs](../Evidence/packet-name-fragments.md), [registrar pseudocode](../Evidence/function-144351570.md), [assembly](../Evidence/assembly-144351570.md). The filename is preserved for existing links. Recovered registrar prototype: `__int64 __fastcall sub_144351570(__int64 a1)`; `a1` is a registration context, with source type and meaningful return semantics UNKNOWN.

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | DisconnectPacket | CONFIRMED by literal bytes and registrar xref above |
| Registry ID | 5 (`0x5`) | CONFIRMED in archived `[cereal:packet]` registration at `0x144351570` |
| Metadata constant | `0x66F35E47` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_144351570` | VA `0x144351570`; RVA `0x4351570` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Outgoing call from registrar | `sub_144352D80` / `0x144352d80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1444099C0` / `0x1444099c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144409DB0` / `0x144409db0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443536B0` / `0x1443536b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14440ABC0` / `0x14440abc0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_144352d80`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| DisconnectPacketMessages | `0x15083a72f` | UNKNOWN |
| Message | `0x1508df1f1` | UNKNOWN |
| Filtered Message | `0x1508df1be` | UNKNOWN |
| DisconnectPacketPayload | `0x15090506c` | UNKNOWN |
| Reason | `0x15086df0d` | UNKNOWN |
| Messages | `0x15083a839` | UNKNOWN |

## Serialization, deserialization and handling

| Requested detail | Status |
| --- | --- |
| Exact field order and byte encoding | UNKNOWN; no verified wire implementation attached to this record |
| Conditional / optional fields | UNKNOWN; reflection string presence is insufficient |
| Defaults and validation | UNKNOWN; requires constructors and reader branches |
| Packet dispatch and server-side handling | UNKNOWN; no handler assigned merely from registrar references |
| Example packet structure | No wire example yet; the field inventory above is research metadata only |
| C/C++ signature, parameter types, calling convention | Registrar prototype recovered above; packet reader/writer/handler source types remain UNKNOWN |

## Exact byte pattern

AMD64 function-entry bytes captured from IDA. This is a code-search pattern, not a packet signature on the network. No uniqueness or cross-build stability is claimed.

```text
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 37 84 B 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
