# ResourcePackClientResponsePacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ResourcePackClientResponsePacket | CONFIRMED in archived registrar strings |
| Registry ID | 8 (`0x8`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146c8a630` |
| Metadata constant | `0x4A57D794` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146C8A630` | VA `0x146c8a630`; RVA `0x6C8A630` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> Sent to MinecraftGame to complete the resource pack loading process.

CONFIRMED text in the archived registrar extraction at `0x146c8a630`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_146C89B30` | `../ida-packets.tsv`, string `0x1508180ad`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_146C8BE60` / `0x146c8be60` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146D678D0` / `0x146d678d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146D67CE0` / `0x146d67ce0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14609C7A0` / `0x14609c7a0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C8F9F0` / `0x146c8f9f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146D68B00` / `0x146d68b00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_146c8be60`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| ResourcePackResponse | `0x1508bd09b` | UNKNOWN |
| Cancel | `0x150893029` | UNKNOWN |
| Downloading | `0x1508ab82c` | UNKNOWN |
| DownloadingFinished | `0x15090146b` | UNKNOWN |
| ResourcePackStackFinished | `0x150901451` | UNKNOWN |
| nse Type | `UNKNOWN` | UNKNOWN |
| Response Type | `0x1508c6511` | UNKNOWN |
| Resource Pack Client Response - Resource Pack Stack Finished | `0x150901490` | UNKNOWN |
| Resource Pack Client Response - Resourc | `UNKNOWN` | UNKNOWN |
| ResourcePackClientResponsePacketPayload | `0x1509059fe` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 20 18 0 0 48 8D 4E 18 E8 87 D2 D 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
