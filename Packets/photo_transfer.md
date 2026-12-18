# PhotoTransferPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | PhotoTransferPacket | CONFIRMED in archived registrar strings |
| Registry ID | 99 (`0x63`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143aad7b0` |
| Metadata constant | `0xD3BD30B0` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143AAD7B0` | VA `0x143aad7b0`; RVA `0x3AAD7B0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Description stored in the binary

> When the player uses the camera item or adds a photo to the scrapbook it sends the photo to the server, 	then the server sends a response back on whether that was successful or not. 	Either uploads a photo to the server's photoStorage or request one from it to be stored in client's photoStorage. 	If no mPhotoData is provided it is a request for the given filename.

CONFIRMED text in the archived registrar extraction at `0x143aad7b0`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143AACE30` | `../ida-packets.tsv`, string `0x150817a25`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143AB0450` / `0x143ab0450` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B5F330` / `0x143b5f330` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B5F810` / `0x143b5f810` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AB27F0` / `0x143ab27f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143AB2E30` / `0x143ab2e30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B60760` / `0x143b60760` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143ab0450`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| PhotoType | `0x1508c5288` | UNKNOWN |
| Portfolio | `0x150866b5c` | UNKNOWN |
| PhotoItem | `0x15088d231` | UNKNOWN |
| Book | `0x1508976a2` | UNKNOWN |
| PhotoTransferPacketPayload | `0x15090548e` | UNKNOWN |
| Photo Name | `0x1508d072d` | UNKNOWN |
| Photo Data | `0x15091f591` | UNKNOWN |
| Book ID | `0x150b1fdf5` | UNKNOWN |
| Type | `0x1508c6608` | UNKNOWN |
| Source Type | `0x1508c65a5` | UNKNOWN |
| Owner ID | `0x150b1fd40` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 90 2C 0 0 48 8D 4E 18 E8 67 1B B 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
