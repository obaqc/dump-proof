# PlaySoundPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PlaySoundPacket | CONFIRMED in archived registrar strings |
| Registry ID | 86 (`0x56`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143ab5080` |
| Metadata constant | `0xCD8B84DA` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143AB5080` | VA `0x143ab5080`; RVA `0x3AB5080` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143AB4610` | `../ida-packets.tsv`, string `0x1508184c7`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143AB5DA0` / `0x143ab5da0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B6DF80` / `0x143b6df80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B6E3A0` / `0x143b6e3a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AB7090` / `0x143ab7090` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B6F1E0` / `0x143b6f1e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143ab5da0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| PlaySoundPacketPayload | `0x150905e38` | UNKNOWN |
| Name | `0x1508d0982` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| Volume | `0x1508c8fae` | UNKNOWN |
| Pitch | `0x1508a1f50` | UNKNOWN |
| Loop Count | `0x150807eb9` | UNKNOWN |
| Server Sound Handle | `0x1508d6441` | UNKNOWN |
| Playback Position Seconds | `0x15083c317` | UNKNOWN |
| Start Delay Seconds | `0x15083c303` | UNKNOWN |
| Attach Options | `0x15082b247` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 10 D 0 0 48 8D 4E 18 E8 E7 8E B 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
