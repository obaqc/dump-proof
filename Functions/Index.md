# Function evidence index

Database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, session `ab1c78d6`. VA is the database address; every RVA below is provisional `VA - 0x140000000`. The whole-image metadata survey timed out, so the base and input executable hash remain independently unconfirmed. This index covers selected traced routines, not all functions in the binary.

CONFIRMED denotes the observed operation and cited code. C/C++ prototypes below are IDA recoveries, not verified original declarations. Windows x64 register/stack argument passing applies; IDA renders many routines as `__fastcall`. An inferred `__int64` may represent a pointer, result object or destructor residue. Parameter-role interpretations are stated separately. Diagnostic source signatures, machine bytes, wildcard masks and pseudocode are distinct artifacts.

## Login, JSON and stream functions

| Function VA | Provisional RVA | Observed role and parameters | Return interpretation / evidence |
| --- | --- | --- | --- |
| `sub_145224D60` / `0x145224D60` | `0x5224D60` | Login registry metadata; context argument | Reflection registration, not wire output; [packet page](../Packets/login.md) |
| `sub_145226880` / `0x145226880` | `0x5226880` | Reflection descriptions for version and request | Source types/return semantics UNKNOWN; [pseudocode](../Evidence/function-145226880.md) |
| `sub_1452244C0` / `0x1452244C0` | `0x52244C0` | `a1` packet, `a2` output interface; `a3` alternate conversion context; `a4` mode/override bits | Cleanup result not a proven success boolean; [pseudocode](../Evidence/login-function-1452244c0.md) |
| `sub_145225120` / `0x145225120` | `0x5225120` | `a1` packet, `a2` result storage, `a3` stream, `a4` alternate-path context | Returns result-storage address in pseudocode; [pseudocode](../Evidence/login-function-145225120.md), [assembly](../Evidence/login-read-assembly.md) |
| `sub_140E014E0` / `0x140E014E0` | `0xE014E0` | `a1` output parse object; `a2` input string storage | Returns output object address; two native-length strings; [pseudocode](../Evidence/function-140e014e0.md), [assembly](../Evidence/assembly-140e014e0.md) |
| `sub_140E01A50` / `0x140E01A50` | `0xE01A50` | `a1` request; `a2` output string | Returns output string address; [pseudocode](../Evidence/function-140e01a50.md), [assembly](../Evidence/full-assembly-140e01a50.md) |
| `sub_140E01850` / `0x140E01850` | `0xE01850` | `a1` byte span; `a2` JSON output | Parser status in low byte; nesting scan before JSON parse; [pseudocode](../Evidence/function-140e01850.md), [assembly](../Evidence/assembly-140e01850.md) |
| `sub_140E07AC0` / `0x140E07AC0` | `0xE07AC0` | `a1` destination JSON; `a2` skin input-pointer bundle | Final cleanup result, not established success status; [pseudocode](../Evidence/skin-json.md), [assembly](../Evidence/full-assembly-140e07ac0.md) |
| `sub_140E09690` / `0x140E09690` | `0xE09690` | `a1` request | Validation predicate used in low byte; [pseudocode](../Evidence/function-140e09690.md), [assembly](../Evidence/full-assembly-140e09690.md) |
| `sub_140E16830` / `0x140E16830` | `0xE16830` | 26 recovered arguments; JSON identity/device/skin construction, then request construction | Returns `a1`; [complete prototype/pseudocode](../Evidence/function-140e16830.md), [assembly](../Evidence/full-assembly-140e16830.md), [parameter-to-field table](../Login/Login.md) |
| `sub_141033C60` / `0x141033C60` | `0x1033C60` | `a1` writer; `a2` native `int`; invokes writer slot `+72` with 4 bytes | IDA infers cookie-check residue; no meaningful source return established; [pseudocode](../Evidence/function-141033c60.md), [assembly](../Evidence/full-assembly-141033c60.md) |
| `sub_140E495E0` / `0x140E495E0` | `0xE495E0` | Writer, source bytes, byte count | Result of append/growth helper; [pseudocode](../Evidence/function-140e495e0.md), [assembly](../Evidence/full-assembly-140e495e0.md) |
| `sub_141034980` / `0x141034980` | `0x1034980` | Reader, result storage; four native bytes | Returns result storage; [pseudocode](../Evidence/function-141034980.md), [assembly](../Evidence/full-assembly-141034980.md) |
| `sub_141034F60` / `0x141034F60` | `0x1034F60` | Reader, result storage; signed native-length string | Returns result storage; [pseudocode](../Evidence/function-141034f60.md), [assembly](../Evidence/full-assembly-141034f60.md) |
| `sub_140E49430` / `0x140E49430` | `0xE49430` | Reader, result storage, destination, count; remaining-byte check then copy | Returns result storage; [pseudocode](../Evidence/function-140e49430.md), [assembly](../Evidence/full-assembly-140e49430.md) |
| `sub_141110730` / `0x141110730` | `0x1110730` | Reader, result storage; big-endian 32-bit value | Returns result storage; [pseudocode](../Evidence/function-141110730.md), [assembly](../Evidence/assembly-141110730.md) |
| `sub_141112350` / `0x141112350` | `0x1112350` | Reader, result storage; unsigned VarInt | Structured read result, not raw return integer; [pseudocode](../Evidence/function-141112350.md), [assembly](../Evidence/assembly-141112350.md) |
| `sub_141113010` / `0x141113010` | `0x1113010` | Reader, result storage, destination string, maximum length | Structured read result; [pseudocode](../Evidence/function-141113010.md) |
| `sub_141DC6360` / `0x141DC6360` | `0x1DC6360` | Output string, input bytes, count, padding flag | Returns output string; [encoder](../Evidence/skin-byte-encoder.md), [alphabet initializer](../Evidence/function-141dcafe0.md) |
| `sub_143564FF0` / `0x143564FF0` | `0x3564FF0` | Image JSON, width JSON, height JSON, allow-empty low byte | Low-byte predicate; [pseudocode](../Evidence/function-143564ff0.md), [assembly](../Evidence/assembly-143564ff0.md) |

