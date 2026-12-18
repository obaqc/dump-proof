# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x142B83C30",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_142B83C30(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int128 v5; // xmm2\n  __int128 v6; // xmm3\n  __int64 v7; // rbx\n  __int64 v8; // r14\n  __int128 v10; // xmm2\n  __int128 v11; // xmm3\n  __int128 v12; // xmm2\n  __int128 v13; // xmm3\n  __int64 v14; // rbx\n  __int64 v15; // r14\n  __int128 v16; // xmm2\n  __int128 v17; // xmm3\n  _OWORD v18[4]; // [rsp+30h] [rbp-50h] BYREF\n  _OWORD v19[4]; // [rsp+70h] [rbp-10h] BYREF\n  __int128 v20; // [rsp+B0h] [rbp+30h] BYREF\n  __int128 v21; // [rsp+C0h] [rbp+40h] BYREF\n  __int128 v22; // [rsp+D0h] [rbp+50h]\n  __int128 v23; // [rsp+E0h] [rbp+60h]\n  char v24; // [rsp+F0h] [rbp+70h]\n  int v25; // [rsp+F8h] [rbp+78h] BYREF\n  __int64 (__fastcall ***v26)(); // [rsp+100h] [rbp+80h]\n  char v27; // [rsp+108h] [rbp+88h]\n  __int128 v28; // [rsp+110h] [rbp+90h] BYREF\n  _OWORD v29[3]; // [rsp+120h] [rbp+A0h] BYREF\n  char v30; // [rsp+150h] [rbp+D0h]\n  __int128 v31; // [rsp+160h] [rbp+E0h] BYREF\n  __int128 v32; // [rsp+170h] [rbp+F0h] BYREF\n  _OWORD v33[2]; // [rsp+180h] [rbp+100h] BYREF\n  char v34; // [rsp+1A0h] [rbp+120h]\n  __int64 v35; // [rsp+1A8h] [rbp+128h]\n\n  v35 = -2; /*0x142b83c45*/\n  (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)a1 + 120LL))(a1, &v31); /*0x142b83c64*/\n  v30 = v34; /*0x142b83c71*/\n  if ( v34 == 1 ) /*0x142b83c79*/\n    goto LABEL_33; /*0x142b83c79*/\n  v5 = v33[0]; /*0x142b83c89*/\n  v6 = v33[1]; /*0x142b83c90*/\n  v28 = v31; /*0x142b83c97*/\n  v29[0] = v32; /*0x142b83ca5*/\n  v32 = 0; /*0x142b83caf*/\n  memset(v33, 0, sizeof(v33)); /*0x142b83cb6*/\n  v29[1] = v5; /*0x142b83cbd*/\n  v29[2] = v6; /*0x142b83ccb*/\n  sub_1408D8440(&v32); /*0x142b83cd2*/\n  if ( (v30 & 1) != 0 ) /*0x142b83cde*/\n  {\nLABEL_33:\n    if ( !*(_BYTE *)(a3 + 64) && *(_QWORD *)(a3 + 48) == *(_QWORD *)(a3 + 56) ) /*0x142b83cf6*/\n      goto LABEL_5; /*0x142b83cf6*/\n    v25 = 104; /*0x142b83dad*/\n    v26 = &off_1502723F0; /*0x142b83dbb*/\n    v27 = 1; /*0x142b83dc2*/\n    sub_14110F080(&v31, &v25); /*0x142b83dd4*/\n    sub_1408AF940(&v20, &v31); /*0x142b83de5*/\n    v34 = v24; /*0x142b83def*/\n    if ( v24 == 1 ) /*0x142b83df7*/\n      goto LABEL_5; /*0x142b83df7*/\n    v10 = v22; /*0x142b83e05*/\n    v11 = v23; /*0x142b83e09*/\n    v31 = v20; /*0x142b83e0d*/\n    v32 = v21; /*0x142b83e18*/\n    v21 = 0; /*0x142b83e22*/\n    v22 = 0; /*0x142b83e26*/\n    v33[0] = v10; /*0x142b83e2a*/\n    v23 = 0; /*0x142b83e31*/\n    v33[1] = v11; /*0x142b83e35*/\n    sub_1408D8440(&v21); /*0x142b83e3c*/\n    if ( (v34 & 1) != 0 ) /*0x142b83e48*/\n    {\nLABEL_5:\n      *(_BYTE *)(a2 + 64) = 1; /*0x142b83cfc*/\n    }\n    else\n    {\n      sub_142B84130(&v31); /*0x142b83e55*/\n      v12 = v33[0]; /*0x142b83e69*/\n      v13 = v33[1]; /*0x142b83e70*/\n      v19[0] = v31; /*0x142b83e77*/\n      v19[1] = v32; /*0x142b83e7b*/\n      v32 = 0; /*0x142b83e82*/\n      memset(v33, 0, sizeof(v33)); /*0x142b83e89*/\n      v19[2] = v12; /*0x142b83e90*/\n      v19[3] = v13; /*0x142b83e9b*/\n      sub_1408AF940(a2, v19); /*0x142b83ea6*/\n      if ( (v34 & 1) == 0 ) /*0x142b83eb3*/\n      {\n        v14 = *((_QWORD *)&v33[0] + 1); /*0x142b83eb9*/\n        if ( *((_QWORD *)&v33[0] + 1) ) /*0x142b83ec3*/\n        {\n          v15 = *(_QWORD *)&v33[1]; /*0x142b83ecc*/\n          if ( *((_QWORD *)&v33[0] + 1) != *(_QWORD *)&v33[1] ) /*0x142b83ed6*/\n          {\n            do /*0x142b83eea*/\n            {\n              sub_1408D8380((char *)v33 + 8, v14); /*0x142b83ede*/\n              v14 += 64; /*0x142b83ee3*/\n            }\n            while ( v14 != v15 ); /*0x142b83eea*/\n            v14 = *((_QWORD *)&v33[0] + 1); /*0x142b83eec*/\n          }\n          if ( (unsigned __int64)(*((_QWORD *)&v33[1] + 1) - v14) >= 0x1000 ) /*0x142b83f04*/\n          {\n            if ( (unsigned __int64)(v14 - 8 - *(_QWORD *)(v14 - 8)) >= 0x20 ) /*0x142b83f15*/\n              goto LABEL_30; /*0x142b83f15*/\n            v14 = *(_QWORD *)(v14 - 8); /*0x142b83f1f*/\n          }\n          sub_1500BAE10(v14); /*0x142b83f25*/\n          memset((char *)v33 + 8, 0, 24); /*0x142b83f2d*/\n        }\n        sub_1408D8440(&v32); /*0x142b83f3f*/\n      }\n    }\n  }\n  else\n  {\n    sub_142B84030(&v28); /*0x142b83f50*/\n    v16 = v29[1]; /*0x142b83f64*/\n    v17 = v29[2]; /*0x142b83f6b*/\n    v18[0] = v28; /*0x142b83f72*/\n    v18[1] = v29[0]; /*0x142b83f76*/\n    memset(v29, 0, sizeof(v29)); /*0x142b83f7d*/\n    v18[2] = v16; /*0x142b83f8b*/\n    v18[3] = v17; /*0x142b83f96*/\n    sub_1408AF940(a2, v18); /*0x142b83fa1*/\n  }\n  if ( (v30 & 1) == 0 ) /*0x142b83d07*/\n  {\n    v7 = *((_QWORD *)&v29[1] + 1); /*0x142b83d0d*/\n    if ( !*((_QWORD *)&v29[1] + 1) ) /*0x142b83d17*/\n    {\nLABEL_15:\n      sub_1408D8440(v29); /*0x142b83d90*/\n      return a2; /*0x142b83d97*/\n    }\n    v8 = *(_QWORD *)&v29[2]; /*0x142b83d20*/\n    if ( *((_QWORD *)&v29[1] + 1) != *(_QWORD *)&v29[2] ) /*0x142b83d2a*/\n    {\n      do /*0x142b83d42*/\n      {\n        sub_1408D8380((char *)&v29[1] + 8, v7); /*0x142b83d36*/\n        v7 += 64; /*0x142b83d3b*/\n      }\n      while ( v7 != v8 ); /*0x142b83d42*/\n      v7 = *((_QWORD *)&v29[1] + 1); /*0x142b83d44*/\n    }\n    if ( (unsigned __int64)(*((_QWORD *)&v29[2] + 1) - v7) < 0x1000 ) /*0x142b83d5c*/\n    {\nLABEL_14:\n      sub_1500BAE10(v7); /*0x142b83d7a*/\n      memset((char *)&v29[1] + 8, 0, 24); /*0x142b83d85*/\n      goto LABEL_15; /*0x142b83d85*/\n    }\n    if ( (unsigned __int64)(v7 - 8 - *(_QWORD *)(v7 - 8)) < 0x20 ) /*0x142b83d6d*/\n    {\n      v7 = *(_QWORD *)(v7 - 8); /*0x142b83d77*/\n      goto LABEL_14; /*0x142b83d77*/\n    }\nLABEL_30:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142b83fac*/\n  }\n  return a2; /*0x142b83d9f*/\n}",
  "refs": [
    {
      "addr": "0x1408d8440",
      "name": "sub_1408D8440"
    },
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
      "addr": "0x142b84130",
      "name": "sub_142B84130"
    },
    {
      "addr": "0x1408d8380",
      "name": "sub_1408D8380"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x142b84030",
      "name": "sub_142B84030"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
