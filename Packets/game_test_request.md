# GameTestRequestPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | GameTestRequestPacket | CONFIRMED in archived registrar strings |
| Registry ID | 194 (`0xC2`) | CONFIRMED in archived `[cereal:packet]` registration at `0x1443692a0` |
| Metadata constant | `0xD3E8F354` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_1443692A0` | VA `0x1443692a0`; RVA `0x43692A0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_144368970` | `../ida-packets.tsv`, string `0x150817113`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_14436BA50` / `0x14436ba50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144445F10` / `0x144445f10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1444463C0` / `0x1444463c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14436CDA0` / `0x14436cda0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144447260` / `0x144447260` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_14436ba50`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| GameTestRequestPacketPayload | `0x150904d04` | UNKNOWN |
| MaxTestsPerBatch | `0x1508a2e4d` | UNKNOWN |
| RepeatCount | `0x150807196` | UNKNOWN |
| Rotation | `0x150877353` | UNKNOWN |
| StopOnFailure | `0x1508c1ae5` | UNKNOWN |
| TestPos | `0x1508299c6` | UNKNOWN |
| TestsPerRow | `0x1507f544d` | UNKNOWN |
| TestName | `0x1508cf94a` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 A0 27 0 0 48 8D 4E 18 E8 57 CC D 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
