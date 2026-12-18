# NetherNet assembly 0x1429845A0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 110; declared 110.

```json
{
  "addr": "0x1429845A0",
  "asm": {
    "name": "sub_1429845A0",
    "start_ea": "0x1429845a0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429845a0",
        "instruction": "push rbp",
        "label": "sub_1429845A0"
      },
      {
        "addr": "1429845a1",
        "instruction": "push rsi"
      },
      {
        "addr": "1429845a2",
        "instruction": "push rdi"
      },
      {
        "addr": "1429845a3",
        "instruction": "sub rsp, 60h"
      },
      {
        "addr": "1429845a7",
        "instruction": "lea rbp, [rsp+60h]"
      },
      {
        "addr": "1429845ac",
        "instruction": "mov [rbp+10h+var_18], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "1429845b4",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "1429845b7",
        "instruction": "mov [rbp+10h+var_20], rdx"
      },
      {
        "addr": "1429845bb",
        "instruction": "mov rcx, [rdx]"
      },
      {
        "addr": "1429845be",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429845c1",
        "instruction": "mov rax, [rax+28h]"
      },
      {
        "addr": "1429845c5",
        "instruction": "lea rdi, [rbp+10h+var_40]",
        "label": "loc_1429845C5"
      },
      {
        "addr": "1429845c9",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "1429845cc",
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
        "addr": "1429845d2",
        "instruction": "nop"
      },
      {
        "addr": "1429845d3",
        "instruction": "mov rcx, [rbp+10h+var_40]"
      },
      {
        "addr": "1429845d7",
        "instruction": "mov rax, [rbp+10h+var_28]"
      },
      {
        "addr": "1429845db",
        "instruction": "cmp [rbp+10h+var_30], 13h"
      },
      {
        "addr": "1429845e0",
        "instruction": "jnz short loc_14298461D",
        "refs": [
          {
            "addr": "0x14298461d",
            "name": "loc_14298461D"
          }
        ]
      },
      {
        "addr": "1429845e2",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429845e6",
        "instruction": "cmovnb rdi, rcx"
      },
      {
        "addr": "1429845ea",
        "instruction": "movdqu xmm0, xmmword ptr [rdi]"
      },
      {
        "addr": "1429845ee",
        "instruction": "movdqu xmm1, xmmword ptr [rdi+3]"
      },
      {
        "addr": "1429845f3",
        "instruction": "pcmpeqb xmm1, cs:xmmword_1503B2CD0",
        "refs": [
          {
            "addr": "0x1503b2cd0",
            "name": "xmmword_1503B2CD0"
          }
        ]
      },
      {
        "addr": "1429845fb",
        "instruction": "pcmpeqb xmm0, cs:xmmword_1503B2CE0",
        "refs": [
          {
            "addr": "0x1503b2ce0",
            "name": "xmmword_1503B2CE0"
          }
        ]
      },
      {
        "addr": "142984603",
        "instruction": "pand xmm0, xmm1"
      },
      {
        "addr": "142984607",
        "instruction": "pmovmskb edx, xmm0"
      },
      {
        "addr": "14298460b",
        "instruction": "cmp edx, 0FFFFh"
      },
      {
        "addr": "142984611",
        "instruction": "setz dil"
      },
      {
        "addr": "142984615",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142984619",
        "instruction": "jnb short loc_142984625",
        "refs": [
          {
            "addr": "0x142984625",
            "name": "loc_142984625"
          }
        ]
      },
      {
        "addr": "14298461b",
        "instruction": "jmp short loc_142984652",
        "refs": [
          {
            "addr": "0x142984652",
            "name": "loc_142984652"
          }
        ]
      },
      {
        "addr": "14298461d",
        "instruction": "xor edi, edi",
        "label": "loc_14298461D"
      },
      {
        "addr": "14298461f",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142984623",
        "instruction": "jb short loc_142984652",
        "refs": [
          {
            "addr": "0x142984652",
            "name": "loc_142984652"
          }
        ]
      },
      {
        "addr": "142984625",
        "instruction": "lea rdx, [rax+1]",
        "label": "loc_142984625"
      },
      {
        "addr": "142984629",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142984630",
        "instruction": "jb short loc_14298464D",
        "refs": [
          {
            "addr": "0x14298464d",
            "name": "loc_14298464D"
          }
        ]
      },
      {
        "addr": "142984632",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142984636",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "14298463a",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "14298463d",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142984641",
        "instruction": "jnb short loc_1429846B9",
        "refs": [
          {
            "addr": "0x1429846b9",
            "name": "loc_1429846B9"
          }
        ]
      },
      {
        "addr": "142984643",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142984647",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14298464a",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14298464d",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14298464D",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142984652",
        "instruction": "mov rcx, [rbp+10h+var_20]",
        "label": "loc_142984652"
      },
      {
        "addr": "142984656",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142984659",
        "instruction": "mov qword ptr [rcx], 0"
      },
      {
        "addr": "142984660",
        "instruction": "test dil, dil"
      },
      {
        "addr": "142984663",
        "instruction": "jz short loc_14298467F",
        "refs": [
          {
            "addr": "0x14298467f",
            "name": "loc_14298467F"
          }
        ]
      },
      {
        "addr": "142984665",
        "instruction": "add rsi, 228h"
      },
      {
        "addr": "14298466c",
        "instruction": "mov [rbp+10h+var_40], rax"
      },
      {
        "addr": "142984670",
        "instruction": "lea rdx, [rbp+10h+var_40]"
      },
      {
        "addr": "142984674",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142984677",
        "instruction": "call sub_14298A6D0",
        "refs": [
          {
            "addr": "0x14298a6d0",
            "name": "sub_14298A6D0"
          }
        ]
      },
      {
        "addr": "14298467c",
        "instruction": "nop"
      },
      {
        "addr": "14298467d",
        "instruction": "jmp short loc_142984697",
        "refs": [
          {
            "addr": "0x142984697",
            "name": "loc_142984697"
          }
        ]
      },
      {
        "addr": "14298467f",
        "instruction": "add rsi, 320h",
        "label": "loc_14298467F"
      },
      {
        "addr": "142984686",
        "instruction": "mov [rbp+10h+var_40], rax"
      },
      {
        "addr": "14298468a",
        "instruction": "lea rdx, [rbp+10h+var_40]"
      },
      {
        "addr": "14298468e",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142984691",
        "instruction": "call sub_14298A6D0",
        "refs": [
          {
            "addr": "0x14298a6d0",
            "name": "sub_14298A6D0"
          }
        ]
      },
      {
        "addr": "142984696",
        "instruction": "nop"
      },
      {
        "addr": "142984697",
        "instruction": "mov rax, [rbp+10h+var_20]",
        "label": "loc_142984697"
      },
      {
        "addr": "14298469b",
        "instruction": "mov rcx, [rax]"
      },
      {
        "addr": "14298469e",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429846a1",
        "instruction": "jz short loc_1429846B1",
        "refs": [
          {
            "addr": "0x1429846b1",
            "name": "loc_1429846B1"
          }
        ]
      },
      {
        "addr": "1429846a3",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429846a6",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429846aa",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "label": "loc_1429846AA",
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
        "addr": "1429846b0",
        "instruction": "nop"
      },
      {
        "addr": "1429846b1",
        "instruction": "add rsp, 60h",
        "label": "loc_1429846B1"
      },
      {
        "addr": "1429846b5",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429846b6",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429846b7",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429846b8",
        "instruction": "retn"
      },
      {
        "addr": "1429846b9",
        "instruction": "mov [rsp+70h+Reserved], 0; Reserved",
        "label": "loc_1429846B9",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "1429846c2",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "1429846c4",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "1429846c6",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "1429846c9",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "1429846cc",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "1429846e0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429846E0"
      },
      {
        "addr": "1429846e5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429846e6",
        "instruction": "push rsi"
      },
      {
        "addr": "1429846e7",
        "instruction": "push rdi"
      },
      {
        "addr": "1429846e8",
        "instruction": "sub rsp, 30h"
      },
      {
        "addr": "1429846ec",
        "instruction": "lea rbp, [rdx+60h]"
      },
      {
        "addr": "1429846f0",
        "instruction": "mov rax, [rbp+10h+var_20]"
      },
      {
        "addr": "1429846f4",
        "instruction": "mov rcx, [rax]"
      },
      {
        "addr": "1429846f7",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429846fa",
        "instruction": "jz short loc_14298470A",
        "refs": [
          {
            "addr": "0x14298470a",
            "name": "loc_14298470A"
          }
        ]
      },
      {
        "addr": "1429846fc",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429846ff",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142984703",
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
        "addr": "142984709",
        "instruction": "nop"
      },
      {
        "addr": "14298470a",
        "instruction": "add rsp, 30h",
        "label": "loc_14298470A"
      },
      {
        "addr": "14298470e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298470f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142984710",
        "instruction": "pop rbp"
      },
      {
        "addr": "142984711",
        "instruction": "retn"
      },
      {
        "addr": "142984720",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142984720"
      },
      {
        "addr": "142984725",
        "instruction": "push rbp"
      },
      {
        "addr": "142984726",
        "instruction": "push rsi"
      },
      {
        "addr": "142984727",
        "instruction": "push rdi"
      },
      {
        "addr": "142984728",
        "instruction": "sub rsp, 30h"
      },
      {
        "addr": "14298472c",
        "instruction": "lea rbp, [rdx+60h]"
      },
      {
        "addr": "142984730",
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
        "name": "Reserved",
        "offset": "0x20",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_40",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_30",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_28",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_20",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_18",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x78",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x88",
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
        "type": "_QWORD *"
      }
    ]
  },
  "instruction_count": 110,
  "total_instructions": 110,
  "cursor": {
    "done": true
  }
}
```
