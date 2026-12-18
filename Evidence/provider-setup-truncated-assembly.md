# Provider setup assembly attempt: INCOMPLETE

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. INCOMPLETE: tool reports 4,768 instructions and a done cursor but retains only 10 actual lines. Do not cite this as complete assembly. Bounded prefix/store captures in provider-sender-installation-assembly.md support the documented assignment; the missing body is not supplied by this artifact.

```json
{
  "addr": "0x147942FD0",
  "asm": {
    "name": "sub_147942FD0",
    "start_ea": "0x147942fd0",
    "segment": ".text",
    "lines": [
      {
        "addr": "147942fd0",
        "instruction": "push rbp",
        "label": "sub_147942FD0"
      },
      {
        "addr": "147942fd1",
        "instruction": "push r15"
      },
      {
        "addr": "147942fd3",
        "instruction": "push r14"
      },
      {
        "addr": "147942fd5",
        "instruction": "push r13"
      },
      {
        "addr": "147942fd7",
        "instruction": "push r12"
      },
      {
        "addr": "147942fd9",
        "instruction": "push rsi"
      },
      {
        "addr": "147942fda",
        "instruction": "push rdi"
      },
      {
        "addr": "147942fdb",
        "instruction": "push rbx"
      },
      {
        "addr": "147942fdc",
        "instruction": "sub rsp, 7B8h"
      },
      {
        "addr": "147942fe3",
        "instruction": "lea rbp, [rsp+80h]"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x7a8",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_7C8",
        "offset": "0x7b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_7C0",
        "offset": "0x7b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_7B8",
        "offset": "0x7c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_7B0",
        "offset": "0x7c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_7A8",
        "offset": "0x7d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_7A0",
        "offset": "0x7d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_798",
        "offset": "0x7e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_790",
        "offset": "0x7e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_788",
        "offset": "0x7f0",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 4768,
  "total_instructions": 4768,
  "cursor": {
    "done": true
  }
}
```
