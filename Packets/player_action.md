# PlayerActionPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PlayerActionPacket | CONFIRMED in archived registrar strings |
| Registry ID | 36 (`0x24`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143abd5f0` |
| Metadata constant | `0x689FF2E2` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143ABD5F0` | VA `0x143abd5f0`; RVA `0x3ABD5F0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> The expected actions change depending on the ServerAuthMovementMode specified in the StartGamePacket. 	See the PlayerActionType enum for details on which have differing behavior. 	See also PlayerAuthInputPacket and InventoryTransactionPacket for similar types of player actions.

CONFIRMED text in the archived registrar extraction at `0x143abd5f0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143ABCD20` | `../ida-packets.tsv`, string `0x150817c2b`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143ABF820` / `0x143abf820` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B81D50` / `0x143b81d50` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B82140` / `0x143b82140` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AC0120` / `0x143ac0120` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AC0760` / `0x143ac0760` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B82FF0` / `0x143b82ff0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143abf820`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| PlayerActionPacketPayload | `0x150905620` | UNKNOWN |
| Player Runtime ID | `0x150b1ff3c` | UNKNOWN |
| Action | `0x1508766ed` | UNKNOWN |
| Block Position | `0x150872230` | UNKNOWN |
| Result Pos | `0x150829ba9` | UNKNOWN |
| Face | `0x1508eafb3` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 20 22 0 0 48 8D 4E 18 E8 47 47 C 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
