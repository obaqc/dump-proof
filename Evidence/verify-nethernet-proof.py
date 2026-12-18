"""Verify saved NetherNet evidence and documentation; never executes Minecraft.

Run from any directory: python Evidence/verify-nethernet-proof.py
The generated report covers saved artifacts, not runtime interoperability.
"""

from __future__ import annotations

import collections
import json
from pathlib import Path
import re
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "Evidence"
REPORT = EVIDENCE / "nethernet-expansion-checks.md"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def capture(path: Path) -> dict:
    blocks = re.findall(r"```json\s*\n(.*?)\n```", path.read_text(encoding="utf-8"), re.S)
    require(len(blocks) == 1, f"Expected one JSON capture: {path.name}")
    value = json.loads(blocks[0])
    require(isinstance(value, dict), f"Expected capture object: {path.name}")
    require(not value.get("error"), f"Failed capture: {path.name}: {value.get('error')}")
    return value


paths = sorted(EVIDENCE.glob("nethernet-expanded-*.md")) + sorted(
    EVIDENCE.glob("nethernet-resumed-*.md")
)
captures = {p.name: capture(p) for p in paths}
groups: dict[tuple[str, str], list[tuple[int, dict, str]]] = collections.defaultdict(list)
truncated = []
instructions: dict[int, str] = {}
assembly_pages = 0
empty_pages = []
for filename, data in captures.items():
    code = data.get("code", "") or ""
    if re.search(r"\[\s*\d+ chars total\s*\]|truncated", code, re.I):
        truncated.append(filename)
    match = re.fullmatch(r"nethernet-(expanded|resumed)-assembly-([a-f0-9]+)-(\d+)\.md", filename)
    if not match:
        continue
    series, address, offset_text = match.groups()
    offset = int(offset_text)
    lines = data.get("asm", {}).get("lines", [])
    require(len(lines) == data.get("instruction_count"), f"Count mismatch: {filename}")
    total = data.get("total_instructions")
    require(isinstance(total, int), f"Missing total: {filename}")
    if not lines:
        require(offset >= total and data.get("cursor", {}).get("done"), f"Unexpected empty page: {filename}")
        empty_pages.append(filename)
        continue
    assembly_pages += 1
    require(offset < total, f"Page past end: {filename}")
    addresses = [int(line["addr"], 16) for line in lines]
    require(addresses == sorted(set(addresses)), f"Repeated or unordered instructions: {filename}")
    for line, address_int in zip(lines, addresses):
        previous = instructions.get(address_int)
        require(previous is None or previous == line["instruction"], f"Conflicting saved instruction at {address_int:#x}")
        instructions[address_int] = line["instruction"]
    groups[(series, address)].append((offset, data, filename))

complete = {}
partial = []
for (series, address), pages in sorted(groups.items()):
    pages.sort(key=lambda item: item[0])
    end = 0
    totals = set()
    for offset, data, filename in pages:
        require(offset == end, f"Gap/overlap in {series} {address}: expected {end}, got {offset}")
        end += len(data["asm"]["lines"])
        totals.add(data["total_instructions"])
        cursor = data.get("cursor", {})
        if end < data["total_instructions"]:
            require(cursor.get("next") == end, f"Bad continuation cursor: {filename}")
        else:
            require(cursor.get("done") is True, f"Missing final cursor: {filename}")
    require(len(totals) == 1, f"Inconsistent totals: {series} {address}")
    total = totals.pop()
    if end != total:
        partial.append((series, address, end, total))
        continue
    require(address not in complete, f"Duplicate complete capture series: {address}")
    complete[address] = (series, total, len(pages))

require(partial == [("expanded", "1429a6370", 240, 1503)], f"Unexpected partial capture: {partial}")
require(empty_pages == ["nethernet-expanded-assembly-1429ad2f0-240.md"], f"Unexpected empty pages: {empty_pages}")
expected = {
    "142371ea0": 131, "1423720e0": 986, "142963f50": 23,
    "142965e70": 1276, "14296a6a0": 118, "142974550": 1944,
    "1429770f0": 218, "142977420": 139, "142977630": 281,
    "142982800": 316, "142982c80": 224, "1429845a0": 110,
    "14298a060": 143, "14298a2e0": 142, "14298a6d0": 113,
    "14298a870": 101, "14298acd0": 153, "14298af20": 313,
    "14298b390": 30, "1429ad2f0": 220, "1429ad6a0": 189,
    "1429a6370": 1503, "1429641a0": 25, "14296cc60": 247,
    "142963fc0": 140, "142967ce0": 200, "142968060": 142,
    "1429683b0": 140, "142970920": 1739, "1429a80b0": 886,
}
require(set(expected) == set(complete), "Complete-function inventory changed; inspect before updating verifier")
for address, count in expected.items():
    require(complete[address][1] == count, f"Unexpected function count: {address}")

