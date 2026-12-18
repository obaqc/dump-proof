# LAN discovery, signaling, reliable records and socket protection

Database `Windows Client 26.70.i64`, AMD64, base `0x140000000`, 2026-12-18. Resumed IDA handle `5a58d8ce` adopts the same GUI database used by earlier handle `ab1c78d6`. CONFIRMED below means the cited local operations; descriptive field names do not supply an unrecovered public header. [Survey](../Evidence/nethernet-resumed-survey.md), [capture verification](../Evidence/nethernet-expansion-checks.md).

## Entry points and path

| VA / RVA | Observed role | Evidence |
| --- | --- | --- |
| `0x14296CC60` / `0x296CC60` | Replace/listen on LAN socket, retry an occupied configured port with port zero, install receive callback | [Pseudocode](../Evidence/nethernet-resumed-function-14296cc60.md), [247-instruction assembly](../Evidence/nethernet-resumed-assembly-14296cc60-0.md) |
| `0x14296D020` / `0x296D020` | Construct socket wrapper, install primary/secondary tables, initialize crypto | [Pseudocode](../Evidence/nethernet-resumed-function-14296d020.md) |
| `0x1429A6370` / `0x29A6370` | Parse decrypted LAN record, queue events, validate reliable wrapper/ACK, maintain receive window | [Pseudocode](../Evidence/nethernet-expanded-function-1429a6370.md), [complete assembly page 0](../Evidence/nethernet-resumed-assembly-1429a6370-0.md), pages 240–1440; 1,503 instructions |
| `0x142963FC0` / `0x2963FC0` | Prepend kind-2 header to signaling bytes | [Pseudocode](../Evidence/nethernet-resumed-function-142963fc0.md), [140-instruction assembly](../Evidence/nethernet-resumed-assembly-142963fc0-0.md) |
| `0x1429641A0` / `0x29641A0` | Build 44-byte kind-4 ACK header | [Pseudocode](../Evidence/nethernet-resumed-function-1429641a0.md), [25-instruction assembly](../Evidence/nethernet-resumed-assembly-1429641a0-0.md) |
| `0x142970920` / `0x2970920` | LAN signaling send, conditional reliable wrapping, pending budgets/deadlines | [Pseudocode](../Evidence/nethernet-resumed-function-142970920.md), [bounded stores/timer instructions](../Evidence/nethernet-resumed-lan-retry-scoped.md) |
| `0x1429A80B0` / `0x29A80B0` | Retry/expire pending reliable records, reschedule work | [Pseudocode](../Evidence/nethernet-resumed-function-1429a80b0.md), [bounded retry arithmetic](../Evidence/nethernet-resumed-lan-retry-scoped.md) |

`sub_14296CC60` registers `sub_1429A6370` in a captured callback at `0x14296CE0C`, then calls `sub_140078170` at `0x14296CE26`. [Incoming references](../Evidence/nethernet-resumed-lan-xrefs.md) join the dispatcher to setup; it is not identified solely by a string search. The lower socket wrapper decodes received datagrams before supplying plaintext to the callback.

Setup reads a configuration value at primary LAN state `+0x2E0` and requested 16-bit port at `+0x2E8`; `sub_14296D020` receives both. It logs `[LAN] port {} already occupied, trying ephemeral port` and retries with zero on the observed occupied-port path. This does not prove the configured port is always 7551. The numeric default and configuration provenance remain UNKNOWN.

## Common packed plaintext header

CONFIRMED unaligned native loads on AMD64; field widths and little-endian storage follow the actual word/qword instructions. `R` denotes the decrypted receive pointer; `n` is actual available bytes.

| Buffer offset | Width | Observed meaning |
| --- | --- | --- |
| `+0x00` | LE16 | Declared record length |
| `+0x02` | LE16 | Kind selector, cases 0 through 4 |
| `+0x04` | LE64 | Sender numeric identifier; copied into tag-1 identity-like storage |
| `+0x0C` | LE64 | Protocol-version field; generic path permits 0 or 1, reliable path requires 1 |

