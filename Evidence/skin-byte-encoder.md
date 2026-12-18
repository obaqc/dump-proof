# IDA evidence

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x141DC6360",
  "code": "// Hidden C++ exception states: #wind=1\n_QWORD *__fastcall sub_141DC6360(_QWORD *a1, char *a2, __int64 a3, char a4)\n{\n  _QWORD *v4; // rdi\n  char v6; // al\n  unsigned int v7; // r13d\n  __int128 *v8; // rax\n  char v9; // r8\n  size_t v10; // r14\n  unsigned __int64 v11; // rsi\n  _QWORD *v12; // rax\n  unsigned __int64 v13; // rbx\n  __int64 v14; // r15\n  __int64 v15; // rax\n  _QWORD *v16; // r15\n  __int64 v17; // r12\n  unsigned __int64 v18; // r12\n  int v19; // esi\n  __int128 *v20; // rax\n  char v21; // r9\n  unsigned __int64 v22; // rax\n  unsigned __int64 v23; // r8\n  _QWORD *v24; // rdx\n  unsigned __int64 v25; // rax\n  unsigned __int64 v26; // rcx\n  _QWORD *v27; // rdx\n  __int64 v29; // [rsp+30h] [rbp-30h]\n  char *v30; // [rsp+38h] [rbp-28h]\n  int v32; // [rsp+48h] [rbp-18h]\n  int v34; // [rsp+54h] [rbp-Ch]\n  unsigned __int8 v35; // [rsp+5Bh] [rbp-5h]\n  __int16 v36; // [rsp+5Ch] [rbp-4h] BYREF\n  unsigned __int8 v37; // [rsp+5Eh] [rbp-2h]\n  __int64 v38; // [rsp+60h] [rbp+0h]\n\n  v38 = -2; /*0x141dc6375*/\n  v4 = a1; /*0x141dc6381*/\n  *(_OWORD *)a1 = 0; /*0x141dc6387*/\n  a1[2] = 0; /*0x141dc638a*/\n  a1[3] = 15; /*0x141dc6392*/\n  v37 = 0; /*0x141dc639a*/\n  v36 = 0; /*0x141dc639e*/\n  v34 = 0; /*0x141dc63a4*/\n  v32 = 0; /*0x141dc63ab*/\nLABEL_3:\n  while ( a3-- != 0 ) /*0x141dc63d8*/\n  {\n    v6 = *a2++; /*0x141dc63e2*/\n    *((_BYTE *)&v36 + (unsigned int)v32++) = v6; /*0x141dc63f2*/\n    if ( v32 == 3 ) /*0x141dc63fe*/\n    {\n      v30 = a2; /*0x141dc6400*/\n      v29 = a3; /*0x141dc6404*/\n      LOBYTE(v34) = (unsigned __int8)v36 >> 2; /*0x141dc6415*/\n      BYTE1(v34) = ((HIBYTE(v36) >> 4) | (16 * v36)) & 0x3F; /*0x141dc6424*/\n      BYTE2(v34) = ((v37 >> 6) | (4 * HIBYTE(v36))) & 0x3F; /*0x141dc6438*/\n      HIBYTE(v34) = v37 & 0x3F; /*0x141dc643d*/\n      v32 = 0; /*0x141dc6440*/\n      v7 = 0; /*0x141dc6448*/\n      while ( 1 ) /*0x141dc64a3*/\n      {\n        while ( 1 ) /*0x141dc647f*/\n        {\n          v8 = &xmmword_1539C0808; /*0x141dc647f*/\n          if ( *((_QWORD *)&xmmword_1539C0818 + 1) >= 0x10u ) /*0x141dc6482*/\n            v8 = (__int128 *)xmmword_1539C0808; /*0x141dc6484*/\n          v9 = *((_BYTE *)v8 + *((unsigned __int8 *)&v34 + v7)); /*0x141dc6493*/\n          v10 = v4[2]; /*0x141dc6498*/\n          v11 = v4[3]; /*0x141dc649c*/\n          if ( v10 >= v11 ) /*0x141dc64a3*/\n            break; /*0x141dc64a3*/\n          v4[2] = v10 + 1; /*0x141dc64a9*/\n          v12 = v4; /*0x141dc64ad*/\n          if ( v11 >= 0x10 ) /*0x141dc64b4*/\n            v12 = (_QWORD *)*v4; /*0x141dc64b6*/\n          *((_BYTE *)v12 + v10) = v9; /*0x141dc6460*/\n          *((_BYTE *)v12 + v10 + 1) = 0; /*0x141dc6464*/\n          if ( ++v7 > 3 ) /*0x141dc6471*/\n            goto LABEL_2; /*0x141dc6471*/\n        }\n        if ( v10 == 0x7FFFFFFFFFFFFFFFLL ) /*0x141dc64c3*/\n          unknown_libname_5(); /*0x141dc67b7*/\n        v13 = 0x7FFFFFFFFFFFFFFFLL; /*0x141dc64d0*/\n        v35 = *((_BYTE *)v8 + *((unsigned __int8 *)&v34 + v7)); /*0x141dc64d6*/\n        if ( (__int64)(v10 + 1) < 0 != __OFADD__(1, v10) ) /*0x141dc64da*/\n          goto LABEL_15; /*0x141dc64da*/\n        v13 = 0x7FFFFFFFFFFFFFFFLL; /*0x141dc64e8*/\n        if ( v11 > ((v11 >> 1) ^ 0x7FFFFFFFFFFFFFFFLL) ) /*0x141dc64ee*/\n          goto LABEL_15; /*0x141dc64ee*/\n        v13 = v11 + (v11 >> 1); /*0x141dc65ec*/\n        if ( ((v10 + 1) | 0xF) > v13 ) /*0x141dc65ef*/\n          v13 = (v10 + 1) | 0xF; /*0x141dc65ef*/\n        v18 = v13 + 1; /*0x141dc65f6*/\n        if ( v13 == -1 ) /*0x141dc65f9*/\n          break; /*0x141dc65f9*/\n        if ( v18 >= 0x1000 ) /*0x141dc6611*/\n        {\n          if ( v18 >= 0xFFFFFFFFFFFFFFD9uLL ) /*0x141dc6617*/\n            sub_1408AA080(); /*0x141dc67d7*/\nLABEL_15:\n          v14 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 1))( /*0x141dc64f4*/\n                  off_1538E3BF8[0],\n                  v13 + 40);\n          if ( !v14 ) /*0x141dc6516*/\n            sub_141320A60(v13 + 40); /*0x141dc6654*/\n          v15 = v14; /*0x141dc651c*/\n          v16 = (_QWORD *)((v14 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x141dc6523*/\n          *(v16 - 1) = v15; /*0x141dc6527*/\n          goto LABEL_18; /*0x141dc6527*/\n        }\n        v16 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 1))( /*0x141dc663a*/\n                          off_1538E3BF8[0],\n                          v13 + 1);\n        if ( !v16 ) /*0x141dc6640*/\n        {\n          sub_141320A60(v13 + 1); /*0x141dc6649*/\n          goto LABEL_30; /*0x141dc664f*/\n        }\nLABEL_18:\n        a1[2] = v10 + 1; /*0x141dc652b*/\n        v4 = a1; /*0x141dc6533*/\n        a1[3] = v13; /*0x141dc6536*/\n        if ( v11 < 0x10 ) /*0x141dc653e*/\n        {\n          memcpy(v16, a1, v10); /*0x141dc65a9*/\n          *(_WORD *)((char *)v16 + v10) = v35; /*0x141dc65b2*/\n        }\n        else\n        {\n          v17 = *a1; /*0x141dc6540*/\n          memcpy(v16, (const void *)*a1, v10); /*0x141dc654c*/\n          *(_WORD *)((char *)v16 + v10) = v35; /*0x141dc6555*/\n          if ( v11 + 1 >= 0x1000 ) /*0x141dc656a*/\n          {\n            if ( (unsigned __int64)(v17 - 8 - *(_QWORD *)(v17 - 8)) >= 0x20 ) /*0x141dc657c*/\n              invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x141dc67d0*/\n            v17 = *(_QWORD *)(v17 - 8); /*0x141dc6589*/\n          }\n          sub_1500BAE10(v17); /*0x141dc658f*/\n        }\n        *a1 = v16; /*0x141dc65bc*/\n        if ( ++v7 > 3 ) /*0x141dc65d7*/\n        {\nLABEL_2:\n          a3 = v29; /*0x141dc63d0*/\n          a2 = v30; /*0x141dc63d4*/\n          goto LABEL_3; /*0x141dc63d4*/\n        }\n      }\n      v13 = -1; /*0x141dc65fb*/\nLABEL_30:\n      v16 = nullptr; /*0x141dc6602*/\n      goto LABEL_18; /*0x141dc6605*/\n    }\n  }\n  if ( v32 ) /*0x141dc6665*/\n  {\n    v19 = 0; /*0x141dc667e*/\n    memset((char *)&v36 + (unsigned int)v32, 0, (unsigned int)(3 - v32)); /*0x141dc6682*/\n    LOBYTE(v34) = (unsigned __int8)v36 >> 2; /*0x141dc6694*/\n    BYTE1(v34) = ((HIBYTE(v36) >> 4) | (16 * v36)) & 0x3F; /*0x141dc66a3*/\n    BYTE2(v34) = ((v37 >> 6) | (4 * HIBYTE(v36))) & 0x3F; /*0x141dc66b7*/\n    HIBYTE(v34) = v37 & 0x3F; /*0x141dc66bc*/\n    if ( v32 >= 0 ) /*0x141dc66c9*/\n    {\n      do /*0x141dc66de*/\n      {\n        while ( 1 ) /*0x141dc66e8*/\n        {\n          v20 = &xmmword_1539C0808; /*0x141dc66e8*/\n          if ( *((_QWORD *)&xmmword_1539C0818 + 1) >= 0x10u ) /*0x141dc66eb*/\n            v20 = (__int128 *)xmmword_1539C0808; /*0x141dc66ed*/\n          v21 = *((_BYTE *)v20 + *((unsigned __int8 *)&v34 + (unsigned int)v19)); /*0x141dc66fb*/\n          v22 = a1[2]; /*0x141dc6704*/\n          v23 = a1[3]; /*0x141dc6708*/\n          if ( v22 < v23 ) /*0x141dc670f*/\n            break; /*0x141dc670f*/\n          sub_1408EA940(a1); /*0x141dc6735*/\n          if ( ++v19 > v32 ) /*0x141dc6740*/\n            goto LABEL_46; /*0x141dc6740*/\n        }\n        a1[2] = v22 + 1; /*0x141dc6715*/\n        v24 = a1; /*0x141dc6719*/\n        if ( v23 >= 0x10 ) /*0x141dc6720*/\n          v24 = (_QWORD *)*a1; /*0x141dc6726*/\n        *((_BYTE *)v24 + v22) = v21; /*0x141dc66d0*/\n        *((_BYTE *)v24 + v22 + 1) = 0; /*0x141dc66d4*/\n        ++v19; /*0x141dc66d9*/\n      }\n      while ( v19 <= v32 ); /*0x141dc66de*/\n    }\nLABEL_46:\n    v4 = a1; /*0x141dc6742*/\n    while ( a4 && v32 <= 2 ) /*0x141dc6763*/\n    {\n      ++v32; /*0x141dc6767*/\n      v25 = a1[2]; /*0x141dc676b*/\n      v26 = a1[3]; /*0x141dc676f*/\n      if ( v25 >= v26 ) /*0x141dc6776*/\n      {\n        sub_1408EA940(a1); /*0x141dc679b*/\n      }\n      else\n      {\n        a1[2] = v25 + 1; /*0x141dc677c*/\n        v27 = a1; /*0x141dc6780*/\n        if ( v26 >= 0x10 ) /*0x141dc6787*/\n          v27 = (_QWORD *)*a1; /*0x141dc6789*/\n        *(_WORD *)((char *)v27 + v25) = 61; /*0x141dc6750*/\n      }\n    }\n  }\n  return v4; /*0x141dc67a6*/\n}",
  "refs": [
    {
      "addr": "0x1539c0808",
      "name": "xmmword_1539C0808"
    },
    {
      "addr": "0x1539c0818",
      "name": "xmmword_1539C0818"
    },
    {
      "addr": "0x1408aa060",
      "name": "unknown_libname_5"
    },
    {
      "addr": "0x1408aa080",
      "name": "sub_1408AA080"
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
      "addr": "0x1500cbf30",
      "name": "memcpy"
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
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x1408ea940",
      "name": "sub_1408EA940"
    }
  ]
}
```
