# ClientboundMapItemDataPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ClientboundMapItemDataPacket | CONFIRMED in archived registrar strings |
| Registry ID | 67 (`0x43`) | CONFIRMED in archived `[cereal:packet]` registration at `0x148954100` |
| Metadata constant | `0x2DD03EF3` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_148954100` | VA `0x148954100`; RVA `0x8954100` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_148953600` | `../ida-packets.tsv`, string `0x1508187a4`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_148955A60` / `0x148955a60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1489E0780` / `0x1489e0780` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1489E0C60` / `0x1489e0c60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148958030` / `0x148958030` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1489E1B30` / `0x1489e1b30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_148955a60`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ClientboundMapItemDataPacketPayload | `0x150906036` | UNKNOWN |
| Map ID | `0x150b1fd69` | UNKNOWN |
| Dimension | `0x15087d462` | UNKNOWN |
| Is Locked | `0x1509006aa` | UNKNOWN |
| Creation Map IDs | `0x15083e24d` | UNKNOWN |
| Scale | `0x1508da71c` | UNKNOWN |
| Tracked Actor IDs | `0x15083e23b` | UNKNOWN |
| Decorations | `0x15082bf1a` | UNKNOWN |
| Width | `0x1508a04b9` | UNKNOWN |
| Height | `UNKNOWN` | UNKNOWN |
| Start X | `0x150b1730f` | UNKNOWN |
| Start Y | `0x150b16904` | UNKNOWN |
| Pixels | `0x15082fa7e` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 50 19 0 0 48 8D 4E 18 E8 67 C6 8 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