Recovered prototypes, copied from the linked captures:

```cpp
__int64 __fastcall sub_1452244C0(__int64 a1, __int64 a2, __int64 a3, __int64 a4);
__int64 __fastcall sub_145225120(__int64 a1, __int64 a2, __int64 a3, __int64 a4);
__int64 __fastcall sub_140E014E0(__int64 a1, _QWORD *a2);
__int64 __fastcall sub_140E01A50(__int64 a1, __int64 a2);
__int64 __fastcall sub_140E01850(_QWORD *a1, __int64 a2);
__int64 __fastcall sub_140E07AC0(__int64 a1, _QWORD *a2);
__int64 __fastcall sub_140E09690(__int64 a1);
unsigned __int64 __fastcall sub_141033C60(__int64 a1, int a2);
void *__fastcall sub_140E495E0(__int64 a1, const void *a2, size_t Size);
__int64 __fastcall sub_141034980(__int64 a1, __int64 a2);
__int64 __fastcall sub_141034F60(__int64 a1, __int64 a2);
__int64 __fastcall sub_140E49430(_QWORD *a1, __int64 a2, void *a3, size_t a4);
__int64 __fastcall sub_141110730(__int64 a1, __int64 a2);
__int64 __fastcall sub_141112350(__int64 a1, __int64 a2);
__int64 __fastcall sub_141113010(_QWORD *a1, __int64 a2, _QWORD *a3, unsigned __int64 a4);
_QWORD *__fastcall sub_141DC6360(_QWORD *a1, char *a2, __int64 a3, char a4);
__int64 __fastcall sub_143564FF0(__int64 a1, unsigned __int64 a2, __int64 a3, unsigned int a4);
```

`sub_140E17BF0` is deliberately excluded from this prototype block: IDA currently renders a one-argument prototype, while caller `sub_145225120` supplies request bytes as another argument at `0x1452253BB`. [Wrapper capture](../Evidence/function-140e17bf0.md). This discrepancy is recorded rather than repaired with an invented declaration.

## Additional Login factory and adapter evidence

Additional CONFIRMED Login relationships: `sub_142B71770` (VA `0x142B71770`, provisional RVA `0x2B71770`) has recovered prototype `_QWORD *__fastcall sub_142B71770(_QWORD *a1)` and returns output pointer-pair storage after allocating/initializing a Login packet wrapper. [Pseudocode](../Evidence/function-142b71770.md), [assembly](../Evidence/full-assembly-142b71770.md). `sub_143EE2E40` (VA `0x143EE2E40`, provisional RVA `0x3EE2E40`) has recovered prototype `__int64 __fastcall sub_143EE2E40(__int64 a1, __int64 a2, __int64 a3)`; `a1` is a caller context, other source types and meaningful return remain UNKNOWN. It builds request JSON and a version-2259 Login packet, then invokes an interface at context `+128`. [Pseudocode](../Evidence/function-143ee2e40.md), [assembly](../Evidence/full-assembly-143ee2e40.md), [table-base xrefs](../Evidence/login-table-base-xrefs.md).