The generic dispatcher checks `n >= 20`, `n >= declared_length`, then rejects version `>=2` with `[LAN] rejecting unsupported protocol version`. It switches on kind. It does **not** require equality of actual and declared lengths for every legacy kind. [Instructions](../Evidence/nethernet-resumed-assembly-1429a6370-0.md): `0x1429A639D`–`0x1429A644B`.

This corrects the historical interpretation of the final common qword as a request ID. The same field is compared to 2 at `0x1429A63C3`, and kind-2/ACK constructors write literal 1 there. Any distinct request/correlation ID must be proven elsewhere.

## Kind dispatch and local events

| Kind | Required available bytes | Additional operation | Individual record page |
| --- | --- | --- | --- |
| 0 | 20 through common guard | Copy sender identity and owned source-address data into event; event variant index 3 | [Discovery request](../Packets/nethernet-lan-request.md) |
| 1 | At least 24 | Convert source address; copy bytes from `R+24` to actual end into event; variant index 4 | [Discovery response](../Packets/nethernet-lan-response.md) |
| 2 | At least 32 | Copy second numeric identity from `+0x14`; source address as string; copy bytes from `R+32` to actual end; variant index 1 | [LAN signaling record](../Packets/nethernet-lan-signal.md) |
| 3 | At least 76, with reliable guards below | Validate kind-2 inner header, suppress duplicates, prepare ACK and conditionally queue signaling payload | [Reliable wrapper](../Packets/nethernet-lan-reliable.md) |
| 4 | Exactly 44, with reliable guards below | Match pending record/address/identifiers and remove it on match | [ACK](../Packets/nethernet-lan-ack.md) |

Cases 0/1/2 queue through `sub_1409151A0(L+0x1F8, event)`; cleanup `sub_14299FC80` receives a variant-related value, not a network packet selector. Numeric kind and event discriminant are separate. Source names for kinds 0/1 are supported by consumers `sub_1429809D0` and `sub_142981020`, whose diagnostics say `Received discovery request` / `Received discovery response`. The complete queue-to-consumer registration remains a further target. [Request consumer](../Evidence/nethernet-expanded-function-1429809d0.md), [response consumer](../Evidence/nethernet-expanded-function-142981020.md).

Legacy kinds copy to **actual end**, rather than slicing by declared length. Kind 1 does not decode an advertisement schema here. A 32-bit count is emitted at response offset `+0x14` by [sender `sub_1429702B0`](../Evidence/nethernet-resumed-function-1429702b0.md), but this receive branch begins copying at `+0x18`; its eventual validation/meaning remains separate.

## Kind-2 signaling body

`sub_142963FC0` makes room for 32 bytes before existing input bytes and writes:

```text
+00 LE16  min(original_payload_size_u32, 1140) + 32
+02 LE16  2
+04 LE64  first numeric identity
+0C LE64  1
+14 LE64  second numeric identity
+1C LE32  min(original_payload_size_u32, 1140)
+20       signaling bytes
```

The identity inputs must have discriminator byte 1. Failed discriminator checks call `sub_1408D2AB0`; the function does not silently accept the UUID-shaped tag-2 representation here. The observed count clamp does not by itself truncate the string's actual allocation/content: it grows original storage and writes clamped fields. Do not claim a universal enforced 1,140-byte datagram maximum solely from that count store. The receive path's copy-to-actual-end behavior is independently visible.

Payload meaning beyond opaque signaling bytes—including `CONNECTREQUEST`, SDP text parsing and identity verification—requires the next parser. These record selectors are not Minecraft application-packet IDs.

## Reliable outer header and validation

Kinds 3/4 extend the common header to 44 bytes:

| Offset | Width | Operation / interpretation |
| --- | --- | --- |
| `+0x14` | LE64 | Second numeric identifier; destination interpretation INFERRED from swapped ACK inputs/pending comparisons |
| `+0x1C` | LE64 | Instance/correlation word; ACK must equal local `L+0x340` |
| `+0x24` | LE64 | Reliable message sequence/key, used to find pending sends and index receive history |
| `+0x2C` | Remaining | Kind 3: complete kind-2 inner record; kind 4: no payload |

