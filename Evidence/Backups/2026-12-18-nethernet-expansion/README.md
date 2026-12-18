# Minecraft Protocol Reverse Engineering

## Scope
Evidence-based analysis of the currently opened Minecraft binary using IDA.

## Documentation
- [Architecture](Architecture.md)
- [Packets: 244 registry evidence pages](Packets/Index.md)
- [NetherNet](NetherNet/Overview.md)
- [Login construction and reading](Login/Login.md)
- [Login Skin Data](Login/SkinData.md)
- [Functions and recovered prototypes](Functions/Index.md)
- [Exact function byte patterns](Functions/BytePatterns.md)
- [Observed structures and pointers](Structures/Index.md)
- [Serialization](Serialization/Index.md)
- [Application header, factory and Login dispatch](Serialization/PacketHeader.md)
- [Login delivery and server boundaries](Login/Delivery.md)
- [Outgoing provider identity and remaining sender boundary](Login/Provider.md)
- [Concrete sender installation and connection handoff](Login/Sender.md)
- [RequestNetworkSettings payload and dispatch](Serialization/RequestNetworkSettings.md)
- [Evidence ledger](Evidence/Index.md)

## Evidence labels
- CONFIRMED: directly supported by binary evidence.
- INFERRED: supported interpretation, not yet fully proven.
- UNKNOWN: unresolved.

## Progress
Audit updated 2026-12-18. Active database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, session `ab1c78d6`. Earlier archived packet extractions identify session `a3b56f89`; session handles are not build IDs. Image base `0x140000000` is provisional; the whole-image survey timed out and independent executable metadata/hash confirmation remains open.

Completed documentation work in this audit:

- Preserved and corrected the historical packet catalog: its field helpers describe reflection, not proven wire serialization. Created 244 individual registry evidence pages and an index; all 244 registrar entry byte reads succeeded. Most pages remain preliminary inventories, not completed wire/handler investigations.
- Resolved five formerly unnamed entries through literal bytes, xrefs and registrar assembly: ID 5 `DisconnectPacket`, 94 `SubClientLoginPacket`, 193 `RequestNetworkSettingsPacket`, 321 `ClientCameraAimAssistPacket`, 366 `VirtualContainerOpenPacket`. Legacy filenames remain stable. Registry IDs are not promoted to wire IDs without a header/dispatch trace.
- Traced Login's ordinary reader through big-endian version reading, version comparison 2259, bounds-checked VarUInt request-string reading, request construction and validation. A mismatched version follows a null-request path; do not describe it as unconditional read rejection. Alternate modes and concrete outer writer implementations remain open.
- Established Login vtable base `0x1503BD700` through factory `sub_142B71770`, including version `-1` / null-request defaults. Caller `sub_143EE2E40` constructs version 2259 and performs a local virtual-interface handoff; actual transport destination/direction remains unresolved. Adapter `sub_141EDF2E0` delegates to serialization, not an established handler.
- Resolved both inner connection-request writer and reader adapters. The writer emits two four-byte little-endian lengths. The reader checks signed native lengths and available bytes; its convenience wrapper maps read failure to empty strings. First-string JSON parsing and second-string parser delegation are documented, with verification semantics unresolved.
- Documented skin, cape, animation, persona, tint, trust, identity, device and platform JSON fields with evidence tables and illustrative JavaScript. Assembly confirms float-to-double `Frames` and exact validator key `PersonaPieces`, correcting a misleading decompiler rendering.
- Traced image validation through `sub_143564FF0`: JSON type checks, padded standard Base64 round-trip equality, encoded size at most 10 MiB and divisible by four, decoded cap 64 MiB, dimensions at most 4096 each, and decoded byte count `width * height * 4` for nonempty images. Observed callers permit the all-zero empty case. Pixel channel order and live server policy remain UNKNOWN.
- Traced NetherNet signaling constructors and local send/result control flow in `sub_1422FBFF0`, including peer lookup and asynchronous error/result branches. Qualified preserved endpoint/framing/crypto notes pending executable-path re-audit.
- Added function/prototype, structure, serialization and architecture indexes. Initially recorded 17 core function entry patterns, expanded to 21 in the follow-up below, in addition to packet registrar patterns; masks are explicit and no uniqueness/stability is claimed. Full assembly captures check actual page lengths where specified; truncated captures are identified in the evidence ledger.

Key functions include `sub_145225120` (Login reader), `sub_140E014E0` (inner request parser), `sub_140E01A50` (inner writer), `sub_140E07AC0` (skin JSON), `sub_140E16830` (identity/device JSON), `sub_140E09690` (request validation), `sub_143564FF0` (image validation), `sub_141DC6360` (Base64) and `sub_1422FBFF0` (signaling send path). VAs, provisional RVAs, signatures, parameters and evidence links are in [Functions/Index.md](Functions/Index.md).

