# Evidence ledger

Database: `Windows Client 26.70.i64`, adopted GUI session `ab1c78d6` on 2026-12-17. Earlier captures under `../ida-dump/` identify session `a3b56f89`. Session IDs are tool handles, not build identifiers. The whole-image survey timed out this session; the existing base `0x140000000` is used provisionally for RVA arithmetic pending an independent metadata check.

CONFIRMED means directly observed in the cited disassembly, pseudocode, bytes or cross-reference. INFERRED means an interpretation supported by those observations. UNKNOWN means the required path or type has not been established. Decompiler types remain recovered approximations, even when quoted verbatim.

| Capture | Contents | Status |
| --- | --- | --- |
| [login-xrefs.md](login-xrefs.md) | Name getter and registrar incoming xrefs | Live IDA capture |
| [login-patterns.md](login-patterns.md) | IDA-generated masked byte patterns | Live capture; uniqueness concerns the current database only |
| [login-vtable-bytes.md](login-vtable-bytes.md) | Pointer region near Login name getter and previously unrendered skin keys | Live raw bytes |
| [skin-json.md](skin-json.md) | Full `sub_140E07AC0` pseudocode and referenced symbols | Live capture; JSON construction, not a packet wire writer |
| [json-string-constructor.md](json-string-constructor.md) | `sub_140001560` string copying | Live pseudocode |
| [json-unsigned-constructor.md](json-unsigned-constructor.md) | `sub_1400014A0` unsigned number construction | Live pseudocode |
| [skin-byte-encoder.md](skin-byte-encoder.md) | `sub_141DC6360` standard Base64 with optional padding | Alphabet confirmed in [actual initializer](function-141dcafe0.md); skin callers enable padding |
| `../ida-dump/registrars-0.json` through `registrars-3.json` | 244 historical packet registration records | Archived extraction; not all individually re-audited this session |
| `../ida-dump/payloads-*.json`, `biome-*.json` | Reflection strings, calls and addresses | Archived extraction; string order does not establish wire order |

Backups made before edits are in [Backups/2026-12-17-start](Backups/2026-12-17-start/) and [Backups/2026-12-17-login-pass](Backups/2026-12-17-login-pass/). No claim here establishes authenticated server interoperability.

## Login, skin and image evidence

