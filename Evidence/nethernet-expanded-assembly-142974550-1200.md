# NetherNet assembly 0x142974550 offset 1200

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x142974550",
  "asm": {
    "name": "sub_142974550",
    "start_ea": "0x142974550",
    "segment": ".text",
    "lines": [
      {
        "addr": "142975c27",
        "instruction": "mov edx, 2"
      },
      {
        "addr": "142975c2c",
        "instruction": "call sub_140074400",
        "refs": [
          {
            "addr": "0x140074400",
            "name": "sub_140074400"
          }
        ]
      },
      {
        "addr": "142975c31",
        "instruction": "nop"
      },
      {
        "addr": "142975c32",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142975c39",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142975c3c",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142975c40",
        "instruction": "mov edx, 68h ; 'h'"
      },
      {
        "addr": "142975c45",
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
        "addr": "142975c4b",
        "instruction": "nop"
      },
      {
        "addr": "142975c4c",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "142975c4f",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142975c52",
        "instruction": "jz loc_142975E14",
        "refs": [
          {
            "addr": "0x142975e14",
            "name": "loc_142975E14"
          }
        ]
      },
      {
        "addr": "142975c58",
        "instruction": "mov rax, 100000001h",
        "label": "loc_142975C58"
      },
      {
        "addr": "142975c62",
        "instruction": "mov [r14+8], rax"
      },
      {
        "addr": "142975c66",
        "instruction": "lea rax, off_1503B3C60",
        "refs": [
          {
            "addr": "0x1503b3c60",
            "name": "off_1503B3C60"
          }
        ]
      },
      {
        "addr": "142975c6d",
        "instruction": "mov [r14], rax"
      },
      {
        "addr": "142975c70",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], rsi"
      },
      {
        "addr": "142975c77",
        "instruction": "mov eax, dword ptr [rbp+3A0h+var_B0]"
      },
      {
        "addr": "142975c7d",
        "instruction": "mov dword ptr [rbp+3A0h+var_210+8], eax"
      },
      {
        "addr": "142975c83",
        "instruction": "movups xmm0, [rbp+3A0h+var_B0+4]"
      },
      {
        "addr": "142975c8a",
        "instruction": "movups [rbp+3A0h+var_210+0Ch], xmm0"
      },
      {
        "addr": "142975c91",
        "instruction": "mov rbx, [rbp+3A0h+var_68]"
      },
      {
        "addr": "142975c98",
        "instruction": "mov eax, [rbx+0C6Ch]"
      },
      {
        "addr": "142975c9e",
        "instruction": "mov ecx, dword ptr [rbp+3A0h+var_F8]"
      },
      {
        "addr": "142975ca4",
        "instruction": "lea rdx, off_1503B3688",
        "refs": [
          {
            "addr": "0x1503b3688",
            "name": "off_1503B3688"
          }
        ]
      },
      {
        "addr": "142975cab",
        "instruction": "mov [r14+10h], rdx"
      },
      {
        "addr": "142975caf",
        "instruction": "mov [r14+18h], rsi"
      },
      {
        "addr": "142975cb3",
        "instruction": "mov [r14+20h], ecx"
      },
      {
        "addr": "142975cb7",
        "instruction": "movups xmm0, [rbp+3A0h+var_F8+4]"
      },
      {
        "addr": "142975cbe",
        "instruction": "movups xmmword ptr [r14+24h], xmm0"
      },
      {
        "addr": "142975cc3",
        "instruction": "cmp ax, 1"
      },
      {
        "addr": "142975cc7",
        "instruction": "adc eax, 0"
      },
      {
        "addr": "142975cca",
        "instruction": "mov [r14+38h], ax"
      },
      {
        "addr": "142975ccf",
        "instruction": "cmp ax, di"
      },
      {
        "addr": "142975cd2",
        "instruction": "cmovbe eax, edi"
      },
      {
        "addr": "142975cd5",
        "instruction": "mov [r14+3Ah], ax"
      },
      {
        "addr": "142975cda",
        "instruction": "lea rdx, [r14+40h]"
      },
      {
        "addr": "142975cde",
        "instruction": "lea rcx, [rbp+3A0h+var_210]",
        "label": "loc_142975CDE"
      },
      {
        "addr": "142975ce5",
        "instruction": "mov [rbp+3A0h+var_60], r14"
      },
      {
        "addr": "142975cec",
        "instruction": "call sub_140073810",
        "refs": [
          {
            "addr": "0x140073810",
            "name": "sub_140073810"
          }
        ]
      },
      {
        "addr": "142975cf1",
        "instruction": "nop"
      },
      {
        "addr": "142975cf2",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975cf9",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "142975cfc",
        "instruction": "add rax, 10h"
      },
      {
        "addr": "142975d00",
        "instruction": "mov dword ptr [rcx+60h], 0"
      },
      {
        "addr": "142975d07",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], rax"
      },
      {
        "addr": "142975d0e",
        "instruction": "mov qword ptr [rbp+3A0h+var_210+8], rcx"
      },
      {
        "addr": "142975d15",
        "instruction": "mov rdx, [rbp+3A0h+var_248]"
      },
      {
        "addr": "142975d1c",
        "instruction": "cmp rdx, [rbp+3A0h+var_240]"
      },
      {
        "addr": "142975d23",
        "instruction": "jz short loc_142975D39",
        "refs": [
          {
            "addr": "0x142975d39",
            "name": "loc_142975D39"
          }
        ]
      },
      {
        "addr": "142975d25",
        "instruction": "mov [rdx], rax"
      },
      {
        "addr": "142975d28",
        "instruction": "mov [rdx+8], rcx"
      },
      {
        "addr": "142975d2c",
        "instruction": "add [rbp+3A0h+var_248], 10h"
      },
      {
        "addr": "142975d34",
        "instruction": "jmp loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "142975d39",
        "instruction": "lea r8, [rbp+3A0h+var_210]",
        "label": "loc_142975D39"
      },
      {
        "addr": "142975d40",
        "instruction": "lea rcx, [rbp+3A0h+var_250]"
      },
      {
        "addr": "142975d47",
        "instruction": "call sub_1416E6F00",
        "refs": [
          {
            "addr": "0x1416e6f00",
            "name": "sub_1416E6F00"
          }
        ]
      },
      {
        "addr": "142975d4c",
        "instruction": "nop"
      },
      {
        "addr": "142975d4d",
        "instruction": "mov rsi, qword ptr [rbp+3A0h+var_210+8]",
        "label": "loc_142975D4D"
      },
      {
        "addr": "142975d54",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142975d57",
        "instruction": "jz loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "142975d5d",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142975d61",
        "instruction": "jnz loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "142975d67",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142975d6a",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142975d6d",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142975d70",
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
        "addr": "142975d76",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142975d7a",
        "instruction": "jnz loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "142975d80",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142975d83",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142975d87",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142975d8a",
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
        "addr": "142975d90",
        "instruction": "jmp loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "142975d95",
        "instruction": "mov ecx, 18h",
        "label": "loc_142975D95"
      },
      {
        "addr": "142975d9a",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975d9f",
        "instruction": "nop"
      },
      {
        "addr": "142975da0",
        "instruction": "jmp loc_1429745C5",
        "refs": [
          {
            "addr": "0x1429745c5",
            "name": "loc_1429745C5"
          }
        ]
      },
      {
        "addr": "142975da5",
        "instruction": "mov ecx, 2E8h",
        "label": "loc_142975DA5"
      },
      {
        "addr": "142975daa",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975daf",
        "instruction": "nop"
      },
      {
        "addr": "142975db0",
        "instruction": "jmp loc_1429753C5",
        "refs": [
          {
            "addr": "0x1429753c5",
            "name": "loc_1429753C5"
          }
        ]
      },
      {
        "addr": "142975db5",
        "instruction": "mov ecx, 18h",
        "label": "loc_142975DB5"
      },
      {
        "addr": "142975dba",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975dbf",
        "instruction": "nop"
      },
      {
        "addr": "142975dc0",
        "instruction": "jmp loc_1429755E8",
        "refs": [
          {
            "addr": "0x1429755e8",
            "name": "loc_1429755E8"
          }
        ]
      },
      {
        "addr": "142975dc5",
        "instruction": "mov ecx, 28h ; '('",
        "label": "loc_142975DC5"
      },
      {
        "addr": "142975dca",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975dcf",
        "instruction": "nop"
      },
      {
        "addr": "142975dd0",
        "instruction": "jmp loc_1429756C0",
        "refs": [
          {
            "addr": "0x1429756c0",
            "name": "loc_1429756C0"
          }
        ]
      },
      {
        "addr": "142975dd5",
        "instruction": "mov ecx, 100h",
        "label": "loc_142975DD5"
      },
      {
        "addr": "142975dda",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975ddf",
        "instruction": "nop"
      },
      {
        "addr": "142975de0",
        "instruction": "jmp loc_142975975",
        "refs": [
          {
            "addr": "0x142975975",
            "name": "loc_142975975"
          }
        ]
      },
      {
        "addr": "142975de5",
        "instruction": "mov ecx, 70h ; 'p'",
        "label": "loc_142975DE5"
      },
      {
        "addr": "142975dea",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975def",
        "instruction": "nop"
      },
      {
        "addr": "142975df0",
        "instruction": "jmp loc_14297530F",
        "refs": [
          {
            "addr": "0x14297530f",
            "name": "loc_14297530F"
          }
        ]
      },
      {
        "addr": "142975df5",
        "instruction": "mov rcx, r12",
        "label": "loc_142975DF5"
      },
      {
        "addr": "142975df8",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975dfd",
        "instruction": "nop"
      },
      {
        "addr": "142975dfe",
        "instruction": "jmp loc_1429754B3",
        "refs": [
          {
            "addr": "0x1429754b3",
            "name": "loc_1429754B3"
          }
        ]
      },
      {
        "addr": "142975e03",
        "instruction": "mov rcx, r12",
        "label": "loc_142975E03"
      },
      {
        "addr": "142975e06",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975e0b",
        "instruction": "nop"
      },
      {
        "addr": "142975e0c",
        "instruction": "xor r15d, r15d"
      },
      {
        "addr": "142975e0f",
        "instruction": "jmp loc_142975535",
        "refs": [
          {
            "addr": "0x142975535",
            "name": "loc_142975535"
          }
        ]
      },
      {
        "addr": "142975e14",
        "instruction": "mov ecx, 68h ; 'h'",
        "label": "loc_142975E14"
      },
      {
        "addr": "142975e19",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142975e1e",
        "instruction": "nop"
      },
      {
        "addr": "142975e1f",
        "instruction": "jmp loc_142975C58",
        "refs": [
          {
            "addr": "0x142975c58",
            "name": "loc_142975C58"
          }
        ]
      },
      {
        "addr": "142975e24",
        "instruction": "call sub_1408AA080",
        "label": "loc_142975E24",
        "refs": [
          {
            "addr": "0x1408aa080",
            "name": "sub_1408AA080"
          }
        ]
      },
      {
        "addr": "142975e2a",
        "instruction": "mov [rsp+420h+Reserved], 0; Reserved",
        "label": "loc_142975E2A",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "142975e33",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "142975e35",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "142975e37",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "142975e3a",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "142975e3d",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "142975e44",
        "instruction": "call sub_1408AA080",
        "label": "loc_142975E44",
        "refs": [
          {
            "addr": "0x1408aa080",
            "name": "sub_1408AA080"
          }
        ]
      },
      {
        "addr": "142975e4a",
        "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
        "label": "loc_142975E4A",
        "refs": [
          {
            "addr": "0x1408aa060",
            "name": "unknown_libname_5"
          }
        ]
      },
      {
        "addr": "142975e60",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142975E60"
      },
      {
        "addr": "142975e65",
        "instruction": "push rbp"
      },
      {
        "addr": "142975e66",
        "instruction": "push r15"
      },
      {
        "addr": "142975e68",
        "instruction": "push r14"
      },
      {
        "addr": "142975e6a",
        "instruction": "push r13"
      },
      {
        "addr": "142975e6c",
        "instruction": "push r12"
      },
      {
        "addr": "142975e6e",
        "instruction": "push rsi"
      },
      {
        "addr": "142975e6f",
        "instruction": "push rdi"
      },
      {
        "addr": "142975e70",
        "instruction": "push rbx"
      },
      {
        "addr": "142975e71",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142975e75",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142975e7c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142975e81",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142975e88",
        "instruction": "call sub_1408AF1B0",
        "refs": [
          {
            "addr": "0x1408af1b0",
            "name": "sub_1408AF1B0"
          }
        ]
      },
      {
        "addr": "142975e8d",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142975e92",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142975e96",
        "instruction": "pop rbx"
      },
      {
        "addr": "142975e97",
        "instruction": "pop rdi"
      },
      {
        "addr": "142975e98",
        "instruction": "pop rsi"
      },
      {
        "addr": "142975e99",
        "instruction": "pop r12"
      },
      {
        "addr": "142975e9b",
        "instruction": "pop r13"
      },
      {
        "addr": "142975e9d",
        "instruction": "pop r14"
      },
      {
        "addr": "142975e9f",
        "instruction": "pop r15"
      },
      {
        "addr": "142975ea1",
        "instruction": "pop rbp"
      },
      {
        "addr": "142975ea2",
        "instruction": "retn"
      },
      {
        "addr": "142975eb0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142975EB0"
      },
      {
        "addr": "142975eb5",
        "instruction": "push rbp"
      },
      {
        "addr": "142975eb6",
        "instruction": "push r15"
      },
      {
        "addr": "142975eb8",
        "instruction": "push r14"
      },
      {
        "addr": "142975eba",
        "instruction": "push r13"
      },
      {
        "addr": "142975ebc",
        "instruction": "push r12"
      },
      {
        "addr": "142975ebe",
        "instruction": "push rsi"
      },
      {
        "addr": "142975ebf",
        "instruction": "push rdi"
      },
      {
        "addr": "142975ec0",
        "instruction": "push rbx"
      },
      {
        "addr": "142975ec1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142975ec5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142975ecc",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142975ed1",
        "instruction": "mov edx, 68h ; 'h'"
      },
      {
        "addr": "142975ed6",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975edd",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142975ee2",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142975ee7",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142975eeb",
        "instruction": "pop rbx"
      },
      {
        "addr": "142975eec",
        "instruction": "pop rdi"
      },
      {
        "addr": "142975eed",
        "instruction": "pop rsi"
      },
      {
        "addr": "142975eee",
        "instruction": "pop r12"
      },
      {
        "addr": "142975ef0",
        "instruction": "pop r13"
      },
      {
        "addr": "142975ef2",
        "instruction": "pop r14"
      },
      {
        "addr": "142975ef4",
        "instruction": "pop r15"
      },
      {
        "addr": "142975ef6",
        "instruction": "pop rbp"
      },
      {
        "addr": "142975ef7",
        "instruction": "retn"
      },
      {
        "addr": "142975f00",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142975F00"
      },
      {
        "addr": "142975f05",
        "instruction": "push rbp"
      },
      {
        "addr": "142975f06",
        "instruction": "push r15"
      },
      {
        "addr": "142975f08",
        "instruction": "push r14"
      },
      {
        "addr": "142975f0a",
        "instruction": "push r13"
      },
      {
        "addr": "142975f0c",
        "instruction": "push r12"
      },
      {
        "addr": "142975f0e",
        "instruction": "push rsi"
      },
      {
        "addr": "142975f0f",
        "instruction": "push rdi"
      },
      {
        "addr": "142975f10",
        "instruction": "push rbx"
      },
      {
        "addr": "142975f11",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142975f15",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142975f1c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142975f21",
        "instruction": "mov edx, 70h ; 'p'"
      },
      {
        "addr": "142975f26",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975f2d",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142975f32",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142975f37",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142975f3b",
        "instruction": "pop rbx"
      },
      {
        "addr": "142975f3c",
        "instruction": "pop rdi"
      },
      {
        "addr": "142975f3d",
        "instruction": "pop rsi"
      },
      {
        "addr": "142975f3e",
        "instruction": "pop r12"
      },
      {
        "addr": "142975f40",
        "instruction": "pop r13"
      },
      {
        "addr": "142975f42",
        "instruction": "pop r14"
      },
      {
        "addr": "142975f44",
        "instruction": "pop r15"
      },
      {
        "addr": "142975f46",
        "instruction": "pop rbp"
      },
      {
        "addr": "142975f47",
        "instruction": "retn"
      },
      {
        "addr": "142975f50",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142975F50"
      },
      {
        "addr": "142975f55",
        "instruction": "push rbp"
      },
      {
        "addr": "142975f56",
        "instruction": "push r15"
      },
      {
        "addr": "142975f58",
        "instruction": "push r14"
      },
      {
        "addr": "142975f5a",
        "instruction": "push r13"
      },
      {
        "addr": "142975f5c",
        "instruction": "push r12"
      },
      {
        "addr": "142975f5e",
        "instruction": "push rsi"
      },
      {
        "addr": "142975f5f",
        "instruction": "push rdi"
      },
      {
        "addr": "142975f60",
        "instruction": "push rbx"
      },
      {
        "addr": "142975f61",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142975f65",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142975f6c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142975f71",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142975f78",
        "instruction": "call sub_1408AF1B0",
        "refs": [
          {
            "addr": "0x1408af1b0",
            "name": "sub_1408AF1B0"
          }
        ]
      },
      {
        "addr": "142975f7d",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142975f82",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142975f86",
        "instruction": "pop rbx"
      },
      {
        "addr": "142975f87",
        "instruction": "pop rdi"
      },
      {
        "addr": "142975f88",
        "instruction": "pop rsi"
      },
      {
        "addr": "142975f89",
        "instruction": "pop r12"
      },
      {
        "addr": "142975f8b",
        "instruction": "pop r13"
      },
      {
        "addr": "142975f8d",
        "instruction": "pop r14"
      },
      {
        "addr": "142975f8f",
        "instruction": "pop r15"
      },
      {
        "addr": "142975f91",
        "instruction": "pop rbp"
      },
      {
        "addr": "142975f92",
        "instruction": "retn"
      },
      {
        "addr": "142975fa0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142975FA0"
      },
      {
        "addr": "142975fa5",
        "instruction": "push rbp"
      },
      {
        "addr": "142975fa6",
        "instruction": "push r15"
      },
      {
        "addr": "142975fa8",
        "instruction": "push r14"
      },
      {
        "addr": "142975faa",
        "instruction": "push r13"
      },
      {
        "addr": "142975fac",
        "instruction": "push r12"
      },
      {
        "addr": "142975fae",
        "instruction": "push rsi"
      },
      {
        "addr": "142975faf",
        "instruction": "push rdi"
      },
      {
        "addr": "142975fb0",
        "instruction": "push rbx"
      },
      {
        "addr": "142975fb1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142975fb5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142975fbc",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142975fc1",
        "instruction": "lea rcx, [rbp+3A0h+var_140]"
      },
      {
        "addr": "142975fc8",
        "instruction": "call sub_1408AF1B0",
        "refs": [
          {
            "addr": "0x1408af1b0",
            "name": "sub_1408AF1B0"
          }
        ]
      },
      {
        "addr": "142975fcd",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142975fd2",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142975fd6",
        "instruction": "pop rbx"
      },
      {
        "addr": "142975fd7",
        "instruction": "pop rdi"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x78",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_3F8",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3F0",
        "offset": "0x88",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_3E8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3E0",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D0",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3C8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xc0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_380",
        "offset": "0xf8",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_270",
        "offset": "0x208",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_26C",
        "offset": "0x20c",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_266",
        "offset": "0x212",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_250",
        "offset": "0x228",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_248",
        "offset": "0x230",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_240",
        "offset": "0x238",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_238",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_230",
        "offset": "0x248",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_228",
        "offset": "0x250",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_220",
        "offset": "0x258",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x268",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0x278",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x280",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1D8",
        "offset": "0x2a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1B8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x2d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x2d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x338",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_130",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x370",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x390",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x398",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x3a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x3c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x3d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x3f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x400",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x408",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x410",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x420",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x428",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x478",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x480",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x490",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD *"
      },
      {
        "name": "arg1",
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1944,
  "cursor": {
    "next": 1440
  }
}
```
