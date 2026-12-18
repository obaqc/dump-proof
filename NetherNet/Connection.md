# Peer lookup, asynchronous signaling and session callbacks

Database: `Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`. Main function: `sub_1422FBFF0`, VA `0x1422FBFF0`, provisional RVA `0x22FBFF0`. [Pseudocode](../Evidence/function-1422fbff0.md), [complete assembly](../Evidence/full-assembly-1422fbff0.md), [constructor incoming xrefs](../Evidence/login-pass-xrefs.md), [earlier wrapper/caller captures](../Evidence/nethernet-wrapper-callers.md).

## Source diagnostic and recovered ABI

CONFIRMED diagnostic string at `0x150BA1111`, used near `0x1422FCF98`:

```cpp
Bedrock::Threading::Async<NetherNet::ESessionError> __cdecl JsonRpc::WebRtcComponent::sendJsonRpcSignal(NetherNet::NetworkID, NetherNet::NetworkID, const std::string &)
```

It is paired with source path `handheld/src/common/network/services/signaling/WebRtcComponent.cpp` at `0x15085BC5D`. This is embedded diagnostic text, not a callable declaration recovered from debug information. IDA renders the machine function as:

```cpp
_QWORD *__fastcall sub_1422FBFF0(__int64 a1, _QWORD *a2,
                               __int128 *a3, __int64 *a4, _QWORD *Src);
```

INFERRED mapping: `a1` is the component, `a2` is output storage for the asynchronous result, `a3` and `a4` represent the two source-level `NetworkID` arguments, and `Src` is the source string. The difference between source diagnostic and machine arguments can involve hidden return/this parameters and lowered value types. Exact `NetworkID` layout and return ABI remain UNKNOWN; do not replace this evidence with a guessed public C++ header.

## Observed local control flow

CONFIRMED operations, with no invented enum names:

| Stage | Operation | Evidence |
| --- | --- | --- |
| Acquire shared state | Inspect component `+32`; attempt to promote retained state with atomic reference operations | `0x1422FC02A`–`0x1422FC066` |
| Missing state | Construct an asynchronous error/result object storing numeric value `24` | `0x1422FC06C`–`0x1422FC140` |
| Synchronize lookup | Lock mutex at retained state `+56` | `0x1422FC180`–`0x1422FC187` |
| Identity-like tag | Read third byte-group input discriminator at `a4+16`; handle values `0`, `1`, `2` via different hash/equality paths | `0x1422FC16F`–`0x1422FC325` |
| Find peer | Traverse bucket/node data rooted at state `+144`/`+160` and mask `+184` | `0x1422FC286`–`0x1422FC325` |
| Missing peer | Construct result storing numeric value `24` | `0x1422FC37A`–`0x1422FC44E` |
| Build/convert signal | Inner constructor, conversion, outer constructor and optional outer conversion | `0x1422FC568`, `0x1422FC7CA`, `0x1422FC986`, `0x1422FCA78`; [Transport.md](Transport.md) |
| Inner conversion failure | Construct result storing numeric value `33` | `0x1422FC851` |
| Outer conversion absence | Construct error/result containing numeric value `104` and obtain related context with `sub_142371EA0` | `0x1422FCA85`, `0x1422FCB02`, `0x1422FCBB9` |
| Successful local send path | Invoke actual send interface `+0x10`; register asynchronous response through `sub_1423720E0`, then attach work | Actual calls `0x1422FCDB8`, `0x1422FCE27`; pseudocode marker `0x1422FCE0A` is setup; [assembly](../Evidence/nethernet-expanded-scoped-provider-send.md), [registration call](../Evidence/nethernet-expanded-scoped-send-caller.md) |
| Task/context association | Attach diagnostic context, initialize task mutex/state, associate with context vtable `+24`, call `sub_14110A7C0` | `0x1422FD111`, `0x1422FD25F`, `0x1422FD3D8`, `0x1422FD5D2` |

The map's tag/payload comparisons are confirmed code behavior, not a fully recovered `NetherNet::NetworkID` declaration. The peer record's two words at `+40/+48` are formatted as a UUID-shaped hexadecimal identifier before outer-message construction. The generator/version, routing namespace and identity-authentication guarantees are UNKNOWN. String formatting alone does not prove that an ID identifies a device, player account or transport endpoint.

## State and callback limits

