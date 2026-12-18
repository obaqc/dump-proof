# UpdateClientOptionsPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | UpdateClientOptionsPacket | CONFIRMED in archived registrar strings |
| Registry ID | 323 (`0x143`) | CONFIRMED in archived `[cereal:packet]` registration at `0x1460a7cb0` |
| Metadata constant | `0x73B8C3` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_1460A7CB0` | VA `0x1460a7cb0`; RVA `0x60A7CB0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> The values in this packet are originally synced through the Connection Request and then updated via this packet.

CONFIRMED text in the archived registrar extraction at `0x1460a7cb0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1460A73D0` | `../ida-packets.tsv`, string `0x150817756`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1460A99F0` / `0x1460a99f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14619E0E0` / `0x14619e0e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14619E4C0` / `0x14619e4c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460AA0C0` / `0x1460aa0c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1460AA700` / `0x1460aa700` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14619F370` / `0x14619f370` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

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
| C/C++ signature, parameter types, calling convention | UNKNOWN until individually decompiled; `sub_` label is the original IDA name |

## Exact byte pattern

AMD64 function-entry bytes captured from IDA. This is a code-search pattern, not a packet signature on the network. No uniqueness or cross-build stability is claimed.

```text
56 48 81 EC A0 0 0 0 48 89 CE E8 30 1D 0 0 48 8D 4E 18 E8 17 64 F 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
