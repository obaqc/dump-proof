# Provider secondary-interface caller identity

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Exact constructor installation is retained in delivery-assembly-14793edc0.md at 0x14793EF02.

```json
{
  "table": {
    "result": [
      {
        "addr": "0x1505B3E50",
        "data": "0x90 0x7b 0x97 0x47 0x1 0x0 0x0 0x0 0xd0 0x2f 0x94 0x47 0x1 0x0 0x0 0x0 0x90 0x63 0x95 0x47 0x1 0x0 0x0 0x0 0xc0 0x36 0xb2 0x42 0x1 0x0 0x0 0x0 0x70 0x83 0x94 0x47 0x1 0x0 0x0 0x0 0x0 0xcf 0x95 0x47 0x1 0x0 0x0 0x0 0x90 0x82 0x94 0x47 0x1 0x0 0x0 0x0 0xb0 0xe8 0x95 0x47 0x1 0x0 0x0 0x0"
      }
    ]
  },
  "xrefs": {
    "result": [
      {
        "target": "0x147953200",
        "resolved_addr": "0x147953200",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1505b3f20",
            "from": "0x1505b3f20",
            "to": "0x147953200",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c3d4bc",
            "from": "0x150c3d4bc",
            "to": "0x147953200",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x151fe95f0",
            "from": "0x151fe95f0",
            "to": "0x147953200",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x1541f2c70",
            "from": "0x1541f2c70",
            "to": "0x147953200",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 4,
        "error": null
      }
    ]
  },
  "callerSites": {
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
          "start": "0x147953640",
          "end": "0x147953680",
          "offset": 0,
          "count": 40,
          "max_scan_insns": 40,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x147953640",
            "end": "0x147953680"
          }
        ],
        "matches": [
          {
            "addr": "0x147953640",
            "disasm": "call _Mtx_unlock"
          },
          {
            "addr": "0x147953643",
            "disasm": "mov rax, [rdi]"
          },
          {
            "addr": "0x147953646",
            "disasm": "mov rax, [rax+3A8h]"
          },
          {
            "addr": "0x14795364d",
            "disasm": "mov rcx, rdi"
          },
          {
            "addr": "0x147953650",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x147953656",
            "disasm": "nop"
          },
          {
            "addr": "0x147953657",
            "disasm": "lea rdx, [rbp+190h+var_A0]"
          },
          {
            "addr": "0x14795365e",
            "disasm": "mov rcx, rax"
          },
          {
            "addr": "0x147953661",
            "disasm": "mov r8d, 1"
          },
          {
            "addr": "0x147953667",
            "disasm": "call sub_143F00B60"
          },
          {
            "addr": "0x14795366c",
            "disasm": "nop"
          },
          {
            "addr": "0x14795366d",
            "disasm": "lea r8, [rbp+190h+var_A0]"
          },
          {
            "addr": "0x147953674",
            "disasm": "mov rcx, rdi"
          },
          {
            "addr": "0x147953677",
            "disasm": "xor edx, edx"
          },
          {
            "addr": "0x147953679",
            "disasm": "call sub_147952F40"
          },
          {
            "addr": "0x14795367e",
            "disasm": "nop"
          },
          {
            "addr": "0x14795367f",
            "disasm": "mov rax, [rbp+190h+var_88]"
          }
        ],
        "count": 17,
        "cursor": {
          "done": true
        },
        "scanned": 17,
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
          "start": "0x147953770",
          "end": "0x1479537B0",
          "offset": 0,
          "count": 40,
          "max_scan_insns": 40,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x147953770",
            "end": "0x1479537b0"
          }
        ],
        "matches": [
          {
            "addr": "0x147953770",
            "disasm": "jnz loc_147953908"
          },
          {
            "addr": "0x147953775",
            "disasm": "mov rax, [rdi]"
          },
          {
            "addr": "0x147953778",
            "disasm": "mov rax, [rax+3A8h]"
          },
          {
            "addr": "0x14795377f",
            "disasm": "mov rcx, rdi"
          },
          {
            "addr": "0x147953782",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x147953788",
            "disasm": "nop"
          },
          {
            "addr": "0x147953789",
            "disasm": "lea rdx, [rbp+190h+var_A0]"
          },
          {
            "addr": "0x147953790",
            "disasm": "mov rcx, rax"
          },
          {
            "addr": "0x147953793",
            "disasm": "xor r8d, r8d"
          },
          {
            "addr": "0x147953796",
            "disasm": "call sub_143F00B60"
          },
          {
            "addr": "0x14795379b",
            "disasm": "nop"
          },
          {
            "addr": "0x14795379c",
            "disasm": "lea r8, [rbp+190h+var_A0]"
          },
          {
            "addr": "0x1479537a3",
            "disasm": "mov rcx, rdi"
          },
          {
            "addr": "0x1479537a6",
            "disasm": "mov edx, 2"
          },
          {
            "addr": "0x1479537ab",
            "disasm": "call sub_147952F40"
          }
        ],
        "count": 15,
        "cursor": {
          "done": true
        },
        "scanned": 15,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  }
}
```