`sub_141EDF2E0` (VA `0x141EDF2E0`, provisional RVA `0x1EDF2E0`) is a five-instruction adapter: load object's vtable slot `+40`, clear `r9d`, tail-call through the guard. Its recovered no-argument prototype is incomplete and is not promoted. [Assembly](../Evidence/assembly-141edf2e0.md). [Xrefs](../Evidence/login-table-base-xrefs.md) contain only the first 10 of 246 incoming references; no absence inference is valid from this bounded result. These are serialization relationships. The separate [Login dispatch trace](../Serialization/PacketHeader.md) establishes its adapter/handler slot; runtime handler registration remains UNKNOWN.

## JSON value constructors

CONFIRMED operations in the linked small functions. For each constructor `a1` is destination storage; `a2` supplies the value, with pointer interpretation caveats for string storage. These local value tags are not wire tags.

| VA / provisional RVA | Recovered prototype | Value / capture |
| --- | --- | --- |
| `0x1400014A0` / `0x14A0` | `__int64 __fastcall sub_1400014A0(__int64 a1, unsigned int a2)` | [unsigned number](../Evidence/json-unsigned-constructor.md) |
| `0x1400014B0` / `0x14B0` | `__int64 __fastcall sub_1400014B0(__int64 a1, int a2)` | [signed 32-bit input](../Evidence/function-1400014b0.md) |
| `0x1400014C0` / `0x14C0` | `__int64 __fastcall sub_1400014C0(__int64 a1, __int64 a2)` | [signed 64-bit input](../Evidence/function-1400014c0.md) |
| `0x1400014E0` / `0x14E0` | `__int64 __fastcall sub_1400014E0(__int64 a1, double a2)` | [double input](../Evidence/function-1400014e0.md) |
| `0x140001560` / `0x1560` | `__int64 __fastcall sub_140001560(__int64 a1, const char *a2)` | [string copy](../Evidence/json-string-constructor.md); `a2` is string-like object storage in these callers, not necessarily a C string |
| `0x1400015F0` / `0x15F0` | `_BYTE *__fastcall sub_1400015F0(_BYTE *a1, char a2)` | [boolean input](../Evidence/function-1400015f0.md) |

## NetherNet and registry functions

| Function VA / provisional RVA | Recovered prototype / observed role | Evidence |
| --- | --- | --- |
| `sub_142319A80`, `0x142319A80` / `0x2319A80` | `__int64 __fastcall sub_142319A80(__int64 a1, size_t *a2, size_t *a3)`; destination and two string-like inputs, returns destination | [Pseudocode](../Evidence/function-142319a80.md), [assembly](../Evidence/assembly-142319a80.md) |
| `sub_142319CF0`, `0x142319CF0` / `0x2319CF0` | `__int64 __fastcall sub_142319CF0(__int64 a1, _QWORD *a2, _QWORD *a3)`; destination and two string-like inputs, returns destination | [Pseudocode](../Evidence/function-142319cf0.md), [assembly](../Evidence/full-assembly-142319cf0.md) |
| `sub_1422FBFF0`, `0x1422FBFF0` / `0x22FBFF0` | `_QWORD *__fastcall sub_1422FBFF0(__int64 a1, _QWORD *a2, __int128 *a3, __int64 *a4, _QWORD *Src)`; component, output async storage, two identity-like inputs, source string; source-level mappings INFERRED from diagnostic text | [Pseudocode](../Evidence/function-1422fbff0.md), [caller/xref evidence](../Evidence/nethernet-wrapper-callers.md); exact diagnostic quoted in [Connection.md](../NetherNet/Connection.md) |
| `sub_142371820`, `0x142371820` / `0x2371820` | `__int64 __fastcall sub_142371820(__int64 a1, __int64 a2, __int64 a3)`; context, optional-string result, message source; returns `a2` | [Pseudocode](../Evidence/function-142371820.md), [assembly](../Evidence/full-assembly-142371820.md) |
| `sub_144351570`, `0x144351570` / `0x4351570` | `__int64 __fastcall sub_144351570(__int64 a1)`; Disconnect registry context | [Pseudocode](../Evidence/function-144351570.md), [assembly](../Evidence/assembly-144351570.md) |
| `sub_146064170`, `0x146064170` / `0x6064170` | `__int64 __fastcall sub_146064170(__int64 a1)`; SubClientLogin registry context | [Pseudocode](../Evidence/function-146064170.md), [assembly](../Evidence/assembly-146064170.md) |
| `sub_146C7D370`, `0x146C7D370` / `0x6C7D370` | `__int64 __fastcall sub_146C7D370(__int64 a1)`; RequestNetworkSettings registry context | [Pseudocode](../Evidence/function-146c7d370.md), [assembly](../Evidence/assembly-146c7d370.md) |
| `sub_146F0D860`, `0x146F0D860` / `0x6F0D860` | `__int64 __fastcall sub_146F0D860(__int64 a1)`; ClientCameraAimAssist registry context | [Pseudocode](../Evidence/function-146f0d860.md), [assembly](../Evidence/assembly-146f0d860.md) |
| `sub_14A0B8E40`, `0x14A0B8E40` / `0xA0B8E40` | `__int64 __fastcall sub_14A0B8E40(__int64 a1)`; VirtualContainerOpen registry; meaningful return UNKNOWN | [Complete assembly](../Evidence/full-assembly-14a0b8e40.md); decompiler body truncated |

