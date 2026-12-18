# Dispatch follow-up documentation checks

Database: `Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`. Generated 2026-12-17 from local saved captures. Image base remains provisional.

These are artifact-integrity checks. No binary execution, live server/Realm exchange, authenticated login, cryptographic-policy test or runtime handler-registration test was performed.

| Check | Result |
| --- | --- |
| Complete assembly captures | PASS: 8 functions; 13935 instructions; page lengths/cursors/done agree |
| Small complete functions | PASS: dispatch adapter 31 instructions; concrete input primitive 111 |
| Code entry patterns | PASS: 21 / 21 match saved IDA bytes; each has 32 fixed bytes |
| Table and switch arithmetic | PASS: Login wrapper/reader, dispatch object/adapter, server slot and case-1 target agree |
| Factory capture scope | PASS: 243 explicit unique pseudocode case labels; case 1 calls Login constructor |
| Follow-up capture JSON | PASS: 55 parse successfully; 4 contain explicit pseudocode truncation markers |
| New JavaScript example | PASS: Node syntax check and representative selector/A/B example pass; no network test |
| Relative Markdown links | PASS: 448 current Markdown files checked; zero missing local targets; historical backups excluded |
| Packet inventory preserved | PASS: 244 registry pages with 244 unique registry IDs |
| Documentation backup | PASS: 9 original documents preserved before edits |

Explicitly truncated follow-up pseudocode captures (retained; do not treat as complete bodies):

- [delivery-function-141285b90.md](delivery-function-141285b90.md)
- [delivery-function-142af68d0.md](delivery-function-142af68d0.md)
- [delivery-function-142b6c910.md](delivery-function-142b6c910.md)
- [delivery-function-14793edc0.md](delivery-function-14793edc0.md)

Checked complete assembly supersedes those partial bodies only for the functions whose complete captures are listed in the evidence ledger. The factory has bounded branch assembly rather than a complete saved switch assembly. Other exploratory captures are not promoted to established delivery paths.

The same session observed all table pointers and code entry bytes through read-only IDA tools. Tests compare documentation with those captures; they do not independently confirm the executable image hash/base or cross-build stability.
