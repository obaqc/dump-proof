# Application packet header, factory and Login dispatch

Database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`, examined 2026-12-17. RVAs use provisional base `0x140000000`. Function names are IDA names; descriptive roles are analysis labels. This traces parsing of an application input buffer, not a complete transport datagram, batch decoder or authenticated network exchange.

## Header to factory

CONFIRMED: `sub_142B6C910` (VA `0x142B6C910`, RVA `0x2B6C910`) constructs an input object with table `0x150286938` at `0x142B6D787`. Its call at `0x142B6D7E3` invokes unsigned VarInt reader `sub_141112350`. The successful result is loaded into `ebx` at `0x142B6D867`, following result-context helper `sub_140CE7680`. The subsequent instructions extract:

| Value | Operation | Use / evidence |
| --- | --- | --- |
| Packet selector | `header & 0x3FF` | `0x142B6D937`–`0x142B6D93A`; stored at `0x142B6D98E`, passed as `edx` to factory at `0x142B6DA22` |
| Two-bit field A | `(header >> 10) & 3` | `0x142B6D910`–`0x142B6D915`; selects one of four entries at network object `+0x1E0 + 8*A` through equivalent `(header >> 7) & 0x18` arithmetic |
| Two-bit field B | `(header >> 12) & 3` | `0x142B6D941`–`0x142B6D944`; stored into packet byte `+0x10` at `0x142B6DC7F` |

The sender/recipient subclient interpretation of A/B remains UNKNOWN here. These operations establish bit positions and routing uses; they do not establish a requirement that higher bits be zero. Failed-read policy, all preceding framing, header writing and transport delivery are not established by these extraction instructions.

CONFIRMED: factory `sub_142B65520` (VA `0x142B65520`, RVA `0x2B65520`) switches on its second integer argument. Case `1` reaches `0x142B66160` and calls confirmed Login constructor `sub_142B71770` at `0x142B66163`. The constructor installs Login vtable `0x1503BD700`. Thus selector `1` identifies Login in this input path, independently of the reflection registry. The default branch clears the two-word output. The switch range check compares with `0x170` (368); this is a maximum selector bound, not the number of implemented packet types.

Evidence: [complete caller assembly, 2764 instructions](../Evidence/delivery-assembly-142b6c910.md), [factory pseudocode](../Evidence/delivery-function-142b65520.md), [bounded factory assembly, table entries and xrefs](../Evidence/packet-factory-branches-and-xrefs.md), [constructor assembly](../Evidence/full-assembly-142b71770.md). The signed relative switch entry for case 1 is at `0x1503BD88C`, relative to table base `0x1503BD888`, and resolves to `0x142B66160`. The factory's captured pseudocode lists 243 explicit non-default case labels; this is not an audit of their identities or a replacement for the 244-entry reflection catalog.

## Concrete input and Login reader

CONFIRMED: table `0x150286938` slot `+8` contains `sub_14110F1F0` (VA `0x14110F1F0`, RVA `0x110F1F0`). It uses input pointer `+0x28`, byte count `+0x30`, cursor `+0x38` and error byte `+0x40`. It checks addition overflow and remaining bytes before copying; failure sets the error byte and cursor to the end. Its diagnostic names `BinaryStream read()`. [Pseudocode and complete 111-instruction assembly](../Evidence/packet-header-input-primitive.md), [table bytes](../Evidence/packet-header-reader-wrapper-assembly.md). The same local input object is supplied to the packet read wrapper below.

CONFIRMED path through the constructed Login object:

1. The caller invokes packet slot `+0x20` at `0x142B6DBEF`. Login resolves this to size-check helper `sub_142B839C0`, not a payload reader.
2. After the successful size-check branch, packet slot `+0x48` is invoked at `0x142B6DC98`, with packet in `rcx`, result storage in `rdx`, input object in `r8` and conversion context in `r9`.
3. Login table entry `0x1503BD748` contains `sub_145224640`. This wrapper loads packet slot `+0x80` at `0x145224670` and calls it at `0x14522467B`, preserving input in `r8` and context in `r9` while replacing result storage in `rdx`.
4. Slot `+0x80`, entry `0x1503BD780`, contains `sub_145225120`, the [already traced Login reader](../Login/Login.md). Ordinary mode reads BE32 version and, for version 2259, a VarUInt-length request.
5. The wrapper checks stream error/consumption after a successful payload read. A stream error or unequal cursor/count constructs numeric error `104`; its enum name remains UNKNOWN.

Evidence: [caller assembly](../Evidence/delivery-assembly-142b6c910.md), [Login table bytes](../Evidence/packet-header-login-reader-slots.md), [wrapper assembly prefix](../Evidence/packet-header-reader-wrapper-assembly.md), [wrapper pseudocode](../Evidence/login-function-145224640.md), [size-check pseudocode](../Evidence/function-142b839c0.md). The wrapper's recovered three-argument prototype omits the live fourth argument; no repaired source declaration is asserted.

## Dispatch after reading

CONFIRMED: a subsequent path loads packet member `+0x20` at `0x142B6E292`, checks it for null and invokes that object's slot `+8` at `0x142B6E2B7`. Arguments are the member object, connection-like source pointer, selected handler interface, and address of the packet/control-pointer pair. Intervening policy/observer calls and alternate branches remain in the complete assembly; this is not an unconditional dispatch guarantee for every input.

Login factory instructions at `0x142B7181E`–`0x142B71825` use `lea` to store the **address** `0x1538F9DE8` into packet `+0x20`. This distinction is visible in machine bytes despite ambiguous decompiler array notation. At `0x1538F9DE8`, the first pointer is `0x1503BC670`; its slot `+8`, entry `0x1503BC678`, contains `sub_142B96330` (VA `0x142B96330`, RVA `0x2B96330`).

CONFIRMED: this adapter copies the packet/control pair, increments control `+8` when nonnull, changes `rcx` to the selected handler, leaves the connection-like pointer in `rdx`, places the copied pair address in `r8`, and invokes handler slot `+0x838` at `0x142B96381`. The decompiled integer return is cookie-check residue, not a proven delivery status.

Evidence: [factory bytes and dispatch xrefs](../Evidence/packet-dispatch-bytes-and-xrefs.md), [member-object bytes/xref](../Evidence/login-dispatch-object-navigation.md), [factory assembly](../Evidence/full-assembly-142b71770.md), [adapter pseudocode and complete 31-instruction assembly](../Evidence/login-dispatch-adapter.md). The compatible server implementation is described in [Login delivery and server boundaries](../Login/Delivery.md).

```mermaid
flowchart TD
    I[Application input buffer] --> U[sub_141112350: VarUInt header]
    U --> B[Low 10 bits: selector]
    B --> F[sub_142B65520: factory]
    F -->|selector 1| L[sub_142B71770: Login object]
    L --> W[Packet slot +0x48: sub_145224640]
    W --> R[Packet slot +0x80: sub_145225120]
    R --> D[Conditional member +0x20 dispatch]
    D --> A[sub_142B96330]
    A --> H[Selected handler slot +0x838]
    H -. receiver table registration unresolved .-> S[sub_147646520: compatible server implementation]
```

The diagram omits validation failures, policy calls, cleanup and alternate modes. It describes local calls and table resolution, not an observed live login.

## Illustrative JavaScript

This accepts an already decoded unsigned 32-bit header. It does not parse framing or impose unobserved canonicality rules.

```js
function unpackApplicationHeader(header) {
  if (!Number.isInteger(header) || header < 0 || header > 0xffffffff) {
    throw new RangeError("expected a decoded uint32 header");
  }
  return {
    packetSelector: header & 0x3ff,
    fieldA: (header >>> 10) & 3,
    fieldB: (header >>> 12) & 3,
  };
}
```

CONFIRMED follow-up for a second identity: [RequestNetworkSettings](RequestNetworkSettings.md) independently resolves selector 193 through its factory, named table, BE32 version reader and handler slot `+0x208`.

UNKNOWN: header writer, meaning/policy of A/B and higher bits, packet batch framing, compression/encryption, actual runtime handler registration, final authentication result and send-side completion. Remaining registry entries require their own constructor/table trace before asserting matching wire IDs.
