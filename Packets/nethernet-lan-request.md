# NetherNet LAN kind 0: discovery request

CONFIRMED selector **0** in `sub_1429A6370`, Windows Client 26.70.i64, AMD64. This is a LAN transport selector, separate from application registry IDs. Descriptive request role is supported by the discovery-request consumer diagnostic; runtime queue-to-consumer registration remains unresolved.

| Property | Evidence |
| --- | --- |
| Direction/state | Incoming LAN receive callback; no Login state requirement established |
| Registration | `sub_14296CC60` installs callback `sub_1429A6370` at `0x14296CE0C` |
| Dispatch | Kind-zero branch at `0x1429A65FA`; common checks start `0x1429A639D` |
| Local event | Sender copied to tag-1 identity; owned address data; variant index 3; queue call `0x1429A669A` |
| Consumer lead | `sub_1429809D0`: `Received discovery request from ... with network id ...` |

Fields: LE16 declared size at `+0`, LE16 kind 0 at `+2`, LE64 sender at `+4`, LE64 protocol version at `+0x0C`. Common receive checks require at least 20 available bytes, declared size no larger than available, and version below 2. This branch does not require actual size exactly 20 or a nonzero sender. It does not parse the final qword as a request ID.

The kind-zero branch skips the identity/address-update block shared by kinds 1/2 because its selector is zero. It queues its event and returns. Request transmission, request constructor and final response policy are not fully traced on this page.

[Common layout, socket protection and unresolved defaults](../NetherNet/Discovery.md). Evidence: [full receive pseudocode](../Evidence/nethernet-expanded-function-1429a6370.md), [complete assembly start](../Evidence/nethernet-resumed-assembly-1429a6370-0.md), [request consumer](../Evidence/nethernet-expanded-function-1429809d0.md), [registration](../Evidence/nethernet-resumed-function-14296cc60.md). Exact original source type, advertisement policy and live direction beyond the incoming callback remain UNKNOWN.
