# Concrete sender documentation checks

Generated 2026-12-18. Database `Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`.

Verified static conclusion: setup installs sender table `0x1503BBC40` at primary provider `+0x200`; slot `+0x10` is `sub_142B4E750`. Conditional serialization reaches a matched connection entry's `+0x118` interface, slot `+8`. Its concrete transport implementation remains UNKNOWN.

Run `python Evidence/verify-sender-proof.py` from the Proof directory. The verifier reads saved captures and updates this report; it does not execute the analyzed binary or modify IDA.

| Check | Result |
| --- | --- |
| Complete assembly | PASS: 6 functions; 886 actual instructions; declared counts, unique addresses and done cursors agree |
| Installation and pointer flow | PASS: 264 bounded instructions; output/spill and setup searches; bundle +0x18 and secondary +0x160 = primary +0x200 verified; 300-match navigation query remains partial |
| Concrete tables and selector | PASS: secondary setup slot and sender +0x10/+0x20/+0x38/+0x48 pointers resolve; byte-selector branches agree with complete assembly |
| Header, payload and connection boundary | PASS: distinct N+0x20/N+0x18 routing bases; shifts 10/12; header +0x60 and packet +0x28; matched-entry +0x118 / slot +8 confirmed |
| AMD64 pattern | PASS: 32 fixed dispatcher bytes agree with IDA; displacement/partial-instruction and stability limits documented |
| Capture limits | PASS: 16 JSON artifacts parse; 10/4768 setup assembly and truncated setup pseudocode excluded as complete evidence |
| Preserved artifacts | PASS: 10 documentation backups; 244 unique registry packet pages; central 21-pattern inventory retained |
| Current Markdown links | PASS: 513 documents including this report; zero missing local targets; historical backup links excluded |

These checks establish artifact consistency and cited operations. They do not prove live execution/delivery, source class declarations, full setup control flow, exclusive ownership, absence of later replacement, authenticated server behavior, exact stream encoding or cross-build pattern stability.

The incomplete setup assembly attempt and pseudocode are retained and explicitly marked. No IDB mutation, analyzed-binary execution or RealIntel write was performed.
