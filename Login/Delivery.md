# Login delivery, context provenance and server boundaries

Database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, session `ab1c78d6`, examined 2026-12-17. All RVAs are provisional `VA - 0x140000000`. These are usage-derived relationships, not recovered class declarations. [Header/factory/reader/dispatch trace](../Serialization/PacketHeader.md).

## Outgoing context pointer: established portion

CONFIRMED: `sub_143EE2E40` invokes slot `+0x10` of the interface at its original context `+0x80` at `0x143EE4684`, with the locally constructed version-2259 Login packet in `rdx`. Its `rsi` holds original `rcx`. [Complete caller assembly](../Evidence/full-assembly-143ee2e40.md).

CONFIRMED construction chain:

| Function VA / provisional RVA | Observed operation | Evidence |
| --- | --- | --- |
| `sub_143EE01A0`, `0x143EE01A0` / `0x3EE01A0` | Forwards original object/input to `sub_1479C1AF0` at `0x143EE01C9`; installs context table `0x15045BEC0` at `0x143EE01D5` | [Pseudocode](../Evidence/delivery-function-143ee01a0.md), [complete assembly, 384 instructions](../Evidence/delivery-assembly-143ee01a0.md) |
| `sub_1479C1AF0`, `0x1479C1AF0` / `0x79C1AF0` | Copies input `+0x20` to context `+0x80` at `0x1479C1CDA` / `0x1479C1CDE`; saved original context reaches `rdx` via `var_48` | [Pseudocode](../Evidence/delivery-function-1479c1af0.md), [complete assembly, 1916 instructions](../Evidence/delivery-assembly-1479c1af0.md) |
| `sub_141285B90`, `0x141285B90` / `0x1285B90` | Calls provider slot `+0x840` at `0x141286078`; stores result in input `+0x20` (`var_5D0` relative to `var_5F0`) at `0x14128607B`; passes input to context constructor at `0x141287C9E` | [Truncated pseudocode](../Evidence/delivery-function-141285b90.md), [complete assembly, 3517 instructions](../Evidence/delivery-assembly-141285b90.md) |

At `0x14128605D`, provider `rcx` comes from the first word of this function's third argument. CONFIRMED follow-up: for the creator path through `sub_1411C0E80`, callable installation/transfer and invocation in `sub_147952F40` identify this provider as the primary object constructed by `sub_14793EDC0`, table `0x1505B31B0`. Slot `+0x840` resolves to `sub_1479720D0`, returning provider `+0x200`. The sender follow-up resolves its installed table to `0x1503BBC40` and slot `+0x10` to `sub_142B4E750`, conditional on no later replacement. [Provider proof](Provider.md), [sender construction, secondary-base store and routing](Sender.md), [context entry xrefs](../Evidence/login-delivery-entry-xrefs.md), [constructor/helper xrefs](../Evidence/packet-dispatch-bytes-and-xrefs.md).

## Provider getter resolved; callback candidate remains separate

CONFIRMED: constructor `sub_14793EDC0` (VA `0x14793EDC0`, RVA `0x793EDC0`) installs primary table `0x1505B31B0` at object `+0`. That table's slot `+0x840`, entry `0x1505B39F0`, contains `sub_1479720D0` (VA `0x1479720D0`, RVA `0x79720D0`), a two-instruction getter of object `+0x200`. Previously independent, this getter is now joined to the Login context path by the provider's `+0x140` callable and its live argument bundle. [Identity proof](Provider.md), [constructor prefix](../Evidence/delivery-provider-constructor-prefix.md), [complete constructor assembly, 3407 instructions](../Evidence/delivery-assembly-14793edc0.md), [slot bytes](../Evidence/login-delivery-table-slots.md), [getter pseudocode](../Evidence/delivery-function-1479720d0-checked.md), [getter assembly](../Evidence/delivery-assembly-1479720d0.md), [xrefs](../Evidence/packet-dispatch-bytes-and-xrefs.md).

CONFIRMED, independently: callback `sub_143FDAA70` (VA `0x143FDAA70`, RVA `0x3FDAA70`) copies callback `+0x18` to its target `+0x200` at `0x143FDAA98`. It also stores a timestamp and state bytes whose enum names remain UNKNOWN. Constructor `sub_142AF68D0` installs callback table `0x15045F730` and captures its own original object pointer at callback `+0x18` at `0x142AF926D`. [Callback pseudocode](../Evidence/delivery-function-143fdaa70.md), [bounded setup assembly](../Evidence/login-sender-callback-setup-assembly.md), [constructor prefix](../Evidence/login-sender-constructor-prefix.md). No proof currently identifies the callback target as the provider object used above.

