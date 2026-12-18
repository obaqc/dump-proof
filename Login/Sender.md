# Concrete outgoing sender and connection handoff

Database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`, examined 2026-12-18. Addresses below are VAs; RVAs use `VA - 0x140000000`. The live IDA survey reports that base and module `Minecraft.Windows.exe`; executable hashes remain unavailable. This extends [provider identity](Provider.md) and [context provenance](Delivery.md). CONFIRMED means static instructions/data, not an observed authenticated exchange.

## Result

CONFIRMED for the `sub_1411C0E80` construction/setup path: primary provider member `+0x200` receives the creator's allocated object with table **`0x1503BBC40`**. Its slot `+0x10` contains **`sub_142B4E750`**, which dispatches according to sender byte `+0x28`. This resolves the former unknown interface at the Login context's `+0x80`, conditional on the installed value remaining current. It also applies to the shared local RequestNetworkSettings handoff.

The zero-selector branch reaches `sub_142B4EF20` → `sub_142B4E820`; selector one reaches `sub_142B4F1C0` → sender slot `+0x38` → `sub_142B4EC90`. Both have conditional paths to packet writer slot `+0x28` and `sub_142B713F0`. That helper can invoke slot `+8` of a matched connection entry's member `+0x118`. Concrete connection-interface implementation, transport/backend, complete lifecycle and live delivery remain UNKNOWN.

## Installation and object bases

| Step | CONFIRMED operations | Evidence |
| --- | --- | --- |
| Preserve provider output | `0x1411C0EB3`: `rbx = rdx`, the creator's output pair. `0x1411C1A9D` constructs the primary provider in `r12`; `0x1411C1AA3` stores `r12` at `[rbx]`. Spill `0x1411C1DBB` and restore `0x1411C1E5C` preserve the output pointer | [Constructor/output ranges and setup register search](../Evidence/provider-sender-register-provenance.md), [output register search](../Evidence/provider-sender-creator-output-search.md), [spill search](../Evidence/provider-sender-output-spill-search.md) |
| Select provider secondary interface | `0x1411C1EE7` / `0x1411C1EED`: `r14 = 0xA0 + [rbx]`. Previously checked provider constructor installs table `0x1505B3E50` there; its entry `+8`, address `0x1505B3E58`, contains `sub_147942FD0` | [Installation assembly and table bytes](../Evidence/provider-sender-installation-assembly.md), [prior constructor proof](Provider.md) |
| Construct sender | Creator requests `0x68` bytes at `0x1411C2020` / `0x1411C2025`; stores table `0x1503BBC40` at `0x1411C20A3`, a creator input byte at sender `+0x18` (`0x1411C2098`), virtual-call result at `+0x20` (`0x1411C20A6`), and selector zero at `+0x28` (`0x1411C20AA`) | [Installation assembly](../Evidence/provider-sender-installation-assembly.md), [existing complete creator pseudocode](../Evidence/delivery-function-1411c0e80.md) |
| Pass sender in setup bundle | `0x1411C20C2` stores sender into `var_340`. Bundle base `var_358`, passed in `rdx` at `0x1411C220B`, places it at input `+0x18`. `rcx = r14`; guard call `0x1411C2212` selects secondary slot `+8` | Same installation capture; `0x358 - 0x340 = 0x18` |
| Move into primary provider | Setup saves input `rdx` in `var_70` at `0x147942FFD` and incoming secondary `rcx` in `rsi` at `0x147943004`. `0x147943616` loads input `+0x18`; `0x14794361A` clears it; `0x147943629` stores sender at `[rsi+0x160]` | [Setup prefix and store](../Evidence/provider-sender-installation-assembly.md); [bounded register/input-slot search](../Evidence/provider-sender-register-provenance.md) |
| Account for interface adjustment | Incoming secondary is primary `+0xA0`, hence `+0xA0 + 0x160 = +0x200`. Setup itself forms primary `rsi-0xA0` at `0x14794303E`. Old pointee, if nonnull, is passed to its slot `+0` with `edx = 1` at `0x147943640` | Same setup/store capture; destruction-like replacement is observed, full source ownership type UNKNOWN |

The setup prefix-to-store listing search found the saved input and original `rsi` assignment, with no intervening matching `rsi` destination or input-slot store in that bounded range. This supports the register trace; it is not a global alias/lifetime proof. Setup's captured pseudocode is [explicitly truncated](../Evidence/provider-initialization-147942fd0.md); the assignment above is established from assembly.

## Sender selector and downstream calls

Exact table bytes and the dispatcher's complete 14 instructions are in [installation evidence](../Evidence/provider-sender-installation-assembly.md) and [slot evidence](../Evidence/provider-sender-slot-142b4e750.md).

| Sender table offset | Target | Use |
| --- | --- | --- |
| `+0x10` | `0x142B4E750` | Reads sender `+0x28`; selects another entry of the same table; preserves the packet in `rdx` on normal branches |
| `+0x20` | `0x142B4EF20` | Selected for byte zero; copies sender `+0x18` into packet `+0x10`, selects/defaults a recipient-like record, then calls `sub_142B4E820` with fourth argument zero |
| `+0x48` | `0x142B4F1C0` | Selected for byte one; if sender `+0x48` is nonnull, collects records and invokes sender slot `+0x38` with a vector-like range and packet |
| `+0x38` | `0x142B4EC90` | Iterates selected records, with possible interceptor early return; writes header/payload and conditionally forwards each record |

At `0x142B4E75E` the dispatcher selects offset `0x48` for selector one; at `0x142B4E76E` it selects `0x20` for zero. Other selector values call `sub_1408D2AB0` at `0x142B4E769`; no source exception/enum name is assigned. [Branch pseudocode and complete assembly: 136 / 119 instructions](../Evidence/provider-sender-dispatch-branches.md). The creator initializes zero; this pass has not established later selector transitions or the lifetime of sender `+0x48`.

## Packet writer and new transport boundary

Let `N` denote the pointer stored at **sender `+0x20`**, without assuming a source class. Its value comes from creator context secondary `+0x30`, virtual slot `+0x48`, called at `0x1411C2008` and stored at sender `+0x20` at `0x1411C20A6`.

CONFIRMED zero-selector branch: `sub_142B4EF20` loads `N` at `0x142B4EF6A`, then calls `sub_142B4E820` with `rcx = N+0x20` at `0x142B4F15A`. The callee may return after an interceptor. Otherwise it composes the unsigned 32-bit header value as:

```text
packet_slot_08(packet) | (uint8_t(fourth_argument) << 10) | (packet[0x10] << 12)
```

The shifts/ORs are at `0x142B4EA01`–`0x142B4EA0E`; no additional output masks are observed in this range. It invokes stream slot `+0x60` at `0x142B4EA29`, then packet slot `+0x28` at `0x142B4EA43`. The stream argument is `rcx_input+0x190`, therefore `N+0x1B0`. At the packet-writer call, `rcx` is packet, `rdx` stream, `r8` the stored value from routing input `+0x230`, and `r9` the result supplied through routing input `+0x238`. Do not interpret the header-call's earlier zero `r9d` as the payload writer's mode argument. [Complete 276-instruction assembly and pseudocode](../Evidence/provider-sender-packet-routing.md).

CONFIRMED selector-one vector branch: `sub_142B4EC90` composes the analogous header from packet slot `+8`, record byte `+0xB0` shifted 10 and packet byte `+0x10` shifted 12; it uses stream at `N+0x1A8` and calls packet writer `+0x28` at `0x142B4EE60`. It invokes `sub_142B713F0` with routing input `N+0x18` at `0x142B4EE7A`. Keep these bases separate from the zero-selector branch's `N+0x20`. [Complete 161-instruction assembly](../Evidence/provider-sender-packet-routing.md).

The packet writer slot is already identified as `sub_1452244C0` for Login. This connects the concrete sender to that payload entry; the concrete stream vptr and conversion/mode inputs on these paths still require provenance tracing. Header arithmetic alone does not prove VarUInt output: stream slot `+0x60` must be resolved. [Existing Login writer/table evidence](Login.md), [receive header evidence](../Serialization/PacketHeader.md).

CONFIRMED `sub_142B713F0`: after observer-like calls, searches an entry-pointer range at its routing input `+0xC0/+0xC8`, checks record/entry integers at `+0xA8` and `sub_142B644A0`, requires matched entry byte `+0x199` zero, and loads entry member `+0x118` at `0x142B7151E`. If nonnull, it tail-calls that interface's slot `+8` at `0x142B71554`, with `rdx` the original fourth argument (serialized string-like object), `r8d` packet dword `+0xC`, and `r9d` packet dword `+0x28`. Source meanings of the last two values remain UNKNOWN. [Complete 180-instruction assembly](../Evidence/provider-sender-connection-handoff-assembly.md), [pseudocode](../Evidence/provider-sender-state-and-handoff.md). This is the newly identified unresolved connection/transport boundary.

```mermaid
flowchart TD
    C[Creator: sender table 0x1503BBC40] --> B[Setup input +0x18]
    B --> P[Provider secondary +0x160 = primary +0x200]
    P --> G[Getter to Login context +0x80]
    G --> D[Slot +0x10: sub_142B4E750]
    D --> Z[Selector 0: sub_142B4EF20]
    D --> O[Selector 1: sub_142B4F1C0]
    Z --> R[sub_142B4E820]
    O --> V[sub_142B4EC90]
    R --> W[Conditional header and packet writer calls]
    V --> W
    W --> H[sub_142B713F0: conditional entry match]
    H --> U[Entry +0x118 interface, slot +8: target UNKNOWN]
