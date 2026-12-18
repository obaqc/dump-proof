# NetherNet LAN kind 4: reliable ACK

CONFIRMED selector **4**, builder `sub_1429641A0`, receiver `sub_1429A6370`, Windows Client 26.70.i64, AMD64. Direction: generated in response to valid reliable LAN input and received to retire local pending sends. No game Login/PlayStatus meaning is assigned to this ACK.

| Offset | Encoding | Field |
| --- | --- | --- |
| `+0` | LE16 | Exactly 44 |
| `+2` | LE16 | Kind 4 |
| `+4` | LE64 | First numeric identity |
| `+0x0C` | LE64 | Exactly protocol version 1 |
| `+0x14` | LE64 | Second numeric identity |
| `+0x1C` | LE64 | Incoming reliable instance/correlation word |
| `+0x24` | LE64 | Incoming reliable sequence |

Builder writes dword `0x0004002C`, requires both tagged identity inputs have discriminator 1, stores the supplied two correlation words, and returns output storage. Its receive-side caller swaps the reliable record's identifier inputs when generating the ACK. [Builder pseudocode](../Evidence/nethernet-resumed-function-1429641a0.md), [complete 25 instructions](../Evidence/nethernet-resumed-assembly-1429641a0-0.md).

CONFIRMED receive: common reliable guard requires actual length equals declared, version 1, and four nonzero qwords. Kind 4 additionally requires actual size exactly 44, otherwise logs `rejecting ACK with unexpected payload`. It searches pending tree `L+0x318` by sequence. If found, source address and expected identities must match and the correlation word must equal local `L+0x340`. Mismatch logs `rejecting ACK that does not match its pending message`; match reduces byte accounting `L+0x338` and erases the pending entry. No matching pending entry yields no retirement operation.

Registration is the shared callback installed by `sub_14296CC60`; dispatcher kind check starts at `0x1429A6D2B`, matching guards near `0x1429A750F`, accounting at `0x1429A77D6`. [Complete dispatcher assembly](../Evidence/nethernet-resumed-assembly-1429a6370-0.md), [dispatcher pseudocode](../Evidence/nethernet-expanded-function-1429a6370.md).

The ACK confirms only this local reliable-record matching condition. It does not prove authenticated account ownership, successful SDP verification, WebRTC readiness or game-packet processing. [Reliable wrapper](nethernet-lan-reliable.md), [LAN path and address-normalization boundary](../NetherNet/Discovery.md).