For incoming code and pointer references, consult [Login/skin/signaling xrefs](../Evidence/login-pass-xrefs.md), [original Login xrefs](../Evidence/login-xrefs.md), [skin xrefs](../Evidence/skin-xrefs.md), [packet-name xrefs](../Evidence/packet-name-fragments.md) and [VirtualContainerOpen xrefs](../Evidence/virtual-container-name-xrefs.md). Data references are not proof of a runtime call. Generic conversion and descriptor callbacks remain partially understood and must not be labeled packet handlers.

## NetherNet internal transport and LAN continuation

The current [survey](../Evidence/nethernet-resumed-survey.md) reports base `0x140000000`. Earlier handles `ab1c78d6` and resumed `5a58d8ce` refer to the same GUI database; executable hashes remain unavailable. Roles below describe the addressed operations, not recovered original names or complete public prototypes. [Internal bases and tables](../NetherNet/Internals.md).

| Function VA / RVA | Observed role and key inputs | Evidence / return boundary |
| --- | --- | --- |
| `0x1423720E0` / `0x23720E0` | Provider, async output, message, preceding send result; register key/deadline/continuations | [Pseudocode](../Evidence/nethernet-expanded-function-1423720e0.md); 986 complete instructions |
| `0x142371EA0` / `0x2371EA0` | Build error 104 with serialization-failure text | [Pseudocode](../Evidence/nethernet-expanded-function-142371ea0.md); 131 instructions |
| `0x142974550` / `0x2974550` | Construct network object and secondary interfaces | [Pseudocode](../Evidence/nethernet-expanded-function-142974550.md); 1,944 instructions |
| `0x1429770F0` / `0x29770F0` | Secondary network, identity, connection, string, selector; split/enqueue | [Pseudocode](../Evidence/nethernet-expanded-function-1429770f0.md); local acceptance, not delivery ACK |
| `0x142977420` / `0x2977420` | Secondary network and peer/session selection; peek receive size | [Pseudocode](../Evidence/nethernet-expanded-function-142977420.md); nonblocking lock path |
| `0x142977630` / `0x2977630` | Same selection, output buffer/count; consume/compact receive front | [Pseudocode](../Evidence/nethernet-expanded-function-142977630.md); partial reads possible |
| `0x142977A30` / `0x2977A30` | Construct session/connection implementation and callbacks | [Pseudocode](../Evidence/nethernet-expanded-function-142977a30.md); full assembly not audited here |
| `0x142982800` / `0x2982800` | Session and numeric ICE state; notification/capacity update | [Pseudocode](../Evidence/nethernet-expanded-function-142982800.md); 316 instructions |
| `0x1429845A0` / `0x29845A0` | Session and incoming channel; compare reliable label/install adapter | [Pseudocode](../Evidence/nethernet-expanded-function-1429845a0.md); 110 instructions |
| `0x14298A060` / `0x298A060` | Construct multiplexer | [Pseudocode](../Evidence/nethernet-expanded-function-14298a060.md); 143 instructions |
| `0x14298A2E0` / `0x298A2E0` | Construct adapter and observer | [Pseudocode](../Evidence/nethernet-expanded-function-14298a2e0.md); 142 instructions |
| `0x14298A870` / `0x298A870` | Multiplexer, countdown, payload/count, selector | [Pseudocode](../Evidence/nethernet-expanded-function-14298a870.md); allocates one-byte prefix |
| `0x14298AF20` / `0x298AF20` | Drain adapter send ring when channel/capacity allow | [Pseudocode](../Evidence/nethernet-expanded-function-14298af20.md); 313 instructions |
| `0x1429AD2F0` / `0x29AD2F0` | Ordered receive callback; reassemble countdown fragments | [Pseudocode](../Evidence/nethernet-expanded-function-1429ad2f0.md); 220 instructions |
| `0x1429AD6A0` / `0x29AD6A0` | Unordered receive callback; strip prefix/copy to queue | [Pseudocode](../Evidence/nethernet-expanded-function-1429ad6a0.md); 189 instructions |
| `0x142964CD0` / `0x2964CD0` | Local SDP + identity-provider callbacks | [Pseudocode](../Evidence/nethernet-expanded-function-142964cd0.md); optional four-string result |
| `0x142965480` / `0x2965480` | SDP fingerprint representation → JSON string | [Pseudocode](../Evidence/nethernet-expanded-function-142965480.md); concrete JSON keys |
| `0x142965E70` / `0x2965E70` | Remote SDP identity parse/type checks | [Pseudocode](../Evidence/nethernet-expanded-function-142965e70.md); 1,276 instructions, not trust verification |
| `0x14296CC60` / `0x296CC60` | LAN socket setup/replace and receive callback registration | [Pseudocode](../Evidence/nethernet-resumed-function-14296cc60.md); 247 instructions |
| `0x1429A6370` / `0x29A6370` | Callback context, receive span/address; LAN kinds 0–4 | [Pseudocode](../Evidence/nethernet-expanded-function-1429a6370.md); 1,503 resumed instructions |
| `0x142963FC0` / `0x2963FC0` | Output string, two numeric identities, payload string; kind 2 | [Pseudocode](../Evidence/nethernet-resumed-function-142963fc0.md); 140 instructions |
| `0x1429641A0` / `0x29641A0` | Output header, two numeric identities, instance, sequence | [Pseudocode](../Evidence/nethernet-resumed-function-1429641a0.md); 25 instructions, length 44 / kind 4 |
| `0x142970920` / `0x2970920` | LAN signaling interface/send inputs; optional reliable wrapper/pending state | [Pseudocode](../Evidence/nethernet-resumed-function-142970920.md); 1,739 instructions |
| `0x1429A80B0` / `0x29A80B0` | Captured LAN state; retry/expire pending messages | [Pseudocode](../Evidence/nethernet-resumed-function-1429a80b0.md); 886 instructions |
| `0x142967CE0` / `0x2967CE0` | Socket wrapper, result storage, eight-byte application configuration input | [Pseudocode](../Evidence/nethernet-resumed-function-142967ce0.md); 200 instructions; derive/store crypto context |
| `0x142968060` / `0x2968060` | Crypto context, result storage, plaintext span | [Pseudocode](../Evidence/nethernet-resumed-function-142968060.md); 142 instructions; HMAC prefix/encrypt |
| `0x1429683B0` / `0x29683B0` | Crypto context, result storage, encoded span | [Pseudocode](../Evidence/nethernet-resumed-function-1429683b0.md); 140 instructions; decrypt/verify HMAC |

