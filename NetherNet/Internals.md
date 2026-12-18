# NetherNet internal objects, interfaces and buffers

Database `Windows Client 26.70.i64`, module `Minecraft.Windows.exe`, AMD64, IDA session `ab1c78d6`, examined 2026-12-18. IDA reports base `0x140000000`; executable hashes are unavailable. Offsets below describe this database's process memory. They are not serialized C++ headers or portable ABI declarations. CONFIRMED labels refer to the stated loads, stores and calls; source names are retained only where diagnostics support them.

## Internal object graph

```mermaid
flowchart TD
    W[WebRtcComponent: sub_1422FBFF0]
    Q[Retained component state]
    J[JsonRpc provider]
    T[Send interface: slot +0x10]
    I[Simple network object: sub_142974550]
    S[Network interface at primary +0x30]
    M[State pointer at interface +0x40]
    P[Peer map: state +0x80]
    C[Session: peer node vector element]
    B[Channel multiplexer: session +0x110]
    R[Ordered adapter: multiplexer +0x118]
    U[Unordered adapter: multiplexer +0x210]
    D[WebRTC channel pointer: adapter +0xE8]
    W --> Q
    Q -->|member +0xF8| J
    Q -->|member +0xE8| T
    I --> S
    S --> M
    M --> P
    P --> C
    C --> B
    B --> R
    B --> U
    R --> D
    U --> D
    T -. backend association still open .-> I
```

The signaling and network roots are individually traced. The dashed relationship is not an established call joining those particular objects. A pointer named `state` in one routine must not be merged with another routine's state by matching offsets.

## Network object and secondary interfaces

CONFIRMED constructor `sub_142974550` (`0x142974550`, RVA `0x2974550`) installs these tables. [Pseudocode](../Evidence/nethernet-expanded-function-142974550.md), [constructor assembly range](../Evidence/nethernet-expanded-scoped-network-ctor.md), [complete assembly starts here](../Evidence/nethernet-expanded-assembly-142974550-0.md).

| Offset from primary object `N` | Observed member |
| --- | --- |
| `+0x00` | Table `0x1503B2FF0` |
| `+0x08/+0x10` | Lifetime flag pointer / reference-counted control pointer initialized through a 24-byte allocation |
| `+0x18/+0x20/+0x28` | Retained execution/lifetime input copied from constructor input `+0x18/+0x20/+0x28` |
| `+0x30` | Secondary table `0x1503B3040`, installed at `0x142974653` |
| `+0x38` | Secondary table `0x1503B30F0` |
| `+0x40` | Secondary table `0x1503B3100` |
| `+0x48` | 32-bit initial value `1`; source enum name unassigned |
| `+0x58..+0x6F` | 24 bytes copied from third constructor input; identity-like storage |
| `+0x70/+0x78` | Initially zero pointer-sized pair; `N+0x70` is subsequently read as state by secondary interface methods |
| `+0x80` | Mutex initialized with flag `2` |
| `+0xD0` | Second mutex initialized with flag `2` |
| `+0x120` | Configuration storage initialized by `sub_140078C70`, assigned by `sub_142976650` at `0x1429752BF` |
| `+0x2C0` | Initial byte zero |
| `+0x2C1` | Byte copied from configuration input `+0xC71` |
| `+0x2C8..+0x307` | 64 bytes copied from configuration input `+0xC78..+0xCB7` |
| `+0x308..+0x337` | Zero-initialized pointer/vector-like state |
| `+0x338` | Lifetime/cancellation helper initialized by `sub_14007BD50` |
| `+0x340` | Nonnegative widening of signed configuration input `+0xC68`: negative/zero becomes zero |

Let **`S = N+0x30`** for the following methods. This base matters: a method loading `S+0x40` is reading `N+0x70`, not the primary table installed at `N+0x40`.

