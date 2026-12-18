# ClientboundPlayAudioContentPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ClientboundPlayAudioContentPacket | CONFIRMED in archived registrar strings |
| Registry ID | 359 (`0x167`) | CONFIRMED in archived `[cereal:packet]` registration at `0x148967f90` |
| Metadata constant | `0x3239E467` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_148967F90` | VA `0x148967f90`; RVA `0x8967F90` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_148967490` | `../ida-packets.tsv`, string `0x15081746c`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1489697A0` / `0x1489697a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A1A480` / `0x148a1a480` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A1A990` / `0x148a1a990` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14896A9D0` / `0x14896a9d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A1B860` / `0x148a1b860` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1489697a0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| AudioContentPlaybackType | `0x1508c593d` | UNKNOWN |
| Music | `0x15090dd8a` | UNKNOWN |
| Sound | `0x1508ee407` | UNKNOWN |
| ConcurrentMusic | `0x15090dd6b` | UNKNOWN |
| ClientboundPlayAudioContentPacketPayload | `0x150904f3e` | UNKNOWN |
| ClientboundPlayAudioContentPacketPayloa | `UNKNOWN` | UNKNOWN |
| Shared Metadata | `0x15091ca5a` | UNKNOWN |
| Playback Content | `0x15080afbb` | UNKNOWN |
| Playback Type | `0x1508c64ca` | UNKNOWN |
| Play Sound | `0x1508ee3f1` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 D7 24 B 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
