# Outgoing Login provider identity and remaining sender boundary

Database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`, examined 2026-12-18. RVAs use provisional base `0x140000000`; independent image/hash confirmation remains UNKNOWN. Names below are existing IDA names. This extends [the outgoing context trace](Delivery.md) without establishing a live transmission.

## Result

CONFIRMED for the construction path through `sub_1411C0E80`: the provider supplied in the first word of `sub_141285B90`'s third argument is the same primary object constructed by `sub_14793EDC0` with table `0x1505B31B0`. Its slot `+0x840` resolves to `sub_1479720D0`, returning provider member `+0x200`. That pointer supplies context-constructor input `+0x20`, which is copied to Login context `+0x80` by the previously traced initializer.

CONFIRMED sender follow-up: creator `sub_1411C0E80` supplies table `0x1503BBC40` in setup input `+0x18`; setup `sub_147942FD0` receives provider `+0xA0` and moves it to secondary `+0x160`, hence primary **`+0x200`**. Its slot `+0x10` is `sub_142B4E750`, selecting branches by sender byte `+0x28`. [Construction, exact assignment, routing branches and connection handoff](Sender.md). Complete replacement/lifetime policy and transport delivery remain UNKNOWN. The independent callback `sub_143FDAA70` remains unconnected.

## Callable installation and object identity

| Step | CONFIRMED instructions / data | Evidence |
| --- | --- | --- |
| Install the context-allocation callable | `sub_1411C0E80` loads table `0x1503232C0` at `0x1411C168A`, stores it into local callable `v146` at `0x1411C1691`, and stores capture allocation pointer at `0x1411C178C` | [Existing complete creator pseudocode](../Evidence/delivery-function-1411c0e80.md); [56-instruction installation range](../Evidence/provider-callable-identity-assembly.md) |
| Construct the provider with that input bundle | The same creator passes `v71+2` as object and `&v127` as input to `sub_14793EDC0` at `0x1411C1A9D`; callable table local is input `+0x118` (`rsp+0x1A8 - rsp+0x90`) | [Creator pseudocode](../Evidence/delivery-function-1411c0e80.md); [17-instruction allocation/call range](../Evidence/provider-callable-identity-assembly.md) |
| Establish the primary provider table | Constructor preserves original object in `r13` at `0x14793EDF0`, loads `0x1505B31B0` at `0x14793EEB0`, stores it at object `+0` at `0x14793EEB7` | [Previously checked complete 3407-instruction assembly](../Evidence/delivery-assembly-14793edc0.md); [new untruncated address-free pseudocode](../Evidence/provider-callable-identity-assembly.md) |
| Move the callable into provider `+0x140` | `0x14793EFB0` forms object `+0x140`; `0x14793EFBF` loads input `+0x118`; `0x14793EFDF` invokes table slot `+0`; `0x14793EFEC` clears source table pointer and `0x14793EFF7` stores it at provider `+0x140` | [15-instruction transfer range](../Evidence/provider-callable-identity-assembly.md); complete constructor assembly above |
| Resolve its move and invocation entries | Table `0x1503232C0`: `+0` → `sub_1408AC860`, `+8` → `sub_141285B30`, `+0x10` → `sub_141285B90` | [Exact table bytes / installation xref](../Evidence/provider-callable-and-sender-tables.md); [move and cleanup pseudocode/assembly](../Evidence/provider-callable-move-and-xrefs.md) |

`sub_1408AC860` copies source wrapper `+8` to destination wrapper `+8` in three instructions. The constructor separately moves the wrapper's table pointer. Thus the transfer preserves the target callable and its captured allocation, rather than constructing a new provider association by matching offsets. Cleanup `sub_141285B30` uses that captured allocation and invokes `sub_1411C30B0`; this is a callable cleanup entry, not the invocation entry.

## The actual third argument

CONFIRMED: `sub_147952F40` preserves its original `rcx` provider in `rdi` at `0x147952F63`. It writes that same pointer into stack bundle `var_C0` at `0x147952F9D`. It also stores its second and third inputs into bundle `+8` (32 bits) and `+0x10` (pointer-sized); their source meanings are UNKNOWN here.

At `0x14795300B`, it loads the callable table from provider `+0x140`, forms the callable address at `0x147953012`, and loads invocation entry `+0x10` at `0x147953019`. At the guard call `0x147953028`, the live arguments are:

| Register | Value | Use in `sub_141285B90` |
| --- | --- | --- |
| `rcx` | Address of output storage `var_30` | First recovered argument; do not mistake it for provider `this` |
| `rdx` | Provider `+0x140`, the callable wrapper | Second recovered argument; its `+8` supplies the captured allocation |
| `r8` | Address of stack bundle `var_C0` | Third recovered argument; its first word is the original provider pointer |

Evidence: [complete pseudocode, 195-instruction assembly and xrefs](../Evidence/provider-callable-invocation-147952f40.md). At the invoked function's entry, `0x141285BBD` copies `r8` to `rdi`; at `0x14128605D`, `mov rcx, [rdi]` recovers the provider; `0x141286063` loads its slot `+0x840`; the guard call is `0x141286078`. These instructions were already saved in [complete allocation assembly](../Evidence/delivery-assembly-141285b90.md), and are now connected to the new caller's argument setup. Captured pseudocode for that large function remains truncated; it is not used to fill gaps in this register trace.

Direct callers of `sub_147952F40` are `sub_147953200` at `0x147953679` / `0x1479537AB` and `sub_147979D30` at `0x147979E7F` / `0x147979EC2`. [Complete incoming xref query](../Evidence/provider-callable-move-and-xrefs.md). The latter caller's complete 198-instruction assembly and pseudocode show conditional calls with mode-like integers 0 and 2 and its captured provider pointer; the meanings of those values and the complete connection state machine remain UNKNOWN. [Caller evidence](../Evidence/provider-context-creation-caller.md).

The former caller also has a concrete provider-table connection: `sub_14793EDC0` installs secondary table `0x1505B3E50` at primary provider `+0xA0` at `0x14793EF02`. Its entry `+0xD0`, address `0x1505B3F20`, contains `sub_147953200`. That routine preserves incoming interface in `rbx` at `0x147953233`, forms primary provider `rbx-0xA0` in `rdi` at `0x1479532D4`, then passes `rdi` in `rcx` at the two direct calls to `sub_147952F40`. [Secondary table, xrefs and call sites](../Evidence/provider-secondary-caller-identity.md), [40-instruction prefix and exact entry bytes](../Evidence/provider-secondary-caller-prefix.md), [eight-instruction adjustment range](../Evidence/provider-secondary-caller-adjustment.md), [caller pseudocode](../Evidence/provider-session-setup-147953200.md). These 80 scoped instructions provide the object-base connection; a complete assembly audit of the larger caller is not claimed.

## Getter to the existing Login handoff

Table `0x1505B31B0 + 0x840 = 0x1505B39F0` contains `0x1479720D0`. Its two instructions are `mov rax, [rcx+200h]` and `retn`. [Bytes](../Evidence/provider-callable-and-sender-tables.md), [pseudocode and complete assembly](../Evidence/provider-callable-move-and-xrefs.md). The source provider association is now supported by installation, wrapper transfer and the live third argument, rather than the getter's matching slot alone.

The previously checked downstream chain is unchanged: allocation caller stores result at input `+0x20` (`0x14128607B`); `sub_1479C1AF0` copies that value into context `+0x80` (`0x1479C1CDA` / `0x1479C1CDE`); `sub_143EE2E40` loads that interface and invokes slot `+0x10` at `0x143EE4684` with the local Login packet. [Downstream instructions and complete captures](Delivery.md).

```mermaid
flowchart TD
    C[sub_1411C0E80: input callable +0x118] --> P[sub_14793EDC0: provider table 0x1505B31B0]
    P --> M[Move callable into provider +0x140]
    M --> I[sub_147952F40: bundle first word = provider]
    I --> A[sub_141285B90: third argument = bundle]
    A --> G[Provider slot +0x840: sub_1479720D0]
    G --> S[Load pointer at provider +0x200]
    S --> X[Constructor input +0x20 to context +0x80]
    X --> L[Login handoff invokes interface slot +0x10]
    L --> U[Table 0x1503BBC40: sub_142B4E750]
    U --> V[Conditional serialization and connection handoff]
    V -. implementation unresolved .-> T[Connection entry +0x118, slot +8]
