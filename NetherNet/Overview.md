# NetherNet: objects, signaling, transport and LAN records

Database `Windows Client 26.70.i64`, module `Minecraft.Windows.exe`, AMD64. Captures from IDA handles `ab1c78d6` and resumed handle `5a58d8ce` use the same GUI/database. The [current survey](../Evidence/nethernet-resumed-survey.md) reports base `0x140000000`, image size `0x149C6000`; executable hashes remain unavailable. Session handles identify tool connections, not different builds.

The expansion establishes internal network/session/channel layouts, data-channel countdown framing, asynchronous service response registration, SDP identity parsing, and a separate encrypted LAN discovery/signaling protocol with ACKs and duplicate suppression. Complete authentication, service schemas, channel creation options and the connection to application batch transforms remain UNKNOWN. [Verification and capture inventory](../Evidence/nethernet-expansion-checks.md).

## Reading map

| Page | Concrete contents |
| --- | --- |
| [Internals](Internals.md) | Primary/secondary interface bases, vtables, peer map, session, channel adapters, queue offsets, identifier formatting |
| [Transport](Transport.md) | Signaling conversion/send boundary; one-byte fragment countdown; size limits; reassembly; channel backpressure |
| [Connection](Connection.md) | Peer lookup; response correlation/deadlines; session construction; ICE callbacks; channel installation; once-only cleanup |
| [Identity](Identity.md) | `a=identity:` scan/size bound; decoded JSON kinds; provider callbacks; four-string result; SDP fingerprint document |
| [Discovery](Discovery.md) | LAN socket setup; packed headers/kinds 0–4; reliable wrapping/ACK matching; duplicate bitmap; retry/expiry; crypto call chain |
| [Implementation claim audit](nethernet.md) | Historical endpoints and recipes compared against current executable evidence |
| [Application wire boundary](bedrock-wire.md) | Verified packet-header work versus unjoined batch, compression, encryption and handshake claims |

## Three independently traced paths

```mermaid
flowchart TD
    S[WebRtcComponent: sub_1422FBFF0] --> J[Construct and convert inner / outer messages]
    J --> V[Component state +0xE8: send interface slot +0x10]
    V --> A[State +0xF8: response registration sub_1423720E0]
    N[Network secondary interface N+0x30] --> P[Peer map and session lookup]
    P --> F[sub_1429770F0: fragment payload]
    F --> C[Multiplexer / two channel adapters]
    C --> W[Underlying channel slot +0xB8]
    L[LAN socket setup sub_14296CC60] --> E[Socket encoding / decoding wrapper]
    E --> D[sub_1429A6370: kinds 0 through 4]
    D --> Q[Local event queue / ACK / receive window]
    V -. concrete backend association open .-> N
    Q -. application handoff open .-> P
```

Solid arrows summarize the cited local paths, including calls and callback registration. Dashed arrows are unresolved object associations. Neither a successful local enqueue nor a parsed identity assertion proves remote delivery or authenticated Login.

## Current findings

| Area | CONFIRMED observation | Remaining boundary |
| --- | --- | --- |
| Service messages | Constructors `sub_142319A80` / `sub_142319CF0` copy method literals and `2.0`; inner conversion feeds outer construction | Exact emitted JSON keys and active serializer schema |
| Service send/results | Send call `0x1422FCDB8` precedes registration call `0x1422FCE27`; pending key and deadline stored by `sub_1423720E0` | Concrete send receiver, service ACK meaning, complete enum mapping |
| Identifier memory | Copied 24-byte representation; tag at `+0x10`; numeric or UUID-shaped formatting | Complete source declaration, generation and authenticated ownership |
| Network interfaces | Constructor `sub_142974550`; secondary table `0x1503B3040`; methods for send, peek, read and session setup | Complete public API and lifecycle |
| Data transport | At most 255 payload fragments; leading countdown; ordered reassembly and unordered prefix stripping; buffered-amount gate | Creation options, SCTP stream IDs and negotiated policy |
| Incoming channel label | Exact `ReliableDataChannel` comparison selects first adapter; nonmatching labels select second | Exact second-channel label enforcement and outgoing creation |
| Session capacity | ICE numeric state 2 can set payload limit to reported capacity minus one | Source enum and capacity-report API identity |
| SDP identity | Required `assertion`, `idp.domain`, `idp.protocol`; fingerprint JSON; result presence at `+0x80` | Signing/verifying provider, issuer/audience/domain policy, final trust |
| LAN records | LE packed fields; kinds 0/1/2 plus reliable wrapper 3 and ACK 4; exact-length reliable validation; 256-bit receive window | Full advertisement schema, default application ID/port provenance |
| LAN protection | SHA256 descriptor, HMAC call, AES-256-ECB descriptor selected by encode/decode path | Full padding/provider audit and configured application-ID source |
| Application packets | Independent header reader/factory/dispatch and sender routing have concrete evidence | Joining final connection interface to this transport, batch compression/encryption |

These pages recover selected paths from this database. They do not reconstruct every NetherNet function or establish live interoperability. Concrete next targets and known capture limitations are listed in [README](../README.md) and the [verification report](../Evidence/nethernet-expansion-checks.md).
