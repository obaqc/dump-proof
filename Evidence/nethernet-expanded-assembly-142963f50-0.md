# NetherNet assembly 0x142963F50 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 23; declared 23.

```json
{
  "addr": "0x142963F50",
  "asm": {
    "name": "sub_142963F50",
    "start_ea": "0x142963f50",
    "segment": ".text",
    "lines": [
      {
        "addr": "142963f50",
        "instruction": "sub rsp, 28h",
        "label": "sub_142963F50"
      },
      {
        "addr": "142963f54",
        "instruction": "mov rax, [rdx]"
      },
      {
        "addr": "142963f57",
        "instruction": "movzx edx, byte ptr [rdx+10h]"
      },
      {
        "addr": "142963f5b",
        "instruction": "mov dword ptr [rcx], 20020h"
      },
      {
        "addr": "142963f61",
        "instruction": "cmp dl, 1"
      },
      {
        "addr": "142963f64",
        "instruction": "jnz short loc_142963FA3",
        "refs": [
          {
            "addr": "0x142963fa3",
            "name": "loc_142963FA3"
          }
        ]
      },
      {
        "addr": "142963f66",
        "instruction": "mov [rcx+4], rax"
      },
      {
        "addr": "142963f6a",
        "instruction": "mov qword ptr [rcx+0Ch], 1"
      },
      {
        "addr": "142963f72",
        "instruction": "cmp byte ptr [r8+10h], 1"
      },
      {
        "addr": "142963f77",
        "instruction": "jz short loc_142963F8D",
        "refs": [
          {
            "addr": "0x142963f8d",
            "name": "loc_142963F8D"
          }
        ]
      },
      {
        "addr": "142963f79",
        "instruction": "mov rax, cs:qword_1539D6320",
        "refs": [
          {
            "addr": "0x1539d6320",
            "name": "qword_1539D6320"
          }
        ]
      },
      {
        "addr": "142963f80",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142963f86",
        "instruction": "cmp byte ptr [r8+10h], 1"
      },
      {
        "addr": "142963f8b",
        "instruction": "jnz short loc_142963FB0",
        "refs": [
          {
            "addr": "0x142963fb0",
            "name": "loc_142963FB0"
          }
        ]
      },
      {
        "addr": "142963f8d",
        "instruction": "mov rax, [r8]",
        "label": "loc_142963F8D"
      },
      {
        "addr": "142963f90",
        "instruction": "mov [rcx+14h], rax"
      },
      {
        "addr": "142963f94",
        "instruction": "mov dword ptr [rcx+1Ch], 0"
      },
      {
        "addr": "142963f9b",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "142963f9e",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "142963fa2",
        "instruction": "retn"
      },
      {
        "addr": "142963fa3",
        "instruction": "mov rax, cs:qword_1539D6320",
        "label": "loc_142963FA3",
        "refs": [
          {
            "addr": "0x1539d6320",
            "name": "qword_1539D6320"
          }
        ]
      },
      {
        "addr": "142963faa",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142963fb0",
        "instruction": "call sub_1408D2AB0",
        "label": "loc_142963FB0",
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
      }
    ]
  },
  "instruction_count": 23,
  "total_instructions": 23,
  "cursor": {
    "done": true
  }
}
```
