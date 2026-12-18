# Indirect call adapter assembly

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x141EDF2E0",
  "asm": {
    "name": "sub_141EDF2E0",
    "start_ea": "0x141edf2e0",
    "segment": ".text",
    "lines": [
      {
        "addr": "141edf2e0",
        "instruction": "mov rax, [rcx]",
        "label": "sub_141EDF2E0"
      },
      {
        "addr": "141edf2e3",
        "instruction": "mov rax, [rax+28h]"
      },
      {
        "addr": "141edf2e7",
        "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "141edf2ee",
        "instruction": "xor r9d, r9d"
      },
      {
        "addr": "141edf2f1",
        "instruction": "jmp r10"
      }
    ]
  },
  "instruction_count": 5,
  "total_instructions": null,
  "cursor": {
    "done": true
  }
}
```
