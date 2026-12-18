# Login function capture

Database: Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x145224640",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_145224640(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int128 v5; // xmm2\n  __int128 v6; // xmm3\n  __int128 v7; // xmm2\n  __int128 v8; // xmm3\n  __int64 v9; // rbx\n  __int64 v10; // r14\n  __int128 v12; // xmm2\n  __int128 v13; // xmm3\n  __int128 v14; // xmm2\n  __int128 v15; // xmm3\n  __int64 v16; // r14\n  _OWORD v17[4]; // [rsp+78h] [rbp-50h] BYREF\n  _OWORD v18[4]; // [rsp+B8h] [rbp-10h] BYREF\n  int v19; // [rsp+F8h] [rbp+30h] BYREF\n  __int64 (__fastcall ***v20)(); // [rsp+100h] [rbp+38h]\n  char v21; // [rsp+108h] [rbp+40h]\n  __int128 v22; // [rsp+110h] [rbp+48h] BYREF\n  __int128 v23; // [rsp+120h] [rbp+58h] BYREF\n  __int128 v24; // [rsp+130h] [rbp+68h]\n  __int128 v25; // [rsp+140h] [rbp+78h]\n  char v26; // [rsp+150h] [rbp+88h]\n  __int128 v27; // [rsp+158h] [rbp+90h] BYREF\n  __int128 v28; // [rsp+168h] [rbp+A0h] BYREF\n  _OWORD v29[2]; // [rsp+178h] [rbp+B0h] BYREF\n  char v30; // [rsp+198h] [rbp+D0h]\n  __int64 v31; // [rsp+1A0h] [rbp+D8h]\n\n  v31 = -2; /*0x14522465c*/\n  (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)a1 + 128LL))(a1, &v22); /*0x14522467b*/\n  v30 = v26; /*0x145224688*/\n  if ( v26 ) /*0x145224690*/\n  {\n    if ( *(_BYTE *)(a3 + 64) || *(_QWORD *)(a3 + 48) != *(_QWORD *)(a3 + 56) ) /*0x1452246a4*/\n    {\n      v19 = 104; /*0x145224804*/\n      v20 = &off_1502723F0; /*0x145224812*/\n      v21 = 1; /*0x145224816*/\n      sub_14110F080(&v27, &v19); /*0x145224828*/\n      sub_1408AF940(&v22, &v27); /*0x145224834*/\n      v30 = v26; /*0x145224840*/\n      if ( !v26 ) /*0x145224848*/\n      {\n        v12 = v24; /*0x145224856*/\n        v13 = v25; /*0x14522485a*/\n        v27 = v22; /*0x14522485e*/\n        v28 = v23; /*0x145224869*/\n        v23 = 0; /*0x145224873*/\n        v24 = 0; /*0x145224877*/\n        v29[0] = v12; /*0x14522487b*/\n        v25 = 0; /*0x145224882*/\n        v29[1] = v13; /*0x145224886*/\n        sub_1408D8440(&v23); /*0x14522488d*/\n        sub_1452249E0(&v27); /*0x14522489a*/\n        v14 = v29[0]; /*0x1452248ae*/\n        v15 = v29[1]; /*0x1452248b5*/\n        v18[0] = v27; /*0x1452248bc*/\n        v18[1] = v28; /*0x1452248c0*/\n        v28 = 0; /*0x1452248c4*/\n        memset(v29, 0, sizeof(v29)); /*0x1452248cb*/\n        v18[2] = v14; /*0x1452248d2*/\n        v18[3] = v15; /*0x1452248dd*/\n        sub_1408AF940(a2, v18); /*0x1452248e8*/\n        if ( (v30 & 1) != 0 ) /*0x1452248f5*/\n          return a2; /*0x1452248f5*/\n        v9 = *((_QWORD *)&v29[0] + 1); /*0x1452248fb*/\n        if ( !*((_QWORD *)&v29[0] + 1) ) /*0x145224905*/\n          goto LABEL_14; /*0x145224905*/\n        v16 = *(_QWORD *)&v29[1]; /*0x145224912*/\n        if ( *((_QWORD *)&v29[0] + 1) == *(_QWORD *)&v29[1] ) /*0x14522491c*/\n          goto LABEL_10; /*0x14522491c*/\n        do /*0x145224934*/\n        {\n          sub_1408D8380((char *)v29 + 8, v9); /*0x145224928*/\n          v9 += 64; /*0x14522492d*/\n        }\n        while ( v9 != v16 ); /*0x145224934*/\n        goto LABEL_9; /*0x145224934*/\n      }\n    }\n    *(_BYTE *)(a2 + 64) = 1; /*0x1452246aa*/\n  }\n  else\n  {\n    v5 = v24; /*0x1452246bb*/\n    v6 = v25; /*0x1452246bf*/\n    v27 = v22; /*0x1452246c3*/\n    v28 = v23; /*0x1452246ce*/\n    v23 = 0; /*0x1452246d8*/\n    v24 = 0; /*0x1452246dc*/\n    v29[0] = v5; /*0x1452246e0*/\n    v25 = 0; /*0x1452246e7*/\n    v29[1] = v6; /*0x1452246eb*/\n    sub_1408D8440(&v23); /*0x1452246f2*/\n    sub_1452249E0(&v27); /*0x1452246ff*/\n    v7 = v29[0]; /*0x145224713*/\n    v8 = v29[1]; /*0x14522471a*/\n    v17[0] = v27; /*0x145224721*/\n    v17[1] = v28; /*0x145224725*/\n    v28 = 0; /*0x145224729*/\n    memset(v29, 0, sizeof(v29)); /*0x145224730*/\n    v17[2] = v7; /*0x145224737*/\n    v17[3] = v8; /*0x145224742*/\n    sub_1408AF940(a2, v17); /*0x14522474d*/\n    if ( (v30 & 1) == 0 ) /*0x14522475a*/\n    {\n      v9 = *((_QWORD *)&v29[0] + 1); /*0x145224760*/\n      if ( !*((_QWORD *)&v29[0] + 1) ) /*0x14522476a*/\n      {\nLABEL_14:\n        sub_1408D8440(&v28); /*0x1452247e0*/\n        return a2; /*0x1452247e7*/\n      }\n      v10 = *(_QWORD *)&v29[1]; /*0x145224773*/\n      if ( *((_QWORD *)&v29[0] + 1) == *(_QWORD *)&v29[1] ) /*0x14522477d*/\n      {\nLABEL_10:\n        if ( (unsigned __int64)(*((_QWORD *)&v29[1] + 1) - v9) >= 0x1000 ) /*0x1452247ac*/\n        {\n          if ( (unsigned __int64)(v9 - 8 - *(_QWORD *)(v9 - 8)) >= 0x20 ) /*0x1452247bd*/\n            invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14522494e*/\n          v9 = *(_QWORD *)(v9 - 8); /*0x1452247c7*/\n        }\n        sub_1500BAE10(v9); /*0x1452247cd*/\n        memset((char *)v29 + 8, 0, 24); /*0x1452247d5*/\n        goto LABEL_14; /*0x1452247d5*/\n      }\n      do /*0x145224792*/\n      {\n        sub_1408D8380((char *)v29 + 8, v9); /*0x145224786*/\n        v9 += 64; /*0x14522478b*/\n      }\n      while ( v9 != v10 ); /*0x145224792*/\nLABEL_9:\n      v9 = *((_QWORD *)&v29[0] + 1); /*0x145224794*/\n      goto LABEL_10; /*0x145224794*/\n    }\n  }\n  return a2; /*0x1452247ef*/\n}",
  "refs": [
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x14110f080",
      "name": "sub_14110F080"
    },
    {
      "addr": "0x1408af940",
      "name": "sub_1408AF940"
    },
    {
      "addr": "0x1408d8440",
      "name": "sub_1408D8440"
    },
    {
      "addr": "0x1452249e0",
      "name": "sub_1452249E0"
    },
    {
      "addr": "0x1408d8380",
      "name": "sub_1408D8380"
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
```