```

This establishes a static construction/invocation path, conditional on the callable and member values at invocation. It does not establish exclusive ownership, absence of later replacement or runtime execution in an authenticated exchange.

## Separate candidates and search limitations

`sub_143FDAA70` stores its capture into target `+0x200`, but no proven call passes this provider as its target. `sub_142AF68D0` captures its original object there; that object's primary slot `+0x10` resolves to teardown function `sub_142B178B0`. The new provider proof does not join that independent callback or promote teardown to packet sending. [Original callback and candidate evidence](Delivery.md).

Navigation captures are retained with explicit limits. `provider-member-140-navigation.md` did not validate returned byte-hit array lengths; zero filtered hits cannot support an absence claim. Later bounded callable evidence supersedes that search. `provider-sender-installation-147973280.md` contains an observer/state method whose incoming interface is adjusted by `-0x90`; its `+0x200` reference is not this primary provider member. `provider-member-installation-1479491c0.md` is a cancellation/state method; its byte hit writes stack storage, not provider `+0x200`. Nearby setter `sub_147972140` writes primary member `+0x208`, not `+0x200`. These rejected leads remain evidence of navigation only. [Evidence ledger](../Evidence/Index.md).

## Functions, exact bytes and next target

| Function VA / provisional RVA | Recovered role / prototype | Evidence |
| --- | --- | --- |
| `sub_147952F40`, `0x147952F40` / `0x7952F40` | `__int64 __fastcall sub_147952F40(_QWORD *a1, int a2, __int64 a3)`; provider, integer, pointer-like input; builds bundle, invokes stored callable, passes returned context to `sub_141E33910` | [Complete body and xrefs](../Evidence/provider-callable-invocation-147952f40.md); return is branch/cleanup-dependent, not an established status |
| `sub_1408AC860`, `0x1408AC860` / `0x8AC860` | `__int64 __fastcall sub_1408AC860(__int64 a1, __int64 a2)`; source/destination wrapper; copies captured pointer and returns copied bits | [Three-instruction assembly and pseudocode](../Evidence/provider-callable-move-and-xrefs.md) |
| `sub_141285B30`, `0x141285B30` / `0x1285B30` | `__int64 __fastcall sub_141285B30(__int64 a1)`; callable cleanup; no packet-delivery status established | [24-instruction assembly and pseudocode](../Evidence/provider-callable-move-and-xrefs.md) |
| `sub_147979D30`, `0x147979D30` / `0x7979D30` | `__int64 __fastcall sub_147979D30(__int64 a1, __int128 *a2)`; captured-provider wrapper and string-like input; conditional context creation, observed numeric branch returns | [Complete body and xrefs](../Evidence/provider-context-creation-caller.md); original source type names UNKNOWN |

AMD64 exact entry bytes for `sub_147952F40`, captured in [identity assembly evidence](../Evidence/provider-callable-identity-assembly.md):

```text
55 41 56 56 57 53 48 81 EC C0 00 00 00 48 8D AC 24 80 00 00 00 48 C7 45 38 FE FF FF FF 4C 89 C3
```

Mask: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 fixed bytes). This is a code-search pattern, not packet data; no uniqueness or cross-build stability claim. The central 21-pattern inventory remains unchanged.

The [sender follow-up](Sender.md) resolves the former construction/slot target through secondary-interface arithmetic. Next trace the matched connection entry's `+0x118` interface and slot `+8`, concrete stream arguments, selector transitions and later replacements. Constructor `sub_14793EDC0`'s initial zeroing at `0x14793F1A0` remains valid. [Earlier provider-only verification](../Evidence/provider-documentation-checks.md) records the scope before this sender extension.
