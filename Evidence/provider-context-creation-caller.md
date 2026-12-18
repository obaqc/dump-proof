# Provider context creation caller

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "pseudocode": {
    "addr": "0x147979D30",
    "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_147979D30(__int64 a1, __int128 *a2)\n{\n  __int128 v3; // xmm0\n  _QWORD *v4; // rdi\n  unsigned int v5; // esi\n  __int64 v6; // rcx\n  char v7; // r15\n  volatile signed __int32 *v8; // r14\n  volatile signed __int32 *v9; // r14\n  __int64 v10; // rax\n  __int64 v11; // rcx\n  __int64 v12; // rcx\n  __int128 v14; // [rsp+30h] [rbp-40h] BYREF\n  __int128 v15; // [rsp+40h] [rbp-30h]\n  _BYTE v16[24]; // [rsp+50h] [rbp-20h] BYREF\n  unsigned __int64 v17; // [rsp+68h] [rbp-8h]\n  __int64 v18; // [rsp+70h] [rbp+0h]\n\n  v18 = -2; /*0x147979d41*/\n  v3 = *a2; /*0x147979d4c*/\n  v15 = a2[1]; /*0x147979d53*/\n  v14 = v3; /*0x147979d57*/\n  *((_QWORD *)a2 + 2) = 0; /*0x147979d5b*/\n  *((_QWORD *)a2 + 3) = 15; /*0x147979d63*/\n  *(_BYTE *)a2 = 0; /*0x147979d6b*/\n  v4 = *(_QWORD **)(a1 + 8); /*0x147979d6e*/\n  v5 = 1; /*0x147979d86*/\n  if ( (*(unsigned __int8 (__fastcall **)(_QWORD *))(*v4 + 224LL))(v4) /*0x147979da4*/\n    || !(*(unsigned __int8 (__fastcall **)(_QWORD))(*(_QWORD *)v4[58] + 192LL))(v4[58]) )\n  {\n    goto LABEL_26; /*0x147979dad*/\n  }\n  v6 = *(_QWORD *)(v4[60] + 224LL); /*0x147979dba*/\n  if ( v6 ) /*0x147979dc4*/\n  {\n    sub_142675C50(v6, v16); /*0x147979dca*/\n    if ( *(_QWORD *)v16 ) /*0x147979dd7*/\n    {\n      v7 = **(_BYTE **)v16; /*0x147979dd9*/\n      goto LABEL_8; /*0x147979ddd*/\n    }\n  }\n  else\n  {\n    *(_OWORD *)&v16[8] = 0; /*0x147979de2*/\n  }\n  v7 = 0; /*0x147979de6*/\nLABEL_8:\n  v8 = *(volatile signed __int32 **)&v16[8]; /*0x147979de9*/\n  *(_OWORD *)v16 = 0; /*0x147979df0*/\n  if ( v8 ) /*0x147979df7*/\n  {\n    if ( !_InterlockedDecrement(v8 + 2) ) /*0x147979df9*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v8)(v8); /*0x147979e09*/\n      if ( !_InterlockedDecrement(v8 + 3) ) /*0x147979e0f*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v8 + 8LL))(v8); /*0x147979e20*/\n    }\n    v9 = *(volatile signed __int32 **)&v16[8]; /*0x147979e26*/\n    *(_QWORD *)&v16[16] = 0; /*0x147979e2a*/\n    if ( *(_QWORD *)&v16[8] ) /*0x147979e35*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*(_QWORD *)&v16[8] + 8LL)) ) /*0x147979e37*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v9)(v9); /*0x147979e47*/\n        if ( !_InterlockedDecrement(v9 + 3) ) /*0x147979e4d*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v9 + 8LL))(v9); /*0x147979e5e*/\n      }\n    }\n  }\n  if ( !v7 ) /*0x147979e67*/\n  {\n    if ( (_QWORD)v15 ) /*0x147979e72*/\n    {\n      v5 = 0; /*0x147979e74*/\n      sub_147952F40(v4, 0, (__int64)&v14); /*0x147979e7f*/\n    }\n    else\n    {\n      v5 = 4; /*0x147979e87*/\n      if ( *(_BYTE *)(a1 + 17) == 1 ) /*0x147979e90*/\n      {\n        v10 = (*(__int64 (__fastcall **)(_QWORD *))(*v4 + 936LL))(v4); /*0x147979e9f*/\n        sub_143F00B60(v10, v16, 0); /*0x147979eb0*/\n        sub_147952F40(v4, 2, (__int64)v16); /*0x147979ec2*/\n        if ( v17 >= 0x10 ) /*0x147979ed0*/\n        {\n          v11 = *(_QWORD *)v16; /*0x147979ed2*/\n          if ( v17 + 1 >= 0x1000 ) /*0x147979ee1*/\n          {\n            if ( (unsigned __int64)(*(_QWORD *)v16 - 8LL - *(_QWORD *)(*(_QWORD *)v16 - 8LL)) >= 0x20 ) /*0x147979ef2*/\n              goto LABEL_32; /*0x147979ef2*/\n            v11 = *(_QWORD *)(*(_QWORD *)v16 - 8LL); /*0x147979efb*/\n          }\n          sub_1500BAE10(v11); /*0x147979efe*/\n        }\n        v5 = 0; /*0x147979f03*/\n      }\n    }\n  }\nLABEL_26:\n  if ( *((_QWORD *)&v15 + 1) >= 0x10u ) /*0x147979f0d*/\n  {\n    v12 = v14; /*0x147979f0f*/\n    if ( (unsigned __int64)(*((_QWORD *)&v15 + 1) + 1LL) < 0x1000 ) /*0x147979f1e*/\n    {\nLABEL_30:\n      sub_1500BAE10(v12); /*0x147979f3b*/\n      return v5; /*0x147979f3b*/\n    }\n    if ( (unsigned __int64)(v14 - 8 - *(_QWORD *)(v14 - 8)) < 0x20 ) /*0x147979f2f*/\n    {\n      v12 = *(_QWORD *)(v14 - 8); /*0x147979f38*/\n      goto LABEL_30; /*0x147979f38*/\n    }\nLABEL_32:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x147979f4f*/\n  }\n  return v5; /*0x147979f42*/\n}",
    "refs": [
      {
        "addr": "0x142675c50",
        "name": "sub_142675C50"
      },
      {
        "addr": "0x147952f40",
        "name": "sub_147952F40"
      },
      {
        "addr": "0x143f00b60",
        "name": "sub_143F00B60"
      },
      {
        "addr": "0x1500bae10",
        "name": "sub_1500BAE10"
      },
      {
        "addr": "0x150cce8d0",
        "name": "_invoke_watson"
      }
    ]
  },
  "assembly": {
    "addr": "0x147979D30",
    "asm": {
      "name": "sub_147979D30",
      "start_ea": "0x147979d30",
      "segment": ".text",
      "lines": [
        {
          "addr": "147979d30",
          "instruction": "push rbp",
          "label": "sub_147979D30"
        },
        {
          "addr": "147979d31",
          "instruction": "push r15"
        },
        {
          "addr": "147979d33",
          "instruction": "push r14"
        },
        {
          "addr": "147979d35",
          "instruction": "push rsi"
        },
        {
          "addr": "147979d36",
          "instruction": "push rdi"
        },
        {
          "addr": "147979d37",
          "instruction": "push rbx"
        },
        {
          "addr": "147979d38",
          "instruction": "sub rsp, 78h"
        },
        {
          "addr": "147979d3c",
          "instruction": "lea rbp, [rsp+70h]"
        },
        {
          "addr": "147979d41",
          "instruction": "mov [rbp+30h+var_30], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "147979d49",
          "instruction": "mov rbx, rcx"
        },
        {
          "addr": "147979d4c",
          "instruction": "movups xmm0, xmmword ptr [rdx]"
        },
        {
          "addr": "147979d4f",
          "instruction": "movups xmm1, xmmword ptr [rdx+10h]"
        },
        {
          "addr": "147979d53",
          "instruction": "movaps [rbp+30h+var_60], xmm1"
        },
        {
          "addr": "147979d57",
          "instruction": "movaps [rbp+30h+var_70], xmm0"
        },
        {
          "addr": "147979d5b",
          "instruction": "mov qword ptr [rdx+10h], 0"
        },
        {
          "addr": "147979d63",
          "instruction": "mov qword ptr [rdx+18h], 0Fh"
        },
        {
          "addr": "147979d6b",
          "instruction": "mov byte ptr [rdx], 0"
        },
        {
          "addr": "147979d6e",
          "instruction": "mov rdi, [rcx+8]"
        },
        {
          "addr": "147979d72",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "147979d75",
          "instruction": "mov rax, [rax+0E0h]"
        },
        {
          "addr": "147979d7c",
          "instruction": "mov rcx, rdi",
          "label": "loc_147979D7C"
        },
        {
          "addr": "147979d7f",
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
          "addr": "147979d85",
          "instruction": "nop"
        },
        {
          "addr": "147979d86",
          "instruction": "mov esi, 1"
        },
        {
          "addr": "147979d8b",
          "instruction": "test al, al"
        },
        {
          "addr": "147979d8d",
          "instruction": "jnz loc_147979F05",
          "refs": [
            {
              "addr": "0x147979f05",
              "name": "loc_147979F05"
            }
          ]
        },
        {
          "addr": "147979d93",
          "instruction": "mov rcx, [rdi+1D0h]"
        },
        {
          "addr": "147979d9a",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147979d9d",
          "instruction": "mov rax, [rax+0C0h]"
        },
        {
          "addr": "147979da4",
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
          "addr": "147979daa",
          "instruction": "nop"
        },
        {
          "addr": "147979dab",
          "instruction": "test al, al"
        },
        {
          "addr": "147979dad",
          "instruction": "jz loc_147979F05",
          "refs": [
            {
              "addr": "0x147979f05",
              "name": "loc_147979F05"
            }
          ]
        },
        {
          "addr": "147979db3",
          "instruction": "mov rax, [rdi+1E0h]"
        },
        {
          "addr": "147979dba",
          "instruction": "mov rcx, [rax+0E0h]"
        },
        {
          "addr": "147979dc1",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "147979dc4",
          "instruction": "jz short loc_147979DDF",
          "refs": [
            {
              "addr": "0x147979ddf",
              "name": "loc_147979DDF"
            }
          ]
        },
        {
          "addr": "147979dc6",
          "instruction": "lea rdx, [rbp+30h+var_50]"
        },
        {
          "addr": "147979dca",
          "instruction": "call sub_142675C50",
          "refs": [
            {
              "addr": "0x142675c50",
              "name": "sub_142675C50"
            }
          ]
        },
        {
          "addr": "147979dcf",
          "instruction": "nop"
        },
        {
          "addr": "147979dd0",
          "instruction": "mov rax, qword ptr [rbp+30h+var_50]",
          "label": "loc_147979DD0"
        },
        {
          "addr": "147979dd4",
          "instruction": "test rax, rax"
        },
        {
          "addr": "147979dd7",
          "instruction": "jz short loc_147979DE6",
          "refs": [
            {
              "addr": "0x147979de6",
              "name": "loc_147979DE6"
            }
          ]
        },
        {
          "addr": "147979dd9",
          "instruction": "movzx r15d, byte ptr [rax]"
        },
        {
          "addr": "147979ddd",
          "instruction": "jmp short loc_147979DE9",
          "refs": [
            {
              "addr": "0x147979de9",
              "name": "loc_147979DE9"
            }
          ]
        },
        {
          "addr": "147979ddf",
          "instruction": "xorps xmm0, xmm0",
          "label": "loc_147979DDF"
        },
        {
          "addr": "147979de2",
          "instruction": "movups [rbp+30h+var_50+8], xmm0"
        },
        {
          "addr": "147979de6",
          "instruction": "xor r15d, r15d",
          "label": "loc_147979DE6"
        },
        {
          "addr": "147979de9",
          "instruction": "xorps xmm0, xmm0",
          "label": "loc_147979DE9"
        },
        {
          "addr": "147979dec",
          "instruction": "mov r14, qword ptr [rbp+30h+var_50+8]"
        },
        {
          "addr": "147979df0",
          "instruction": "movups [rbp+30h+var_50], xmm0"
        },
        {
          "addr": "147979df4",
          "instruction": "test r14, r14"
        },
        {
          "addr": "147979df7",
          "instruction": "jz short loc_147979E64",
          "refs": [
            {
              "addr": "0x147979e64",
              "name": "loc_147979E64"
            }
          ]
        },
        {
          "addr": "147979df9",
          "instruction": "lock dec dword ptr [r14+8]"
        },
        {
          "addr": "147979dfe",
          "instruction": "jnz short loc_147979E26",
          "refs": [
            {
              "addr": "0x147979e26",
              "name": "loc_147979E26"
            }
          ]
        },
        {
          "addr": "147979e00",
          "instruction": "mov rax, [r14]"
        },
        {
          "addr": "147979e03",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "147979e06",
          "instruction": "mov rcx, r14"
        },
        {
          "addr": "147979e09",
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
          "addr": "147979e0f",
          "instruction": "lock dec dword ptr [r14+0Ch]"
        },
        {
          "addr": "147979e14",
          "instruction": "jnz short loc_147979E26",
          "refs": [
            {
              "addr": "0x147979e26",
              "name": "loc_147979E26"
            }
          ]
        },
        {
          "addr": "147979e16",
          "instruction": "mov rax, [r14]"
        },
        {
          "addr": "147979e19",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "147979e1d",
          "instruction": "mov rcx, r14"
        },
        {
          "addr": "147979e20",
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
          "addr": "147979e26",
          "instruction": "mov r14, qword ptr [rbp+30h+var_50+8]",
          "label": "loc_147979E26"
        },
        {
          "addr": "147979e2a",
          "instruction": "mov [rbp+30h+var_40], 0"
        },
        {
          "addr": "147979e32",
          "instruction": "test r14, r14"
        },
        {
          "addr": "147979e35",
          "instruction": "jz short loc_147979E64",
          "refs": [
            {
              "addr": "0x147979e64",
              "name": "loc_147979E64"
            }
          ]
        },
        {
          "addr": "147979e37",
          "instruction": "lock dec dword ptr [r14+8]"
        },
        {
          "addr": "147979e3c",
          "instruction": "jnz short loc_147979E64",
          "refs": [
            {
              "addr": "0x147979e64",
              "name": "loc_147979E64"
            }
          ]
        },
        {
          "addr": "147979e3e",
          "instruction": "mov rax, [r14]"
        },
        {
          "addr": "147979e41",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "147979e44",
          "instruction": "mov rcx, r14"
        },
        {
          "addr": "147979e47",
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
          "addr": "147979e4d",
          "instruction": "lock dec dword ptr [r14+0Ch]"
        },
        {
          "addr": "147979e52",
          "instruction": "jnz short loc_147979E64",
          "refs": [
            {
              "addr": "0x147979e64",
              "name": "loc_147979E64"
            }
          ]
        },
        {
          "addr": "147979e54",
          "instruction": "mov rax, [r14]"
        },
        {
          "addr": "147979e57",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "147979e5b",
          "instruction": "mov rcx, r14"
        },
        {
          "addr": "147979e5e",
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
          "addr": "147979e64",
          "instruction": "test r15b, r15b",
          "label": "loc_147979E64"
        },
        {
          "addr": "147979e67",
          "instruction": "jnz loc_147979F05",
          "refs": [
            {
              "addr": "0x147979f05",
              "name": "loc_147979F05"
            }
          ]
        },
        {
          "addr": "147979e6d",
          "instruction": "cmp qword ptr [rbp+30h+var_60], 0"
        },
        {
          "addr": "147979e72",
          "instruction": "jz short loc_147979E87",
          "refs": [
            {
              "addr": "0x147979e87",
              "name": "loc_147979E87"
            }
          ]
        },
        {
          "addr": "147979e74",
          "instruction": "xor esi, esi"
        },
        {
          "addr": "147979e76",
          "instruction": "lea r8, [rbp+30h+var_70]",
          "label": "loc_147979E76"
        },
        {
          "addr": "147979e7a",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "147979e7d",
          "instruction": "xor edx, edx"
        },
        {
          "addr": "147979e7f",
          "instruction": "call sub_147952F40",
          "refs": [
            {
              "addr": "0x147952f40",
              "name": "sub_147952F40"
            }
          ]
        },
        {
          "addr": "147979e84",
          "instruction": "nop"
        },
        {
          "addr": "147979e85",
          "instruction": "jmp short loc_147979F05",
          "refs": [
            {
              "addr": "0x147979f05",
              "name": "loc_147979F05"
            }
          ]
        },
        {
          "addr": "147979e87",
          "instruction": "mov esi, 4",
          "label": "loc_147979E87"
        },
        {
          "addr": "147979e8c",
          "instruction": "cmp byte ptr [rbx+11h], 1"
        },
        {
          "addr": "147979e90",
          "instruction": "jnz short loc_147979F05",
          "refs": [
            {
              "addr": "0x147979f05",
              "name": "loc_147979F05"
            }
          ]
        },
        {
          "addr": "147979e92",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "147979e95",
          "instruction": "mov rax, [rax+3A8h]"
        },
        {
          "addr": "147979e9c",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "147979e9f",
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
          "addr": "147979ea5",
          "instruction": "nop"
        },
        {
          "addr": "147979ea6",
          "instruction": "lea rdx, [rbp+30h+var_50]"
        },
        {
          "addr": "147979eaa",
          "instruction": "mov rcx, rax"
        },
        {
          "addr": "147979ead",
          "instruction": "xor r8d, r8d"
        },
        {
          "addr": "147979eb0",
          "instruction": "call sub_143F00B60",
          "refs": [
            {
              "addr": "0x143f00b60",
              "name": "sub_143F00B60"
            }
          ]
        },
        {
          "addr": "147979eb5",
          "instruction": "nop"
        },
        {
          "addr": "147979eb6",
          "instruction": "lea r8, [rbp+30h+var_50]",
          "label": "loc_147979EB6"
        },
        {
          "addr": "147979eba",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "147979ebd",
          "instruction": "mov edx, 2"
        },
        {
          "addr": "147979ec2",
          "instruction": "call sub_147952F40",
          "refs": [
            {
              "addr": "0x147952f40",
              "name": "sub_147952F40"
            }
          ]
        },
        {
          "addr": "147979ec7",
          "instruction": "nop"
        },
        {
          "addr": "147979ec8",
          "instruction": "mov rax, [rbp+30h+var_38]",
          "label": "loc_147979EC8"
        },
        {
          "addr": "147979ecc",
          "instruction": "cmp rax, 10h"
        },
        {
          "addr": "147979ed0",
          "instruction": "jb short loc_147979F03",
          "refs": [
            {
              "addr": "0x147979f03",
              "name": "loc_147979F03"
            }
          ]
        },
        {
          "addr": "147979ed2",
          "instruction": "mov rcx, qword ptr [rbp+30h+var_50]"
        },
        {
          "addr": "147979ed6",
          "instruction": "lea rdx, [rax+1]"
        },
        {
          "addr": "147979eda",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "147979ee1",
          "instruction": "jb short loc_147979EFE",
          "refs": [
            {
              "addr": "0x147979efe",
              "name": "loc_147979EFE"
            }
          ]
        },
        {
          "addr": "147979ee3",
          "instruction": "mov r8, [rcx-8]"
        },
        {
          "addr": "147979ee7",
          "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "147979eeb",
          "instruction": "sub rcx, r8"
        },
        {
          "addr": "147979eee",
          "instruction": "cmp rcx, 20h ; ' '"
        },
        {
          "addr": "147979ef2",
          "instruction": "jnb short loc_147979F4F",
          "refs": [
            {
              "addr": "0x147979f4f",
              "name": "loc_147979F4F"
            }
          ]
        },
        {
          "addr": "147979ef4",
          "instruction": "add rax, 28h ; '('"
        },
        {
          "addr": "147979ef8",
          "instruction": "mov rdx, rax"
        },
        {
          "addr": "147979efb",
          "instruction": "mov rcx, r8"
        },
        {
          "addr": "147979efe",
          "instruction": "call sub_1500BAE10",
          "label": "loc_147979EFE",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "147979f03",
          "instruction": "xor esi, esi",
          "label": "loc_147979F03"
        },
        {
          "addr": "147979f05",
          "instruction": "mov rax, qword ptr [rbp+30h+var_60+8]",
          "label": "loc_147979F05"
        },
        {
          "addr": "147979f09",
          "instruction": "cmp rax, 10h"
        },
        {
          "addr": "147979f0d",
          "instruction": "jb short loc_147979F40",
          "refs": [
            {
              "addr": "0x147979f40",
              "name": "loc_147979F40"
            }
          ]
        },
        {
          "addr": "147979f0f",
          "instruction": "mov rcx, qword ptr [rbp+30h+var_70]"
        },
        {
          "addr": "147979f13",
          "instruction": "lea rdx, [rax+1]"
        },
        {
          "addr": "147979f17",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "147979f1e",
          "instruction": "jb short loc_147979F3B",
          "refs": [
            {
              "addr": "0x147979f3b",
              "name": "loc_147979F3B"
            }
          ]
        },
        {
          "addr": "147979f20",
          "instruction": "mov r8, [rcx-8]"
        },
        {
          "addr": "147979f24",
          "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "147979f28",
          "instruction": "sub rcx, r8"
        },
        {
          "addr": "147979f2b",
          "instruction": "cmp rcx, 20h ; ' '"
        },
        {
          "addr": "147979f2f",
          "instruction": "jnb short loc_147979F4F",
          "refs": [
            {
              "addr": "0x147979f4f",
              "name": "loc_147979F4F"
            }
          ]
        },
        {
          "addr": "147979f31",
          "instruction": "add rax, 28h ; '('"
        },
        {
          "addr": "147979f35",
          "instruction": "mov rdx, rax"
        },
        {
          "addr": "147979f38",
          "instruction": "mov rcx, r8"
        },
        {
          "addr": "147979f3b",
          "instruction": "call sub_1500BAE10",
          "label": "loc_147979F3B",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "147979f40",
          "instruction": "mov eax, esi",
          "label": "loc_147979F40"
        },
        {
          "addr": "147979f42",
          "instruction": "add rsp, 78h"
        },
        {
          "addr": "147979f46",
          "instruction": "pop rbx"
        },
        {
          "addr": "147979f47",
          "instruction": "pop rdi"
        },
        {
          "addr": "147979f48",
          "instruction": "pop rsi"
        },
        {
          "addr": "147979f49",
          "instruction": "pop r14"
        },
        {
          "addr": "147979f4b",
          "instruction": "pop r15"
        },
        {
          "addr": "147979f4d",
          "instruction": "pop rbp"
        },
        {
          "addr": "147979f4e",
          "instruction": "retn"
        },
        {
          "addr": "147979f4f",
          "instruction": "mov [rsp+0A0h+Reserved], 0; Reserved",
          "label": "loc_147979F4F",
          "comments": [
            "Reserved"
          ]
        },
        {
          "addr": "147979f58",
          "instruction": "xor ecx, ecx; Expression",
          "comments": [
            "Expression"
          ]
        },
        {
          "addr": "147979f5a",
          "instruction": "xor edx, edx; FunctionName",
          "comments": [
            "FunctionName"
          ]
        },
        {
          "addr": "147979f5c",
          "instruction": "xor r8d, r8d; FileName",
          "comments": [
            "FileName"
          ]
        },
        {
          "addr": "147979f5f",
          "instruction": "xor r9d, r9d; LineNo",
          "comments": [
            "LineNo"
          ]
        },
        {
          "addr": "147979f62",
          "instruction": "call cs:_invoke_watson",
          "refs": [
            {
              "addr": "0x150cce8d0",
              "name": "_invoke_watson"
            }
          ]
        },
        {
          "addr": "147979f70",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_147979F70"
        },
        {
          "addr": "147979f75",
          "instruction": "push rbp"
        },
        {
          "addr": "147979f76",
          "instruction": "push r15"
        },
        {
          "addr": "147979f78",
          "instruction": "push r14"
        },
        {
          "addr": "147979f7a",
          "instruction": "push rsi"
        },
        {
          "addr": "147979f7b",
          "instruction": "push rdi"
        },
        {
          "addr": "147979f7c",
          "instruction": "push rbx"
        },
        {
          "addr": "147979f7d",
          "instruction": "sub rsp, 28h"
        },
        {
          "addr": "147979f81",
          "instruction": "lea rbp, [rdx+70h]"
        },
        {
          "addr": "147979f85",
          "instruction": "lea rcx, [rbp+30h+var_50]"
        },
        {
          "addr": "147979f89",
          "instruction": "call sub_14002AF30",
          "refs": [
            {
              "addr": "0x14002af30",
              "name": "sub_14002AF30"
            }
          ]
        },
        {
          "addr": "147979f8e",
          "instruction": "nop"
        },
        {
          "addr": "147979f8f",
          "instruction": "add rsp, 28h"
        },
        {
          "addr": "147979f93",
          "instruction": "pop rbx"
        },
        {
          "addr": "147979f94",
          "instruction": "pop rdi"
        },
        {
          "addr": "147979f95",
          "instruction": "pop rsi"
        },
        {
          "addr": "147979f96",
          "instruction": "pop r14"
        },
        {
          "addr": "147979f98",
          "instruction": "pop r15"
        },
        {
          "addr": "147979f9a",
          "instruction": "pop rbp"
        },
        {
          "addr": "147979f9b",
          "instruction": "retn"
        },
        {
          "addr": "147979fa0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_147979FA0"
        },
        {
          "addr": "147979fa5",
          "instruction": "push rbp"
        },
        {
          "addr": "147979fa6",
          "instruction": "push r15"
        },
        {
          "addr": "147979fa8",
          "instruction": "push r14"
        },
        {
          "addr": "147979faa",
          "instruction": "push rsi"
        },
        {
          "addr": "147979fab",
          "instruction": "push rdi"
        },
        {
          "addr": "147979fac",
          "instruction": "push rbx"
        },
        {
          "addr": "147979fad",
          "instruction": "sub rsp, 28h"
        },
        {
          "addr": "147979fb1",
          "instruction": "lea rbp, [rdx+70h]"
        },
        {
          "addr": "147979fb5",
          "instruction": "lea rcx, [rbp+30h+var_70]"
        },
        {
          "addr": "147979fb9",
          "instruction": "call sub_14002AF30",
          "refs": [
            {
              "addr": "0x14002af30",
              "name": "sub_14002AF30"
            }
          ]
        },
        {
          "addr": "147979fbe",
          "instruction": "nop"
        },
        {
          "addr": "147979fbf",
          "instruction": "add rsp, 28h"
        },
        {
          "addr": "147979fc3",
          "instruction": "pop rbx"
        },
        {
          "addr": "147979fc4",
          "instruction": "pop rdi"
        },
        {
          "addr": "147979fc5",
          "instruction": "pop rsi"
        },
        {
          "addr": "147979fc6",
          "instruction": "pop r14"
        },
        {
          "addr": "147979fc8",
          "instruction": "pop r15"
        },
        {
          "addr": "147979fca",
          "instruction": "pop rbp"
        },
        {
          "addr": "147979fcb",
          "instruction": "retn"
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
          "name": "var_70",
          "offset": "0x30",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_60",
          "offset": "0x40",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_50",
          "offset": "0x50",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_40",
          "offset": "0x60",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_38",
          "offset": "0x68",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_30",
          "offset": "0x70",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0xa0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0xa8",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0xb8",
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
          "type": "__int128 *"
        }
      ]
    },
    "instruction_count": 198,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "xrefs": {
    "result": [
      {
        "target": "0x147979D30",
        "resolved_addr": "0x147979d30",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1505b4d58",
            "from": "0x1505b4d58",
            "to": "0x147979d30",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c3dafc",
            "from": "0x150c3dafc",
            "to": "0x147979d30",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x151ff00b4",
            "from": "0x151ff00b4",
            "to": "0x147979d30",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x1541f4ae8",
            "from": "0x1541f4ae8",
            "to": "0x147979d30",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 4,
        "error": null
      }
    ]
  }
}
```
