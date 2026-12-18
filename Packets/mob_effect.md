# MobEffectPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | MobEffectPacket | CONFIRMED in archived registrar strings |
| Registry ID | 28 (`0x1C`) | CONFIRMED in archived `[cereal:packet]` registration at `0x145235320` |
| Metadata constant | `0x9022EB3C` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_145235320` | VA `0x145235320`; RVA `0x5235320` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_145234A70` | `../ida-packets.tsv`, string `0x1508175b9`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_145237C20` / `0x145237c20` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_145337100` / `0x145337100` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1453374F0` / `0x1453374f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1452399C0` / `0x1452399c0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14523A000` / `0x14523a000` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1453383A0` / `0x1453383a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_145237c20`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| MobEffectPacketPayload::Event | `0x15080a6a9` | UNKNOWN |
| Invalid | `0x1508f33ce` | UNKNOWN |
| Update | `0x1508babfe` | UNKNOWN |
| Remove | `0x1508b1a8a` | UNKNOWN |
| MobEffectPacketPayload | `0x1509050a0` | UNKNOWN |
| Target Runtime ID | `0x150b1ff12` | UNKNOWN |
| Event ID | `0x150b1fbad` | UNKNOWN |
| Effect ID | `0x150b1fcad` | UNKNOWN |
| Show Particles | `0x150838e62` | UNKNOWN |
| Tick | `UNKNOWN` | UNKNOWN |
| Ambient | `0x15080f2ae` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 F0 28 0 0 48 8D 4E 18 E8 C7 1D 10 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