| Capture group | Contents / interpretation | Completeness and caveats |
| --- | --- | --- |
| [Login reader](login-function-145225120.md), [assembly](login-read-assembly.md) | Ordinary BE32 version / VarUInt request-string path, version comparison, request construction/validation, stores at `+48/+56` | Pseudocode and saved reader assembly; alternate modes remain separate |
| [Login serialization entry](login-function-1452244c0.md), [alternate conversion](function-1453190a0.md) | Mode switch and virtual output calls | Concrete output implementations still UNKNOWN |
| [Version read](function-141110730.md), [VarUInt read](function-141112350.md), [string wrapper](function-141113bc0.md), [string implementation](function-141113010.md) | Concrete ordinary-reader primitives and error checks | [Version assembly](assembly-141110730.md), [VarUInt assembly](assembly-141112350.md); no stricter canonical VarInt policy assumed |
| [Inner request builder](function-140e01a50.md), [complete assembly](full-assembly-140e01a50.md) | Authentication JSON plus conditional second payload, each with native four-byte length | 357 assembly instructions across captured page; native little-endian established through concrete slots |
| [Writer slot bytes and packet names](packet-name-fragments.md), [native writer](function-141033c60.md), [append helper](function-140e495e0.md) | Writer slots `+56/+72` and exact input/platform literals | [Length-writer assembly](full-assembly-141033c60.md), [append assembly](full-assembly-140e495e0.md) |
| [Request parser](function-140e014e0.md), [assembly](assembly-140e014e0.md), [reader slots](request-reader-slots.md) | Two inner strings, first JSON parse and second parser call | Reader table `off_150310330`; this temporary layout differs from request-object base |
| [String reader wrapper](function-1410332a0.md), [native-length string reader](function-141034f60.md), [native-int reader](function-141034980.md), [copy helper](function-140e49430.md) | Error-to-empty convenience wrapper, negative/zero length branches, bounds-checked copy | [String reader assembly](full-assembly-141034f60.md), [int assembly](full-assembly-141034980.md), [copy assembly](full-assembly-140e49430.md) |
| [JSON parser](function-140e01850.md), [assembly](assembly-140e01850.md) | Quote/escape/comment-aware nesting scan then parser delegation | Nesting limit 64; scan alone does not establish downstream comment policy |
| [Skin complete assembly](full-assembly-140e07ac0.md) | Field constructors, animation/persona/tint loops | 2254 actual instructions; each page's array length matches reported instruction count |
| [Request validator](function-140e09690.md), [complete assembly](full-assembly-140e09690.md) | Image triples, animation checks and persona-key bytes | 1737 actual instructions; overlapping stores at `0x140E0A174`–`0x140E0A18C` spell `PersonaPieces` despite decompiler `PersonaPiece` |
| [Image validator](function-143564ff0.md), [assembly](assembly-143564ff0.md) | JSON types, Base64 round-trip, byte limits, dimensions and four-byte-per-pixel equation | 298 assembly instructions; observed callers pass allow-empty flag 1; no pixel channel order inferred |
| [Identity/device builder](function-140e16830.md), [complete assembly](full-assembly-140e16830.md) | Surrounding Login JSON, caller-supplied and conditional properties | 1307 actual instructions; helper signing semantics UNKNOWN |
| [Signed int constructor](function-1400014b0.md), [signed int64 constructor](function-1400014c0.md), [double constructor](function-1400014e0.md), [boolean constructor](function-1400015f0.md) | Local JSON number/boolean representations | Constructor tags are not packet tags |
| [Tag accessor](function-140001a00.md), [string predicate](function-140003690.md), [request member lookup](function-140e076a0.md) | Supporting type/member access evidence | Decompiled source types remain approximations |
| [Supplemental byte regions](core-function-bytes.md) | 17 function entries, exact `VirtualContainerOpenPacket` name and full `CompatibleWithClientSideChunkGen` key | [Normalized patterns](../Functions/BytePatterns.md); fixed masks, no uniqueness claim |
| [Login/skin/signaling xrefs](login-pass-xrefs.md) | Incoming references to traced routines and original misaligned literal probe | Count limits explicit; no-results at `0x150817CFA` do not establish absence of name references |

## Factory, table and caller evidence

| Capture | Contents | Caveat |
| --- | --- | --- |
| [Expanded Login table bytes](login-vtable-expanded.md), [base xrefs](login-table-base-xrefs.md) | Pointer region and constructor/caller references to `0x1503BD700` | Region includes adjacent data beyond the vtable; table base is established by constructor stores |
| [Factory pseudocode](function-142b71770.md), [assembly](full-assembly-142b71770.md) | 88-byte allocation including shared-control prefix, vtable install, `-1` version and null request | 55 actual instructions; allocation size is not packet `sizeof` |
| [Caller pseudocode](function-143ee2e40.md), [assembly](full-assembly-143ee2e40.md) | JSON builder invocation, request copy, version-2259 local packet, virtual-interface handoff | 2226 actual instructions; receiver implementation and network direction remain UNKNOWN |
| [Adapter pseudocode](function-141edf2e0.md), [assembly](assembly-141edf2e0.md) | Tail-call object's slot `+40` with `r9d = 0` | Five instructions; pseudocode's no-argument prototype omits data flow; not an established handler dispatcher |
| [Size-check helper](function-142b839c0.md), [read wrapper](function-142b83c30.md), [generic output conversion](function-145225f90.md) | Additional vtable-associated candidates retained for subsequent tracing | Pseudocode only in this pass; semantic roles remain limited to observed operations |

## Packet identity evidence

