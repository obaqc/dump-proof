# Observed process-memory structures

Database: `Windows Client 26.70.i64`, AMD64, session `ab1c78d6`; provisional image base `0x140000000`. These are usage-derived memory observations, not complete class definitions or wire layouts. CONFIRMED refers to loads/stores and their use. Source class names, padding, ownership and unobserved members remain UNKNOWN. Related VAs, provisional RVAs and recovered prototypes are in [Functions/Index.md](../Functions/Index.md).

## Login packet candidate

| Offset from packet | Observed storage | Evidence / confidence |
| --- | --- | --- |
| `+0` | Virtual-table pointer used by mode and validation calls | CONFIRMED in `sub_1452244C0`, `sub_145225120` |
| `+0x30` | 32-bit client network version | CONFIRMED store `0x14522562F`; ordinary reader's big-endian input is converted before this store |
| `+0x38` | Request-object pointer, replaced with destruction of previous pointee | CONFIRMED `0x145225644`–`0x14522565C`; version-mismatch path can supply null |

Sources: [reader](../Evidence/login-function-145225120.md), [reader assembly](../Evidence/login-read-assembly.md), [serialization entry](../Evidence/login-function-1452244c0.md). Name-getter pointer at `0x1503BD710`, writer pointer at `0x1503BD728`, reader pointer at `0x1503BD780`: [raw region](../Evidence/login-vtable-bytes.md), [xrefs](../Evidence/login-pass-xrefs.md). Constructor `sub_142B71770` establishes vtable base `0x1503BD700`, hence getter slot `+16`, writer slot `+40` and reader slot `+128`. [Constructor pseudocode](../Evidence/function-142b71770.md), [assembly](../Evidence/full-assembly-142b71770.md), [table-base xrefs](../Evidence/login-table-base-xrefs.md), [expanded bytes](../Evidence/login-vtable-expanded.md). Factory defaults are version `-1` and null request. Allocation is 88 bytes including 16 bytes preceding the returned packet pointer; complete source class size remains UNKNOWN. The follow-up below resolves member dispatch and selected handler slot `+0x838`.

## Request object used by writer and validator

| Offset from request | Observed use | Evidence / confidence |
| --- | --- | --- |
| `+8` | First string-like component of conditional payload; length at `+24`, capacity at `+32` | CONFIRMED `sub_140E01A50`, `0x140E01BBA`–`0x140E01C0A` |
| `+56` | Second string-like component; length `+72`, capacity `+80` | CONFIRMED `0x140E01C0E`–`0x140E01C27` |
| `+88` | JSON value addressed for skin/property lookup | CONFIRMED `sub_140E076A0` at `0x140E076EE`–`0x140E07704`; semantic payload role follows callers |
| `+104` | Third string-like component; length `+120`, capacity `+128` | CONFIRMED `0x140E01C2B`–`0x140E01C47` |
| `+136` (`0x88`) | State byte; value 1 enables conditional payload and request property access | CONFIRMED builder `0x140E01BB8`, lookup `0x140E076EE`, validator entry |
| `+144` (`0x90`) | String-like member used for JSON `Token` | CONFIRMED `0x140E01AB2`–`0x140E01AC3` |
| `+176` (`0xB0`) | 32-bit input to signed-number constructor for `AuthenticationType` | CONFIRMED `0x140E01AEA`–`0x140E01AFB`; enum UNKNOWN |

Sources: [builder pseudocode](../Evidence/function-140e01a50.md), [complete assembly](../Evidence/full-assembly-140e01a50.md), [lookup helper](../Evidence/function-140e076a0.md), [validator](../Evidence/function-140e09690.md). Constructor/copy layouts may use other bases: in particular `sub_140E014E0` writes a temporary parse object whose state is `+128`, not this object's `+136`. Those structures must not be merged solely because their contents look similar. Full allocation size and original class names remain UNKNOWN.

## Inner writer and reader adapters

