# Provider sender state and downstream handoff navigation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; retain register-level caveats.

```json
{
  "data": [
    {
      "addr": "0x142B4E790",
      "code": "__int64 __fastcall sub_142B4E790(__int64 a1)\n{\n  if ( *(_BYTE *)(a1 + 40) && *(_BYTE *)(a1 + 40) != 1 ) /*0x142b4e79f*/\n    sub_1408D2AB0(a1); /*0x142b4e7d7*/\n  return _guard_dispatch_icall_fptr(); /*0x142b4e7b8*/\n}",
      "refs": [
        {
          "addr": "0x1408d2ab0",
          "name": "sub_1408D2AB0"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        }
      ]
    },
    {
      "addr": "0x142B4E7E0",
      "code": "__int64 __fastcall sub_142B4E7E0(__int64 a1, _DWORD *a2, unsigned __int8 *a3, unsigned __int8 a4)\n{\n  if ( *(_BYTE *)(a1 + 40) != 1 ) /*0x142b4e7e8*/\n  {\n    *(_DWORD *)qword_1539C1348 = -559038242; /*0x142b4e7f1*/\n    if ( *(_BYTE *)(a1 + 40) != 1 ) /*0x142b4e7fb*/\n      sub_1408D2AB0(a1); /*0x142b4e80e*/\n  }\n  return sub_142B4E820((_QWORD *)(*(_QWORD *)(a1 + 32) + 24LL), a2, a3, a4); /*0x142b4e805*/\n}",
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
          "addr": "0x142b4e820",
          "name": "sub_142B4E820"
        }
      ]
    },
    {
      "addr": "0x142B4EC40",
      "code": "__int64 __fastcall sub_142B4EC40(__int64 a1, __int64 a2, unsigned __int8 *a3)\n{\n  __int64 result; // rax\n\n  if ( a2 ) /*0x142b4ec47*/\n  {\n    if ( *(_BYTE *)(a1 + 40) != 1 ) /*0x142b4ec4d*/\n    {\n      *(_DWORD *)qword_1539C1348 = -559038242; /*0x142b4ec56*/\n      if ( *(_BYTE *)(a1 + 40) != 1 ) /*0x142b4ec60*/\n        sub_1408D2AB0(a1); /*0x142b4ec80*/\n    }\n    return sub_142B4E820((_QWORD *)(*(_QWORD *)(a1 + 32) + 24LL), (_DWORD *)a2, a3, *(_BYTE *)(a2 + 176)); /*0x142b4ec76*/\n  }\n  return result; /*0x142b4ec72*/\n}",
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
          "addr": "0x142b4e820",
          "name": "sub_142B4E820"
        }
      ]
    },
    {
      "addr": "0x142B4F3A0",
      "code": "__int64 *__fastcall sub_142B4F3A0(_QWORD *a1, __int64 a2, int a3, __int64 a4)\n{\n  __int64 *result; // rax\n  __int64 v5; // r10\n  _QWORD *v6; // r13\n  __int64 v7; // r15\n  __int64 v8; // r12\n  _BYTE *v9; // rsi\n  _BYTE *v10; // rdi\n  __int64 v11; // r10\n  int v12; // eax\n  _QWORD *v13; // r14\n  __int64 v14; // r11\n  __int64 v15; // rbx\n  __int64 v16; // r11\n  _QWORD *v17; // r10\n  unsigned __int64 v18; // rbx\n  __int64 v19; // r14\n  __int64 v20; // rbx\n  int v21; // r11d\n  __int64 v22; // rbx\n  __int64 v23; // rbx\n  _QWORD *v24; // r13\n  __int64 v25; // r14\n  __int64 v26; // rbp\n  int v27; // edi\n  char v28; // al\n  int v29; // ebp\n  __int64 v30; // r14\n  _QWORD *v31; // rdi\n  __int64 v32; // rdx\n  _QWORD *v33; // rbx\n  void *v34; // rcx\n  _QWORD *v35; // [rsp+20h] [rbp-108h]\n  __int64 v36; // [rsp+28h] [rbp-100h]\n  _BYTE Src[248]; // [rsp+30h] [rbp-F8h] BYREF\n\n  result = (__int64 *)a1[9]; /*0x142b4f3b3*/\n  if ( result ) /*0x142b4f3ba*/\n  {\n    v5 = a1[10]; /*0x142b4f3c0*/\n    if ( v5 != a1[11] ) /*0x142b4f3c8*/\n      a1[11] = v5; /*0x142b4f3ca*/\n    v6 = a1 + 10; /*0x142b4f3ce*/\n    v7 = *result; /*0x142b4f3d2*/\n    v8 = result[1]; /*0x142b4f3d5*/\n    if ( *result != v8 ) /*0x142b4f3dc*/\n    {\n      v9 = Src; /*0x142b4f3e2*/\n      do /*0x142b4f417*/\n      {\n        v11 = *(_QWORD *)(v7 + 8); /*0x142b4f41d*/\n        v12 = *(_DWORD *)(v7 + 16); /*0x142b4f421*/\n        v13 = (_QWORD *)(*(_QWORD *)(v11 + 72) /*0x142b4f43e*/\n                       + 8LL * ((((*(_DWORD *)(v11 + 80) - (unsigned int)*(_QWORD *)(v11 + 72)) >> 3) - 1) & 0xB845379));\n        v14 = *(_QWORD *)(v11 + 104); /*0x142b4f442*/\n        while ( *v13 != -1 ) /*0x142b4f457*/\n        {\n          v15 = 32LL * *v13; /*0x142b4f459*/\n          v13 = (_QWORD *)(v14 + v15); /*0x142b4f45d*/\n          if ( *(_DWORD *)(v14 + v15 + 8) == 193221497 ) /*0x142b4f46a*/\n          {\n            v16 = v15 + v14; /*0x142b4f46c*/\n            if ( *(_QWORD *)(v11 + 112) != v16 ) /*0x142b4f473*/\n            {\n              v17 = *(_QWORD **)(v16 + 16); /*0x142b4f475*/\n              if ( v17 ) /*0x142b4f47c*/\n              {\n                v18 = (v12 & 0x3FFFFu) >> 11; /*0x142b4f48b*/\n                v19 = v17[1]; /*0x142b4f48e*/\n                if ( v18 < (v17[2] - v19) >> 3 ) /*0x142b4f4a0*/\n                {\n                  v20 = *(_QWORD *)(v19 + 8 * v18); /*0x142b4f4a6*/\n                  if ( v20 ) /*0x142b4f4ad*/\n                  {\n                    v21 = *(_DWORD *)(v20 + 4LL * (v12 & 0x7FF)); /*0x142b4f4bf*/\n                    if ( (v21 ^ v12 & 0xFFFC0000) <= 0x3FFFE ) /*0x142b4f4cb*/\n                    {\n                      v22 = *(_QWORD *)(v17[10] + ((v21 & 0x3FF80u) >> 4)); /*0x142b4f4e0*/\n                      if ( v22 ) /*0x142b4f4e7*/\n                      {\n                        v23 = 592LL * (v21 & 0x7F) + v22; /*0x142b4f4f8*/\n                        if ( *(_DWORD *)(v23 + 168) != *(_DWORD *)(a2 + 168) ) /*0x142b4f507*/\n                          goto LABEL_21; /*0x142b4f507*/\n                        v35 = v6; /*0x142b4f509*/\n                        v24 = a1; /*0x142b4f50e*/\n                        v25 = a2; /*0x142b4f514*/\n                        v26 = a4; /*0x142b4f517*/\n                        v27 = a3; /*0x142b4f51a*/\n                        v28 = sub_142B644A0(v23, a2); /*0x142b4f51d*/\n                        a2 = v25; /*0x142b4f522*/\n                        a3 = v27; /*0x142b4f525*/\n                        a1 = v24; /*0x142b4f528*/\n                        v6 = v35; /*0x142b4f52b*/\n                        a4 = v26; /*0x142b4f530*/\n                        if ( !v28 || *(_BYTE *)(v23 + 176) != (_BYTE)v27 ) /*0x142b4f53e*/\n                        {\nLABEL_21:\n                          v36 = a2; /*0x142b4f544*/\n                          v29 = a3; /*0x142b4f549*/\n                          v30 = a4; /*0x142b4f54c*/\n                          v31 = a1; /*0x142b4f555*/\n                          memcpy(v9, (const void *)v23, 0xB0u); /*0x142b4f55e*/\n                          Src[176] = *(_BYTE *)(v23 + 176); /*0x142b4f56a*/\n                          v32 = v31[11]; /*0x142b4f571*/\n                          v33 = v31; /*0x142b4f575*/\n                          if ( v32 == v31[12] ) /*0x142b4f57c*/\n                          {\n                            v10 = v9; /*0x142b4f3ec*/\n                            sub_142B86D10(v6, v32, v9); /*0x142b4f3f2*/\n                            a1 = v33; /*0x142b4f3f7*/\n                          }\n                          else\n                          {\n                            v34 = (void *)v31[11]; /*0x142b4f588*/\n                            v10 = v9; /*0x142b4f58b*/\n                            memcpy(v34, v9, 0xB8u); /*0x142b4f591*/\n                            a1 = v33; /*0x142b4f596*/\n                            v33[11] += 184LL; /*0x142b4f599*/\n                          }\n                          a4 = v30; /*0x142b4f3fa*/\n                          a3 = v29; /*0x142b4f3fd*/\n                          a2 = v36; /*0x142b4f400*/\n                          v9 = v10; /*0x142b4f405*/\n                        }\n                      }\n                    }\n                  }\n                }\n              }\n            }\n            break; /*0x142b4f405*/\n          }\n        }\n        v7 += 32; /*0x142b4f410*/\n      }\n      while ( v7 != v8 ); /*0x142b4f417*/\n    }\n    return (__int64 *)(*(__int64 (__fastcall **)(_QWORD *, _QWORD *, __int64))(*a1 + 56LL))(a1, v6, a4); /*0x142b4f5b3*/\n  }\n  return result; /*0x142b4f5ba*/\n}",
      "refs": [
        {
          "addr": "0x142b644a0",
          "name": "sub_142B644A0"
        },
        {
          "addr": "0x1500cbf30",
          "name": "memcpy"
        },
        {
          "addr": "0x142b86d10",
          "name": "sub_142B86D10"
        }
      ]
    },
    {
      "addr": "0x142B4F5D0",
      "code": "_QWORD *__fastcall sub_142B4F5D0(__int64 a1, __int64 a2)\n{\n  _QWORD *result; // rax\n  __int64 v4; // rcx\n  __int64 v5; // r14\n  __int64 v6; // r15\n  int v7; // ebp\n  __int64 v8; // r15\n  __int64 v9; // r12\n  __int64 v10; // rbx\n  __int64 v11; // r14\n  __int64 v12; // r15\n  int v13; // ebp\n  __int64 v14; // r15\n  __int64 v15; // r12\n\n  result = *(_QWORD **)(a1 + 32); /*0x142b4f5e4*/\n  v4 = *(unsigned __int8 *)(a1 + 40); /*0x142b4f5e8*/\n  if ( !(_DWORD)v4 ) /*0x142b4f5ee*/\n  {\n    v11 = result[28]; /*0x142b4f645*/\n    v12 = result[29] - v11; /*0x142b4f653*/\n    if ( !v12 ) /*0x142b4f656*/\n      return result; /*0x142b4f656*/\n    v13 = *(_DWORD *)(a2 + 168); /*0x142b4f658*/\n    v14 = v12 >> 3; /*0x142b4f65e*/\n    v15 = 0; /*0x142b4f662*/\n    while ( 1 ) /*0x142b4f678*/\n    {\n      v10 = *(_QWORD *)(v11 + 8 * v15); /*0x142b4f678*/\n      if ( *(_DWORD *)(v10 + 168) == v13 ) /*0x142b4f682*/\n      {\n        result = (_QWORD *)sub_142B644A0(*(_QWORD *)(v11 + 8 * v15), a2); /*0x142b4f68a*/\n        if ( (_BYTE)result ) /*0x142b4f691*/\n          break; /*0x142b4f691*/\n      }\n      if ( v14 == ++v15 ) /*0x142b4f676*/\n        return result; /*0x142b4f676*/\n    }\n    goto LABEL_14; /*0x142b4f691*/\n  }\n  if ( (_DWORD)v4 != 1 ) /*0x142b4f5f3*/\n    sub_1408D2AB0(v4); /*0x142b4f6d4*/\n  v5 = result[27]; /*0x142b4f5f9*/\n  v6 = result[28] - v5; /*0x142b4f607*/\n  if ( v6 ) /*0x142b4f60a*/\n  {\n    v7 = *(_DWORD *)(a2 + 168); /*0x142b4f610*/\n    v8 = v6 >> 3; /*0x142b4f616*/\n    v9 = 0; /*0x142b4f61a*/\n    while ( 1 ) /*0x142b4f628*/\n    {\n      v10 = *(_QWORD *)(v5 + 8 * v9); /*0x142b4f628*/\n      if ( *(_DWORD *)(v10 + 168) == v7 ) /*0x142b4f632*/\n      {\n        result = (_QWORD *)sub_142B644A0(*(_QWORD *)(v5 + 8 * v9), a2); /*0x142b4f63a*/\n        if ( (_BYTE)result ) /*0x142b4f641*/\n          break; /*0x142b4f641*/\n      }\n      if ( v8 == ++v9 ) /*0x142b4f626*/\n        return result; /*0x142b4f626*/\n    }\nLABEL_14:\n    if ( !*(_BYTE *)(v10 + 409) ) /*0x142b4f69a*/\n      return (_QWORD *)_guard_dispatch_icall_fptr(); /*0x142b4f6d1*/\n  }\n  return result; /*0x142b4f69c*/\n}",
      "refs": [
        {
          "addr": "0x142b644a0",
          "name": "sub_142B644A0"
        },
        {
          "addr": "0x1408d2ab0",
          "name": "sub_1408D2AB0"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        }
      ]
    },
    {
      "addr": "0x142B713F0",
      "code": "// Hidden C++ exception states: #wind=1\n__int128 *__fastcall sub_142B713F0(__int64 a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  _BYTE *v8; // rax\n  _BYTE *v9; // rax\n  volatile signed __int32 *v10; // r15\n  __int128 *result; // rax\n  __int64 v12; // r15\n  __int64 v13; // r12\n  int v14; // r13d\n  __int64 v15; // r12\n  __int64 v16; // rsi\n  __int64 v17; // r14\n  volatile signed __int32 *v18; // r15\n  RTL_SRWLOCK *SRWLock; // [rsp+28h] [rbp-28h]\n  char v20; // [rsp+30h] [rbp-20h]\n  __int128 v21; // [rsp+38h] [rbp-18h] BYREF\n  __int64 v22; // [rsp+48h] [rbp-8h]\n  __int64 v23; // [rsp+50h] [rbp+0h]\n\n  v23 = -2; /*0x142b71405*/\n  v8 = *(_BYTE **)(a1 + 304); /*0x142b71419*/\n  if ( v8 && *v8 == 1 ) /*0x142b71428*/\n    (*(void (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(**(_QWORD **)(a1 + 320) + 8LL))( /*0x142b71442*/\n      *(_QWORD *)(a1 + 320),\n      a2,\n      a3,\n      *(unsigned int *)(a4 + 16));\n  AcquireSRWLockShared(&stru_1539D87D0); /*0x142b71452*/\n  _InterlockedIncrement64(&qword_1539D8830); /*0x142b71457*/\n  ReleaseSRWLockShared(&stru_1539D87D0); /*0x142b71462*/\n  v9 = (_BYTE *)xmmword_1539D8838; /*0x142b71467*/\n  if ( (_QWORD)xmmword_1539D8838 && *(_BYTE *)xmmword_1539D8838 == 1 ) /*0x142b71476*/\n  {\n    if ( *((_QWORD *)&xmmword_1539D8838 + 1) ) /*0x142b71482*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_1539D8838 + 1) + 8LL)); /*0x142b71488*/\n      v10 = *((volatile signed __int32 **)&xmmword_1539D8838 + 1); /*0x142b71493*/\n      v9 = (_BYTE *)xmmword_1539D8838; /*0x142b71493*/\n    }\n    else\n    {\n      v10 = nullptr; /*0x142b71568*/\n    }\n    SRWLock = &stru_1539D87D0; /*0x142b71572*/\n    v20 = 1; /*0x142b71576*/\n    *(_QWORD *)&v21 = v9; /*0x142b7157a*/\n    *((_QWORD *)&v21 + 1) = v10; /*0x142b7157e*/\n    v22 = qword_1539D8848; /*0x142b71582*/\n    if ( v9 && *v9 == 1 ) /*0x142b7158e*/\n      (*(void (__fastcall **)(__int64, __int64, __int64, _QWORD))(*(_QWORD *)qword_1539D8848 + 8LL))( /*0x142b715a1*/\n        qword_1539D8848,\n        a2,\n        a3,\n        *(unsigned int *)(a4 + 16));\n    result = &v21; /*0x142b715a8*/\n    v21 = 0; /*0x142b715af*/\n    if ( v10 ) /*0x142b715b5*/\n    {\n      if ( !_InterlockedDecrement(v10 + 2) ) /*0x142b715bb*/\n      {\n        result = (__int128 *)(**(__int64 (__fastcall ***)(volatile signed __int32 *))v10)(v10); /*0x142b715cb*/\n        if ( !_InterlockedDecrement(v10 + 3) ) /*0x142b715d1*/\n          result = (__int128 *)(*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v10 + 8LL))(v10); /*0x142b715e2*/\n      }\n      v18 = *((volatile signed __int32 **)&v21 + 1); /*0x142b715e8*/\n      v22 = 0; /*0x142b715ec*/\n      if ( *((_QWORD *)&v21 + 1) ) /*0x142b715f7*/\n      {\n        if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v21 + 1) + 8LL)) ) /*0x142b715fd*/\n        {\n          result = (__int128 *)(**(__int64 (__fastcall ***)(volatile signed __int32 *))v18)(v18); /*0x142b71611*/\n          if ( !_InterlockedDecrement(v18 + 3) ) /*0x142b71617*/\n            result = (__int128 *)(*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v18 + 8LL))(v18); /*0x142b7162c*/\n        }\n      }\n    }\n  }\n  else\n  {\n    SRWLock = nullptr; /*0x142b7149f*/\n    v20 = 0; /*0x142b714a7*/\n    result = (__int128 *)sub_140BA4320(&stru_1539D87D0); /*0x142b714b2*/\n  }\n  if ( v20 == 1 ) /*0x142b714bf*/\n    result = (__int128 *)sub_140BA4320(SRWLock); /*0x142b714c5*/\n  v12 = *(_QWORD *)(a1 + 192); /*0x142b714ca*/\n  v13 = *(_QWORD *)(a1 + 200) - v12; /*0x142b714d8*/\n  if ( v13 ) /*0x142b714db*/\n  {\n    v14 = *(_DWORD *)(a2 + 168); /*0x142b714e1*/\n    v15 = v13 >> 3; /*0x142b714e8*/\n    v16 = 0; /*0x142b714ec*/\n    while ( 1 ) /*0x142b714f8*/\n    {\n      v17 = *(_QWORD *)(v12 + 8 * v16); /*0x142b714f8*/\n      if ( *(_DWORD *)(v17 + 168) == v14 ) /*0x142b71503*/\n      {\n        result = (__int128 *)sub_142B644A0(*(_QWORD *)(v12 + 8 * v16), a2); /*0x142b7150b*/\n        if ( (_BYTE)result ) /*0x142b71512*/\n          break; /*0x142b71512*/\n      }\n      if ( v15 == ++v16 ) /*0x142b714f6*/\n        return result; /*0x142b714f6*/\n    }\n    if ( !*(_BYTE *)(v17 + 409) ) /*0x142b71514*/\n    {\n      if ( *(_QWORD *)(v17 + 280) ) /*0x142b7151e*/\n        return (__int128 *)_guard_dispatch_icall_fptr(); /*0x142b71554*/\n    }\n  }\n  return result; /*0x142b71544*/\n}",
      "refs": [
        {
          "addr": "0x1500c3e08",
          "name": "AcquireSRWLockShared"
        },
        {
          "addr": "0x1539d87d0",
          "name": "stru_1539D87D0"
        },
        {
          "addr": "0x1539d8830",
          "name": "qword_1539D8830"
        },
        {
          "addr": "0x1500c3e2c",
          "name": "ReleaseSRWLockShared"
        },
        {
          "addr": "0x1539d8838",
          "name": "xmmword_1539D8838"
        },
        {
          "addr": "0x1539d8848",
          "name": "qword_1539D8848"
        },
        {
          "addr": "0x140ba4320",
          "name": "sub_140BA4320"
        },
        {
          "addr": "0x142b644a0",
          "name": "sub_142B644A0"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        }
      ]
    }
  ],
  "next_offset": null,
  "total": 6,
  "stop_reason": "complete"
}
```
