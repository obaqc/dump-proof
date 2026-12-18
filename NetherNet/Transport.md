# Signaling conversion, data framing and channel queues

Database: `Windows Client 26.70.i64`, AMD64, session `ab1c78d6`. Provisional RVAs use `0x140000000`. This page uses descriptive roles and retains IDA symbols. [Confidence policy](../Evidence/Index.md).

## Observed construction and conversion

CONFIRMED path in `sub_1422FBFF0` (VA `0x1422FBFF0`, RVA `0x22FBFF0`):

1. Convert one input identity-like object with `sub_14296A6A0` at `0x1422FC550` and supply the resulting string and copied source string to `sub_142319A80` at `0x1422FC568`.
2. Install generic conversion context/vtables and an inner-object descriptor callback `sub_142371040`; invoke `sub_142C7DEA0` at `0x1422FC7CA`.
3. On conversion success, obtain string-like output via `sub_140B4E930`. Format two words from the matched peer record (`+40`, `+48`) as hyphenated hexadecimal and construct the outer message with `sub_142319CF0` at `0x1422FC986`.
4. Invoke `sub_142371820` at `0x1422FCA78` to convert the outer object. That function installs descriptor callback `sub_142373340`, calls `sub_142C7DEA0` at `0x142371A95`, and sets output presence byte `+32` on success at `0x142371AE9`.
5. Optionally call an observer through vtable `+8` at `0x1422FCC39`. Its source buffers and call site are observed; whether this is telemetry, logging or transport notification remains UNKNOWN.
6. Invoke the send interface's slot `+0x10` at `0x1422FCDB8`, then register its async result through `sub_1423720E0`, whose actual call instruction is `0x1422FCE27`. The earlier pseudocode marker `0x1422FCE0A` is argument setup. The callee's diagnostic identifies response-handler registration, not the transport send itself. [Send instructions](../Evidence/nethernet-expanded-scoped-provider-send.md), [registration call instructions](../Evidence/nethernet-expanded-scoped-send-caller.md).

Evidence: [complete send pseudocode](../Evidence/function-1422fbff0.md), [complete send assembly](../Evidence/full-assembly-1422fbff0.md), [outer conversion pseudocode](../Evidence/function-142371820.md), [outer conversion assembly](../Evidence/full-assembly-142371820.md), [constructor xrefs](../Evidence/login-pass-xrefs.md). Inner constructor VA/RVA `0x142319A80` / `0x2319A80`; outer `0x142319CF0` / `0x2319CF0`. [Inner constructor](../Evidence/function-142319a80.md), [outer constructor](../Evidence/function-142319cf0.md), [outer assembly](../Evidence/full-assembly-142319cf0.md).

INFERRED: this converts an inner signaling object into string content carried by an outer service message. The exact JSON schema and concrete backend remain UNKNOWN: `sub_142371040` and `sub_142373340` manage typed storage and cannot alone be treated as JSON writers. Their operation switches perform copy/move/type-descriptor work. The literals `Signaling_WebRtc_v1_0` and `Signaling_SendClientMessage_v1_0` are confirmed; keys such as `method`, `params`, `id`, `to`, `message` or `jsonrpc` have not been established by these constructors. No working JSON-RPC example is asserted here.

## Current boundary map

```mermaid
flowchart TD
    A[Input identities and source string] --> B[sub_142319A80: inner object]
    B --> C[sub_142C7DEA0: conversion]
    C --> D[sub_142319CF0: outer object]
    D --> E[sub_142371820: optional string result]
    E --> F[State +0xE8 interface: send slot +0x10]
    F --> G[sub_1423720E0: async response registration]
    G -. unresolved .-> H[Remote signaling delivery]
```

Solid edges correspond to observed local calls/data flow; dashed edges are investigation targets. No edge here establishes packet batching, game encryption or a specific WebSocket frame.

## Historical claims awaiting verification

The [historical-claim matrix](nethernet.md) separates service endpoints, JSON-RPC keys, signal grammar and channel creation options from the transport findings below. [Identity.md](Identity.md) now establishes SDP envelope parsing, and [Discovery.md](Discovery.md) traces a separate LAN crypto/ACK path. [bedrock-wire.md](bedrock-wire.md) identifies which application-header claims have independent evidence. The expanded findings supersede earlier blanket UNKNOWN labels only within their stated paths.

To validate the historical claims, trace endpoint strings into request setup; signaling receive parsers into method dispatch; WebRTC/SCTP channel creation into receive/send callbacks; and game-network adapters into compression/encryption primitives. A method-name string establishes neither reliability nor remote trust policy. A compression/encryption algorithm used by discovery need not be used by game batches.

## Confirmed data-channel send path

