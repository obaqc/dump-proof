# Nearby network method candidates

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "functions": [
    {
      "addr": "0x142B6FA00",
      "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_142B6FA00(__int64 a1, __int64 a2)\n{\n  __int64 v4; // rcx\n  __int64 v5; // rdx\n  __int64 v6; // r8\n  _QWORD *v7; // rcx\n  __int64 v8; // rax\n  volatile signed __int32 *v9; // rdi\n  _BYTE *v10; // rax\n  _QWORD *v11; // rbx\n  __int64 result; // rax\n  volatile signed __int32 *v13; // rsi\n  volatile signed __int32 *v14; // rsi\n  _BYTE v15[16]; // [rsp+40h] [rbp-30h] BYREF\n  __int128 v16; // [rsp+50h] [rbp-20h]\n  _QWORD *v17; // [rsp+60h] [rbp-10h]\n  unsigned __int64 v18; // [rsp+68h] [rbp-8h]\n  __int64 v19; // [rsp+70h] [rbp+0h]\n\n  v19 = -2; /*0x142b6fa11*/\n  sub_140001000(v15, 0); /*0x142b6fa2e*/\n  v16 = 0; /*0x142b6fa36*/\n  v17 = nullptr; /*0x142b6fa3a*/\n  v18 = 15; /*0x142b6fa42*/\n  _guard_dispatch_icall_fptr(); /*0x142b6fa77*/\n  if ( v18 >= 0x10 ) /*0x142b6fa83*/\n  {\n    v4 = v16; /*0x142b6fa85*/\n    if ( v18 + 1 >= 0x1000 ) /*0x142b6fa94*/\n    {\n      if ( (unsigned __int64)(v16 - 8 - *(_QWORD *)(v16 - 8)) >= 0x20 ) /*0x142b6faa5*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142b6fc15*/\n      v4 = *(_QWORD *)(v16 - 8); /*0x142b6fab2*/\n    }\n    sub_1500BAE10(v4); /*0x142b6fab5*/\n  }\n  sub_1400010E0(v15); /*0x142b6fabe*/\n  v7 = *(_QWORD **)(a1 + 256); /*0x142b6fac3*/\n  if ( !v7 ) /*0x142b6facd*/\n    goto LABEL_25; /*0x142b6facd*/\n  v16 = 0; /*0x142b6fad6*/\n  v17 = nullptr; /*0x142b6fada*/\n  v8 = v7[14]; /*0x142b6fae2*/\n  if ( v8 ) /*0x142b6fae9*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v8 + 8)); /*0x142b6faeb*/\n    v9 = *((volatile signed __int32 **)&v16 + 1); /*0x142b6faef*/\n    v10 = (_BYTE *)v7[13]; /*0x142b6faf7*/\n    v16 = *(_OWORD *)(v7 + 13); /*0x142b6fafb*/\n    if ( v9 ) /*0x142b6fb02*/\n    {\n      if ( !_InterlockedDecrement(v9 + 2) ) /*0x142b6fb04*/\n      {\n        v11 = v7; /*0x142b6fb10*/\n        (**(void (__fastcall ***)(volatile signed __int32 *))v9)(v9); /*0x142b6fb16*/\n        v7 = v11; /*0x142b6fb1c*/\n        if ( !_InterlockedDecrement(v9 + 3) ) /*0x142b6fb1f*/\n        {\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v9 + 8LL))(v9); /*0x142b6fb2f*/\n          v7 = v11; /*0x142b6fb35*/\n        }\n      }\n      v10 = (_BYTE *)v16; /*0x142b6fb38*/\n    }\n  }\n  else\n  {\n    v10 = (_BYTE *)v7[13]; /*0x142b6fb3e*/\n    v16 = (unsigned __int64)v10; /*0x142b6fb42*/\n  }\n  if ( !v10 || (v17 = v7, !*v10) ) /*0x142b6fb5b*/\nLABEL_25:\n    sub_1408ADBD0(v7, v5, v6); /*0x142b6fbfd*/\n  result = (*(__int64 (__fastcall **)(_QWORD *, __int64))(*v7 + 128LL))(v7, a2); /*0x142b6fb71*/\n  v13 = *((volatile signed __int32 **)&v16 + 1); /*0x142b6fb7b*/\n  v16 = 0; /*0x142b6fb7f*/\n  if ( v13 ) /*0x142b6fb86*/\n  {\n    if ( !_InterlockedDecrement(v13 + 2) ) /*0x142b6fb88*/\n    {\n      result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v13)(v13); /*0x142b6fb97*/\n      if ( !_InterlockedDecrement(v13 + 3) ) /*0x142b6fb9d*/\n        result = (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v13 + 8LL))(v13); /*0x142b6fbad*/\n    }\n    v14 = *((volatile signed __int32 **)&v16 + 1); /*0x142b6fbb3*/\n    v17 = nullptr; /*0x142b6fbb7*/\n    if ( *((_QWORD *)&v16 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v16 + 1) + 8LL)) ) /*0x142b6fbc4*/\n    {\n      result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v14)(v14); /*0x142b6fbd3*/\n      if ( !_InterlockedDecrement(v14 + 3) ) /*0x142b6fbd9*/\n        return (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v14 + 8LL))(v14); /*0x142b6fbe9*/\n    }\n  }\n  return result; /*0x142b6fbf0*/\n}",
      "refs": [
        {
          "addr": "0x140001000",
          "name": "sub_140001000"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x150cce8d0",
          "name": "_invoke_watson"
        },
        {
          "addr": "0x1500bae10",
          "name": "sub_1500BAE10"
        },
        {
          "addr": "0x1400010e0",
          "name": "sub_1400010E0"
        },
        {
          "addr": "0x1408adbd0",
          "name": "sub_1408ADBD0"
        }
      ]
    },
    {
      "addr": "0x142B6FC90",
      "code": "void __fastcall sub_142B6FC90(__int64 a1, __int64 a2, int a3)\n{\n  __int64 v3; // r14\n  __int64 v4; // r15\n  int v7; // ebp\n  __int64 v8; // r15\n  __int64 v9; // r12\n  __int64 v10; // rsi\n  __int64 perf_frequency; // rdi\n  __int64 perf_counter; // rax\n  __int64 v13; // rax\n  __int64 v14; // rax\n  __int64 v15; // rdx\n  __int64 v16; // rt2\n  __int64 v17; // rcx\n  __int64 v18; // rax\n  __int64 v19; // rax\n\n  v3 = *(_QWORD *)(a1 + 192); /*0x142b6fc9e*/\n  v4 = *(_QWORD *)(a1 + 200) - v3; /*0x142b6fcac*/\n  if ( v4 ) /*0x142b6fcaf*/\n  {\n    v7 = *(_DWORD *)(a2 + 168); /*0x142b6fcbb*/\n    v8 = v4 >> 3; /*0x142b6fcc1*/\n    v9 = 0; /*0x142b6fcc5*/\n    while ( 1 ) /*0x142b6fcdc*/\n    {\n      v10 = *(_QWORD *)(v3 + 8 * v9); /*0x142b6fcdc*/\n      if ( *(_DWORD *)(v10 + 168) == v7 ) /*0x142b6fce6*/\n      {\n        if ( (unsigned __int8)sub_142B644A0(*(_QWORD *)(v3 + 8 * v9), a2) ) /*0x142b6fcee*/\n          break; /*0x142b6fcee*/\n      }\n      if ( v8 == ++v9 ) /*0x142b6fcd6*/\n        return; /*0x142b6fcd6*/\n    }\n    *(_BYTE *)(v10 + 409) = 1; /*0x142b6fcf7*/\n    *(_DWORD *)(v10 + 412) = a3; /*0x142b6fcfe*/\n    perf_frequency = Query_perf_frequency(); /*0x142b6fd09*/\n    perf_counter = Query_perf_counter(); /*0x142b6fd0c*/\n    if ( perf_frequency == 24000000 ) /*0x142b6fd18*/\n    {\n      v13 = 1000000000 * (perf_counter / 24000000) + 1000000000 * (perf_counter % 24000000) / 24000000; /*0x142b6fd82*/\n    }\n    else if ( perf_frequency == 10000000 ) /*0x142b6fd21*/\n    {\n      v13 = 100 * perf_counter; /*0x142b6fd23*/\n    }\n    else\n    {\n      if ( (perf_frequency | (unsigned __int64)perf_counter) >> 32 ) /*0x142b6fd8d*/\n      {\n        v16 = perf_counter % perf_frequency; /*0x142b6fd95*/\n        v14 = perf_counter / perf_frequency; /*0x142b6fd95*/\n        v15 = v16; /*0x142b6fd95*/\n      }\n      else\n      {\n        v15 = (unsigned int)perf_counter % (unsigned int)perf_frequency; /*0x142b6fd9c*/\n        v14 = (unsigned int)perf_counter / (unsigned int)perf_frequency; /*0x142b6fd9c*/\n      }\n      v17 = 1000000000 * v14; /*0x142b6fd9e*/\n      v18 = 1000000000 * v15; /*0x142b6fda5*/\n      if ( (perf_frequency | (unsigned __int64)(1000000000 * v15)) >> 32 ) /*0x142b6fdb2*/\n        v19 = v18 / perf_frequency; /*0x142b6fdba*/\n      else\n        v19 = (unsigned int)v18 / (unsigned int)perf_frequency; /*0x142b6fdc1*/\n      v13 = v17 + v19; /*0x142b6fdc3*/\n    }\n    *(_QWORD *)(v10 + 304) = v13; /*0x142b6fdc6*/\n  }\n}",
      "refs": [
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
        }
      ]
    }
  ]
}
```
