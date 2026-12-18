# NetherNet — implementation notes and endpoints

Audit updated 2026-12-18. The table below is the current interpretation; the older notes below it are retained as historical research. Before this continuation, the entire page was marked unaudited. The expansion now supplies executable evidence for selected transport, identity and LAN claims and corrects the old LAN header. [Database survey](../Evidence/nethernet-resumed-survey.md), [verification](../Evidence/nethernet-expansion-checks.md).

## Current claim audit

| Historical claim | Current status and concrete boundary |
| --- | --- |
| Fixed multiplayer/session and signaling hosts | UNKNOWN as active endpoint configuration; string presence or a recipe is insufficient |
| `/ws/v1.0/messaging/connect` suffix | CONFIRMED concatenation in `sub_142A848C0`, e.g. `0x142A84EDE` / `0x142A85026`; [pseudocode](../Evidence/nethernet-expanded-function-142a848c0.md). Host/scheme/auth headers and final socket call remain unresolved |
| Dedicated join URL exactly `/v1/join?version=...` | UNKNOWN; saved navigation also finds `{}/v1/join/{}` and `Expected /v1/join/{networkId}`. These are distinct shapes, not interchangeable proof; [navigation](../Evidence/nethernet-expanded-discovery-navigation.md) |
| UDP discovery always uses 7551 | UNKNOWN default; actual setup reads a configured port and can fall back to port zero; [Discovery](Discovery.md) |
| All listed JSON-RPC schemas/directions | Only selected constructor literals, conversion nesting and response-key storage established; serializer schemas and complete transaction directions remain UNKNOWN |
| `TYPE CONNECTION_ID DATA` parser | UNKNOWN exact grammar; no confirmed separator/count parser attached |
| Two channel labels and creation flags | Incoming `ReliableDataChannel` is exact; every other label takes fallback adapter. Outgoing labels/options/stream IDs remain UNKNOWN; [Connection](Connection.md) |
| Countdown fragmentation | CONFIRMED ordered send/reassembly, 255-fragment ceiling; selector-0 oversize drop; [Transport](Transport.md) |
| Unreliable prefix must equal zero | Local sender emits zero; receiver discards the first byte without a zero comparison. A universal receive-side rule is unsupported |
| SDP `assertion` and nested `idp` envelope | CONFIRMED JSON kinds, encoded size bound and four-string result; [Identity](Identity.md) |
| ES384/raw signature/token/domain recipe | UNKNOWN concrete signer/verifier and trust policy; type checks do not authenticate a token |
| LAN HMAC-SHA256 + AES-256-ECB | CONFIRMED encode/decode call chain and binary algorithm descriptors. Default PKCS#7 is INFERRED pending full initialization-state audit; [Discovery](Discovery.md) |
| LAN key derives from application value | CONFIRMED SHA256 over the constructor input's eight native little-endian bytes. Constant `0xDEADBEEF` and configuration source remain UNKNOWN |
| Common header ends in `request_id` | **CORRECTED:** qword at `+0x0C` is checked as protocol version 0/1; kind 2 and reliable records write 1 |
| Only discovery request/response kinds exist | **EXPANDED:** dispatcher has kinds 0–4, including signal, reliable wrapper and ACK; reliable records add three qwords after the common header |
| Advertisement varint field order | UNKNOWN full producer/consumer chain. Dispatcher copies opaque bytes; a copied blob is not a schema proof |
| Game encryption/handshake sequence | Separate [application wire audit](bedrock-wire.md); no end-to-end acceptance test |

## Historical notes retained for comparison

The sections below are the preserved claims, not an additional confidence tier. Where they conflict with the matrix, use the addressed implementation evidence above. In particular, do not implement their old LAN `request_id` header as the current record format. Original pre-continuation content is also in the [backup](../Evidence/Backups/2026-12-18-nethernet-resume/NetherNet/nethernet.md).

Read-only notes for the Bedrock 26.70 family. These are protocol observations, not
credentials. No Mojang code is copied.

## Endpoints

| Purpose | Method | Endpoint |
| --- | --- | --- |
| Multiplayer session token | `POST` | `https://authorization.franchise.minecraft-services.net/api/v1.0/multiplayer/session/start` |
| NetherNet signaling WebSocket | `WSS` | `wss://signal.franchise.minecraft-services.net/ws/v1.0/messaging/connect` |
| Dedicated-server advertisement | `GET` | `http://HOST:19132/v1/join?version=1.26.70` |
| NetherNet LAN discovery | `UDP` | `HOST:7551` |
| Default Bedrock game port | `UDP` | `HOST:19132` |

The signaling socket sends the multiplayer token in `Authorization`, plus a
per-connection `session-id` and `request-id` UUID. `https://` also works with the
Node `ws` client; `wss://` is the explicit form.