```

## Recovered interfaces and exact bytes

Windows x64 ABI. These prototypes retain IDA's recovered integer/pointer spellings and return residues; no send-success status or original class names are established.

| VA / RVA | Recovered prototype or machine arguments |
| --- | --- |
| `0x147942FD0` / `0x7942FD0` | `__int64 __fastcall sub_147942FD0(__int64 a1, __int64 a2)`; secondary provider interface, setup bundle |
| `0x142B4E750` / `0x2B4E750` | IDA renders only `__int64 a1`; assembly also forwards live `rdx` packet. Do not promote the one-argument recovery to an exact prototype |
| `0x142B4EF20` / `0x2B4EF20` | `unsigned __int64 __fastcall sub_142B4EF20(unsigned __int64 a1, __int64 a2)`; sender, packet |
| `0x142B4F1C0` / `0x2B4F1C0` | `__int64 *__fastcall sub_142B4F1C0(_QWORD *a1, __int64 a2)`; sender, packet |
| `0x142B4EC90` / `0x2B4EC90` | `unsigned __int64 __fastcall sub_142B4EC90(unsigned __int64 a1, __int64 *a2, unsigned __int8 *a3)`; sender, record range, packet |
| `0x142B4E820` / `0x2B4E820` | `__int64 __fastcall sub_142B4E820(_QWORD *a1, _DWORD *a2, unsigned __int8 *a3, unsigned __int8 a4)`; routing base, record, packet, byte used in header |
| `0x142B713F0` / `0x2B713F0` | `__int128 *__fastcall sub_142B713F0(__int64 a1, __int64 a2, __int64 a3, __int64 a4)`; routing base, record, packet, serialized string-like storage |

Exact 32-byte AMD64 entry pattern for `sub_142B4E750`, from [IDA bytes](../Evidence/provider-sender-entry-bytes.md):

```text
48 83 EC 28 44 0F B6 41 28 45 85 C0 74 10 B8 48 00 00 00 41 83 F8 01 74 0A E8 42 43 D8 FD B8 20
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`. This pattern includes a relative call displacement and ends inside an instruction; use it only as an exact contiguous byte-search pattern for this database. Uniqueness and cross-build stability are UNKNOWN. It is separate from the central 21-pattern inventory.

## Limits and next targets

The independent callback `sub_143FDAA70` remains unjoined. Additional [owner](../Evidence/provider-sender-owner-143ed81a0.md) and [creator](../Evidence/provider-sender-creator-14128ae90.md) decompilations are navigation leads, not an alternative sender proof. No IDB mutation, analyzed-binary execution or live server test was performed.

Next: resolve the matched entry `+0x118` interface's construction/table and slot `+8`; prove the concrete output-stream table and mode inputs for both sender selector branches; trace selector changes, primary `+0x200` replacements and any later context `+0x80` changes. [Artifact verification](../Evidence/sender-documentation-checks.md).
