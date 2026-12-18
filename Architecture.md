# Architecture established by the current audit

Database: `Windows Client 26.70.i64`, AMD64, IDA handles `ab1c78d6` / `5a58d8ce`. The [current survey](Evidence/nethernet-resumed-survey.md) reports module `Minecraft.Windows.exe`, base `0x140000000`; independent executable/hash confirmation remains UNKNOWN. This is a partial architecture map of traced local paths, not a complete client/server protocol implementation. [Evidence policy](Evidence/Index.md), [function VAs and RVAs](Functions/Index.md).

## Registration, serialization and dispatch

CONFIRMED: 244 archived `[cereal:packet]` registrations associate packet names and registry values; their entry bytes were re-read from IDA. Five initially unnamed entries now have live literal/registrar associations. [Packet index](Packets/Index.md). Reflection registration describes fields and nested types. It is a different operation from emitting wire bytes; the preserved catalog's earlier misclassification is corrected in [Packets/README.md](Packets/README.md).

CONFIRMED: Login's name getter, serialization entry and reader have pointer references in a common vtable region: getter `0x1503BD710`, serialization entry `0x1503BD728`, reader `0x1503BD780`. [Vtable bytes](Evidence/login-vtable-bytes.md), [xrefs](Evidence/login-pass-xrefs.md). The ordinary reader calls concrete stream primitives, constructs a request, validates it and stores version/request members. Modes `3`, `4`, `5` delegate to a generic conversion path. [Login analysis](Login/Login.md), [serialization index](Serialization/Index.md).

CONFIRMED: factory `sub_142B71770` installs vtable base `0x1503BD700`, initializes version `-1` and a null request, and returns an interior packet pointer/control pair. Caller `sub_143EE2E40` instead builds a request and version-2259 Login packet before invoking an interface stored at caller-context `+128`. For the traced creator/setup path, this resolves to sender table `0x1503BBC40`, slot `+0x10` → `sub_142B4E750`, then conditional serialization/connection routing. Transport destination remains UNKNOWN. [Sender proof](Login/Sender.md), [factory](Evidence/function-142b71770.md), [factory assembly](Evidence/full-assembly-142b71770.md), [caller](Evidence/function-143ee2e40.md), [caller assembly](Evidence/full-assembly-143ee2e40.md). Adapter `sub_141EDF2E0` delegates to packet serialization slot `+40` with zero in `r9d`; it is not an established handler dispatcher. [Adapter assembly](Evidence/assembly-141edf2e0.md).

Follow-up CONFIRMED: `sub_142B6C910` reads an unsigned VarInt application header, extracts low 10-bit selector and two two-bit fields, and calls factory `sub_142B65520`. Case 1 constructs Login. Packet read-wrapper slot `+0x48` resolves to `sub_145224640`, then reader slot `+0x80` to `sub_145225120`. After reading and intervening policy branches, member `+0x20` dispatch resolves to `sub_142B96330`, which invokes selected handler slot `+0x838`. [Complete evidence and diagram](Serialization/PacketHeader.md).

INFERRED concrete server role: compatible handler `sub_147646520` occupies slot `+0x838` of secondary table `0x1505A5A80`, adjusts its interface pointer and conditionally calls `sub_147647FB0`, whose diagnostic names `ServerNetworkHandler::_processValidatedLoginPacket`. [Constructor, handler, continuation and evidence](Login/Delivery.md). UNKNOWN: runtime handler registration, full authentication/callback completion, client connection-state names and transport delivery. The diagram incorporates the established header/factory/reader and conditional dispatch path. Registry IDs and reflection order still do not independently establish header format or payload order.

```mermaid
flowchart TD
    R[Packet registry and reflection descriptions]
    H[VarUInt header: sub_142B6C910]
    F[Selector 1: factory sub_142B65520]
    W[Login wrapper sub_145224640]
    D[Conditional adapter sub_142B96330]
    T[Selected handler slot +0x838]
    L[Login reader sub_145225120]
    V[BE32 version reader sub_141110730]
    S[VarUInt request-string reader sub_141113BC0]
    P[Request parse wrapper sub_140E17BF0]
    I[Two LE32-length strings: sub_140E014E0]
    C[Request validation sub_140E09690]
    M[Version/request stored at packet +0x30/+0x38]
    R -. runtime relationship unresolved .-> H
    H --> F
    F --> W
    W --> L
    L --> V
    L -->|version 2259| S
    S --> P
    P --> I
    L --> C
    L -->|successful result| M
    L -->|after caller policy branches| D
    D --> T
```

