# Provider callable invocation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Read-only IDA; inspect cursor for completeness.

```json
{
  "pseudocode": {
    "addr": "0x147952F40",
    "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_147952F40(_QWORD *a1, int a2, __int64 a3)\n{\n  __int64 v6; // rsi\n  _BYTE *v7; // rax\n  __int64 v8; // rax\n  __int64 v9; // rcx\n  __int64 v10; // rax\n  __int64 result; // rax\n  volatile signed __int32 *v12; // rsi\n  volatile signed __int32 *v13; // rsi\n  _QWORD *v14; // [rsp+20h] [rbp-60h] BYREF\n  int v15; // [rsp+28h] [rbp-58h]\n  __int64 v16; // [rsp+30h] [rbp-50h]\n  __int64 v17; // [rsp+38h] [rbp-48h]\n  __int128 v18; // [rsp+40h] [rbp-40h]\n  _QWORD v19[8]; // [rsp+50h] [rbp-30h] BYREF\n  __int64 v20; // [rsp+90h] [rbp+10h] BYREF\n  __int128 v21; // [rsp+98h] [rbp+18h] BYREF\n  __int64 v22; // [rsp+A8h] [rbp+28h]\n  _QWORD v23[6]; // [rsp+B0h] [rbp+30h] BYREF\n\n  v23[1] = -2; /*0x147952f55*/\n  (*(void (__fastcall **)(_QWORD *, __int128 *))(*a1 + 1128LL))(a1, &v21); /*0x147952f74*/\n  if ( (_QWORD)v21 ) /*0x147952f81*/\n  {\n    if ( *(_BYTE *)v21 ) /*0x147952f87*/\n      goto LABEL_4; /*0x147952f8a*/\n    goto LABEL_3; /*0x147952f8a*/\n  }\n  *(_DWORD *)qword_153959368 = -559038242; /*0x147953126*/\n  if ( !*(_BYTE *)v21 ) /*0x147953133*/\nLABEL_3:\n    *(_DWORD *)qword_153959370 = -559038242; /*0x147952f8c*/\nLABEL_4:\n  v6 = v22; /*0x147952f99*/\n  v14 = a1; /*0x147952f9d*/\n  v15 = a2; /*0x147952fa1*/\n  v16 = a3; /*0x147952fa5*/\n  v7 = (_BYTE *)a1[473]; /*0x147952fa9*/\n  if ( v7 ) /*0x147952fb3*/\n  {\n    if ( *v7 ) /*0x147952fb9*/\n      goto LABEL_7; /*0x147952fbc*/\n    goto LABEL_6; /*0x147952fbc*/\n  }\n  *(_DWORD *)qword_1539A4768 = -559038242; /*0x147953145*/\n  if ( !*(_BYTE *)a1[473] ) /*0x147953155*/\nLABEL_6:\n    *(_DWORD *)qword_1539A4770 = -559038242; /*0x147952fbe*/\nLABEL_7:\n  v17 = a1[475]; /*0x147952fcb*/\n  v18 = 0; /*0x147952fd9*/\n  v8 = a1[338]; /*0x147952fdd*/\n  if ( v8 ) /*0x147952fe7*/\n  {\n    *(_QWORD *)&v18 = a1[337]; /*0x147952ff0*/\n    *((_QWORD *)&v18 + 1) = v8; /*0x147952ff4*/\n    _InterlockedIncrement((volatile signed __int32 *)(v8 + 12)); /*0x147952ff8*/\n  }\n  v19[0] = off_1505B4FA0; /*0x147953003*/\n  v19[1] = a1; /*0x147953007*/\n  (*(void (__fastcall **)(_QWORD *, _QWORD *, _QWORD **))(a1[40] + 16LL))(v23, a1 + 40, &v14); /*0x147953028*/\n  if ( v19[0] ) /*0x147953036*/\n    (*(void (__fastcall **)(_QWORD *))(v19[0] + 8LL))(v19); /*0x147953040*/\n  v9 = *((_QWORD *)&v18 + 1); /*0x147953046*/\n  if ( *((_QWORD *)&v18 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v18 + 1) + 12LL)) ) /*0x14795304f*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v9 + 8LL))(v9); /*0x14795305c*/\n  v10 = v23[0]; /*0x147953062*/\n  v23[0] = 0; /*0x147953066*/\n  v20 = v10; /*0x14795306e*/\n  result = sub_141E33910(v6, &v20); /*0x147953079*/\n  if ( v23[0] ) /*0x147953086*/\n    result = (**(__int64 (__fastcall ***)(_QWORD, __int64))v23[0])(v23[0], 1); /*0x147953093*/\n  v12 = *((volatile signed __int32 **)&v21 + 1); /*0x14795309c*/\n  v21 = 0; /*0x1479530a0*/\n  if ( v12 ) /*0x1479530a7*/\n  {\n    if ( !_InterlockedDecrement(v12 + 2) ) /*0x1479530a9*/\n    {\n      result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v12)(v12); /*0x1479530b8*/\n      if ( !_InterlockedDecrement(v12 + 3) ) /*0x1479530be*/\n        result = (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v12 + 8LL))(v12); /*0x1479530ce*/\n    }\n    v13 = *((volatile signed __int32 **)&v21 + 1); /*0x1479530d4*/\n    v22 = 0; /*0x1479530d8*/\n    if ( *((_QWORD *)&v21 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v21 + 1) + 8LL)) ) /*0x1479530e5*/\n    {\n      result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v13)(v13); /*0x1479530f4*/\n      if ( !_InterlockedDecrement(v13 + 3) ) /*0x1479530fa*/\n        return (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v13 + 8LL))(v13); /*0x14795310a*/\n    }\n  }\n  return result; /*0x147953111*/\n}",
    "refs": [
      {
        "addr": "0x153959368",
        "name": "qword_153959368"
      },
      {
        "addr": "0x153959370",
        "name": "qword_153959370"
      },
      {
        "addr": "0x1539a4768",
        "name": "qword_1539A4768"
      },
      {
        "addr": "0x1539a4770",
        "name": "qword_1539A4770"
      },
      {
        "addr": "0x1505b4fa0",
        "name": "off_1505B4FA0"
      },
      {
        "addr": "0x141e33910",
        "name": "sub_141E33910"
      }
    ]
  },
  "assembly": {
    "addr": "0x147952F40",
    "asm": {
      "name": "sub_147952F40",
      "start_ea": "0x147952f40",
      "segment": ".text",
      "lines": [
        {
          "addr": "147952f40",
          "instruction": "push rbp",
          "label": "sub_147952F40"
        },
        {
          "addr": "147952f41",
          "instruction": "push r14"
        },
        {
          "addr": "147952f43",
          "instruction": "push rsi"
        },
        {
          "addr": "147952f44",
          "instruction": "push rdi"
        },
        {
          "addr": "147952f45",
          "instruction": "push rbx"
        },
        {
          "addr": "147952f46",
          "instruction": "sub rsp, 0C0h"
        },
        {
          "addr": "147952f4d",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "147952f55",
          "instruction": "mov [rbp+60h+var_28], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "147952f5d",
          "instruction": "mov rbx, r8"
        },
        {
          "addr": "147952f60",
          "instruction": "mov r14d, edx"
        },
        {
          "addr": "147952f63",
          "instruction": "mov rdi, rcx"
        },
        {
          "addr": "147952f66",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147952f69",
          "instruction": "mov rax, [rax+468h]"
        },
        {
          "addr": "147952f70",
          "instruction": "lea rdx, [rbp+60h+var_48]"
        },
        {
          "addr": "147952f74",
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
          "addr": "147952f7a",
          "instruction": "mov rax, qword ptr [rbp+60h+var_48]"
        },
        {
          "addr": "147952f7e",
          "instruction": "test rax, rax"
        },
        {
          "addr": "147952f81",
          "instruction": "jz loc_14795311F",
          "refs": [
            {
              "addr": "0x14795311f",
              "name": "loc_14795311F"
            }
          ]
        },
        {
          "addr": "147952f87",
          "instruction": "cmp byte ptr [rax], 0"
        },
        {
          "addr": "147952f8a",
          "instruction": "jnz short loc_147952F99",
          "refs": [
            {
              "addr": "0x147952f99",
              "name": "loc_147952F99"
            }
          ]
        },
        {
          "addr": "147952f8c",
          "instruction": "mov rax, cs:qword_153959370",
          "label": "loc_147952F8C",
          "refs": [
            {
              "addr": "0x153959370",
              "name": "qword_153959370"
            }
          ]
        },
        {
          "addr": "147952f93",
          "instruction": "mov dword ptr [rax], 0DEADC0DEh"
        },
        {
          "addr": "147952f99",
          "instruction": "mov rsi, [rbp+60h+var_38]",
          "label": "loc_147952F99"
        },
        {
          "addr": "147952f9d",
          "instruction": "mov [rbp+60h+var_C0], rdi"
        },
        {
          "addr": "147952fa1",
          "instruction": "mov [rbp+60h+var_B8], r14d"
        },
        {
          "addr": "147952fa5",
          "instruction": "mov [rbp+60h+var_B0], rbx"
        },
        {
          "addr": "147952fa9",
          "instruction": "mov rax, [rdi+0EC8h]"
        },
        {
          "addr": "147952fb0",
          "instruction": "test rax, rax"
        },
        {
          "addr": "147952fb3",
          "instruction": "jz loc_14795313E",
          "refs": [
            {
              "addr": "0x14795313e",
              "name": "loc_14795313E"
            }
          ]
        },
        {
          "addr": "147952fb9",
          "instruction": "cmp byte ptr [rax], 0"
        },
        {
          "addr": "147952fbc",
          "instruction": "jnz short loc_147952FCB",
          "refs": [
            {
              "addr": "0x147952fcb",
              "name": "loc_147952FCB"
            }
          ]
        },
        {
          "addr": "147952fbe",
          "instruction": "mov rax, cs:qword_1539A4770",
          "label": "loc_147952FBE",
          "refs": [
            {
              "addr": "0x1539a4770",
              "name": "qword_1539A4770"
            }
          ]
        },
        {
          "addr": "147952fc5",
          "instruction": "mov dword ptr [rax], 0DEADC0DEh"
        },
        {
          "addr": "147952fcb",
          "instruction": "mov rax, [rdi+0ED8h]",
          "label": "loc_147952FCB"
        },
        {
          "addr": "147952fd2",
          "instruction": "mov [rbp+60h+var_A8], rax"
        },
        {
          "addr": "147952fd6",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "147952fd9",
          "instruction": "movups [rbp+60h+var_A0], xmm0"
        },
        {
          "addr": "147952fdd",
          "instruction": "mov rax, [rdi+0A90h]"
        },
        {
          "addr": "147952fe4",
          "instruction": "test rax, rax"
        },
        {
          "addr": "147952fe7",
          "instruction": "jz short loc_147952FFC",
          "refs": [
            {
              "addr": "0x147952ffc",
              "name": "loc_147952FFC"
            }
          ]
        },
        {
          "addr": "147952fe9",
          "instruction": "mov rcx, [rdi+0A88h]"
        },
        {
          "addr": "147952ff0",
          "instruction": "mov qword ptr [rbp+60h+var_A0], rcx"
        },
        {
          "addr": "147952ff4",
          "instruction": "mov qword ptr [rbp+60h+var_A0+8], rax"
        },
        {
          "addr": "147952ff8",
          "instruction": "lock inc dword ptr [rax+0Ch]"
        },
        {
          "addr": "147952ffc",
          "instruction": "lea rax, off_1505B4FA0",
          "label": "loc_147952FFC",
          "refs": [
            {
              "addr": "0x1505b4fa0",
              "name": "off_1505B4FA0"
            }
          ]
        },
        {
          "addr": "147953003",
          "instruction": "mov [rbp+60h+var_90], rax"
        },
        {
          "addr": "147953007",
          "instruction": "mov [rbp+60h+var_88], rdi"
        },
        {
          "addr": "14795300b",
          "instruction": "mov rax, [rdi+140h]"
        },
        {
          "addr": "147953012",
          "instruction": "add rdi, 140h"
        },
        {
          "addr": "147953019",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "14795301d",
          "instruction": "lea rcx, [rbp+60h+var_30]",
          "label": "loc_14795301D"
        },
        {
          "addr": "147953021",
          "instruction": "lea r8, [rbp+60h+var_C0]"
        },
        {
          "addr": "147953025",
          "instruction": "mov rdx, rdi"
        },
        {
          "addr": "147953028",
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
          "addr": "14795302e",
          "instruction": "nop"
        },
        {
          "addr": "14795302f",
          "instruction": "mov rax, [rbp+60h+var_90]",
          "label": "loc_14795302F"
        },
        {
          "addr": "147953033",
          "instruction": "test rax, rax"
        },
        {
          "addr": "147953036",
          "instruction": "jz short loc_147953046",
          "refs": [
            {
              "addr": "0x147953046",
              "name": "loc_147953046"
            }
          ]
        },
        {
          "addr": "147953038",
          "instruction": "lea rcx, [rbp+60h+var_90]"
        },
        {
          "addr": "14795303c",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "147953040",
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
          "addr": "147953046",
          "instruction": "mov rcx, qword ptr [rbp+60h+var_A0+8]",
          "label": "loc_147953046"
        },
        {
          "addr": "14795304a",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "14795304d",
          "instruction": "jz short loc_147953062",
          "refs": [
            {
              "addr": "0x147953062",
              "name": "loc_147953062"
            }
          ]
        },
        {
          "addr": "14795304f",
          "instruction": "lock dec dword ptr [rcx+0Ch]"
        },
        {
          "addr": "147953053",
          "instruction": "jnz short loc_147953062",
          "refs": [
            {
              "addr": "0x147953062",
              "name": "loc_147953062"
            }
          ]
        },
        {
          "addr": "147953055",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147953058",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "14795305c",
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
          "addr": "147953062",
          "instruction": "mov rax, [rbp+60h+var_30]",
          "label": "loc_147953062"
        },
        {
          "addr": "147953066",
          "instruction": "mov [rbp+60h+var_30], 0"
        },
        {
          "addr": "14795306e",
          "instruction": "mov [rbp+60h+var_50], rax"
        },
        {
          "addr": "147953072",
          "instruction": "lea rdx, [rbp+60h+var_50]",
          "label": "loc_147953072"
        },
        {
          "addr": "147953076",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "147953079",
          "instruction": "call sub_141E33910",
          "refs": [
            {
              "addr": "0x141e33910",
              "name": "sub_141E33910"
            }
          ]
        },
        {
          "addr": "14795307e",
          "instruction": "nop"
        },
        {
          "addr": "14795307f",
          "instruction": "mov rcx, [rbp+60h+var_30]",
          "label": "loc_14795307F"
        },
        {
          "addr": "147953083",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "147953086",
          "instruction": "jz short loc_147953099",
          "refs": [
            {
              "addr": "0x147953099",
              "name": "loc_147953099"
            }
          ]
        },
        {
          "addr": "147953088",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "14795308b",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "14795308e",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "147953093",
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
          "addr": "147953099",
          "instruction": "xorps xmm0, xmm0",
          "label": "loc_147953099"
        },
        {
          "addr": "14795309c",
          "instruction": "mov rsi, qword ptr [rbp+60h+var_48+8]"
        },
        {
          "addr": "1479530a0",
          "instruction": "movups [rbp+60h+var_48], xmm0"
        },
        {
          "addr": "1479530a4",
          "instruction": "test rsi, rsi"
        },
        {
          "addr": "1479530a7",
          "instruction": "jz short loc_147953111",
          "refs": [
            {
              "addr": "0x147953111",
              "name": "loc_147953111"
            }
          ]
        },
        {
          "addr": "1479530a9",
          "instruction": "lock dec dword ptr [rsi+8]"
        },
        {
          "addr": "1479530ad",
          "instruction": "jnz short loc_1479530D4",
          "refs": [
            {
              "addr": "0x1479530d4",
              "name": "loc_1479530D4"
            }
          ]
        },
        {
          "addr": "1479530af",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "1479530b2",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "1479530b5",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "1479530b8",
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
          "addr": "1479530be",
          "instruction": "lock dec dword ptr [rsi+0Ch]"
        },
        {
          "addr": "1479530c2",
          "instruction": "jnz short loc_1479530D4",
          "refs": [
            {
              "addr": "0x1479530d4",
              "name": "loc_1479530D4"
            }
          ]
        },
        {
          "addr": "1479530c4",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "1479530c7",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "1479530cb",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "1479530ce",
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
          "addr": "1479530d4",
          "instruction": "mov rsi, qword ptr [rbp+60h+var_48+8]",
          "label": "loc_1479530D4"
        },
        {
          "addr": "1479530d8",
          "instruction": "mov [rbp+60h+var_38], 0"
        },
        {
          "addr": "1479530e0",
          "instruction": "test rsi, rsi"
        },
        {
          "addr": "1479530e3",
          "instruction": "jz short loc_147953111",
          "refs": [
            {
              "addr": "0x147953111",
              "name": "loc_147953111"
            }
          ]
        },
        {
          "addr": "1479530e5",
          "instruction": "lock dec dword ptr [rsi+8]"
        },
        {
          "addr": "1479530e9",
          "instruction": "jnz short loc_147953111",
          "refs": [
            {
              "addr": "0x147953111",
              "name": "loc_147953111"
            }
          ]
        },
        {
          "addr": "1479530eb",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "1479530ee",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "1479530f1",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "1479530f4",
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
          "addr": "1479530fa",
          "instruction": "lock dec dword ptr [rsi+0Ch]"
        },
        {
          "addr": "1479530fe",
          "instruction": "jnz short loc_147953111",
          "refs": [
            {
              "addr": "0x147953111",
              "name": "loc_147953111"
            }
          ]
        },
        {
          "addr": "147953100",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "147953103",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "147953107",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "14795310a",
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
          "addr": "147953110",
          "instruction": "nop"
        },
        {
          "addr": "147953111",
          "instruction": "add rsp, 0C0h",
          "label": "loc_147953111"
        },
        {
          "addr": "147953118",
          "instruction": "pop rbx"
        },
        {
          "addr": "147953119",
          "instruction": "pop rdi"
        },
        {
          "addr": "14795311a",
          "instruction": "pop rsi"
        },
        {
          "addr": "14795311b",
          "instruction": "pop r14"
        },
        {
          "addr": "14795311d",
          "instruction": "pop rbp"
        },
        {
          "addr": "14795311e",
          "instruction": "retn"
        },
        {
          "addr": "14795311f",
          "instruction": "mov rax, cs:qword_153959368",
          "label": "loc_14795311F",
          "refs": [
            {
              "addr": "0x153959368",
              "name": "qword_153959368"
            }
          ]
        },
        {
          "addr": "147953126",
          "instruction": "mov dword ptr [rax], 0DEADC0DEh"
        },
        {
          "addr": "14795312c",
          "instruction": "mov rax, qword ptr [rbp+60h+var_48]"
        },
        {
          "addr": "147953130",
          "instruction": "cmp byte ptr [rax], 0"
        },
        {
          "addr": "147953133",
          "instruction": "jz loc_147952F8C",
          "refs": [
            {
              "addr": "0x147952f8c",
              "name": "loc_147952F8C"
            }
          ]
        },
        {
          "addr": "147953139",
          "instruction": "jmp loc_147952F99",
          "refs": [
            {
              "addr": "0x147952f99",
              "name": "loc_147952F99"
            }
          ]
        },
        {
          "addr": "14795313e",
          "instruction": "mov rax, cs:qword_1539A4768",
          "label": "loc_14795313E",
          "refs": [
            {
              "addr": "0x1539a4768",
              "name": "qword_1539A4768"
            }
          ]
        },
        {
          "addr": "147953145",
          "instruction": "mov dword ptr [rax], 0DEADC0DEh"
        },
        {
          "addr": "14795314b",
          "instruction": "mov rax, [rdi+0EC8h]"
        },
        {
          "addr": "147953152",
          "instruction": "cmp byte ptr [rax], 0"
        },
        {
          "addr": "147953155",
          "instruction": "jz loc_147952FBE",
          "refs": [
            {
              "addr": "0x147952fbe",
              "name": "loc_147952FBE"
            }
          ]
        },
        {
          "addr": "14795315b",
          "instruction": "jmp loc_147952FCB",
          "refs": [
            {
              "addr": "0x147952fcb",
              "name": "loc_147952FCB"
            }
          ]
        },
        {
          "addr": "147953160",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_147953160"
        },
        {
          "addr": "147953165",
          "instruction": "push rbp"
        },
        {
          "addr": "147953166",
          "instruction": "push r14"
        },
        {
          "addr": "147953168",
          "instruction": "push rsi"
        },
        {
          "addr": "147953169",
          "instruction": "push rdi"
        },
        {
          "addr": "14795316a",
          "instruction": "push rbx"
        },
        {
          "addr": "14795316b",
          "instruction": "sub rsp, 20h"
        },
        {
          "addr": "14795316f",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "147953176",
          "instruction": "mov rcx, [rbp+60h+var_30]"
        },
        {
          "addr": "14795317a",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "14795317d",
          "instruction": "jz short loc_147953191",
          "refs": [
            {
              "addr": "0x147953191",
              "name": "loc_147953191"
            }
          ]
        },
        {
          "addr": "14795317f",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147953182",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "147953185",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "14795318a",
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
          "addr": "147953190",
          "instruction": "nop"
        },
        {
          "addr": "147953191",
          "instruction": "add rsp, 20h",
          "label": "loc_147953191"
        },
        {
          "addr": "147953195",
          "instruction": "pop rbx"
        },
        {
          "addr": "147953196",
          "instruction": "pop rdi"
        },
        {
          "addr": "147953197",
          "instruction": "pop rsi"
        },
        {
          "addr": "147953198",
          "instruction": "pop r14"
        },
        {
          "addr": "14795319a",
          "instruction": "pop rbp"
        },
        {
          "addr": "14795319b",
          "instruction": "retn"
        },
        {
          "addr": "1479531a0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_1479531A0"
        },
        {
          "addr": "1479531a5",
          "instruction": "push rbp"
        },
        {
          "addr": "1479531a6",
          "instruction": "push r14"
        },
        {
          "addr": "1479531a8",
          "instruction": "push rsi"
        },
        {
          "addr": "1479531a9",
          "instruction": "push rdi"
        },
        {
          "addr": "1479531aa",
          "instruction": "push rbx"
        },
        {
          "addr": "1479531ab",
          "instruction": "sub rsp, 20h"
        },
        {
          "addr": "1479531af",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "1479531b6",
          "instruction": "lea rcx, [rbp+60h+var_48]"
        },
        {
          "addr": "1479531ba",
          "instruction": "call sub_1408AD9E0",
          "refs": [
            {
              "addr": "0x1408ad9e0",
              "name": "sub_1408AD9E0"
            }
          ]
        },
        {
          "addr": "1479531bf",
          "instruction": "nop"
        },
        {
          "addr": "1479531c0",
          "instruction": "add rsp, 20h"
        },
        {
          "addr": "1479531c4",
          "instruction": "pop rbx"
        },
        {
          "addr": "1479531c5",
          "instruction": "pop rdi"
        },
        {
          "addr": "1479531c6",
          "instruction": "pop rsi"
        },
        {
          "addr": "1479531c7",
          "instruction": "pop r14"
        },
        {
          "addr": "1479531c9",
          "instruction": "pop rbp"
        },
        {
          "addr": "1479531ca",
          "instruction": "retn"
        },
        {
          "addr": "1479531d0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_1479531D0"
        },
        {
          "addr": "1479531d5",
          "instruction": "push rbp"
        },
        {
          "addr": "1479531d6",
          "instruction": "push r14"
        },
        {
          "addr": "1479531d8",
          "instruction": "push rsi"
        },
        {
          "addr": "1479531d9",
          "instruction": "push rdi"
        },
        {
          "addr": "1479531da",
          "instruction": "push rbx"
        },
        {
          "addr": "1479531db",
          "instruction": "sub rsp, 20h"
        },
        {
          "addr": "1479531df",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "1479531e6",
          "instruction": "lea rcx, [rbp+60h+var_C0]"
        },
        {
          "addr": "1479531ea",
          "instruction": "call sub_147952120",
          "refs": [
            {
              "addr": "0x147952120",
              "name": "sub_147952120"
            }
          ]
        },
        {
          "addr": "1479531ef",
          "instruction": "nop"
        },
        {
          "addr": "1479531f0",
          "instruction": "add rsp, 20h"
        },
        {
          "addr": "1479531f4",
          "instruction": "pop rbx"
        },
        {
          "addr": "1479531f5",
          "instruction": "pop rdi"
        },
        {
          "addr": "1479531f6",
          "instruction": "pop rsi"
        },
        {
          "addr": "1479531f7",
          "instruction": "pop r14"
        },
        {
          "addr": "1479531f9",
          "instruction": "pop rbp"
        },
        {
          "addr": "1479531fa",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "var_C0",
          "offset": "0x20",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B8",
          "offset": "0x28",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_B0",
          "offset": "0x30",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A8",
          "offset": "0x38",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A0",
          "offset": "0x40",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_90",
          "offset": "0x50",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_88",
          "offset": "0x58",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x90",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_48",
          "offset": "0x98",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_38",
          "offset": "0xa8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_30",
          "offset": "0xb0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_28",
          "offset": "0xb8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0xe0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0xe8",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0xf8",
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
          "type": "int"
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 195,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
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
      }
    ]
  }
}
```