| Adapter | Offset | Observation | Evidence |
| --- | --- | --- | --- |
| Writer local in `sub_140E01A50` | `+0` | `off_1503102E0` | CONFIRMED install at `0x140E01A8F` |
| Writer | `+8` | Pointer to output string | CONFIRMED constructor setup and `sub_140E495E0` |
| Writer vtable | `+56` / `+72` | Native-int writer `sub_141033C60` / raw append `sub_140E495E0` | CONFIRMED pointers `0x150310318` / `0x150310328`; [bytes](../Evidence/packet-name-fragments.md) |
| Reader local in `sub_140E014E0` | `+0`, `+8`, `+16`, `+24` | Vtable `off_150310330`, cursor initially zero, input pointer, input byte count | CONFIRMED setup `0x140E01515`–`0x140E01525` |
| Reader vtable | `+16` / `+56` / `+72` | String result reader `sub_141034F60` / native-int reader `sub_141034980` / bounds-checked copy `sub_140E49430` | CONFIRMED [pointer bytes](../Evidence/request-reader-slots.md) and [parser](../Evidence/function-140e014e0.md) |

These vtable offsets belong to different interfaces from the outer Login stream. A shared numeric slot does not imply a shared encoding. Native `int` width and AMD64 little-endian storage establish this adapter's four-byte lengths. [Serialization index](../Serialization/Index.md).

## Skin input bundle and nested storage

CONFIRMED usage in `sub_140E07AC0` (VA `0x140E07AC0`, RVA `0xE07AC0`). [Pseudocode](../Evidence/skin-json.md), [complete assembly](../Evidence/full-assembly-140e07ac0.md), [callers](../Evidence/skin-xrefs.md). `nested = *(_QWORD *)a2[4]`; the extra pointer indirection is significant.

| Input bundle offset | Observation |
| --- | --- |
| `+0` (`a2[0]`) | Pointer to string-like `SkinId` source |
| `+8` (`a2[1]`) | Skin image pointer |
| `+16` (`a2[2]`) | Pointer to string-like `CapeId` source |
| `+24` (`a2[3]`) | Cape image pointer |
| `+32` (`a2[4]`) | Pointer to storage containing nested-object pointer |

| Image offset | Observation / confidence |
| --- | --- |
| `+4`, `+8` | CONFIRMED unsigned 32-bit width and height inputs |
| `+32`, `+40` | CONFIRMED byte pointer and count passed to Base64 encoder |

| Offset from nested object | Observation / confidence |
| --- | --- |
| `+64` | CONFIRMED string-like resource-patch source |
| `+224`, `+232` | CONFIRMED begin/end animation pointers, stride 64 |
| `+248` | CONFIRMED input to geometry-text conversion helper |
| `+264` | CONFIRMED input to geometry engine-version text conversion |
| `+312` | CONFIRMED string-like animation-text source |
| `+376`, `+384` | CONFIRMED begin/end persona-piece pointers, stride 96 |
| `+416` | CONFIRMED linked-node tint-color traversal root |
| `+472` | CONFIRMED skin-color conversion input |
| `+488` | CONFIRMED trust-state byte, compared with 2 to produce `TrustedSkin` |
| `+489`, `+490`, `+491`, `+493` | CONFIRMED bytes for premium, persona, cape-on-classic and override booleans |
| `+496` | CONFIRMED string-like profile-hash source; algorithm UNKNOWN |

## Animation and persona records

| Animation record offset | Observation / confidence |
| --- | --- |
| `+0`, `+4` | CONFIRMED unsigned number inputs for `Type`, `AnimationExpression` |
| `+12`, `+16` | CONFIRMED width and height |
| `+40`, `+48` | CONFIRMED image byte pointer and count |
| `+56` (`0x38`) | CONFIRMED 32-bit float `Frames`, loaded with `movss` at `0x140E081D8`, converted with `cvtss2sd` at `0x140E081DD` |

