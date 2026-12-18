# Login construction and reading

## Evidence scope

Database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`. All RVAs use provisional base `0x140000000`; independent image metadata confirmation remains UNKNOWN. Names beginning `sub_` are IDA names. Descriptive roles below are analysis labels, not recovered C++ symbols. [Cross-references](../Evidence/login-pass-xrefs.md), [function index](../Functions/Index.md), [packet registry page](../Packets/login.md).

CONFIRMED: Login registration `sub_145224D60` (VA `0x145224D60`, RVA `0x5224D60`) associates registry value `1` with `LoginPacket`. Its reflection helper `sub_145226880` labels `Client Network Version` and `Connection Request`; those labels do not establish wire encoding. The name getter has pointer references at `0x1503BD710`; reader `sub_145225120` is referenced at `0x1503BD780`, and serialization entry `sub_1452244C0` at `0x1503BD728`. See [vtable bytes](../Evidence/login-vtable-bytes.md), [getter xrefs](../Evidence/login-xrefs.md) and [reflection pseudocode](../Evidence/function-145226880.md).

The receive-buffer header now establishes Login selector 1, its factory, reader wrapper and dispatch to handler slot `+0x838`; a compatible server implementation is identified. [Header and dispatch](../Serialization/PacketHeader.md), [server and outgoing delivery boundaries](Delivery.md). Runtime registration, live traffic direction, named connection state, send-side state transitions and full authenticated identity policy remain UNKNOWN. Presence of a reader alone would not establish a server handler.

## Vtable, defaults and local packet handoff

CONFIRMED: constructor/factory `sub_142B71770` (VA `0x142B71770`, provisional RVA `0x2B71770`) allocates 88 bytes including shared-control storage, installs `off_1503BD700` at allocation `+16`, and returns that interior object pointer with its control pointer. Relative to the packet pointer, it initializes the version at `+48` to `-1` and request pointer at `+56` to null. The allocation size includes the wrapper and must not be quoted as packet `sizeof`. [Pseudocode](../Evidence/function-142b71770.md), [assembly](../Evidence/full-assembly-142b71770.md), [table-base xrefs](../Evidence/login-table-base-xrefs.md).

This establishes the vtable base `0x1503BD700`: the name getter is slot `+16`, serialization entry slot `+40`, reader slot `+128`. Slot `+56` is `sub_141EDF2E0`, which loads the same object's slot `+40`, clears the fourth integer argument register `r9d`, and tail-calls through the indirect-call guard. It is a serialization adapter; its decompiled no-argument prototype omits the register data flow, so no public prototype is asserted. It is not evidence of a packet handler. [Expanded pointer bytes](../Evidence/login-vtable-expanded.md), [adapter assembly](../Evidence/assembly-141edf2e0.md).

CONFIRMED: after calling the JSON builder, `sub_143EE2E40` (VA `0x143EE2E40`, provisional RVA `0x3EE2E40`) copies the request with `sub_140E01200`, installs the Login vtable into a local packet, sets version `2259` at `0x143EE4654`, supplies the request pointer, and invokes vtable slot `+16` on the interface stored at caller-context `+128` at `0x143EE4684`. [Pseudocode](../Evidence/function-143ee2e40.md), [complete assembly](../Evidence/full-assembly-143ee2e40.md). For the traced creator/setup path, the [receiving sender](Sender.md) has table `0x1503BBC40`, slot `+0x10` → `sub_142B4E750`, with conditional serialization and connection handoff. INFERRED: local outgoing Login routing. Network destination, complete direction/state policy and actual wire-send completion remain UNKNOWN. The caller supplies `ClientIsEditorCapable = true` and education-role input `3` to this particular builder invocation; those are caller-specific values, not universal Login defaults.

## Outer reader and serialization modes

CONFIRMED in [reader pseudocode](../Evidence/login-function-145225120.md) and [reader assembly](../Evidence/login-read-assembly.md): `sub_145225120` uses the following path when the packet's mode is outside `3`, `4`, `5`.

| Order | Field | Encoding | Condition / evidence |
| --- | --- | --- | --- |
| 1 | Client network version | Four bytes, big-endian | Call `sub_141110730` at `0x1452251D1`; helper reads four bytes and swaps at `0x141110796` |
| 2 | Connection request byte count | Unsigned VarInt, seven payload bits per byte | Reached on version `2259` (`0x8D3`); call `sub_141113BC0` at `0x145225223`, which wraps `sub_141113010` and `sub_141112350` |
| 3 | Connection request bytes | Exactly the preceding number of bytes | Length/available-data/allocation checks in `sub_141113010`; content is passed onward to request construction |

The matched version bytes are `00 00 08 D3`. This is a comparison constant in this reader, not a version negotiated for all paths. On a different successfully read version, the function moves the stream read position to its end at `0x1452252FD` and continues with the version and a null request. It must not be described as unconditionally rejecting every version mismatch. Stream/read failures and request-validation failure follow separate error paths. Validation failure constructs an error with numeric value `22` near `0x145225BA3`; its enum name is UNKNOWN.

After request construction and successful validation, the reader stores the version at packet `+0x30` (`0x14522562F`) and request pointer at `+0x38` (`0x145225648`). These are object offsets, not wire offsets. CONFIRMED follow-up: caller `sub_142B6C910` invokes read-wrapper slot `+0x48` → `sub_145224640`, which invokes reader slot `+0x80` and then checks stream error/consumption; numeric consumption error is 104. [Traced caller, tables and assembly](../Serialization/PacketHeader.md), [wrapper pseudocode](../Evidence/login-function-145224640.md). Complete caller policy and runtime handler registration remain separate questions.

CONFIRMED: `sub_1452244C0` (VA `0x1452244C0`, RVA `0x52244C0`) branches by mode. Modes `3`, `4`, `5` call `sub_1453190A0(a3, packet+48, a2)` at `0x145224536`. Other modes use output vtable `+64` for the labeled version, build the request via `sub_140E01A50` at `0x145224563`, and use output vtable `+160` for its bytes. The concrete outer output implementation has not been resolved; this page therefore establishes the ordinary reader format and inner request writer, not every outer writer mode. [Serialization entry](../Evidence/login-function-1452244c0.md), [alternate path](../Evidence/function-1453190a0.md).

## Inner connection-request envelope

CONFIRMED: `sub_140E01A50` (VA `0x140E01A50`, RVA `0xE01A50`) constructs two length-prefixed byte sequences:

```text
four-byte little-endian length A
A bytes: serialized JSON containing Token and AuthenticationType
four-byte little-endian length B
B bytes: conditional payload assembled from three string components
```

Length A is written at call site `0x140E01B4A`, bytes A at `0x140E01B6B`; length B at `0x140E01C99`, bytes B at `0x140E01CBA`. If request byte `+136 != 1`, length B is zero and no payload bytes are appended (`0x140E01BD9`, `0x140E01BF6`). The first JSON object is still emitted. The builder truncates string sizes to 32 bits for the prefix calls; no explicit large-input guard is established at those calls.

The builder installs `off_1503102E0`. Its slot `+56` at `0x150310318` points to `sub_141033C60`, which passes the address of an `int` and count `4` to slot `+72`. Slot `+72` at `0x150310328` points to `sub_140E495E0`, which appends with `memmove`. Native AMD64 byte order establishes the little-endian lengths. This evidence is separate from the outer reader's VarUInt prefix. [Builder pseudocode](../Evidence/function-140e01a50.md), [complete assembly](../Evidence/full-assembly-140e01a50.md), [slot bytes](../Evidence/packet-name-fragments.md), [length writer](../Evidence/function-141033c60.md), [byte appender](../Evidence/function-140e495e0.md).

| Field | Type | Example | Description | Evidence |
| --- | --- | --- | --- | --- |
| `Token` | JSON string | `<authentication-token>` | Copies request member `+144` | `sub_140E01A50`, constructor `0x140E01AB2`, key lookup `0x140E01AC3` |
| `AuthenticationType` | JSON signed integer constructed from 32 bits | `<authentication-enum>` | Request member `+176`; enum meanings UNKNOWN | constructor `sub_1400014B0` at `0x140E01AEA`, key `0x140E01AFB` |

CONFIRMED: incoming request bytes reach `sub_140E17BF0` at `0x1452253BB`, which calls `sub_140E014E0` at `0x140E17C14`. IDA's recovered prototype for the wrapper omits a source argument visible at the caller; do not adopt it as a public ABI. `sub_140E014E0` installs reader vtable `off_150310330` and reads two strings via `sub_1410332A0` at `0x140E01534` and `0x140E015B1`.

The vtable slot `+16` resolves to `sub_141034F60`, whose slot `+56` resolves to `sub_141034980`: this reads four native bytes through slot `+72` → `sub_140E49430`. Negative signed lengths fail, zero returns an empty string, and a nonzero length leads to a bounds-checked byte copy. The convenience wrapper `sub_1410332A0` maps read failure to an empty result. First-string JSON parsing uses `sub_140E01850`; failure replaces its destination with a default JSON value. That parser performs a nesting scan with a limit of 64 before delegating to `sub_14000D2D0`. The second string goes to `sub_146316450` with argument `10485760`; this callee's exact parser and signature-verification semantics remain UNKNOWN. No trailing-byte rejection has been established inside `sub_140E014E0`.

Evidence: [parser](../Evidence/function-140e014e0.md), [assembly](../Evidence/assembly-140e014e0.md), [vtable bytes](../Evidence/request-reader-slots.md), [string wrapper](../Evidence/function-1410332a0.md), [length-prefixed reader](../Evidence/function-141034f60.md), [native-int reader](../Evidence/function-141034980.md), [copy helper](../Evidence/function-140e49430.md), [JSON parser](../Evidence/function-140e01850.md). This traces envelope reading; authentication token validation remains a separate open investigation.

## Identity, device and platform JSON

CONFIRMED: `sub_140E16830` (VA `0x140E16830`, RVA `0xE16830`) constructs a larger JSON object and calls the [skin builder](SkinData.md) at `0x140E1694A`. Its incoming code xref is `sub_143EE2E40` at `0x143EE446B`. The table describes this builder's properties, not a binary field order, server schema or list of mandatory Login inputs. `aN` refers to the recovered parameter numbering in [full pseudocode](../Evidence/function-140e16830.md); [complete assembly](../Evidence/full-assembly-140e16830.md) verifies calls and conditions. Signed constructors are captured at [32-bit](../Evidence/function-1400014b0.md) and [64-bit](../Evidence/function-1400014c0.md).

| Field | Type | Example | Description | Evidence |
| --- | --- | --- | --- | --- |
| `SelfSignedId` | string | `<self-signed-id>` | Copies `a4`; ownership/provenance unresolved | key `0x140E1689A` |
| `ServerAddress` | string | `<server-address>` | Copies `a5`; grammar unresolved | `0x140E168E0` |
| `ClientRandomId` | signed 64-bit JSON integer | `1234` | Constructor `sub_1400014C0` with `a6`; generation unresolved | `0x140E1690B`, key `0x140E1691F` |
| `IsEduMode` | boolean | `true` | Inserted only if `a14 != 0`, with value true | `0x140E16957`–`0x140E1697A` |
| `EduTokenChain` | string | `<component>.<component>.<component>` | Education branch; formatted from `a15` when `a15+128 == 1`, otherwise empty | `0x140E169A8`, `0x140E16A41`, key `0x140E16A7E` |
| `EduSessionToken` | string | `<education-token>` | Education branch, `a16` | `0x140E16AFC` |
| `EduJoinerToHostNonce` | string | `<nonce>` | Education branch, `a17` | `0x140E16B38` |
| `ADRole` | signed integer constructed from 32 bits | `<role>` | Education branch, byte argument `a18`; enum UNKNOWN | `0x140E16B63`, key `0x140E16B77` |
| `ClientIsEditorCapable` | boolean | `false` | `a12` | `0x140E16BB3` |
| `ClientEditorConnectionIntent` | signed integer constructed from 32 bits | `<intent>` | `a13`; enum UNKNOWN | `0x140E16BE3`, key `0x140E16BF7` |
| `GameVersion` | string | `<game-version>` | Lazy-initialized global via `sub_140F48890`; value not independently read here | `0x140E16C4A`, key `0x140E16C5E` |
| `DeviceModel` | string | `<device-model>` | Provider vtable `+2752` on available-provider branch; fallback source `String` unresolved | `0x140E16CAA`, key `0x140E16CE7` |
| `DeviceOS` | signed integer constructed from 32 bits | `<device-os>` | Provider vtable `+160`; fallback bit pattern `FFFFFFFF` becomes `-1` | `0x140E16D11`, `0x140E16D45`, key `0x140E16D59` |
| `DefaultInputMode` | signed integer constructed from 32 bits | `<input-mode>` | Provider vtable `+2184`; fallback zero | `0x140E16D7C`, key `0x140E16DC1` |
| `CurrentInputMode` | signed integer constructed from 32 bits | `<input-mode>` | `a9`; literal bytes at `0x1508E43B5` | `0x140E16DEA`, key `0x140E16DFE` |
| `GuiScale` | signed integer constructed from 32 bits | `<scale>` | `a10` | `0x140E16E27`, key `0x140E16E3B` |
| `LanguageCode` | string | `<language-code>` | `a11`; accepted grammar unresolved | `0x140E16E7A` |
| `PlatformUserId` | string | `<platform-user-id>` | Included only when string length at `a19+16` is nonzero | `0x140E16E9A`, key `0x140E16EBF` |
| `ThirdPartyName` | string | `<display-name>` | `a20` | `0x140E16F02` |
| `PlatformOnlineId` | string | `<online-id>` | `a21`; literal `0x15090B57C` | `0x140E16F41` |
| `PlatformOfflineId` | string | `<offline-id>` | `a22`; literal `0x15090B58D` | `0x140E16F80` |
| `PlatformType` | signed integer constructed from 32 bits | `<platform-type>` | Provider vtable `+1760`; fallback zero | `0x140E16FAA`, key `0x140E16FEF` |
| `DeviceId` | string | `<device-id>` | `a8`; generation and format UNKNOWN | `0x140E1702E` |
| `PartyId` | string | `<party-id>` | Included when byte `a23+40 == 1` | `0x140E17052`, key `0x140E17072` |
| `IsPartyLeader` | boolean | `false` | Same party condition; byte `a23+32` | `0x140E17096`, key `0x140E170AA` |
| `CompatibleWithClientSideChunkGen` | boolean | `false` | `a24`; literal at `0x1508848F0` | constructor `0x140E170D9`, key `0x140E170ED`; [literal bytes](../Evidence/core-function-bytes.md) |
| `Nonce` | string | `<nonce>` | Included when byte `a26+32 == 1` | `0x140E1712C`, key `0x140E17149` |

The provider condition is `*a2 != 0 && *(byte *)*a2 == 1`. Default values above apply to that branch only. Calls `sub_1451E5750` at `0x140E1711B` and `sub_1463182B0` at `0x140E1717A` still need tracing; the latter's output is conditionally moved into request construction. Their roles in additional claims and signing must not be filled in from familiar Bedrock schemas. Literal evidence for the three platform/input names is in [packet-name-fragments.md](../Evidence/packet-name-fragments.md).

## JavaScript examples

Illustrative Node.js envelope construction for the confirmed inner writer. Inputs are already serialized bytes; unknown signing, JSON ordering and token contents remain caller-supplied. This does not include the outer packet header, transport framing or encryption.

```js
function buildConnectionRequest(authJsonBytes, conditionalPayloadBytes) {
  const auth = Buffer.from(authJsonBytes);
  const payload = Buffer.from(conditionalPayloadBytes);
  const length = bytes => {
    if (bytes.length > 0x7fffffff) throw new RangeError("reader rejects negative lengths");
    const prefix = Buffer.alloc(4);
    prefix.writeUInt32LE(bytes.length);
    return prefix;
  };
  return Buffer.concat([length(auth), auth, length(payload), payload]);
}
// authJsonBytes: serialized {Token: <token>, AuthenticationType: <integer>}.
// conditionalPayloadBytes: verified assembled token bytes, or Buffer.alloc(0)
// for the builder's absent-state branch. Empty is not a valid-login guarantee.
```

Illustrative construction of a confirmed JSON subset:

```js
function buildIdentitySubset(input) {
  // This Number example supports only safe integers; the native field is int64.
  if (!Number.isSafeInteger(input.clientRandomId)) throw new RangeError("int64 needs lossless JSON handling");
  const claims = {
    SelfSignedId: input.selfSignedId,
    ServerAddress: input.serverAddress,
    ClientRandomId: input.clientRandomId,
    DeviceId: input.deviceId,
    CurrentInputMode: input.currentInputMode,
    PlatformOnlineId: input.platformOnlineId,
    PlatformOfflineId: input.platformOfflineId,
  };
  if (input.platformUserId.length !== 0) claims.PlatformUserId = input.platformUserId;
  return claims;
}
// All input values are placeholders from a caller. Merge only verified claims.
```

## Validation and remaining paths

CONFIRMED: `sub_140E09690` validates constructed requests, including skin, cape and animation triples and persona data. See [SkinData](SkinData.md) for precise observed image constraints. The name `SkinID` in external descriptions does not change this binary's literal `SkinId`.

The earlier candidate-only description of `sub_145224640` is superseded by [the traced reader-wrapper caller](../Serialization/PacketHeader.md): packet slot `+0x48` reaches it from `sub_142B6C910`, then packet slot `+0x80` reaches `sub_145225120`. It checks consumption following payload reading, rather than being merely an unconnected post-read candidate. Its recovered prototype omits live `r9` conversion context.

UNKNOWN: complete token parsing/cryptographic validation in `sub_146316450`; signing in the outgoing builder's callees; authentication-type enum meanings; caller-provided identity provenance; concrete outer output stream implementations; all alternate-mode schemas; runtime handler registration and full server policy; client and server state transitions. [Delivery.md](Delivery.md) records the confirmed outgoing-context provenance, unconnected candidates and compatible server Login continuation. The next useful traces include `sub_147647C10`, callback table `0x1505A6520`, token callees and concrete outer writers.
