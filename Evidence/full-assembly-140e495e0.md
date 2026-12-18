# Full assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6. AMD64 instructions. Pages follow IDA cursor until done.

```json
{
  "addr": "0x140E495E0",
  "pages": [
    {
      "addr": "0x140E495E0",
      "asm": {
        "name": "sub_140E495E0",
        "start_ea": "0x140e495e0",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e495e0",
            "instruction": "push rsi",
            "label": "sub_140E495E0"
          },
          {
            "addr": "140e495e1",
            "instruction": "push rdi"
          },
          {
            "addr": "140e495e2",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e495e6",
            "instruction": "mov r9, rdx"
          },
          {
            "addr": "140e495e9",
            "instruction": "mov rsi, [rcx+8]"
          },
          {
            "addr": "140e495ed",
            "instruction": "mov rcx, [rsi+10h]"
          },
          {
            "addr": "140e495f1",
            "instruction": "mov rax, [rsi+18h]"
          },
          {
            "addr": "140e495f5",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e495f8",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "140e495fb",
            "instruction": "cmp r8, rdx"
          },
          {
            "addr": "140e495fe",
            "instruction": "jbe short loc_140E49612",
            "refs": [
              {
                "addr": "0x140e49612",
                "name": "loc_140E49612"
              }
            ]
          },
          {
            "addr": "140e49600",
            "instruction": "mov [rsp+38h+Size], r8; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "140e49605",
            "instruction": "mov rcx, rsi; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "140e49608",
            "instruction": "mov rdx, r8"
          },
          {
            "addr": "140e4960b",
            "instruction": "call sub_1408D6BE0",
            "refs": [
              {
                "addr": "0x1408d6be0",
                "name": "sub_1408D6BE0"
              }
            ]
          },
          {
            "addr": "140e49610",
            "instruction": "jmp short loc_140E49632",
            "refs": [
              {
                "addr": "0x140e49632",
                "name": "loc_140E49632"
              }
            ]
          },
          {
            "addr": "140e49612",
            "instruction": "lea rdi, [rcx+r8]",
            "label": "loc_140E49612"
          },
          {
            "addr": "140e49616",
            "instruction": "mov [rsi+10h], rdi"
          },
          {
            "addr": "140e4961a",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e4961e",
            "instruction": "jb short loc_140E49623",
            "refs": [
              {
                "addr": "0x140e49623",
                "name": "loc_140E49623"
              }
            ]
          },
          {
            "addr": "140e49620",
            "instruction": "mov rsi, [rsi]"
          },
          {
            "addr": "140e49623",
            "instruction": "add rcx, rsi; void *",
            "label": "loc_140E49623",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "140e49626",
            "instruction": "mov rdx, r9; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "140e49629",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "140e4962e",
            "instruction": "mov byte ptr [rsi+rdi], 0"
          },
          {
            "addr": "140e49632",
            "instruction": "add rsp, 28h",
            "label": "loc_140E49632"
          },
          {
            "addr": "140e49636",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e49637",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e49638",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "Size",
            "offset": "0x20",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "__return_address",
            "offset": "0x38",
            "size": "0x8",
            "type": "_UNKNOWN *"
          }
        ],
        "return_type": "void *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
            "type": "const void *"
          },
          {
            "name": "Size",
            "type": "size_t"
          }
        ]
      },
      "instruction_count": 29,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
