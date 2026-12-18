"""Verify saved IDA sender evidence. Does not connect to IDA or execute the binary."""

import json
from pathlib import Path
import re
from urllib.parse import unquote


EVIDENCE = Path(__file__).resolve().parent
ROOT = EVIDENCE.parent
REPORT = EVIDENCE / "sender-documentation-checks.md"
checks = []


def capture(name):
    text = (EVIDENCE / name).read_text(encoding="utf-8-sig")
    match = re.search(r"```json\s*(.*?)\s*```", text, re.S)
    assert match, name
    return json.loads(match.group(1))


def record(name, detail):
    checks.append((name, detail))
    print(f"PASS {name}: {detail}")


def checked_assembly(item, count):
    lines = item["asm"]["lines"]
    assert len(lines) == item["instruction_count"] == item["total_instructions"] == count
    assert item["cursor"]["done"] and not item["cursor"].get("cancelled")
    result = {int(line["addr"], 16): line["instruction"] for line in lines}
    assert len(result) == count
    return result


def checked_range(item, count):
    assert len(item["matches"]) == item["count"] == count
    assert item["cursor"]["done"] and not item["cursor"].get("cancelled")
    assert not item.get("truncated") and not item.get("error")
    result = {int(line["addr"], 16): line["disasm"] for line in item["matches"]}
    assert len(result) == count
    return result


slot = capture("provider-sender-slot-142b4e750.md")
dispatch = checked_assembly(slot["assembly"], 14)
branches = capture("provider-sender-dispatch-branches.md")
zero, one = [checked_assembly(a, n) for a, n in zip(branches["assembly"], [136, 119])]
routing = capture("provider-sender-packet-routing.md")
vector, single = [checked_assembly(a, n) for a, n in zip(routing["assembly"], [161, 276])]
handoff = checked_assembly(capture("provider-sender-connection-handoff-assembly.md"), 180)
assert len(branches["assembly"]) == len(routing["assembly"]) == 2
record("Complete assembly", "6 functions; 886 actual instructions; declared counts, unique addresses and done cursors agree")

install = capture("provider-sender-installation-assembly.md")
creator, prefix, move = [checked_range(a, n) for a, n in zip(install["assembly"]["result"], [178, 27, 11])]
assert len(install["assembly"]["result"]) == 3
provenance = capture("provider-sender-register-provenance.md")
entry = checked_range(provenance[1]["result"][0], 22)
construction = checked_range(provenance[1]["result"][1], 26)
assert entry[0x1411C0EB3] == "mov rbx, rdx"
assert construction[0x1411C1A9D] == "call sub_14793EDC0"
assert construction[0x1411C1AA3] == "mov [rbx], r12"
assert creator[0x1411C1EE7] == "mov r14d, 0A0h"
assert creator[0x1411C1EED] == "add r14, [rbx]"
assert creator[0x1411C2020] == "mov edx, 68h ; 'h'"
assert creator[0x1411C209C] == "lea rax, off_1503BBC40"
assert creator[0x1411C20A3] == "mov [rcx], rax"
assert creator[0x1411C20AA] == "mov byte ptr [rcx+28h], 0"
assert creator[0x1411C20C2] == "mov [rbp+310h+var_340], rcx"
assert creator[0x1411C220B] == "lea rdx, [rbp+310h+var_358]"
assert creator[0x1411C220F] == "mov rcx, r14"
assert 0x358 - 0x340 == 0x18 and 0xA0 + 0x160 == 0x200
assert prefix[0x147942FFD] == "mov [rbp+770h+var_70], rdx"
assert prefix[0x147943004] == "mov rsi, rcx"
assert prefix[0x14794303E] == "lea rax, [rsi-0A0h]"
assert move[0x147943616] == "mov rax, [rcx+18h]"
assert move[0x14794361A] == "mov qword ptr [rcx+18h], 0"
assert move[0x147943629] == "mov [rsi+160h], rax"
assert move[0x147943638] == "mov rax, [rax]"
assert move[0x14794363B] == "mov edx, 1"
assert move[0x147943640] == "call cs:__guard_dispatch_icall_fptr"
assert provenance[0]["cursor"]["done"] and len(provenance[0]["hits"]) == provenance[0]["n"] == 5
for name, expected in [("provider-sender-creator-output-search.md", 3), ("provider-sender-output-spill-search.md", 2)]:
    query = capture(name)
    assert query["cursor"]["done"] and len(query["hits"]) == query["n"] == expected
