# LoginPacket

## Verified reader and connection-request path

CONFIRMED updates from session `ab1c78d6`: reader `sub_145225120` (VA `0x145225120`, provisional RVA `0x5225120`) reads a four-byte big-endian version and, when it equals 2259, a VarUInt-length request string. The inner writer `sub_140E01A50` uses two four-byte little-endian lengths. These are separate layers. [Detailed field order, conditions, defaults, validation, recovered prototypes and JavaScript examples](../Login/Login.md); [skin field tables](../Login/SkinData.md); [serialization routines](../Serialization/Index.md).

Reader pointer xref: `0x1503BD780`; serialization entry `sub_1452244C0` pointer xref: `0x1503BD728`; name getter `sub_1452244A0` pointer xref: `0x1503BD710`. [Xrefs](../Evidence/login-pass-xrefs.md), [vtable bytes](../Evidence/login-vtable-bytes.md), [reader pseudocode](../Evidence/login-function-145225120.md), [assembly](../Evidence/login-read-assembly.md). This supersedes the earlier candidate-only wording in the archived registry inventory below. The follow-up traces [input header/factory/dispatch](../Serialization/PacketHeader.md) and [a compatible server Login implementation](../Login/Delivery.md); runtime registration, actual send direction/state and complete server policy remain UNKNOWN.

CONFIRMED factory `sub_142B71770` installs vtable base `0x1503BD700` and defaults version/request to `-1`/null. Caller `sub_143EE2E40` builds version 2259 and hands the local Login packet to a virtual interface at context `+128`; actual transport delivery is unresolved. [Factory](../Evidence/function-142b71770.md), [factory assembly](../Evidence/full-assembly-142b71770.md), [caller](../Evidence/function-143ee2e40.md), [caller assembly](../Evidence/full-assembly-143ee2e40.md). Adapter `sub_141EDF2E0` tail-calls serialization slot `+40` with zero mode override; do not label it a handler dispatcher. [Adapter assembly](../Evidence/assembly-141edf2e0.md).

CONFIRMED outgoing-provider follow-up: for the traced creator/callable path, provider table `0x1505B31B0` slot `+0x840` → `sub_1479720D0` returns primary provider member `+0x200`, which supplies context `+0x80`. Callable installation and invocation through `sub_147952F40` establish the provider identity. Setup installs sender table `0x1503BBC40`, whose slot `+0x10` → `sub_142B4E750` conditionally reaches packet writer `+0x28` and connection routing. Concrete transport delivery remains UNKNOWN. [Provider proof](../Login/Provider.md), [sender installation, header/writer calls and boundary](../Login/Sender.md).

## Evidence and identity

Database: `Windows Client 26.70.i64`. Historical registry capture: `../ida-dump/registrars-*.json` (session `a3b56f89`); exact entry bytes re-read in session `ab1c78d6`. RVA arithmetic uses base `0x140000000`; see [ledger](../Evidence/Index.md).

| Property | Finding | Confidence / evidence |
| --- | --- | --- |
| Name | LoginPacket | CONFIRMED in archived registrar strings |
| Registry ID | 1 (`0x1`) | CONFIRMED in archived `[cereal:packet]` registration at `0x145224d60` |
| Metadata constant | `0x54D1AC8A` | CONFIRMED constant; meaning and wire role UNKNOWN |
| Registrar | `sub_145224D60` | VA `0x145224d60`; RVA `0x5224D60` |
| Direction / connection state | UNKNOWN | Must trace send sites and dispatcher; class name is insufficient |
| Input packet selector | 1 in low 10 bits of unsigned VarInt application header | CONFIRMED factory case 1 → Login constructor; [path and limits](../Serialization/PacketHeader.md); transport/batch framing UNKNOWN |

## Related functions and cross-references

| Relationship | Function / address | Evidence |
| --- | --- | --- |
| Name-string reference candidate | `sub_1452244A0` | `../ida-packets.tsv`, string `0x150817cdd`; getter role requires individual inspection |
| Outgoing call from registrar | `sub_145226880` / `0x145226880` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14531ABD0` / `0x14531abd0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14531AFC0` / `0x14531afc0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE2C40` / `0x141ee2c40` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_141EE3290` / `0x141ee3290` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_1452270B0` / `0x1452270b0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |
| Outgoing call from registrar | `sub_14531BDD0` / `0x14531bdd0` | Archived disassembly-derived call list; callee role UNKNOWN unless separately documented |

## Field inventory

No dedicated payload reflection record has been reliably matched in this page. This does not mean an empty payload.

## Serialization, deserialization and handling

| Requested detail | Status |
| --- | --- |
| Exact field order and byte encoding | CONFIRMED ordinary reader: BE32 version, then VarUInt-length request on version 2259; inner writer has LE32 lengths; see linked Login analysis |
| Conditional / optional fields | CONFIRMED version/mode/request-state branches in linked analysis; alternate-mode encoding UNKNOWN |
| Defaults and validation | CONFIRMED mismatch/null-request path and request/image checks in linked analysis; upstream defaults and server policy UNKNOWN |
| Packet dispatch and server-side handling | CONFIRMED adapter `sub_142B96330` → selected handler slot `+0x838`; compatible server implementation `sub_147646520` conditionally calls named validated-Login continuation; runtime registration/full policy UNKNOWN; [evidence](../Login/Delivery.md) |
| Example packet structure | Confirmed inner-envelope construction example in Login analysis; complete packet/transport example UNKNOWN |
| C/C++ signature, parameter types, calling convention | Recovered writer/reader and helper prototypes in Functions/Index.md; source class types remain UNKNOWN |

## Exact byte pattern

AMD64 function-entry bytes captured from IDA. This is a code-search pattern, not a packet signature on the network. No uniqueness or cross-build stability is claimed.

```text
56 48 81 EC A0 0 0 0 48 89 CE E8 10 1B 0 0 48 8D 4E 18 E8 57 5E F 0 81 78 60 70 58 C2 D4
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes, no wildcard). A different build or link layout may change relative operands. [Raw byte capture](../Evidence/registrar-entry-bytes.md).

## Investigation still required

Resolve concrete outer writer vtables and alternate modes, runtime handler registration, server validation/callback completion and token verification, then actual send/state transitions. Input header, factory selection and dispatch-slot evidence are now established to the extent specified in [PacketHeader.md](../Serialization/PacketHeader.md). The reader, inner writer and skin/image checks retain the limits stated in the linked Login analysis.
