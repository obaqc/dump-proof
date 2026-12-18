# NetherNet assembly 0x142977630 offset 240

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 41; declared 41.

```json
{
  "addr": "0x142977630",
  "asm": {
    "name": "sub_142977630",
    "start_ea": "0x142977630",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429779bf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429779c0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429779c1",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "1429779c5",
        "instruction": "lea rbp, [rdx+70h]"
      },
      {
        "addr": "1429779c9",
        "instruction": "mov rcx, [rbp+40h+var_58]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429779cd",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "1429779d2",
        "instruction": "nop"
      },
      {
        "addr": "1429779d3",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "1429779d7",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429779d8",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429779d9",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429779da",
        "instruction": "pop r12"
      },
      {
        "addr": "1429779dc",
        "instruction": "pop r13"
      },
      {
        "addr": "1429779de",
        "instruction": "pop r14"
      },
      {
        "addr": "1429779e0",
        "instruction": "pop r15"
      },
      {
        "addr": "1429779e2",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429779e3",
        "instruction": "retn"
      },
      {
        "addr": "1429779f0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429779F0"
      },
      {
        "addr": "1429779f5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429779f6",
        "instruction": "push r15"
      },
      {
        "addr": "1429779f8",
        "instruction": "push r14"
      },
      {
        "addr": "1429779fa",
        "instruction": "push r13"
      },
      {
        "addr": "1429779fc",
        "instruction": "push r12"
      },
      {
        "addr": "1429779fe",
        "instruction": "push rsi"
      },
      {
        "addr": "1429779ff",
        "instruction": "push rdi"
      },
      {
        "addr": "142977a00",
        "instruction": "push rbx"
      },
      {
        "addr": "142977a01",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "142977a05",
        "instruction": "lea rbp, [rdx+70h]"
      },
      {
        "addr": "142977a09",
        "instruction": "mov rcx, [rbp+40h+var_50]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977a0d",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977a12",
        "instruction": "nop"
      },
      {
        "addr": "142977a13",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "142977a17",
        "instruction": "pop rbx"
      },
      {
        "addr": "142977a18",
        "instruction": "pop rdi"
      },
      {
        "addr": "142977a19",
        "instruction": "pop rsi"
      },
      {
        "addr": "142977a1a",
        "instruction": "pop r12"
      },
      {
        "addr": "142977a1c",
        "instruction": "pop r13"
      },
      {
        "addr": "142977a1e",
        "instruction": "pop r14"
      },
      {
        "addr": "142977a20",
        "instruction": "pop r15"
      },
      {
        "addr": "142977a22",
        "instruction": "pop rbp"
      },
      {
        "addr": "142977a23",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x20",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_80",
        "offset": "0x30",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_70",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x50",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_58",
        "offset": "0x58",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_50",
        "offset": "0x60",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_41",
        "offset": "0x6f",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_40",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Size",
        "offset": "0xe0",
        "size": "0x8",
        "type": "size_t"
      },
      {
        "name": "arg_28",
        "offset": "0xe8",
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
        "type": "__int128 *"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "void *"
      },
      {
        "name": "Size",
        "type": "unsigned int"
      },
      {
        "name": "arg5",
        "type": "_DWORD *"
      }
    ]
  },
  "instruction_count": 41,
  "total_instructions": 281,
  "cursor": {
    "done": true
  }
}
```
