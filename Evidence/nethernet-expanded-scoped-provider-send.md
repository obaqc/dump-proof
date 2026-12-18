# Actual provider send before async response registration

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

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
        "start": "0x1422FCD45",
        "end": "0x1422FCDBC",
        "offset": 0,
        "count": 60,
        "max_scan_insns": 60,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x1422fcd45",
          "end": "0x1422fcdbc"
        }
      ],
      "matches": [
        {
          "addr": "0x1422fcd45",
          "disasm": "mov [rbp+820h+var_90], 1"
        },
        {
          "addr": "0x1422fcd4c",
          "disasm": "mov rax, [rbp+820h+var_1F0]"
        },
        {
          "addr": "0x1422fcd53",
          "disasm": "cmp [rbp+820h+var_1E8], 10h"
        },
        {
          "addr": "0x1422fcd5b",
          "disasm": "jb short loc_1422FCD64"
        },
        {
          "addr": "0x1422fcd5d",
          "disasm": "mov rbx, [rbp+820h+var_200]"
        },
        {
          "addr": "0x1422fcd64",
          "disasm": "mov qword ptr [rbp+820h+var_100], rbx"
        },
        {
          "addr": "0x1422fcd6b",
          "disasm": "mov qword ptr [rbp+820h+var_100+8], rax"
        },
        {
          "addr": "0x1422fcd72",
          "disasm": "lea rcx, [rbp+820h+var_70]"
        },
        {
          "addr": "0x1422fcd79",
          "disasm": "lea rdx, [rbp+820h+var_100]"
        },
        {
          "addr": "0x1422fcd80",
          "disasm": "call sub_140BA5540"
        },
        {
          "addr": "0x1422fcd85",
          "disasm": "nop"
        },
        {
          "addr": "0x1422fcd86",
          "disasm": "mov rax, [r14]"
        },
        {
          "addr": "0x1422fcd89",
          "disasm": "mov rax, [rax+10h]"
        },
        {
          "addr": "0x1422fcd8d",
          "disasm": "mov r10, cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x1422fcd94",
          "disasm": "lea rcx, [rbp+820h+var_160]"
        },
        {
          "addr": "0x1422fcd9b",
          "disasm": "mov [rsp+8A0h+Reserved], rcx"
        },
        {
          "addr": "0x1422fcda0",
          "disasm": "lea rdx, [rbp+820h+var_100]"
        },
        {
          "addr": "0x1422fcda7",
          "disasm": "lea r8, [rbp+820h+var_70]"
        },
        {
          "addr": "0x1422fcdae",
          "disasm": "lea r9, [rbp+820h+var_B0]"
        },
        {
          "addr": "0x1422fcdb5",
          "disasm": "mov rcx, r14"
        },
        {
          "addr": "0x1422fcdb8",
          "disasm": "call r10 ; _guard_dispatch_icall_nop"
        },
        {
          "addr": "0x1422fcdbb",
          "disasm": "nop"
        }
      ],
      "count": 22,
      "cursor": {
        "done": true
      },
      "scanned": 22,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