Solid edges describe observed local calls/data flow in the cited Login evidence; dashed edges are open architectural questions. The diagram omits error/cleanup branches; [Login.md](Login/Login.md) documents the version-mismatch behavior and parse/validation limits.

## RequestNetworkSettings before the unresolved transport boundary

CONFIRMED: the same input factory's selector 193 reaches constructor `sub_142B7CEC0`, whose table identifies `RequestNetworkSettingsPacket`. Reader `sub_146C7D720` reads one BE32 version into packet `+0x30`. A successful value different from 2259 advances the cursor to the input end and still produces reader success; wrapper `sub_146C7CC50` checks stream error/consumption. This separates parsing from server-oriented version policy. Adapter `sub_142B97A40` forwards a packet pointer to selected handler slot `+0x208`, distinct from Login's retained-pair argument.

Compatible secondary server table `0x1505A5A80` maps this slot to `sub_147653380`: mismatch emits an object using table `0x150448410` then calls `sub_1476353E0` with numeric reason 34 or 35; match emits a configuration-derived object using `0x150447F00` and conditionally invokes a connection-associated continuation. INFERRED: server RequestNetworkSettings handling. Runtime registration, response names/schemas, callback completion and resulting compression/encryption state remain UNKNOWN.

Local context method `sub_143EE1170` builds version 2259 and invokes its `+0x80` interface's slot `+0x10`, as Login construction later does. The [sender follow-up](Login/Sender.md) resolves the shared installed receiver and conditional packet-writer calls; concrete transport remains unresolved. The settings writer selects output slot `+0x40`; concrete stream `0x15031CD20` has a BE32 implementation there, but the actual argument's vptr and writer mode remain unresolved. [Complete settings evidence, function RVAs and payload example](Serialization/RequestNetworkSettings.md).

## Login identity and skin processing

CONFIRMED: caller `sub_143EE2E40` references JSON builder `sub_140E16830` at `0x143EE446B`. That builder inserts identity/device/platform fields, calls skin JSON builder `sub_140E07AC0` at `0x140E1694A`, invokes additional untraced claim/signing candidates, and passes resulting state into request construction. [Builder pseudocode](Evidence/function-140e16830.md), [complete assembly](Evidence/full-assembly-140e16830.md), [xrefs](Evidence/login-pass-xrefs.md).

CONFIRMED: skin construction reads a pointer bundle and nested memory object, produces JSON strings/numbers/booleans/arrays, and Base64-encodes image and text inputs. The literal skin identifier is `SkinId`. Animation `Frames` is converted from a memory float to a JSON double. Persona/tint/cape fields are separately constructed. [Field tables and examples](Login/SkinData.md), [memory observations](Structures/Index.md).

CONFIRMED: request builder `sub_140E01A50` serializes an authentication JSON object containing `Token` and `AuthenticationType`, then a conditional second payload. Its two lengths are native four-byte little-endian values on AMD64, established through writer-vtable resolution. The outer Login reader instead uses a VarUInt length for the whole request string. Those layers must remain distinct.

CONFIRMED: request validator `sub_140E09690` invokes image validator `sub_143564FF0` for skin/cape/animations. This path checks JSON types, canonical padded Base64 round-tripping, encoded/decoded size limits and a four-byte-per-pixel dimension equation. The validator looks up `PersonaPieces`; assembly resolves a misleading decompiler string. The validator is present in this client binary; server enforcement and trust provenance are UNKNOWN.

```mermaid
flowchart TD
    A[Caller-provided identity/device/skin inputs] --> B[sub_140E16830: JSON builder]
    B --> C[sub_140E07AC0: skin JSON]
    B --> X[Additional callees: signing semantics UNKNOWN]
    X -. unresolved output semantics .-> Q[Request construction]
    Q --> W[sub_140E01A50: inner envelope writer]
    W --> O[sub_1452244C0: outer serialization entry]
    P[sub_140E014E0: inner envelope reader] --> T[sub_146316450: second-string parser]
    T -. verification policy unresolved .-> U[Authentication result interpretation]
    K[sub_140E09690: request validator] --> J[sub_143564FF0: image checks]
```

The diagram represents local construction and reading relationships. It does not claim an observed network exchange, validated signature chain, accepted skin or successful server login. Some constructor/copy functions use temporary layouts with different base offsets; [Structures/Index.md](Structures/Index.md) keeps those layouts separate.

## NetherNet signaling and sessions

CONFIRMED: `sub_1422FBFF0` contains the diagnostic source signature for `JsonRpc::WebRtcComponent::sendJsonRpcSignal`, acquires retained component state, searches a peer map using a tagged identity-like input, constructs/converts inner and outer signaling objects, optionally invokes an observer and proceeds into asynchronous send/result machinery. Method literals are `Signaling_WebRtc_v1_0` and `Signaling_SendClientMessage_v1_0`; shared constructor prefix bytes are `2.0`. [NetherNet overview](NetherNet/Overview.md), [transport boundaries](NetherNet/Transport.md), [connection/result paths](NetherNet/Connection.md).