The [capture report](../Evidence/nethernet-expansion-checks.md) enumerates every complete assembly page and incomplete navigation body. Recovered `sub_14296F1C0` parameter widths and some crypto wrappers contain decompiler integer/pointer truncations; use assembly registers, not those spellings, for a callable ABI. No new globally stable code signature is claimed by this expansion.

## Bytes, masks and limits

[BytePatterns.md](BytePatterns.md) records 21 exact 32-byte entries and an explicit mask. The 244 packet pages separately retain exact registrar entry bytes. [IDA-generated Login patterns](../Evidence/login-patterns.md) contain wildcard patterns, whose uniqueness and extraction status must be read from the individual tool results. None is a signature for network bytes, and none is asserted stable across builds. No IDB symbols or types were changed.

## Header, dispatch and context follow-up

CONFIRMED observed operations; role boundaries and cross-references are in [PacketHeader.md](../Serialization/PacketHeader.md) and [Delivery.md](../Login/Delivery.md). These recoveries retain IDA integer/pointer spellings and do not establish original class declarations or meaningful cleanup return values.

| Function VA / provisional RVA | Parameters and observed operation | Evidence |
| --- | --- | --- |
| `sub_142B65520`, `0x142B65520` / `0x2B65520` | `a1` packet/control output pair, `a2` integer selector; case 1 constructs Login; returns `a1` | [Pseudocode](../Evidence/delivery-function-142b65520.md), [bounded branch assembly/xrefs](../Evidence/packet-factory-branches-and-xrefs.md) |
| `sub_142B6C910`, `0x142B6C910` / `0x2B6C910` | Network/context pointer and input bundle; header parsing, factory, read-wrapper and conditional dispatch | [Complete assembly](../Evidence/delivery-assembly-142b6c910.md); pseudocode truncated; source return semantics UNKNOWN |
| `sub_14110F1F0`, `0x14110F1F0` / `0x110F1F0` | Input, result storage, destination, byte count; bounds-checked copy/cursor advance; returns result storage | [Pseudocode and assembly](../Evidence/packet-header-input-primitive.md) |
| `sub_142B96330`, `0x142B96330` / `0x2B96330` | Dispatch object, connection-like input, handler interface, packet/control pair; retains pair and invokes handler `+0x838`; return is cookie residue | [Pseudocode and assembly](../Evidence/login-dispatch-adapter.md), [xrefs](../Evidence/packet-dispatch-bytes-and-xrefs.md) |
| `sub_147646520`, `0x147646520` / `0x7646520` | Secondary interface, connection-like input, packet/control pair; adjusts interface `-0x10`, reads request and conditionally calls continuation | [Pseudocode/xrefs](../Evidence/login-server-handler-candidate.md), [complete assembly](../Evidence/login-server-assembly-147646520.md) |
| `sub_147647FB0`, `0x147647FB0` / `0x7647FB0` | Primary server object, connection-like input, packet/control pair, authentication-like input, optional input; retains/copies state into callback machinery | [Pseudocode/callers](../Evidence/login-server-validated-continuation.md), [complete assembly](../Evidence/login-server-assembly-147647fb0.md); diagnostic source signature in Delivery.md |
| `sub_143EE01A0`, `0x143EE01A0` / `0x3EE01A0` | Context destination and input bundle; base initialization then vtable installation | [Pseudocode](../Evidence/delivery-function-143ee01a0.md), [assembly](../Evidence/delivery-assembly-143ee01a0.md) |
| `sub_1479C1AF0`, `0x1479C1AF0` / `0x79C1AF0` | Context destination and input bundle; copies input `+0x20` to context `+0x80` | [Pseudocode](../Evidence/delivery-function-1479c1af0.md), [assembly](../Evidence/delivery-assembly-1479c1af0.md) |
| `sub_141285B90`, `0x141285B90` / `0x1285B90` | Recovered three arguments; third supplies provider pointer at `+0`; slot `+0x840` supplies constructor input `+0x20` | [Truncated pseudocode](../Evidence/delivery-function-141285b90.md), [complete assembly](../Evidence/delivery-assembly-141285b90.md) |
| `sub_1479720D0`, `0x1479720D0` / `0x79720D0` | Identified provider object; returns member `+0x200`; traced setup installs sender table `0x1503BBC40`; later replacements UNKNOWN | [Pseudocode](../Evidence/delivery-function-1479720d0-checked.md), [assembly](../Evidence/delivery-assembly-1479720d0.md), [provider identity](../Login/Provider.md), [sender construction](../Login/Sender.md) |

