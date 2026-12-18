# Full assembly capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Page lengths checked against instruction_count.

```json
{
  "addr": "0x142373340",
  "pages": [
    {
      "addr": "0x142373340",
      "asm": {
        "name": "sub_142373340",
        "start_ea": "0x142373340",
        "segment": ".text",
        "lines": [
          {
            "addr": "142373340",
            "instruction": "push rbp",
            "label": "sub_142373340"
          },
          {
            "addr": "142373341",
            "instruction": "push rsi"
          },
          {
            "addr": "142373342",
            "instruction": "push rdi"
          },
          {
            "addr": "142373343",
            "instruction": "push rbx"
          },
          {
            "addr": "142373344",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "142373348",
            "instruction": "lea rbp, [rsp+30h]"
          },
          {
            "addr": "14237334d",
            "instruction": "mov [rbp+20h+var_20], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "142373355",
            "instruction": "mov rsi, r8"
          },
          {
            "addr": "142373358",
            "instruction": "mov rdi, rdx"
          },
          {
            "addr": "14237335b",
            "instruction": "cmp byte ptr [rdx+24h], 2"
          },
          {
            "addr": "14237335f",
            "instruction": "jz short loc_142373364",
            "refs": [
              {
                "addr": "0x142373364",
                "name": "loc_142373364"
              }
            ]
          },
          {
            "addr": "142373361",
            "instruction": "mov rdi, [rdi]"
          },
          {
            "addr": "142373364",
            "instruction": "cmp cl, 4; switch 5 cases",
            "label": "loc_142373364",
            "comments": [
              "switch 5 cases"
            ]
          },
          {
            "addr": "142373367",
            "instruction": "ja def_14237337E; jumptable 000000014237337E default case",
            "refs": [
              {
                "addr": "0x142373446",
                "name": "def_14237337E"
              }
            ]
          },
          {
            "addr": "14237336d",
            "instruction": "movzx eax, cl"
          },
          {
            "addr": "142373370",
            "instruction": "lea rcx, jpt_14237337E",
            "refs": [
              {
                "addr": "0x150394160",
                "name": "jpt_14237337E"
              }
            ]
          },
          {
            "addr": "142373377",
            "instruction": "movsxd rax, ds:(jpt_14237337E - 150394160h)[rcx+rax*4]",
            "refs": [
              {
                "addr": "0x150394160",
                "name": "jpt_14237337E"
              }
            ]
          },
          {
            "addr": "14237337b",
            "instruction": "add rax, rcx"
          },
          {
            "addr": "14237337e",
            "instruction": "jmp rax; switch jump",
            "comments": [
              "switch jump"
            ],
            "refs": [
              {
                "addr": "0x142373380",
                "name": "loc_142373380"
              },
              {
                "addr": "0x1423733db",
                "name": "loc_1423733DB"
              },
              {
                "addr": "0x14237344a",
                "name": "loc_14237344A"
              },
              {
                "addr": "0x142373467",
                "name": "loc_142373467"
              },
              {
                "addr": "0x142373472",
                "name": "loc_142373472"
              }
            ]
          },
          {
            "addr": "142373380",
            "instruction": "mov eax, cs:dword_1539CB440; jumptable 000000014237337E case 0",
            "label": "loc_142373380",
            "comments": [
              "jumptable 000000014237337E case 0"
            ],
            "refs": [
              {
                "addr": "0x1539cb440",
                "name": "dword_1539CB440"
              }
            ]
          },
          {
            "addr": "142373386",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "14237338c",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "142373395",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "142373399",
            "instruction": "lea rsi, dword_1539CB428",
            "refs": [
              {
                "addr": "0x1539cb428",
                "name": "dword_1539CB428"
              }
            ]
          },
          {
            "addr": "1423733a0",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "1423733a6",
            "instruction": "jle loc_14237348D",
            "refs": [
              {
                "addr": "0x14237348d",
                "name": "loc_14237348D"
              }
            ]
          },
          {
            "addr": "1423733ac",
            "instruction": "lea rcx, dword_1539CB440",
            "refs": [
              {
                "addr": "0x1539cb440",
                "name": "dword_1539CB440"
              }
            ]
          },
          {
            "addr": "1423733b3",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "1423733b8",
            "instruction": "cmp cs:dword_1539CB440, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539cb440",
                "name": "dword_1539CB440"
              }
            ]
          },
          {
            "addr": "1423733bf",
            "instruction": "jnz loc_14237348D",
            "refs": [
              {
                "addr": "0x14237348d",
                "name": "loc_14237348D"
              }
            ]
          },
          {
            "addr": "1423733c5",
            "instruction": "call sub_142373560",
            "refs": [
              {
                "addr": "0x142373560",
                "name": "sub_142373560"
              }
            ]
          },
          {
            "addr": "1423733ca",
            "instruction": "lea rcx, dword_1539CB440",
            "refs": [
              {
                "addr": "0x1539cb440",
                "name": "dword_1539CB440"
              }
            ]
          },
          {
            "addr": "1423733d1",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "1423733d6",
            "instruction": "jmp loc_14237348D",
            "refs": [
              {
                "addr": "0x14237348d",
                "name": "loc_14237348D"
              }
            ]
          },
          {
            "addr": "1423733db",
            "instruction": "lea rax, sub_142373340; jumptable 000000014237337E case 4",
            "label": "loc_1423733DB",
            "comments": [
              "jumptable 000000014237337E case 4"
            ],
            "refs": [
              {
                "addr": "0x142373340",
                "name": "sub_142373340"
              }
            ]
          },
          {
            "addr": "1423733e2",
            "instruction": "mov [rsi+10h], rax"
          },
          {
            "addr": "1423733e6",
            "instruction": "mov dword ptr [rsi+20h], 4AE46644h"
          },
          {
            "addr": "1423733ed",
            "instruction": "lea rax, sub_142373510",
            "refs": [
              {
                "addr": "0x142373510",
                "name": "sub_142373510"
              }
            ]
          },
          {
            "addr": "1423733f4",
            "instruction": "mov [rsi+18h], rax"
          },
          {
            "addr": "1423733f8",
            "instruction": "mov byte ptr [rsi+24h], 1"
          },
          {
            "addr": "1423733fc",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142373403",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142373406",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14237340a",
            "instruction": "mov edx, 0C0h"
          },
          {
            "addr": "14237340f",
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
            "addr": "142373415",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142373418",
            "instruction": "jz short loc_142373499",
            "refs": [
              {
                "addr": "0x142373499",
                "name": "loc_142373499"
              }
            ]
          },
          {
            "addr": "14237341a",
            "instruction": "mov [rbp+20h+var_28], rax",
            "label": "loc_14237341A"
          },
          {
            "addr": "14237341e",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142373421",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142373424",
            "instruction": "call sub_14094B110",
            "refs": [
              {
                "addr": "0x14094b110",
                "name": "sub_14094B110"
              }
            ]
          },
          {
            "addr": "142373429",
            "instruction": "nop"
          },
          {
            "addr": "14237342a",
            "instruction": "mov rcx, [rbp+20h+var_28]"
          },
          {
            "addr": "14237342e",
            "instruction": "add rcx, 60h ; '`'"
          },
          {
            "addr": "142373432",
            "instruction": "add rdi, 60h ; '`'"
          },
          {
            "addr": "142373436",
            "instruction": "mov rdx, rdi",
            "label": "loc_142373436"
          },
          {
            "addr": "142373439",
            "instruction": "call sub_14094B110",
            "refs": [
              {
                "addr": "0x14094b110",
                "name": "sub_14094B110"
              }
            ]
          },
          {
            "addr": "14237343e",
            "instruction": "nop"
          },
          {
            "addr": "14237343f",
            "instruction": "mov rax, [rbp+20h+var_28]",
            "label": "loc_14237343F"
          },
          {
            "addr": "142373443",
            "instruction": "mov [rsi], rax"
          },
          {
            "addr": "142373446",
            "instruction": "xor esi, esi; jumptable 000000014237337E default case",
            "label": "def_14237337E",
            "comments": [
              "jumptable 000000014237337E default case"
            ]
          },
          {
            "addr": "142373448",
            "instruction": "jmp short loc_14237348D",
            "refs": [
              {
                "addr": "0x14237348d",
                "name": "loc_14237348D"
              }
            ]
          },
          {
            "addr": "14237344a",
            "instruction": "mov rcx, rdi; jumptable 000000014237337E case 2",
            "label": "loc_14237344A",
            "comments": [
              "jumptable 000000014237337E case 2"
            ]
          },
          {
            "addr": "14237344d",
            "instruction": "mov rdx, rsi; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142373450",
            "instruction": "call sub_1418531F0",
            "refs": [
              {
                "addr": "0x1418531f0",
                "name": "sub_1418531F0"
              }
            ]
          },
          {
            "addr": "142373455",
            "instruction": "add rdi, 60h ; '`'"
          },
          {
            "addr": "142373459",
            "instruction": "lea rdx, [rsi+60h]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "14237345d",
            "instruction": "mov rcx, rdi; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142373460",
            "instruction": "call sub_1418531F0",
            "refs": [
              {
                "addr": "0x1418531f0",
                "name": "sub_1418531F0"
              }
            ]
          },
          {
            "addr": "142373465",
            "instruction": "jmp short loc_14237348D",
            "refs": [
              {
                "addr": "0x14237348d",
                "name": "loc_14237348D"
              }
            ]
          },
          {
            "addr": "142373467",
            "instruction": "xor eax, eax; jumptable 000000014237337E case 3",
            "label": "loc_142373467",
            "comments": [
              "jumptable 000000014237337E case 3"
            ]
          },
          {
            "addr": "142373469",
            "instruction": "cmp rdi, rsi"
          },
          {
            "addr": "14237346c",
            "instruction": "cmovnz rsi, rax"
          },
          {
            "addr": "142373470",
            "instruction": "jmp short loc_14237348D",
            "refs": [
              {
                "addr": "0x14237348d",
                "name": "loc_14237348D"
              }
            ]
          },
          {
            "addr": "142373472",
            "instruction": "mov rcx, rdi; jumptable 000000014237337E case 1",
            "label": "loc_142373472",
            "comments": [
              "jumptable 000000014237337E case 1"
            ]
          },
          {
            "addr": "142373475",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "142373478",
            "instruction": "call sub_14097AAA0",
            "refs": [
              {
                "addr": "0x14097aaa0",
                "name": "sub_14097AAA0"
              }
            ]
          },
          {
            "addr": "14237347d",
            "instruction": "add rdi, 60h ; '`'"
          },
          {
            "addr": "142373481",
            "instruction": "lea rdx, [rsi+60h]"
          },
          {
            "addr": "142373485",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142373488",
            "instruction": "call sub_14097AAA0",
            "refs": [
              {
                "addr": "0x14097aaa0",
                "name": "sub_14097AAA0"
              }
            ]
          },
          {
            "addr": "14237348d",
            "instruction": "mov rax, rsi",
            "label": "loc_14237348D"
          },
          {
            "addr": "142373490",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "142373494",
            "instruction": "pop rbx"
          },
          {
            "addr": "142373495",
            "instruction": "pop rdi"
          },
          {
            "addr": "142373496",
            "instruction": "pop rsi"
          },
          {
            "addr": "142373497",
            "instruction": "pop rbp"
          },
          {
            "addr": "142373498",
            "instruction": "retn"
          },
          {
            "addr": "142373499",
            "instruction": "mov ecx, 0C0h",
            "label": "loc_142373499"
          },
          {
            "addr": "14237349e",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "1423734a1",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1423734a6",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "1423734a9",
            "instruction": "jmp loc_14237341A",
            "refs": [
              {
                "addr": "0x14237341a",
                "name": "loc_14237341A"
              }
            ]
          },
          {
            "addr": "1423734b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1423734B0"
          },
          {
            "addr": "1423734b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1423734b6",
            "instruction": "push rsi"
          },
          {
            "addr": "1423734b7",
            "instruction": "push rdi"
          },
          {
            "addr": "1423734b8",
            "instruction": "push rbx"
          },
          {
            "addr": "1423734b9",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "1423734bd",
            "instruction": "lea rbp, [rdx+30h]"
          },
          {
            "addr": "1423734c1",
            "instruction": "mov rcx, [rbp+20h+var_28]"
          },
          {
            "addr": "1423734c5",
            "instruction": "call sub_14091E260",
            "refs": [
              {
                "addr": "0x14091e260",
                "name": "sub_14091E260"
              }
            ]
          },
          {
            "addr": "1423734ca",
            "instruction": "nop"
          },
          {
            "addr": "1423734cb",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "1423734cf",
            "instruction": "pop rbx"
          },
          {
            "addr": "1423734d0",
            "instruction": "pop rdi"
          },
          {
            "addr": "1423734d1",
            "instruction": "pop rsi"
          },
          {
            "addr": "1423734d2",
            "instruction": "pop rbp"
          },
          {
            "addr": "1423734d3",
            "instruction": "retn"
          },
          {
            "addr": "1423734e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1423734E0"
          },
          {
            "addr": "1423734e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1423734e6",
            "instruction": "push rsi"
          },
          {
            "addr": "1423734e7",
            "instruction": "push rdi"
          },
          {
            "addr": "1423734e8",
            "instruction": "push rbx"
          },
          {
            "addr": "1423734e9",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "1423734ed",
            "instruction": "lea rbp, [rdx+30h]"
          },
          {
            "addr": "1423734f1",
            "instruction": "mov edx, 0C0h"
          },
          {
            "addr": "1423734f6",
            "instruction": "mov rcx, [rbp+20h+var_28]"
          },
          {
            "addr": "1423734fa",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1423734ff",
            "instruction": "nop"
          },
          {
            "addr": "142373500",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "142373504",
            "instruction": "pop rbx"
          },
          {
            "addr": "142373505",
            "instruction": "pop rdi"
          },
          {
            "addr": "142373506",
            "instruction": "pop rsi"
          },
          {
            "addr": "142373507",
            "instruction": "pop rbp"
          },
          {
            "addr": "142373508",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "var_28",
            "offset": "0x28",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_20",
            "offset": "0x30",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x50",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x58",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "int *",
        "arguments": [
          {
            "name": "arg0",
            "type": "char"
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
      "instruction_count": 126,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
