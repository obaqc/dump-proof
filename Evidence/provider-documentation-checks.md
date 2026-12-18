# Outgoing provider documentation checks

Generated 2026-12-18. IDA database: `Windows Client 26.70.i64`, AMD64, session `ab1c78d6`; provisional image base `0x140000000`.

Conclusion verified against saved static evidence: the creator-installed callable passes its primary provider in the first word of the allocation function's third-argument bundle. Provider slot `+0x840` resolves to getter `sub_1479720D0`, returning member `+0x200`. The member's concrete pointee, send target and runtime transport remain UNKNOWN.

| Check | Result |
| --- | --- |
| Complete assembly | PASS: 5 functions; 422 actual instructions; declared counts, unique addresses and done cursors agree |
| Callable installation and transfer | PASS: 88 bounded instructions; stack offset 0x118, provider member 0x140 and capture move +8 agree |
| Provider identity and third argument | PASS: original provider stored in argument bundle; rcx/rdx/r8 setup, allocation entry, getter call and provider table installation match saved instructions |
| Secondary caller object base | PASS: 80 scoped instructions; constructor installs secondary table at +0xA0, caller adjusts -0xA0 and passes primary provider to invoker |
| Callable/provider table bytes | PASS: move, cleanup and invocation pointers; provider slot +0x840 arithmetic; duplicate byte captures agree |
| AMD64 entry pattern | PASS: 32 fixed bytes of sub_147952F40 match saved IDA bytes; exact mask and stability limits documented |
| Capture integrity and limits | PASS: 24 JSON captures parse; provider constructor pseudocode complete at 41,520 characters; 2 captures retain explicit allocation-pseudocode truncation |
| Preserved artifacts | PASS: 7 pre-edit documentation backups; 244 unique registry packet pages; central 21-pattern inventory retained |
| Current documentation links | PASS: 497 current Markdown files including this report; zero missing local targets; reviewed new headings contain content |

Captures with explicit allocation-pseudocode truncation:

- [provider-allocation-decompile-attempt.md](provider-allocation-decompile-attempt.md)
- [provider-callable-identity-assembly.md](provider-callable-identity-assembly.md)

Complete new assembly: `sub_147952F40` 195; `sub_147979D30` 198; `sub_1408AC860` 3; `sub_141285B30` 24; `sub_1479720D0` 2 instructions. Scoped installation/construction/transfer ranges: 56 / 17 / 15 instructions. Prior complete assembly supplies the allocation entry, provider table installation and downstream context provenance.

An additional 80 scoped caller instructions and secondary-interface table bytes verify that sub_147953200 receives provider +0xA0, adjusts to its primary base and passes that provider to the invoker.

The report checks artifact consistency and the cited register/table operations. It does not test live packet delivery, exclusive object identity across all creator paths, absence of later replacement, authentication, server registration, or cross-build pattern stability. Initial unvalidated byte-search filtering is explicitly excluded as absence evidence. No binary execution, IDB mutation or RealIntel write was performed.