| Packet | Captures | Result |
| --- | --- | --- |
| Disconnect, ID 5 | [Registrar](function-144351570.md), [assembly](assembly-144351570.md), [literal/xrefs](packet-name-fragments.md) | CONFIRMED name/registry association |
| SubClientLogin, ID 94 | [Registrar](function-146064170.md), [assembly](assembly-146064170.md), [literal/xrefs](packet-name-fragments.md) | CONFIRMED name/registry association |
| RequestNetworkSettings, ID 193 | [Registrar](function-146c7d370.md), [assembly](assembly-146c7d370.md), [literal/xrefs](packet-name-fragments.md) | CONFIRMED name/registry association |
| ClientCameraAimAssist, ID 321 | [Registrar](function-146f0d860.md), [assembly](assembly-146f0d860.md), [literal/xrefs](packet-name-fragments.md) | CONFIRMED name/registry association |
| VirtualContainerOpen, ID 366 | [Complete assembly](full-assembly-14a0b8e40.md), [literal xrefs](virtual-container-name-xrefs.md), [literal bytes](core-function-bytes.md) | CONFIRMED name starts at `0x150817CF8`; 2408 assembly instructions across seven pages |
| All 244 archived registrars | [Entry bytes](registrar-entry-bytes.md), [packet index](../Packets/Index.md) | Fresh entry-byte reads, not complete runtime/wire re-audits |

## NetherNet evidence

| Captures | Contents / confidence | Limits |
| --- | --- | --- |
| [Inner constructor](function-142319a80.md), [assembly](assembly-142319a80.md), [outer constructor](function-142319cf0.md), [assembly](full-assembly-142319cf0.md) | CONFIRMED method strings and memory copies | Constructor offsets do not establish JSON member names |
| [Prefix bytes](nethernet-version-bytes.md) | CONFIRMED `2.0` bytes used by constructors | Not an independently verified JSON schema |
| [Send pseudocode](function-1422fbff0.md), [complete assembly](full-assembly-1422fbff0.md) | CONFIRMED diagnostic source signature, local state/peer lookup, construction/conversion/result paths | 1994 actual instructions; service transport and completion details still open |
| [Outer converter](function-142371820.md), [assembly](full-assembly-142371820.md) | CONFIRMED generic conversion into optional string-like result | Concrete serializer backend unresolved |
| [Inner typed callback](function-142371040.md), [type label](function-142371350.md), [outer typed callback](function-142373340.md), [assembly](full-assembly-142373340.md) | CONFIRMED typed storage/descriptor operations and allocation/copy sizes | Not sufficient to label callbacks JSON writers or packet handlers |
| [Inner descriptor initializer](function-1423714d0.md), [outer descriptor initializer](function-1423736e0.md), [inner wrapper](function-142371790.md), [outer wrapper](function-1423738e0.md) | Supporting generic conversion metadata | Concrete field/schema mapping remains UNKNOWN |
| [TURN path](function-14236aa40.md), [ping path](function-142366bb0.md) | CONFIRMED literals in constructor paths | No complete request/response or timer path claimed |
| [Signaling literal xrefs](nethernet-signaling-xrefs.md), [wrapper callers](nethernet-wrapper-callers.md), [strings](nethernet-strings.md) | Navigation leads and diagnostic/caller support | Bounded searches and zero matches are not proof of absence |

## Header, dispatch and delivery follow-up

The follow-up retains earlier research and backs up nine edited documents under [Backups/2026-12-17-dispatch-pass](Backups/2026-12-17-dispatch-pass/). Interpretation: [header/factory/dispatch](../Serialization/PacketHeader.md), [outgoing context and compatible server implementation](../Login/Delivery.md).

