# NetworkSettingsPacket

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | NetworkSettingsPacket | CONFIRMED in archived registrar strings |
| Registry ID | 143 (`0x8F`) | CONFIRMED in archived `[cereal:packet]` registration at `0x143a893b0` |
| Metadata constant | `0xDBBC3CB0` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_143A893B0` | VA `0x143a893b0`; RVA `0x3A893B0` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Wire ID / framing | UNKNOWN in this investigation | Registry value alone does not prove wire encoding |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_143A88B20` | `../ida-packets.tsv`, string `0x150817849`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_143A8B830` / `0x143a8b830` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B122D0` / `0x143b122d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B126D0` / `0x143b126d0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143A8CDF0` / `0x143a8cdf0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_143B134F0` / `0x143b134f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The following are **observed reflection strings**, including nested type names and enum labels. They are not an exact field sequence. No C++ member offsets or wire types are inferred from these labels. Reflection helper: `sub_143a8b830`.

| Observed label | String address | Wire type / order |
| --- | --- | --- |
| SctpRecoveryProfile | `0x1508d4b89` | UNKNOWN |
| Balanced | `0x150903920` | UNKNOWN |
| Fast | `0x1508030ee` | UNKNOWN |
| NetworkSettingsPacketPayload | `0x150905358` | UNKNOWN |
| Compression Threshold | `0x1508f0e28` | UNKNOWN |
| CompressionAlgorithm | `0x150888adc` | UNKNOWN |
| Client Throttle Enabled | `0x15090017d` | UNKNOWN |
| Client Throttle Threshold | `0x1508f0e3e` | UNKNOWN |
| Client Throttle Scalar | `0x1508570f0` | UNKNOWN |
| SCTP Recovery Profile | `0x1508d4c8c` | UNKNOWN |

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
56 48 81 EC A0 0 0 0 48 89 CE E8 70 24 0 0 48 8D 4E 18 E8 7 8F 8 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Follow the name getter to the containing vtable; resolve reader, writer and dispatch entries using actual call sites. Inspect each stream primitive before documenting widths, signedness or order. Inspect server paths only if present in this client binary.
