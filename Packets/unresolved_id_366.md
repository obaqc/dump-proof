# VirtualContainerOpenPacket

CONFIRMED identity update: literal `VirtualContainerOpenPacket` begins at `0x150817CF8`, referenced by getter `sub_14A0B8340` at `0x14A0B8343` and registrar `sub_14A0B8E40` at `0x14A0B9E87`. The registrar uses name length `0x1A` and registry value `0x16E` (366) at `0x14A0BA17B` / `0x14A0BA1BB` alongside `[cereal:packet]` metadata. [Literal bytes](../Evidence/core-function-bytes.md), [xrefs](../Evidence/virtual-container-name-xrefs.md), [complete registrar assembly](../Evidence/full-assembly-14a0b8e40.md). The filename is preserved for existing links.

The earlier `0x150817CFA` probe began two bytes into the name and returned no xrefs; it is superseded by the exact literal start above. `VirtualContainerOpenPacketPayload` at `0x1509056CD` is a separate referenced name in the same routine, not the packet-name literal. Constant `0x95E97E5E` is visible beside the tagged registry-value storage at `0x14A0BA15F` / `0x14A0BA1AA`; its meaning and equivalence to other pages' packet metadata constants remain UNKNOWN. The decompiler capture was truncated, so identity is established from complete paginated assembly rather than its partial body. Recovered prototype: `__int64 __fastcall sub_14A0B8E40(__int64 a1)`; source context type and return meaning UNKNOWN.

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | VirtualContainerOpenPacket | CONFIRMED by literal bytes, getter/registrar xrefs and assembly above |
| Registry ID | 366 (`0x16E`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14a0b8e40` |
| Metadata constant | UNKNOWN | UNKNOWN |
| Registrar | `sub_14A0B8E40` | VA `0x14a0b8e40`; RVA `0xA0B8E40` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Outgoing call from registrar | `sub_149E66E50` / `0x149e66e50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A1271E0` / `0x14a1271e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DB130` / `0x14a0db130` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DD4C0` / `0x14a0dd4c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14061BEE0` / `0x14061bee0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DE190` / `0x14a0de190` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141FCDBE0` / `0x141fcdbe0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409B4F80` / `0x1409b4f80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141CD5F00` / `0x141cd5f00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DE630` / `0x14a0de630` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DE830` / `0x14a0de830` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409B4D90` / `0x1409b4d90` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409AFFF0` / `0x1409afff0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409B5B60` / `0x1409b5b60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DE9A0` / `0x14a0de9a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_140B673C0` / `0x140b673c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_140B66FF0` / `0x140b66ff0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DEB00` / `0x14a0deb00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DED10` / `0x14a0ded10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409B4F50` / `0x1409b4f50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409B1700` / `0x1409b1700` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DEF50` / `0x14a0def50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DF1B0` / `0x14a0df1b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409DACA0` / `0x1409daca0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409DAE20` / `0x1409dae20` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_140C39A30` / `0x140c39a30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_140C470D0` / `0x140c470d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_140C40DB0` / `0x140c40db0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1500BAE10` / `0x1500bae10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DF3F0` / `0x14a0df3f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1444852E0` / `0x1444852e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1444831C0` / `0x1444831c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DF540` / `0x14a0df540` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DF760` / `0x14a0df760` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DBE00` / `0x14a0dbe00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DC170` / `0x14a0dc170` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14092AC20` / `0x14092ac20` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14092B250` / `0x14092b250` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409C3C50` / `0x1409c3c50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409C4680` / `0x1409c4680` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F398A0` / `0x141f398a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F398D0` / `0x141f398d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F3A8E0` / `0x141f3a8e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F3A3F0` / `0x141f3a3f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DCCB0` / `0x14a0dccb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F3AB10` / `0x141f3ab10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1400CA800` / `0x1400ca800` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F3ABF0` / `0x141f3abf0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DCD70` / `0x14a0dcd70` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DCDA0` / `0x14a0dcda0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1419653A0` / `0x1419653a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409AF700` / `0x1409af700` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DBEE0` / `0x14a0dbee0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409AE380` / `0x1409ae380` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14A0DD350` / `0x14a0dd350` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141320A60` / `0x141320a60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1500BE3C0` / `0x1500be3c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F3ADF0` / `0x141f3adf0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141967060` / `0x141967060` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141967400` / `0x141967400` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1409C4760` / `0x1409c4760` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1444722A0` / `0x1444722a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1408AF1B0` / `0x1408af1b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14093FF80` / `0x14093ff80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_140C27970` / `0x140c27970` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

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
| C/C++ signature, parameter types, calling convention | Registrar prototype recovered above; full decompiler body truncated; packet reader/writer/handler source types remain UNKNOWN |

## Exact byte pattern

AMD64 function-entry bytes captured from IDA. This is a code-search pattern, not a packet signature on the network. No uniqueness or cross-build stability is claimed.

```text
55 41 57 41 56 41 55 41 54 56 57 53 48 81 EC 8 3 0 0 48 8D AC 24 80 0 0 0 F 29 B5 70 2
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
