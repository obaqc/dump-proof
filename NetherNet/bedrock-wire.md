# Bedrock 26.70 wire notes

Audit updated 2026-12-18. This page separates current application-buffer evidence from historical wire recipes. The older sections are retained below; the [backup](../Evidence/Backups/2026-12-18-nethernet-resume/NetherNet/bedrock-wire.md) preserves their original audit banner. Database base `0x140000000` is now reported by the [live survey](../Evidence/nethernet-resumed-survey.md); executable hashes remain unavailable.

## Established application-buffer path

CONFIRMED `sub_142B6C910` reads an unsigned VarInt header and extracts selector `header & 0x3FF`, field A `(header >> 10) & 3`, and field B `(header >> 12) & 3`. Its factory case 1 constructs Login; case 193 constructs RequestNetworkSettings. [Header/factory/reader trace](../Serialization/PacketHeader.md), [settings trace](../Serialization/RequestNetworkSettings.md). The source names `sender` and `recipient` are not established solely by that bit extraction, and the historical upper-bit-zero requirement has not been established as a receive validation rule.

CONFIRMED outgoing [sender trace](../Login/Sender.md): installed sender table `0x1503BBC40`, slot `+0x10`, branches through `sub_142B4E750`, composes conditional header bits and invokes packet writer `+0x28`. Helper `sub_142B713F0` can hand the resulting string to a matched connection entry's `+0x118` interface, slot `+8`. That concrete interface implementation remains UNKNOWN.

| Layer | Confirmed local representation | Unresolved join |
| --- | --- | --- |
| Application payload | Login ordinary reader: BE32 version and outer VarUInt-length request; inner request has two LE32 lengths | Complete concrete outer writer modes and actual transport handoff |
| RequestNetworkSettings | Ordinary reader BE32 version; writer output slot `+0x40` | Actual stream-object association and settings response/compression state |
| Application header | Unsigned VarInt, low 10-bit selector, two two-bit fields | Full public routing semantics and reserved-bit policy |
| Data channel | Countdown byte before each fragment; ordered assembly or unordered prefix stripping | Binding from application sender's final interface |
| LAN signaling | Packed kind-2 record, optional kind-3 reliable wrapper; HMAC/encryption wrapper | This is a separate signaling/discovery path; not an established game-batch encoding |
| Game batch | Historical `0xFE`, packet lengths and compression/encryption recipe | Concrete writer/reader and selected runtime transforms remain UNKNOWN |

The 255-fragment limit is a transport split limit, not a packet-registry size, sub-client count or batch compression limit. A channel receive queue may be partially consumed. Neither that queue boundary nor LAN kind 3 identifies an application packet. [Transport](Transport.md), [LAN records](Discovery.md), [memory bases](Internals.md).

## Crypto and compression evidence boundaries

The LAN wrapper now has a joined HMAC-SHA256/AES-256-ECB path, with application-derived key bytes. This cannot establish the historical ECDH-P384/AES-CTR game path below. Similarly, the presence of `AES-256-CTR`, `AES-256-CFB8`, `Snappy` or handshake reflection strings does not establish their active consumers, message ordering, keys or nonce/counter reset policy.

UNKNOWN in the current game-batch trace: `0xFE` placement, compression-selector gating and algorithm IDs, full length-delimited batch grammar, settings threshold endian/field mapping, checksum formula, key derivation, cipher mode selection, counter lifetimes and live sub-client routing. The final connection interface is the concrete next target; its construction/table must be traced before importing any of these historical recipes.

## Historical wire recipe

The following sections preserve the earlier claims. Only the narrower observations in the sections above have current executable support.

## Batch

```text
0xFE
[compression byte]          only after NetworkSettings
compressed or plain body
[8-byte checksum]           only while encrypted
```

* `0x00` = raw DEFLATE
* `0x01` = raw Snappy
* `0xFF` = stored / uncompressed

Body is a sequence of `VarUInt length + packet bytes`. A packet is never empty.

## Packet header

```text
bits  0..9    packet id (0..1023)
bits 10..11   sender sub-client id (0..3)
bits 12..13   recipient sub-client id (0..3)
bits 14..31   reserved, must be zero
```

Encoded as a VarUInt. The common case is one byte.

## Encryption

Current 26.70 path (as implemented in the target client family):

```text
shared = ECDH-P384(client private, server x5u public)
key    = SHA-256(salt || shared)
iv     = key[0..12] || 00 00 00 02
AES-256-CTR
```

`0xFE` remains in clear. The rest of the batch is encrypted. Before encryption
an 8-byte checksum is appended:

```text
SHA-256(counter_le_u64 || plaintext_after_0xFE || key)[0..8]
```

Send and receive counters are independent and start at 0.

Legacy fallback supported by the library: AES-256-CFB8 with `iv = key[0..16]`,
no checksum. Select it explicitly when talking to an older server.

The server handshake JWT is ES384. `x5u` is base64 SPKI DER. `salt` is base64.
The client replies with `ClientToServerHandshake` after installing the cipher.

## Compression

`NetworkSettings.compression_threshold` is a little-endian `u16`.
`compression_algorithm` is a little-endian `u16` mapped to `deflate` or `snappy`.
Batches smaller than the threshold use `0xFF` and are stored.

## Sub-clients

The same packet ID is reused with sender/recipient bits. `sender=0` is the
primary client. Recipient `1..3` targets a split-screen slot. A sub-client login
is a normal `Login`/`SubClientLogin` packet sent to that slot; all replies arrive
on the primary connection and are distinguished by the header.

## IDA references

| Address | Observation |
| --- | --- |
| `0x150B9ABFE` | Handshake JWT docs: `salt`, `x5u` |
| `0x141EF2800` | `ServerToClientHandshake` reflection field |
| `0x141EF3110` | Handshake packet payload type |
| `0x150B278B8` | `AES-256-CFB8` provider string (legacy path) |
| `0x150B19C3C` | `AES-256-CTR` provider string |
| `0x1507EA6C0` | `Snappy` |
| `0x15089FA2A` | corrupted Snappy block length error |
