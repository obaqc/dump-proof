# Provider secondary caller primary-base adjustment

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Bounded assembly.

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
        "start": "0x1479532C0",
        "end": "0x1479532E0",
        "offset": 0,
        "count": 20,
        "max_scan_insns": 20,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x1479532c0",
          "end": "0x1479532e0"
        }
      ],
      "matches": [
        {
          "addr": "0x1479532c0",
          "disasm": "mov rax, [rcx]"
        },
        {
          "addr": "0x1479532c2",
          "disasm": "mov rax, [rax+4D8h]"
        },
        {
          "addr": "0x1479532c9",
          "disasm": "lea rdx, [rbp+190h+var_120]"
        },
        {
          "addr": "0x1479532cd",
          "disasm": "call cs:__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x1479532d3",
          "disasm": "nop"
        },
        {
          "addr": "0x1479532d4",
          "disasm": "lea rdi, [rbx-0A0h]"
        },
        {
          "addr": "0x1479532db",
          "disasm": "mov rax, qword ptr [rbp+190h+var_120]"
        },
        {
          "addr": "0x1479532df",
          "disasm": "test rax, rax"
        }
      ],
      "count": 8,
      "cursor": {
        "done": true
      },
      "scanned": 8,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