The expanded trace establishes a second path beneath the network interface, separate from service signaling serialization:

```text
secondary network interface S, table 0x1503B3040
  +0x08 -> sub_1429770F0(S, identity, connection, source_string, selector)
        -> state = [S+0x40]
        -> peer lookup: sub_1429A8F20(state+0x80, identity)
        -> find session whose [[session+0x60]+0x80] matches connection
        -> multiplexer = session+0x110
        -> fragment limit = [session+0x140]
        -> sub_14298A870(multiplexer, countdown, payload, length, selector)
        -> channel adapter +0x118 (selector 1) or +0x210 (selector 0)
        -> scheduled queue -> sub_14298AF20 -> channel slot +0xB8
```

CONFIRMED addresses and register-level captures: [send pseudocode](../Evidence/nethernet-expanded-function-1429770f0.md), [218-instruction send assembly](../Evidence/nethernet-expanded-assembly-1429770f0-0.md), [prefix helper](../Evidence/nethernet-expanded-function-14298a870.md), [101-instruction helper assembly](../Evidence/nethernet-expanded-assembly-14298a870-0.md), [queue drain](../Evidence/nethernet-expanded-function-14298af20.md), [drain assembly page 0](../Evidence/nethernet-expanded-assembly-14298af20-0.md), [page 240](../Evidence/nethernet-expanded-assembly-14298af20-240.md). [Internals.md](Internals.md) gives each object's base; displacements from different interfaces must not be mixed.

## Fragment format and limits

CONFIRMED in `sub_1429770F0` and `sub_14298A870`:

| Condition / stage | Observed behavior | Instruction evidence |
| --- | --- | --- |
| Source size | Reads the low unsigned 32 bits of string-like length at source `+0x10`; uses inline data unless capacity `+0x18 >= 16` | `0x14297714F`–`0x142977154` |
| `size <= F` | One helper call with countdown zero and the caller's selector | `0x1429771FF`, `0x1429772DB` |
| `size > 255*F` | Reject/return low 32-bit zero | `0x14297720A`–`0x142977212` |
| `size > F`, selector not `1` | Log unreliable-channel oversize and return zero | `0x14297721B`, `0x142977302`–`0x142977324` |
| `size > F`, selector `1` | `fragments = ((size-1)/F)+1`; send chunks of at most `F`, decreasing count before each helper call | `0x14297722D`–`0x1429772C5` |
| Helper allocation | Allocate `payload_length+1`, write countdown at byte zero, copy payload at byte one | `0x14298A8A0`, `0x14298A8C6`, `0x14298A902` |
| Selector `1` | Submit to first adapter at multiplexer `+0x118` | `0x14298A930` |
| Selector `0` | Submit to second adapter at multiplexer `+0x210` | `0x14298A956` |
| Other selector | Helper constructs/frees buffer but neither selected submit branch runs | Conditional branches `0x14298A90A` / `0x14298A910`; no public enum inferred |

`F` is a payload limit: the helper adds one prefix byte. The function assumes a usable positive `F` on the split path; its origin is investigated in [Connection.md](Connection.md). The return indicates this local path accepted/rejected the request, not acknowledged remote delivery. A selector outside 0/1 is not validated uniformly across the two routines; callers' allowed enum remains a separate question.

Illustrative framing with `F=3`, ordered selector `1`, payload ASCII `ABCDEFG`:

```text
02 41 42 43     countdown 2, payload ABC
01 44 45 46     countdown 1, payload DEF
00 47          countdown 0, payload G
```

These bytes illustrate the confirmed prefix/chunk algorithm. `F=3` is an example, not the game's negotiated default. An unordered payload that fits gets a leading zero through the same helper; oversized unordered payloads are dropped instead of fragmented.

## Ordered receive and reassembly

CONFIRMED callback `sub_1429AD2F0` is installed through wrapper table `0x1503B3E98` when constructing the first channel adapter. That table's invocation entry `+0x10` points to this callback. Observer `sub_14298B390` converts the received channel buffer into `(pointer, size)` and invokes adapter receive callback; its primary/secondary base adjustment is documented in [Internals.md](Internals.md). [Callback bytes](../Evidence/nethernet-expanded-channel-callback-tables.md), [ordered pseudocode](../Evidence/nethernet-expanded-function-1429ad2f0.md), [complete 220-instruction assembly](../Evidence/nethernet-expanded-assembly-1429ad2f0-0.md), [observer assembly](../Evidence/nethernet-expanded-assembly-14298b390-0.md).

