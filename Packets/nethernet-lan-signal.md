# NetherNet LAN kind 2: signaling bytes

CONFIRMED selector **2**, constructor `sub_142963FC0`, receiver `sub_1429A6370`, Windows Client 26.70.i64, AMD64. Direction: local LAN signaling producer and incoming LAN receive callback are both present. No application Login state or game-packet ID is assigned to this record.

| Offset | Encoding | Producer / receiver |
| --- | --- | --- |
| `+0` | LE16 | Declared size, producer writes `min(payload_size_u32,1140)+32` |
| `+2` | LE16 | Kind 2 |
| `+4` | LE64 | First numeric identity |
| `+0x0C` | LE64 | Producer writes version 1; generic receiver accepts 0/1 |
| `+0x14` | LE64 | Second numeric identity, copied into tag-1 storage |
| `+0x1C` | LE32 | Producer writes `min(payload_size_u32,1140)` |
| `+0x20` | Byte sequence | Signaling payload |

CONFIRMED constructor checks both input identity tags equal 1, prepends 32 bytes, writes fields with unaligned native stores, and returns string-like storage. The clamp controls encoded counts; no separate shrinking of actual original payload is established. [Complete 140-instruction constructor](../Evidence/nethernet-resumed-assembly-142963fc0-0.md), [pseudocode](../Evidence/nethernet-resumed-function-142963fc0.md).

CONFIRMED incoming branch requires common guards and at least 32 available bytes (`0x1429A6481`); copies first/second identities, converts source address to string, copies payload from `R+32` to actual end (`0x1429A6522`) and queues event variant index 1 (`0x1429A65CC`). It does not validate the count at `+0x1C` against copied payload size here. If sender is nonzero, it may update address-related state and schedule follow-up work.

Kind 2 can also appear inside a [kind-3 reliable wrapper](nethernet-lan-reliable.md). The inner kind/version/identifiers are then checked against the outer record, and delivered bytes start at outer `+76`. This is distinct from data-channel countdown framing.

Evidence: [receive pseudocode](../Evidence/nethernet-expanded-function-1429a6370.md), [complete receive assembly](../Evidence/nethernet-resumed-assembly-1429a6370-0.md), [sender](../Evidence/nethernet-resumed-function-142970920.md). UNKNOWN: exact text grammar, connection-ID semantics, offer/answer dispatch and identity-verifier integration. [Socket wrapper and internal structures](../NetherNet/Discovery.md).
