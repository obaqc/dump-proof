# Full assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6. AMD64 instructions. Pages follow IDA cursor until done.

```json
{
  "addr": "0x141033C60",
  "pages": [
    {
      "addr": "0x141033C60",
      "asm": {
        "name": "sub_141033C60",
        "start_ea": "0x141033c60",
        "segment": ".text",
        "lines": [
          {
            "addr": "141033c60",
            "instruction": "sub rsp, 38h",
            "label": "sub_141033C60"
          },
          {
            "addr": "141033c64",
            "instruction": "mov rax, cs:__security_cookie",
            "refs": [
              {
                "addr": "0x1538c5280",
                "name": "__security_cookie"
              }
            ]
          },
          {
            "addr": "141033c6b",
            "instruction": "xor rax, rsp"
          },
          {
            "addr": "141033c6e",
            "instruction": "mov [rsp+38h+var_8], rax"
          },
          {
            "addr": "141033c73",
            "instruction": "mov [rsp+38h+var_C], edx"
          },
          {
            "addr": "141033c77",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141033c7a",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "141033c7e",
            "instruction": "lea rdx, [rsp+38h+var_C]"
          },
          {
            "addr": "141033c83",
            "instruction": "mov r8d, 4"
          },
          {
            "addr": "141033c89",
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
            "addr": "141033c8f",
            "instruction": "mov rax, [rsp+38h+var_8]"
          },
          {
            "addr": "141033c94",
            "instruction": "xor rax, rsp"
          },
          {
            "addr": "141033c97",
            "instruction": "mov rcx, cs:__security_cookie",
            "refs": [
              {
                "addr": "0x1538c5280",
                "name": "__security_cookie"
              }
            ]
          },
          {
            "addr": "141033c9e",
            "instruction": "cmp rcx, rax"
          },
          {
            "addr": "141033ca1",
            "instruction": "jnz short loc_141033CA8",
            "refs": [
              {
                "addr": "0x141033ca8",
                "name": "loc_141033CA8"
              }
            ]
          },
          {
            "addr": "141033ca3",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "141033ca7",
            "instruction": "retn"
          },
          {
            "addr": "141033ca8",
            "instruction": "mov rcx, [rsp+38h+var_8]",
            "label": "loc_141033CA8"
          },
          {
            "addr": "141033cad",
            "instruction": "xor rcx, rsp; StackCookie",
            "comments": [
              "StackCookie"
            ]
          },
          {
            "addr": "141033cb0",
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
            "name": "var_C",
            "offset": "0x2c",
            "size": "0x4",
            "type": "_DWORD"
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
            "type": "int"
          }
        ]
      },
      "instruction_count": 20,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
