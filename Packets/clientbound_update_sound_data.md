# ClientboundUpdateSoundDataPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ClientboundUpdateSoundDataPacket | CONFIRMED in archived registrar strings |
| Registry ID | 348 (`0x15C`) | CONFIRMED in archived `[cereal:packet]` registration at `0x148974400` |
| Metadata constant | `0xD8D6A00E` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_148974400` | VA `0x148974400`; RVA `0x8974400` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_148973900` | `../ida-packets.tsv`, string `0x15081880a`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_148975C10` / `0x148975c10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A35060` / `0x148a35060` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A35450` / `0x148a35450` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14897BB70` / `0x14897bb70` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_148A36250` / `0x148a36250` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_148975c10`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SoundDataEventType | `0x1508c4bae` | UNKNOWN |
| Stop | `UNKNOWN` | UNKNOWN |
| SetVolume | `0x1508c8dfb` | UNKNOWN |
| SetPitch | `0x1508a1f33` | UNKNOWN |
| Fade | `0x1508e5b2b` | UNKNOWN |
| SeekTo | `0x1508687ea` | UNKNOWN |
| Pause | `0x1508bc0a1` | UNKNOWN |
| Resume | `UNKNOWN` | UNKNOWN |
| me | `UNKNOWN` | UNKNOWN |
| Volume | `0x1508c8fae` | UNKNOWN |
| h | `UNKNOWN` | UNKNOWN |
| Pitch | `0x1508a1f50` | UNKNOWN |
| Duration | `0x15087862e` | UNKNOWN |
| Seconds | `0x15083c33b` | UNKNOWN |
| onds | `UNKNOWN` | UNKNOWN |
| ClientboundUpdateSoundDataPacketPayload | `0x150906095` | UNKNOWN |
| Server Sound Handle | `0x1508d6441` | UNKNOWN |
| Event | `0x15080a6e9` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 47 C C 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
