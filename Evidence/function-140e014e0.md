# IDA function capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x140E014E0",
  "code": "// Hidden C++ exception states: #wind=4\n__int64 __fastcall sub_140E014E0(__int64 a1, _QWORD *a2)\n{\n  __int64 v3; // rax\n  _QWORD *v4; // rsi\n  _QWORD *v5; // rsi\n  __int128 v6; // xmm0\n  __int128 v7; // xmm0\n  __int128 v8; // xmm0\n  __int64 v9; // rsi\n  __int64 v10; // rcx\n  __int64 v11; // rcx\n  __int128 v13; // [rsp+28h] [rbp-58h] BYREF\n  __int128 v14; // [rsp+38h] [rbp-48h]\n  _BYTE v15[16]; // [rsp+48h] [rbp-38h] BYREF\n  __int128 v16; // [rsp+58h] [rbp-28h]\n  __int128 v17; // [rsp+68h] [rbp-18h]\n  _BYTE v18[16]; // [rsp+78h] [rbp-8h] BYREF\n  __int128 v19; // [rsp+88h] [rbp+8h]\n  __int128 v20; // [rsp+98h] [rbp+18h]\n  char v21; // [rsp+A8h] [rbp+28h]\n  _QWORD v22[4]; // [rsp+B0h] [rbp+30h] BYREF\n  _QWORD v23[2]; // [rsp+D0h] [rbp+50h] BYREF\n  _QWORD v24[2]; // [rsp+E0h] [rbp+60h] BYREF\n  _QWORD v25[3]; // [rsp+F0h] [rbp+70h] BYREF\n  unsigned __int64 v26; // [rsp+108h] [rbp+88h]\n  _QWORD v27[3]; // [rsp+110h] [rbp+90h] BYREF\n  unsigned __int64 v28; // [rsp+128h] [rbp+A8h]\n  _BYTE v29[16]; // [rsp+130h] [rbp+B0h] BYREF\n  __int64 v30; // [rsp+140h] [rbp+C0h]\n  __int64 v31; // [rsp+148h] [rbp+C8h]\n\n  v31 = -2; /*0x140e014f2*/\n  v3 = a2[2]; /*0x140e01500*/\n  if ( a2[3] >= 0x10u ) /*0x140e01509*/\n    a2 = (_QWORD *)*a2; /*0x140e0150b*/\n  v22[0] = off_150310330; /*0x140e01515*/\n  v22[1] = 0; /*0x140e01519*/\n  v22[2] = a2; /*0x140e01521*/\n  v22[3] = v3; /*0x140e01525*/\n  v4 = v25; /*0x140e0152d*/\n  sub_1410332A0(v22, v25); /*0x140e01534*/\n  sub_140001000(v29, 0); /*0x140e01543*/\n  if ( v26 >= 0x10 ) /*0x140e01558*/\n    v4 = (_QWORD *)v25[0]; /*0x140e0155a*/\n  v23[0] = v4; /*0x140e0155e*/\n  v23[1] = v25[2]; /*0x140e01562*/\n  if ( !(unsigned __int8)sub_140E01850(v23, v29) ) /*0x140e01571*/\n  {\n    sub_140001000(&v13, 0); /*0x140e01581*/\n    sub_1400019B0(v29, &v13); /*0x140e01595*/\n    sub_1400010E0(&v13); /*0x140e0159d*/\n  }\n  v5 = v27; /*0x140e015a7*/\n  sub_1410332A0(v22, v27); /*0x140e015b1*/\n  if ( v28 >= 0x10 ) /*0x140e015c6*/\n    v5 = (_QWORD *)v27[0]; /*0x140e015c8*/\n  v24[0] = v5; /*0x140e015cf*/\n  v24[1] = v27[2]; /*0x140e015d3*/\n  sub_146316450(&v13, v24, 10485760); /*0x140e015e5*/\n  *(_BYTE *)(a1 + 128) = 0; /*0x140e015eb*/\n  if ( v21 == 1 ) /*0x140e015f6*/\n  {\n    v6 = v13; /*0x140e015fc*/\n    *(_OWORD *)(a1 + 16) = v14; /*0x140e01604*/\n    *(_OWORD *)a1 = v6; /*0x140e01608*/\n    *(_QWORD *)&v14 = 0; /*0x140e0160b*/\n    *((_QWORD *)&v14 + 1) = 15; /*0x140e01613*/\n    LOBYTE(v13) = 0; /*0x140e0161b*/\n    sub_140001920(a1 + 32, v15); /*0x140e01627*/\n    v7 = v16; /*0x140e0162c*/\n    *(_OWORD *)(a1 + 64) = v17; /*0x140e01634*/\n    *(_OWORD *)(a1 + 48) = v7; /*0x140e01638*/\n    *(_QWORD *)&v17 = 0; /*0x140e0163c*/\n    *((_QWORD *)&v17 + 1) = 15; /*0x140e01644*/\n    LOBYTE(v16) = 0; /*0x140e0164c*/\n    sub_140001920(a1 + 80, v18); /*0x140e01658*/\n    v8 = v19; /*0x140e0165d*/\n    *(_OWORD *)(a1 + 112) = v20; /*0x140e01665*/\n    *(_OWORD *)(a1 + 96) = v8; /*0x140e01669*/\n    *(_QWORD *)&v20 = 0; /*0x140e0166d*/\n    *((_QWORD *)&v20 + 1) = 15; /*0x140e01675*/\n    LOBYTE(v19) = 0; /*0x140e0167d*/\n    *(_BYTE *)(a1 + 128) = 1; /*0x140e01681*/\n  }\n  v30 = a1; /*0x140e01688*/\n  sub_140001710(a1 + 136, v29); /*0x140e0169d*/\n  if ( v21 == 1 ) /*0x140e016a7*/\n    sub_140E48E90(&v13); /*0x140e016ad*/\n  v9 = v30; /*0x140e016bd*/\n  if ( v28 >= 0x10 ) /*0x140e016c4*/\n  {\n    v10 = v27[0]; /*0x140e016c6*/\n    if ( v28 + 1 >= 0x1000 ) /*0x140e016d8*/\n    {\n      if ( (unsigned __int64)(v27[0] - 8LL - *(_QWORD *)(v27[0] - 8LL)) >= 0x20 ) /*0x140e016e9*/\n        goto LABEL_24; /*0x140e016e9*/\n      v10 = *(_QWORD *)(v27[0] - 8LL); /*0x140e016f2*/\n    }\n    sub_1500BAE10(v10); /*0x140e016f5*/\n  }\n  sub_1400010E0(v29); /*0x140e01701*/\n  if ( v26 >= 0x10 ) /*0x140e01711*/\n  {\n    v11 = v25[0]; /*0x140e01713*/\n    if ( v26 + 1 < 0x1000 ) /*0x140e01722*/\n    {\nLABEL_22:\n      sub_1500BAE10(v11); /*0x140e0173f*/\n      return v9; /*0x140e0173f*/\n    }\n    if ( (unsigned __int64)(v25[0] - 8LL - *(_QWORD *)(v25[0] - 8LL)) < 0x20 ) /*0x140e01733*/\n    {\n      v11 = *(_QWORD *)(v25[0] - 8LL); /*0x140e0173c*/\n      goto LABEL_22; /*0x140e0173c*/\n    }\nLABEL_24:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x140e01752*/\n  }\n  return v9; /*0x140e01747*/\n}",
  "refs": [
    {
      "addr": "0x150310330",
      "name": "off_150310330"
    },
    {
      "addr": "0x1410332a0",
      "name": "sub_1410332A0"
    },
    {
      "addr": "0x140001000",
      "name": "sub_140001000"
    },
    {
      "addr": "0x1400019b0",
      "name": "sub_1400019B0"
    },
    {
      "addr": "0x1400010e0",
      "name": "sub_1400010E0"
    },
    {
      "addr": "0x140e01850",
      "name": "sub_140E01850"
    },
    {
      "addr": "0x146316450",
      "name": "sub_146316450"
    },
    {
      "addr": "0x140001920",
      "name": "sub_140001920"
    },
    {
      "addr": "0x140001710",
      "name": "sub_140001710"
    },
    {
      "addr": "0x140e48e90",
      "name": "sub_140E48E90"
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
