# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x141113BC0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_141113BC0(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int128 v4; // xmm1\n  __int128 v5; // xmm2\n  __int128 v6; // xmm3\n  __int128 v7; // xmm2\n  __int128 v8; // xmm3\n  __int64 v9; // rbx\n  __int64 v10; // r14\n  __int64 v11; // rcx\n  _OWORD v13[4]; // [rsp+78h] [rbp-50h] BYREF\n  __int128 v14; // [rsp+C0h] [rbp-8h] BYREF\n  __int128 v15; // [rsp+D0h] [rbp+8h] BYREF\n  __int128 v16; // [rsp+E0h] [rbp+18h]\n  __int128 v17; // [rsp+F0h] [rbp+28h]\n  char v18; // [rsp+100h] [rbp+38h]\n  __int128 v19; // [rsp+108h] [rbp+40h] BYREF\n  __int128 v20; // [rsp+118h] [rbp+50h]\n  __int128 v21; // [rsp+128h] [rbp+60h] BYREF\n  _OWORD v22[3]; // [rsp+138h] [rbp+70h] BYREF\n  char v23; // [rsp+168h] [rbp+A0h]\n  __int64 v24; // [rsp+170h] [rbp+A8h]\n\n  v24 = -2; /*0x141113bdc*/\n  v19 = 0; /*0x141113bf0*/\n  *(_QWORD *)&v20 = 0; /*0x141113bf4*/\n  *((_QWORD *)&v20 + 1) = 15; /*0x141113bfc*/\n  sub_141113010(a1, &v14, &v19, a3); /*0x141113c0c*/\n  v23 = v18; /*0x141113c16*/\n  if ( !v18 ) /*0x141113c1e*/\n  {\n    v5 = v16; /*0x141113c40*/\n    v6 = v17; /*0x141113c44*/\n    v21 = v14; /*0x141113c48*/\n    v22[0] = v15; /*0x141113c50*/\n    v15 = 0; /*0x141113c57*/\n    v16 = 0; /*0x141113c5b*/\n    v22[1] = v5; /*0x141113c5f*/\n    v17 = 0; /*0x141113c66*/\n    v22[2] = v6; /*0x141113c6a*/\n    sub_1408D8440(&v15); /*0x141113c71*/\n    sub_141113E60(&v21); /*0x141113c7b*/\n    v7 = v22[1]; /*0x141113c89*/\n    v8 = v22[2]; /*0x141113c90*/\n    v13[0] = v21; /*0x141113c97*/\n    v13[1] = v22[0]; /*0x141113c9b*/\n    memset(v22, 0, sizeof(v22)); /*0x141113c9f*/\n    v13[2] = v7; /*0x141113caa*/\n    v13[3] = v8; /*0x141113cb5*/\n    sub_1408AF940(a2, v13); /*0x141113cc0*/\n    if ( (v23 & 1) == 0 ) /*0x141113ccd*/\n    {\n      v9 = *((_QWORD *)&v22[1] + 1); /*0x141113cd3*/\n      if ( *((_QWORD *)&v22[1] + 1) ) /*0x141113cdd*/\n      {\n        v10 = *(_QWORD *)&v22[2]; /*0x141113ce6*/\n        if ( *((_QWORD *)&v22[1] + 1) != *(_QWORD *)&v22[2] ) /*0x141113cf0*/\n        {\n          do /*0x141113d12*/\n          {\n            sub_1408D8380((char *)&v22[1] + 8, v9); /*0x141113d06*/\n            v9 += 64; /*0x141113d0b*/\n          }\n          while ( v9 != v10 ); /*0x141113d12*/\n          v9 = *((_QWORD *)&v22[1] + 1); /*0x141113d14*/\n        }\n        if ( (unsigned __int64)(*((_QWORD *)&v22[2] + 1) - v9) >= 0x1000 ) /*0x141113d2c*/\n        {\n          if ( (unsigned __int64)(v9 - 8 - *(_QWORD *)(v9 - 8)) >= 0x20 ) /*0x141113d3d*/\n            goto LABEL_19; /*0x141113d3d*/\n          v9 = *(_QWORD *)(v9 - 8); /*0x141113d43*/\n        }\n        sub_1500BAE10(v9); /*0x141113d49*/\n        memset((char *)&v22[1] + 8, 0, 24); /*0x141113d51*/\n      }\n      sub_1408D8440(v22); /*0x141113d60*/\n    }\n    if ( *((_QWORD *)&v20 + 1) < 0x10u ) /*0x141113d6d*/\n      return a2; /*0x141113d6d*/\n    v11 = v19; /*0x141113d6f*/\n    if ( (unsigned __int64)(*((_QWORD *)&v20 + 1) + 1LL) < 0x1000 ) /*0x141113d7e*/\n    {\nLABEL_17:\n      sub_1500BAE10(v11); /*0x141113d9b*/\n      return a2; /*0x141113d9b*/\n    }\n    if ( (unsigned __int64)(v19 - 8 - *(_QWORD *)(v19 - 8)) < 0x20 ) /*0x141113d8f*/\n    {\n      v11 = *(_QWORD *)(v19 - 8); /*0x141113d98*/\n      goto LABEL_17; /*0x141113d98*/\n    }\nLABEL_19:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x141113db8*/\n  }\n  *(_BYTE *)(a2 + 64) = 1; /*0x141113c20*/\n  v4 = v20; /*0x141113c28*/\n  *(_OWORD *)a2 = v19; /*0x141113c2c*/\n  *(_OWORD *)(a2 + 16) = v4; /*0x141113c2f*/\n  return a2; /*0x141113da3*/\n}",
  "refs": [
    {
      "addr": "0x141113010",
      "name": "sub_141113010"
    },
    {
      "addr": "0x1408d8440",
      "name": "sub_1408D8440"
    },
    {
      "addr": "0x141113e60",
      "name": "sub_141113E60"
    },
    {
      "addr": "0x1408af940",
      "name": "sub_1408AF940"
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
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