CONFIRMED reliable guards at `0x1429A6961`–`0x1429A69D7`: `n >=44`, version exactly 1, `n == declared_length`, selector 3 or 4, and all four qwords at `+4/+0x14/+0x1C/+0x24` nonzero. Type 4 then requires `n ==44`.

Type 3 requires at least 76 bytes. It copies the inner 32-byte header from `R+44` and checks inner kind 2, inner version 1, inner declared size at least 32 and no larger than `n-44`, plus both inner identifiers matching their outer counterparts. It copies the delivered signaling bytes from **`R+76` to actual end**. Inner declared-size equality and a check against the inner count at `+0x1C` are not present in this dispatcher path. [Complete instructions](../Evidence/nethernet-resumed-assembly-1429a6370-480.md), especially `0x1429A6D87`–`0x1429A6E4B`, and [payload copy](../Evidence/nethernet-resumed-assembly-1429a6370-1200.md) at `0x1429A7788`.

## Duplicate history and ACK behavior

After removing receive contexts with age at least **60,000,000,000 ns**, the dispatcher looks up a key containing the instance/correlation word and the two tagged numeric identities. It allows at most **256 receive contexts**. Each context has a highest sequence at node `+0x58`, a **256-bit bitmap** at `+0x60`, and last-seen timestamp at `+0x80`.

For sequence above the high value, it shifts history by `min(delta,256)` and records the new high value. If `highest-sequence >=256`, it rejects as outside the receive window. Otherwise it tests/sets the corresponding bit and updates last-seen time. It constructs an ACK with swapped identifier inputs and the incoming instance/sequence. Previously unseen bits also produce a local signaling event; already set bits follow the ACK path without a second delivery. This provides duplicate suppression; it does not hold newer messages until a missing lower sequence arrives.

`sub_1429641A0` writes first dword `0x0004002C` (length 44, kind 4), version 1 and both correlation qwords. The dispatcher sends prepared ACK bytes through `sub_14296F1C0` and logs `[LAN] ACK send failed: {}` on error. [ACK builder](../Evidence/nethernet-resumed-assembly-1429641a0-0.md), [bitmap/ACK code](../Evidence/nethernet-resumed-assembly-1429a6370-1200.md).

ACK receive looks up the pending message by sequence. If a pending entry exists, it compares source-address data (including an alternate normalized-address path), both stored numeric identity representations, and the instance word against local state. A mismatch logs `rejecting ACK that does not match its pending message`. A match subtracts the pending byte count and erases the entry. No pending match takes the empty-result path. Exact address-family normalization is delegated to the cited helpers; source address equality is not proof of authenticated account ownership.

## Sender budgets, retries and expiry

`sub_142970920` takes an interface base **`L+0x138`**; its `a1+0x1E0` pending tree is therefore primary `L+0x318`, consistent with receive. The reliable path refuses when pending count is greater than 63 or its next-sequence value is exhausted (`-1`). It also refuses when accumulated pending bytes plus candidate storage exceed **`0x40000` (262,144)**. The observed error value is 119; no public enum name is assigned. [Sender pseudocode](../Evidence/nethernet-resumed-function-142970920.md), [checked budget instructions](../Evidence/nethernet-resumed-lan-retry-scoped.md).

New pending storage has an expiry of `now+3,000,000,000 ns`, initial retry `now+100,000,000 ns` and interval 100 ms (`0x1429719ED`–`0x142971A0A`). `sub_1429A80B0` retries due records while `now < expiry`; its interval becomes `min(2*interval,500)` ms, and the next deadline becomes `now+interval*1,000,000`. Expired pending records are removed and their byte accounting reduced. This is elapsed-time/scheduled-work logic, not proof that a timer always executes at an exact wall-clock cadence. The once-only scheduling flag and eventual task execution depend on the context.

## Crypto wrapper: actual algorithm selection

