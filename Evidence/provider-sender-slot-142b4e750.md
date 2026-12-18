# Provider sender slot +0x10

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "decompilation": {
    "addr": "0x142B4E750",
    "code": "__int64 __fastcall sub_142B4E750(__int64 a1)\n{\n  if ( *(_BYTE *)(a1 + 40) && *(_BYTE *)(a1 + 40) != 1 ) /*0x142b4e767*/\n    sub_1408D2AB0(); /*0x142b4e769*/\n  return _guard_dispatch_icall_fptr(); /*0x142b4e781*/\n}",
    "refs": [
      {
        "addr": "0x1408d2ab0",
        "name": "sub_1408D2AB0"
      },
      {
        "addr": "0x150cc7010",
        "name": "__guard_dispatch_icall_fptr"
      }
    ]
  },
  "assembly": {
    "addr": "0x142B4E750",
    "asm": {
      "name": "sub_142B4E750",
      "start_ea": "0x142b4e750",
      "segment": ".text",
      "lines": [
        {
          "addr": "142b4e750",
          "instruction": "sub rsp, 28h",
          "label": "sub_142B4E750"
        },
        {
          "addr": "142b4e754",
          "instruction": "movzx r8d, byte ptr [rcx+28h]"
        },
        {
          "addr": "142b4e759",
          "instruction": "test r8d, r8d"
        },
        {
          "addr": "142b4e75c",
          "instruction": "jz short loc_142B4E76E",
          "refs": [
            {
              "addr": "0x142b4e76e",
              "name": "loc_142B4E76E"
            }
          ]
        },
        {
          "addr": "142b4e75e",
          "instruction": "mov eax, 48h ; 'H'"
        },
        {
          "addr": "142b4e763",
          "instruction": "cmp r8d, 1"
        },
        {
          "addr": "142b4e767",
          "instruction": "jz short loc_142B4E773",
          "refs": [
            {
              "addr": "0x142b4e773",
              "name": "loc_142B4E773"
            }
          ]
        },
        {
          "addr": "142b4e769",
          "instruction": "call sub_1408D2AB0",
          "refs": [
            {
              "addr": "0x1408d2ab0",
              "name": "sub_1408D2AB0"
            }
          ]
        },
        {
          "addr": "142b4e76e",
          "instruction": "mov eax, 20h ; ' '",
          "label": "loc_142B4E76E"
        },
        {
          "addr": "142b4e773",
          "instruction": "mov r8, [rcx]",
          "label": "loc_142B4E773"
        },
        {
          "addr": "142b4e776",
          "instruction": "mov rax, [r8+rax]"
        },
        {
          "addr": "142b4e77a",
          "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b4e781",
          "instruction": "add rsp, 28h"
        },
        {
          "addr": "142b4e785",
          "instruction": "jmp r8"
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
        }
      ]
    },
    "instruction_count": 14,
    "total_instructions": 14,
    "cursor": {
      "done": true
    }
  },
  "xrefs": {
    "result": [
      {
        "addr": "0x1503BBC40",
        "xrefs": [
          {
            "addr": "0x1411c209c",
            "type": "data",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x14204b312",
            "type": "data",
            "fn": {
              "addr": "0x142049850",
              "name": "sub_142049850",
              "size": "0x692c"
            }
          },
          {
            "addr": "0x142b99a1c",
            "type": "data",
            "fn": {
              "addr": "0x142b99a10",
              "name": "sub_142B99A10",
              "size": "0x12b"
            }
          }
        ],
        "more": false,
        "xref_count": 3
      },
      {
        "addr": "sub_142B4E750",
        "xrefs": [
          {
            "addr": "0x1503bbc50",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x150bf9644",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x153e6e490",
            "type": "data",
            "fn": null
          }
        ],
        "more": false,
        "xref_count": 3
      }
    ]
  }
}
```
