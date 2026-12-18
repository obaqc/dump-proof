# NetherNet resumed lan-retry-scoped

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

Capture limitation: the first entry in each of the three query ranges starts inside an instruction and disagrees with the complete function listing. These three initial entries are excluded as instruction evidence. Complete resumed assembly for `sub_142970920` and `sub_1429A80B0` supersedes this navigation sample; remaining aligned entries were compared against those captures.

```json
{
  "result": [
    {
      "query": {
        "mnem": null,
        "op0": null,
        "op1": null,
        "op2": null,
        "op_any": null,
        "func": null,
        "segment": null,
        "start": "0x1429A86F0",
        "end": "0x1429A8740",
        "offset": 0,
        "count": 40,
        "max_scan_insns": 50,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x1429a86f0",
          "end": "0x1429a8740"
        }
      ],
      "matches": [
        {
          "addr": "0x1429a86f0",
          "disasm": "imul rax, [rbp+130h+var_148], 70h ; 'p'"
        },
        {
          "addr": "0x1429a86f2",
          "disasm": "add rax, rcx"
        },
        {
          "addr": "0x1429a86f5",
          "disasm": "mov qword ptr [rbp+130h+var_B0+8], rax"
        },
        {
          "addr": "0x1429a86fc",
          "disasm": "mov rax, [rbp+130h+var_B8]"
        },
        {
          "addr": "0x1429a8700",
          "disasm": "add rax, rcx"
        },
        {
          "addr": "0x1429a8703",
          "disasm": "mov qword ptr [rbp+130h+var_A0], rax"
        },
        {
          "addr": "0x1429a870a",
          "disasm": "mov rax, [r12+0F8h]"
        },
        {
          "addr": "0x1429a8712",
          "disasm": "add rax, rax"
        },
        {
          "addr": "0x1429a8715",
          "disasm": "cmp rax, 1F4h"
        },
        {
          "addr": "0x1429a871b",
          "disasm": "mov ecx, 1F4h"
        },
        {
          "addr": "0x1429a8720",
          "disasm": "cmovge rax, rcx"
        },
        {
          "addr": "0x1429a8724",
          "disasm": "mov [r12+0F8h], rax"
        },
        {
          "addr": "0x1429a872c",
          "disasm": "imul rax, 0F4240h"
        },
        {
          "addr": "0x1429a8733",
          "disasm": "add rax, [rbp+130h+var_C0]"
        },
        {
          "addr": "0x1429a8737",
          "disasm": "mov [r12+0F0h], rax"
        },
        {
          "addr": "0x1429a873f",
          "disasm": "mov rax, [r12+10h]"
        }
      ],
      "count": 16,
      "cursor": {
        "done": true
      },
      "scanned": 16,
      "truncated": false,
      "next_start": null,
      "error": null
    },
    {
      "query": {
        "mnem": null,
        "op0": null,
        "op1": null,
        "op2": null,
        "op_any": null,
        "func": null,
        "segment": null,
        "start": "0x1429719E0",
        "end": "0x142971A15",
        "offset": 0,
        "count": 20,
        "max_scan_insns": 30,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x1429719e0",
          "end": "0x142971a15"
        }
      ],
      "matches": [
        {
          "addr": "0x1429719e0",
          "disasm": "lea r13, [rbp+370h+var_1F0]"
        },
        {
          "addr": "0x1429719e1",
          "disasm": "mov rcx, r13"
        },
        {
          "addr": "0x1429719e4",
          "disasm": "mov rdx, r12"
        },
        {
          "addr": "0x1429719e7",
          "disasm": "call sub_14006F440"
        },
        {
          "addr": "0x1429719ec",
          "disasm": "nop"
        },
        {
          "addr": "0x1429719ed",
          "disasm": "mov eax, 0B2D05E00h"
        },
        {
          "addr": "0x1429719f2",
          "disasm": "add rax, r15"
        },
        {
          "addr": "0x1429719f5",
          "disasm": "mov [rbp+370h+var_1A0], rax"
        },
        {
          "addr": "0x1429719fc",
          "disasm": "add r15, 5F5E100h"
        },
        {
          "addr": "0x142971a03",
          "disasm": "mov [rbp+370h+var_198], r15"
        },
        {
          "addr": "0x142971a0a",
          "disasm": "mov [rbp+370h+var_190], 64h ; 'd'"
        }
      ],
      "count": 11,
      "cursor": {
        "done": true
      },
      "scanned": 11,
      "truncated": false,
      "next_start": null,
      "error": null
    },
    {
      "query": {
        "mnem": null,
        "op0": null,
        "op1": null,
        "op2": null,
        "op_any": null,
        "func": null,
        "segment": null,
        "start": "0x142971650",
        "end": "0x142971780",
        "offset": 0,
        "count": 100,
        "max_scan_insns": 100,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x142971650",
          "end": "0x142971780"
        }
      ],
      "matches": [
        {
          "addr": "0x142971650",
          "disasm": "mov rax, qword ptr [rbp+370h+var_70]"
        },
        {
          "addr": "0x142971654",
          "disasm": "mov rdx, qword ptr [rbp+370h+var_60+8]"
        },
        {
          "addr": "0x14297165b",
          "disasm": "cmp rdx, 10h"
        },
        {
          "addr": "0x14297165f",
          "disasm": "lea rcx, [rbp+370h+var_70]"
        },
        {
          "addr": "0x142971666",
          "disasm": "mov r8, rcx"
        },
        {
          "addr": "0x142971669",
          "disasm": "cmovnb r8, rax"
        },
        {
          "addr": "0x14297166d",
          "disasm": "mov [r8], r13w"
        },
        {
          "addr": "0x142971671",
          "disasm": "mov word ptr [r8+2], 3"
        },
        {
          "addr": "0x142971678",
          "disasm": "cmp byte ptr [rbp+370h+var_90], 1"
        },
        {
          "addr": "0x14297167f",
          "disasm": "mov r9, [rbp+370h+var_A0]"
        },
        {
          "addr": "0x142971686",
          "disasm": "jnz loc_142972164"
        },
        {
          "addr": "0x14297168c",
          "disasm": "cmp rdx, 10h"
        },
        {
          "addr": "0x142971690",
          "disasm": "mov r8, rcx"
        },
        {
          "addr": "0x142971693",
          "disasm": "cmovnb r8, rax"
        },
        {
          "addr": "0x142971697",
          "disasm": "mov r10, [rbp+370h+var_50]"
        },
        {
          "addr": "0x14297169e",
          "disasm": "mov [r8+4], r10"
        },
        {
          "addr": "0x1429716a2",
          "disasm": "mov qword ptr [r8+0Ch], 1"
        },
        {
          "addr": "0x1429716aa",
          "disasm": "cmp [rbp+370h+var_42], 1"
        },
        {
          "addr": "0x1429716b1",
          "disasm": "jnz loc_142972177"
        },
        {
          "addr": "0x1429716b7",
          "disasm": "cmp rdx, 10h"
        },
        {
          "addr": "0x1429716bb",
          "disasm": "cmovnb rcx, rax"
        },
        {
          "addr": "0x1429716bf",
          "disasm": "mov rax, [rbp+370h+var_78]"
        },
        {
          "addr": "0x1429716c6",
          "disasm": "mov [rcx+14h], rax"
        },
        {
          "addr": "0x1429716ca",
          "disasm": "mov [rcx+1Ch], r12"
        },
        {
          "addr": "0x1429716ce",
          "disasm": "mov [rcx+24h], r9"
        },
        {
          "addr": "0x1429716d2",
          "disasm": "movups xmm0, [rbp+370h+var_70]"
        },
        {
          "addr": "0x1429716d9",
          "disasm": "movups xmm1, [rbp+370h+var_60]"
        },
        {
          "addr": "0x1429716e0",
          "disasm": "movaps [rbp+370h+var_100], xmm1"
        },
        {
          "addr": "0x1429716e7",
          "disasm": "movaps xmmword ptr [rbp+370h+var_110], xmm0"
        },
        {
          "addr": "0x1429716ee",
          "disasm": "lea r12, [rbp+370h+var_F0]"
        },
        {
          "addr": "0x1429716f5",
          "disasm": "lea rdx, [rbp+370h+var_3B8]"
        },
        {
          "addr": "0x1429716f9",
          "disasm": "mov rcx, r12"
        },
        {
          "addr": "0x1429716fc",
          "disasm": "call sub_14006F440"
        },
        {
          "addr": "0x142971701",
          "disasm": "nop"
        },
        {
          "addr": "0x142971702",
          "disasm": "mov r13, qword ptr [rbp+370h+var_100]"
        },
        {
          "addr": "0x142971709",
          "disasm": "mov rax, [rdi+200h]"
        },
        {
          "addr": "0x142971710",
          "disasm": "add rax, r13"
        },
        {
          "addr": "0x142971713",
          "disasm": "cmp rax, 40001h"
        },
        {
          "addr": "0x142971719",
          "disasm": "jb short loc_14297173A"
        },
        {
          "addr": "0x14297171b",
          "disasm": "mov dword ptr [rbp+370h+var_260], 77h ; 'w'"
        },
        {
          "addr": "0x142971725",
          "disasm": "lea rax, off_1502723F0"
        },
        {
          "addr": "0x14297172c",
          "disasm": "mov qword ptr [rbp+370h+var_260+8], rax"
        },
        {
          "addr": "0x142971733",
          "disasm": "mov al, 1"
        },
        {
          "addr": "0x142971735",
          "disasm": "jmp loc_142971C72"
        },
        {
          "addr": "0x14297173a",
          "disasm": "mov [rdi+200h], rax"
        },
        {
          "addr": "0x142971741",
          "disasm": "mov rax, [rbp+370h+var_50]"
        },
        {
          "addr": "0x142971748",
          "disasm": "mov qword ptr [rbp+370h+var_260], rax"
        },
        {
          "addr": "0x14297174f",
          "disasm": "mov rax, [rbp+370h+var_268]"
        },
        {
          "addr": "0x142971756",
          "disasm": "mov qword ptr [rbp+370h+var_260+8], rax"
        },
        {
          "addr": "0x14297175d",
          "disasm": "mov byte ptr [rbp+370h+var_250], 1"
        },
        {
          "addr": "0x142971764",
          "disasm": "mov eax, dword ptr [rbp+370h+var_80]"
        },
        {
          "addr": "0x14297176a",
          "disasm": "mov ecx, dword ptr [rbp+370h+var_80+3]"
        },
        {
          "addr": "0x142971770",
          "disasm": "mov dword ptr [rbp+370h+var_250+1], eax"
        },
        {
          "addr": "0x142971776",
          "disasm": "mov dword ptr [rbp+370h+var_250+4], ecx"
        },
        {
          "addr": "0x14297177c",
          "disasm": "mov rax, [rbp+370h+var_78]"
        }
      ],
      "count": 55,
      "cursor": {
        "done": true
      },
      "scanned": 55,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