The expansion below establishes session-construction sites, selected ICE transitions, a delayed callback threshold, channel installation and state-change cleanup. Complete peer removal, address resolution, handshake grammar, offer/answer orchestration, retry policy, enum names and remote acknowledgment remain unresolved. `Async<ESessionError>` in a diagnostic does not prove that a locally successful conversion means remote delivery or completed connection establishment.

The sections below trace `sub_1423720E0`, `sub_142371EA0` and `sub_14231A000`. Their remaining indirect receivers still require object-construction evidence before assigning public names. Keep these service signaling results separate from Minecraft `DisconnectPacket` and application Login status packets.

## Actual send versus response registration

The expanded assembly separates two operations previously grouped as the next send path:

1. `0x1422FCC40` loads the actual send interface from retained component state `+0xE8`. At `0x1422FCDB8`, the caller invokes that object's table slot `+0x10`. It passes stack/result storage and converted message-related arguments, including a fifth stack argument; source parameter types are not fully recovered.
2. `0x1422FCE0A` loads a different object from retained component state `+0xF8`. At `0x1422FCE27`, it invokes `sub_1423720E0` with output storage, the outer message object and the preceding async-send result.

`sub_1423720E0` contains this diagnostic at `0x15098DF64`:

```cpp
JsonRpc::ResultAsync<ResultType> __cdecl
JsonRpc::JsonRpcProvider::_registerAsyncResponseHandler(
    const Message &, JsonRpc::AsyncSendResult &&)
// Diagnostic specialization: Message = JsonRpc::JsonWebRtcMessage,
// ResultType = Json::Value
```

Its machine recovery is `_OWORD *__fastcall sub_1423720E0(__int64 a1, _OWORD *a2, _QWORD *a3, __int128 *a4)`. [Complete pseudocode](../Evidence/nethernet-expanded-function-1423720e0.md), [assembly page 0](../Evidence/nethernet-expanded-assembly-1423720e0-0.md); continuation pages at offsets 240, 480, 720 and 960 total 986 instructions, checked by [the verifier](../Evidence/nethernet-expansion-checks.md).

| Registration stage | CONFIRMED implementation |
| --- | --- |
| Prepare result/promise | `sub_142373DB0` at `0x142372126`; retain related state; construct callable tables `0x1503928A0` / `0x150392F10` |
| Synchronize | Lock provider `+0x98` at `0x142372218` |
| Deadline | Read provider `+0x1C8`, convert performance counter to nanoseconds, add duration at `0x14237234E` |
| Message correlation key | Copy string-like message storage `+0x20`, length `+0x30`, capacity `+0x38`; no extra key generation in this copy |
| Schedule deadline work | Use task context at provider `+0x1A8`; `sub_140A3B000` at `0x142372536`, `sub_14110A7C0` at `0x142372580` |
| Pending entry | Call `sub_14236B7B0(provider+0xE8, ..., message+0x20, ...)` at `0x142372697`, then unlock at `0x142372730` |
| Send-result continuation | Move the supplied async-send result at `0x14237277C` / `0x14237277F`; install table `0x150392F58`; build/associate task at `0x1423727C2` / `0x142372809` |
| Final result chain | Install table `0x150393020`, call `sub_142374C00` at `0x14237291B`, associate work at `0x142372966`, store returned retained pair |

This establishes local correlation and asynchronous state ordering. It does not establish the service's acknowledgment semantics, timeout duration's source/default, cancellation of every scheduled task, or remote processing success. [Provider callback table bytes](../Evidence/nethernet-expanded-provider-callback-tables.md) map table `0x150392F40` invocation `+0x10` to `sub_14236E880` and table `0x150392F58` invocation `+0x10` to `sub_142369C40`.

`sub_14236E880` delegates to `sub_14A4F4320` using its captured provider pointer and key storage. `sub_142369C40` checks input byte `+0x40`: value `1` constructs a success-marked output with 0x118 zeroed bytes; other values convert/copy error state. [Deadline continuation](../Evidence/nethernet-expanded-function-14236e880.md), [send-result continuation](../Evidence/nethernet-expanded-function-142369c40.md). These small bodies do not establish the final service-error-to-session-error enum mapping.

## Serialization failure and logging tasks

