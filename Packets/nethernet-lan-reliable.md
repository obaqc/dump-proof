# NetherNet LAN kind 3: reliable signaling wrapper

CONFIRMED selector **3** in producer `sub_142970920` and receive dispatcher `sub_1429A6370`, Windows Client 26.70.i64, AMD64. Descriptive role: retryable wrapper around a kind-2 LAN signaling record. This is not application packet ID 3 and does not identify the data-channel transport's ordered mode.

| Offset | Encoding | Observed content |
| --- | --- | --- |
| `+0/+2` | LE16 / LE16 | Exact total length / kind 3 |
| `+4/+0x14` | LE64 / LE64 | First / second numeric identifiers |
| `+0x0C` | LE64 | Protocol version exactly 1 |
| `+0x1C` | LE64 | Instance/correlation word |
| `+0x24` | LE64 | Nonzero reliable sequence/key |
| `+0x2C` | Nested record | Kind-2 header (32 bytes), then signaling payload |

CONFIRMED receiver: require at least 76 actual bytes; common reliable guard requires actual equals declared length and all four identifier/correlation qwords nonzero. Inner record must have kind 2, version 1, size at least 32 and at most available inner bytes, and matching first/second identities. It copies signaling bytes from actual outer offset 76 to actual end. It does not impose inner-length equality or validate its inner payload-count field in this dispatcher.

Receive history is keyed by correlation word and identities, with at most 256 contexts and 256 sequence bits per context. A new bit produces a signaling event and ACK; an already set bit produces an ACK without duplicate delivery; a sequence at least 256 behind the high value is rejected. Stale contexts expire after 60 s. This does not reorder delivery around gaps.

CONFIRMED producer/retry: at most 64 pending entries in this branch, pending bytes at most 262,144, new deadline 3 s, initial retry 100 ms, doubled retry interval capped at 500 ms. The pending sequence-exhaustion/budget path uses numeric error 119. Completion and task scheduling do not imply remote acceptance of the wrapped SDP/signal.

Evidence: [complete sender assembly](../Evidence/nethernet-resumed-assembly-142970920-0.md), [complete dispatcher assembly](../Evidence/nethernet-resumed-assembly-1429a6370-0.md), [complete retry assembly](../Evidence/nethernet-resumed-assembly-1429a80b0-0.md), [sender pseudocode](../Evidence/nethernet-resumed-function-142970920.md), [retry pseudocode](../Evidence/nethernet-resumed-function-1429a80b0.md). Full page coverage is in the [verifier report](../Evidence/nethernet-expansion-checks.md). [ACK layout](nethernet-lan-ack.md), [LAN structure/crypto details](../NetherNet/Discovery.md). UNKNOWN: complete source class/enum, identifier generation, full teardown and downstream signal authentication.
