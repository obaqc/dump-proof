# NetherNet resumed assembly-1429641a0-0

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429641A0",
  "asm": {
    "name": "sub_1429641A0",
    "start_ea": "0x1429641a0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429641a0",
        "instruction": "sub rsp, 28h",
        "label": "sub_1429641A0"
      },
      {
        "addr": "1429641a4",
        "instruction": "mov rax, [rdx]"
      },
      {
        "addr": "1429641a7",
        "instruction": "movzx edx, byte ptr [rdx+10h]"
      },
      {
        "addr": "1429641ab",
        "instruction": "mov dword ptr [rcx], 4002Ch"
      },
      {
        "addr": "1429641b1",
        "instruction": "cmp dl, 1"
      },
      {
        "addr": "1429641b4",
        "instruction": "jnz short loc_1429641F9",
        "refs": [
          {
            "addr": "0x1429641f9",
            "name": "loc_1429641F9"
          }
        ]
      },
      {
        "addr": "1429641b6",
        "instruction": "mov [rcx+4], rax"
      },
      {
        "addr": "1429641ba",
        "instruction": "mov qword ptr [rcx+0Ch], 1"
      },
      {
        "addr": "1429641c2",
        "instruction": "cmp byte ptr [r8+10h], 1"
      },
      {
        "addr": "1429641c7",
        "instruction": "jz short loc_1429641DD",
        "refs": [
          {
            "addr": "0x1429641dd",
            "name": "loc_1429641DD"
          }
        ]
      },
      {
        "addr": "1429641c9",
        "instruction": "mov rax, cs:qword_1539D6320",
        "refs": [
          {
            "addr": "0x1539d6320",
            "name": "qword_1539D6320"
          }
        ]
      },
      {
        "addr": "1429641d0",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "1429641d6",
        "instruction": "cmp byte ptr [r8+10h], 1"
      },
      {
        "addr": "1429641db",
        "instruction": "jnz short loc_142964206",
        "refs": [
          {
            "addr": "0x142964206",
            "name": "loc_142964206"
          }
        ]
      },
      {
        "addr": "1429641dd",
        "instruction": "mov rax, [rsp+28h+arg_20]",
        "label": "loc_1429641DD"
      },
      {
        "addr": "1429641e2",
        "instruction": "mov rdx, [r8]"
      },
      {
        "addr": "1429641e5",
        "instruction": "mov [rcx+14h], rdx"
      },
      {
        "addr": "1429641e9",
        "instruction": "mov [rcx+1Ch], r9"
      },
      {
        "addr": "1429641ed",
        "instruction": "mov [rcx+24h], rax"
      },
      {
        "addr": "1429641f1",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "1429641f4",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "1429641f8",
        "instruction": "retn"
      },
      {
        "addr": "1429641f9",
        "instruction": "mov rax, cs:qword_1539D6320",
        "label": "loc_1429641F9",
        "refs": [
          {
            "addr": "0x1539d6320",
            "name": "qword_1539D6320"
          }
        ]
      },
      {
        "addr": "142964200",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142964206",
        "instruction": "call sub_1408D2AB0",
        "label": "loc_142964206",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "__return_address",
        "offset": "0x28",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_20",
        "offset": "0x50",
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
        "type": "__int64 *"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "__int64"
      },
      {
        "name": "arg4",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 25,
  "total_instructions": 25,
  "cursor": {
    "done": true
  }
}
```