CONFIRMED `sub_142371EA0` constructs numeric error `104` with literal **`Error in Json Serialization`** (`0x142371EC0`, `0x142371F26`). It builds result/async wrappers and returns through `sub_142373970`. [Pseudocode](../Evidence/nethernet-expanded-function-142371ea0.md), [131-instruction assembly](../Evidence/nethernet-expanded-assembly-142371ea0-0.md). This attaches meaning to that local error text; it does not assign all numeric errors a public `ESessionError` name.

`sub_14231A000`'s diagnostic explicitly describes `Async<Result<Json::Value, JsonRpcError>>::logError`. It moves retained async input, allocates a 976-byte task/control object, initializes mutex/task flags and associates it with execution context slot `+0x18`, then `sub_14110A7C0`. [Pseudocode](../Evidence/nethernet-expanded-function-14231a000.md). Thus attaching this helper is error-reporting task construction; it is not by itself proof of a WebSocket write or an additional signal being sent.

## Session construction and callback registration

CONFIRMED `sub_142977A30` is table `0x1503B3040` slot `+0x20`. The function preserves multiple setup paths, creates a connection implementation through `sub_14298CE00`, constructs a channel multiplexer at session `+0x110`, initializes additional per-session state and schedules connection work. [Full pseudocode](../Evidence/nethernet-expanded-function-142977a30.md); [table bytes](../Evidence/nethernet-expanded-interface-tables.md). Original source class and complete state enum are not recovered.

| Session operation | Evidence |
| --- | --- |
| Connection implementation | Calls `sub_14298CE00` at `0x1429784BC` or `0x1429782C5`; one branch then installs table `0x1503B34B0` |
| Channel multiplexer | Calls `sub_14298A060(session+0x110, ...)` at `0x142978887` or `0x142978376` |
| ICE connection state callback | Installs captured routine `sub_142982800` at `0x142978DBF` or `0x142978A5E` |
| Incoming data channel callback | Installs `sub_1429845A0` at `0x142978E6E` or `0x142978B06` |
| Statistics callback | Installs `sub_142983530` at `0x142978F19` or `0x142978BB1`; routine inspects `transport`, `local-candidate`, `remote-candidate`, `candidate-pair` report types |

The generic connection constructor `sub_14298B420` stores moved interfaces at implementation `+0x30/+0x38`, a moved callback at `+0x40` and a connection identifier at `+0x80`. The extended `sub_14298CE00` installs table `0x1503B3410` and retained subscription pairs at `+0x100/+0x110`, including callback `sub_14298D550`. [Base constructor](../Evidence/nethernet-expanded-function-14298b420.md), [extended constructor](../Evidence/nethernet-expanded-function-14298ce00.md). This is implementation state, distinct from the session object that points to it at `+0x60`.

## Incoming channel label and installation

CONFIRMED `sub_1429845A0` asks the incoming channel for its label via slot `+0x28`, requires length **19**, and compares bytes using two overlapping SIMD constants. Those constants reconstruct **`ReliableDataChannel`** exactly. [Pseudocode](../Evidence/nethernet-expanded-function-1429845a0.md), [110-instruction assembly](../Evidence/nethernet-expanded-assembly-1429845a0-0.md), [raw constants](../Evidence/nethernet-expanded-identity-channel-constants.md).

If the label matches, it passes the moved channel to `sub_14298A6D0(session+0x228, ...)`; all other labels take `session+0x320`. These are the first/second adapter positions: `session+0x110+0x118` and `session+0x110+0x210`. The fallback branch does not prove that the second label must equal `UnreliableDataChannel`; this observed code accepts it by nonmatching the first label. Exact creation-label and SCTP option enforcement remain open.

Installation replaces adapter `+0xE8`, detaches/releases previous channel state and registers observer at adapter `+0x30`. [Installation pseudocode](../Evidence/nethernet-expanded-function-14298a6d0.md), [113-instruction assembly](../Evidence/nethernet-expanded-assembly-14298a6d0-0.md). Receiving the right label is not shown here to authenticate a remote identity; [Identity.md](Identity.md) documents a separate validation path.

## ICE state and negotiated fragment payload

CONFIRMED in `sub_142982800`, whose log is `[{}] Ice Connection State Change: [State: {}] [RemoteID: {}] [ConnectionId: {}]`. [Pseudocode](../Evidence/nethernet-expanded-function-142982800.md), [assembly page 0](../Evidence/nethernet-expanded-assembly-142982800-0.md), [page 240](../Evidence/nethernet-expanded-assembly-142982800-240.md), 316 instructions total.

