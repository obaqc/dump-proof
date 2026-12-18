# Server Login handler table and constructor prefix

Windows Client 26.70.i64; AMD64; session ab1c78d6. Bounded constructor assembly; table-base association requires exact store.

```json
{
  "assembly": {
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
          "start": "0x14762F5F0",
          "end": "0x14762F790",
          "offset": 0,
          "count": 150,
          "max_scan_insns": 150,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x14762f5f0",
            "end": "0x14762f790"
          }
        ],
        "matches": [
          {
            "addr": "0x14762f5f0",
            "disasm": "push rbp"
          },
          {
            "addr": "0x14762f5f1",
            "disasm": "push r15"
          },
          {
            "addr": "0x14762f5f3",
            "disasm": "push r14"
          },
          {
            "addr": "0x14762f5f5",
            "disasm": "push r13"
          },
          {
            "addr": "0x14762f5f7",
            "disasm": "push r12"
          },
          {
            "addr": "0x14762f5f9",
            "disasm": "push rsi"
          },
          {
            "addr": "0x14762f5fa",
            "disasm": "push rdi"
          },
          {
            "addr": "0x14762f5fb",
            "disasm": "push rbx"
          },
          {
            "addr": "0x14762f5fc",
            "disasm": "sub rsp, 2D8h"
          },
          {
            "addr": "0x14762f603",
            "disasm": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "0x14762f60b",
            "disasm": "movaps [rbp+290h+var_50], xmm7"
          },
          {
            "addr": "0x14762f612",
            "disasm": "movaps [rbp+290h+var_60], xmm6"
          },
          {
            "addr": "0x14762f619",
            "disasm": "mov [rbp+290h+var_68], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "0x14762f624",
            "disasm": "mov rdi, r9"
          },
          {
            "addr": "0x14762f627",
            "disasm": "mov rbx, r8"
          },
          {
            "addr": "0x14762f62a",
            "disasm": "mov rsi, rdx"
          },
          {
            "addr": "0x14762f62d",
            "disasm": "mov r15, rcx"
          },
          {
            "addr": "0x14762f630",
            "disasm": "xorps xmm0, xmm0"
          },
          {
            "addr": "0x14762f633",
            "disasm": "movaps [rbp+290h+var_270], xmm0"
          },
          {
            "addr": "0x14762f637",
            "disasm": "movaps [rbp+290h+var_280], xmm0"
          },
          {
            "addr": "0x14762f63b",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x14762f642",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x14762f645",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x14762f649",
            "disasm": "mov edx, 20h ; ' '"
          },
          {
            "addr": "0x14762f64e",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x14762f654",
            "disasm": "nop"
          },
          {
            "addr": "0x14762f655",
            "disasm": "mov r14, rax"
          },
          {
            "addr": "0x14762f658",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x14762f65b",
            "disasm": "jz loc_147631C5B"
          },
          {
            "addr": "0x14762f661",
            "disasm": "mov qword ptr [rbp+290h+var_280], r14"
          },
          {
            "addr": "0x14762f665",
            "disasm": "mov qword ptr [rbp+290h+var_270], 14h"
          },
          {
            "addr": "0x14762f66d",
            "disasm": "mov qword ptr [rbp+290h+var_270+8], 1Fh"
          },
          {
            "addr": "0x14762f675",
            "disasm": "movups xmm0, cs:xmmword_1508505D4"
          },
          {
            "addr": "0x14762f67c",
            "disasm": "movups xmmword ptr [r14], xmm0"
          },
          {
            "addr": "0x14762f680",
            "disasm": "mov dword ptr [r14+10h], 72656C64h"
          },
          {
            "addr": "0x14762f688",
            "disasm": "mov byte ptr [r14+14h], 0"
          },
          {
            "addr": "0x14762f68d",
            "disasm": "lea rdx, [rbp+290h+var_280]"
          },
          {
            "addr": "0x14762f691",
            "disasm": "mov rcx, r15"
          },
          {
            "addr": "0x14762f694",
            "disasm": "call sub_141124640"
          },
          {
            "addr": "0x14762f699",
            "disasm": "nop"
          },
          {
            "addr": "0x14762f69a",
            "disasm": "lea rax, off_150270BF0"
          },
          {
            "addr": "0x14762f6a1",
            "disasm": "mov [rbp+290h+var_70], r15"
          },
          {
            "addr": "0x14762f6a8",
            "disasm": "mov [r15+10h], rax"
          },
          {
            "addr": "0x14762f6ac",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x14762f6b3",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x14762f6b6",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x14762f6ba",
            "disasm": "mov edx, 18h"
          },
          {
            "addr": "0x14762f6bf",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x14762f6c5",
            "disasm": "nop"
          },
          {
            "addr": "0x14762f6c6",
            "disasm": "mov r14, rax"
          },
          {
            "addr": "0x14762f6c9",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x14762f6cc",
            "disasm": "jz loc_147631C6B"
          },
          {
            "addr": "0x14762f6d2",
            "disasm": "mov rcx, [rbp+290h+var_70]"
          },
          {
            "addr": "0x14762f6d9",
            "disasm": "lea rax, [rcx+10h]"
          },
          {
            "addr": "0x14762f6dd",
            "disasm": "mov [rbp+290h+var_258], rax"
          },
          {
            "addr": "0x14762f6e1",
            "disasm": "mov r13, 100000001h"
          },
          {
            "addr": "0x14762f6eb",
            "disasm": "mov [r14+8], r13"
          },
          {
            "addr": "0x14762f6ef",
            "disasm": "lea r12, off_150270C00"
          },
          {
            "addr": "0x14762f6f6",
            "disasm": "mov [r14], r12"
          },
          {
            "addr": "0x14762f6f9",
            "disasm": "mov rax, r14"
          },
          {
            "addr": "0x14762f6fc",
            "disasm": "add rax, 10h"
          },
          {
            "addr": "0x14762f700",
            "disasm": "mov byte ptr [r14+10h], 1"
          },
          {
            "addr": "0x14762f705",
            "disasm": "mov [rcx+18h], rax"
          },
          {
            "addr": "0x14762f709",
            "disasm": "mov [rcx+20h], r14"
          },
          {
            "addr": "0x14762f70d",
            "disasm": "lea rax, [rcx+30h]"
          },
          {
            "addr": "0x14762f711",
            "disasm": "mov [rbp+290h+var_250], rax"
          },
          {
            "addr": "0x14762f715",
            "disasm": "mov qword ptr [rcx+38h], 0"
          },
          {
            "addr": "0x14762f71d",
            "disasm": "lea rax, [rcx+40h]"
          },
          {
            "addr": "0x14762f721",
            "disasm": "mov [rbp+290h+var_248], rax"
          },
          {
            "addr": "0x14762f725",
            "disasm": "mov qword ptr [rcx+48h], 0"
          },
          {
            "addr": "0x14762f72d",
            "disasm": "lea rax, off_1505A5A50"
          },
          {
            "addr": "0x14762f734",
            "disasm": "mov [rcx], rax"
          },
          {
            "addr": "0x14762f737",
            "disasm": "lea rax, off_1505A5A80"
          },
          {
            "addr": "0x14762f73e",
            "disasm": "mov [rcx+10h], rax"
          },
          {
            "addr": "0x14762f742",
            "disasm": "lea rax, off_1505A62E0"
          },
          {
            "addr": "0x14762f749",
            "disasm": "mov [rcx+28h], rax"
          },
          {
            "addr": "0x14762f74d",
            "disasm": "lea rax, off_1505A63E0"
          },
          {
            "addr": "0x14762f754",
            "disasm": "mov [rcx+30h], rax"
          },
          {
            "addr": "0x14762f758",
            "disasm": "lea rax, off_1505A6410"
          },
          {
            "addr": "0x14762f75f",
            "disasm": "mov [rcx+40h], rax"
          },
          {
            "addr": "0x14762f763",
            "disasm": "lea rax, off_1505A6430"
          },
          {
            "addr": "0x14762f76a",
            "disasm": "mov [rcx+50h], rax"
          },
          {
            "addr": "0x14762f76e",
            "disasm": "mov dword ptr [rcx+58h], 0"
          },
          {
            "addr": "0x14762f775",
            "disasm": "xorps xmm0, xmm0"
          },
          {
            "addr": "0x14762f778",
            "disasm": "movups xmmword ptr [rcx+60h], xmm0"
          },
          {
            "addr": "0x14762f77c",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x14762f783",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x14762f786",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x14762f78a",
            "disasm": "mov edx, 0C8h"
          },
          {
            "addr": "0x14762f78f",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          }
        ],
        "count": 90,
        "cursor": {
          "done": true
        },
        "scanned": 90,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  },
  "bytes": {
    "result": [
      {
        "addr": "0x1505A62B8",
        "data": "0x20 0x65 0x64 0x47 0x1 0x0 0x0 0x0"
      },
      {
        "addr": "0x1505A5A80",
        "data": "0x20 0xe6 0x66 0x47 0x1 0x0 0x0 0x0 0x90 0x12 0x0 0x40 0x1 0x0 0x0 0x0"
      }
    ]
  },
  "xrefs": {
    "result": [
      {
        "target": "0x1505A5A80",
        "resolved_addr": "0x1505a5a80",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x14762f737",
            "from": "0x14762f737",
            "to": "0x1505a5a80",
            "type": "data",
            "fn": {
              "addr": "0x14762f5f0",
              "name": "sub_14762F5F0",
              "size": "0x2856"
            }
          },
          {
            "direction": "to",
            "addr": "0x14767939e",
            "from": "0x14767939e",
            "to": "0x1505a5a80",
            "type": "data",
            "fn": {
              "addr": "0x147679370",
              "name": "sub_147679370",
              "size": "0xe99"
            }
          }
        ],
        "next_offset": null,
        "total": 2,
        "error": null
      }
    ]
  }
}
```