| Capture group | Observed evidence | Limits |
| --- | --- | --- |
| [Packetization diagnostic xrefs](delivery-network-string-xrefs.md), [complete caller assembly](delivery-assembly-142b6c910.md), [call-only navigation](delivery-packetization-calls.md) | VarUInt input header, bit extraction, factory/read-wrapper calls and conditional member dispatch | 2764 actual instructions over 10 checked pages; [pseudocode](delivery-function-142b6c910.md) is truncated, not a complete control-flow source |
| [Factory pseudocode](delivery-function-142b65520.md), [bounded branches, bytes and xrefs](packet-factory-branches-and-xrefs.md) | Case 1 → Login constructor; default clears output; range bound 368 | Full switch assembly was not saved after a page-length mismatch; bounded branch evidence is explicitly scoped. Pseudocode case count is not a complete packet identity audit |
| [Reader slots](packet-header-login-reader-slots.md), [wrapper prefix/input table](packet-header-reader-wrapper-assembly.md), [concrete input primitive](packet-header-input-primitive.md) | Login wrapper slot `+0x48`, reader `+0x80`; concrete stream copy and bounds behavior | Wrapper assembly bounded; input primitive complete at 111 instructions; wrapper prototype omits live fourth argument |
| [Dispatch object navigation](login-dispatch-object-navigation.md), [adapter](login-dispatch-adapter.md), [entry bytes and xrefs](packet-dispatch-bytes-and-xrefs.md) | Static object at `0x1538F9DE8`, table `0x1503BC670`, adapter `sub_142B96330` → handler `+0x838` | Adapter complete at 31 instructions; constructor `lea` semantics verified against bytes; runtime handler registration remains UNKNOWN |
| [Server diagnostic xrefs](login-server-diagnostic-xrefs.md), [compatible handler table/constructor prefix](login-server-handler-table.md), [handler pseudocode/xrefs](login-server-handler-candidate.md), [handler assembly](login-server-assembly-147646520.md) | Secondary table and interface adjustment; conditional server Login continuation | Handler assembly complete at 1308 instructions; role INFERRED from combined evidence, not a claimed live call |
| [Validated continuation/callers](login-server-validated-continuation.md), [complete assembly](login-server-assembly-147647fb0.md) | Source diagnostic for `_processValidatedLoginPacket`, retained state/callback construction | 637 instructions; callback completion and authentication policy UNKNOWN |
| Context constructor [pseudocode](delivery-function-143ee01a0.md) / [assembly](delivery-assembly-143ee01a0.md); base initializer [pseudocode](delivery-function-1479c1af0.md) / [assembly](delivery-assembly-1479c1af0.md); allocation caller [pseudocode](delivery-function-141285b90.md) / [assembly](delivery-assembly-141285b90.md) | Input `+0x20` → context `+0x80`; provider slot `+0x840` supplies input | Complete assembly counts 384 / 1916 / 3517; allocation caller pseudocode truncated; concrete provider remains UNKNOWN |
| Candidate provider [prefix](delivery-provider-constructor-prefix.md) / [complete assembly](delivery-assembly-14793edc0.md), [table probe](login-provider-table-probe.md), [exact slot bytes](login-delivery-table-slots.md), [getter](delivery-function-1479720d0-checked.md) / [assembly](delivery-assembly-1479720d0.md) | Independent table/member getter facts | Constructor complete at 3407 instructions, getter 2; provider association not proven; [constructor pseudocode](delivery-function-14793edc0.md) truncated |
| [Callback pseudocode](delivery-function-143fdaa70.md), [bounded callback setup](login-sender-callback-setup-assembly.md), [constructor prefix](login-sender-constructor-prefix.md), [candidate primary-slot pseudocode](delivery-function-142b178b0-checked.md) | Captured original object pointer and target `+0x200` assignment; candidate primary slot has teardown behavior | Callback target/class and actual sender relationship UNKNOWN; [large constructor pseudocode](delivery-function-142af68d0.md) truncated |
| [Factory installation navigation](delivery-function-1411c0e80.md), [allocation-caller xrefs](login-allocation-caller-xrefs.md), [context entry xrefs](login-delivery-entry-xrefs.md) | Callable installation and indirect-call leads | Captured data xrefs do not prove runtime object identity or execution |

Other `delivery-function-*` captures and `login-provider-*-candidates*.md` files are retained exploratory leads. Raw byte hits, bounded listing searches and zero-match operand filters do not establish class identity, absence of stores or Login delivery. Their inclusion is not promotion to the confirmed call chain.

The follow-up adds four exact 32-byte entry patterns, bringing [BytePatterns.md](../Functions/BytePatterns.md) to 21. [Follow-up verification](dispatch-documentation-checks.md) checks documentation/capture consistency, not network interoperability.

## RequestNetworkSettings follow-up, 2026-12-17/18

Interpretation and boundaries: [RequestNetworkSettings.md](../Serialization/RequestNetworkSettings.md). Nine documents were backed up before this pass under [Backups/2026-12-18-settings-pass](Backups/2026-12-18-settings-pass/). The earlier dispatch verification was completed and corrected the adapter count to 31 actual instructions; [dispatch checks](dispatch-documentation-checks.md).