assert capture("provider-sender-output-spill-search.md")["hits"][0]["addr"] == "0x1411c1dbb"
assert capture("provider-sender-output-spill-search.md")["hits"][1]["addr"] == "0x1411c1e5c"
assert len(provenance[1]["result"][2]["matches"]) == 300
assert provenance[1]["result"][2]["cursor"]["next"] == 300
record("Installation and pointer flow", "264 bounded instructions; output/spill and setup searches; bundle +0x18 and secondary +0x160 = primary +0x200 verified; 300-match navigation query remains partial")

memory = {}
for region in install["tables"]["result"]:
    address = int(region["addr"], 16)
    raw = bytes(int(b, 16) for b in region["data"].split())
    memory.update({address + i: b for i, b in enumerate(raw)})


def ptr(address):
    return int.from_bytes(bytes(memory[address + i] for i in range(8)), "little")


assert ptr(0x1505B3E58) == 0x147942FD0
assert ptr(0x1503BBC50) == 0x142B4E750
assert ptr(0x1503BBC60) == 0x142B4EF20
assert ptr(0x1503BBC88) == 0x142B4F1C0
assert ptr(0x1503BBC78) == 0x142B4EC90
assert dispatch[0x142B4E754] == "movzx r8d, byte ptr [rcx+28h]"
assert dispatch[0x142B4E75E] == "mov eax, 48h ; 'H'"
assert dispatch[0x142B4E76E] == "mov eax, 20h ; ' '"
assert dispatch[0x142B4E776] == "mov rax, [r8+rax]"
assert dispatch[0x142B4E785] == "jmp r8"
assert zero[0x142B4EF4A] == "mov [rdx+10h], al"
assert zero[0x142B4EF6A] == "mov rdi, [rcx+20h]"
assert zero[0x142B4F145] == "add rdi, 20h ; ' '"
assert zero[0x142B4F15A] == "call sub_142B4E820"
assert one[0x142B4F36C] == "mov rax, [rax+38h]"
record("Concrete tables and selector", "secondary setup slot and sender +0x10/+0x20/+0x38/+0x48 pointers resolve; byte-selector branches agree with complete assembly")

assert single[0x142B4E9FA] == "lea r13, [rbx+190h]"
assert single[0x142B4EA04] == "shl ecx, 0Ah"
assert single[0x142B4EA07] == "shl r14d, 0Ch"
assert single[0x142B4EA0E] == "or r14d, eax"
assert single[0x142B4EA15] == "mov rax, [rax+60h]"
assert single[0x142B4EA33] == "mov rax, [rax+28h]"
assert single[0x142B4EA3A] == "mov rdx, r13"
assert single[0x142B4EA3D] == "mov r8, r15"
assert single[0x142B4EA40] == "mov r9, r12"
assert vector[0x142B4EE31] == "lea r14, [r15+1A8h]"
assert vector[0x142B4EE50] == "mov rax, [rax+28h]"
assert vector[0x142B4EE70] == "lea rcx, [r15+18h]"
assert handoff[0x142B71514] == "cmp byte ptr [r14+199h], 0"
assert handoff[0x142B7151E] == "mov rcx, [r14+118h]"
assert handoff[0x142B7152A] == "mov r8d, [rdi+0Ch]"
assert handoff[0x142B7152E] == "mov r9d, [rdi+28h]"
assert handoff[0x142B71535] == "mov rax, [rax+8]"
assert handoff[0x142B71554] == "jmp r10"
record("Header, payload and connection boundary", "distinct N+0x20/N+0x18 routing bases; shifts 10/12; header +0x60 and packet +0x28; matched-entry +0x118 / slot +8 confirmed")

