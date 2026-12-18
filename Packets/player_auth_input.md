# PlayerAuthInputPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PlayerAuthInputPacket | CONFIRMED in archived registrar strings |
| Registry ID | 144 (`0x90`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143ac59d0` |
| Metadata constant | `0x0C70702A` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143AC59D0` | VA `0x143ac59d0`; RVA `0x3AC59D0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> These are for Server Authoritative Movement to sync all player input with the server.

CONFIRMED text in the archived registrar extraction at `0x143ac59d0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143AC4EB0` | `../ida-packets.tsv`, string `0x15081707d`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143AC7620` / `0x143ac7620` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B97140` / `0x143b97140` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B97620` / `0x143b97620` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141F24AB0` / `0x141f24ab0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AD0460` / `0x143ad0460` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B984D0` / `0x143b984d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143ac7620`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| InputMode | `UNKNOWN` | UNKNOWN |
| Undefined | `0x1508fbcaf` | UNKNOWN |
| Mouse | `UNKNOWN` | UNKNOWN |
| Touch | `0x1508a1e1a` | UNKNOWN |
| GamePad | `0x1509098b9` | UNKNOWN |
| MotionController | `0x15084fa26` | UNKNOWN |
| GamePadAndMouse | `0x1508bbf0f` | UNKNOWN |
| ClientPlayMode | `0x1508e4394` | UNKNOWN |
| Normal | `0x150895b52` | UNKNOWN |
| Teaser | `0x15084caad` | UNKNOWN |
| Screen | `0x150884676` | UNKNOWN |
| Viewer | `0x15084915c` | UNKNOWN |
| Reality | `0x1507e5d9c` | UNKNOWN |
| Placement | `0x15080eaf2` | UNKNOWN |
| LivingRoom | `0x150887b02` | UNKNOWN |
| ExitLevel | `0x15089212b` | UNKNOWN |
| NumModes | `0x15083aca2` | UNKNOWN |
| NewInteractionModel | `0x150892d98` | UNKNOWN |
| Crosshair | `0x150847d2c` | UNKNOWN |
| Classic | `0x15090de2c` | UNKNOWN |
| PackedItemUseLegacyInventoryTransaction | `0x150875720` | UNKNOWN |
| Legacy Set Item Slots | `0x15081f167` | UNKNOWN |
| Item Use Transaction | `0x15087580e` | UNKNOWN |
| PlayerBlockActionData | `0x15091e4da` | UNKNOWN |
| Player Action Type | `0x1508c6440` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| Facing | `0x1508abc72` | UNKNOWN |
| PlayerBlockActions | `0x15082bc2b` | UNKNOWN |
| PlayerAuthInputPacketPayload | `0x150904c44` | UNKNOWN |
| Player Rotation | `0x1508772e4` | UNKNOWN |
| Move Vector | `0x15084209d` | UNKNOWN |
| Player Head Rotation | `0x150877337` | UNKNOWN |
| Input Data | `0x15091f4bc` | UNKNOWN |
| Input Mode | `0x1508e4be5` | UNKNOWN |
| Play Mode | `0x1508e4bdb` | UNKNOWN |
| New Interaction Model | `0x150892df6` | UNKNOWN |
| Interact Rotation | `0x1508772d2` | UNKNOWN |
| Client Tick | `0x15089ade7` | UNKNOWN |
| Pos Delta | `0x15091c179` | UNKNOWN |
| Item Stack Request | `0x150801d22` | UNKNOWN |
| Vehicle Rotation | `0x150877316` | UNKNOWN |
| Client Predicted Vehicle | `0x1508d7500` | UNKNOWN |
| Camera Orientation | `0x150877a2f` | UNKNOWN |
| Raw Move Vector | `0x150842086` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 40 1C 0 0 48 8D 4E 18 E8 57 17 D 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