| Capture | CONFIRMED contents / scope |
| --- | --- |
| [Identity and factory](settings-identity-factory.md), [payload pseudocode](settings-payload-pseudocode.md), [final slot checks](settings-final-slot-checks.md) | Named case-193 packet, table/entry bytes, constructor/name/ID getter assembly and xrefs; constructor complete at 53 instructions. The case entry is `0x1503BDB8C`; the identity capture's exploratory `0x1503BDA8C` read is unrelated |
| [Reader first 300 instructions](settings-reader-assembly-0.md), [next 300](settings-assembly-followup.md), [last 9](settings-output-caller-and-tails.md) | Complete 609-instruction payload reader, including BE32 call and mismatched-version cursor-to-end behavior |
| [Wrapper](settings-wrapper-assembly-0.md), [writer entry](settings-writerentry-assembly-0.md), [dispatch adapter](settings-dispatch-assembly-0.md) | Complete 211 / 50 / 6 instructions; live fourth read argument, ordinary output-slot `+0x40`, selected handler `+0x208` with packet pointer |
| [Outgoing caller and server](settings-outgoing-and-server.md), [primitive/dispatch leads](settings-primitives-and-dispatch-leads.md) | Local version-2259 handoff (58 instructions), independent BE32 output primitive (45 instructions), server handler pseudocode/xrefs and exact slot; output-object association and runtime registration UNKNOWN |
| [Server assembly first page](settings-assembly-followup.md), [last page](settings-output-caller-and-tails.md) | Complete 324-instruction compatible handler; signed version policy, numeric reasons 34/35 and unassigned response tables |
| [Network constructor first page](settings-output-caller-and-tails.md), [next page](settings-concrete-output-navigation.md), [last page](settings-serialization-method.md) | Complete 737 instructions; stream table installation at network `+0x190`; does not prove a concrete packet send call |
| [Output adapter table](settings-output-adapter-table.md), [integer adapter](settings-output-integer-adapter.md), [other adapter](settings-final-slot-checks.md) | Distinct interface `0x150318C00` must not replace the packet output argument by a slot-number analogy |

Other `settings-*` captures are preserved navigation leads. In particular, [settings-writer-assembly-0.md](settings-writer-assembly-0.md) contains reflection-context setup `sub_146C7D480`, not an ordinary writer; [settings-serialization-method.md](settings-serialization-method.md) contains state method `sub_142B6C710` as well as the constructor's final page. [Nearby method candidates](settings-network-serialization-candidates.md), [network method navigation](settings-network-methods.md), [receive-caller navigation](settings-network-processing-caller.md), [slot adapter candidates](settings-output-slot-adapters.md), and [zero-match scoped navigation](settings-output-member-search.md) do not independently establish serialization/delivery. The attempted interior address `0x142B6C3B0` resolves to teardown function `sub_142B6BE50`; the capture records that actual function. Empty searches do not establish absence.

The two packet-specific 32-byte reader/writer patterns are on [the packet page](../Packets/unresolved_id_193.md), separate from the central 21 patterns. [Settings artifact checks](settings-documentation-checks.md) verify captures, pointer/branch arithmetic, patterns, JavaScript, preserved inventory/backups and local links. No binary execution or live authentication test was performed.

## Outgoing-provider identity follow-up, 2026-12-18

The [provider proof](../Login/Provider.md) joins the creator's callable to primary provider table `0x1505B31B0`, invocation bundle and getter `sub_1479720D0`. This supersedes the earlier candidate-only provider association; the pointee at primary provider `+0x200`, independent callback and actual transport remain unresolved. Seven documents were preserved before this pass in [provider-pass backups](Backups/2026-12-18-provider-pass/).