| Offset from secondary table `0x1503B3040` | Target VA | Observed operation |
| --- | --- | --- |
| `+0x08` | `0x1429770F0` | Find peer/session, enforce send length limits, split or send one fragment |
| `+0x10` | `0x142977420` | Nonblocking peer-state lock attempt, then inspect front receive-buffer size |
| `+0x18` | `0x142977630` | Copy/pop or partially consume front receive buffer |
| `+0x20` | `0x142977A30` | Allocate/configure a connection/session and schedule callbacks |
| `+0x28` | `0x14297A080` | Iterate matching identity nodes and invoke an indirect operation |
| `+0x30` | `0x14297A120` | Lock and delegate to `sub_1429894B0` |
| `+0x38` | `0x14297A1F0` | Find session and perform a connection-associated operation |
| `+0x40` | `0x14297A440` | Copy/replace retained pointer state |
| `+0x48` | `0x14297F160` | Copy configuration-derived lists under synchronization |

These are descriptive roles, not recovered public method names. Exact table bytes are in [interface tables](../Evidence/nethernet-expanded-interface-tables.md). The constructor/byte association and the send/receive methods establish the secondary base. A table entry alone is not proof that every method runs in a live connection.

## Network state, map node and session

The three send/receive methods establish this shared layout. [Send](../Evidence/nethernet-expanded-function-1429770f0.md), [peek](../Evidence/nethernet-expanded-function-142977420.md), [read](../Evidence/nethernet-expanded-function-142977630.md), with complete assembly linked from [the verification report](../Evidence/nethernet-expansion-checks.md).

| Base | Offset | CONFIRMED use |
| --- | --- | --- |
| `S` | `+0x40` | Pointer to network state `G` |
| `S` | `+0x50` | Mutex locked before accessing `G` |
| `G` | `+0x30` | Peer/session mutex; peek uses `Mtx_trylock`, read/send use `Mtx_lock` |
| `G` | `+0x80` | Map-like lookup root passed to `sub_1429A8F20` with a copied 24-byte identity |
| Map node | `+0x38/+0x40` | Begin/end pointers of a vector of session pointers, stride 8 |
| Session `B` | `+0x60` | Connection/peer implementation pointer `P` |
| `P` | `+0x80` | Compared to the caller's connection identifier |
| `B` | `+0x110` | Embedded channel multiplexer `C`, constructed by `sub_14298A060` |
| `B` | `+0x140` | Maximum fragment payload `F`, read by send routine |
| `B` | `+0x148` | Receive queue mutex |
| `B` | `+0x1A0/+0x1A8` | Receive ring pointer table / capacity |
| `B` | `+0x1B0/+0x1B8` | Receive ring head / queued-buffer count |
| `B` | `+0x418` | Additional per-session state initialized with `sub_14B658FB0`; full declaration unknown |
| `B` | `+0x688` | Lifetime/cancellation helper used when scheduling callbacks |

The session constructor sites `0x142978887` and `0x142978376` both call `sub_14298A060(B+0x110, ...)`. The same branch-specific setup uses different connection implementation tables; [connection construction pseudocode](../Evidence/nethernet-expanded-function-142977a30.md) retains both paths. This pass does not assign a public source class name to `B` or infer that both paths have identical authentication behavior.

`sub_142977420` reports the front buffer's current size without removing it. `sub_142977630` copies `min(requested, front_size)` bytes. If only part is copied, it shifts remaining bytes down; otherwise it frees the buffer, decrements queue count and advances/resets the ring head. Its availability return does not prove the entire caller request was fulfilled; the separate output count is authoritative. Queue entries are buffer triples, not necessarily complete application packets after partial consumption.

## Channel multiplexer `C = B+0x110`

CONFIRMED `sub_14298A060`, [pseudocode](../Evidence/nethernet-expanded-function-14298a060.md), [complete assembly](../Evidence/nethernet-expanded-assembly-14298a060-0.md):

| Offset | Observed storage |
| --- | --- |
| `+0x00` | Primary table `0x1503B32B0` |
| `+0x18/+0x20/+0x28` | Retained scheduling/lifetime inputs |
| `+0x30` | Initial qword `0x3FFFF`; not a recovered session error enum |
| `+0x38` | Receive queue mutex |
| `+0x88` | Queue bookkeeping anchor |
| `+0x90/+0x98/+0xA0/+0xA8` | Buffer-entry pointer table / capacity / head / count |
| `+0xB0` | Moved callback wrapper |
| `+0xF0/+0xF8/+0x100` | Ordered reassembly buffer begin/end/capacity |
| `+0x108` | Expected next countdown byte while assembling |
| `+0x110` | Reassembly-active byte, initially zero |
| `+0x118` | First channel adapter, used for ordered/reliable sends |
| `+0x210` | Second channel adapter, used for unordered sends; adapters are separated by `0xF8` bytes |

