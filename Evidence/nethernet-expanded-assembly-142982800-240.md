# NetherNet assembly 0x142982800 offset 240

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 76; declared 76.

```json
{
  "addr": "0x142982800",
  "asm": {
    "name": "sub_142982800",
    "start_ea": "0x142982800",
    "segment": ".text",
    "lines": [
      {
        "addr": "142982b9a",
        "instruction": "movapd [rsp+70h+var_50], xmm6"
      },
      {
        "addr": "142982ba0",
        "instruction": "lea rcx, [rbp+0C0h+var_68]"
      },
      {
        "addr": "142982ba4",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142982ba9",
        "instruction": "movaps xmm6, [rsp+70h+var_50]"
      },
      {
        "addr": "142982bae",
        "instruction": "add rsp, 40h"
      },
      {
        "addr": "142982bb2",
        "instruction": "pop rbx"
      },
      {
        "addr": "142982bb3",
        "instruction": "pop rdi"
      },
      {
        "addr": "142982bb4",
        "instruction": "pop rsi"
      },
      {
        "addr": "142982bb5",
        "instruction": "pop r12"
      },
      {
        "addr": "142982bb7",
        "instruction": "pop r14"
      },
      {
        "addr": "142982bb9",
        "instruction": "pop r15"
      },
      {
        "addr": "142982bbb",
        "instruction": "pop rbp"
      },
      {
        "addr": "142982bbc",
        "instruction": "retn"
      },
      {
        "addr": "142982bc0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142982BC0"
      },
      {
        "addr": "142982bc5",
        "instruction": "push rbp"
      },
      {
        "addr": "142982bc6",
        "instruction": "push r15"
      },
      {
        "addr": "142982bc8",
        "instruction": "push r14"
      },
      {
        "addr": "142982bca",
        "instruction": "push r12"
      },
      {
        "addr": "142982bcc",
        "instruction": "push rsi"
      },
      {
        "addr": "142982bcd",
        "instruction": "push rdi"
      },
      {
        "addr": "142982bce",
        "instruction": "push rbx"
      },
      {
        "addr": "142982bcf",
        "instruction": "sub rsp, 40h"
      },
      {
        "addr": "142982bd3",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142982bda",
        "instruction": "movapd [rsp+70h+var_50], xmm6"
      },
      {
        "addr": "142982be0",
        "instruction": "mov rcx, [rbp+0C0h+var_68]"
      },
      {
        "addr": "142982be4",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "142982be7",
        "instruction": "jz short loc_142982BF6",
        "refs": [
          {
            "addr": "0x142982bf6",
            "name": "loc_142982BF6"
          }
        ]
      },
      {
        "addr": "142982be9",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142982bec",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142982bf0",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          },
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "142982bf6",
        "instruction": "movaps xmm6, [rsp+70h+var_50]",
        "label": "loc_142982BF6"
      },
      {
        "addr": "142982bfb",
        "instruction": "add rsp, 40h"
      },
      {
        "addr": "142982bff",
        "instruction": "pop rbx"
      },
      {
        "addr": "142982c00",
        "instruction": "pop rdi"
      },
      {
        "addr": "142982c01",
        "instruction": "pop rsi"
      },
      {
        "addr": "142982c02",
        "instruction": "pop r12"
      },
      {
        "addr": "142982c04",
        "instruction": "pop r14"
      },
      {
        "addr": "142982c06",
        "instruction": "pop r15"
      },
      {
        "addr": "142982c08",
        "instruction": "pop rbp"
      },
      {
        "addr": "142982c09",
        "instruction": "retn"
      },
      {
        "addr": "142982c10",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142982C10"
      },
      {
        "addr": "142982c15",
        "instruction": "push rbp"
      },
      {
        "addr": "142982c16",
        "instruction": "push r15"
      },
      {
        "addr": "142982c18",
        "instruction": "push r14"
      },
      {
        "addr": "142982c1a",
        "instruction": "push r12"
      },
      {
        "addr": "142982c1c",
        "instruction": "push rsi"
      },
      {
        "addr": "142982c1d",
        "instruction": "push rdi"
      },
      {
        "addr": "142982c1e",
        "instruction": "push rbx"
      },
      {
        "addr": "142982c1f",
        "instruction": "sub rsp, 40h"
      },
      {
        "addr": "142982c23",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142982c2a",
        "instruction": "movapd [rsp+70h+var_50], xmm6"
      },
      {
        "addr": "142982c30",
        "instruction": "call __std_terminate",
        "refs": [
          {
            "addr": "0x1500cbed0",
            "name": "__std_terminate"
          }
        ]
      },
      {
        "addr": "142982c35",
        "instruction": "int 3; Trap to Debugger",
        "comments": [
          "Trap to Debugger"
        ]
      },
      {
        "addr": "142982c40",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142982C40"
      },
      {
        "addr": "142982c45",
        "instruction": "push rbp"
      },
      {
        "addr": "142982c46",
        "instruction": "push r15"
      },
      {
        "addr": "142982c48",
        "instruction": "push r14"
      },
      {
        "addr": "142982c4a",
        "instruction": "push r12"
      },
      {
        "addr": "142982c4c",
        "instruction": "push rsi"
      },
      {
        "addr": "142982c4d",
        "instruction": "push rdi"
      },
      {
        "addr": "142982c4e",
        "instruction": "push rbx"
      },
      {
        "addr": "142982c4f",
        "instruction": "sub rsp, 40h"
      },
      {
        "addr": "142982c53",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142982c5a",
        "instruction": "movapd [rsp+70h+var_50], xmm6"
      },
      {
        "addr": "142982c60",
        "instruction": "lea rcx, [rbp+0C0h+var_68]"
      },
      {
        "addr": "142982c64",
        "instruction": "call sub_1429A1430",
        "refs": [
          {
            "addr": "0x1429a1430",
            "name": "sub_1429A1430"
          }
        ]
      },
      {
        "addr": "142982c69",
        "instruction": "movaps xmm6, [rsp+70h+var_50]"
      },
      {
        "addr": "142982c6e",
        "instruction": "add rsp, 40h"
      },
      {
        "addr": "142982c72",
        "instruction": "pop rbx"
      },
      {
        "addr": "142982c73",
        "instruction": "pop rdi"
      },
      {
        "addr": "142982c74",
        "instruction": "pop rsi"
      },
      {
        "addr": "142982c75",
        "instruction": "pop r12"
      },
      {
        "addr": "142982c77",
        "instruction": "pop r14"
      },
      {
        "addr": "142982c79",
        "instruction": "pop r15"
      },
      {
        "addr": "142982c7b",
        "instruction": "pop rbp"
      },
      {
        "addr": "142982c7c",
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
        "name": "var_110",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_108",
        "offset": "0x38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "fPending",
        "offset": "0x50",
        "size": "0x10",
        "type": "BOOL[4]"
      },
      {
        "name": "var_E0",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x70",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C0",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x88",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_B0",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A0",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0xe0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_58",
        "offset": "0xe8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0xf0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_40",
        "offset": "0x100",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x140",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x148",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x158",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "int",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "int"
      }
    ]
  },
  "instruction_count": 76,
  "total_instructions": 316,
  "cursor": {
    "done": true
  }
}
```
