# ClientboundMatchmakingStatePacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | ClientboundMatchmakingStatePacket | CONFIRMED in archived registrar strings |
| Registry ID | 353 (`0x161`) | CONFIRMED in archived `[cereal:packet]` registration at `0x14895a220` |
| Metadata constant | `0xD9B1A237` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_14895A220` | VA `0x14895a220`; RVA `0x895A220` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_148959720` | `../ida-packets.tsv`, string `0x150817ff7`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_14895BA30` / `0x14895ba30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1489F9D10` / `0x1489f9d10` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1489FA110` / `0x1489fa110` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14895F650` / `0x14895f650` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1489FAF30` / `0x1489faf30` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_14895ba30`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| MatchmakingState | `0x1508b886d` | UNKNOWN |
| Idle | `0x1508d66df` | UNKNOWN |
| Matchmaking | `0x1508aa3d0` | UNKNOWN |
| MatchFound | `UNKNOWN` | UNKNOWN |
| Canceled | `UNKNOWN` | UNKNOWN |
| PlayerLeftParty | `0x1507e3556` | UNKNOWN |
| ServerShutdown | `0x150869290` | UNKNOWN |
| TimedOut | `0x1507f9982` | UNKNOWN |
| RequeueAsParty | `0x1507e3590` | UNKNOWN |
| MatchmakingStateOptions | `0x15082ad00` | UNKNOWN |
| Triggering Player Name | `0x1508d06b3` | UNKNOWN |
| Triggered By Local Player | `0x150848b1b` | UNKNOWN |
| ClientboundMatchmakingStatePacketPayload | `0x150905917` | UNKNOWN |
| ClientboundMatchmakingStatePacketPayloa | `UNKNOWN` | UNKNOWN |
| Destination Name | `0x1508d0754` | UNKNOWN |
| Options | `UNKNOWN` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 0 18 0 0 48 8D 4E 18 E8 D7 FA 9 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