The captured constructor object has primary table `0x1503B94A0` at `+0`, secondary tables `0x1503BA180` at `+0x18` and `0x1503BA1D0` at `+0x20`. Its primary slot `+0x10` resolves to `sub_142B178B0`, whose captured body performs teardown/state cleanup. This does not establish the desired Login send implementation. [Table bytes](../Evidence/login-delivery-table-slots.md), [candidate pseudocode](../Evidence/delivery-function-142b178b0-checked.md). Matching member offsets and plausible class associations are insufficient to join this callback to the now-identified provider. The concrete sender is independently established by [creator/setup pointer flow](Sender.md); this callback's invocation target and relationship remain UNKNOWN.

## Compatible server Login implementation

CONFIRMED: [Login dispatch adapter](../Evidence/login-dispatch-adapter.md) invokes selected handler slot `+0x838`. Entry `0x1505A62B8` of table `0x1505A5A80` contains `sub_147646520` (VA `0x147646520`, RVA `0x7646520`). Constructor `sub_14762F5F0` installs this table at its object `+0x10` at `0x14762F73E`. The handler subtracts `0x10` from its incoming interface pointer at `0x147646553`, corroborating that secondary-interface layout. [Table bytes, constructor prefix and xrefs](../Evidence/login-server-handler-table.md), [handler pseudocode/xrefs](../Evidence/login-server-handler-candidate.md), [complete handler assembly, 1308 instructions](../Evidence/login-server-assembly-147646520.md).

CONFIRMED observed operations in this handler: it invokes a primary-object virtual method at `0x147646573` using the connection-like input and packet; reads request pointer from packet `+0x38` at `0x1476465A2`; follows conditional request/authentication processing; and conditionally calls `sub_147647FB0` at `0x147646B13`. That callee (VA `0x147647FB0`, RVA `0x7647FB0`) contains this diagnostic source signature:

```cpp
void __cdecl ServerNetworkHandler::_processValidatedLoginPacket(
    const NetworkIdentifier &, std::shared_ptr<LoginPacket>,
    const PlayerAuthenticationInfo &, const brstd::optional<MessToken> &)
```

The signature literal at `0x150BA3F6C` is referenced at `0x1476480A4`; source-file text identifies `ServerNetworkHandler.cpp`. It establishes the diagnostic's text, not the exact ABI of the decompiled routine. INFERRED: `sub_147646520` implements this server object's Login handler, supported by its compatible slot, secondary-interface adjustment, request access and direct call to the named Login continuation. Runtime insertion of this object into `sub_142B6C910`'s selected handler entries has not yet been traced.

CONFIRMED: `sub_147647FB0` retains/copies input state into callback storage, installs callback table `0x1505A6520`, calls `sub_147671380` at `0x1476482AE`, then `sub_14110A7C0` at `0x1476482F5`. Their complete scheduling/completion semantics remain UNKNOWN. [Diagnostic xrefs](../Evidence/login-server-diagnostic-xrefs.md), [continuation pseudocode and callers](../Evidence/login-server-validated-continuation.md), [complete continuation assembly, 637 instructions](../Evidence/login-server-assembly-147647fb0.md).

This establishes server-oriented Login processing code in the current client database. It does not prove live server acceptance, complete token/signature policy or successful authentication. In particular, the name `_processValidatedLoginPacket` must not replace inspection of the validation callers and callback body.

## Remaining concrete steps

The [RequestNetworkSettings follow-up](../Serialization/RequestNetworkSettings.md) identifies another local method, `sub_143EE1170`, constructing version 2259 and invoking context `+0x80` interface slot `+0x10`. The shared installed receiver is now [sender table `0x1503BBC40`](Sender.md). The same server secondary table maps handler slot `+0x208` to settings implementation `sub_147653380`; runtime registration is still open.

The sender construction and slot `+0x10` are resolved for this path. Next trace `sub_142B713F0`'s matched-entry `+0x118` interface, slot `+8`, concrete output-stream and writer-mode inputs, and later provider/context replacements. Separately, trace registration of the server secondary interface into the network object's four handler entries, primary virtual validation called at `0x147646573`, `sub_147647C10`, and callback table `0x1505A6520` into authentication completion. Keep receive dispatch, local outgoing handoff and transport delivery as distinct evidence boundaries.
