# IDA assembly capture

> INCOMPLETE tool result: `instruction_count` reports 2000 but the retained line array contains only 10 entries. Preserved as captured. Use [full-assembly-14a0b8e40.md](full-assembly-14a0b8e40.md), whose actual page lengths were checked, for registrar analysis.

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64. Inspect cursor for completeness.

```json
{
  "addr": "0x14A0B8E40",
  "asm": {
    "name": "sub_14A0B8E40",
    "start_ea": "0x14a0b8e40",
    "segment": ".text",
    "lines": [
      {
        "addr": "14a0b8e40",
        "instruction": "push rbp",
        "label": "sub_14A0B8E40"
      },
      {
        "addr": "14a0b8e41",
        "instruction": "push r15"
      },
      {
        "addr": "14a0b8e43",
        "instruction": "push r14"
      },
      {
        "addr": "14a0b8e45",
        "instruction": "push r13"
      },
      {
        "addr": "14a0b8e47",
        "instruction": "push r12"
      },
      {
        "addr": "14a0b8e49",
        "instruction": "push rsi"
      },
      {
        "addr": "14a0b8e4a",
        "instruction": "push rdi"
      },
      {
        "addr": "14a0b8e4b",
        "instruction": "push rbx"
      },
      {
        "addr": "14a0b8e4c",
        "instruction": "sub rsp, 308h"
      },
      {
        "addr": "14a0b8e53",
        "instruction": "lea rbp, [rsp+80h]"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0xf78",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_310",
        "offset": "0xf88",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_308",
        "offset": "0xf90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_300",
        "offset": "0xf98",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2F0",
        "offset": "0xfa8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2E0",
        "offset": "0xfb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0xfc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D0",
        "offset": "0xfc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2C8",
        "offset": "0xfd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0xfd8",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 2000,
  "total_instructions": null,
  "cursor": {
    "next": 2000
  }
}
```