# Values, field bases and calls used in the interpretive pages.
instruction_checks = {
    0x1429A63C3: "cmp rax, 2",
    0x1429641AB: "mov dword ptr [rcx], 4002Ch",
    0x142967D9C: "mov r8d, 8",
    0x142967DA5: "call sub_14005B840",
    0x142968191: "call sub_140072BA0",
    0x1429A77D6: "sub [rsi+338h], rax",
    0x1429A8715: "cmp rax, 1F4h",
    0x1429A872C: "imul rax, 0F4240h",
    0x14298A8C6: "mov [rax+rcx], r14b",
}
for address, text in instruction_checks.items():
    require(instructions.get(address) == text, f"Instruction mismatch {address:#x}: {instructions.get(address)!r}")

scoped = captures["nethernet-resumed-lan-retry-scoped.md"]["result"]
for query in scoped:
    mismatches = [i for i, item in enumerate(query["matches"])
                  if instructions.get(int(item["addr"], 16)) != item["disasm"]]
    require(mismatches == [0], "Scoped sample's documented initial-entry mismatch changed")

all_asm = "\n".join(instructions.values())
for token in ["40001h", "0B2D05E00h", "5F5E100h", "15559h"]:
    require(token in all_asm, f"Missing key limit/deadline instruction: {token}")


def raw_regions(filename: str) -> dict[int, bytes]:
    regions = {}
    for region in captures[filename]["result"]:
        require(not region.get("error") and region.get("data"), f"Bad byte region: {filename}")
        regions[int(region["addr"], 16)] = bytes(int(x, 16) for x in region["data"].split())
    return regions


digest = raw_regions("nethernet-resumed-crypto-descriptors.md")[0x1500D9BE0]
require(int.from_bytes(digest[:4], "little") == 672, "Digest type")
require(int.from_bytes(digest[8:12], "little") == 32, "Digest size")
ciphers = raw_regions("nethernet-resumed-cipher-descriptors.md")
for region in ciphers.values():
    require([int.from_bytes(region[x:x+4], "little") for x in [0, 4, 8, 12]] == [426, 16, 32, 0], "Cipher descriptor fields")
names = raw_regions("nethernet-resumed-crypto-name-table.md")
require(int.from_bytes(names[0x1500DF590 + 672 * 40][:8], "little") == 0x150B2AE15, "SHA256 name entry")
require(int.from_bytes(names[0x1500DF590 + 426 * 40][:8], "little") == 0x150B218EE, "AES name entry")
name_bytes = raw_regions("nethernet-resumed-crypto-name-bytes.md")
require(name_bytes[0x150B2AE15].split(b"\0")[0] == b"SHA256", "SHA256 name bytes")
require(name_bytes[0x150B218EE].split(b"\0")[0] == b"AES-256-ECB", "AES name bytes")
provider = raw_regions("nethernet-resumed-lan-provider-tables.md")[0x1503B2D80]
for offset, target in {0x28: 0x142967FD0, 0x30: 0x142968270, 0x38: 0x142968300, 0x48: 0x1429685D0}.items():
    require(int.from_bytes(provider[offset:offset+8], "little") == target, f"Socket table +{offset:#x}")
require(0x110 + 0x118 == 0x228 and 0x110 + 0x210 == 0x320, "Adapter base arithmetic")
require(0x118 + 0xE8 == 0x200 and 0x210 + 0xE8 == 0x2F8, "Channel member arithmetic")

survey = captures["nethernet-resumed-survey.md"]["metadata"]
require(survey["module"] == "Minecraft.Windows.exe" and survey["arch"] == "64", "Database module/architecture")
require(survey["base_address"] == "0x140000000", "Database base")
registry = re.findall(r"^\| (\d+) \|", (ROOT / "Packets/Index.md").read_text(encoding="utf-8"), re.M)
require(len(registry) == len(set(registry)) == 244, "Application registry inventory")
record_names = ["request", "response", "signal", "reliable", "ack"]
for name in record_names:
    require((ROOT / f"Packets/nethernet-lan-{name}.md").is_file(), f"Missing individual record page: {name}")
backup = EVIDENCE / "Backups/2026-12-18-nethernet-resume"
require(len(list(backup.rglob("*.md"))) == 13, "Expected 13 pre-edit backups")
require(len(list((ROOT / "NetherNet").glob("*.md"))) == 8, "Expected eight NetherNet pages")

