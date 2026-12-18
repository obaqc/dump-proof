# Bedrock 26.70 wire notes

> Audit status, 2026-12-17: preserved historical wire notes. Batch framing, header bit assignments, compression, encryption, checksums and sequencing below remain UNKNOWN in the current binary audit until concrete implementations and callers are attached. See [Serialization/Index.md](../Serialization/Index.md) for currently verified primitives and [NetherNet overview](Overview.md) for signaling scope. Original text follows unchanged.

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