| Capture | CONFIRMED scope / limitations |
| --- | --- |
| [Callable installation and identity assembly](provider-callable-identity-assembly.md) | Bounded ranges: 56 installation instructions, 17 provider-construction instructions, 15 callable-transfer instructions; exact entry bytes; new full address-free `sub_14793EDC0` pseudocode (41,520 characters). Allocation function pseudocode remains explicitly truncated |
| [Callable table / provider getter bytes](provider-callable-and-sender-tables.md) | Callable entries → move/cleanup/invocation; concrete provider getter slot. Other candidate sender tables remain independent |
| [Callable invocation](provider-callable-invocation-147952f40.md) | `sub_147952F40` complete pseudocode, 195 actual assembly instructions and incoming xrefs; original provider in first word of third-argument bundle |
| [Move, cleanup, getter and xrefs](provider-callable-move-and-xrefs.md) | Complete assembly: move 3, cleanup 24, getter 2 instructions; adjacent setter pseudocode writes `+0x208`, not `+0x200` |
| [Context-creation caller](provider-context-creation-caller.md) | `sub_147979D30` complete pseudocode and 198-instruction assembly; conditional calls to provider callable invoker; source mode enum UNKNOWN |
| [Secondary provider caller](provider-secondary-caller-identity.md), [prefix/entry](provider-secondary-caller-prefix.md), [adjustment](provider-secondary-caller-adjustment.md) | Secondary table `0x1505B3E50` installed at provider `+0xA0`; entry `+0xD0` → `sub_147953200`; 80 scoped instructions show interface-to-primary adjustment `-0xA0` and direct invoker calls |
| [Provider primary-table range](provider-primary-table.md) | Chunked bytes through separately installed secondary table boundary; not a packet wire schema or a runtime execution observation |
| [Other setup caller](provider-session-setup-147953200.md), [member lifecycle navigation](provider-member-lifecycle.md) | Pseudocode navigation only; no new complete assembly/semantic audit of these larger functions claimed |

The initial [member-140 byte search](provider-member-140-navigation.md) did not verify returned array lengths and cannot support absence claims. [Checked store-search pages](provider-member-200-store-search.md) and [continuation](provider-member-200-store-search-page1200.md), [scoped listing search](provider-member-200-listing-search.md), [adjacent-member navigation](provider-adjacent-member-navigation.md) and [getter/member navigation](provider-getter-and-member-navigation.md) are leads; each hit still requires object-base verification. [Rejected observer/state candidate](provider-sender-installation-147973280.md) uses a secondary-interface base; [rejected cancellation candidate](provider-member-installation-1479491c0.md) has a stack-store hit. Their filenames record rejected hypotheses, explicitly corrected in each capture. [Construction candidates](provider-sender-construction-candidates.md) and three `provider-navigation-*` snapshots retain earlier unjoined callback facts. [Large allocation decompilation attempt](provider-allocation-decompile-attempt.md) remains truncated and does not supersede the previously checked complete assembly.

[Provider artifact checks](provider-documentation-checks.md) verify five complete functions / 422 instructions, 88 bounded installation/transfer instructions, exact pointer-flow instructions, table arithmetic, entry bytes, backup/inventory preservation and current local links. No live delivery, runtime server registration or authentication test was performed.

## Concrete sender follow-up, 2026-12-18

CONFIRMED [sender proof](../Login/Sender.md): setup `sub_147942FD0` receives primary provider `+0xA0`, so its `+0x160` assignment writes primary `+0x200`. The creator supplies table `0x1503BBC40`; slot `+0x10` resolves to selector `sub_142B4E750`. Six complete functions / 886 checked instructions trace selector branches, header composition, packet writer calls and the conditional entry `+0x118` / slot `+8` boundary. Earlier provider-only UNKNOWN pointee wording is superseded for this setup path. Ten documents were preserved in [sender-pass backups](Backups/2026-12-18-sender-pass/).

