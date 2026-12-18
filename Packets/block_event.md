# BlockEventPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | BlockEventPacket | CONFIRMED in archived registrar strings |
| Registry ID | 26 (`0x1A`) | CONFIRMED in archived `[cereal:packet]` registration at `0x1445d85c0` |
| Metadata constant | `0x9548A3B6` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_1445D85C0` | VA `0x1445d85c0`; RVA `0x45D85C0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1445D7D60` | `../ida-packets.tsv`, string `0x150817418`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_1445DA040` / `0x1445da040` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144740620` / `0x144740620` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144740A10` / `0x144740a10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1445DA1A0` / `0x1445da1a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144741820` / `0x144741820` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_1445da040`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| BlockEventPacketPayload | `0x150904ed2` | UNKNOWN |
| Block Position | `0x150872230` | UNKNOWN |
| Event Type | `0x1508c62a1` | UNKNOWN |
| Event Value | `0x1508b4e6a` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 70 1A 0 0 48 8D 4E 18 E8 47 80 16 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
