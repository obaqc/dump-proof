# RequestNetworkSettings: selector, payload and handler boundary

Database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, session `ab1c78d6`, examined 2026-12-17/18. RVAs are provisional `VA - 0x140000000`. [Packet inventory page](../Packets/unresolved_id_193.md), [application header and shared receive caller](PacketHeader.md). CONFIRMED below refers to static instructions and data; runtime registration and live delivery remain UNKNOWN.

## Identity and factory selection

CONFIRMED: `sub_142B65520` case 193 reaches `0x142B65DB8` and calls `sub_142B7CEC0` at `0x142B65DBB`. The signed switch entry at `0x1503BDB8C` is `0xF27A8530`; adding its signed value to base `0x1503BD888` yields `0x142B65DB8`. The selector is extracted from the application's unsigned VarInt header by the previously traced caller, so **193 is established as the input packet selector**, independently of reflection metadata.

The constructor allocates `0x48` bytes, installs table `0x1505658F0` at allocation `+0x10` and returns that interior packet pointer plus the allocation/control pointer. Packet table slot `+0x10`, entry `0x150565900`, points to `sub_146C7CB90`, which returns the literal address `0x150817842` and length 28. The saved bytes and string read spell `RequestNetworkSettingsPacket`. Slot `+8` points to `sub_146C7CB80`, whose two instructions return 193. [Constructor, name getter, tables and xrefs](../Evidence/settings-identity-factory.md), [exact case-193 entry](../Evidence/settings-payload-pseudocode.md), [factory branch assembly, ID getter and literal](../Evidence/settings-final-slot-checks.md).

The earlier exploratory byte read at `0x1503BDA8C` in the identity capture is unrelated to case 193. The corrected entry is `0x1503BDB8C`; only the corrected read is used in the calculation above.

## Object and table offsets

| Base | Offset | CONFIRMED observation |
| --- | --- | --- |
| Packet | `+0` | Vptr `0x1505658F0` |
| Packet | `+0x20` | Address of static dispatch object `0x1538FA2A0`; constructor uses `lea` at `0x142B7CF67`, store at `0x142B7CF6E` |
| Packet | `+0x30` | 32-bit version bits; factory default `0xFFFFFFFF`, from qword store `0x1FFFFFFFF` at allocation `+0x40` / packet `+0x30` |
| Packet | `+0x34` | Neighboring 32-bit value initialized to 1 by the same store; meaning UNKNOWN; not a second ordinary payload field |
| Packet vtable | `+0x28` / entry `0x150565918` | Serialization entry `sub_146C7CBB0` |
| Packet vtable | `+0x48` / entry `0x150565938` | Read wrapper `sub_146C7CC50` |
| Packet vtable | `+0x80` / entry `0x150565970` | Payload reader `sub_146C7D720` |
| Static dispatch object | `+0` | Vptr `0x1503BD000`; slot `+8`, entry `0x1503BD008`, points to `sub_142B97A40` |

Allocation size includes 16 bytes before the returned packet. This is not a recovered source `sizeof` declaration. Vtable slot `+0x20` and packet member `+0x20` remain distinct.

## Ordinary payload reading and validation

| Field | Type | Example | Description | Evidence |
| --- | --- | --- | --- | --- |
| Client network version (descriptive name) | Four-byte big-endian value, stored as 32 bits; server compares it as signed `int` | `2259`, bytes `00 00 08 D3` | Only ordinary payload read; stored at packet `+0x30` after successful primitive result | `sub_146C7D720`: call `0x146C7D7F1`, comparison `0x146C7D80D`, store `0x146C7DAFD`; primitive `sub_141110730` swaps at `0x141110796` |

CONFIRMED: the reader queries packet mode through slot `+0x60`; modes 3, 4 and 5 delegate to `sub_146D515F0`. Its ordinary branch invokes the already established BE32 primitive. On successful input with value different from 2259, it sets input cursor `+0x38` to byte count `+0x30` at `0x146C7D814`–`0x146C7D818`. It still stores that version and constructs success. This is **not an unconditional version-mismatch read rejection**.

