# FeatureRegistryPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | FeatureRegistryPacket | CONFIRMED in archived registrar strings |
| Registry ID | 191 (`0xBF`) | CONFIRMED in archived `[cereal:packet]` registration at `0x144363cc0` |
| Metadata constant | `0x994DA98E` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_144363CC0` | VA `0x144363cc0`; RVA `0x4363CC0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_144363380` | `../ida-packets.tsv`, string `0x150816ffa`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_149EE8FF0` / `0x149ee8ff0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144434FA0` / `0x144434fa0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144438930` / `0x144438930` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144439650` / `0x144439650` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144436290` / `0x144436290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144436680` / `0x144436680` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144365DA0` / `0x144365da0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144437490` / `0x144437490` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_144363cc0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| FeatureRegistryPacketPayload | `0x150904bbe` | UNKNOWN |
| FeaturesDataList | `0x150800ce6` | UNKNOWN |
| FeatureRegistryPacket | `0x150816ffa` | UNKNOWN |
| [cereal:packet] | `0x15095282a` | UNKNOWN |
| [cereal:packet_details] | `0x15095f4b2` | UNKNOWN |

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
56 57 48 81 EC A8 0 0 0 48 89 CE E8 1F 53 B8 5 48 8D 7E 18 48 89 F9 E8 C3 12 D 0 81 78 60
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
