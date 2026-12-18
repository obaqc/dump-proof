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
- [Evidence ledger](Evidence/Index.md)

## Evidence labels
- CONFIRMED: directly supported by binary evidence.
- INFERRED: supported interpretation, not yet fully proven.
- UNKNOWN: unresolved.

## Progress
Audit updated 2026-12-17. Active database: `C:\Users\knife\Downloads\Windows Client 26.70\Windows Client 26.70.i64`, AMD64, session `ab1c78d6`. Earlier archived packet extractions identify session `a3b56f89`; session handles are not build IDs. Image base `0x140000000` is provisional; the whole-image survey timed out and independent executable metadata/hash confirmation remains open.

Completed documentation work in this audit:

- Preserved and corrected the historical packet catalog: its field helpers describe reflection, not proven wire serialization. Created 244 individual registry evidence pages and an index; all 244 registrar entry byte reads succeeded. Most pages remain preliminary inventories, not completed wire/handler investigations.
- Resolved five formerly unnamed entries through literal bytes, xrefs and registrar assembly: ID 5 `DisconnectPacket`, 94 `SubClientLoginPacket`, 193 `RequestNetworkSettingsPacket`, 321 `ClientCameraAimAssistPacket`, 366 `VirtualContainerOpenPacket`. Legacy filenames remain stable. Registry IDs are not promoted to wire IDs without a header/dispatch trace.
- Traced Login's ordinary reader through big-endian version reading, version comparison 2259, bounds-checked VarUInt request-string reading, request construction and validation. A mismatched version follows a null-request path; do not describe it as unconditional read rejection. Alternate modes and concrete outer writer implementations remain open.
- Established Login vtable base `0x1503BD700` through factory `sub_142B71770`, including version `-1` / null-request defaults. Caller `sub_143EE2E40` constructs version 2259 and performs a local virtual-interface handoff; actual transport destination/direction remains unresolved. Adapter `sub_141EDF2E0` delegates to serialization, not an established handler.
- Resolved both inner connection-request writer and reader adapters. The writer emits two four-byte little-endian lengths. The reader checks signed native lengths and available bytes; its convenience wrapper maps read failure to empty strings. First-string JSON parsing and second-string parser delegation are documented, with verification semantics unresolved.
- Documented skin, cape, animation, persona, tint, trust, identity, device and platform JSON fields with evidence tables and illustrative JavaScript. Assembly confirms float-to-double `Frames` and exact validator key `PersonaPieces`, correcting a misleading decompiler rendering.
- Traced image validation through `sub_143564FF0`: JSON type checks, padded standard Base64 round-trip equality, encoded size at most 10 MiB and divisible by four, decoded cap 64 MiB, dimensions at most 4096 each, and decoded byte count `width * height * 4` for nonempty images. Observed callers permit the all-zero empty case. Pixel channel order and live server policy remain UNKNOWN.
- Traced NetherNet signaling constructors and local send/result control flow in `sub_1422FBFF0`, including peer lookup and asynchronous error/result branches. Qualified preserved endpoint/framing/crypto notes pending executable-path re-audit.
- Added function/prototype, structure, serialization and architecture indexes. Recorded 17 core function entry patterns in addition to packet registrar patterns, with explicit masks and no uniqueness/stability claim. Full assembly captures check actual page lengths where specified; truncated captures are identified in the evidence ledger.

Key functions include `sub_145225120` (Login reader), `sub_140E014E0` (inner request parser), `sub_140E01A50` (inner writer), `sub_140E07AC0` (skin JSON), `sub_140E16830` (identity/device JSON), `sub_140E09690` (request validation), `sub_143564FF0` (image validation), `sub_141DC6360` (Base64) and `sub_1422FBFF0` (signaling send path). VAs, provisional RVAs, signatures, parameters and evidence links are in [Functions/Index.md](Functions/Index.md).

UNKNOWN: most packet layouts/handlers, wire ID/header encoding, general packet factory/dispatch, connection-state transitions, authenticated identity/signature policy, signing/parser callees, NetherNet transport backend/handshake/reliability/framing, batch compression and encryption, server-side handling and live interoperability. This documentation is partial binary research; page counts do not establish protocol completeness.

Original documents were backed up under [Evidence/Backups/2026-12-17-start](Evidence/Backups/2026-12-17-start/) and [Evidence/Backups/2026-12-17-login-pass](Evidence/Backups/2026-12-17-login-pass/). New technical captures are Markdown with fenced JSON. No `RealIntel` outputs or IDB symbol/type changes were made.

Local artifact checks passed: no broken relative Markdown links, 244 unique registry entries/pages, all 17 core byte patterns matched to their IDA captures, and syntax/behavior checks for the three illustrative JavaScript snippets. Two incomplete registrar captures were detected, retained and explicitly superseded by checked complete assembly. [Verification scope and results](Evidence/documentation-checks.md). No live authenticated server or Realm test was performed.

## Next steps
1. Resolve packet header decode, factory selection and dispatcher-to-handler edges; establish direction/state from actual callers. Prioritize Login and RequestNetworkSettings.
2. Resolve concrete outer Login writer implementations and mode `3`/`4`/`5` conversion schemas; retain the distinction between outer VarUInt and inner LE32 lengths.
3. Follow `sub_146316450`, `sub_1463182B0`, `sub_1451E5750` and the interface at `sub_143EE2E40`'s context `+128` for token parsing/signing, extra claims, identity provenance and actual packet delivery. Keep source diagnostic signatures separate from machine ABI.
4. Trace remaining skin validation/coercions, persona/tint enum mappings, geometry/resource schemas, profile-hash production and trust-state provenance. Do not infer pixel channel order from byte count.
5. Resolve signaling conversion backends selected through `sub_142C7DEA0`; follow `sub_1423720E0`, its transport calls and callbacks into peer/session state. Re-audit historical endpoints, channels, discovery, compression and encryption before promoting those claims.
6. Expand individual packet reader/writer evidence systematically and verify independent image metadata/base/hash. Update this progress report as findings change.
