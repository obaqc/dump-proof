# AnimateEntityPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | AnimateEntityPacket | CONFIRMED in archived registrar strings |
| Registry ID | 158 (`0x9E`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14458e0a0` |
| Metadata constant | `0x4D687407` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14458E0A0` | VA `0x14458e0a0`; RVA `0x458E0A0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Several properties can be specified in the following order:</br> 	- The name of the animation (a string) that the specified entities are to play.</br> 	- The next state to transition to (a string) once the specified animation is finished playing.</br> 	- The stop expression (a string), the condition that determines when to transition to the next state.</br> 	- The name of an animation controller (a string) that you would like to use.</br> 	- The blend out time (a float), the amount of time to blend out of this animation.</br> 	- A vector of ActorRuntimeIds of the entities that will play the specified animation.

CONFIRMED text in the archived registrar extraction at `0x14458e0a0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_14458D5D0` | `../ida-packets.tsv`, string `0x150816f53`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_144591250` / `0x144591250` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446DD830` / `0x1446dd830` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446DDD40` / `0x1446ddd40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1445920F0` / `0x1445920f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_144592730` / `0x144592730` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1446DECC0` / `0x1446decc0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_144591250`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| AnimateEntityPacketPayload | `0x150904b89` | UNKNOWN |
| mAnimation | `0x1508798fb` | UNKNOWN |
| mNextState | `0x1508b7f00` | UNKNOWN |
| mStopExpression | `0x15087b932` | UNKNOWN |
| mStopExpressionVersion | `0x15087c7ec` | UNKNOWN |
| mController | `0x15084fb83` | UNKNOWN |
| mBlendOutTime | `0x1508ca538` | UNKNOWN |
| mRuntimeIds | `0x15083d0c1` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 A0 31 0 0 48 8D 4E 18 E8 77 F7 14 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
