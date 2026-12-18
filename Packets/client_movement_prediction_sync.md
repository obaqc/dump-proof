# ClientMovementPredictionSyncPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ClientMovementPredictionSyncPacket | CONFIRMED in archived registrar strings |
| Registry ID | 322 (`0x142`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146f112f0` |
| Metadata constant | `0x0E6C8369` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146F112F0` | VA `0x146f112f0`; RVA `0x6F112F0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Only used in Server-Authoritative Movement. Sent periodically if the client has received corrections from the server. Contains information about client-predictions that are relevant to movement.

CONFIRMED text in the archived registrar extraction at `0x146f112f0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146F10A00` | `../ida-packets.tsv`, string `0x1508186d9`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146F14230` / `0x146f14230` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146FCC260` / `0x146fcc260` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146FCC6A0` / `0x146fcc6a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146F143B0` / `0x146f143b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146F149F0` / `0x146f149f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146FCD590` / `0x146fcd590` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146f14230`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ClientMovementPredictionSyncPacketPayload | `0x150905fa1` | UNKNOWN |
| ClientMovementPredictionSyncPacketPaylo | `UNKNOWN` | UNKNOWN |
| Actor Data Flag | `0x1508adf6b` | UNKNOWN |
| Actor Bounding Box | `0x1507f183a` | UNKNOWN |
| Movement Attributes | `0x150835987` | UNKNOWN |
| Actor Unique ID | `0x150b1febe` | UNKNOWN |
| Actor Flying State | `0x1508b8b25` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 30 2F 0 0 48 8D 4E 18 E8 57 AF B 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