| Capture | Scope / limitations |
| --- | --- |
| [Sender installation and tables](provider-sender-installation-assembly.md) | 178 creator instructions, 27 setup-prefix instructions and 11 move/replacement instructions; sender and secondary-provider table bytes |
| [Register provenance](provider-sender-register-provenance.md), [output register](provider-sender-creator-output-search.md), [output spill](provider-sender-output-spill-search.md) | 22/26 bounded creator instructions and checked setup/output searches. The 300-match general `mov` query is paginated navigation, not an exhaustive query |
| [Slot +0x10](provider-sender-slot-142b4e750.md) | Complete 14-instruction selector; recovered one-argument prototype omits forwarded live packet `rdx`; table xrefs |
| [Selector branches](provider-sender-dispatch-branches.md) | Complete 136/119-instruction assembly and pseudocode for `sub_142B4EF20` / `sub_142B4F1C0` |
| [Packet routing](provider-sender-packet-routing.md) | Complete 161/276-instruction assembly and pseudocode for `sub_142B4EC90` / `sub_142B4E820`; distinct bases, header bits and packet-writer registers |
| [Connection handoff assembly](provider-sender-connection-handoff-assembly.md), [state/handoff pseudocode](provider-sender-state-and-handoff.md) | Complete 180-instruction helper; matched-entry `+0x118`, slot `+8`; other state methods are pseudocode navigation |
| [Exact sender entry bytes](provider-sender-entry-bytes.md) | 32 fixed AMD64 bytes; includes call displacement and partial final instruction; no uniqueness/stability claim |
| [Owner navigation](provider-sender-owner-143ed81a0.md), [creator navigation](provider-sender-creator-14128ae90.md) | Additional independent-callback leads; not joined to sender installation proof |
| [Setup decompilation attempt](provider-initialization-147942fd0.md), [assembly attempt](provider-setup-truncated-assembly.md) | Explicitly INCOMPLETE: 1,024-character decompiler excerpt; assembly has only 10 actual lines despite reported 4,768 and done cursor. Neither is a complete setup-body audit |

[Sender artifact checks](sender-documentation-checks.md) and [reproducible verifier](verify-sender-proof.py) validate counts, exact instructions, table pointers, member/bundle arithmetic, byte pattern, backups and local Markdown targets. The full setup body, all later replacements, stream vptr/mode provenance and actual transport remain unresolved. No IDB mutation or analyzed-binary execution was performed.

## NetherNet expansion and resumed LAN proof

Continuation of `ses_d79801019ffez5Q53ceKd1tZWw`. The [successful metadata survey](nethernet-resumed-survey.md) reports `Minecraft.Windows.exe`, 64-bit, base `0x140000000`; hashes remain unavailable. Moving to this project reconnected the MCP supervisor, so resumed captures use handle `5a58d8ce` for the same GUI database previously adopted as `ab1c78d6`. Handle changes do not identify a new executable.