| Receive condition | Exact local result |
| --- | --- |
| Received size `<= 1` | Log malformed ordered packet; discard active reassembly; if the channel pointer exists, invoke its close-like slot `+0xB0` |
| No active assembly | Zero buffer bookkeeping; set active byte; accept the first prefix as expected countdown |
| Active assembly and prefix differs from expected byte | Log mismatch; discard assembly; invoke the same close-like channel method if available |
| Valid fragment | Append bytes `[1, size)` to buffer at multiplexer `+0xF0` |
| Prefix nonzero | Decrement expected byte at multiplexer `+0x108`; retain assembly |
| Prefix zero | Move completed buffer into receive queue under mutex `+0x38`; increment queue count; clear active reassembly |

No independent complete-message length is encoded in this prefix. The first fragment defines the expected countdown. This callback does not establish a global aggregate-byte limit, retransmission scheme or packet checksum. A prefix-only message is rejected even though the send helper can construct one from an empty source; empty-payload validity therefore requires caller constraints and must not be inferred from allocation alone.

## Unordered receive

CONFIRMED `sub_1429AD6A0`, installed through wrapper table `0x1503B3EC8`, rejects received size `<=1`, conditionally invokes the second channel's close-like slot `+0xB0`, and otherwise copies bytes `[1,size)` into a new receive-queue entry. It does **not** compare the discarded prefix to zero in the observed callback. Do not impose a receive-side zero-prefix validation rule merely because local unordered send emits zero. [Pseudocode](../Evidence/nethernet-expanded-function-1429ad6a0.md), [189-instruction assembly](../Evidence/nethernet-expanded-assembly-1429ad6a0-0.md).

## Queued send and channel backpressure

`sub_14298A9B0` retains/copies a buffer, packages adapter/context pointers in a scheduled callable, and registers callback `sub_1429ADAA0`. That callback appends to adapter send ring at `+0xC0/+0xC8/+0xD0/+0xD8` and calls `sub_14298AF20`. [Scheduling](../Evidence/nethernet-expanded-function-14298a9b0.md), [queue insertion](../Evidence/nethernet-expanded-function-1429adaa0.md).

The drain requires nonnull adapter `+0xE8` and channel state getter slot `+0x70` returning `1` (`0x14298AF46`–`0x14298AF66`). It obtains a limit through `sub_14007BE10`, queries channel buffered amount through slot `+0xA8`, and compares that sum with front-buffer size. If the sum exceeds the limit, it leaves remaining buffers queued and logs `Send queue is full, will retry sending packet of size {}`. Otherwise it moves a buffer into a binary-marked message and calls channel slot `+0xB8` at `0x14298B16A`. Observer callback `sub_14298B410` calls the drain again. No busy-loop retry interval is inferred.

The adapter swaps queue bookkeeping into locals during the drain and restores unsent entries afterward. The underlying channel's state, buffering and callbacks are therefore part of delivery behavior; successful local enqueue does not establish actual socket delivery or game-level acceptance.

## What is now established, and what remains open

Established: countdown framing, ordered countdown validation, unordered prefix stripping, split/drop limits, queue storage/partial reads, channel observer registration, and a buffered-amount send gate. The label comparison for `ReliableDataChannel` is byte-confirmed in [Connection.md](Connection.md). Source channel-creation options such as `ordered`, `maxRetransmits`, SCTP stream IDs, negotiated flags and the exact second-channel name still require their creation calls. Neither the application encryption notes nor DTLS provider strings substitute for that trace.

## Buffer ownership across send and receive

CONFIRMED local ownership flow: the prefix helper allocates a fresh buffer; `sub_14298A9B0` retains/copies it into scheduled work; `sub_1429ADAA0` moves it into the adapter ring. The drain moves queued storage into a binary-marked channel-message temporary before calling the underlying channel. Incoming observer `sub_14298B390` supplies a pointer/count to its callback; ordered receive appends into owned assembly storage, while unordered receive copies into owned queue storage. The network read method may then partially consume and compact a front buffer. These are buffer boundaries, not proof that every queue element corresponds to one Minecraft application packet. [Send scheduler](../Evidence/nethernet-expanded-function-14298a9b0.md), [insertion](../Evidence/nethernet-expanded-function-1429adaa0.md), [read](../Evidence/nethernet-expanded-function-142977630.md).

The LAN reliable path has a different format: a 44-byte outer header, kind 3/4, identifiers, pending-message matching and a duplicate bitmap. Its retransmission timer does not govern SCTP channel sends. [Discovery.md](Discovery.md) gives exact fields and validation; the crypto wrapper there must not be prepended to data-channel fragments without a joining call path.

Capture coverage, page lengths and the explicitly partial LAN capture left by the previous session are recorded in [nethernet-expansion-checks.md](../Evidence/nethernet-expansion-checks.md).
