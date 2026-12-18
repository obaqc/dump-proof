# DebugInfoPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | DebugInfoPacket | CONFIRMED in archived registrar strings |
| Registry ID | 155 (`0x9B`) | CONFIRMED in archived `[cereal:packet]` registration at `0x144348a60` |
| Metadata constant | `0x1F3D38DC` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_144348A60` | VA `0x144348a60`; RVA `0x4348A60` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_144348200` | `../ida-packets.tsv`, string `0x150817aef`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_14A0C4400` / `0x14a0c4400` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443F8500` / `0x1443f8500` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443FB760` / `0x1443fb760` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443FC490` / `0x1443fc490` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443FCF40` / `0x1443fcf40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443F97F0` / `0x1443f97f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443F9BF0` / `0x1443f9bf0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14434A410` / `0x14434a410` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1443FAA10` / `0x1443faa10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_144348a60`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| DebugInfoPacketPayload | `0x150905534` | UNKNOWN |
| Actor Id | `0x15090bba7` | UNKNOWN |
| Data | `0x15091f666` | UNKNOWN |
| DebugInfoPacket | `0x150817aef` | UNKNOWN |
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
56 57 48 81 EC A8 0 0 0 48 89 CE E8 8F B9 D7 5 48 8D 7E 18 48 89 F9 E8 83 FA A 0 81 78 60
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
