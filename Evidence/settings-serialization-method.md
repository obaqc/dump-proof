# Network serialization method and constructor final page

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Method offset 0; constructor offset 600.

```json
{
  "pseudocode": {
    "addr": "0x142B6C710",
    "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_142B6C710(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int64 v3; // rbx\n  __int64 v5; // rax\n  __int64 result; // rax\n  __int64 v7; // rsi\n  __int128 v8; // [rsp+20h] [rbp-20h]\n\n  v3 = *(_QWORD *)(a1 + 248); /*0x142b6c725*/\n  if ( !v3\n    || ((v5 = *(_QWORD *)(v3 + 112)) == 0\n      ? (result = *(_QWORD *)(v3 + 104), v8 = (unsigned __int64)result)\n      : (_InterlockedIncrement((volatile signed __int32 *)(v5 + 8)),\n         result = *(_QWORD *)(v3 + 104),\n         v8 = *(_OWORD *)(v3 + 104)),\n        !result || !*(_BYTE *)result) )\n  {\n    sub_1408ADBD0(a1, a2, a3); /*0x142b6c8d7*/\n  }\n  if ( *(_DWORD *)(v3 + 24) ) /*0x142b6c7c0*/\n  {\n    result = *(_QWORD *)(v3 + 32); /*0x142b6c7c6*/\n    if ( result && (result = (*(__int64 (__fastcall **)(__int64))(result + 16))(v3 + 32), (_BYTE)result) ) /*0x142b6c7e0*/\n    {\n      *(_DWORD *)(v3 + 24) = 0; /*0x142b6c7e6*/\n      result = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)(v3 + 16) + 16LL))(v3 + 16); /*0x142b6c7f5*/\n    }\n    else\n    {\n      *(_DWORD *)(v3 + 24) = 2; /*0x142b6c7fe*/\n    }\n  }\n  if ( *((_QWORD *)&v8 + 1) ) /*0x142b6c813*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v8 + 1) + 8LL)) ) /*0x142b6c815*/\n    {\n      result = (***((__int64 (__fastcall ****)(_QWORD))&v8 + 1))(*((_QWORD *)&v8 + 1)); /*0x142b6c824*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v8 + 1) + 12LL)) ) /*0x142b6c82a*/\n        result = (*(__int64 (__fastcall **)(_QWORD))(**((_QWORD **)&v8 + 1) + 8LL))(*((_QWORD *)&v8 + 1)); /*0x142b6c83a*/\n    }\n  }\n  v7 = *(_QWORD *)(a1 + 256); /*0x142b6c87c*/\n  if ( *(_DWORD *)(v7 + 8) ) /*0x142b6c883*/\n  {\n    result = *(_QWORD *)(v7 + 16); /*0x142b6c889*/\n    if ( result && (result = (*(__int64 (__fastcall **)(__int64))(result + 16))(v7 + 16), (_BYTE)result) ) /*0x142b6c8a2*/\n    {\n      *(_DWORD *)(v7 + 8) = 0; /*0x142b6c8a4*/\n      return _guard_dispatch_icall_fptr(); /*0x142b6c8c4*/\n    }\n    else\n    {\n      *(_DWORD *)(v7 + 8) = 2; /*0x142b6c8c7*/\n    }\n  }\n  return result; /*0x142b6c8bc*/\n}",
    "refs": [
      {
        "addr": "0x1408adbd0",
        "name": "sub_1408ADBD0"
      },
      {
        "addr": "0x150cc7010",
        "name": "__guard_dispatch_icall_fptr"
      }
    ]
  },
  "assembly": {
    "addr": "0x142B6C710",
    "asm": {
      "name": "sub_142B6C710",
      "start_ea": "0x142b6c710",
      "segment": ".text",
      "lines": [
        {
          "addr": "142b6c710",
          "instruction": "push rbp",
          "label": "sub_142B6C710"
        },
        {
          "addr": "142b6c711",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6c712",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6c713",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6c714",
          "instruction": "sub rsp, 48h"
        },
        {
          "addr": "142b6c718",
          "instruction": "lea rbp, [rsp+40h]"
        },
        {
          "addr": "142b6c71d",
          "instruction": "mov [rbp+20h+var_20], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "142b6c725",
          "instruction": "mov rbx, [rcx+0F8h]"
        },
        {
          "addr": "142b6c72c",
          "instruction": "test rbx, rbx"
        },
        {
          "addr": "142b6c72f",
          "instruction": "jz loc_142B6C8D7",
          "refs": [
            {
              "addr": "0x142b6c8d7",
              "name": "loc_142B6C8D7"
            }
          ]
        },
        {
          "addr": "142b6c735",
          "instruction": "mov rsi, rcx"
        },
        {
          "addr": "142b6c738",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "142b6c73b",
          "instruction": "movaps [rbp+20h+var_40], xmm0"
        },
        {
          "addr": "142b6c73f",
          "instruction": "mov [rbp+20h+var_30], 0"
        },
        {
          "addr": "142b6c747",
          "instruction": "mov rax, [rbx+70h]"
        },
        {
          "addr": "142b6c74b",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6c74e",
          "instruction": "jz short loc_142B6C79A",
          "refs": [
            {
              "addr": "0x142b6c79a",
              "name": "loc_142B6C79A"
            }
          ]
        },
        {
          "addr": "142b6c750",
          "instruction": "lock inc dword ptr [rax+8]"
        },
        {
          "addr": "142b6c754",
          "instruction": "mov rdi, qword ptr [rbp+20h+var_40+8]"
        },
        {
          "addr": "142b6c758",
          "instruction": "movups xmm0, xmmword ptr [rbx+68h]"
        },
        {
          "addr": "142b6c75c",
          "instruction": "mov rax, [rbx+68h]"
        },
        {
          "addr": "142b6c760",
          "instruction": "movaps [rbp+20h+var_40], xmm0"
        },
        {
          "addr": "142b6c764",
          "instruction": "test rdi, rdi"
        },
        {
          "addr": "142b6c767",
          "instruction": "jz short loc_142B6C7AA",
          "refs": [
            {
              "addr": "0x142b6c7aa",
              "name": "loc_142B6C7AA"
            }
          ]
        },
        {
          "addr": "142b6c769",
          "instruction": "lock dec dword ptr [rdi+8]"
        },
        {
          "addr": "142b6c76d",
          "instruction": "jnz short loc_142B6C794",
          "refs": [
            {
              "addr": "0x142b6c794",
              "name": "loc_142B6C794"
            }
          ]
        },
        {
          "addr": "142b6c76f",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "142b6c772",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6c775",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "142b6c778",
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
          "addr": "142b6c77e",
          "instruction": "lock dec dword ptr [rdi+0Ch]"
        },
        {
          "addr": "142b6c782",
          "instruction": "jnz short loc_142B6C794",
          "refs": [
            {
              "addr": "0x142b6c794",
              "name": "loc_142B6C794"
            }
          ]
        },
        {
          "addr": "142b6c784",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "142b6c787",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6c78b",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "142b6c78e",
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
          "addr": "142b6c794",
          "instruction": "mov rax, qword ptr [rbp+20h+var_40]",
          "label": "loc_142B6C794"
        },
        {
          "addr": "142b6c798",
          "instruction": "jmp short loc_142B6C7AA",
          "refs": [
            {
              "addr": "0x142b6c7aa",
              "name": "loc_142B6C7AA"
            }
          ]
        },
        {
          "addr": "142b6c79a",
          "instruction": "mov rax, [rbx+68h]",
          "label": "loc_142B6C79A"
        },
        {
          "addr": "142b6c79e",
          "instruction": "mov qword ptr [rbp+20h+var_40], rax"
        },
        {
          "addr": "142b6c7a2",
          "instruction": "mov qword ptr [rbp+20h+var_40+8], 0"
        },
        {
          "addr": "142b6c7aa",
          "instruction": "test rax, rax",
          "label": "loc_142B6C7AA"
        },
        {
          "addr": "142b6c7ad",
          "instruction": "jz loc_142B6C8D7",
          "refs": [
            {
              "addr": "0x142b6c8d7",
              "name": "loc_142B6C8D7"
            }
          ]
        },
        {
          "addr": "142b6c7b3",
          "instruction": "mov [rbp+20h+var_30], rbx"
        },
        {
          "addr": "142b6c7b7",
          "instruction": "cmp byte ptr [rax], 0"
        },
        {
          "addr": "142b6c7ba",
          "instruction": "jz loc_142B6C8D7",
          "refs": [
            {
              "addr": "0x142b6c8d7",
              "name": "loc_142B6C8D7"
            }
          ]
        },
        {
          "addr": "142b6c7c0",
          "instruction": "cmp dword ptr [rbx+18h], 0"
        },
        {
          "addr": "142b6c7c4",
          "instruction": "jz short loc_142B6C805",
          "refs": [
            {
              "addr": "0x142b6c805",
              "name": "loc_142B6C805"
            }
          ]
        },
        {
          "addr": "142b6c7c6",
          "instruction": "mov rax, [rbx+20h]"
        },
        {
          "addr": "142b6c7ca",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6c7cd",
          "instruction": "jz short loc_142B6C7FE",
          "refs": [
            {
              "addr": "0x142b6c7fe",
              "name": "loc_142B6C7FE"
            }
          ]
        },
        {
          "addr": "142b6c7cf",
          "instruction": "lea rcx, [rbx+20h]"
        },
        {
          "addr": "142b6c7d3",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "142b6c7d7",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "label": "loc_142B6C7D7",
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
          "addr": "142b6c7dd",
          "instruction": "nop"
        },
        {
          "addr": "142b6c7de",
          "instruction": "test al, al"
        },
        {
          "addr": "142b6c7e0",
          "instruction": "jz short loc_142B6C7FE",
          "refs": [
            {
              "addr": "0x142b6c7fe",
              "name": "loc_142B6C7FE"
            }
          ]
        },
        {
          "addr": "142b6c7e2",
          "instruction": "lea rcx, [rbx+10h]"
        },
        {
          "addr": "142b6c7e6",
          "instruction": "mov dword ptr [rbx+18h], 0"
        },
        {
          "addr": "142b6c7ed",
          "instruction": "mov rax, [rbx+10h]"
        },
        {
          "addr": "142b6c7f1",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "142b6c7f5",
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
          "addr": "142b6c7fb",
          "instruction": "nop"
        },
        {
          "addr": "142b6c7fc",
          "instruction": "jmp short loc_142B6C805",
          "label": "loc_142B6C7FC",
          "refs": [
            {
              "addr": "0x142b6c805",
              "name": "loc_142B6C805"
            }
          ]
        },
        {
          "addr": "142b6c7fe",
          "instruction": "mov dword ptr [rbx+18h], 2",
          "label": "loc_142B6C7FE"
        },
        {
          "addr": "142b6c805",
          "instruction": "xorps xmm0, xmm0",
          "label": "loc_142B6C805"
        },
        {
          "addr": "142b6c808",
          "instruction": "mov rdi, qword ptr [rbp+20h+var_40+8]"
        },
        {
          "addr": "142b6c80c",
          "instruction": "movaps [rbp+20h+var_40], xmm0"
        },
        {
          "addr": "142b6c810",
          "instruction": "test rdi, rdi"
        },
        {
          "addr": "142b6c813",
          "instruction": "jz short loc_142B6C87C",
          "refs": [
            {
              "addr": "0x142b6c87c",
              "name": "loc_142B6C87C"
            }
          ]
        },
        {
          "addr": "142b6c815",
          "instruction": "lock dec dword ptr [rdi+8]"
        },
        {
          "addr": "142b6c819",
          "instruction": "jnz short loc_142B6C840",
          "refs": [
            {
              "addr": "0x142b6c840",
              "name": "loc_142B6C840"
            }
          ]
        },
        {
          "addr": "142b6c81b",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "142b6c81e",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6c821",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "142b6c824",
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
          "addr": "142b6c82a",
          "instruction": "lock dec dword ptr [rdi+0Ch]"
        },
        {
          "addr": "142b6c82e",
          "instruction": "jnz short loc_142B6C840",
          "refs": [
            {
              "addr": "0x142b6c840",
              "name": "loc_142B6C840"
            }
          ]
        },
        {
          "addr": "142b6c830",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "142b6c833",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6c837",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "142b6c83a",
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
          "addr": "142b6c840",
          "instruction": "mov rdi, qword ptr [rbp+20h+var_40+8]",
          "label": "loc_142B6C840"
        },
        {
          "addr": "142b6c844",
          "instruction": "mov [rbp+20h+var_30], 0"
        },
        {
          "addr": "142b6c84c",
          "instruction": "test rdi, rdi"
        },
        {
          "addr": "142b6c84f",
          "instruction": "jz short loc_142B6C87C",
          "refs": [
            {
              "addr": "0x142b6c87c",
              "name": "loc_142B6C87C"
            }
          ]
        },
        {
          "addr": "142b6c851",
          "instruction": "lock dec dword ptr [rdi+8]"
        },
        {
          "addr": "142b6c855",
          "instruction": "jnz short loc_142B6C87C",
          "refs": [
            {
              "addr": "0x142b6c87c",
              "name": "loc_142B6C87C"
            }
          ]
        },
        {
          "addr": "142b6c857",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "142b6c85a",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6c85d",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "142b6c860",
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
          "addr": "142b6c866",
          "instruction": "lock dec dword ptr [rdi+0Ch]"
        },
        {
          "addr": "142b6c86a",
          "instruction": "jnz short loc_142B6C87C",
          "refs": [
            {
              "addr": "0x142b6c87c",
              "name": "loc_142B6C87C"
            }
          ]
        },
        {
          "addr": "142b6c86c",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "142b6c86f",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6c873",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "142b6c876",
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
          "addr": "142b6c87c",
          "instruction": "mov rsi, [rsi+100h]",
          "label": "loc_142B6C87C"
        },
        {
          "addr": "142b6c883",
          "instruction": "cmp dword ptr [rsi+8], 0"
        },
        {
          "addr": "142b6c887",
          "instruction": "jz short loc_142B6C8CE",
          "refs": [
            {
              "addr": "0x142b6c8ce",
              "name": "loc_142B6C8CE"
            }
          ]
        },
        {
          "addr": "142b6c889",
          "instruction": "mov rax, [rsi+10h]"
        },
        {
          "addr": "142b6c88d",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6c890",
          "instruction": "jz short loc_142B6C8C7",
          "refs": [
            {
              "addr": "0x142b6c8c7",
              "name": "loc_142B6C8C7"
            }
          ]
        },
        {
          "addr": "142b6c892",
          "instruction": "lea rcx, [rsi+10h]"
        },
        {
          "addr": "142b6c896",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "142b6c89a",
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
          "addr": "142b6c8a0",
          "instruction": "test al, al"
        },
        {
          "addr": "142b6c8a2",
          "instruction": "jz short loc_142B6C8C7",
          "refs": [
            {
              "addr": "0x142b6c8c7",
              "name": "loc_142B6C8C7"
            }
          ]
        },
        {
          "addr": "142b6c8a4",
          "instruction": "mov dword ptr [rsi+8], 0"
        },
        {
          "addr": "142b6c8ab",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "142b6c8ae",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "142b6c8b2",
          "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6c8b9",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "142b6c8bc",
          "instruction": "add rsp, 48h"
        },
        {
          "addr": "142b6c8c0",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6c8c1",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6c8c2",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6c8c3",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6c8c4",
          "instruction": "jmp rdx"
        },
        {
          "addr": "142b6c8c7",
          "instruction": "mov dword ptr [rsi+8], 2",
          "label": "loc_142B6C8C7"
        },
        {
          "addr": "142b6c8ce",
          "instruction": "add rsp, 48h",
          "label": "loc_142B6C8CE"
        },
        {
          "addr": "142b6c8d2",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6c8d3",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6c8d4",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6c8d5",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6c8d6",
          "instruction": "retn"
        },
        {
          "addr": "142b6c8d7",
          "instruction": "call sub_1408ADBD0",
          "label": "loc_142B6C8D7",
          "refs": [
            {
              "addr": "0x1408adbd0",
              "name": "sub_1408ADBD0"
            }
          ]
        },
        {
          "addr": "142b6c8e0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6C8E0"
        },
        {
          "addr": "142b6c8e5",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6c8e6",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6c8e7",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6c8e8",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6c8e9",
          "instruction": "sub rsp, 28h"
        },
        {
          "addr": "142b6c8ed",
          "instruction": "lea rbp, [rdx+40h]"
        },
        {
          "addr": "142b6c8f1",
          "instruction": "lea rcx, [rbp+20h+var_40]"
        },
        {
          "addr": "142b6c8f5",
          "instruction": "call sub_1408AD9E0",
          "refs": [
            {
              "addr": "0x1408ad9e0",
              "name": "sub_1408AD9E0"
            }
          ]
        },
        {
          "addr": "142b6c8fa",
          "instruction": "nop"
        },
        {
          "addr": "142b6c8fb",
          "instruction": "add rsp, 28h"
        },
        {
          "addr": "142b6c8ff",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6c900",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6c901",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6c902",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6c903",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "var_40",
          "offset": "0x20",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_30",
          "offset": "0x30",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_20",
          "offset": "0x40",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x60",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x68",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x78",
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
          "type": "__int64"
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 144,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "constructorFinal": {
    "addr": "0x142B6B240",
    "asm": {
      "name": "sub_142B6B240",
      "start_ea": "0x142b6b240",
      "segment": ".text",
      "lines": [
        {
          "addr": "142b6bc79",
          "instruction": "mov rcx, [rbp+0C0h+var_A0]",
          "label": "loc_142B6BC79"
        },
        {
          "addr": "142b6bc7d",
          "instruction": "call sub_1408AF1B0",
          "refs": [
            {
              "addr": "0x1408af1b0",
              "name": "sub_1408AF1B0"
            }
          ]
        },
        {
          "addr": "142b6bc82",
          "instruction": "mov rax, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6bc86",
          "instruction": "mov rcx, [rax+108h]"
        },
        {
          "addr": "142b6bc8d",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bc90",
          "instruction": "jz short loc_142B6BCA3",
          "refs": [
            {
              "addr": "0x142b6bca3",
              "name": "loc_142B6BCA3"
            }
          ]
        },
        {
          "addr": "142b6bc92",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6bc95",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6bc98",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "142b6bc9d",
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
          "addr": "142b6bca3",
          "instruction": "mov rax, [rbp+0C0h+var_50]",
          "label": "loc_142B6BCA3"
        },
        {
          "addr": "142b6bca7",
          "instruction": "mov rcx, [rax+100h]"
        },
        {
          "addr": "142b6bcae",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bcb1",
          "instruction": "jz short loc_142B6BCC4",
          "refs": [
            {
              "addr": "0x142b6bcc4",
              "name": "loc_142B6BCC4"
            }
          ]
        },
        {
          "addr": "142b6bcb3",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6bcb6",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6bcb9",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "142b6bcbe",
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
          "addr": "142b6bcc4",
          "instruction": "mov rax, [rbp+0C0h+var_50]",
          "label": "loc_142B6BCC4"
        },
        {
          "addr": "142b6bcc8",
          "instruction": "mov rcx, [rax+0F8h]"
        },
        {
          "addr": "142b6bccf",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bcd2",
          "instruction": "jz short loc_142B6BCE5",
          "refs": [
            {
              "addr": "0x142b6bce5",
              "name": "loc_142B6BCE5"
            }
          ]
        },
        {
          "addr": "142b6bcd4",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6bcd7",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6bcda",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "142b6bcdf",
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
          "addr": "142b6bce5",
          "instruction": "movaps xmm6, [rsp+60h+var_40]",
          "label": "loc_142B6BCE5"
        },
        {
          "addr": "142b6bcea",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6bcee",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6bcef",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6bcf0",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6bcf1",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6bcf3",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6bcf5",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6bcf7",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6bcf8",
          "instruction": "retn"
        },
        {
          "addr": "142b6bd00",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BD00"
        },
        {
          "addr": "142b6bd05",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6bd06",
          "instruction": "push r15"
        },
        {
          "addr": "142b6bd08",
          "instruction": "push r14"
        },
        {
          "addr": "142b6bd0a",
          "instruction": "push r12"
        },
        {
          "addr": "142b6bd0c",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6bd0d",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6bd0e",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6bd0f",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6bd13",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6bd1a",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6bd1f",
          "instruction": "mov rcx, [rbp+0C0h+var_A8]"
        },
        {
          "addr": "142b6bd23",
          "instruction": "call sub_1408AF1B0",
          "refs": [
            {
              "addr": "0x1408af1b0",
              "name": "sub_1408AF1B0"
            }
          ]
        },
        {
          "addr": "142b6bd28",
          "instruction": "mov rcx, [rbp+0C0h+var_B0]"
        },
        {
          "addr": "142b6bd2c",
          "instruction": "call sub_1408AF1B0",
          "refs": [
            {
              "addr": "0x1408af1b0",
              "name": "sub_1408AF1B0"
            }
          ]
        },
        {
          "addr": "142b6bd31",
          "instruction": "mov rcx, [rbp+0C0h+var_B8]"
        },
        {
          "addr": "142b6bd35",
          "instruction": "call sub_142B8CEC0",
          "refs": [
            {
              "addr": "0x142b8cec0",
              "name": "sub_142B8CEC0"
            }
          ]
        },
        {
          "addr": "142b6bd3a",
          "instruction": "mov rcx, [rbp+0C0h+var_C0]"
        },
        {
          "addr": "142b6bd3e",
          "instruction": "call sub_1408AD9E0",
          "refs": [
            {
              "addr": "0x1408ad9e0",
              "name": "sub_1408AD9E0"
            }
          ]
        },
        {
          "addr": "142b6bd43",
          "instruction": "lea rax, off_150281AD0",
          "refs": [
            {
              "addr": "0x150281ad0",
              "name": "off_150281AD0"
            }
          ]
        },
        {
          "addr": "142b6bd4a",
          "instruction": "mov rcx, [rbp+0C0h+var_70]"
        },
        {
          "addr": "142b6bd4e",
          "instruction": "mov [rcx], rax"
        },
        {
          "addr": "142b6bd51",
          "instruction": "mov rax, [rbp+0C0h+var_68]"
        },
        {
          "addr": "142b6bd55",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6bd58",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6bd5b",
          "instruction": "jz short loc_142B6BD6B",
          "refs": [
            {
              "addr": "0x142b6bd6b",
              "name": "loc_142B6BD6B"
            }
          ]
        },
        {
          "addr": "142b6bd5d",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6bd61",
          "instruction": "mov rcx, [rbp+0C0h+var_68]"
        },
        {
          "addr": "142b6bd65",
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
          "addr": "142b6bd6b",
          "instruction": "movaps xmm6, [rsp+60h+var_40]",
          "label": "loc_142B6BD6B"
        },
        {
          "addr": "142b6bd70",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6bd74",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6bd75",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6bd76",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6bd77",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6bd79",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6bd7b",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6bd7d",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6bd7e",
          "instruction": "retn"
        },
        {
          "addr": "142b6bd80",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BD80"
        },
        {
          "addr": "142b6bd85",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6bd86",
          "instruction": "push r15"
        },
        {
          "addr": "142b6bd88",
          "instruction": "push r14"
        },
        {
          "addr": "142b6bd8a",
          "instruction": "push r12"
        },
        {
          "addr": "142b6bd8c",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6bd8d",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6bd8e",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6bd8f",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6bd93",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6bd9a",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6bd9f",
          "instruction": "mov rcx, [rbp+0C0h+var_58]"
        },
        {
          "addr": "142b6bda3",
          "instruction": "add rcx, 38h ; '8'"
        },
        {
          "addr": "142b6bda7",
          "instruction": "call sub_14092B110",
          "refs": [
            {
              "addr": "0x14092b110",
              "name": "sub_14092B110"
            }
          ]
        },
        {
          "addr": "142b6bdac",
          "instruction": "mov rcx, [rbp+0C0h+var_60]"
        },
        {
          "addr": "142b6bdb0",
          "instruction": "call sub_140079400",
          "refs": [
            {
              "addr": "0x140079400",
              "name": "sub_140079400"
            }
          ]
        },
        {
          "addr": "142b6bdb5",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "142b6bdba",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6bdbe",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6bdbf",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6bdc0",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6bdc1",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6bdc3",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6bdc5",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6bdc7",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6bdc8",
          "instruction": "retn"
        },
        {
          "addr": "142b6bdd0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BDD0"
        },
        {
          "addr": "142b6bdd5",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6bdd6",
          "instruction": "push r15"
        },
        {
          "addr": "142b6bdd8",
          "instruction": "push r14"
        },
        {
          "addr": "142b6bdda",
          "instruction": "push r12"
        },
        {
          "addr": "142b6bddc",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6bddd",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6bdde",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6bddf",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6bde3",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6bdea",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6bdef",
          "instruction": "mov edx, 150h"
        },
        {
          "addr": "142b6bdf4",
          "instruction": "mov rcx, [rbp+0C0h+var_60]"
        },
        {
          "addr": "142b6bdf8",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "142b6bdfd",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "142b6be02",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6be06",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6be07",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6be08",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6be09",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6be0b",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6be0d",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6be0f",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6be10",
          "instruction": "retn"
        },
        {
          "addr": "142b6be20",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BE20"
        },
        {
          "addr": "142b6be25",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6be26",
          "instruction": "push r15"
        },
        {
          "addr": "142b6be28",
          "instruction": "push r14"
        },
        {
          "addr": "142b6be2a",
          "instruction": "push r12"
        },
        {
          "addr": "142b6be2c",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6be2d",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6be2e",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6be2f",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6be33",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6be3a",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6be3f",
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
          "name": "var_120",
          "offset": "0x68",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_E0",
          "offset": "0xa8",
          "size": "0x10",
          "type": "_BYTE[16]"
        },
        {
          "name": "var_D0",
          "offset": "0xb8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_C8",
          "offset": "0xc0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_C0",
          "offset": "0xc8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B8",
          "offset": "0xd0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B0",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A8",
          "offset": "0xe0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A0",
          "offset": "0xe8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_98",
          "offset": "0xf0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_90",
          "offset": "0xf8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_88",
          "offset": "0x100",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_80",
          "offset": "0x108",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_78",
          "offset": "0x110",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_70",
          "offset": "0x118",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0x120",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0x128",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_58",
          "offset": "0x130",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x138",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_48",
          "offset": "0x140",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_40",
          "offset": "0x148",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x188",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x190",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x1a0",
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
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 137,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  }
}
```
