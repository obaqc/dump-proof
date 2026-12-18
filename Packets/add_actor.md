# AddActorPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | AddActorPacket | CONFIRMED in archived registrar strings |
| Registry ID | 13 (`0xD`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14456f230` |
| Metadata constant | `0xD3535569` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14456F230` | VA `0x14456f230`; RVA `0x456F230` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Newly created entities on server use AddActorPacket to notify clients that they exist.

CONFIRMED text in the archived registrar extraction at `0x14456f230`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14456E720` | `../ida-packets.tsv`, string `0x150817978`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_144570A40` / `0x144570a40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144697720` / `0x144697720` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144697C80` / `0x144697c80` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144572770` / `0x144572770` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144572DB0` / `0x144572db0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144698C60` / `0x144698c60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_144570a40`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SyncedAttribute | `0x1508b5b86` | UNKNOWN |
| Attribute Name | `0x1508d0889` | UNKNOWN |
| Min Value | `0x1508b4f0d` | UNKNOWN |
| Current Value | `0x1508b4e76` | UNKNOWN |
| Max Value | `0x1508b4e49` | UNKNOWN |
| AddActorPacketPayload | `0x150905449` | UNKNOWN |
| Target Actor ID | `0x150b1fcc7` | UNKNOWN |
| Target Runtime ID | `0x150b1ff12` | UNKNOWN |
| Actor Type | `0x1508c637d` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| Velocity | `UNKNOWN` | UNKNOWN |
| Rotation | `0x150877353` | UNKNOWN |
| Y Body Rotation | `0x1508772c2` | UNKNOWN |
| Attributes List | `0x150800da2` | UNKNOWN |
| Actor Data | `0x15091f550` | UNKNOWN |
| Actor Links | `0x15083058d` | UNKNOWN |
| Passenger Block Data | `0x15091f5f6` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 D7 84 12 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
