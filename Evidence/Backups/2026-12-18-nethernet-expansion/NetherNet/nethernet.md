# NetherNet — implementation notes and endpoints

> Audit status, 2026-12-17: this historical document is preserved. Endpoints, headers, channel settings, framing, discovery cryptography and the end-to-end sequence below have not been re-established through their executable paths in the current IDA audit. Treat them as UNKNOWN unless a narrower finding is explicitly confirmed in [Overview.md](Overview.md), [Transport.md](Transport.md) or [Connection.md](Connection.md). The two signaling constructor literals are confirmed; their presence alone does not confirm the full JSON schema. Image base `0x140000000` below remains provisional in this audit. Original text follows unchanged.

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