doc = (ROOT / "Login" / "Sender.md").read_text(encoding="utf-8")
pattern = bytes.fromhex(re.search(r"```text\n([0-9A-F ]+)\n```", doc).group(1))
raw = capture("provider-sender-entry-bytes.md")["result"][0]["data"]
assert len(pattern) == 32 and pattern == bytes(int(b, 16) for b in raw.split())
assert "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx" in doc
record("AMD64 pattern", "32 fixed dispatcher bytes agree with IDA; displacement/partial-instruction and stability limits documented")

truncated = capture("provider-setup-truncated-assembly.md")
assert truncated["instruction_count"] == 4768 and len(truncated["asm"]["lines"]) == 10
assert "[106234 chars total]" in capture("provider-initialization-147942fd0.md")["code"]
for name in ["provider-setup-truncated-assembly.md", "provider-initialization-147942fd0.md"]:
    assert "INCOMPLETE" in (EVIDENCE / name).read_text(encoding="utf-8")
captures = list(EVIDENCE.glob("provider-sender-*.md")) + [EVIDENCE / "provider-setup-truncated-assembly.md", EVIDENCE / "provider-initialization-147942fd0.md"]
for path in captures:
    capture(path.name)
record("Capture limits", f"{len(captures)} JSON artifacts parse; 10/4768 setup assembly and truncated setup pseudocode excluded as complete evidence")

assert len(list((EVIDENCE / "Backups" / "2026-12-18-sender-pass").rglob("*.md"))) == 10
ids = []
for path in (ROOT / "Packets").glob("*.md"):
    match = re.search(r"\| Registry ID \| (\d+)", path.read_text(encoding="utf-8-sig"))
    if match:
        ids.append(int(match.group(1)))
assert len(ids) == len(set(ids)) == 244
central = (ROOT / "Functions" / "BytePatterns.md").read_text(encoding="utf-8-sig")
assert len(re.findall(r"\| `0x[0-9A-Fa-f]+` \| `[0-9A-Fa-f ]+` \|", central)) == 21
record("Preserved artifacts", "10 documentation backups; 244 unique registry packet pages; central 21-pattern inventory retained")

files = [p for p in ROOT.rglob("*.md") if "Backups" not in p.relative_to(ROOT).parts]
broken = []
for path in files:
    for target in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", path.read_text(encoding="utf-8-sig")):
        target = target.strip().strip("<>")
        if re.match(r"^(https?://|mailto:|#)", target):
            continue
        target = unquote(target.split("#", 1)[0])
        resolved = (path.parent / target).resolve()
        if target and not resolved.exists() and resolved != REPORT:
            broken.append((str(path.relative_to(ROOT)), target))
assert not broken, broken[:20]
count = len(files) + (0 if REPORT.exists() else 1)
record("Current Markdown links", f"{count} documents including this report; zero missing local targets; historical backup links excluded")

lines = ["# Concrete sender documentation checks", "", "Generated 2026-12-18. Database `Windows Client 26.70.i64`, AMD64, IDA session `ab1c78d6`.", "",
         "Verified static conclusion: setup installs sender table `0x1503BBC40` at primary provider `+0x200`; slot `+0x10` is `sub_142B4E750`. Conditional serialization reaches a matched connection entry's `+0x118` interface, slot `+8`. Its concrete transport implementation remains UNKNOWN.", "",
         "Run `python Evidence/verify-sender-proof.py` from the Proof directory. The verifier reads saved captures and updates this report; it does not execute the analyzed binary or modify IDA.", "",
         "| Check | Result |", "| --- | --- |"]
lines.extend(f"| {name} | PASS: {detail} |" for name, detail in checks)
lines.extend(["", "These checks establish artifact consistency and cited operations. They do not prove live execution/delivery, source class declarations, full setup control flow, exclusive ownership, absence of later replacement, authenticated server behavior, exact stream encoding or cross-build pattern stability.", "",
              "The incomplete setup assembly attempt and pseudocode are retained and explicitly marked. No IDB mutation, analyzed-binary execution or RealIntel write was performed.", ""])
REPORT.write_text("\n".join(lines), encoding="utf-8")
print(f"WROTE {REPORT}")