The adapter addresses appear from session base as **`B+0x228` and `B+0x320`**: `0x110+0x118=0x228`, `0x110+0x210=0x320`. Ordered malformed-receive cleanup loads channel `C+0x200 = first_adapter+0xE8 = B+0x310`; unordered cleanup loads `C+0x2F8 = second_adapter+0xE8 = B+0x408`. These adjusted bases reconcile the apparent different offsets in the callbacks. The previous `B+0x208` / `B+0x300` wording was arithmetic error and is superseded here.

## One channel adapter `A`

Constructed twice by `sub_14298A2E0`; [pseudocode](../Evidence/nethernet-expanded-function-14298a2e0.md), [complete assembly](../Evidence/nethernet-expanded-assembly-14298a2e0-0.md).

| Offset | CONFIRMED use |
| --- | --- |
| `+0x00` | Table `0x1503B3300` |
| `+0x18/+0x20/+0x28` | Scheduling/lifetime inputs |
| `+0x30` | Observer interface table `0x1503B3350` |
| `+0x38` | Moved state/error callback wrapper |
| `+0x78` | Moved receive callback wrapper |
| `+0xB8` | Send queue bookkeeping anchor |
| `+0xC0/+0xC8/+0xD0/+0xD8` | Send ring entry table / capacity / head / count |
| `+0xE0` | Cached channel-state integer, initialized `3` |
| `+0xE8` | WebRTC channel pointer, initialized null |
| `+0xF0` | Lifetime/cancellation helper |

Observer table `0x1503B3350` maps `+0` to `sub_14298ACD0` (state change), `+8` to `sub_14298B390` (incoming data), `+0x10` to `sub_14298B410` (retry send). Constructor-installed observer lives at `A+0x30`, so `sub_14298B390`'s callback at incoming `+0x48` is adapter primary `+0x78`. [Exact callback tables](../Evidence/nethernet-expanded-channel-callback-tables.md).

`sub_14298A6D0` replaces `A+0xE8`, calls previous channel slots `+0x20` and `+8`, then calls new channel slot `+0x18` with observer `A+0x30`. [Pseudocode](../Evidence/nethernet-expanded-function-14298a6d0.md), [assembly](../Evidence/nethernet-expanded-assembly-14298a6d0-0.md). Descriptive interpretation: unregister/release previous channel, register the new observer. Public WebRTC declarations are not imported to invent the exact ABI.

## Identity-like values

`sub_14296A6A0` (`0x14296A6A0`, RVA `0x296A6A0`) establishes a discriminator at byte `+0x10`, with payload words at `+0/+8`. [Complete pseudocode](../Evidence/nethernet-expanded-function-14296a6a0.md), [118-instruction assembly](../Evidence/nethernet-expanded-assembly-14296a6a0-0.md).

| Tag | Observed string conversion |
| --- | --- |
| `0` | Empty string-like output |
| `1` | Unsigned decimal conversion of first 64-bit word, including zero as `"0"` |
| `2` | Two-word hyphenated lowercase hexadecimal formatting using `{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}` |
| Other | Calls `sub_1408D2AB0` |

Some callers copy 24 bytes, which includes bytes after the discriminator. This establishes a 24-byte copied representation in those paths, not a complete portable `NetherNet::NetworkID` definition. Tag 1 is a numeric identifier representation; tag 2 is UUID-shaped text. The formatting does not establish account identity, UUID generation/version or authentication.

## JsonRpc provider state is a separate object

`sub_1423720E0` identifies `_registerAsyncResponseHandler` through its diagnostic. Its argument one is loaded from signaling state `+0xF8`; the preceding actual send interface is loaded from state `+0xE8`. [Registration pseudocode](../Evidence/nethernet-expanded-function-1423720e0.md), [caller assembly](../Evidence/nethernet-expanded-scoped-send-caller.md), [send assembly](../Evidence/nethernet-expanded-scoped-provider-send.md).

