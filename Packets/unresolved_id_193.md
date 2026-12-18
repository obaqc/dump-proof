# RequestNetworkSettingsPacket

CONFIRMED identity update: bytes at `0x150817842` spell `RequestNetworkSettingsPacket`; registrar `sub_146C7D370` references them at `0x146C7D3AC`, loads registry ID `193` at `0x146C7D408`, and calls the registration helper at `0x146C7D434`. [Name bytes/xrefs](../Evidence/packet-name-fragments.md), [registrar pseudocode](../Evidence/function-146c7d370.md), [assembly](../Evidence/assembly-146c7d370.md). The filename is preserved for existing links. Recovered registrar prototype: `__int64 __fastcall sub_146C7D370(__int64 a1)`; `a1` is a registration context, with source type and meaningful return semantics UNKNOWN. The follow-up below establishes input selector 193, ordinary BE32 version reading, output-slot selection, local outgoing construction and a compatible server implementation. [Full trace and limits](../Serialization/RequestNetworkSettings.md).

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | RequestNetworkSettingsPacket | CONFIRMED by literal bytes and registrar xref above |
| Registry ID | 193 (`0xC1`) | CONFIRMED in archived `[cereal:packet]` registration at `0x146c7d370` |
| Metadata constant | `0xE316CF79` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_146C7D370` | VA `0x146c7d370`; RVA `0x6C7D370` |
| Direction / connection state | INFERRED client initiation toward server; named runtime state UNKNOWN | Registrar description, local version-2259 handoff `sub_143EE1170`, compatible server handler `sub_147653380`; runtime receiver registration/transport delivery UNKNOWN |
| Input selector / framing | CONFIRMED 193 in low 10 bits of unsigned VarInt application header | Factory case 193 → constructor `sub_142B7CEC0` → named table `0x1505658F0`; transport/batch framing UNKNOWN |

## Description stored in the binary

> This is the initial packet sent from the client to initiate a connection.  NOTE: this packet should not contain anything other than the client version, don't add new data here.

CONFIRMED text in the archived registrar extraction at `0x146c7d370`. Descriptive metadata is not an observed handler implementation.

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Outgoing call from registrar | `sub_146C7EB00` / `0x146c7eb00` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146D52250` / `0x146d52250` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146D52630` / `0x146d52630` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C7ECB0` / `0x146c7ecb0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146C7F2F0` / `0x146c7f2f0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_146D534E0` / `0x146d534e0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

The earlier registry pass did not reliably match a dedicated payload reflection record. Executable reader evidence now establishes this ordinary payload:

| Field | Type | Example | Description | Evidence |
| --- | --- | --- | --- | --- |
| Client network version (descriptive name) | Four-byte big-endian value, 32-bit storage; signed comparison in compatible server handler | `2259` / `00 00 08 D3` | Only ordinary payload read; packet member `+0x30` | `sub_146C7D720` call `0x146C7D7F1` → `sub_141110730`; store `0x146C7DAFD`; [pseudocode](../Evidence/settings-payload-pseudocode.md), [assembly and policy](../Serialization/RequestNetworkSettings.md) |

## Serialization, deserialization and handling

| Requested detail | Status |
| --- | --- |
| Exact field order and byte encoding | CONFIRMED ordinary reader: one BE32 version; ordinary writer `sub_146C7CBB0` makes one output-slot `+0x40` call; actual output-object association UNKNOWN |
| Conditional / optional fields | No additional ordinary payload read; modes 3/4/5 use separate conversion callees, schemas UNKNOWN |
| Defaults and validation | Factory version bits `0xFFFFFFFF`; local outgoing version 2259. Successful mismatched-version read advances cursor to end and succeeds; wrapper checks error/consumption, numeric error 104. Server-oriented handler separately compares 2259 |
| Packet dispatch and server-side handling | CONFIRMED static adapter `sub_142B97A40` → selected handler `+0x208` with packet pointer. Compatible server table entry → `sub_147653380`; role INFERRED, runtime registration UNKNOWN |
| Example packet structure | [Illustrative four-byte payload](../Serialization/RequestNetworkSettings.md); header, batch and transport bytes excluded |
| C/C++ signature, parameter types, calling convention | [Recovered reader/writer/constructor prototypes and provisional RVAs](../Functions/Index.md); incomplete adapter/wrapper prototypes not promoted |

CONFIRMED compatible server version branches: mismatch constructs response table `0x150448410`, emits numeric status `(version >= 2259) + 1`, then calls `sub_1476353E0` with reason 34 or 35. Match constructs response table `0x150447F00` from configuration and conditionally passes callback `0x1505A66D0` to a connection-associated interface. Response identities, enum names, callback completion and transport negotiation remain UNKNOWN. [Handler evidence and exact branch limits](../Serialization/RequestNetworkSettings.md).

## Exact byte pattern

AMD64 function-entry bytes captured from IDA. This is a code-search pattern, not a packet signature on the network. No uniqueness or cross-build stability is claimed.

```text
56 48 81 EC A0 0 0 0 48 89 CE E8 80 17 0 0 48 8D 4E 18 E8 C7 4E D 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

Additional AMD64 exact entry patterns from [saved IDA bytes](../Evidence/settings-primitives-and-dispatch-leads.md), each with mask `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`; no uniqueness or stability claim:

| Function VA / provisional RVA | Exact 32 bytes |
| --- | --- |
| Writer entry `0x146C7CBB0` / `0x6C7CBB0` | `41 57 41 56 56 57 53 48 83 EC 20 4C 89 CB 4C 89 C7 48 89 D6 49 89 CF 48 8B 01 48 8B 40 60 FF 15` |
| Reader `0x146C7D720` / `0x6C7D720` | `55 41 57 41 56 41 54 56 57 53 48 81 EC 50 02 00 00 48 8D AC 24 80 00 00 00 44 0F 29 8D C0 01 00` |

## Investigation still required

Resolve the actual output-object and outgoing receiver, runtime handler registration, response tables `0x150448410` / `0x150447F00`, reason/status enums, callback `0x1505A66D0` and conversion-mode schemas. The [focused trace](../Serialization/RequestNetworkSettings.md) records established pointer/slot paths and remaining gaps. No live exchange has been tested.