| Numeric callback state | Observed effect |
| --- | --- |
| `1` | Call `sub_142982C80(session)` |
| `2` | Call the same helper; inspect connection's reported optional numeric capacity; if present and `<=1`, call `sub_142982FC0(session,34)`; otherwise store `(unsigned int)(int)capacity - 1` at session `+0x140`. Set session byte `+0x3A` to one; use once-only connection notification at `+0xC0` |
| `4` | Call `sub_142982FC0(session,5)` |
| Others | No additional branch action established by this switch |

This connects the send routine's `F` to the reported channel/connection capacity minus the one-byte fragment prefix. The exact WebRTC source enum names and numeric-report API still require table resolution. The subtraction and failure path are established; a universal payload size such as 16 KiB is not assumed.

`sub_142982C80` reads a timestamp at session `+0x590` under mutex `+0x540`, calculates current monotonic nanoseconds and tests elapsed **`2,001,000,000` ns**. Once that threshold is reached, it atomically changes session byte `+0x39` from zero to one and schedules callback `sub_1429AB090`. [Pseudocode](../Evidence/nethernet-expanded-function-142982c80.md), [224-instruction assembly](../Evidence/nethernet-expanded-assembly-142982c80-0.md). That callback delegates through an indirect interface. Calling this threshold the universal negotiation timeout, inactivity timeout or retry interval would require more evidence.

## Channel closure and one-time notification

`sub_14298ACD0` receives adapter observer base `A+0x30`. It queries channel state via slot `+0x70` (or uses `3` if no channel), stores cached primary adapter state at `+0xE0`, and handles a transition to **`3` from a different value**. If channel error details exist, it distinguishes a specific remote-close pattern from other failures for logging. It supplies numeric `32` for error/missing-channel paths and zero when no error is reported, invokes the adapter state/error callback and retries the queued-send drain. [Pseudocode](../Evidence/nethernet-expanded-function-14298acd0.md), [153-instruction assembly](../Evidence/nethernet-expanded-assembly-14298acd0-0.md).

`sub_1429AD230` resets active ordered reassembly and forwards an integer through the multiplexer callback at `+0xB0`. `sub_142982FC0` checks execution-context/thread availability and uses `InitOnceBeginInitialize` / `InitOnceComplete` at session `+0x108` to notify a captured session callback once, otherwise schedules work back to its context. [Reset/forward callback](../Evidence/nethernet-expanded-function-1429ad230.md), [one-time notification](../Evidence/nethernet-expanded-function-142982fc0.md). Numeric `5`, `32`, `34` in these paths are recorded as values with local conditions, without assigning names from neighboring string tables.

These traces establish important transitions and cleanup conditions. The complete offer/answer state graph, which side creates each channel, all timeout sources, peer-map erasure and callback cancellation on every destruction path remain outside the confirmed graph. [Internals.md](Internals.md) keeps all relevant bases and offsets together; [Discovery.md](Discovery.md) describes an independent LAN receive/ACK path rather than conflating it with SCTP ordered traffic.

## Distinct time and completion domains

| Path | Observed completion or timer | What it establishes |
| --- | --- | --- |
| Service signaling | Pending response keyed by message string; deadline `now + provider[+0x1C8]` | Local correlation and scheduled timeout work; configured duration/source unresolved |
| Session ICE callback | `2,001,000,000` ns elapsed check, atomic byte transition, scheduled callback | One conditional notification path; not a universal negotiation timeout |
| Data-channel adapter | Underlying state must equal 1; capacity gate; observer retries drain | Local send readiness; no new retransmission timer recovered here |
| Reliable LAN signaling | Pending expiry initialized `now + 3 s`, initial retry `now + 100 ms`, interval doubles up to 500 ms | Separate application-level LAN retry machinery; [addresses and captures](Discovery.md) |
| Reliable LAN receive | Stale receive contexts removed after 60 s; 256 sequence positions per context | Duplicate-history retention, separate from connection inactivity policy |

Numeric results must remain attached to the path that produces them. In particular, service error 104 has serialization-failure text, channel error 32 is produced by closure handling, and LAN sender error 119 is associated with a pending-byte budget check. They are not established members of one common public enum.