CONFIRMED construction in `sub_142967CE0`: input `A` is copied to an eight-byte local; the digest update consumes those eight bytes at `0x142967DA5` within the init/update/final sequence. Native AMD64 storage makes that input `LE64(A)`. Digest selector `sub_1400574A0` returns descriptor `0x1500D9BE0`: numeric type 672, output size 32. The binary's own object-name lookup uses 40-byte entries at `0x1500DF590`; entry 672 at `0x1500E5E90` points to ASCII **`SHA256`**. This resolves the algorithm through actual descriptors and name bytes.

Cipher selector `sub_140069E40` chooses descriptor `0x1500F2950` or `0x1500F2A70` based on a CPU capability bit. Both have type 426, block size 16, key size 32 and IV size zero; object-name entry 426 at `0x1500E3820` points to **`AES-256-ECB`**. [Digest descriptor](../Evidence/nethernet-resumed-crypto-descriptors.md), [cipher descriptors](../Evidence/nethernet-resumed-cipher-descriptors.md), [name table](../Evidence/nethernet-resumed-crypto-name-table.md), [ASCII bytes](../Evidence/nethernet-resumed-crypto-name-bytes.md), [lookup implementation](../Evidence/nethernet-resumed-function-14005f250.md).

Thus `K = SHA256(LE64(A))` is established for this constructor's configured input. Its source/default, including the historical `0xDEADBEEF`, is not established here.

## Encode and decode ordering

CONFIRMED `sub_142968060`, [142 instructions](../Evidence/nethernet-resumed-assembly-142968060-0.md): reset/init cipher for encryption with derived key; reserve output; call `sub_140072BA0` over plaintext into the first 32 bytes; encrypt-update plaintext after that prefix; append encryption-final bytes; return pointer/length with result tag zero. [HMAC helper](../Evidence/nethernet-resumed-function-140072ba0.md) explicitly selects literal `HMAC`. Key length comes from the cipher descriptor, 32 bytes.

```text
HMAC-SHA256(K, plaintext) || AES-256-ECB-encryption(K, plaintext)
```

The [encryption-final helper](../Evidence/nethernet-resumed-function-140063520.md) contains the default block-fill operation `pad = block_size-buffered; fill pad bytes with pad`, the PKCS#7 pattern, plus distinct no-padding/provider branches. The LAN caller uses cipher reset/init/update/final without an explicit padding override. INFERRED: this selects ordinary PKCS#7 padding for the observed legacy AES descriptor. A complete reset/init/provider-state audit remains open, so the formula above does not hide that qualification.

CONFIRMED `sub_1429683B0`, [140 instructions](../Evidence/nethernet-resumed-assembly-1429683b0-0.md): require at least the digest length; save the leading 32 bytes; decrypt the remaining bytes; finalize; compute HMAC over resulting plaintext; compare it against the saved prefix with `sub_140072FB0`; only equality yields success. Failed decode remains tagged as error. [Comparison helper](../Evidence/nethernet-resumed-function-140072fb0.md).

Send wrappers `sub_142967FD0` / `sub_142968270` encode before delegating to lower socket sends; receive wrappers `sub_142968300` / `sub_1429685D0` decode and copy back only when result is successful and fits caller capacity. [Send-to wrapper](../Evidence/nethernet-resumed-function-142968270.md), [receive-from wrapper](../Evidence/nethernet-resumed-function-1429685d0.md), [table bytes](../Evidence/nethernet-resumed-lan-provider-tables.md). Failures can return zero; lower receive errors return `-1`. Those local values must not be reinterpreted as game-session error enums.

The key is derived from configured application data, not a user credential in this path. That packet-format protection does not establish a player account identity. No call here establishes the same encryption for WebRTC data-channel payloads or Minecraft batches.

## Open ends

UNKNOWN: default application ID/port and their configuration provenance; complete advertisement encoding; HTTP `/v1/join/{networkId}` request/response; source/namespace of all reliable identifiers; precise address normalization; full task cancellation/teardown; offer/answer signal grammar; identity-provider verification; final application-packet delivery. The old 20-byte header's `request_id` label is superseded by the explicit protocol-version comparison above.
