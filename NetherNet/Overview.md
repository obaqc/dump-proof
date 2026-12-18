# NetherNet evidence overview

Database: `Windows Client 26.70.i64`, AMD64, session `ab1c78d6`. RVAs use provisional base `0x140000000`. This audit establishes a signaling construction/send path. Transport reliability, framing, encryption, compression and full connection state machines remain UNKNOWN unless directly qualified below.

CONFIRMED: constructors populate `Signaling_WebRtc_v1_0` and `Signaling_SendClientMessage_v1_0` message objects. Both are called by `sub_1422FBFF0` (VA `0x1422FBFF0`, RVA `0x22FBFF0`), whose diagnostic string identifies `JsonRpc::WebRtcComponent::sendJsonRpcSignal`. The object construction, conversion, peer lookup, optional observer and asynchronous completion paths are visible in [pseudocode](../Evidence/function-1422fbff0.md) and [complete assembly](../Evidence/full-assembly-1422fbff0.md). Constructor xrefs and source diagnostic are in [login-pass-xrefs.md](../Evidence/login-pass-xrefs.md) and the pseudocode's referenced strings.

INFERRED: these objects form nested service signaling representations, with a converted inner message supplied to an outer send-client message. Their method literals, shared `2.0` prefix, nesting and diagnostic source path support that interpretation. Exact serialized JSON member names still require concrete serializer tracing. None of these observations assigns a Minecraft application packet ID to a signaling method.

Read [Transport.md](Transport.md) for conversion boundaries and unaudited transport claims, [Connection.md](Connection.md) for peer lookup and asynchronous behavior, and [structure observations](../Structures/Index.md) for object offsets. Historical [nethernet.md](nethernet.md) and [bedrock-wire.md](bedrock-wire.md) are preserved with audit qualifications. They contain useful leads but do not establish the current binary's complete behavior.

| Area | Current finding | Confidence / next evidence |
| --- | --- | --- |
| Signaling objects | Method strings and input-string copies, two constructor shapes | CONFIRMED; `sub_142319A80`, `sub_142319CF0` |
| Protocol prefix | Constructors copy the three bytes `2.0` | CONFIRMED [literal bytes](../Evidence/nethernet-version-bytes.md); actual JSON member unresolved |
| Peer identification | Tagged identity-like input drives a map lookup before construction/send | CONFIRMED instructions in `sub_1422FBFF0`; exact public `NetworkID` ABI UNKNOWN |
| Session result | Diagnostic names `Async<NetherNet::ESessionError>`; binary builds asynchronous result/task objects | CONFIRMED diagnostic/operations; numeric error enum names UNKNOWN |
| TURN and ping | Constructor paths contain `Signaling_TurnAuth_v1_0` and `System_Ping_v1_0` | CONFIRMED [TURN](../Evidence/function-14236aa40.md), [ping](../Evidence/function-142366bb0.md); complete transactions UNKNOWN |
| Endpoints and authorization headers | Historical notes list service URLs and headers | UNKNOWN in this audit; trace endpoint consumers and HTTP/WebSocket setup |
| SDP/ICE handshakes and peer addresses | Historical signal grammar and identity assertion remain leads | UNKNOWN; trace parsers and WebRTC calls |
| Reliability and fragmentation | Historical two-channel/fragment-byte claims unverified | UNKNOWN; trace channel creation and callback copying |
| Framing, compression, encryption | No current concrete wire implementation attached | UNKNOWN; keep service signaling, transport protection and game-packet transforms separate |
| Disconnects and callbacks | Failure/result construction and optional observer call visible | CONFIRMED limited path; disconnect state machine and observer contract UNKNOWN |

The highest-value next work is to resolve the concrete serializers selected by `sub_142C7DEA0`, then follow `sub_1423720E0` to its service transport and completion callbacks. Only after this should the historical JSON schema, endpoints and channel rules be promoted.