| Persona record offset | Observation / confidence |
| --- | --- |
| `+0` | CONFIRMED `PieceId` string-like source |
| `+32` | CONFIRMED `PieceType` enum conversion input; mapping UNKNOWN |
| `+40`, `+48` | CONFIRMED two-word input to hyphenated hexadecimal `PackId` formatting |
| `+56` | CONFIRMED `IsDefault` byte |
| `+64` | CONFIRMED `ProductId` string-like source |

Tint-node offsets `+16` (piece type) and `+20`, `+36`, `+52`, `+68` (four color-conversion inputs) are CONFIRMED. No complete node declaration or color grammar is recovered. Field-to-JSON call sites and examples are in [SkinData.md](../Login/SkinData.md).

## Signaling message candidates

CONFIRMED constructor storage; semantic JSON member names remain UNKNOWN. String-like storage uses observed length/capacity offsets `+16`/`+24` and inline capacity 15. This matches a small-string representation, but no standard-library ABI is promised outside these captures.

| Constructor / object slot | Observation | Evidence |
| --- | --- | --- |
| `sub_142319A80`: `+0` | String `2.0` | Length 3 and copy from `0x150391BC0`; [raw bytes](../Evidence/nethernet-version-bytes.md) |
| Same: `+32` | String `Signaling_WebRtc_v1_0` | [Pseudocode](../Evidence/function-142319a80.md), [assembly](../Evidence/assembly-142319a80.md) |
| Same: `+64`, `+96` | Copies of the two input strings | Constructor above; do not name these members solely from offsets |
| `sub_142319CF0`: `+0` | String `2.0` | Constructor and shared literal |
| Same: `+32` | Generated identifier formatted as hyphenated hexadecimal | Generator `sub_141DC9CD0`; formatting `0x142319DA9`; entropy/version semantics UNKNOWN |
| Same: `+64` | String `Signaling_SendClientMessage_v1_0` | [Pseudocode](../Evidence/function-142319cf0.md), [assembly](../Evidence/full-assembly-142319cf0.md) |
| Same: `+96`, `+128` | Copies of third and second input arguments respectively | Copy loops beginning `0x142319E2C` / `0x142319E79` |
| Same: `+160` | Copy of generated identifier from `+32` | `0x142319ECB`–`0x142319F24` |

The inner message is allocated/copied as 128 bytes by `sub_142371040`; the outer as 192 by `sub_142373340`. These are CONFIRMED allocation/copy sizes, not independently recovered `sizeof` declarations. [Inner descriptor callback](../Evidence/function-142371040.md), [outer descriptor callback](../Evidence/function-142373340.md), [outer assembly](../Evidence/full-assembly-142373340.md).

## Header input, context and dispatch observations

CONFIRMED follow-up layouts, with distinct object bases. [Function addresses/RVAs and signatures](../Functions/Index.md), [header and dispatch instructions](../Serialization/PacketHeader.md), [context provenance and server evidence](../Login/Delivery.md).

| Object base | Offset | Observation / evidence |
| --- | --- | --- |
| Input local in `sub_142B6C910` | `+0` | Table `0x150286938`; slot `+8` → bounds-checked copy `sub_14110F1F0` |
| Same input | `+0x28/+0x30/+0x38/+0x40` | Source pointer / byte count / cursor / error byte; [pseudocode and assembly](../Evidence/packet-header-input-primitive.md) |
| Login packet | `+0x10` | Header field B byte stored by caller at `0x142B6DC7F`; source `(header >> 12) & 3`; named role UNKNOWN |
| Login packet | `+0x20` | Address `0x1538F9DE8`, installed by factory `lea` / store at `0x142B7181E` / `0x142B71825`; dispatch-object vptr `0x1503BC670`, slot `+8` → `sub_142B96330` |
| Login context constructed by `sub_143EE01A0` | `+0/+0x80` | Context table `0x15045BEC0`; interface pointer copied from constructor-input `+0x20` by `sub_1479C1AF0` |
| Network object in `sub_142B6C910` | `+0x1E0 + 8*A` | Four entry positions selected by header field A; loaded entry is dereferenced to obtain handler interface; ownership/type UNKNOWN |
| Server object constructed by `sub_14762F5F0` | `+0x10` | Secondary-interface vptr `0x1505A5A80`; slot `+0x838` → `sub_147646520`, whose entry subtracts `0x10` from incoming interface pointer |