rows = [
    "# NetherNet expansion: artifact verification",
    "",
    "2026-12-18. Reproduce: `python Evidence/verify-nethernet-proof.py`.",
    "",
    "The checks validate saved IDA captures, cited operations, byte/name-table arithmetic and documentation targets. They do not execute the analyzed binary, authenticate a session or prove network interoperability.",
    "",
    "## Checked complete assembly",
    "",
    "| Function VA | Capture series | Instructions | Nonempty pages |",
    "| --- | --- | --- | --- |",
]
for address, (series, count, page_count) in sorted(complete.items()):
    rows.append(f"| `0x{address.upper()}` | {series} | {count:,} | {page_count} |")
total_instructions = sum(item[1] for item in complete.values())
rows.extend([
    "", f"**{len(complete)} complete functions; {total_instructions:,} instructions.** Actual instruction-array lengths match reported page counts, offsets are contiguous, totals agree and final cursors are done.",
    "", "## Explicit limits", "",
    "- Prior expanded LAN dispatcher capture: 240/1,503 instructions, superseded by the complete resumed series.",
    "- One empty out-of-range ordered-receive page is excluded; the offset-zero page already contains all 220 instructions.",
    "- Earlier scoped retry samples contain initial interior-instruction entries; complete resumed sender/retry functions supersede those sample entries.",
    "- Pseudocode-only functions and string/xref navigation are not counted as complete assembly investigations.",
    "- Truncated pseudocode captures: " + (", ".join(f"`{name}`" for name in truncated) or "none detected by marker scan") + ".",
    "- Public source types/enums, service schema/backend, channel creation options, identity-provider trust, LAN configuration defaults and final game-batch association remain open.",
    "- PKCS#7 default selection is INFERRED; the generic finalizer's fill branch is observed but full reset/init/provider-state selection is not audited.",
    "", "## Additional evidence checks", "",
    f"- Parsed {len(captures)} expanded/resumed fenced-JSON captures; checked {assembly_pages} nonempty assembly pages, including the superseded partial dispatcher page.",
    f"- Matched {len(instruction_checks)} exact critical instructions plus size/deadline constants in saved complete assembly.",
    "- Verified SHA256 descriptor type/output size, AES descriptors/type/block/key/IV sizes, numeric-object-name table stride/pointers, literal algorithm names and four socket wrapper table slots.",
    "- Verified session/multiplexer/adapter base arithmetic, 244 distinct application registry entries, five separate LAN record pages, eight NetherNet pages and thirteen pre-edit document backups.",
    "", "## Scope of changes", "",
    "All seven pre-existing NetherNet pages were expanded/reconciled; Discovery.md and five separate LAN record pages were added. README, Architecture, Packets/Index, Functions/Index, Structures/Index and Evidence/Index were updated. Historical recipes remain qualified; the common LAN protocol-version field and session adapter arithmetic were corrected.",
    "", "## Local links", "", "Checking current documentation targets…", "",
])
REPORT.write_text("\n".join(rows), encoding="utf-8")

markdown = [p for p in ROOT.rglob("*.md") if "Backups" not in p.parts and ".git" not in p.parts]
broken = []
link_count = 0
for path in markdown:
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"^```[^\n]*\n.*?^```[^\n]*$", "", text, flags=re.M | re.S)
    for match in re.finditer(r"!?\[[^\]\n]*\]\((<[^>]+>|[^)\n]+)\)", text):
        target = match.group(1).strip().strip("<>")
        if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
            continue
        target = unquote(target.split("#", 1)[0])
        if not target:
            continue
        link_count += 1
        if not (path.parent / target).exists():
            broken.append(f"{path.relative_to(ROOT)} -> {target}")
require(not broken, "Broken local links:\n" + "\n".join(broken))
result_text = f"PASS: {len(markdown)} current Markdown documents, {link_count} local link targets, zero missing targets. Historical backups are excluded because their copied relative links retain their original bases."
REPORT.write_text(REPORT.read_text(encoding="utf-8").replace("Checking current documentation targets…", result_text), encoding="utf-8")
print(json.dumps({
    "status": "PASS", "captures": len(captures), "complete_functions": len(complete),
    "complete_instructions": total_instructions, "nonempty_assembly_pages": assembly_pages,
    "exact_instruction_checks": len(instruction_checks), "markdown_documents": len(markdown),
    "local_links": link_count, "broken_links": len(broken),
    "application_registry_entries": len(registry), "lan_record_pages": len(record_names),
    "pre_edit_backups": 13, "report": str(REPORT.relative_to(ROOT)),
}, indent=2))