UNKNOWN: most packet layouts/handlers, header writing and framing outside the traced input buffer, runtime handler registration, connection-state transitions, authenticated identity/signature policy, signing/parser callees, NetherNet transport backend/handshake/reliability/framing, batch compression and encryption, complete server policy and live interoperability. This documentation is partial binary research; page counts do not establish protocol completeness.

### Header and dispatch follow-up, 2026-12-17

- CONFIRMED receive-buffer path in `sub_142B6C910`: unsigned VarInt header, low 10-bit packet selector and two additional two-bit fields. Factory `sub_142B65520` case 1 calls the confirmed Login constructor. Login selector 1 is now established independently of registry metadata; other packet IDs require individual factory traces.
- CONFIRMED concrete input primitive `sub_14110F1F0` and call chain through Login read-wrapper slot `+0x48` to reader slot `+0x80`. Resolved packet member `+0x20` to dispatch adapter `sub_142B96330`, which forwards to selected handler slot `+0x838`.
- Identified compatible server implementation `sub_147646520`, its secondary-interface table and conditional call to `sub_147647FB0`, containing the source diagnostic `ServerNetworkHandler::_processValidatedLoginPacket`. Runtime handler registration, complete validation and callback completion remain open.
- CONFIRMED outgoing context pointer provenance through `sub_143EE01A0`, `sub_1479C1AF0` and provider slot `+0x840` in `sub_141285B90`. Concrete provider/sender association remains UNKNOWN. Preserved candidate getter/callback findings separately after the candidate primary slot resolved to teardown behavior.
- Added the two focused pages linked above; updated Login, its packet page, architecture, functions/bytes, structures, serialization and evidence indexes. Backed up nine existing documents under [dispatch-pass backup](Evidence/Backups/2026-12-17-dispatch-pass/). Added four exact code-entry patterns, for 21 core patterns in total. Captures were saved incrementally; large constructor/caller and packetization pseudocode bodies are explicitly truncated, with complete assembly retained where available.
- Follow-up artifact verification is recorded in [dispatch documentation checks](Evidence/dispatch-documentation-checks.md). No IDB symbol/type changes, binary execution or `RealIntel` writes were made.

### RequestNetworkSettings follow-up, 2026-12-17/18

- Completed the pending dispatch verification: eight larger functions contain 13,935 checked instructions; the adapter has 31 instructions, correcting the earlier count of 30. All 21 core patterns, table/switch arithmetic, 55 follow-up JSON captures, the header JavaScript example and local links passed. [Results](Evidence/dispatch-documentation-checks.md).
- CONFIRMED selector 193 → factory `sub_142B7CEC0` → named RequestNetworkSettings table `0x1505658F0`. Reader `sub_146C7D720` reads one BE32 version. Successful mismatched versions advance the cursor to the input end and remain reader successes; wrapper `sub_146C7CC50` separately checks stream error/consumption.
- CONFIRMED ordinary writer `sub_146C7CBB0` selects output slot `+0x40`; independent concrete stream `sub_141110A20` supplies BE32 output at that slot. Actual output-object association remains UNKNOWN. `sub_143EE1170` constructs version 2259 and invokes the same context `+0x80` local handoff boundary used by Login.
- CONFIRMED dispatch adapter `sub_142B97A40` forwards a packet pointer to selected handler slot `+0x208`. Compatible server implementation `sub_147653380` applies signed version policy, constructs response objects and follows a connection-associated continuation. Server role is INFERRED; response identities, runtime registration and final transport/configuration effects remain UNKNOWN.
- Expanded [packet 193](Packets/unresolved_id_193.md) and added [focused serialization/dispatch analysis](Serialization/RequestNetworkSettings.md), including two packet-specific exact code patterns, partial layouts, evidence tables and a payload-only JavaScript example. Updated functions, structures, architecture, Login delivery, header/serialization indexes and evidence ledger. Nine prior documents are preserved in [settings-pass backups](Evidence/Backups/2026-12-18-settings-pass/). [Artifact verification](Evidence/settings-documentation-checks.md).
- Settings artifact checks passed for nine complete functions / 2,093 instructions, 21 new JSON captures, both packet-specific patterns, table/branch arithmetic and payload JavaScript. All 244 registry pages remain present; all 471 current Markdown files have valid local targets. Reconciled the earlier Login-wrapper candidate wording and stale architecture diagram. Actual delivery, response identity and runtime registration remain unresolved; `RealIntel` and the IDB remain untouched.

Original documents were backed up under [Evidence/Backups/2026-12-17-start](Evidence/Backups/2026-12-17-start/) and [Evidence/Backups/2026-12-17-login-pass](Evidence/Backups/2026-12-17-login-pass/). New technical captures are Markdown with fenced JSON. No `RealIntel` outputs or IDB symbol/type changes were made.

### Outgoing-provider identity follow-up, 2026-12-18