```cpp
_QWORD *__fastcall sub_142B65520(_QWORD *a1, int a2);
int __fastcall sub_142B6C910(__int64 *a1, __m128i *a2);
__int64 __fastcall sub_14110F1F0(__int64 a1, __int64 a2, void *a3, size_t a4);
unsigned __int64 __fastcall sub_142B96330(__int64 a1, __int64 a2, __int64 a3, __int64 *a4);
__int64 __fastcall sub_147646520(__int64 a1, const void *a2, _QWORD *a3);
__int64 __fastcall sub_147647FB0(__int64 a1, const void *a2, __int64 a3, __int64 a4, __int64 a5);
_QWORD *__fastcall sub_143EE01A0(__int64 a1, __int64 a2);
unsigned __int64 __fastcall sub_1479C1AF0(unsigned __int64 a1, __int64 a2);
__int64 *__fastcall sub_141285B90(__int64 *a1, __int64 a2, _QWORD *a3);
__int64 __fastcall sub_1479720D0(__int64 a1);
```

`sub_145224640` is excluded from the prototype block: its recovered three-argument declaration omits live `r9` forwarded to reader `sub_145225120`. [Assembly](../Evidence/packet-header-reader-wrapper-assembly.md). Earlier candidate-only descriptions are superseded by the traced caller and slot resolution. Handler table `0x1505A5A80` is installed at a secondary base; treating its slot `+0x838` as relative to the primary table would select the wrong target.

## RequestNetworkSettings follow-up

Observed roles below are CONFIRMED; server semantic role is INFERRED and runtime handler registration remains UNKNOWN. [Complete slot, payload, caller and server analysis](../Serialization/RequestNetworkSettings.md). Windows x64 ABI; prototypes retain recovered spellings without supplying original source types.

