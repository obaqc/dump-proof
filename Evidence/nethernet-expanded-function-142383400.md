# NetherNet function 0x142383400

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm important layout/control flow with assembly.

```json
{
  "addr": "0x142383400",
  "code": "// Hidden C++ exception states: #wind=3\nchar __fastcall sub_142383400(int a1, int a2, __int64 a3, int a4, __int64 *a5)\n{\n  int v6; // edi\n  int v7; // ebx\n  int v8; // r14d\n  void (__fastcall *v9)(__int64); // rax\n  __int64 v10; // rax\n  __int64 (__fastcall *v11)(); // rax\n  __int64 v12; // rax\n  __int64 v13; // rdi\n  int v14; // ebx\n  unsigned int v15; // ebx\n  __int64 v16; // rdx\n  __int64 v17; // r8\n  __int64 v18; // rcx\n  __int64 v19; // rax\n  __int64 v20; // r9\n  __int64 v21; // r14\n  _QWORD *v22; // rsi\n  __int64 v23; // rdx\n  unsigned __int64 v24; // rdi\n  __int64 v25; // rcx\n  size_t v26; // rsi\n  unsigned __int64 v27; // rsi\n  __int64 v28; // r15\n  __int64 v29; // rax\n  _QWORD *v30; // rbx\n  __int128 v32; // [rsp+D0h] [rbp-50h] BYREF\n  __int64 v33; // [rsp+E0h] [rbp-40h]\n  __int64 v34; // [rsp+E8h] [rbp-38h]\n  __int128 v35; // [rsp+F0h] [rbp-30h] BYREF\n  __int64 v36; // [rsp+100h] [rbp-20h]\n  __int64 v37; // [rsp+108h] [rbp-18h]\n  unsigned __int64 v38; // [rsp+110h] [rbp-10h] BYREF\n  __int64 v39; // [rsp+118h] [rbp-8h]\n  __int64 v40; // [rsp+120h] [rbp+0h]\n\n  v40 = -2; /*0x142383417*/\n  if ( !*(_QWORD *)(a3 + 56) ) /*0x142383422*/\n  {\n    v6 = a1; /*0x14238342d*/\n    v7 = a2; /*0x142383430*/\n    v8 = a4; /*0x142383433*/\n    v9 = *(void (__fastcall **)(__int64))(a3 + 24); /*0x142383436*/\n    if ( v9 ) /*0x14238343d*/\n      v9(a3); /*0x142383442*/\n    *(_QWORD *)(a3 + 16) = &sub_142371040; /*0x14238344f*/\n    *(_DWORD *)(a3 + 32) = -354619274; /*0x142383453*/\n    *(_QWORD *)(a3 + 24) = sub_141FBCD70; /*0x142383461*/\n    *(_BYTE *)(a3 + 36) = 1; /*0x142383465*/\n    v10 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14238347c*/\n            off_1538E3BF8[0],\n            128);\n    if ( !v10 ) /*0x142383485*/\n    {\n      sub_141320A60(128); /*0x1423836c9*/\n      v10 = 0; /*0x1423836ce*/\n    }\n    v39 = v10; /*0x14238348b*/\n    v32 = 0; /*0x142383492*/\n    v33 = 0; /*0x142383496*/\n    v34 = 15; /*0x14238349e*/\n    v35 = 0; /*0x1423834a6*/\n    v36 = 0; /*0x1423834aa*/\n    v37 = 15; /*0x1423834b2*/\n    sub_142319A80(v10, (size_t *)&v35, (size_t *)&v32); /*0x1423834c5*/\n    *(_QWORD *)a3 = v39; /*0x1423834cf*/\n    v11 = *(__int64 (__fastcall **)())(a3 + 56); /*0x1423834d2*/\n    *(_QWORD *)(a3 + 56) = sub_142371020; /*0x1423834dd*/\n    a4 = v8; /*0x1423834e4*/\n    a2 = v7; /*0x1423834e7*/\n    a1 = v6; /*0x1423834ea*/\n    if ( v11 == sub_142371020 ) /*0x1423834ed*/\n      v12 = *(_QWORD *)(a3 + 48); /*0x1423834ef*/\n    else\n      v12 = 0; /*0x1423834f5*/\n    *(_QWORD *)(a3 + 48) = v12; /*0x1423834f7*/\n  }\n  v13 = *a5; /*0x1423834ff*/\n  v14 = *(_DWORD *)(*a5 + 688); /*0x142383502*/\n  if ( v14 == -1 ) /*0x14238350b*/\n  {\n    *(_DWORD *)qword_1539DB668 = -559038242; /*0x142383514*/\n    v14 = *(_DWORD *)(v13 + 688); /*0x14238351a*/\n  }\n  v15 = v14 + 1; /*0x142383520*/\n  *(_DWORD *)(v13 + 688) = v15; /*0x142383522*/\n  sub_142C8C250(a1, a2, a3, a4, (__int64)a5); /*0x142383530*/\n  LODWORD(v19) = *(_DWORD *)(v13 + 692); /*0x142383535*/\n  LOBYTE(v18) = (_DWORD)v19 != -1; /*0x14238353e*/\n  LOBYTE(v19) = v18 & ((unsigned int)v19 >= v15); /*0x142383546*/\n  if ( (_BYTE)v19 == 1 ) /*0x14238354a*/\n  {\n    v20 = *(_QWORD *)(a3 + 56); /*0x142383550*/\n    if ( v20 ) /*0x142383557*/\n    {\n      v19 = *(_QWORD *)(a3 + 48); /*0x142383559*/\n      if ( v19 /*0x14238357f*/\n        || (v21 = *(_QWORD *)(a3 + 40),\n            (*(void (__fastcall **)(_QWORD, __int64, _QWORD))(a3 + 56))(0, a3, 0),\n            (v19 = *(_QWORD *)(a3 + 48)) != 0) )\n      {\nLABEL_20:\n        if ( *(_DWORD *)(v19 + 96) == -725460880 ) /*0x1423835a7*/\n        {\n          v22 = *(_QWORD **)(v19 + 104); /*0x1423835ad*/\n          if ( v22 ) /*0x1423835b4*/\n          {\n            if ( v22[24] ) /*0x1423835ba*/\n            {\n              LOWORD(v20) = -1; /*0x1423835d3*/\n              sub_142C7E320(v13, v15, 0xFFFFFFFFLL, v20); /*0x1423835d8*/\n              if ( v22[25] < 0x10u ) /*0x1423835e5*/\n                v24 = (unsigned __int64)(v22 + 22); /*0x1423835f0*/\n              else\n                v24 = v22[22]; /*0x1423835e7*/\n              v25 = *a5; /*0x1423835f7*/\n              v26 = v22[24]; /*0x1423835fa*/\n              v38 = 0; /*0x142383601*/\n              if ( v24 ) /*0x14238360c*/\n              {\n                if ( v26 > 0x7F ) /*0x142383612*/\n                {\n                  v28 = v25; /*0x142383633*/\n                  v29 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), size_t, __int64))*off_1538E3BF8[0] + 3))( /*0x14238364e*/\n                          off_1538E3BF8[0],\n                          v26 + 9,\n                          8);\n                  v30 = (_QWORD *)v29; /*0x142383654*/\n                  if ( v26 != -9 && !v29 ) /*0x142383663*/\n                    sub_141320A60(v26 + 9); /*0x1423836d6*/\n                  *v30 = v26; /*0x142383665*/\n                  memcpy(v30 + 1, (const void *)v24, v26); /*0x142383678*/\n                  *((_BYTE *)v30 + v26 + 8) = 0; /*0x14238367d*/\n                  v27 = (unsigned __int64)(v30 + 1) & 0xFF00FFFFFFFFFFFFuLL | 0x80000000000000LL; /*0x142383699*/\n                  v25 = v28; /*0x14238369c*/\n                }\n                else\n                {\n                  v27 = v24 & 0xFF00FFFFFFFFFFFFuLL | (v26 << 48); /*0x142383625*/\n                }\n              }\n              else\n              {\n                v27 = (v26 & 0x7F) << 48; /*0x14238362d*/\n              }\n              v38 = v27; /*0x14238369f*/\n              LOWORD(v23) = 8; /*0x1423836a7*/\n              LOBYTE(v19) = sub_142C6EA00(v25, v23, &v38); /*0x1423836ab*/\n            }\n          }\n        }\n        return v19; /*0x1423836ab*/\n      }\n    }\n    else\n    {\n      v21 = qword_153958688; /*0x142383583*/\n      if ( !qword_153958688 ) /*0x14238358d*/\n        v21 = sub_14092AC20(v18, v16, v17); /*0x142383595*/\n    }\n    v19 = sub_14092B250(v21); /*0x14238359b*/\n    goto LABEL_20; /*0x14238359b*/\n  }\n  return v19; /*0x1423836b1*/\n}",
  "refs": [
    {
      "addr": "0x142371040",
      "name": "sub_142371040"
    },
    {
      "addr": "0x141fbcd70",
      "name": "sub_141FBCD70"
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
      "addr": "0x142319a80",
      "name": "sub_142319A80"
    },
    {
      "addr": "0x142371020",
      "name": "sub_142371020"
    },
    {
      "addr": "0x1539db668",
      "name": "qword_1539DB668"
    },
    {
      "addr": "0x142c8c250",
      "name": "sub_142C8C250"
    },
    {
      "addr": "0x142c7e320",
      "name": "sub_142C7E320"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x142c6ea00",
      "name": "sub_142C6EA00"
    },
    {
      "addr": "0x153958688",
      "name": "qword_153958688"
    },
    {
      "addr": "0x14092ac20",
      "name": "sub_14092AC20"
    },
    {
      "addr": "0x14092b250",
      "name": "sub_14092B250"
    }
  ]
}
```