| Provider offset | CONFIRMED use |
| --- | --- |
| `+0x98` | Registration mutex |
| `+0xE8` | Pending-response map-like object passed to `sub_14236B7B0` |
| `+0x1A8` | Task/execution context pointer |
| `+0x1C8` | Duration added to current nanosecond counter to form a deadline |

The message key copied for registration is string-like storage at message `+0x20`, with length/capacity at `+0x30/+0x38`. The map uses that key with scheduled continuations. Its layout must not be confused with `G`'s peer map or the earlier component peer state. See [Connection.md](Connection.md) for task ordering and failure codes.

## Source-oriented examples and limits

The following is an illustrative memory view, not compilable recovered source and not a packed wire declaration:

```cpp
// Names describe usage. Omitted members/padding are UNKNOWN.
struct IdentityView {
    uint64_t word0;             // +0x00
    uint64_t word1;             // +0x08
    uint8_t representation;     // +0x10: 0, 1, 2 observed
};
// In copied caller storage, 24 bytes are transferred.
// Never reinterpret the following objects using IdentityView:
// JSON string storage, a WebRTC channel pointer, or an application packet.
```

For byte-level fragmentation examples use [Transport.md](Transport.md). For identity envelope strings use [Identity.md](Identity.md). For independent LAN records use [Discovery.md](Discovery.md). Original names, complete class sizes, cross-build offsets, all field meanings, and the final binding between these network objects and the Login connection interface remain explicit investigation targets.

## Separate LAN state and socket wrapper

CONFIRMED loads/stores in [LAN dispatcher](../Evidence/nethernet-expanded-function-1429a6370.md), its [complete assembly](../Evidence/nethernet-resumed-assembly-1429a6370-0.md), [socket setup](../Evidence/nethernet-resumed-function-14296cc60.md) and [crypto construction](../Evidence/nethernet-resumed-function-142967ce0.md). Let `L = *callback_context`, the primary pointer used by the LAN dispatcher; this is not the secondary network interface `S` or session `B` above.

| Base | Offset | Observed use |
| --- | --- | --- |
| `L` | `+0x30` | Execution/thread context used by socket setup/send |
| `L` | `+0x1F8` | Event queue passed to `sub_1409151A0` |
| `L` | `+0x278` | Socket-wrapper pointer; replaced by setup and used for ACK sends |
| `L` | `+0x280` | Bound-address storage |
| `L` | `+0x2E0/+0x2E8` | Configuration value and 16-bit requested port passed to socket constructor |
| `L` | `+0x318` | Pending reliable-message tree |
| `L` | `+0x328` | Receive-context tree |
| `L` | `+0x330` | Receive-context count, checked against 256 |
| `L` | `+0x338` | Pending reliable-byte accounting; reduced on matching ACK |
| `L` | `+0x340` | Local instance/correlation value compared against ACK `+0x1C`; semantic name INFERRED |
| Receive tree node | `+0x58` | Highest sequence seen |
| Same node | `+0x60..+0x7F` | Four 64-bit words, 256 sequence positions |
| Same node | `+0x80` | Last accepted-window timestamp |
| Socket wrapper | `+0x150` | Crypto-context pointer installed by `sub_142967CE0` |
| Crypto context | `+0/+8` | Cleanup function / cipher-context pointer |
| Same context | `+0x10/+0x18/+0x20` | Derived key buffer triple |
| Same context | `+0x28/+0x30/+0x38` | Reused output buffer triple |

The socket constructor installs table `0x1503B2D80`; its `+0x28/+0x30` entries select encoding send wrappers, and `+0x38/+0x48` select decoding receive wrappers. A separately installed interface table at `0x1503B2E38` must retain its own adjusted base. [Raw table region](../Evidence/nethernet-resumed-lan-provider-tables.md), [constructor](../Evidence/nethernet-resumed-function-14296d020.md), [encode](../Evidence/nethernet-resumed-function-142968060.md), [decode](../Evidence/nethernet-resumed-function-1429683b0.md). Packed LAN field offsets are byte-buffer offsets and are documented separately from all process-memory tables in [Discovery.md](Discovery.md).
