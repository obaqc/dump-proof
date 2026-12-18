# Peer lookup and asynchronous signaling result

Database: `Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`. Main function: `sub_1422FBFF0`, VA `0x1422FBFF0`, provisional RVA `0x22FBFF0`. [Pseudocode](../Evidence/function-1422fbff0.md), [complete assembly](../Evidence/full-assembly-1422fbff0.md), [constructor incoming xrefs](../Evidence/login-pass-xrefs.md), [earlier wrapper/caller captures](../Evidence/nethernet-wrapper-callers.md).

## Source diagnostic and recovered ABI

CONFIRMED diagnostic string at `0x150BA1111`, used near `0x1422FCF98`:

```cpp
Bedrock::Threading::Async<NetherNet::ESessionError> __cdecl JsonRpc::WebRtcComponent::sendJsonRpcSignal(NetherNet::NetworkID, NetherNet::NetworkID, const std::string &)
```

It is paired with source path `handheld/src/common/network/services/signaling/WebRtcComponent.cpp` at `0x15085BC5D`. This is embedded diagnostic text, not a callable declaration recovered from debug information. IDA renders the machine function as:

```cpp
_QWORD *__fastcall sub_1422FBFF0(__int64 a1, _QWORD *a2,
                               __int128 *a3, __int64 *a4, _QWORD *Src);
```

INFERRED mapping: `a1` is the component, `a2` is output storage for the asynchronous result, `a3` and `a4` represent the two source-level `NetworkID` arguments, and `Src` is the source string. The difference between source diagnostic and machine arguments can involve hidden return/this parameters and lowered value types. Exact `NetworkID` layout and return ABI remain UNKNOWN; do not replace this evidence with a guessed public C++ header.

## Observed local control flow

CONFIRMED operations, with no invented enum names:

| Stage | Operation | Evidence |
| --- | --- | --- |
| Acquire shared state | Inspect component `+32`; attempt to promote retained state with atomic reference operations | `0x1422FC02A`–`0x1422FC066` |
| Missing state | Construct an asynchronous error/result object storing numeric value `24` | `0x1422FC06C`–`0x1422FC140` |
| Synchronize lookup | Lock mutex at retained state `+56` | `0x1422FC180`–`0x1422FC187` |
| Identity-like tag | Read third byte-group input discriminator at `a4+16`; handle values `0`, `1`, `2` via different hash/equality paths | `0x1422FC16F`–`0x1422FC325` |
| Find peer | Traverse bucket/node data rooted at state `+144`/`+160` and mask `+184` | `0x1422FC286`–`0x1422FC325` |
| Missing peer | Construct result storing numeric value `24` | `0x1422FC37A`–`0x1422FC44E` |
| Build/convert signal | Inner constructor, conversion, outer constructor and optional outer conversion | `0x1422FC568`, `0x1422FC7CA`, `0x1422FC986`, `0x1422FCA78`; [Transport.md](Transport.md) |
| Inner conversion failure | Construct result storing numeric value `33` | `0x1422FC851` |
| Outer conversion absence | Construct error/result containing numeric value `104` and obtain related context with `sub_142371EA0` | `0x1422FCA85`, `0x1422FCB02`, `0x1422FCBB9` |
| Successful local send path | Invoke `sub_1423720E0`, then attach asynchronous work | `0x1422FCE0A`, continuation near `0x1422FCF87` |
| Task/context association | Attach diagnostic context, initialize task mutex/state, associate with context vtable `+24`, call `sub_14110A7C0` | `0x1422FD111`, `0x1422FD25F`, `0x1422FD3D8`, `0x1422FD5D2` |

The map's tag/payload comparisons are confirmed code behavior, not a fully recovered `NetherNet::NetworkID` declaration. The peer record's two words at `+40/+48` are formatted as a UUID-shaped hexadecimal identifier before outer-message construction. The generator/version, routing namespace and identity-authentication guarantees are UNKNOWN. String formatting alone does not prove that an ID identifies a device, player account or transport endpoint.

## State and callback limits

UNKNOWN: peer creation/removal, address resolution, session handshakes, SDP/ICE grammar, WebRTC offer/answer transitions, retry/timeouts, disconnection rules, numeric error names, observer interface contract, completion callback semantics and remote delivery acknowledgment. `Async<ESessionError>` in a diagnostic does not prove that a locally successful conversion means remote delivery or completed connection establishment.

Next trace `sub_1423720E0`, `sub_142371EA0` and the continuation installed around `sub_14231A000`; follow their actual callbacks into transport and session state before assigning public names. Keep these service signaling results separate from Minecraft `DisconnectPacket` and application Login status packets.
