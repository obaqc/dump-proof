# Full assembly capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Returned page lengths checked against instruction_count.

```json
{
  "addr": "0x142B71770",
  "pages": [
    {
      "addr": "0x142B71770",
      "asm": {
        "name": "sub_142B71770",
        "start_ea": "0x142b71770",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b71770",
            "instruction": "push rsi",
            "label": "sub_142B71770"
          },
          {
            "addr": "142b71771",
            "instruction": "push rdi"
          },
          {
            "addr": "142b71772",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142b71776",
            "instruction": "mov rsi, rcx"
          },
          {
            "addr": "142b71779",
            "instruction": "mov eax, cs:dword_1539D8A48",
            "refs": [
              {
                "addr": "0x1539d8a48",
                "name": "dword_1539D8A48"
              }
            ]
          },
          {
            "addr": "142b7177f",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "142b71785",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "142b7178e",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "142b71792",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "142b71798",
            "instruction": "jg loc_142B7184F",
            "refs": [
              {
                "addr": "0x142b7184f",
                "name": "loc_142B7184F"
              }
            ]
          },
          {
            "addr": "142b7179e",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_142B7179E",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142b717a5",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b717a8",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b717ac",
            "instruction": "mov edx, 58h ; 'X'"
          },
          {
            "addr": "142b717b1",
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
            "addr": "142b717b7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b717ba",
            "instruction": "jz short loc_142B7183A",
            "refs": [
              {
                "addr": "0x142b7183a",
                "name": "loc_142B7183A"
              }
            ]
          },
          {
            "addr": "142b717bc",
            "instruction": "mov rcx, 100000001h",
            "label": "loc_142B717BC"
          },
          {
            "addr": "142b717c6",
            "instruction": "mov [rax+8], rcx"
          },
          {
            "addr": "142b717ca",
            "instruction": "lea rcx, off_15031ADD0",
            "refs": [
              {
                "addr": "0x15031add0",
                "name": "off_15031ADD0"
              }
            ]
          },
          {
            "addr": "142b717d1",
            "instruction": "mov [rax], rcx"
          },
          {
            "addr": "142b717d4",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142b717d7",
            "instruction": "add rcx, 10h"
          },
          {
            "addr": "142b717db",
            "instruction": "mov rdx, 100000002h"
          },
          {
            "addr": "142b717e5",
            "instruction": "mov [rax+18h], rdx"
          },
          {
            "addr": "142b717e9",
            "instruction": "mov word ptr [rax+20h], 0"
          },
          {
            "addr": "142b717ef",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "142b717f2",
            "instruction": "movups xmmword ptr [rax+28h], xmm0"
          },
          {
            "addr": "142b717f6",
            "instruction": "mov dword ptr [rax+38h], 0"
          },
          {
            "addr": "142b717fd",
            "instruction": "lea rdx, off_1503BD700",
            "refs": [
              {
                "addr": "0x1503bd700",
                "name": "off_1503BD700"
              }
            ]
          },
          {
            "addr": "142b71804",
            "instruction": "mov [rax+10h], rdx"
          },
          {
            "addr": "142b71808",
            "instruction": "mov dword ptr [rax+40h], 0FFFFFFFFh"
          },
          {
            "addr": "142b7180f",
            "instruction": "mov qword ptr [rax+48h], 0"
          },
          {
            "addr": "142b71817",
            "instruction": "mov dword ptr [rax+50h], 1"
          },
          {
            "addr": "142b7181e",
            "instruction": "lea rdx, off_1538F9DE8",
            "refs": [
              {
                "addr": "0x1538f9de8",
                "name": "off_1538F9DE8"
              }
            ]
          },
          {
            "addr": "142b71825",
            "instruction": "mov [rax+30h], rdx"
          },
          {
            "addr": "142b71829",
            "instruction": "mov [rsi], rcx"
          },
          {
            "addr": "142b7182c",
            "instruction": "mov [rsi+8], rax"
          },
          {
            "addr": "142b71830",
            "instruction": "mov rax, rsi"
          },
          {
            "addr": "142b71833",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "142b71837",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b71838",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b71839",
            "instruction": "retn"
          },
          {
            "addr": "142b7183a",
            "instruction": "mov ecx, 58h ; 'X'",
            "label": "loc_142B7183A"
          },
          {
            "addr": "142b7183f",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "142b71842",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "142b71847",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "142b7184a",
            "instruction": "jmp loc_142B717BC",
            "refs": [
              {
                "addr": "0x142b717bc",
                "name": "loc_142B717BC"
              }
            ]
          },
          {
            "addr": "142b7184f",
            "instruction": "lea rcx, dword_1539D8A48",
            "label": "loc_142B7184F",
            "refs": [
              {
                "addr": "0x1539d8a48",
                "name": "dword_1539D8A48"
              }
            ]
          },
          {
            "addr": "142b71856",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "142b7185b",
            "instruction": "cmp cs:dword_1539D8A48, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539d8a48",
                "name": "dword_1539D8A48"
              }
            ]
          },
          {
            "addr": "142b71862",
            "instruction": "jnz loc_142B7179E",
            "refs": [
              {
                "addr": "0x142b7179e",
                "name": "loc_142B7179E"
              }
            ]
          },
          {
            "addr": "142b71868",
            "instruction": "lea rcx, dword_1539D8A48",
            "refs": [
              {
                "addr": "0x1539d8a48",
                "name": "dword_1539D8A48"
              }
            ]
          },
          {
            "addr": "142b7186f",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "142b71874",
            "instruction": "jmp loc_142B7179E",
            "refs": [
              {
                "addr": "0x142b7179e",
                "name": "loc_142B7179E"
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
      "instruction_count": 55,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