The wrapper calls reader slot `+0x80` at `0x146C7CC8B`. Following reader success, it checks stream error `+0x40` and cursor/count equality; failure constructs numeric error 104 at `0x146C7CE14`. Thus a mismatched version can bypass the trailing-byte consumption check by advancing to the end, while version 2259 leaves the cursor after the four-byte field. A short primitive read propagates the error path. Error enum names, alternate schemas and preceding framing remain UNKNOWN. The wrapper's recovered three-argument declaration omits the live fourth argument: `r9` survives into the payload reader.

Evidence: [pseudocode](../Evidence/settings-payload-pseudocode.md), reader assembly [offset 0](../Evidence/settings-reader-assembly-0.md), [offset 300](../Evidence/settings-assembly-followup.md), [offset 600](../Evidence/settings-output-caller-and-tails.md): 609 actual instructions, complete. [Wrapper assembly](../Evidence/settings-wrapper-assembly-0.md): 211 instructions, complete. [Primitive pseudocode](../Evidence/function-141110730.md), [primitive assembly](../Evidence/assembly-141110730.md).

## Serialization and local outgoing construction

CONFIRMED: ordinary serialization entry `sub_146C7CBB0` loads packet `+0x30` into `edx` at `0x146C7CC1C`, selects output interface slot `+0x40` at `0x146C7CC21`, and tail-calls it at `0x146C7CC44`, with `rcx` equal to its second input, `r8` a diagnostic/data address and zero in `r9d`. This branch makes one payload output call. Modes 3/4/5 instead tail-call `sub_146D50BD0`; override bit 32 of the fourth input can replace the queried mode. [Complete 50-instruction entry assembly](../Evidence/settings-writerentry-assembly-0.md).

CONFIRMED independently: concrete stream table `0x15031CD20` slot `+0x40`, entry `0x15031CD60`, contains `sub_141110A20`. That implementation byte-swaps `edx` at `0x141110A37`, appends four bytes to its string-like destination, and updates buffer pointer/count. It is installed at network object `+0x190` by constructor `sub_142B6B240` at `0x142B6B587`. **UNKNOWN:** a concrete invocation joining this network member to RequestNetworkSettings's output argument. The slot match is a candidate output implementation, not proof of the actual sending path. [Primitive pseudocode/45-instruction assembly/xrefs](../Evidence/settings-outgoing-and-server.md), [table bytes](../Evidence/settings-assembly-followup.md), [constructor pseudocode and first assembly page](../Evidence/settings-output-caller-and-tails.md), [second page](../Evidence/settings-concrete-output-navigation.md), [final page](../Evidence/settings-serialization-method.md). Constructor assembly totals 737 actual instructions.

The additional table `0x150318C00` found during navigation belongs to another adapter interface. Its slot `+0x40` is `sub_141035A60`, which forwards to underlying slot `+0x78` with diagnostic `VarInt64`. It must not be substituted into the packet's output argument on the basis of similar table shape. [Adapter table](../Evidence/settings-output-adapter-table.md), [seven-instruction adapter](../Evidence/settings-output-integer-adapter.md).

CONFIRMED: `sub_143EE1170` constructs a local packet with the established table, stores qword `0x1000008D3` at local packet `+0x30` (`0x143EE1263`) and invokes interface slot `+0x10` from context `+0x80` at `0x143EE1282`. This supplies version 2259. INFERRED: local outgoing RequestNetworkSettings handoff, supported by the named table, serialization/read evidence and registrar description. For the traced creator/setup path, the shared receiver is now sender table `0x1503BBC40`, slot `+0x10` → `sub_142B4E750`; [sender evidence](../Login/Sender.md) traces conditional header/packet-writer calls and a connection-interface boundary. Concrete output-stream vptr, writer mode and transport delivery remain unresolved. [Pseudocode and complete 58-instruction assembly](../Evidence/settings-outgoing-and-server.md). A stack-constructed packet here must not be assumed to inherit every heap-factory member initialization.

