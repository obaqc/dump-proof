# StartGamePacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | StartGamePacket | CONFIRMED in archived registrar strings |
| Registry ID | 11 (`0xB`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146af58d0` |
| Metadata constant | `0xCE98D481` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146AF58D0` | VA `0x146af58d0`; RVA `0x6AF58D0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> The player movement mode is also specified here, see ServerAuthMovementMode enum documentation for details on the modes.

CONFIRMED text in the archived registrar extraction at `0x146af58d0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146AF4DB0` | `../ida-packets.tsv`, string `0x150818355`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146AF70E0` / `0x146af70e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C08070` / `0x146c08070` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C083E0` / `0x146c083e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14456AE10` / `0x14456ae10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146AFB5D0` / `0x146afb5d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C09140` / `0x146c09140` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146af70e0`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SyncedPlayerMovementSettings | `0x150833007` | UNKNOWN |
| Rewind History Size | `0x1508b0ee7` | UNKNOWN |
| Server Authoritative Block Breaking | `0x1508aa4fd` | UNKNOWN |
| NetworkPermissions | `0x15082c552` | UNKNOWN |
| ServerBlockProperty | `0x1507e33bb` | UNKNOWN |
| Block Name | `0x1508d07fd` | UNKNOWN |
| Block Definition | `0x15087306b` | UNKNOWN |
| ServerTelemetryData | `0x15091d78f` | UNKNOWN |
| Server Id | `0x15090bbba` | UNKNOWN |
| Scenario Id | `0x15090bc08` | UNKNOWN |
| World Id | `0x15090bd9f` | UNKNOWN |
| Owner Id | `0x15090bbc4` | UNKNOWN |
| StartGamePacketPayload | `0x150905c41` | UNKNOWN |
| Entity ID | `UNKNOWN` | UNKNOWN |
| Runtime ID | `UNKNOWN` | UNKNOWN |
| Game Type | `UNKNOWN` | UNKNOWN |
| Position | `0x150872258` | UNKNOWN |
| Rotation | `0x150877353` | UNKNOWN |
| Settings | `UNKNOWN` | UNKNOWN |
| Level ID | `0x150b1fdec` | UNKNOWN |
| Level Name | `0x1508d07d4` | UNKNOWN |
| Template Content Identity | `0x1507e4583` | UNKNOWN |
| Is Trial | `0x150896153` | UNKNOWN |
| Movement Settings | `0x15083367d` | UNKNOWN |
| Level Current Time | `0x1508cab62` | UNKNOWN |
| Enchantment Seed | `0x150902a9b` | UNKNOWN |
| Block Properties | `0x150839473` | UNKNOWN |
| Multiplayer Correlation Id | `0x15090bc3b` | UNKNOWN |
| Enable Item Stack Net Manager | `0x150853943` | UNKNOWN |
| Server Version | `0x15087cc38` | UNKNOWN |
| Player Property Data | `0x15091f473` | UNKNOWN |
| Server Block Type Registry Checksum | `0x1508861c1` | UNKNOWN |
| World Template ID | `0x150b1fedc` | UNKNOWN |
| Server Enabled ClientSide Generation | `0x150878e38` | UNKNOWN |
| BlockNetworkIds Are Hashes | `0x15083a1fd` | UNKNOWN |
| Server Configuration Join Info | `0x1508684e2` | UNKNOWN |
| Server Telemetry Data | `0x15091f494` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 87 27 11 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
