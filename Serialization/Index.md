# Serialization evidence

Database: `Windows Client 26.70.i64`, AMD64, session `ab1c78d6`. RVAs below use provisional base `0x140000000`. Roles are analytical descriptions; types in linked pseudocode are recovered approximations. [Function signatures and bytes](../Functions/Index.md), [memory layouts](../Structures/Index.md), [Login path](../Login/Login.md).

## Confirmed primitives and callers

| Routine VA / provisional RVA | Observed operation | Caller / evidence | Confidence |
| --- | --- | --- | --- |
| `sub_141110730`, `0x141110730` / `0x1110730` | Read four bytes through virtual slot `+8`, then byte-swap the 32-bit value | Login call `0x1452251D1`; swap `0x141110796`; [pseudocode](../Evidence/function-141110730.md), [assembly](../Evidence/assembly-141110730.md) | CONFIRMED big-endian primitive |
| `sub_141112350`, `0x141112350` / `0x1112350` | Accumulate `(byte & 0x7F) << shift`, shift increments by seven, continuation bit `0x80`; continuation-count error branches | `sub_141113010` at `0x14111304C`; [pseudocode](../Evidence/function-141112350.md), [assembly](../Evidence/assembly-141112350.md) | CONFIRMED unsigned VarInt; strict canonicality/upper-bit policy UNKNOWN |
| `sub_141113010`, `0x141113010` / `0x1113010` | VarUInt length, explicit maximum argument, available-byte and allocation checks, append to destination | Wrapper `sub_141113BC0` at `0x141113C0C`; [pseudocode](../Evidence/function-141113010.md) | CONFIRMED pseudocode; complete assembly not archived here |
| `sub_141033C60`, `0x141033C60` / `0x1033C60` | Pass native `int` storage and count 4 to vtable `+72` | Inner request builder slot `+56`; [pseudocode](../Evidence/function-141033c60.md), [assembly](../Evidence/full-assembly-141033c60.md) | CONFIRMED little-endian in this AMD64 path |
| `sub_140E495E0`, `0x140E495E0` / `0xE495E0` | Append requested bytes to string buffer using `memmove`; grow when needed | Inner writer slot `+72`; [pseudocode](../Evidence/function-140e495e0.md), [assembly](../Evidence/full-assembly-140e495e0.md) | CONFIRMED raw append, no encoding transform |
| `sub_141034980`, `0x141034980` / `0x1034980` | Read four native bytes through vtable `+72` into an `int` | Inner reader slot `+56`; [pseudocode](../Evidence/function-141034980.md), [assembly](../Evidence/full-assembly-141034980.md), [reader slots](../Evidence/request-reader-slots.md) | CONFIRMED native-int read in this path |
| `sub_141034F60`, `0x141034F60` / `0x1034F60` | Native signed length; fail when negative, empty on zero, allocate and copy otherwise | Inner reader slot `+16`, reached through `sub_1410332A0`; [pseudocode](../Evidence/function-141034f60.md), [assembly](../Evidence/full-assembly-141034f60.md) | CONFIRMED; low-level copy checks bounds |
| `sub_140E49430`, `0x140E49430` / `0xE49430` | Check virtual remaining-byte count before `memcpy`, advance cursor | Inner reader slot `+72`; [pseudocode](../Evidence/function-140e49430.md), [assembly](../Evidence/full-assembly-140e49430.md) | CONFIRMED |
| `sub_141DC6360`, `0x141DC6360` / `0x1DC6360` | Standard Base64; optional `=` padding, enabled by skin callers | Skin builder and image validator; [encoder](../Evidence/skin-byte-encoder.md), [alphabet initializer](../Evidence/function-141dcafe0.md) | CONFIRMED alphabet and padding; not evidence of token Base64url |

## Containers and distinct layers

CONFIRMED ordinary Login reader path: `BE32 version` then, on version 2259, `VarUInt length + request bytes`. CONFIRMED inner writer path: `LE32 length A + JSON A + LE32 length B + conditional payload B`. Endianness belongs to the primitive and call path. A four-byte field somewhere in memory does not establish a four-byte field on the network. [Detailed evidence and examples](../Login/Login.md).

CONFIRMED skin/device builders populate JSON values through constructors, object member lookups and array appends. Their property lookup order is not a canonical token order. Integer-constructor tags are local JSON value types, not protocol tags. [Skin tables](../Login/SkinData.md), [device tables](../Login/Login.md).

CONFIRMED `sub_145226880` registers descriptive reflection fields. It was historically called a wire serializer in the preserved catalog; that claim has been corrected in [Packets/README.md](../Packets/README.md). Reflection is useful for locating types and labels but cannot establish signedness, optional-field conditions or wire widths.

INFERRED: NetherNet's object conversion machinery constructs serialized signaling representations before the send path. Exact member spelling and JSON encoding still require concrete serializer tracing. The string constructors alone establish memory assignments, not a JSON schema. [NetherNet transport analysis](../NetherNet/Transport.md).

## Coverage gaps

CONFIRMED RequestNetworkSettings follow-up: [selector 193 and ordinary payload](RequestNetworkSettings.md) traces the named factory/table, one BE32 version read, mismatch cursor adjustment, reader-wrapper checks, ordinary writer's output-slot `+0x40`, local outgoing version 2259 and adapter-selected handler slot `+0x208`. A compatible server implementation has separate version-match/mismatch branches. Concrete output-object association, response schemas, runtime handler registration and live delivery remain UNKNOWN.

CONFIRMED follow-up: [PacketHeader.md](PacketHeader.md) traces unsigned VarInt application-header reading in `sub_142B6C910`, low 10-bit selector, two two-bit fields, factory `sub_142B65520` case 1 → Login, concrete input `sub_14110F1F0`, Login reader-wrapper and dispatch adapter `sub_142B96330`. It cites full caller assembly, exact tables, bounded factory branches and xrefs. The adapter invokes handler slot `+0x838`; [compatible server implementation and limits](../Login/Delivery.md).

UNKNOWN in this audit: header writing, full batch framing, meaning of the two additional header fields, compression negotiation, encryption/checksum implementation, RakNet or SCTP fragmentation policy, runtime handler registration, most individual packet wire layouts, alternate Login modes, token signing/verification. Historical claims are preserved in [bedrock-wire.md](../NetherNet/bedrock-wire.md), explicitly pending re-audit. Code-search bytes are documented in [Functions/Index.md](../Functions/Index.md); they are never network signatures.