The provider's `+0x200` getter is now joined to the context chain through [callable installation and argument flow](../Login/Provider.md). The independent callback target's `+0x200` store remains unconnected; its target identity is unresolved. These observations do not establish source `sizeof`, complete class layouts, transport headers or authenticated ownership. Earlier general statements that the Login dispatch member is unknown are superseded by these specific observations; full runtime handler registration remains open.

CONFIRMED provider/callable offsets for the traced `sub_1411C0E80` → `sub_14793EDC0` construction path. [Pseudocode, bounded installation/transfer assembly](../Evidence/provider-callable-identity-assembly.md), [invocation assembly](../Evidence/provider-callable-invocation-147952f40.md), [table bytes](../Evidence/provider-callable-and-sender-tables.md).

| Base | Offset | Observation |
| --- | --- | --- |
| Creator input bundle `&v127` | `+0x118/+0x120` | Callable table `0x1503232C0` / captured allocation pointer |
| Primary provider | `+0` | Table `0x1505B31B0`, installed by `sub_14793EDC0` |
| Primary provider | `+0x140/+0x148` | Moved callable table / captured allocation pointer; its invocation entry `+0x10` → `sub_141285B90` |
| Invocation bundle in `sub_147952F40` | `+0/+8/+0x10` | Same primary provider pointer / 32-bit integer input / pointer-sized input; source meanings UNKNOWN |
| Primary provider | `+0x200` | Pointee returned by slot `+0x840` → `sub_1479720D0`; propagated to Login context `+0x80`; traced setup installs sender table `0x1503BBC40` |

Wrapper move `sub_1408AC860` copies the captured allocation at `+8`; constructor separately transfers the table pointer and clears the source table slot. No C++ callable class layout beyond these observed words is asserted.

CONFIRMED [sender installation and routing layouts](../Login/Sender.md), retaining distinct primary/secondary and routing bases:

| Base | Offset | Observation / evidence |
| --- | --- | --- |
| Primary provider | `+0xA0` | Secondary table `0x1505B3E50`; slot `+8` → setup `sub_147942FD0` |
| Setup input | `+0x18` | Sender pointer; loaded/cleared at `0x147943616` / `0x14794361A` |
| Secondary provider | `+0x160` | Sender replacement at `0x147943629`; same address as primary `+0x200`; previous pointee conditionally released through slot zero with flag 1 |
| Sender, allocation request `0x68` | `+0` | Table `0x1503BBC40`; slot `+0x10` → dispatcher `sub_142B4E750` |
| Sender | `+0x18` | Creator input byte; copied into packet `+0x10` by zero-selector branch |
| Sender | `+0x20` | Pointer `N`, supplied by creator context secondary `+0x30`, slot `+0x48`; concrete source class remains UNKNOWN |
| Sender | `+0x28` | Selector initialized zero; dispatcher zero/one chooses table `+0x20/+0x48`; later transitions UNKNOWN |
| Sender | `+0x48`, `+0x50/+0x58/+0x60` | Selector-one source pointer and vector-like output storage; initialization zeros these regions; later assignment/lifetime UNKNOWN |
| Zero-selector routing base `N+0x20` | `+0x190` | Stream supplied to header/payload calls, absolute `N+0x1B0` |
| Selector-one routing base `N+0x18` | `+0x190` | Stream supplied to header/payload calls, absolute `N+0x1A8`; keep separate from zero-selector base |
| Routing input to `sub_142B713F0` | `+0xC0/+0xC8` | Begin/end of entry-pointer range |
| Matched entry in that helper | `+0xA8/+0x199/+0x118` | Integer match / zero-state guard / interface pointer whose slot `+8` receives serialized string-like storage |

