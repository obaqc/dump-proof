# BookEditPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | BookEditPacket | CONFIRMED in archived registrar strings |
| Registry ID | 97 (`0x61`) | CONFIRMED in archived `[cereal:packet]` registration at `0x1445ddce0` |
| Metadata constant | `0x527B8594` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_1445DDCE0` | VA `0x1445ddce0`; RVA `0x45DDCE0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1445DD1E0` | `../ida-packets.tsv`, string `0x15081750c`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1445DF4F0` / `0x1445df4f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14474B850` / `0x14474b850` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14474BC70` / `0x14474bc70` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1445E3940` / `0x1445e3940` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14474CA90` / `0x14474ca90` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1445df4f0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| BookEditAction::ReplacePage | `0x1508e08db` | UNKNOWN |
| Page Text | `0x1507f8b23` | UNKNOWN |
| Photo Name | `0x1508d072d` | UNKNOWN |
| BookEditAction::AddPage | `0x1508e08f7` | UNKNOWN |
| BookEditAction::DeletePage | `0x1508e08c0` | UNKNOWN |
| BookEditAction::SwapPages | `0x15083a97a` | UNKNOWN |
| Swap With Index | `0x1507f2fa6` | UNKNOWN |
| BookEditAction::Finalize | `0x1508b08bd` | UNKNOWN |
| Title | `0x1508d3a66` | UNKNOWN |
| Author | `0x1508475e7` | UNKNOWN |
| XUID | `0x150b1f8d0` | UNKNOWN |
| BookEditPacketPayload | `0x150905008` | UNKNOWN |
| Book Slot | `0x150805d08` | UNKNOWN |
| Operation | `0x150878cb8` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 57 DB 16 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