- CONFIRMED for the `sub_1411C0E80` creator path: callable table `0x1503232C0` is transferred from constructor input `+0x118` into primary provider `+0x140`. `sub_147952F40` invokes it with the same provider as the first word of its argument bundle, establishing the source of `sub_141285B90`'s third argument.
- Resolved that provider's primary table to `0x1505B31B0` and slot `+0x840` to getter `sub_1479720D0`. The value at primary provider `+0x200` now joins the existing constructor-input `+0x20` → Login-context `+0x80` chain. The previous candidate-only getter association is superseded by assembly/pointer-flow evidence.
- UNKNOWN: concrete pointee in provider `+0x200`, its vptr/slot `+0x10`, assignment/replacement/lifetime and transport implementation. Independent callback `sub_143FDAA70` remains unconnected; teardown `sub_142B178B0` is not promoted to sending.
- Added [Provider.md](Login/Provider.md), one exact AMD64 entry pattern and incremental captures; updated Login delivery/packet, functions, structures, architecture and this evidence/progress ledger. Seven prior documents are preserved in [provider backups](Evidence/Backups/2026-12-18-provider-pass/). [Provider verification](Evidence/provider-documentation-checks.md) records five complete functions / 422 instructions, 88 scoped installation/transfer instructions and pointer/table checks. No new packet wire format, live exchange, IDB mutation or `RealIntel` modification is claimed.

Initial artifact checks passed: no broken relative Markdown links, 244 unique registry entries/pages, the original 17 core byte patterns matched to their IDA captures, and syntax/behavior checks for the three illustrative JavaScript snippets. Later dispatch/settings results are linked above. Two incomplete registrar captures were detected, retained and explicitly superseded by checked complete assembly. [Initial verification scope and results](Evidence/documentation-checks.md). No live authenticated server or Realm test was performed.

### Concrete sender continuation, 2026-12-18

- Resumed session `ses_d84fa94a5ffe0DSdHiwKC8sbpH` at its unfinished provider-member trace. The live IDA survey identifies module `Minecraft.Windows.exe`, 64-bit image base `0x140000000`, and the same database/session; MD5/SHA-256 are unavailable, so independent executable/hash confirmation remains open.
- CONFIRMED sender installation: `sub_1411C0E80` constructs table `0x1503BBC40`'s object and supplies it at setup input `+0x18`. Secondary provider method `sub_147942FD0` moves it to secondary `+0x160`, equal to primary `+0x200`; the old pointer is conditionally released. This supersedes the prior UNKNOWN construction/vptr for this path.
- CONFIRMED sender slot `+0x10` → `sub_142B4E750`, selecting branches by byte `+0x28`. Traced both branches to conditional header bit composition, packet writer `+0x28` and `sub_142B713F0`'s matched-entry `+0x118` interface / slot `+8`. The zero-selector path also copies sender `+0x18` into packet `+0x10`. Complete selector-transition/lifetime policy, concrete output-stream vptr/mode, final connection interface and transport delivery remain UNKNOWN; independent callback `sub_143FDAA70` remains unjoined.
- Added [Sender.md](Login/Sender.md), exact dispatcher bytes and incremental IDA captures. Updated provider/delivery/Login, Login packet page, settings handoff, architecture, functions, structures and evidence indexes. Ten prior documents are in [sender backups](Evidence/Backups/2026-12-18-sender-pass/). No new packet inventory page was needed. [Sender verification](Evidence/sender-documentation-checks.md) checks six complete functions / 886 instructions and 264 bounded installation/provenance instructions. An oversized setup response retained only 10 of its reported 4,768 instructions and is explicitly excluded as complete evidence. No IDB changes, analyzed-binary execution, live authentication or `RealIntel` write was performed.

## Next steps
1. Trace runtime registration of the server interface into network handler entries, Login handler `sub_147646520`'s primary virtual validation, `sub_147647C10` and continuation callback table `0x1505A6520`. For RequestNetworkSettings, identify response tables `0x150448410` / `0x150447F00`, reason/status enums, callback `0x1505A66D0` and actual output-object association. Extend the header/factory identity trace to additional packets.
2. Resolve concrete outer Login writer implementations and mode `3`/`4`/`5` conversion schemas; retain the distinction between outer VarUInt and inner LE32 lengths.
3. With provider/sender installation and slot `+0x10` resolved, trace construction/table of `sub_142B713F0`'s matched-entry `+0x118` interface and its slot `+8`. Resolve sender `+0x20` source, both branches' concrete stream vptr/mode inputs, selector transitions and later provider `+0x200` / context `+0x80` replacements. Follow `sub_146316450`, `sub_1463182B0` and `sub_1451E5750` for token parsing/signing and identity provenance. Keep the independent callback candidate and diagnostic signatures separate from proven pointer flow and machine ABI.
4. Trace remaining skin validation/coercions, persona/tint enum mappings, geometry/resource schemas, profile-hash production and trust-state provenance. Do not infer pixel channel order from byte count.
5. Resolve signaling conversion backends selected through `sub_142C7DEA0`; follow `sub_1423720E0`, its transport calls and callbacks into peer/session state. Re-audit historical endpoints, channels, discovery, compression and encryption before promoting those claims.
6. Expand individual packet reader/writer evidence systematically and verify independent image metadata/base/hash. Update this progress report as findings change.