| Capture group | Confirmed scope / limitations |
| --- | --- |
| `nethernet-expanded-interface-tables.md`, `nethernet-expanded-channel-callback-tables.md` | Network/adapter/observer/callback pointer regions; constructor installs establish actual bases. Adjacent region bytes are not assumed part of one table |
| `nethernet-expanded-function-*`, `nethernet-expanded-assembly-*` | Prior chat's transport, identity and async-registration research; page counts and completeness checked by [resumed verifier](verify-nethernet-proof.py) |
| [Dispatcher pseudocode](nethernet-expanded-function-1429a6370.md), `nethernet-resumed-assembly-1429a6370-{0,240,480,720,960,1200,1440}.md` | Complete 1,503 instructions; common/version/kind guards, legacy payload copying, reliable header, ACK matching, duplicate window and event queue |
| [LAN setup](nethernet-resumed-function-14296cc60.md), [assembly](nethernet-resumed-assembly-14296cc60-0.md), [last seven instructions](nethernet-resumed-assembly-14296cc60-240.md), [incoming xrefs](nethernet-resumed-lan-xrefs.md) | Complete 247 instructions; socket replacement, configured-port/ephemeral fallback, dispatcher callback registration |
| [Socket construction](nethernet-resumed-function-14296d020.md), [table bytes](nethernet-resumed-lan-provider-tables.md), [send-to](nethernet-resumed-function-142968270.md), [receive-from](nethernet-resumed-function-1429685d0.md) | Joined crypto wrapper and lower socket operations; these functions are pseudocode navigation except separately captured helpers |
| [Kind-2 builder](nethernet-resumed-function-142963fc0.md) / [assembly](nethernet-resumed-assembly-142963fc0-0.md), [ACK builder](nethernet-resumed-function-1429641a0.md) / [assembly](nethernet-resumed-assembly-1429641a0-0.md) | Complete 140/25 instructions; 32/44-byte native packed headers. Count clamping is not promoted to actual string truncation |
| [Reliable sender](nethernet-resumed-function-142970920.md), `nethernet-resumed-assembly-142970920-*` | Complete 1,739 instructions; kind-3 stores, pending count/byte budget, sequence exhaustion, deadline initialization |
| [Retry callback](nethernet-resumed-function-1429a80b0.md), `nethernet-resumed-assembly-1429a80b0-*` | Complete 886 instructions; expiry, resend, interval doubling/cap and rescheduling. [Earlier scoped sample](nethernet-resumed-lan-retry-scoped.md) starts all three ranges inside instructions; full function captures supersede those malformed initial sample entries |
| [Crypto construction](nethernet-resumed-function-142967ce0.md) / [assembly](nethernet-resumed-assembly-142967ce0-0.md), [encode](nethernet-resumed-function-142968060.md) / [assembly](nethernet-resumed-assembly-142968060-0.md), [decode](nethernet-resumed-function-1429683b0.md) / [assembly](nethernet-resumed-assembly-1429683b0-0.md) | Complete 200/142/140 instructions; eight-byte digest input, HMAC-over-plaintext prefix, AES update/final, decrypt/HMAC compare ordering |
| [Digest descriptor](nethernet-resumed-crypto-descriptors.md), [cipher descriptors](nethernet-resumed-cipher-descriptors.md), [name entries](nethernet-resumed-crypto-name-table.md), [name bytes](nethernet-resumed-crypto-name-bytes.md), [lookup](nethernet-resumed-function-14005f250.md) | SHA256 / AES-256-ECB resolved from selected binary descriptors to actual name strings; key/default input source still unresolved |
| [HMAC helper](nethernet-resumed-function-140072ba0.md), [comparison](nethernet-resumed-function-140072fb0.md), [encryption-final](nethernet-resumed-function-140063520.md) | Supporting pseudocode: literal HMAC, compare loop, default PKCS#7 fill branch plus alternatives. Full init/provider-state audit remains open; padding selection is INFERRED |

The prior `nethernet-expanded-assembly-1429a6370-0.md` is a correctly bounded first page, not a complete 1,503-instruction capture; resumed full pages supersede it for completeness. `nethernet-expanded-assembly-1429ad2f0-240.md` is an empty, out-of-range page after a complete 220-instruction function; the verifier excludes it from coverage counts. `nethernet-expanded-function-142310840.md` contains a 1,024-character truncated body, so the service schema remains unresolved. Other exploratory captures are indexed in [verification](nethernet-expansion-checks.md), without promoting every navigation hypothesis to a conclusion.

Interpretation is in [NetherNet](../NetherNet/Overview.md), five individual LAN record pages and the updated function/structure/architecture references. Thirteen pre-edit documents are preserved in [continuation backups](Backups/2026-12-18-nethernet-resume/). [Reproducible verification](verify-nethernet-proof.py) checks artifact consistency and evidence details, not live network interoperability.

## Capture limitations retained from earlier passes

- [function-14a0b8e40.md](function-14a0b8e40.md) contains a tool-truncated decompiler body (`... [55536 chars total]`). Its prototype and partial locals are retained; do not cite it as a complete body.
- [assembly-14a0b8e40.md](assembly-14a0b8e40.md) reports 2000 instructions but retains only 10 lines. [Its continuation](assembly-14a0b8e40-page2.md) begins at offset 2000, leaving the missing first-page body unresolved in those two captures. Both are superseded by [full-assembly-14a0b8e40.md](full-assembly-14a0b8e40.md), whose actual array lengths were checked while paging in batches of 400.
- [base64-alphabet-init.md](base64-alphabet-init.md) is historically misnamed: it captures destructor `sub_141DC62D0`. The real alphabet initializer is [function-141dcafe0.md](function-141dcafe0.md).
- Recovered prototypes can omit live register arguments: `sub_140E17BF0` and `sub_141EDF2E0` are documented examples. Source diagnostics do not automatically repair the ABI.
- Local Markdown link, page-count, byte-pattern and JavaScript example checks are recorded in [documentation-checks.md](documentation-checks.md). These checks validate documentation artifacts; they are not Minecraft interoperability or binary execution tests.
