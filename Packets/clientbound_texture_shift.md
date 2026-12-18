# ClientboundTextureShiftPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ClientboundTextureShiftPacket | CONFIRMED in archived registrar strings |
| Registry ID | 336 (`0x150`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14896e2d0` |
| Metadata constant | `0x1773D19F` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14896E2D0` | VA `0x14896e2d0`; RVA `0x896E2D0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14896D830` | `../ida-packets.tsv`, string `0x15081751b`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_148970CA0` / `0x148970ca0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A2A8D0` / `0x148a2a8d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A2ADB0` / `0x148a2adb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148972EB0` / `0x148972eb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A2BC70` / `0x148a2bc70` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_148970ca0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ClientboundTextureShiftPacketPayload::Action | `0x150876625` | UNKNOWN |
| ClientboundTextureShiftPacketPayload::A | `UNKNOWN` | UNKNOWN |
| Invalid | `0x1508f33ce` | UNKNOWN |
| Initialize | `0x1508b0934` | UNKNOWN |
| Start | `0x1508049cf` | UNKNOWN |
| SetEnabled | `0x1508ffa9f` | UNKNOWN |
| Sync | `0x15090d966` | UNKNOWN |
| ClientboundTextureShiftPacketPayload | `0x15090501e` | UNKNOWN |
| Action ID | `0x150b1fd95` | UNKNOWN |
| Collection Name | `0x1508d0744` | UNKNOWN |
| From Step | `0x150864fff` | UNKNOWN |
| To Step | `0x150864ff7` | UNKNOWN |
| All Steps | `0x150829656` | UNKNOWN |
| Current Length In Ticks | `0x1508315e1` | UNKNOWN |
| Total Length In Ticks | `0x1508315f9` | UNKNOWN |
| Enabled | `UNKNOWN` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 C0 29 0 0 48 8D 4E 18 E8 E7 C5 B 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
