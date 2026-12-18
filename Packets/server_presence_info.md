# ServerPresenceInfoPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ServerPresenceInfoPacket | CONFIRMED in archived registrar strings |
| Registry ID | 347 (`0x15B`) | CONFIRMED in archived `[cereal:packet]` registration at `0x141ee71f0` |
| Metadata constant | `0x55C5330F` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_141EE71F0` | VA `0x141ee71f0`; RVA `0x1EE71F0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_141EE66D0` | `../ida-packets.tsv`, string `0x150817b15`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_149CFFE30` / `0x149cffe30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F49590` / `0x141f49590` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F4BD10` / `0x141f4bd10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F4CA30` / `0x141f4ca30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F49E70` / `0x141f49e70` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F4A250` / `0x141f4a250` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE8AB0` / `0x141ee8ab0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F4B050` / `0x141f4b050` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_141ee71f0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ServerPresenceInfoPacketPayload | `0x150905568` | UNKNOWN |
| presence_configuration | `0x150877c75` | UNKNOWN |
| ServerPresenceInfoPacket | `0x150817b15` | UNKNOWN |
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
56 57 48 81 EC A8 0 0 0 48 89 CE E8 2F 8C E1 7 48 8D 7E 18 48 89 F9 E8 83 23 6 0 81 78 60
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