Sources: [installation ranges and table bytes](../Evidence/provider-sender-installation-assembly.md), [selector branches](../Evidence/provider-sender-dispatch-branches.md), [routing assembly](../Evidence/provider-sender-packet-routing.md), [connection handoff assembly](../Evidence/provider-sender-connection-handoff-assembly.md). None establishes a complete class layout or absence of later replacement.

## RequestNetworkSettings and distinct output interfaces

CONFIRMED offsets in [the named case-193 packet](../Serialization/RequestNetworkSettings.md), based on factory `sub_142B7CEC0`, reader `sub_146C7D720`, local constructor `sub_143EE1170`, bytes and assembly. [Identity/factory capture](../Evidence/settings-identity-factory.md), [payload capture](../Evidence/settings-payload-pseudocode.md).

| Object base | Offset | Observation |
| --- | --- | --- |
| Case-193 packet, allocation `+0x10` | `+0` | Vptr `0x1505658F0`; allocation request is `0x48` bytes including preceding control storage |
| Same packet | `+0x20` | Address `0x1538FA2A0`; vptr `0x1503BD000`; slot `+8` → `sub_142B97A40` |
| Same packet | `+0x30/+0x34` | Version bits / neighboring integer initialized by factory to `0xFFFFFFFF` / 1; second integer meaning UNKNOWN; local construction supplies version 2259 |
| Compatible server secondary interface | Vtable `+0x208` | Entry `0x1505A5C88` → `sub_147653380`; receives packet pointer, unlike Login's packet/control pair |
| Concrete output stream `0x15031CD20` | `+0x48` | Destination string-like object pointer used by `sub_141110A20`; four-byte append and pointer/count updates at `+0x28/+0x30` |
| Network object built by `sub_142B6B240` | `+0x190` | Embedded stream table `0x15031CD20`; destination string-like storage at network `+0x170`; actual RequestNetworkSettings writer-argument association UNKNOWN |

Do not merge stream table `0x15031CD20` with adapter table `0x150318C00`: the latter's slot `+0x40` forwards to underlying slot `+0x78` with `VarInt64` diagnostic. [Table bytes and separate adapter assembly](../Serialization/RequestNetworkSettings.md). All offsets are process-memory positions, not payload offsets.

## NetherNet expansion: separate object bases

The [dedicated memory reference](../NetherNet/Internals.md) now records the primary network object, secondary send/read interface, peer map and vector, session, multiplexer, two adapters, callback tables and ring buffers. Important base arithmetic: `S=N+0x30`; `C=B+0x110`; adapters `C+0x118/C+0x210` are session `B+0x228/B+0x320`. The incoming observer base is adapter `+0x30`. These offsets are not mutually interchangeable.

[Identity.md](../NetherNet/Identity.md) records a distinct four-string output at `+0/+0x20/+0x40/+0x60`, presence byte `+0x80`. [Discovery.md](../NetherNet/Discovery.md) records both packed LAN wire fields and separate process-memory pending/receive contexts. The latter's 256-bit receive bitmap and its crypto-context buffers must not be merged with data-channel reassembly storage or application packet objects.

Evidence and coverage: [network constructor](../Evidence/nethernet-expanded-function-142974550.md), [interface bytes](../Evidence/nethernet-expanded-interface-tables.md), [identity parser](../Evidence/nethernet-expanded-function-142965e70.md), [LAN dispatcher complete assembly](../Evidence/nethernet-resumed-assembly-1429a6370-0.md), [verification report](../Evidence/nethernet-expansion-checks.md). Full original class sizes and public declarations remain unresolved.

## Remaining structure work

UNKNOWN: complete packet base class, allocation sizes/ownership for Login and skin inputs, generic JSON ABI, token result classes, NetherNet public ID representation, endpoint/address structures, peer connection state enums, callback layouts and cryptographic contexts. Use callers and actual read/write instructions before extending these partial layouts.
