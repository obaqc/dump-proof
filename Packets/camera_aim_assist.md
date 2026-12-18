# CameraAimAssistPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | CameraAimAssistPacket | CONFIRMED in archived registrar strings |
| Registry ID | 316 (`0x13C`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146edc9f0` |
| Metadata constant | `0x4E1FA1C0` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146EDC9F0` | VA `0x146edc9f0`; RVA `0x6EDC9F0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146EDBEF0` | `../ida-packets.tsv`, string `0x150817099`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146EDE200` / `0x146ede200` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146F4CD40` / `0x146f4cd40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146F4D160` / `0x146f4d160` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146EE0030` / `0x146ee0030` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146F4DF90` / `0x146f4df90` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146ede200`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| CameraAimAssistPacketPayload TargetMode | `0x1508e450c` | UNKNOWN |
| Angle | `0x1508d5ad9` | UNKNOWN |
| Distance | `UNKNOWN` | UNKNOWN |
| CameraAimAssistPacketPayload Action | `0x150876697` | UNKNOWN |
| Set | `UNKNOWN` | UNKNOWN |
| Clear | `0x150857784` | UNKNOWN |
| CameraAimAssistPacketPayload | `0x150904c67` | UNKNOWN |
| Preset Id | `0x15090bafc` | UNKNOWN |
| Target Mode | `UNKNOWN` | UNKNOWN |
| Action | `0x1508766ed` | UNKNOWN |
| Show Debug Render | `0x150854e66` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 37 3 7 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
