# PlayerToggleCrafterSlotRequestPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PlayerToggleCrafterSlotRequestPacket | CONFIRMED in archived registrar strings |
| Registry ID | 306 (`0x132`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146c476e0` |
| Metadata constant | `0x9736FABA` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146C476E0` | VA `0x146c476e0`; RVA `0x6C476E0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146C46E90` | `../ida-packets.tsv`, string `0x15081713c`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146C495F0` / `0x146c495f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146CC44A0` / `0x146cc44a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146CC4890` / `0x146cc4890` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C4A330` / `0x146c4a330` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146CC56A0` / `0x146cc56a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146c495f0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| PlayerToggleCrafterSlotRequestPacketPayload | `0x150904d3b` | UNKNOWN |
| PlayerToggleCrafterSlotRequestPacketPay | `UNKNOWN` | UNKNOWN |
| Pos X | `0x150b17338` | UNKNOWN |
| Pos Y | `0x150b16924` | UNKNOWN |
| Pos Z | `0x150b15de0` | UNKNOWN |
| Slot Index | `0x1507f2f4e` | UNKNOWN |
| Is Disabled | `0x1508fe809` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 1F 0 0 48 8D 4E 18 E8 A7 CD 7 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