The navigation capture named `settings-writer-assembly-0.md` actually contains `sub_146C7D480`, a reflection-context setup wrapper installed at packet slot `+0x78`; it calls reader slot `+0x80`. It is not the ordinary writer. Likewise, `settings-serialization-method.md` contains `sub_142B6C710`, a state-processing method; its filename is a navigation label. Those captures do not establish a concrete send routine.

## Selected handler and server-oriented version policy

CONFIRMED: after successful reading and intervening caller policy branches, the shared receive caller can invoke packet member `+0x20` slot `+8`. Here `sub_142B97A40` changes `rcx` to the selected handler interface, replaces `r8` with the **packet pointer** from the pair in `r9`, leaves the connection-like input in `rdx`, then tail-calls handler slot `+0x208`. Unlike the Login adapter, this six-instruction adapter does not make a retained pair copy. [Complete adapter assembly](../Evidence/settings-dispatch-assembly-0.md).

Entry `0x1505A5C88 = 0x1505A5A80 + 0x208` contains `sub_147653380`. The table is the previously traced server secondary interface installed at object `+0x10`. This handler reads version at packet `+0x30` (`0x1476533BB`) and compares with 2259 (`0x1476533C9` comparison, branch at `0x1476533CF`). Its primary-base adjustment is formed from interface `-0x10`. [Slot bytes/xrefs](../Evidence/settings-primitives-and-dispatch-leads.md), [handler pseudocode](../Evidence/settings-outgoing-and-server.md), [assembly first 300 instructions](../Evidence/settings-assembly-followup.md), [final 24 instructions](../Evidence/settings-output-caller-and-tails.md), [server table installation](../Evidence/login-server-handler-table.md).

| Branch | CONFIRMED observed behavior | Limits |
| --- | --- | --- |
| Version != 2259 | Constructs object with vptr `0x150448410`, sets one integer to `(version >= 2259) + 1`, invokes interface slot `+0x28` at `0x147653550`; calls `sub_1476353E0` with numeric reason 34 for signed version >=2259, otherwise 35 | Response identity, status enum and reason enum names UNKNOWN |
| Version == 2259 | Copies configuration fields into object with vptr `0x150447F00`, invokes the same output slot at `0x147653490`, searches connection-like entries and conditionally invokes entry `+0x118` interface slot `+0x20` at `0x14765371D` using callback object table `0x1505A66D0` | Full response schema, callback behavior and compression/encryption activation UNKNOWN |

INFERRED: server RequestNetworkSettings handler, combining its compatible table slot, packet version access, version policy, configuration response and the registrar's client-initiation description. Runtime insertion into the receive caller's four handler entries is still UNKNOWN. No complete state machine or successful client/server exchange is claimed.

## Illustrative payload bytes

This constructs only the four-byte ordinary payload understood by the confirmed reader. It is not a datagram, a complete packet writer or a transport example. The range check is an example API choice, not a recovered binary validation rule.

```js
function requestNetworkSettingsPayload(version = 2259) {
  if (!Number.isInteger(version) || version < -0x80000000 || version > 0x7fffffff) {
    throw new RangeError("expected a signed 32-bit version");
  }
  const bytes = new Uint8Array(4);
  new DataView(bytes.buffer).setInt32(0, version, false);
  return bytes;
}
```

## Next evidence targets

Resolve the interface invoked by `sub_143EE1170`, connect the packet output argument to an instantiated stream, recover response identities from tables `0x150448410` and `0x150447F00`, inspect `sub_1476353E0` and callback table `0x1505A66D0`, and trace handler registration. Retain transport framing and protection as separate questions. [Artifact verification](../Evidence/settings-documentation-checks.md).
