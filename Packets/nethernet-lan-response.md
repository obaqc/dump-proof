# NetherNet LAN kind 1: discovery response

CONFIRMED selector **1** in `sub_1429A6370`, Windows Client 26.70.i64, AMD64. This selector belongs to LAN records, not the Minecraft application factory. Response interpretation is supported by consumer `sub_142981020`'s discovery-response diagnostic; full registration into that consumer remains unresolved.

| Offset | Field / observed receive use |
| --- | --- |
| `+0` | LE16 declared size |
| `+2` | LE16 kind 1 |
| `+4` | LE64 numeric sender |
| `+0x0C` | LE64 protocol version, generic guard permits 0/1 |
| `+0x14` | Four-byte producer field, not inspected by this receive branch |
| `+0x18` | Start of opaque copied response bytes |

CONFIRMED receive: common length/version checks, then at least 24 available bytes (`0x1429A66C0`). The branch creates source-address storage, copies `[R+24, actual_end)` through `sub_142968AF0` (`0x1429A6728`), and queues event variant index 4 (`0x1429A678C`). It does not enforce actual size equals declared size or parse the copied advertisement fields here.

CONFIRMED producer `sub_1429702B0`: reserves/prepends 24 bytes, writes kind 1, numeric sender, version 1 and count `min(original_size_u32,1148)` at `+0x14`; declared size is that count plus 24. The string retains its own actual length; count clamping alone does not prove truncation. It passes the resulting storage to `sub_14296F1C0` (`0x14297063A`). Producer evidence on this page is pseudocode navigation, not a separately complete assembly audit.

For a nonzero sender this receive path can update identity/address-related state through `sub_14296B250` and schedule a follow-up. Those operations do not establish an authenticated server or the historical varint advertisement schema.

[Complete LAN path](../NetherNet/Discovery.md). Evidence: [receive pseudocode](../Evidence/nethernet-expanded-function-1429a6370.md), [complete receive assembly](../Evidence/nethernet-resumed-assembly-1429a6370-0.md), [producer](../Evidence/nethernet-resumed-function-1429702b0.md), [consumer](../Evidence/nethernet-expanded-function-142981020.md). UNKNOWN: full advertisement encoding, producer/consumer size agreement, request correlation and active port default.