| Function VA / provisional RVA | Parameters / observed role | Return and evidence |
| --- | --- | --- |
| `sub_142B7CEC0`, `0x142B7CEC0` / `0x2B7CEC0` | Output packet/control pair; case-193 factory; allocation `0x48`, returned packet at allocation `+0x10` | Returns output storage; [pseudocode, complete 53-instruction assembly, xrefs](../Evidence/settings-identity-factory.md) |
| `sub_146C7CB90`, `0x146C7CB90` / `0x6C7CB90` | Unused object input, name-result storage; literal pointer and length 28 | Returns result storage; [pseudocode, assembly and xrefs](../Evidence/settings-identity-factory.md) |
| `sub_146C7CB80`, `0x146C7CB80` / `0x6C7CB80` | Numeric selector getter; no argument consumed | Returns 193; [pseudocode](../Evidence/settings-payload-pseudocode.md), [two-instruction assembly](../Evidence/settings-final-slot-checks.md) |
| `sub_146C7CBB0`, `0x146C7CBB0` / `0x6C7CBB0` | Packet, output interface, conversion context, mode/override bits; ordinary branch loads packet `+0x30` and calls output `+0x40` | Return follows selected callee, not established success flag; [pseudocode](../Evidence/settings-payload-pseudocode.md), [complete assembly](../Evidence/settings-writerentry-assembly-0.md) |
| `sub_146C7D720`, `0x146C7D720` / `0x6C7D720` | Packet, result storage, input stream, alternate conversion context; BE32 read and version-dependent cursor adjustment | Returns result storage; [pseudocode](../Evidence/settings-payload-pseudocode.md), [assembly page 0](../Evidence/settings-reader-assembly-0.md), [page 300](../Evidence/settings-assembly-followup.md), [page 600](../Evidence/settings-output-caller-and-tails.md) |
| `sub_143EE1170`, `0x143EE1170` / `0x3EE1170` | Context, connection-like input; local version-2259 packet and virtual handoff | Return from unresolved receiver; [pseudocode, complete assembly](../Evidence/settings-outgoing-and-server.md) |
| `sub_147653380`, `0x147653380` / `0x7653380` | Secondary server interface, connection-like input, packet pointer; signed version comparison, response construction and continuation | Mixed branch/callee residues; no success predicate established; [pseudocode/xrefs](../Evidence/settings-outgoing-and-server.md), [first 300 instructions](../Evidence/settings-assembly-followup.md), [final 24](../Evidence/settings-output-caller-and-tails.md) |
| `sub_141110A20`, `0x141110A20` / `0x1110A20` | Concrete stream, unsigned 32-bit bits; byte-swap and four-byte append | Cookie residue; actual RequestNetworkSettings output-object association UNKNOWN; [pseudocode, complete 45-instruction assembly/xrefs](../Evidence/settings-outgoing-and-server.md) |

```cpp
_QWORD *__fastcall sub_142B7CEC0(_QWORD *a1);
_QWORD *__fastcall sub_146C7CB90(__int64 a1, _QWORD *a2);
__int64 sub_146C7CB80();
__int64 __fastcall sub_146C7CBB0(__int64 a1, __int64 a2, __int64 a3, __int64 a4);
__int64 __fastcall sub_146C7D720(_DWORD *a1, __int64 a2, __int64 a3, __int64 a4);
__int64 __fastcall sub_143EE1170(__int64 a1, __int64 a2);
__int64 __fastcall sub_147653380(__int64 a1, __int64 a2, __int64 a3);
unsigned __int64 __fastcall sub_141110A20(_QWORD *a1, unsigned int a2);
```

`sub_146C7CC50` (VA `0x146C7CC50`, RVA `0x6C7CC50`) is the read wrapper, but its recovered three-argument prototype omits live `r9`. `sub_142B97A40` (VA `0x142B97A40`, RVA `0x2B97A40`) has a recovered empty argument list despite forwarding selected handler, connection-like input and packet pointer to slot `+0x208`. Neither incomplete prototype is promoted; [wrapper assembly](../Evidence/settings-wrapper-assembly-0.md), [six-instruction dispatch assembly](../Evidence/settings-dispatch-assembly-0.md). Two packet-specific exact code patterns are retained on [the packet page](../Packets/unresolved_id_193.md); the central 21-pattern inventory is unchanged.

## Provider callable and outgoing context identity

CONFIRMED [provider identity trace](../Login/Provider.md): creator `sub_1411C0E80` (VA `0x1411C0E80`, RVA `0x11C0E80`) installs callable table `0x1503232C0` at input `+0x118` and constructs `sub_14793EDC0`'s primary provider. The constructor transfers the callable into object `+0x140`; invocation passes that same provider in the argument bundle consumed by `sub_141285B90`. [Installation/transfer assembly and untruncated provider-constructor pseudocode](../Evidence/provider-callable-identity-assembly.md). The creator's recovered prototype is `_QWORD *__fastcall sub_1411C0E80(_QWORD *a1, _QWORD *a2, char a3, int a4)`; first argument is creator context, second is output pair; source semantics of other inputs remain UNKNOWN. [Creator pseudocode](../Evidence/delivery-function-1411c0e80.md).

