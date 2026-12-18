# RequestNetworkSettings identity and factory

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Read-only IDA capture.

```json
{
  "constructor": {
    "addr": "0x142B7CEC0",
    "code": "_QWORD *__fastcall sub_142B7CEC0(_QWORD *a1)\n{\n  __int64 v2; // rax\n\n  if ( dword_1539D8CA4 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b7cee8*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539D8CA4); /*0x142b7cf9f*/\n    if ( dword_1539D8CA4 == -1 ) /*0x142b7cfab*/\n      Init_thread_footer(&dword_1539D8CA4); /*0x142b7cfb8*/\n  }\n  v2 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 72); /*0x142b7cf01*/\n  if ( !v2 ) /*0x142b7cf0a*/\n  {\n    sub_141320A60(72); /*0x142b7cf8b*/\n    v2 = 0; /*0x142b7cf90*/\n  }\n  *(_QWORD *)(v2 + 8) = 0x100000001LL; /*0x142b7cf16*/\n  *(_QWORD *)v2 = off_150273F80; /*0x142b7cf21*/\n  *(_QWORD *)(v2 + 24) = 0x100000002LL; /*0x142b7cf35*/\n  *(_WORD *)(v2 + 32) = 0; /*0x142b7cf39*/\n  *(_QWORD *)(v2 + 40) = 0; /*0x142b7cf3f*/\n  *(_DWORD *)(v2 + 56) = 1; /*0x142b7cf47*/\n  *(_QWORD *)(v2 + 16) = off_1505658F0; /*0x142b7cf55*/\n  *(_QWORD *)(v2 + 64) = 0x1FFFFFFFFLL; /*0x142b7cf63*/\n  *(_QWORD *)(v2 + 48) = off_1538FA2A0; /*0x142b7cf6e*/\n  *a1 = v2 + 16; /*0x142b7cf72*/\n  a1[1] = v2; /*0x142b7cf75*/\n  return a1; /*0x142b7cf7c*/\n}",
    "refs": [
      {
        "addr": "0x1500be3c0",
        "name": "sub_1500BE3C0"
      },
      {
        "addr": "0x1539d8ca4",
        "name": "dword_1539D8CA4"
      },
      {
        "addr": "0x1500be480",
        "name": "_Init_thread_footer"
      },
      {
        "addr": "0x153910ee8",
        "name": "TlsIndex"
      },
      {
        "addr": "0x1538e3bf8",
        "name": "off_1538E3BF8"
      },
      {
        "addr": "0x141320a60",
        "name": "sub_141320A60"
      },
      {
        "addr": "0x150273f80",
        "name": "off_150273F80"
      },
      {
        "addr": "0x1505658f0",
        "name": "off_1505658F0"
      },
      {
        "addr": "0x1538fa2a0",
        "name": "off_1538FA2A0"
      }
    ]
  },
  "constructorAssembly": {
    "addr": "0x142B7CEC0",
    "asm": {
      "name": "sub_142B7CEC0",
      "start_ea": "0x142b7cec0",
      "segment": ".text",
      "lines": [
        {
          "addr": "142b7cec0",
          "instruction": "push rsi",
          "label": "sub_142B7CEC0"
        },
        {
          "addr": "142b7cec1",
          "instruction": "push rdi"
        },
        {
          "addr": "142b7cec2",
          "instruction": "sub rsp, 28h"
        },
        {
          "addr": "142b7cec6",
          "instruction": "mov rsi, rcx"
        },
        {
          "addr": "142b7cec9",
          "instruction": "mov eax, cs:dword_1539D8CA4",
          "refs": [
            {
              "addr": "0x1539d8ca4",
              "name": "dword_1539D8CA4"
            }
          ]
        },
        {
          "addr": "142b7cecf",
          "instruction": "mov ecx, cs:TlsIndex",
          "refs": [
            {
              "addr": "0x153910ee8",
              "name": "TlsIndex"
            }
          ]
        },
        {
          "addr": "142b7ced5",
          "instruction": "mov rdx, gs:58h"
        },
        {
          "addr": "142b7cede",
          "instruction": "mov rcx, [rdx+rcx*8]"
        },
        {
          "addr": "142b7cee2",
          "instruction": "cmp eax, [rcx+4]"
        },
        {
          "addr": "142b7cee8",
          "instruction": "jg loc_142B7CF98",
          "refs": [
            {
              "addr": "0x142b7cf98",
              "name": "loc_142B7CF98"
            }
          ]
        },
        {
          "addr": "142b7ceee",
          "instruction": "mov rcx, cs:off_1538E3BF8",
          "label": "loc_142B7CEEE",
          "refs": [
            {
              "addr": "0x1538e3bf8",
              "name": "off_1538E3BF8"
            }
          ]
        },
        {
          "addr": "142b7cef5",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b7cef8",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b7cefc",
          "instruction": "mov edx, 48h ; 'H'"
        },
        {
          "addr": "142b7cf01",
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
          "addr": "142b7cf07",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b7cf0a",
          "instruction": "jz short loc_142B7CF83",
          "refs": [
            {
              "addr": "0x142b7cf83",
              "name": "loc_142B7CF83"
            }
          ]
        },
        {
          "addr": "142b7cf0c",
          "instruction": "mov rcx, 100000001h",
          "label": "loc_142B7CF0C"
        },
        {
          "addr": "142b7cf16",
          "instruction": "mov [rax+8], rcx"
        },
        {
          "addr": "142b7cf1a",
          "instruction": "lea rcx, off_150273F80",
          "refs": [
            {
              "addr": "0x150273f80",
              "name": "off_150273F80"
            }
          ]
        },
        {
          "addr": "142b7cf21",
          "instruction": "mov [rax], rcx"
        },
        {
          "addr": "142b7cf24",
          "instruction": "mov rcx, rax"
        },
        {
          "addr": "142b7cf27",
          "instruction": "add rcx, 10h"
        },
        {
          "addr": "142b7cf2b",
          "instruction": "mov rdx, 100000002h"
        },
        {
          "addr": "142b7cf35",
          "instruction": "mov [rax+18h], rdx"
        },
        {
          "addr": "142b7cf39",
          "instruction": "mov word ptr [rax+20h], 0"
        },
        {
          "addr": "142b7cf3f",
          "instruction": "mov qword ptr [rax+28h], 0"
        },
        {
          "addr": "142b7cf47",
          "instruction": "mov dword ptr [rax+38h], 1"
        },
        {
          "addr": "142b7cf4e",
          "instruction": "lea rdx, off_1505658F0",
          "refs": [
            {
              "addr": "0x1505658f0",
              "name": "off_1505658F0"
            }
          ]
        },
        {
          "addr": "142b7cf55",
          "instruction": "mov [rax+10h], rdx"
        },
        {
          "addr": "142b7cf59",
          "instruction": "mov rdx, 1FFFFFFFFh"
        },
        {
          "addr": "142b7cf63",
          "instruction": "mov [rax+40h], rdx"
        },
        {
          "addr": "142b7cf67",
          "instruction": "lea rdx, off_1538FA2A0",
          "refs": [
            {
              "addr": "0x1538fa2a0",
              "name": "off_1538FA2A0"
            }
          ]
        },
        {
          "addr": "142b7cf6e",
          "instruction": "mov [rax+30h], rdx"
        },
        {
          "addr": "142b7cf72",
          "instruction": "mov [rsi], rcx"
        },
        {
          "addr": "142b7cf75",
          "instruction": "mov [rsi+8], rax"
        },
        {
          "addr": "142b7cf79",
          "instruction": "mov rax, rsi"
        },
        {
          "addr": "142b7cf7c",
          "instruction": "add rsp, 28h"
        },
        {
          "addr": "142b7cf80",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b7cf81",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b7cf82",
          "instruction": "retn"
        },
        {
          "addr": "142b7cf83",
          "instruction": "mov ecx, 48h ; 'H'",
          "label": "loc_142B7CF83"
        },
        {
          "addr": "142b7cf88",
          "instruction": "mov rdi, rax"
        },
        {
          "addr": "142b7cf8b",
          "instruction": "call sub_141320A60",
          "refs": [
            {
              "addr": "0x141320a60",
              "name": "sub_141320A60"
            }
          ]
        },
        {
          "addr": "142b7cf90",
          "instruction": "mov rax, rdi"
        },
        {
          "addr": "142b7cf93",
          "instruction": "jmp loc_142B7CF0C",
          "refs": [
            {
              "addr": "0x142b7cf0c",
              "name": "loc_142B7CF0C"
            }
          ]
        },
        {
          "addr": "142b7cf98",
          "instruction": "lea rcx, dword_1539D8CA4",
          "label": "loc_142B7CF98",
          "refs": [
            {
              "addr": "0x1539d8ca4",
              "name": "dword_1539D8CA4"
            }
          ]
        },
        {
          "addr": "142b7cf9f",
          "instruction": "call sub_1500BE3C0",
          "refs": [
            {
              "addr": "0x1500be3c0",
              "name": "sub_1500BE3C0"
            }
          ]
        },
        {
          "addr": "142b7cfa4",
          "instruction": "cmp cs:dword_1539D8CA4, 0FFFFFFFFh",
          "refs": [
            {
              "addr": "0x1539d8ca4",
              "name": "dword_1539D8CA4"
            }
          ]
        },
        {
          "addr": "142b7cfab",
          "instruction": "jnz loc_142B7CEEE",
          "refs": [
            {
              "addr": "0x142b7ceee",
              "name": "loc_142B7CEEE"
            }
          ]
        },
        {
          "addr": "142b7cfb1",
          "instruction": "lea rcx, dword_1539D8CA4",
          "refs": [
            {
              "addr": "0x1539d8ca4",
              "name": "dword_1539D8CA4"
            }
          ]
        },
        {
          "addr": "142b7cfb8",
          "instruction": "call _Init_thread_footer",
          "refs": [
            {
              "addr": "0x1500be480",
              "name": "_Init_thread_footer"
            }
          ]
        },
        {
          "addr": "142b7cfbd",
          "instruction": "jmp loc_142B7CEEE",
          "refs": [
            {
              "addr": "0x142b7ceee",
              "name": "loc_142B7CEEE"
            }
          ]
        }
      ],
      "stack_frame": [
        {
          "name": "__return_address",
          "offset": "0x38",
          "size": "0x8",
          "type": "_UNKNOWN *"
        }
      ],
      "return_type": "_QWORD *",
      "arguments": [
        {
          "name": "arg0",
          "type": "_QWORD *"
        }
      ]
    },
    "instruction_count": 53,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "nameGetter": {
    "addr": "0x146C7CB90",
    "code": "_QWORD *__fastcall sub_146C7CB90(__int64 a1, _QWORD *a2)\n{\n  *a2 = word_150817842; /*0x146c7cb9a*/\n  a2[1] = 28; /*0x146c7cb9d*/\n  return a2; /*0x146c7cba5*/\n}",
    "refs": [
      {
        "addr": "0x150817842",
        "name": "word_150817842"
      }
    ]
  },
  "nameAssembly": {
    "addr": "0x146C7CB90",
    "asm": {
      "name": "sub_146C7CB90",
      "start_ea": "0x146c7cb90",
      "segment": ".text",
      "lines": [
        {
          "addr": "146c7cb90",
          "instruction": "mov rax, rdx",
          "label": "sub_146C7CB90"
        },
        {
          "addr": "146c7cb93",
          "instruction": "lea rcx, word_150817842",
          "refs": [
            {
              "addr": "0x150817842",
              "name": "word_150817842"
            }
          ]
        },
        {
          "addr": "146c7cb9a",
          "instruction": "mov [rdx], rcx"
        },
        {
          "addr": "146c7cb9d",
          "instruction": "mov qword ptr [rdx+8], 1Ch"
        },
        {
          "addr": "146c7cba5",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "__return_address",
          "offset": "0x0",
          "size": "0x8",
          "type": "_UNKNOWN *"
        }
      ],
      "return_type": "_QWORD *",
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
    "instruction_count": 5,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "bytes": {
    "result": [
      {
        "addr": "0x1505658F0",
        "data": "0x50 0x90 0x75 0x40 0x1 0x0 0x0 0x0 0x80 0xcb 0xc7 0x46 0x1 0x0 0x0 0x0 0x90 0xcb 0xc7 0x46 0x1 0x0 0x0 0x0 0x30 0xfb 0xed 0x41 0x1 0x0 0x0 0x0 0xc0 0x39 0xb8 0x42 0x1 0x0 0x0 0x0 0xb0 0xcb 0xc7 0x46 0x1 0x0 0x0 0x0 0xf0 0xd0 0xc7 0x46 0x1 0x0 0x0 0x0 0xe0 0xf2 0xed 0x41 0x1 0x0 0x0 0x0 0x30 0x3c 0xb8 0x42 0x1 0x0 0x0 0x0 0x50 0xcc 0xc7 0x46 0x1 0x0 0x0 0x0 0xa0 0xf 0x8 0x40 0x1 0x0 0x0 0x0 0x10 0xe4 0x21 0x40 0x1 0x0 0x0 0x0 0x40 0xc5 0x4 0x40 0x1 0x0 0x0 0x0 0x20 0x8d 0xee 0x41 0x1 0x0 0x0 0x0 0x10 0xe2 0xc7 0x46 0x1 0x0 0x0 0x0 0x80 0xd4 0xc7 0x46 0x1 0x0 0x0 0x0 0x20 0xd7 0xc7 0x46 0x1 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0"
      },
      {
        "addr": "0x1538FA2A0",
        "data": "0x0 0xd0 0x3b 0x50 0x1 0x0 0x0 0x0 0x10 0xd0 0x3b 0x50 0x1 0x0 0x0 0x0"
      },
      {
        "addr": "0x1503BDA8C",
        "data": "0xfc 0x84 0x7a 0xf2"
      },
      {
        "addr": "0x142B65DB8",
        "data": "0x48 0x89 0xf1 0xe8 0x0 0x71 0x1 0x0 0xe9 0x83 0xf7 0xff 0xff 0x48 0x89 0xf1"
      }
    ]
  },
  "xrefs": {
    "result": [
      {
        "addr": "0x142B7CEC0",
        "xrefs": [
          {
            "addr": "0x142b65dbb",
            "type": "code",
            "fn": {
              "addr": "0x142b65520",
              "name": "sub_142B65520",
              "size": "0xc67"
            }
          },
          {
            "addr": "0x153e70128",
            "type": "data",
            "fn": null
          }
        ],
        "more": false,
        "xref_count": 2
      },
      {
        "addr": "0x150817842",
        "xrefs": [
          {
            "addr": "0x146c7cb93",
            "type": "data",
            "fn": {
              "addr": "0x146c7cb90",
              "name": "sub_146C7CB90",
              "size": "0x16"
            }
          },
          {
            "addr": "0x146c7d3ac",
            "type": "data",
            "fn": {
              "addr": "0x146c7d370",
              "name": "sub_146C7D370",
              "size": "0x10c"
            }
          }
        ],
        "more": false,
        "xref_count": 2
      },
      {
        "addr": "0x146C7CB90",
        "xrefs": [
          {
            "addr": "0x150565900",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x150c30b28",
            "type": "data",
            "fn": null
          }
        ],
        "more": false,
        "xref_count": 2
      }
    ]
  }
}
```
