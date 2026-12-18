# Provider sender packet routing

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "decompilation": {
    "data": [
      {
        "addr": "0x142B4EC90",
        "code": "unsigned __int64 __fastcall sub_142B4EC90(unsigned __int64 a1, __int64 *a2, unsigned __int8 *a3)\n{\n  _QWORD *v5; // r15\n  _QWORD *v6; // rax\n  _QWORD *v7; // rax\n  _QWORD *v8; // rax\n  _QWORD *v9; // rax\n  __int64 v10; // rbx\n  unsigned int v11; // eax\n  __int64 v12; // rbx\n  __int64 v13; // rdi\n  __int64 v14; // r12\n  __int64 v15; // r13\n  int v16; // r14d\n  int v17; // ebp\n  unsigned int v18; // ebp\n  _QWORD *v19; // rax\n  _QWORD *v20; // rax\n  __int64 v21; // r12\n  __int64 v22; // rcx\n  unsigned __int64 result; // rax\n  _BYTE v24[40]; // [rsp+0h] [rbp-78h] BYREF\n  __int64 v25; // [rsp+28h] [rbp-50h] BYREF\n  __int64 v26; // [rsp+30h] [rbp-48h]\n\n  if ( *(_BYTE *)(a1 + 40) != 1 ) /*0x142b4ecb9*/\n  {\n    *(_DWORD *)qword_1539C1348 = -559038242; /*0x142b4ecc2*/\n    if ( *(_BYTE *)(a1 + 40) != 1 ) /*0x142b4eccc*/\nLABEL_24:\n      sub_1408D2AB0(a1); /*0x142b4ef14*/\n  }\n  if ( *a2 != a2[1] ) /*0x142b4ecd9*/\n  {\n    v5 = *(_QWORD **)(a1 + 32); /*0x142b4ecdf*/\n    v6 = (_QWORD *)v5[63]; /*0x142b4ece3*/\n    if ( !v6 /*0x142b4ecff*/\n      || !(*(unsigned int (__fastcall **)(_QWORD, __int64 *, unsigned __int8 *))(*(_QWORD *)*v6 + 80LL))(*v6, a2, a3) )\n    {\n      v7 = (_QWORD *)v5[64]; /*0x142b4ed0d*/\n      if ( !v7 /*0x142b4ed29*/\n        || !(*(unsigned int (__fastcall **)(_QWORD, __int64 *, unsigned __int8 *))(*(_QWORD *)*v7 + 80LL))(*v7, a2, a3) )\n      {\n        v8 = (_QWORD *)v5[65]; /*0x142b4ed37*/\n        if ( !v8 /*0x142b4ed53*/\n          || !(*(unsigned int (__fastcall **)(_QWORD, __int64 *, unsigned __int8 *))(*(_QWORD *)*v8 + 80LL))(\n                *v8,\n                a2,\n                a3) )\n        {\n          v9 = (_QWORD *)v5[66]; /*0x142b4ed61*/\n          if ( !v9 /*0x142b4ed7d*/\n            || !(*(unsigned int (__fastcall **)(_QWORD, __int64 *, unsigned __int8 *))(*(_QWORD *)*v9 + 80LL))(\n                  *v9,\n                  a2,\n                  a3) )\n          {\n            v10 = v5[74]; /*0x142b4ed8b*/\n            v11 = (*(__int64 (__fastcall **)(unsigned __int8 *))(*(_QWORD *)a3 + 8LL))(a3); /*0x142b4ed9c*/\n            (*(void (__fastcall **)(__int64, __int64 *, _QWORD))(*(_QWORD *)v10 + 8LL))(v10, &v25, v11); /*0x142b4edb7*/\n            v12 = *a2; /*0x142b4edbd*/\n            v13 = a2[1]; /*0x142b4edc0*/\n            if ( v12 != v13 ) /*0x142b4edc7*/\n            {\n              v14 = 0; /*0x142b4edcd*/\n              do /*0x142b4ee89*/\n              {\n                if ( !v14 || *(_BYTE *)(v12 + 176) != *(_BYTE *)(v14 + 176) ) /*0x142b4ee9f*/\n                {\n                  v19 = (_QWORD *)v5[62]; /*0x142b4eea1*/\n                  v19[2] = 0; /*0x142b4eea8*/\n                  if ( v19[3] >= 0x10u ) /*0x142b4eeb5*/\n                    v19 = (_QWORD *)*v19; /*0x142b4eeb7*/\n                  *(_BYTE *)v19 = 0; /*0x142b4eeba*/\n                  v20 = (_QWORD *)v5[62]; /*0x142b4eebd*/\n                  v21 = v5[73]; /*0x142b4eec4*/\n                  v22 = v20[2]; /*0x142b4eecb*/\n                  if ( v20[3] >= 0x10u ) /*0x142b4eed4*/\n                    v20 = (_QWORD *)*v20; /*0x142b4eeda*/\n                  v5[58] = v20; /*0x142b4ede0*/\n                  v5[59] = v22; /*0x142b4ede7*/\n                  v5[60] = 0; /*0x142b4edee*/\n                  v15 = v25; /*0x142b4edf9*/\n                  v16 = *(unsigned __int8 *)(v12 + 176); /*0x142b4edfe*/\n                  v17 = a3[16]; /*0x142b4ee06*/\n                  v18 = (*(__int64 (__fastcall **)(unsigned __int8 *))(*(_QWORD *)a3 + 8LL))(a3) /*0x142b4ee24*/\n                      | (v16 << 10)\n                      | (v17 << 12);\n                  (*(void (__fastcall **)(_QWORD *, _QWORD, const char *, _QWORD))(v5[53] + 96LL))( /*0x142b4ee47*/\n                    v5 + 53,\n                    v18,\n                    \"Header Data\",\n                    0);\n                  (*(void (__fastcall **)(unsigned __int8 *, _QWORD *, __int64, __int64))(*(_QWORD *)a3 + 40LL))( /*0x142b4ee60*/\n                    a3,\n                    v5 + 53,\n                    v21,\n                    v15);\n                  v14 = v12; /*0x142b4ee66*/\n                }\n                sub_142B713F0(v5 + 3, v12, a3, v5[62]); /*0x142b4ee7a*/\n                v12 += 184; /*0x142b4ee7f*/\n              }\n              while ( v12 != v13 ); /*0x142b4ee89*/\n            }\n          }\n        }\n      }\n    }\n  }\n  result = (unsigned __int64)v24 ^ v26; /*0x142b4eee7*/\n  if ( _security_cookie != ((unsigned __int64)v24 ^ v26) ) /*0x142b4eef4*/\n  {\n    a1 = (unsigned __int64)v24 ^ v26; /*0x142b4ef0c*/\n    goto LABEL_24; /*0x142b4ef0c*/\n  }\n  return result; /*0x142b4eef6*/\n}",
        "refs": [
          {
            "addr": "0x1539c1348",
            "name": "qword_1539C1348"
          },
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          },
          {
            "addr": "0x15091f575",
            "name": "aHeaderData",
            "string": "Header Data"
          },
          {
            "addr": "0x142b713f0",
            "name": "sub_142B713F0"
          },
          {
            "addr": "0x1538c5280",
            "name": "__security_cookie"
          }
        ]
      },
      {
        "addr": "0x142B4E820",
        "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_142B4E820(_QWORD *a1, _DWORD *a2, unsigned __int8 *a3, unsigned __int8 a4)\n{\n  _BYTE *v7; // r14\n  __int64 i; // r14\n  _QWORD *v9; // rax\n  __int64 result; // rax\n  unsigned __int64 v11; // r15\n  _QWORD *v12; // rax\n  _QWORD *v13; // rcx\n  __int64 v14; // rax\n  __int64 v15; // r14\n  unsigned int v16; // eax\n  __int64 v17; // r15\n  __int64 v18; // r12\n  int v19; // eax\n  __int64 v20; // r15\n  __int64 v21; // r12\n  int v22; // r13d\n  __int64 v23; // r12\n  __int64 v24; // rdi\n  __int64 v25; // r14\n  __int64 perf_frequency; // r15\n  __int64 perf_counter; // rax\n  __int64 v28; // rax\n  __int64 v29; // rax\n  __int64 v30; // rdx\n  __int64 v31; // rt2\n  __int64 v32; // rcx\n  __int64 v33; // rax\n  __int64 v34; // rax\n  __int64 v35; // rcx\n  _BYTE Src[176]; // [rsp+28h] [rbp-58h] BYREF\n  __int64 v37; // [rsp+D8h] [rbp+58h] BYREF\n  _QWORD v38[2]; // [rsp+E0h] [rbp+60h] BYREF\n  _BYTE *v39; // [rsp+F0h] [rbp+70h]\n  _DWORD *v40; // [rsp+F8h] [rbp+78h]\n  __int64 v41; // [rsp+100h] [rbp+80h]\n\n  v41 = -2; /*0x142b4e83b*/\n  v40 = a2; /*0x142b4e859*/\n  memcpy(Src, a2, sizeof(Src)); /*0x142b4e85d*/\n  v7 = (_BYTE *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142b4e87b*/\n                  off_1538E3BF8[0],\n                  184);\n  if ( !v7 ) /*0x142b4e881*/\n    sub_141320A60(184); /*0x142b4ebdb*/\n  v38[0] = v7; /*0x142b4e887*/\n  v39 = v7 + 184; /*0x142b4e895*/\n  memcpy(v7, Src, 0xB0u); /*0x142b4e8a6*/\n  v7[176] = a4; /*0x142b4e8ab*/\n  v38[1] = v7 + 184; /*0x142b4e8b2*/\n  for ( i = 60; i != 64; ++i ) /*0x142b4e8b6*/\n  {\n    v9 = (_QWORD *)a1[i]; /*0x142b4e8dd*/\n    if ( v9 ) /*0x142b4e8e4*/\n    {\n      result = (*(__int64 (__fastcall **)(_QWORD, _QWORD *, unsigned __int8 *))(*(_QWORD *)*v9 + 80LL))(*v9, v38, a3); /*0x142b4e8f6*/\n      if ( (_DWORD)result ) /*0x142b4e8ff*/\n        goto LABEL_34; /*0x142b4e8ff*/\n    }\n  }\n  v11 = a3[16]; /*0x142b4e906*/\n  if ( v11 <= 3 && a1[v11 + 60] ) /*0x142b4e911*/\n  {\n    (*(void (__fastcall **)(unsigned __int8 *))(*(_QWORD *)a3 + 8LL))(a3); /*0x142b4e92b*/\n    _guard_dispatch_icall_fptr(); /*0x142b4e955*/\n  }\n  v12 = (_QWORD *)a1[59]; /*0x142b4e959*/\n  v12[2] = 0; /*0x142b4e960*/\n  if ( v12[3] >= 0x10u ) /*0x142b4e96d*/\n    v12 = (_QWORD *)*v12; /*0x142b4e96f*/\n  *(_BYTE *)v12 = 0; /*0x142b4e972*/\n  v13 = (_QWORD *)a1[59]; /*0x142b4e975*/\n  v14 = v13[2]; /*0x142b4e97c*/\n  if ( v13[3] >= 0x10u ) /*0x142b4e985*/\n    v13 = (_QWORD *)*v13; /*0x142b4e987*/\n  v15 = a1[71]; /*0x142b4e98a*/\n  a1[55] = v13; /*0x142b4e991*/\n  a1[56] = v14; /*0x142b4e998*/\n  a1[57] = 0; /*0x142b4e99f*/\n  v16 = (*(__int64 (__fastcall **)(unsigned __int8 *))(*(_QWORD *)a3 + 8LL))(a3); /*0x142b4e9b4*/\n  (*(void (__fastcall **)(__int64, __int64 *, _QWORD))(*(_QWORD *)v15 + 8LL))(v15, &v37, v16); /*0x142b4e9cf*/\n  v17 = a1[70]; /*0x142b4e9d6*/\n  v18 = v37; /*0x142b4e9dd*/\n  LODWORD(v15) = a3[16]; /*0x142b4e9e1*/\n  v19 = (*(__int64 (__fastcall **)(unsigned __int8 *))(*(_QWORD *)a3 + 8LL))(a3); /*0x142b4e9f0*/\n  (*(void (__fastcall **)(_QWORD *, _QWORD, const char *, _QWORD))(a1[50] + 96LL))( /*0x142b4ea29*/\n    a1 + 50,\n    v19 | (a4 << 10) | ((_DWORD)v15 << 12),\n    \"Header Data\",\n    0);\n  (*(void (__fastcall **)(unsigned __int8 *, _QWORD *, __int64, __int64))(*(_QWORD *)a3 + 40LL))(a3, a1 + 50, v17, v18); /*0x142b4ea43*/\n  v20 = a1[24]; /*0x142b4ea4a*/\n  v21 = a1[25] - v20; /*0x142b4ea58*/\n  if ( v21 ) /*0x142b4ea5b*/\n  {\n    v22 = v40[42]; /*0x142b4ea65*/\n    v23 = v21 >> 3; /*0x142b4ea6c*/\n    v24 = 0; /*0x142b4ea70*/\n    while ( 1 ) /*0x142b4ea8c*/\n    {\n      v25 = *(_QWORD *)(v20 + 8 * v24); /*0x142b4ea8c*/\n      if ( *(_DWORD *)(v25 + 168) == v22 ) /*0x142b4ea97*/\n      {\n        if ( (unsigned __int8)sub_142B644A0(*(_QWORD *)(v20 + 8 * v24), v40) ) /*0x142b4eaa0*/\n          break; /*0x142b4eaa0*/\n      }\n      if ( v23 == ++v24 ) /*0x142b4ea86*/\n        goto LABEL_33; /*0x142b4ea86*/\n    }\n    perf_frequency = Query_perf_frequency(); /*0x142b4eaae*/\n    perf_counter = Query_perf_counter(); /*0x142b4eab1*/\n    if ( perf_frequency == 24000000 ) /*0x142b4eabd*/\n    {\n      v28 = 1000000000 * (perf_counter / 24000000) + 1000000000 * (perf_counter % 24000000) / 24000000; /*0x142b4eb27*/\n    }\n    else if ( perf_frequency == 10000000 ) /*0x142b4eac6*/\n    {\n      v28 = 100 * perf_counter; /*0x142b4eac8*/\n    }\n    else\n    {\n      if ( (perf_frequency | (unsigned __int64)perf_counter) >> 32 ) /*0x142b4eb32*/\n      {\n        v31 = perf_counter % perf_frequency; /*0x142b4eb3a*/\n        v29 = perf_counter / perf_frequency; /*0x142b4eb3a*/\n        v30 = v31; /*0x142b4eb3a*/\n      }\n      else\n      {\n        v30 = (unsigned int)perf_counter % (unsigned int)perf_frequency; /*0x142b4eb41*/\n        v29 = (unsigned int)perf_counter / (unsigned int)perf_frequency; /*0x142b4eb41*/\n      }\n      v32 = 1000000000 * v29; /*0x142b4eb44*/\n      v33 = 1000000000 * v30; /*0x142b4eb4b*/\n      if ( (perf_frequency | (unsigned __int64)(1000000000 * v30)) >> 32 ) /*0x142b4eb58*/\n        v34 = v33 / perf_frequency; /*0x142b4eb60*/\n      else\n        v34 = (unsigned int)v33 / (unsigned int)perf_frequency; /*0x142b4eb67*/\n      v28 = v32 + v34; /*0x142b4eb6a*/\n    }\n    *(_QWORD *)(v25 + 296) = v28; /*0x142b4eb6d*/\n  }\nLABEL_33:\n  result = sub_142B713F0(a1, v40, a3, a1[59]); /*0x142b4eb74*/\nLABEL_34:\n  v35 = v38[0]; /*0x142b4eb8b*/\n  if ( v38[0] ) /*0x142b4eb92*/\n  {\n    if ( (unsigned __int64)&v39[-v38[0]] >= 0x1000 ) /*0x142b4eba2*/\n    {\n      if ( (unsigned __int64)(v38[0] - 8LL - *(_QWORD *)(v38[0] - 8LL)) >= 0x20 ) /*0x142b4ebb3*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142b4ebf8*/\n      v35 = *(_QWORD *)(v38[0] - 8LL); /*0x142b4ebb9*/\n    }\n    return sub_1500BAE10(v35); /*0x142b4ebbc*/\n  }\n  return result; /*0x142b4ebc2*/\n}",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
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
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x15091f575",
            "name": "aHeaderData",
            "string": "Header Data"
          },
          {
            "addr": "0x142b644a0",
            "name": "sub_142B644A0"
          },
          {
            "addr": "0x1500ca9b0",
            "name": "_Query_perf_frequency"
          },
          {
            "addr": "0x1500ca9c0",
            "name": "_Query_perf_counter"
          },
          {
            "addr": "0x142b713f0",
            "name": "sub_142B713F0"
          },
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          },
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      }
    ],
    "next_offset": null,
    "total": 2,
    "stop_reason": "complete"
  },
  "assembly": [
    {
      "addr": "0x142B4EC90",
      "asm": {
        "name": "sub_142B4EC90",
        "start_ea": "0x142b4ec90",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b4ec90",
            "instruction": "push r15",
            "label": "sub_142B4EC90"
          },
          {
            "addr": "142b4ec92",
            "instruction": "push r14"
          },
          {
            "addr": "142b4ec94",
            "instruction": "push r13"
          },
          {
            "addr": "142b4ec96",
            "instruction": "push r12"
          },
          {
            "addr": "142b4ec98",
            "instruction": "push rsi"
          },
          {
            "addr": "142b4ec99",
            "instruction": "push rdi"
          },
          {
            "addr": "142b4ec9a",
            "instruction": "push rbp"
          },
          {
            "addr": "142b4ec9b",
            "instruction": "push rbx"
          },
          {
            "addr": "142b4ec9c",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "142b4eca0",
            "instruction": "mov rsi, r8"
          },
          {
            "addr": "142b4eca3",
            "instruction": "mov rdi, rdx"
          },
          {
            "addr": "142b4eca6",
            "instruction": "mov rax, cs:__security_cookie",
            "refs": [
              {
                "addr": "0x1538c5280",
                "name": "__security_cookie"
              }
            ]
          },
          {
            "addr": "142b4ecad",
            "instruction": "xor rax, rsp"
          },
          {
            "addr": "142b4ecb0",
            "instruction": "mov [rsp+78h+var_48], rax"
          },
          {
            "addr": "142b4ecb5",
            "instruction": "cmp byte ptr [rcx+28h], 1"
          },
          {
            "addr": "142b4ecb9",
            "instruction": "jz short loc_142B4ECD2",
            "refs": [
              {
                "addr": "0x142b4ecd2",
                "name": "loc_142B4ECD2"
              }
            ]
          },
          {
            "addr": "142b4ecbb",
            "instruction": "mov rax, cs:qword_1539C1348",
            "refs": [
              {
                "addr": "0x1539c1348",
                "name": "qword_1539C1348"
              }
            ]
          },
          {
            "addr": "142b4ecc2",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "142b4ecc8",
            "instruction": "cmp byte ptr [rcx+28h], 1"
          },
          {
            "addr": "142b4eccc",
            "instruction": "jnz loc_142B4EF14",
            "refs": [
              {
                "addr": "0x142b4ef14",
                "name": "loc_142B4EF14"
              }
            ]
          },
          {
            "addr": "142b4ecd2",
            "instruction": "mov rax, [rdi]",
            "label": "loc_142B4ECD2"
          },
          {
            "addr": "142b4ecd5",
            "instruction": "cmp rax, [rdi+8]"
          },
          {
            "addr": "142b4ecd9",
            "instruction": "jz loc_142B4EEE2",
            "refs": [
              {
                "addr": "0x142b4eee2",
                "name": "loc_142B4EEE2"
              }
            ]
          },
          {
            "addr": "142b4ecdf",
            "instruction": "mov r15, [rcx+20h]"
          },
          {
            "addr": "142b4ece3",
            "instruction": "mov rax, [r15+1F8h]"
          },
          {
            "addr": "142b4ecea",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4eced",
            "instruction": "jz short loc_142B4ED0D",
            "refs": [
              {
                "addr": "0x142b4ed0d",
                "name": "loc_142B4ED0D"
              }
            ]
          },
          {
            "addr": "142b4ecef",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "142b4ecf2",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b4ecf5",
            "instruction": "mov rax, [rax+50h]"
          },
          {
            "addr": "142b4ecf9",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b4ecfc",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4ecff",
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
            "addr": "142b4ed05",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b4ed07",
            "instruction": "jnz loc_142B4EEE2",
            "refs": [
              {
                "addr": "0x142b4eee2",
                "name": "loc_142B4EEE2"
              }
            ]
          },
          {
            "addr": "142b4ed0d",
            "instruction": "mov rax, [r15+200h]",
            "label": "loc_142B4ED0D"
          },
          {
            "addr": "142b4ed14",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4ed17",
            "instruction": "jz short loc_142B4ED37",
            "refs": [
              {
                "addr": "0x142b4ed37",
                "name": "loc_142B4ED37"
              }
            ]
          },
          {
            "addr": "142b4ed19",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "142b4ed1c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b4ed1f",
            "instruction": "mov rax, [rax+50h]"
          },
          {
            "addr": "142b4ed23",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b4ed26",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4ed29",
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
            "addr": "142b4ed2f",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b4ed31",
            "instruction": "jnz loc_142B4EEE2",
            "refs": [
              {
                "addr": "0x142b4eee2",
                "name": "loc_142B4EEE2"
              }
            ]
          },
          {
            "addr": "142b4ed37",
            "instruction": "mov rax, [r15+208h]",
            "label": "loc_142B4ED37"
          },
          {
            "addr": "142b4ed3e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4ed41",
            "instruction": "jz short loc_142B4ED61",
            "refs": [
              {
                "addr": "0x142b4ed61",
                "name": "loc_142B4ED61"
              }
            ]
          },
          {
            "addr": "142b4ed43",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "142b4ed46",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b4ed49",
            "instruction": "mov rax, [rax+50h]"
          },
          {
            "addr": "142b4ed4d",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b4ed50",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4ed53",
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
            "addr": "142b4ed59",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b4ed5b",
            "instruction": "jnz loc_142B4EEE2",
            "refs": [
              {
                "addr": "0x142b4eee2",
                "name": "loc_142B4EEE2"
              }
            ]
          },
          {
            "addr": "142b4ed61",
            "instruction": "mov rax, [r15+210h]",
            "label": "loc_142B4ED61"
          },
          {
            "addr": "142b4ed68",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4ed6b",
            "instruction": "jz short loc_142B4ED8B",
            "refs": [
              {
                "addr": "0x142b4ed8b",
                "name": "loc_142B4ED8B"
              }
            ]
          },
          {
            "addr": "142b4ed6d",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "142b4ed70",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b4ed73",
            "instruction": "mov rax, [rax+50h]"
          },
          {
            "addr": "142b4ed77",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b4ed7a",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4ed7d",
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
            "addr": "142b4ed83",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b4ed85",
            "instruction": "jnz loc_142B4EEE2",
            "refs": [
              {
                "addr": "0x142b4eee2",
                "name": "loc_142B4EEE2"
              }
            ]
          },
          {
            "addr": "142b4ed8b",
            "instruction": "mov rbx, [r15+250h]",
            "label": "loc_142B4ED8B"
          },
          {
            "addr": "142b4ed92",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "142b4ed95",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b4ed99",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "142b4ed9c",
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
            "addr": "142b4eda2",
            "instruction": "mov rcx, [rbx]"
          },
          {
            "addr": "142b4eda5",
            "instruction": "mov r9, [rcx+8]"
          },
          {
            "addr": "142b4eda9",
            "instruction": "lea rdx, [rsp+78h+var_50]"
          },
          {
            "addr": "142b4edae",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "142b4edb1",
            "instruction": "mov r8d, eax"
          },
          {
            "addr": "142b4edb4",
            "instruction": "mov rax, r9"
          },
          {
            "addr": "142b4edb7",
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
            "addr": "142b4edbd",
            "instruction": "mov rbx, [rdi]"
          },
          {
            "addr": "142b4edc0",
            "instruction": "mov rdi, [rdi+8]"
          },
          {
            "addr": "142b4edc4",
            "instruction": "cmp rbx, rdi"
          },
          {
            "addr": "142b4edc7",
            "instruction": "jz loc_142B4EEE2",
            "refs": [
              {
                "addr": "0x142b4eee2",
                "name": "loc_142B4EEE2"
              }
            ]
          },
          {
            "addr": "142b4edcd",
            "instruction": "xor r12d, r12d"
          },
          {
            "addr": "142b4edd0",
            "instruction": "jmp loc_142B4EE8B",
            "refs": [
              {
                "addr": "0x142b4ee8b",
                "name": "loc_142B4EE8B"
              }
            ]
          },
          {
            "addr": "142b4ede0",
            "instruction": "mov [r15+1D0h], rax",
            "label": "loc_142B4EDE0"
          },
          {
            "addr": "142b4ede7",
            "instruction": "mov [r15+1D8h], rcx"
          },
          {
            "addr": "142b4edee",
            "instruction": "mov qword ptr [r15+1E0h], 0"
          },
          {
            "addr": "142b4edf9",
            "instruction": "mov r13, [rsp+78h+var_50]"
          },
          {
            "addr": "142b4edfe",
            "instruction": "movzx r14d, byte ptr [rbx+0B0h]"
          },
          {
            "addr": "142b4ee06",
            "instruction": "movzx ebp, byte ptr [rsi+10h]"
          },
          {
            "addr": "142b4ee0a",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "142b4ee0d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b4ee11",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "142b4ee14",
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
            "addr": "142b4ee1a",
            "instruction": "shl r14d, 0Ah"
          },
          {
            "addr": "142b4ee1e",
            "instruction": "shl ebp, 0Ch"
          },
          {
            "addr": "142b4ee21",
            "instruction": "or ebp, r14d"
          },
          {
            "addr": "142b4ee24",
            "instruction": "or ebp, eax"
          },
          {
            "addr": "142b4ee26",
            "instruction": "mov rax, [r15+1A8h]"
          },
          {
            "addr": "142b4ee2d",
            "instruction": "mov rax, [rax+60h]"
          },
          {
            "addr": "142b4ee31",
            "instruction": "lea r14, [r15+1A8h]"
          },
          {
            "addr": "142b4ee38",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142b4ee3b",
            "instruction": "mov edx, ebp"
          },
          {
            "addr": "142b4ee3d",
            "instruction": "lea r8, aHeaderData; \"Header Data\"",
            "refs": [
              {
                "addr": "0x15091f575",
                "name": "aHeaderData",
                "string": "Header Data"
              }
            ]
          },
          {
            "addr": "142b4ee44",
            "instruction": "xor r9d, r9d"
          },
          {
            "addr": "142b4ee47",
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
            "addr": "142b4ee4d",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "142b4ee50",
            "instruction": "mov rax, [rax+28h]"
          },
          {
            "addr": "142b4ee54",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "142b4ee57",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142b4ee5a",
            "instruction": "mov r8, r12"
          },
          {
            "addr": "142b4ee5d",
            "instruction": "mov r9, r13"
          },
          {
            "addr": "142b4ee60",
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
            "addr": "142b4ee66",
            "instruction": "mov r12, rbx"
          },
          {
            "addr": "142b4ee69",
            "instruction": "mov r9, [r15+1F0h]",
            "label": "loc_142B4EE69"
          },
          {
            "addr": "142b4ee70",
            "instruction": "lea rcx, [r15+18h]"
          },
          {
            "addr": "142b4ee74",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "142b4ee77",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4ee7a",
            "instruction": "call sub_142B713F0",
            "refs": [
              {
                "addr": "0x142b713f0",
                "name": "sub_142B713F0"
              }
            ]
          },
          {
            "addr": "142b4ee7f",
            "instruction": "add rbx, 0B8h"
          },
          {
            "addr": "142b4ee86",
            "instruction": "cmp rbx, rdi"
          },
          {
            "addr": "142b4ee89",
            "instruction": "jz short loc_142B4EEE2",
            "refs": [
              {
                "addr": "0x142b4eee2",
                "name": "loc_142B4EEE2"
              }
            ]
          },
          {
            "addr": "142b4ee8b",
            "instruction": "test r12, r12",
            "label": "loc_142B4EE8B"
          },
          {
            "addr": "142b4ee8e",
            "instruction": "jz short loc_142B4EEA1",
            "refs": [
              {
                "addr": "0x142b4eea1",
                "name": "loc_142B4EEA1"
              }
            ]
          },
          {
            "addr": "142b4ee90",
            "instruction": "movzx eax, byte ptr [rbx+0B0h]"
          },
          {
            "addr": "142b4ee97",
            "instruction": "cmp al, [r12+0B0h]"
          },
          {
            "addr": "142b4ee9f",
            "instruction": "jz short loc_142B4EE69",
            "refs": [
              {
                "addr": "0x142b4ee69",
                "name": "loc_142B4EE69"
              }
            ]
          },
          {
            "addr": "142b4eea1",
            "instruction": "mov rax, [r15+1F0h]",
            "label": "loc_142B4EEA1"
          },
          {
            "addr": "142b4eea8",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "142b4eeb0",
            "instruction": "cmp qword ptr [rax+18h], 10h"
          },
          {
            "addr": "142b4eeb5",
            "instruction": "jb short loc_142B4EEBA",
            "refs": [
              {
                "addr": "0x142b4eeba",
                "name": "loc_142B4EEBA"
              }
            ]
          },
          {
            "addr": "142b4eeb7",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b4eeba",
            "instruction": "mov byte ptr [rax], 0",
            "label": "loc_142B4EEBA"
          },
          {
            "addr": "142b4eebd",
            "instruction": "mov rax, [r15+1F0h]"
          },
          {
            "addr": "142b4eec4",
            "instruction": "mov r12, [r15+248h]"
          },
          {
            "addr": "142b4eecb",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "142b4eecf",
            "instruction": "cmp qword ptr [rax+18h], 10h"
          },
          {
            "addr": "142b4eed4",
            "instruction": "jb loc_142B4EDE0",
            "refs": [
              {
                "addr": "0x142b4ede0",
                "name": "loc_142B4EDE0"
              }
            ]
          },
          {
            "addr": "142b4eeda",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b4eedd",
            "instruction": "jmp loc_142B4EDE0",
            "refs": [
              {
                "addr": "0x142b4ede0",
                "name": "loc_142B4EDE0"
              }
            ]
          },
          {
            "addr": "142b4eee2",
            "instruction": "mov rax, [rsp+78h+var_48]",
            "label": "loc_142B4EEE2"
          },
          {
            "addr": "142b4eee7",
            "instruction": "xor rax, rsp"
          },
          {
            "addr": "142b4eeea",
            "instruction": "mov rcx, cs:__security_cookie",
            "refs": [
              {
                "addr": "0x1538c5280",
                "name": "__security_cookie"
              }
            ]
          },
          {
            "addr": "142b4eef1",
            "instruction": "cmp rcx, rax"
          },
          {
            "addr": "142b4eef4",
            "instruction": "jnz short loc_142B4EF07",
            "refs": [
              {
                "addr": "0x142b4ef07",
                "name": "loc_142B4EF07"
              }
            ]
          },
          {
            "addr": "142b4eef6",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "142b4eefa",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b4eefb",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b4eefc",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b4eefd",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b4eefe",
            "instruction": "pop r12"
          },
          {
            "addr": "142b4ef00",
            "instruction": "pop r13"
          },
          {
            "addr": "142b4ef02",
            "instruction": "pop r14"
          },
          {
            "addr": "142b4ef04",
            "instruction": "pop r15"
          },
          {
            "addr": "142b4ef06",
            "instruction": "retn"
          },
          {
            "addr": "142b4ef07",
            "instruction": "mov rcx, [rsp+78h+var_48]",
            "label": "loc_142B4EF07"
          },
          {
            "addr": "142b4ef0c",
            "instruction": "xor rcx, rsp; StackCookie",
            "comments": [
              "StackCookie"
            ]
          },
          {
            "addr": "142b4ef0f",
            "instruction": "call __security_check_cookie",
            "refs": [
              {
                "addr": "0x1500c4870",
                "name": "__security_check_cookie"
              }
            ]
          },
          {
            "addr": "142b4ef14",
            "instruction": "call sub_1408D2AB0",
            "label": "loc_142B4EF14",
            "refs": [
              {
                "addr": "0x1408d2ab0",
                "name": "sub_1408D2AB0"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "var_50",
            "offset": "0x28",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0x30",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x78",
            "size": "0x8",
            "type": "_UNKNOWN *"
          }
        ],
        "return_type": "unsigned __int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "unsigned __int64"
          },
          {
            "name": "arg1",
            "type": "__int64 *"
          },
          {
            "name": "arg2",
            "type": "unsigned __int8 *"
          }
        ]
      },
      "instruction_count": 161,
      "total_instructions": 161,
      "cursor": {
        "done": true
      }
    },
    {
      "addr": "0x142B4E820",
      "asm": {
        "name": "sub_142B4E820",
        "start_ea": "0x142b4e820",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b4e820",
            "instruction": "push rbp",
            "label": "sub_142B4E820"
          },
          {
            "addr": "142b4e821",
            "instruction": "push r15"
          },
          {
            "addr": "142b4e823",
            "instruction": "push r14"
          },
          {
            "addr": "142b4e825",
            "instruction": "push r13"
          },
          {
            "addr": "142b4e827",
            "instruction": "push r12"
          },
          {
            "addr": "142b4e829",
            "instruction": "push rsi"
          },
          {
            "addr": "142b4e82a",
            "instruction": "push rdi"
          },
          {
            "addr": "142b4e82b",
            "instruction": "push rbx"
          },
          {
            "addr": "142b4e82c",
            "instruction": "sub rsp, 108h"
          },
          {
            "addr": "142b4e833",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "142b4e83b",
            "instruction": "mov [rbp+0C0h+var_40], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "142b4e846",
            "instruction": "mov r13d, r9d"
          },
          {
            "addr": "142b4e849",
            "instruction": "mov rsi, r8"
          },
          {
            "addr": "142b4e84c",
            "instruction": "mov rbx, rcx"
          },
          {
            "addr": "142b4e84f",
            "instruction": "lea rcx, [rbp+0C0h+Src]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b4e853",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b4e859",
            "instruction": "mov [rbp+0C0h+var_48], rdx"
          },
          {
            "addr": "142b4e85d",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b4e862",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142b4e869",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b4e86c",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b4e870",
            "instruction": "mov edx, 0B8h"
          },
          {
            "addr": "142b4e875",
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
            "addr": "142b4e87b",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "142b4e87e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4e881",
            "instruction": "jz loc_142B4EBD6",
            "refs": [
              {
                "addr": "0x142b4ebd6",
                "name": "loc_142B4EBD6"
              }
            ]
          },
          {
            "addr": "142b4e887",
            "instruction": "mov [rbp+0C0h+var_60], r14",
            "label": "loc_142B4E887"
          },
          {
            "addr": "142b4e88b",
            "instruction": "mov rdi, r14"
          },
          {
            "addr": "142b4e88e",
            "instruction": "add rdi, 0B8h"
          },
          {
            "addr": "142b4e895",
            "instruction": "mov [rbp+0C0h+var_50], rdi"
          },
          {
            "addr": "142b4e899",
            "instruction": "lea rdx, [rbp+0C0h+Src]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b4e89d",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b4e8a3",
            "instruction": "mov rcx, r14; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b4e8a6",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b4e8ab",
            "instruction": "mov [r14+0B0h], r13b"
          },
          {
            "addr": "142b4e8b2",
            "instruction": "mov [rbp+0C0h+var_58], rdi"
          },
          {
            "addr": "142b4e8b6",
            "instruction": "mov r14d, 1E0h"
          },
          {
            "addr": "142b4e8bc",
            "instruction": "lea r15, [rbp+0C0h+var_60]"
          },
          {
            "addr": "142b4e8c0",
            "instruction": "jmp short loc_142B4E8D4",
            "refs": [
              {
                "addr": "0x142b4e8d4",
                "name": "loc_142B4E8D4"
              }
            ]
          },
          {
            "addr": "142b4e8d0",
            "instruction": "add r14, 8",
            "label": "loc_142B4E8D0"
          },
          {
            "addr": "142b4e8d4",
            "instruction": "cmp r14, 200h",
            "label": "loc_142B4E8D4"
          },
          {
            "addr": "142b4e8db",
            "instruction": "jz short loc_142B4E906",
            "refs": [
              {
                "addr": "0x142b4e906",
                "name": "loc_142B4E906"
              }
            ]
          },
          {
            "addr": "142b4e8dd",
            "instruction": "mov rax, [rbx+r14]"
          },
          {
            "addr": "142b4e8e1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4e8e4",
            "instruction": "jz short loc_142B4E8D0",
            "refs": [
              {
                "addr": "0x142b4e8d0",
                "name": "loc_142B4E8D0"
              }
            ]
          },
          {
            "addr": "142b4e8e6",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "142b4e8e9",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142b4e8ec",
            "instruction": "mov rax, [rax+50h]"
          },
          {
            "addr": "142b4e8f0",
            "instruction": "mov rdx, r15",
            "label": "loc_142B4E8F0"
          },
          {
            "addr": "142b4e8f3",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4e8f6",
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
            "addr": "142b4e8fc",
            "instruction": "nop"
          },
          {
            "addr": "142b4e8fd",
            "instruction": "test eax, eax"
          },
          {
            "addr": "142b4e8ff",
            "instruction": "jz short loc_142B4E8D0",
            "refs": [
              {
                "addr": "0x142b4e8d0",
                "name": "loc_142B4E8D0"
              }
            ]
          },
          {
            "addr": "142b4e901",
            "instruction": "jmp loc_142B4EB8B",
            "refs": [
              {
                "addr": "0x142b4eb8b",
                "name": "loc_142B4EB8B"
              }
            ]
          },
          {
            "addr": "142b4e906",
            "instruction": "movzx r15d, byte ptr [rsi+10h]",
            "label": "loc_142B4E906"
          },
          {
            "addr": "142b4e90b",
            "instruction": "cmp r15, 3"
          },
          {
            "addr": "142b4e90f",
            "instruction": "ja short loc_142B4E959",
            "refs": [
              {
                "addr": "0x142b4e959",
                "name": "loc_142B4E959"
              }
            ]
          },
          {
            "addr": "142b4e911",
            "instruction": "mov rax, [rbx+r15*8+1E0h]"
          },
          {
            "addr": "142b4e919",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4e91c",
            "instruction": "jz short loc_142B4E959",
            "refs": [
              {
                "addr": "0x142b4e959",
                "name": "loc_142B4E959"
              }
            ]
          },
          {
            "addr": "142b4e91e",
            "instruction": "mov r14, [rax]"
          },
          {
            "addr": "142b4e921",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "142b4e924",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b4e928",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "142b4e92b",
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
            "addr": "142b4e931",
            "instruction": "nop"
          },
          {
            "addr": "142b4e932",
            "instruction": "mov rcx, [r14]"
          },
          {
            "addr": "142b4e935",
            "instruction": "mov r10, [rcx+28h]"
          },
          {
            "addr": "142b4e939",
            "instruction": "mov r11, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "142b4e940",
            "instruction": "mov byte ptr [rsp+140h+Reserved], r13b"
          },
          {
            "addr": "142b4e945",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142b4e948",
            "instruction": "mov rdx, [rbp+0C0h+var_48]"
          },
          {
            "addr": "142b4e94c",
            "instruction": "mov r8d, eax"
          },
          {
            "addr": "142b4e94f",
            "instruction": "mov r9d, r15d"
          },
          {
            "addr": "142b4e952",
            "instruction": "mov rax, r10"
          },
          {
            "addr": "142b4e955",
            "instruction": "call r11 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "142b4e958",
            "instruction": "nop"
          },
          {
            "addr": "142b4e959",
            "instruction": "mov rax, [rbx+1D8h]",
            "label": "loc_142B4E959"
          },
          {
            "addr": "142b4e960",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "142b4e968",
            "instruction": "cmp qword ptr [rax+18h], 10h"
          },
          {
            "addr": "142b4e96d",
            "instruction": "jb short loc_142B4E972",
            "refs": [
              {
                "addr": "0x142b4e972",
                "name": "loc_142B4E972"
              }
            ]
          },
          {
            "addr": "142b4e96f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "142b4e972",
            "instruction": "mov byte ptr [rax], 0",
            "label": "loc_142B4E972"
          },
          {
            "addr": "142b4e975",
            "instruction": "mov rcx, [rbx+1D8h]"
          },
          {
            "addr": "142b4e97c",
            "instruction": "mov rax, [rcx+10h]"
          },
          {
            "addr": "142b4e980",
            "instruction": "cmp qword ptr [rcx+18h], 10h"
          },
          {
            "addr": "142b4e985",
            "instruction": "jb short loc_142B4E98A",
            "refs": [
              {
                "addr": "0x142b4e98a",
                "name": "loc_142B4E98A"
              }
            ]
          },
          {
            "addr": "142b4e987",
            "instruction": "mov rcx, [rcx]"
          },
          {
            "addr": "142b4e98a",
            "instruction": "mov r14, [rbx+238h]",
            "label": "loc_142B4E98A"
          },
          {
            "addr": "142b4e991",
            "instruction": "mov [rbx+1B8h], rcx"
          },
          {
            "addr": "142b4e998",
            "instruction": "mov [rbx+1C0h], rax"
          },
          {
            "addr": "142b4e99f",
            "instruction": "mov qword ptr [rbx+1C8h], 0"
          },
          {
            "addr": "142b4e9aa",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "142b4e9ad",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b4e9b1",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "142b4e9b4",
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
            "addr": "142b4e9ba",
            "instruction": "nop"
          },
          {
            "addr": "142b4e9bb",
            "instruction": "mov rcx, [r14]"
          },
          {
            "addr": "142b4e9be",
            "instruction": "mov r9, [rcx+8]"
          },
          {
            "addr": "142b4e9c2",
            "instruction": "lea rdx, [rbp+0C0h+var_68]"
          },
          {
            "addr": "142b4e9c6",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142b4e9c9",
            "instruction": "mov r8d, eax"
          },
          {
            "addr": "142b4e9cc",
            "instruction": "mov rax, r9"
          },
          {
            "addr": "142b4e9cf",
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
            "addr": "142b4e9d5",
            "instruction": "nop"
          },
          {
            "addr": "142b4e9d6",
            "instruction": "mov r15, [rbx+230h]"
          },
          {
            "addr": "142b4e9dd",
            "instruction": "mov r12, [rbp+0C0h+var_68]"
          },
          {
            "addr": "142b4e9e1",
            "instruction": "movzx r14d, byte ptr [rsi+10h]"
          },
          {
            "addr": "142b4e9e6",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "142b4e9e9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "142b4e9ed",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "142b4e9f0",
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
            "addr": "142b4e9f6",
            "instruction": "nop"
          },
          {
            "addr": "142b4e9f7",
            "instruction": "mov ecx, r13d"
          },
          {
            "addr": "142b4e9fa",
            "instruction": "lea r13, [rbx+190h]"
          },
          {
            "addr": "142b4ea01",
            "instruction": "movzx ecx, cl"
          },
          {
            "addr": "142b4ea04",
            "instruction": "shl ecx, 0Ah"
          },
          {
            "addr": "142b4ea07",
            "instruction": "shl r14d, 0Ch"
          },
          {
            "addr": "142b4ea0b",
            "instruction": "or r14d, ecx"
          },
          {
            "addr": "142b4ea0e",
            "instruction": "or r14d, eax"
          },
          {
            "addr": "142b4ea11",
            "instruction": "mov rax, [r13+0]"
          },
          {
            "addr": "142b4ea15",
            "instruction": "mov rax, [rax+60h]"
          },
          {
            "addr": "142b4ea19",
            "instruction": "lea r8, aHeaderData; \"Header Data\"",
            "refs": [
              {
                "addr": "0x15091f575",
                "name": "aHeaderData",
                "string": "Header Data"
              }
            ]
          },
          {
            "addr": "142b4ea20",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "142b4ea23",
            "instruction": "mov edx, r14d"
          },
          {
            "addr": "142b4ea26",
            "instruction": "xor r9d, r9d"
          },
          {
            "addr": "142b4ea29",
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
            "addr": "142b4ea2f",
            "instruction": "nop"
          },
          {
            "addr": "142b4ea30",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "142b4ea33",
            "instruction": "mov rax, [rax+28h]"
          },
          {
            "addr": "142b4ea37",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "142b4ea3a",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "142b4ea3d",
            "instruction": "mov r8, r15"
          },
          {
            "addr": "142b4ea40",
            "instruction": "mov r9, r12"
          },
          {
            "addr": "142b4ea43",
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
            "addr": "142b4ea49",
            "instruction": "nop"
          },
          {
            "addr": "142b4ea4a",
            "instruction": "mov r15, [rbx+0C0h]"
          },
          {
            "addr": "142b4ea51",
            "instruction": "mov r12, [rbx+0C8h]"
          },
          {
            "addr": "142b4ea58",
            "instruction": "sub r12, r15"
          },
          {
            "addr": "142b4ea5b",
            "instruction": "jz loc_142B4EB74",
            "refs": [
              {
                "addr": "0x142b4eb74",
                "name": "loc_142B4EB74"
              }
            ]
          },
          {
            "addr": "142b4ea61",
            "instruction": "mov rax, [rbp+0C0h+var_48]"
          },
          {
            "addr": "142b4ea65",
            "instruction": "mov r13d, [rax+0A8h]"
          },
          {
            "addr": "142b4ea6c",
            "instruction": "sar r12, 3"
          },
          {
            "addr": "142b4ea70",
            "instruction": "xor edi, edi"
          },
          {
            "addr": "142b4ea72",
            "instruction": "jmp short loc_142B4EA8C",
            "refs": [
              {
                "addr": "0x142b4ea8c",
                "name": "loc_142B4EA8C"
              }
            ]
          },
          {
            "addr": "142b4ea80",
            "instruction": "inc rdi",
            "label": "loc_142B4EA80"
          },
          {
            "addr": "142b4ea83",
            "instruction": "cmp r12, rdi"
          },
          {
            "addr": "142b4ea86",
            "instruction": "jz loc_142B4EB74",
            "refs": [
              {
                "addr": "0x142b4eb74",
                "name": "loc_142B4EB74"
              }
            ]
          },
          {
            "addr": "142b4ea8c",
            "instruction": "mov r14, [r15+rdi*8]",
            "label": "loc_142B4EA8C"
          },
          {
            "addr": "142b4ea90",
            "instruction": "cmp [r14+0A8h], r13d"
          },
          {
            "addr": "142b4ea97",
            "instruction": "jnz short loc_142B4EA80",
            "refs": [
              {
                "addr": "0x142b4ea80",
                "name": "loc_142B4EA80"
              }
            ]
          },
          {
            "addr": "142b4ea99",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142b4ea9c",
            "instruction": "mov rdx, [rbp+0C0h+var_48]"
          },
          {
            "addr": "142b4eaa0",
            "instruction": "call sub_142B644A0",
            "refs": [
              {
                "addr": "0x142b644a0",
                "name": "sub_142B644A0"
              }
            ]
          },
          {
            "addr": "142b4eaa5",
            "instruction": "test al, al"
          },
          {
            "addr": "142b4eaa7",
            "instruction": "jz short loc_142B4EA80",
            "refs": [
              {
                "addr": "0x142b4ea80",
                "name": "loc_142B4EA80"
              }
            ]
          },
          {
            "addr": "142b4eaa9",
            "instruction": "call _Query_perf_frequency",
            "refs": [
              {
                "addr": "0x1500ca9b0",
                "name": "_Query_perf_frequency"
              }
            ]
          },
          {
            "addr": "142b4eaae",
            "instruction": "mov r15, rax"
          },
          {
            "addr": "142b4eab1",
            "instruction": "call _Query_perf_counter",
            "refs": [
              {
                "addr": "0x1500ca9c0",
                "name": "_Query_perf_counter"
              }
            ]
          },
          {
            "addr": "142b4eab6",
            "instruction": "cmp r15, 16E3600h"
          },
          {
            "addr": "142b4eabd",
            "instruction": "jz short loc_142B4EAD1",
            "refs": [
              {
                "addr": "0x142b4ead1",
                "name": "loc_142B4EAD1"
              }
            ]
          },
          {
            "addr": "142b4eabf",
            "instruction": "cmp r15, 989680h"
          },
          {
            "addr": "142b4eac6",
            "instruction": "jnz short loc_142B4EB2C",
            "refs": [
              {
                "addr": "0x142b4eb2c",
                "name": "loc_142B4EB2C"
              }
            ]
          },
          {
            "addr": "142b4eac8",
            "instruction": "imul rax, 64h ; 'd'"
          },
          {
            "addr": "142b4eacc",
            "instruction": "jmp loc_142B4EB6D",
            "refs": [
              {
                "addr": "0x142b4eb6d",
                "name": "loc_142B4EB6D"
              }
            ]
          },
          {
            "addr": "142b4ead1",
            "instruction": "mov r9, 0B2F4FC0794908CF3h",
            "label": "loc_142B4EAD1"
          },
          {
            "addr": "142b4eadb",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142b4eade",
            "instruction": "imul r9"
          },
          {
            "addr": "142b4eae1",
            "instruction": "mov r8, rdx"
          },
          {
            "addr": "142b4eae4",
            "instruction": "add r8, rcx"
          },
          {
            "addr": "142b4eae7",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "142b4eaea",
            "instruction": "shr rax, 3Fh"
          },
          {
            "addr": "142b4eaee",
            "instruction": "sar r8, 18h"
          },
          {
            "addr": "142b4eaf2",
            "instruction": "add r8, rax"
          },
          {
            "addr": "142b4eaf5",
            "instruction": "imul rax, r8, 16E3600h"
          },
          {
            "addr": "142b4eafc",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142b4eaff",
            "instruction": "imul rcx, 3B9ACA00h"
          },
          {
            "addr": "142b4eb06",
            "instruction": "mov rax, rcx"
          },
          {
            "addr": "142b4eb09",
            "instruction": "imul r9"
          },
          {
            "addr": "142b4eb0c",
            "instruction": "mov rax, rdx"
          },
          {
            "addr": "142b4eb0f",
            "instruction": "imul rdx, r8, 3B9ACA00h"
          },
          {
            "addr": "142b4eb16",
            "instruction": "add rax, rcx"
          },
          {
            "addr": "142b4eb19",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142b4eb1c",
            "instruction": "shr rcx, 3Fh"
          },
          {
            "addr": "142b4eb20",
            "instruction": "sar rax, 18h"
          },
          {
            "addr": "142b4eb24",
            "instruction": "add rax, rcx"
          },
          {
            "addr": "142b4eb27",
            "instruction": "add rax, rdx"
          },
          {
            "addr": "142b4eb2a",
            "instruction": "jmp short loc_142B4EB6D",
            "refs": [
              {
                "addr": "0x142b4eb6d",
                "name": "loc_142B4EB6D"
              }
            ]
          },
          {
            "addr": "142b4eb2c",
            "instruction": "mov rcx, rax",
            "label": "loc_142B4EB2C"
          },
          {
            "addr": "142b4eb2f",
            "instruction": "or rcx, r15"
          },
          {
            "addr": "142b4eb32",
            "instruction": "shr rcx, 20h"
          },
          {
            "addr": "142b4eb36",
            "instruction": "jz short loc_142B4EB3F",
            "refs": [
              {
                "addr": "0x142b4eb3f",
                "name": "loc_142B4EB3F"
              }
            ]
          },
          {
            "addr": "142b4eb38",
            "instruction": "cqo"
          },
          {
            "addr": "142b4eb3a",
            "instruction": "idiv r15"
          },
          {
            "addr": "142b4eb3d",
            "instruction": "jmp short loc_142B4EB44",
            "refs": [
              {
                "addr": "0x142b4eb44",
                "name": "loc_142B4EB44"
              }
            ]
          },
          {
            "addr": "142b4eb3f",
            "instruction": "xor edx, edx",
            "label": "loc_142B4EB3F"
          },
          {
            "addr": "142b4eb41",
            "instruction": "div r15d"
          },
          {
            "addr": "142b4eb44",
            "instruction": "imul rcx, rax, 3B9ACA00h",
            "label": "loc_142B4EB44"
          },
          {
            "addr": "142b4eb4b",
            "instruction": "imul rax, rdx, 3B9ACA00h"
          },
          {
            "addr": "142b4eb52",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "142b4eb55",
            "instruction": "or rdx, r15"
          },
          {
            "addr": "142b4eb58",
            "instruction": "shr rdx, 20h"
          },
          {
            "addr": "142b4eb5c",
            "instruction": "jz short loc_142B4EB65",
            "refs": [
              {
                "addr": "0x142b4eb65",
                "name": "loc_142B4EB65"
              }
            ]
          },
          {
            "addr": "142b4eb5e",
            "instruction": "cqo"
          },
          {
            "addr": "142b4eb60",
            "instruction": "idiv r15"
          },
          {
            "addr": "142b4eb63",
            "instruction": "jmp short loc_142B4EB6A",
            "refs": [
              {
                "addr": "0x142b4eb6a",
                "name": "loc_142B4EB6A"
              }
            ]
          },
          {
            "addr": "142b4eb65",
            "instruction": "xor edx, edx",
            "label": "loc_142B4EB65"
          },
          {
            "addr": "142b4eb67",
            "instruction": "div r15d"
          },
          {
            "addr": "142b4eb6a",
            "instruction": "add rax, rcx",
            "label": "loc_142B4EB6A"
          },
          {
            "addr": "142b4eb6d",
            "instruction": "mov [r14+128h], rax",
            "label": "loc_142B4EB6D"
          },
          {
            "addr": "142b4eb74",
            "instruction": "mov r9, [rbx+1D8h]",
            "label": "loc_142B4EB74"
          },
          {
            "addr": "142b4eb7b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "142b4eb7e",
            "instruction": "mov rdx, [rbp+0C0h+var_48]"
          },
          {
            "addr": "142b4eb82",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4eb85",
            "instruction": "call sub_142B713F0",
            "refs": [
              {
                "addr": "0x142b713f0",
                "name": "sub_142B713F0"
              }
            ]
          },
          {
            "addr": "142b4eb8a",
            "instruction": "nop"
          },
          {
            "addr": "142b4eb8b",
            "instruction": "mov rcx, [rbp+0C0h+var_60]",
            "label": "loc_142B4EB8B"
          },
          {
            "addr": "142b4eb8f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142b4eb92",
            "instruction": "jz short loc_142B4EBC2",
            "refs": [
              {
                "addr": "0x142b4ebc2",
                "name": "loc_142B4EBC2"
              }
            ]
          },
          {
            "addr": "142b4eb94",
            "instruction": "mov rdx, [rbp+0C0h+var_50]"
          },
          {
            "addr": "142b4eb98",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "142b4eb9b",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142b4eba2",
            "instruction": "jb short loc_142B4EBBC",
            "refs": [
              {
                "addr": "0x142b4ebbc",
                "name": "loc_142B4EBBC"
              }
            ]
          },
          {
            "addr": "142b4eba4",
            "instruction": "mov rax, [rcx-8]"
          },
          {
            "addr": "142b4eba8",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142b4ebac",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142b4ebaf",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142b4ebb3",
            "instruction": "jnb short loc_142B4EBE5",
            "refs": [
              {
                "addr": "0x142b4ebe5",
                "name": "loc_142B4EBE5"
              }
            ]
          },
          {
            "addr": "142b4ebb5",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "142b4ebb9",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142b4ebbc",
            "instruction": "call sub_1500BAE10",
            "label": "loc_142B4EBBC",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142b4ebc1",
            "instruction": "nop"
          },
          {
            "addr": "142b4ebc2",
            "instruction": "add rsp, 108h",
            "label": "loc_142B4EBC2"
          },
          {
            "addr": "142b4ebc9",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b4ebca",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b4ebcb",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b4ebcc",
            "instruction": "pop r12"
          },
          {
            "addr": "142b4ebce",
            "instruction": "pop r13"
          },
          {
            "addr": "142b4ebd0",
            "instruction": "pop r14"
          },
          {
            "addr": "142b4ebd2",
            "instruction": "pop r15"
          },
          {
            "addr": "142b4ebd4",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b4ebd5",
            "instruction": "retn"
          },
          {
            "addr": "142b4ebd6",
            "instruction": "mov ecx, 0B8h",
            "label": "loc_142B4EBD6"
          },
          {
            "addr": "142b4ebdb",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "142b4ebe0",
            "instruction": "jmp loc_142B4E887",
            "refs": [
              {
                "addr": "0x142b4e887",
                "name": "loc_142B4E887"
              }
            ]
          },
          {
            "addr": "142b4ebe5",
            "instruction": "mov [rsp+140h+Reserved], 0; Reserved",
            "label": "loc_142B4EBE5",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "142b4ebee",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "142b4ebf0",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "142b4ebf2",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "142b4ebf5",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "142b4ebf8",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "142b4ec00",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142B4EC00"
          },
          {
            "addr": "142b4ec05",
            "instruction": "push rbp"
          },
          {
            "addr": "142b4ec06",
            "instruction": "push r15"
          },
          {
            "addr": "142b4ec08",
            "instruction": "push r14"
          },
          {
            "addr": "142b4ec0a",
            "instruction": "push r13"
          },
          {
            "addr": "142b4ec0c",
            "instruction": "push r12"
          },
          {
            "addr": "142b4ec0e",
            "instruction": "push rsi"
          },
          {
            "addr": "142b4ec0f",
            "instruction": "push rdi"
          },
          {
            "addr": "142b4ec10",
            "instruction": "push rbx"
          },
          {
            "addr": "142b4ec11",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142b4ec15",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142b4ec1c",
            "instruction": "lea rcx, [rbp+0C0h+var_60]"
          },
          {
            "addr": "142b4ec20",
            "instruction": "call sub_140079400",
            "refs": [
              {
                "addr": "0x140079400",
                "name": "sub_140079400"
              }
            ]
          },
          {
            "addr": "142b4ec25",
            "instruction": "nop"
          },
          {
            "addr": "142b4ec26",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "142b4ec2a",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b4ec2b",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b4ec2c",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b4ec2d",
            "instruction": "pop r12"
          },
          {
            "addr": "142b4ec2f",
            "instruction": "pop r13"
          },
          {
            "addr": "142b4ec31",
            "instruction": "pop r14"
          },
          {
            "addr": "142b4ec33",
            "instruction": "pop r15"
          },
          {
            "addr": "142b4ec35",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b4ec36",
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
            "name": "Src",
            "offset": "0x28",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0x100",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x148",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x158",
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
            "type": "_DWORD *"
          },
          {
            "name": "arg2",
            "type": "unsigned __int8 *"
          },
          {
            "name": "arg3",
            "type": "unsigned __int8"
          }
        ]
      },
      "instruction_count": 276,
      "total_instructions": 276,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
