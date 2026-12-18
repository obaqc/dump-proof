# Provider callable move semantics, getter and xrefs

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Neighboring setter is exploratory and must not be confused with member +0x200.

```json
{
  "functions": [
    {
      "addr": "0x1408AC860",
      "code": "__int64 __fastcall sub_1408AC860(__int64 a1, __int64 a2)\n{\n  __int64 result; // rax\n\n  result = *(_QWORD *)(a1 + 8); /*0x1408ac860*/\n  *(_QWORD *)(a2 + 8) = result; /*0x1408ac864*/\n  return result; /*0x1408ac868*/\n}"
    },
    {
      "addr": "0x141285B30",
      "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_141285B30(__int64 a1)\n{\n  __int64 v1; // rsi\n\n  v1 = *(_QWORD *)(a1 + 8); /*0x141285b43*/\n  sub_1411C30B0(v1); /*0x141285b4a*/\n  return (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 2))(off_1538E3BF8[0], v1); /*0x141285b67*/\n}",
      "refs": [
        {
          "addr": "0x1411c30b0",
          "name": "sub_1411C30B0"
        },
        {
          "addr": "0x1538e3bf8",
          "name": "off_1538E3BF8"
        }
      ]
    },
    {
      "addr": "0x147972140",
      "code": "__int64 __fastcall sub_147972140(__int64 a1, __int64 *a2)\n{\n  __int64 result; // rax\n  __int64 v4; // rdx\n  __int64 (__fastcall ***v5)(_QWORD, __int64); // rcx\n\n  result = a1; /*0x147972148*/\n  v4 = *a2; /*0x14797214b*/\n  *a2 = 0; /*0x14797214e*/\n  v5 = *(__int64 (__fastcall ****)(_QWORD, __int64))(a1 + 520); /*0x147972155*/\n  *(_QWORD *)(result + 520) = v4; /*0x14797215c*/\n  if ( v5 ) /*0x147972166*/\n    result = (**v5)(v5, 1); /*0x147972173*/\n  if ( *a2 ) /*0x147972179*/\n    return _guard_dispatch_icall_fptr(); /*0x147972198*/\n  return result; /*0x147972193*/\n}",
      "refs": [
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        }
      ]
    }
  ],
  "assembly": [
    {
      "addr": "0x1408AC860",
      "asm": {
        "name": "sub_1408AC860",
        "start_ea": "0x1408ac860",
        "segment": ".text",
        "lines": [
          {
            "addr": "1408ac860",
            "instruction": "mov rax, [rcx+8]",
            "label": "sub_1408AC860"
          },
          {
            "addr": "1408ac864",
            "instruction": "mov [rdx+8], rax"
          },
          {
            "addr": "1408ac868",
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
      "instruction_count": 3,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    },
    {
      "addr": "0x141285B30",
      "asm": {
        "name": "sub_141285B30",
        "start_ea": "0x141285b30",
        "segment": ".text",
        "lines": [
          {
            "addr": "141285b30",
            "instruction": "push rbp",
            "label": "sub_141285B30"
          },
          {
            "addr": "141285b31",
            "instruction": "push rsi"
          },
          {
            "addr": "141285b32",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "141285b36",
            "instruction": "lea rbp, [rsp+20h]"
          },
          {
            "addr": "141285b3b",
            "instruction": "mov [rbp+10h+var_10], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "141285b43",
            "instruction": "mov rsi, [rcx+8]"
          },
          {
            "addr": "141285b47",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "141285b4a",
            "instruction": "call sub_1411C30B0",
            "refs": [
              {
                "addr": "0x1411c30b0",
                "name": "sub_1411C30B0"
              }
            ]
          },
          {
            "addr": "141285b4f",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141285b56",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141285b59",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "141285b5d",
            "instruction": "mov rdx, rsi",
            "label": "loc_141285B5D"
          },
          {
            "addr": "141285b60",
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
            "addr": "141285b66",
            "instruction": "nop"
          },
          {
            "addr": "141285b67",
            "instruction": "add rsp, 28h",
            "label": "loc_141285B67"
          },
          {
            "addr": "141285b6b",
            "instruction": "pop rsi"
          },
          {
            "addr": "141285b6c",
            "instruction": "pop rbp"
          },
          {
            "addr": "141285b6d",
            "instruction": "retn"
          },
          {
            "addr": "141285b70",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141285B70"
          },
          {
            "addr": "141285b75",
            "instruction": "push rbp"
          },
          {
            "addr": "141285b76",
            "instruction": "push rsi"
          },
          {
            "addr": "141285b77",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "141285b7b",
            "instruction": "lea rbp, [rdx+20h]"
          },
          {
            "addr": "141285b7f",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "var_10",
            "offset": "0x20",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x30",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x38",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x48",
            "size": "0x8",
            "type": "_QWORD"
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
      "instruction_count": 24,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    },
    {
      "addr": "0x1479720D0",
      "asm": {
        "name": "sub_1479720D0",
        "start_ea": "0x1479720d0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479720d0",
            "instruction": "mov rax, [rcx+200h]",
            "label": "sub_1479720D0"
          },
          {
            "addr": "1479720d7",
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
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 2,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ],
  "xrefs": {
    "result": [
      {
        "target": "0x147952F40",
        "resolved_addr": "0x147952f40",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x147953679",
            "from": "0x147953679",
            "to": "0x147952f40",
            "type": "code",
            "fn": {
              "addr": "0x147953200",
              "name": "sub_147953200",
              "size": "0xedf"
            }
          },
          {
            "direction": "to",
            "addr": "0x1479537ab",
            "from": "0x1479537ab",
            "to": "0x147952f40",
            "type": "code",
            "fn": {
              "addr": "0x147953200",
              "name": "sub_147953200",
              "size": "0xedf"
            }
          },
          {
            "direction": "to",
            "addr": "0x147979e7f",
            "from": "0x147979e7f",
            "to": "0x147952f40",
            "type": "code",
            "fn": {
              "addr": "0x147979d30",
              "name": "sub_147979D30",
              "size": "0x239"
            }
          },
          {
            "direction": "to",
            "addr": "0x147979ec2",
            "from": "0x147979ec2",
            "to": "0x147952f40",
            "type": "code",
            "fn": {
              "addr": "0x147979d30",
              "name": "sub_147979D30",
              "size": "0x239"
            }
          },
          {
            "direction": "to",
            "addr": "0x151fe935c",
            "from": "0x151fe935c",
            "to": "0x147952f40",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x1541f2c40",
            "from": "0x1541f2c40",
            "to": "0x147952f40",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 6,
        "error": null
      },
      {
        "target": "0x1479720D0",
        "resolved_addr": "0x1479720d0",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1505b39f0",
            "from": "0x1505b39f0",
            "to": "0x1479720d0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c3d924",
            "from": "0x150c3d924",
            "to": "0x1479720d0",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 2,
        "error": null
      },
      {
        "target": "0x1505B31B0",
        "resolved_addr": "0x1505b31b0",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x14793eeb0",
            "from": "0x14793eeb0",
            "to": "0x1505b31b0",
            "type": "data",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "direction": "to",
            "addr": "0x147985776",
            "from": "0x147985776",
            "to": "0x1505b31b0",
            "type": "data",
            "fn": {
              "addr": "0x147985750",
              "name": "sub_147985750",
              "size": "0x1ea2"
            }
          }
        ],
        "next_offset": null,
        "total": 2,
        "error": null
      }
    ]
  }
}
```
