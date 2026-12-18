# SubClientLoginPacket

CONFIRMED identity update: bytes at `0x150817CD4` spell `SubClientLoginPacket`; registrar `sub_146064170` references them at `0x1460641AC`, loads registry ID `94` at `0x146064208`, and calls the registration helper at `0x146064234`. [Name bytes/xrefs](../Evidence/packet-name-fragments.md), [registrar pseudocode](../Evidence/function-146064170.md), [assembly](../Evidence/assembly-146064170.md). The filename is preserved for existing links. Recovered registrar prototype: `__int64 __fastcall sub_146064170(__int64 a1)`; `a1` is a registration context, with source type and meaningful return semantics UNKNOWN.

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | SubClientLoginPacket | CONFIRMED by literal bytes and registrar xref above |
| Registry ID | 94 (`0x5E`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146064170` |
| Metadata constant | `0x9906D117` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146064170` | VA `0x146064170`; RVA `0x6064170` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Outgoing call from registrar | `sub_146065A20` / `0x146065a20` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460F6DC0` / `0x1460f6dc0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460F71A0` / `0x1460f71a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460663B0` / `0x1460663b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460F7FB0` / `0x1460f7fb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

No dedicated payload reflection record has been reliably matched in this page. This does not mean an empty payload.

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
56 48 81 EC A0 0 0 0 48 89 CE E8 A0 18 0 0 48 8D 4E 18 E8 37 2C 9 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
