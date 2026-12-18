# NetherNet assembly 0x14298B390 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 30; declared 30.

```json
{
  "addr": "0x14298B390",
  "asm": {
    "name": "sub_14298B390",
    "start_ea": "0x14298b390",
    "segment": ".text",
    "lines": [
      {
        "addr": "14298b390",
        "instruction": "sub rsp, 38h",
        "label": "sub_14298B390"
      },
      {
        "addr": "14298b394",
        "instruction": "mov rax, cs:__security_cookie",
        "refs": [
          {
            "addr": "0x1538c5280",
            "name": "__security_cookie"
          }
        ]
      },
      {
        "addr": "14298b39b",
        "instruction": "xor rax, rsp"
      },
      {
        "addr": "14298b39e",
        "instruction": "mov [rsp+38h+var_8], rax"
      },
      {
        "addr": "14298b3a3",
        "instruction": "mov r8, [rdx]"
      },
      {
        "addr": "14298b3a6",
        "instruction": "mov rax, [rdx+10h]"
      },
      {
        "addr": "14298b3aa",
        "instruction": "test r8, r8"
      },
      {
        "addr": "14298b3ad",
        "instruction": "jz short loc_14298B3B9",
        "refs": [
          {
            "addr": "0x14298b3b9",
            "name": "loc_14298B3B9"
          }
        ]
      },
      {
        "addr": "14298b3af",
        "instruction": "mov r8, [r8+10h]"
      },
      {
        "addr": "14298b3b3",
        "instruction": "add r8, [rdx+8]"
      },
      {
        "addr": "14298b3b7",
        "instruction": "jmp short loc_14298B3BC",
        "refs": [
          {
            "addr": "0x14298b3bc",
            "name": "loc_14298B3BC"
          }
        ]
      },
      {
        "addr": "14298b3b9",
        "instruction": "xor r8d, r8d",
        "label": "loc_14298B3B9"
      },
      {
        "addr": "14298b3bc",
        "instruction": "mov [rsp+38h+var_10], rax",
        "label": "loc_14298B3BC"
      },
      {
        "addr": "14298b3c1",
        "instruction": "mov [rsp+38h+var_18], r8"
      },
      {
        "addr": "14298b3c6",
        "instruction": "mov rax, [rcx+48h]"
      },
      {
        "addr": "14298b3ca",
        "instruction": "add rcx, 48h ; 'H'"
      },
      {
        "addr": "14298b3ce",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "14298b3d2",
        "instruction": "lea rdx, [rsp+38h+var_18]"
      },
      {
        "addr": "14298b3d7",
        "instruction": "lea r8, [rsp+38h+var_10]"
      },
      {
        "addr": "14298b3dc",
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
        "addr": "14298b3e2",
        "instruction": "mov rax, [rsp+38h+var_8]"
      },
      {
        "addr": "14298b3e7",
        "instruction": "xor rax, rsp"
      },
      {
        "addr": "14298b3ea",
        "instruction": "mov rcx, cs:__security_cookie",
        "refs": [
          {
            "addr": "0x1538c5280",
            "name": "__security_cookie"
          }
        ]
      },
      {
        "addr": "14298b3f1",
        "instruction": "cmp rcx, rax"
      },
      {
        "addr": "14298b3f4",
        "instruction": "jnz short loc_14298B3FB",
        "refs": [
          {
            "addr": "0x14298b3fb",
            "name": "loc_14298B3FB"
          }
        ]
      },
      {
        "addr": "14298b3f6",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "14298b3fa",
        "instruction": "retn"
      },
      {
        "addr": "14298b3fb",
        "instruction": "mov rcx, [rsp+38h+var_8]",
        "label": "loc_14298B3FB"
      },
      {
        "addr": "14298b400",
        "instruction": "xor rcx, rsp; StackCookie",
        "comments": [
          "StackCookie"
        ]
      },
      {
        "addr": "14298b403",
        "instruction": "call __security_check_cookie",
        "refs": [
          {
            "addr": "0x1500c4870",
            "name": "__security_check_cookie"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "var_18",
        "offset": "0x20",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_10",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_8",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x38",
        "size": "0x8",
        "type": "_UNKNOWN *"
      }
    ],
    "return_type": "unsigned __int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "_QWORD *"
      }
    ]
  },
  "instruction_count": 30,
  "total_instructions": 30,
  "cursor": {
    "done": true
  }
}
```