| Function VA / provisional RVA | Inputs, output and observed role | Evidence |
| --- | --- | --- |
| `sub_147952F40`, `0x147952F40` / `0x7952F40` | Provider, 32-bit integer, pointer-like input; constructs bundle whose first word is provider; invokes provider `+0x140` callable entry `+0x10`; forwards result to `sub_141E33910`; cleanup-dependent return | [Pseudocode, complete 195-instruction assembly and callers](../Evidence/provider-callable-invocation-147952f40.md) |
| `sub_1408AC860`, `0x1408AC860` / `0x8AC860` | Source/destination wrappers; copies captured pointer at `+8`, returns copied bits | [Pseudocode and three-instruction assembly](../Evidence/provider-callable-move-and-xrefs.md) |
| `sub_141285B30`, `0x141285B30` / `0x1285B30` | Wrapper; cleans up capture through `sub_1411C30B0` then allocator; return is cleanup residue | [Pseudocode and complete 24-instruction assembly](../Evidence/provider-callable-move-and-xrefs.md) |
| `sub_147979D30`, `0x147979D30` / `0x7979D30` | Captured-provider wrapper and string-like input; conditionally calls `sub_147952F40`; observed numeric returns, original enum UNKNOWN | [Pseudocode, complete 198-instruction assembly and xrefs](../Evidence/provider-context-creation-caller.md) |

```cpp
__int64 __fastcall sub_147952F40(_QWORD *a1, int a2, __int64 a3);
__int64 __fastcall sub_1408AC860(__int64 a1, __int64 a2);
__int64 __fastcall sub_141285B30(__int64 a1);
__int64 __fastcall sub_147979D30(__int64 a1, __int128 *a2);
```

The large allocation function's pseudocode remains truncated. Its third-argument flow and getter invocation are established against complete assembly, not invented source types. One additional exact 32-byte AMD64 entry/mask is kept on [Provider.md](../Login/Provider.md), separate from the central 21 patterns. No new wire encoding is inferred from this provider trace.

## Concrete outgoing sender follow-up

CONFIRMED for the traced creator/setup path. [Sender.md](../Login/Sender.md) records installation, base adjustments, recovered prototypes, one exact AMD64 pattern, branch conditions and evidence limits. Returns below are recovered residues, not established send-success values.

| Function VA / provisional RVA | Inputs and observed operation | Evidence |
| --- | --- | --- |
| `sub_147942FD0`, `0x147942FD0` / `0x7942FD0` | Secondary provider `+0xA0`, setup bundle; moves input `+0x18` to secondary `+0x160` = primary `+0x200`; clears source and conditionally releases old pointee | [Bounded assembly](../Evidence/provider-sender-installation-assembly.md); pseudocode truncated |
| `sub_142B4E750`, `0x142B4E750` / `0x2B4E750` | Sender and live `rdx` packet; selects table offset `+0x20` or `+0x48` by byte `+0x28`; recovered one-argument prototype incomplete | [Complete 14-instruction assembly and pseudocode](../Evidence/provider-sender-slot-142b4e750.md) |
| `sub_142B4EF20`, `0x142B4EF20` / `0x2B4EF20` | Sender, packet; copies sender byte `+0x18` to packet `+0x10`, selects/defaults record and calls routing helper with fourth argument zero | [Complete 136-instruction assembly and pseudocode](../Evidence/provider-sender-dispatch-branches.md) |
| `sub_142B4F1C0`, `0x142B4F1C0` / `0x2B4F1C0` | Sender, packet; conditionally gathers records and invokes sender slot `+0x38` | [Complete 119-instruction assembly and pseudocode](../Evidence/provider-sender-dispatch-branches.md) |
| `sub_142B4EC90`, `0x142B4EC90` / `0x2B4EC90` | Sender, record range, packet; conditional interceptors, header/packet writer and per-record handoff | [Complete 161-instruction assembly and pseudocode](../Evidence/provider-sender-packet-routing.md) |
| `sub_142B4E820`, `0x142B4E820` / `0x2B4E820` | Routing base, record, packet, byte; interceptors, header bit composition, stream `+0x60`, packet `+0x28`, downstream handoff | [Complete 276-instruction assembly and pseudocode](../Evidence/provider-sender-packet-routing.md) |
| `sub_142B713F0`, `0x142B713F0` / `0x2B713F0` | Routing base, record, packet, serialized string-like storage; entry match and conditional entry `+0x118` interface slot `+8` | [Complete 180-instruction assembly](../Evidence/provider-sender-connection-handoff-assembly.md), [pseudocode](../Evidence/provider-sender-state-and-handoff.md) |