INFERRED: the inner converted representation is carried by the outer service message. Exact JSON member names and the concrete transport backend still require serializer and caller tracing. These message objects are not assigned Minecraft application-packet IDs by the evidence here. The source diagnostic's `NetworkID` and asynchronous return type do not independently recover their full ABI or session state machine.

The expansion now establishes a separate network object constructed by `sub_142974550` with send/peek/read interface at primary `+0x30`, table `0x1503B3040`. Its send routine finds a session, reads fragment payload capacity at session `+0x140`, and submits countdown-prefixed chunks through multiplexer at `+0x110`. Adapters at session `+0x228/+0x320` own send rings and observe underlying channels. Ordered receive validates/decrements countdown and queues a completed buffer; unordered receive strips one byte. This joins the network send/receive interface to channel buffering, not yet to the final Login handoff. [Object graph and offsets](NetherNet/Internals.md), [framing and queues](NetherNet/Transport.md).

Service signaling's actual send call uses component state `+0xE8`, slot `+0x10`, before response registration through the distinct provider at state `+0xF8`. `sub_1423720E0` records a message key, pending entry and deadline, and attaches send-result continuations. Session construction separately installs ICE/channel/stats callbacks; numeric ICE state 2 can set payload capacity to reported maximum minus the prefix byte. [Callbacks and result ordering](NetherNet/Connection.md).

SDP identity parsing is another boundary: `sub_142965E70` extracts/decodes `a=identity:`, checks envelope kinds and derives a fingerprint document; local `sub_142964CD0` calls identity-provider methods. Both produce a four-string result with presence byte `+0x80`. Parsed presence is not authenticated identity. Concrete signing/verifying callbacks and their association with the session remain UNKNOWN. [Identity representation](NetherNet/Identity.md).

A LAN socket path is now joined through setup `sub_14296CC60`, socket crypto wrapper and callback `sub_1429A6370`. The plaintext dispatcher supports discovery 0/1, signaling 2, reliable wrapper 3 and ACK 4. Reliable LAN traffic has its own pending tree, retry deadlines and duplicate window. Key derivation uses SHA256 over eight bytes of constructor configuration input; selected cipher is AES-256-ECB, with HMAC-SHA256 over plaintext. These are LAN records, not an established game-batch crypto path. [LAN layout, crypto path and open ends](NetherNet/Discovery.md).

UNKNOWN: complete peer creation/removal, SDP/ICE signal grammar, service hosts/authorization setup, outgoing channel options, full source enums, final application transport association, advertisement schema and all cryptographic trust policy. [Historical claim matrix](NetherNet/nethernet.md) states which earlier recipes have been supported, corrected or left unresolved.

## Cross-layer gaps

No currently documented concrete call chain joins the signaling component to Login packet delivery. That relationship remains UNKNOWN in this audit. Likewise, transport protection, application authentication, skin trust flags, game encryption/checksums and compression have distinct investigation boundaries; one confirmed primitive must not be used to fill gaps in another layer.

The outgoing context trace identifies the provider for the `sub_1411C0E80` construction path: `sub_14793EDC0` installs table `0x1505B31B0` and moves context-allocation callable `0x1503232C0` into provider `+0x140`. `sub_147952F40` invokes it with a bundle whose first word is that same provider, reaching `sub_141285B90`. Provider slot `+0x840` resolves to getter `sub_1479720D0`, so primary member `+0x200` supplies constructor input `+0x20`, then Login context `+0x80`. Setup `sub_147942FD0` installs table `0x1503BBC40`'s sender there by moving setup input `+0x18` to secondary provider `+0x160`, equivalent to primary `+0x200`. Its slot `+0x10` → `sub_142B4E750` selects zero/one branches, conditionally composes header bits, invokes packet writer `+0x28`, then reaches `sub_142B713F0`. That helper can call slot `+8` of a matched entry's `+0x118` interface. This interface's concrete implementation and transport are UNKNOWN. The independent callback store remains unjoined. [Sender assignment, branches, routing and limitations](Login/Sender.md), [provider identity](Login/Provider.md), [context provenance](Login/Delivery.md).

The next useful traces are runtime handler registration, server validation/continuation, outer Login output implementations, token parsing/signing, NetherNet's actual send receiver, channel creation and concrete identity provider. [README](README.md) records actual progress and the unresolved queue.
