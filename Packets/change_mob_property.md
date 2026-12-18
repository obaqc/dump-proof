# ChangeMobPropertyPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ChangeMobPropertyPacket | CONFIRMED in archived registrar strings |
| Registry ID | 182 (`0xB6`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146ef4600` |
| Metadata constant | `0x0AE85278` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146EF4600` | VA `0x146ef4600`; RVA `0x6EF4600` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146EF3D00` | `../ida-packets.tsv`, string `0x150816f0b`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146EF6780` / `0x146ef6780` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146F94B80` / `0x146f94b80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146F94F80` / `0x146f94f80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146EF7350` / `0x146ef7350` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146F95D90` / `0x146f95d90` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146ef6780`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ChangeMobPropertyPacketPayload | `0x150904b2c` | UNKNOWN |
| Actor Id | `0x15090bba7` | UNKNOWN |
| Property Name | `0x1508d060a` | UNKNOWN |
| BoolComponent Value | `0x1508b4eac` | UNKNOWN |
| StringComponent Value | `0x1508b4ec0` | UNKNOWN |
| IntComponent Value | `0x1508b4e84` | UNKNOWN |
| FloatComponent Value | `0x1508b4e97` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 70 21 0 0 48 8D 4E 18 E8 67 5 A 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
