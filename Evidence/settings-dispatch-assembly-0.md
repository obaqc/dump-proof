# RequestNetworkSettings dispatch assembly capture

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Offset 0; inspect cursor for completeness.

```json
{
  "pseudocode": {
    "addr": "0x142B97A40",
    "code": "__int64 sub_142B97A40()\n{\n  return _guard_dispatch_icall_fptr();\n}",
    "refs": [
      {
        "addr": "0x150cc7010",
        "name": "__guard_dispatch_icall_fptr"
      }
    ]
  },
  "assembly": {
    "addr": "0x142B97A40",
    "asm": {
      "name": "sub_142B97A40",
      "start_ea": "0x142b97a40",
      "segment": ".text",
      "lines": [
        {
          "addr": "142b97a40",
          "instruction": "mov rcx, r8",
          "label": "sub_142B97A40"
        },
        {
          "addr": "142b97a43",
          "instruction": "mov r8, [r9]"
        },
        {
          "addr": "142b97a46",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b97a49",
          "instruction": "mov rax, [rax+208h]"
        },
        {
          "addr": "142b97a50",
          "instruction": "mov r9, cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b97a57",
          "instruction": "jmp r9"
        }
      ]
    },
    "instruction_count": 6,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  }
}
```