## Signaling JSON-RPC

All frames are JSON-RPC 2.0. Methods observed in the client path:

| Method | Direction | Meaning |
| --- | --- | --- |
| `Signaling_TurnAuth_v1_0` | client → service | Request TURN credentials |
| `Signaling_SendClientMessage_v1_0` | client → service | Send a signal to a peer |
| `Signaling_ReceiveMessage_v1_0` | service → client | Deliver one or more signals |
| `Signaling_DeliveryNotification_V1_0` | client → service | Ack a delivered message |
| `Signaling_WebRtc_v1_0` | both | Wrapper around the SDP/ICE text |
| `System_Ping_v1_0` / `System_Pong_v1_0` | both | Keepalive |

The TURN response is `result.TurnAuthServers` (array of ICE server objects).

A signal is a single string:

```text
TYPE CONNECTION_ID DATA
```

Observed types: `CONNECTREQUEST`, `CONNECTRESPONSE`, `CANDIDATEADD`,
`CONNECTERROR`. `DATA` may contain spaces (SDP); only the first two spaces are
separators.

## WebRTC data channels

The offer creates two SCTP data channels:

```text
ReliableDataChannel    ordered: true
UnreliableDataChannel  ordered: false, maxRetransmits: 0
```

Each SCTP message starts with one byte: the number of fragments still to follow.
`[2, part0] [1, part1] [0, part2]` reassembles to `part0 + part1 + part2`.
A complete message is delivered only on `0`.

The reliable channel is used for Bedrock batch traffic. The unreliable channel
is prefixed with `0x00` and must fit in one SCTP message.

## SDP identity assertion

The client inserts an `a=identity:` line after the SHA-256 DTLS fingerprint:

```text
a=fingerprint:sha-256 AA:BB:...
a=identity:BASE64(JSON)
```

`JSON` is:

```json
{
  "assertion": "{\"fingerprints\":\"<ES384 header>..<signature>\",\"token\":\"<multiplayer token>\"}",
  "idp": {
    "domain": "https://authorization.franchise.minecraft-services.net/",
    "protocol": "default"
  }
}
```

The signed payload is:

```json
{"fingerprint":[{"algorithm":"sha-256","digest":"AA:BB:..."}]}
```

`alg` is `ES384`; the signature is raw `R || S` (96 bytes), base64url. Remove the
remote `a=identity:` line before `setRemoteDescription`.

## Discovery packet (UDP 7551)

Request and response use the same envelope:

```text
HMAC-SHA256(key, plaintext) || AES-256-ECB(PKCS#7(plaintext))
```

`key = SHA-256(little_endian_u64(application_id))`; the public application id is
`0xDEADBEEF`. Plaintext header is little-endian:

```text
u16 length, u16 kind, u64 sender_network_id, u64 request_id
```

Request: `kind = 0`, `length = 20`, random nonzero request id.
Response: `kind = 1`, then ASCII hex of the advertisement.

The advertisement is a varint sequence:

```text
u8 data_version
string name
zigzag32 protocol
string version
string level_name
zigzag32 players
zigzag32 max_players
zigzag32 game_type
bool editor
bool hardcore
bool online_auth
bool self_signed_auth
string nonce
zigzag32 connection_type
```

The discovery MAC protects the packet format, not the server operator.

## IDA evidence (Windows 26.70)

Database: `Windows Client 26.70.i64`, module `Minecraft.Windows.exe`, image base
`0x140000000`.

| Address / string | Observation |
| --- | --- |
| `0x15030EB80` | `NetherNetProtocolVersion` |
| `0x15030ED20` | `NetherNetCreatePeerConnection` |
| `0x15030ED70` | `NetherNetConnectRequest` |
| `0x15030ED98` | `NetherNetConnectResponse` |
| `0x15030EDF8` | `NetherNetInactivityTimeout` |
| `0x15030F028` | `NetherNetSignalingParsingFailure` |
| `0x141EF2800` | `ServerToClientHandshake` field description: `salt` + signer public key `x5u` |
| `0x150B9ABFE` | Full handshake JWT description (salt, x5u) |

The handshake packet is a JWT string. The server’s public key is in the JWT
header `x5u`; the encryption salt is in the payload `salt`.

## Minimal client sequence

```text
POST /multiplayer/session/start  -> signedToken
WS   /messaging/connect          -> TURN credentials
RTCPeerConnection                -> ReliableDataChannel / UnreliableDataChannel
SDP offer + a=identity           -> CONNECTREQUEST
answer                           -> CONNECTRESPONSE
Bedrock RequestNetworkSettings   -> NetworkSettings
Login                            -> ServerToClientHandshake (optional)
ClientToServerHandshake          -> PlayStatus / resource packs / StartGame
```
