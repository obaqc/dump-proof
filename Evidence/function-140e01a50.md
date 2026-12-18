# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x140E01A50",
  "code": "// Hidden C++ exception states: #wind=7\n__int64 __fastcall sub_140E01A50(__int64 a1, __int64 a2)\n{\n  __int64 v3; // rax\n  __int64 v4; // rax\n  unsigned __int64 v5; // r15\n  _QWORD *v6; // r14\n  __int64 v7; // rbx\n  __int64 v8; // rcx\n  __int64 v9; // rax\n  __int64 v10; // rcx\n  unsigned __int64 v11; // rax\n  __int64 v12; // rcx\n  __int64 v13; // rax\n  __int64 v14; // rsi\n  _QWORD *v15; // rsi\n  unsigned __int64 v16; // r14\n  _QWORD *v17; // rbx\n  __int64 v18; // rdi\n  __int64 v19; // rcx\n  __int64 v20; // rcx\n  __int64 (__fastcall **v22)(); // [rsp+48h] [rbp-38h] BYREF\n  __int64 v23; // [rsp+50h] [rbp-30h]\n  __int64 v24; // [rsp+60h] [rbp-20h]\n  unsigned __int64 v25; // [rsp+68h] [rbp-18h]\n  _QWORD v26[2]; // [rsp+78h] [rbp-8h] BYREF\n  __int64 v27; // [rsp+88h] [rbp+8h]\n  unsigned __int64 v28; // [rsp+90h] [rbp+10h]\n  _BYTE v29[16]; // [rsp+98h] [rbp+18h] BYREF\n  __int64 v30; // [rsp+A8h] [rbp+28h]\n  _QWORD v31[2]; // [rsp+B0h] [rbp+30h] BYREF\n  __int64 v32; // [rsp+C0h] [rbp+40h]\n  unsigned __int64 v33; // [rsp+C8h] [rbp+48h]\n  __int64 v34; // [rsp+D0h] [rbp+50h]\n  __int64 v35; // [rsp+D8h] [rbp+58h]\n  _QWORD v36[8]; // [rsp+E0h] [rbp+60h] BYREF\n\n  v36[2] = -2; /*0x140e01a67*/\n  *(_OWORD *)a2 = 0; /*0x140e01a75*/\n  *(_QWORD *)(a2 + 16) = 0; /*0x140e01a78*/\n  *(_QWORD *)(a2 + 24) = 15; /*0x140e01a80*/\n  v36[0] = off_1503102E0; /*0x140e01a8f*/\n  v30 = a2; /*0x140e01a93*/\n  v36[1] = a2; /*0x140e01a97*/\n  sub_140001000(v29, 0); /*0x140e01aa1*/\n  sub_140001560((__int64)v31, (const char *)(a1 + 144)); /*0x140e01ab2*/\n  v3 = sub_140002820(v29, \"Token\"); /*0x140e01ac3*/\n  sub_1400019B0(v3, v31); /*0x140e01ad3*/\n  sub_1400010E0(v31); /*0x140e01adb*/\n  sub_1400014B0(v31, *(unsigned int *)(a1 + 176)); /*0x140e01aea*/\n  v4 = sub_140002820(v29, \"AuthenticationType\"); /*0x140e01afb*/\n  sub_1400019B0(v4, v31); /*0x140e01b07*/\n  sub_1400010E0(v31); /*0x140e01b0f*/\n  sub_140008FD0(&v22); /*0x140e01b19*/\n  sub_140009010(&v22, v31, v29); /*0x140e01b2a*/\n  v5 = v33; /*0x140e01b30*/\n  v6 = (_QWORD *)v31[0]; /*0x140e01b34*/\n  v7 = v32; /*0x140e01b38*/\n  (*(void (__fastcall **)(_QWORD *, _QWORD))(v36[0] + 56LL))(v36, (unsigned int)v32); /*0x140e01b4a*/\n  if ( v5 < 0x10 ) /*0x140e01b55*/\n    v6 = v31; /*0x140e01b55*/\n  (*(void (__fastcall **)(_QWORD *, _QWORD *, __int64))(v36[0] + 72LL))(v36, v6, v7); /*0x140e01b6b*/\n  if ( v33 >= 0x10 ) /*0x140e01b7a*/\n  {\n    v8 = v31[0]; /*0x140e01b7c*/\n    if ( v33 + 1 >= 0x1000 ) /*0x140e01b8b*/\n    {\n      if ( (unsigned __int64)(v31[0] - 8LL - *(_QWORD *)(v31[0] - 8LL)) >= 0x20 ) /*0x140e01b9c*/\n        goto LABEL_32; /*0x140e01b9c*/\n      v8 = *(_QWORD *)(v31[0] - 8LL); /*0x140e01ba9*/\n    }\n    sub_1500BAE10(v8); /*0x140e01bac*/\n  }\n  if ( *(_BYTE *)(a1 + 136) == 1 ) /*0x140e01bb8*/\n  {\n    v9 = *(_QWORD *)(a1 + 24); /*0x140e01bba*/\n    if ( *(_QWORD *)(a1 + 32) < 0x10u ) /*0x140e01bc3*/\n      v10 = a1 + 8; /*0x140e01c02*/\n    else\n      v10 = *(_QWORD *)(a1 + 8); /*0x140e01bc5*/\n    v31[0] = v10; /*0x140e01c06*/\n    v31[1] = v9; /*0x140e01c0a*/\n    v11 = *(_QWORD *)(a1 + 72); /*0x140e01c0e*/\n    if ( *(_QWORD *)(a1 + 80) < 0x10u ) /*0x140e01c17*/\n      v12 = a1 + 56; /*0x140e01c1f*/\n    else\n      v12 = *(_QWORD *)(a1 + 56); /*0x140e01c19*/\n    v32 = v12; /*0x140e01c23*/\n    v33 = v11; /*0x140e01c27*/\n    v13 = *(_QWORD *)(a1 + 120); /*0x140e01c2b*/\n    if ( *(_QWORD *)(a1 + 128) < 0x10u ) /*0x140e01c37*/\n      v14 = a1 + 104; /*0x140e01c3f*/\n    else\n      v14 = *(_QWORD *)(a1 + 104); /*0x140e01c39*/\n    v34 = v14; /*0x140e01c43*/\n    v35 = v13; /*0x140e01c47*/\n    v15 = v26; /*0x140e01c6a*/\n    sub_140005C70(v26); /*0x140e01c79*/\n    v16 = v28; /*0x140e01c7f*/\n    v17 = (_QWORD *)v26[0]; /*0x140e01c83*/\n    v18 = v27; /*0x140e01c87*/\n    (*(void (__fastcall **)(_QWORD *, _QWORD))(v36[0] + 56LL))(v36, (unsigned int)v27); /*0x140e01c99*/\n    if ( v16 >= 0x10 ) /*0x140e01ca4*/\n      v15 = v17; /*0x140e01ca4*/\n    (*(void (__fastcall **)(_QWORD *, _QWORD *, __int64))(v36[0] + 72LL))(v36, v15, v18); /*0x140e01cba*/\n    if ( v28 >= 0x10 ) /*0x140e01cc9*/\n    {\n      v19 = v26[0]; /*0x140e01ccb*/\n      if ( v28 + 1 >= 0x1000 ) /*0x140e01cda*/\n      {\n        if ( (unsigned __int64)(v26[0] - 8LL - *(_QWORD *)(v26[0] - 8LL)) >= 0x20 ) /*0x140e01ceb*/\n          goto LABEL_32; /*0x140e01ceb*/\n        v19 = *(_QWORD *)(v26[0] - 8LL); /*0x140e01cf8*/\n      }\n      sub_1500BAE10(v19); /*0x140e01cfb*/\n    }\n  }\n  else\n  {\n    (*(void (__fastcall **)(_QWORD *, _QWORD))(v36[0] + 56LL))(v36, 0); /*0x140e01bd9*/\n    (*(void (__fastcall **)(_QWORD *, const CHAR *, _QWORD))(v36[0] + 72LL))(v36, &Src, 0); /*0x140e01bf6*/\n  }\n  v22 = off_150274BD8; /*0x140e01d07*/\n  if ( v25 >= 0x10 ) /*0x140e01d13*/\n  {\n    v20 = v23; /*0x140e01d15*/\n    if ( v25 + 1 < 0x1000 ) /*0x140e01d24*/\n    {\nLABEL_30:\n      sub_1500BAE10(v20); /*0x140e01d41*/\n      goto LABEL_31; /*0x140e01d41*/\n    }\n    if ( (unsigned __int64)(v23 - 8 - *(_QWORD *)(v23 - 8)) < 0x20 ) /*0x140e01d35*/\n    {\n      v20 = *(_QWORD *)(v23 - 8); /*0x140e01d3e*/\n      goto LABEL_30; /*0x140e01d3e*/\n    }\nLABEL_32:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x140e01d80*/\n  }\nLABEL_31:\n  v24 = 0; /*0x140e01d46*/\n  v25 = 15; /*0x140e01d4e*/\n  LOBYTE(v23) = 0; /*0x140e01d56*/\n  nullsub_1(&v22); /*0x140e01d5e*/\n  sub_1400010E0(v29); /*0x140e01d67*/\n  return v30; /*0x140e01d70*/\n}",
  "refs": [
    {
      "addr": "0x1503102e0",
      "name": "off_1503102E0"
    },
    {
      "addr": "0x140001000",
      "name": "sub_140001000"
    },
    {
      "addr": "0x140001560",
      "name": "sub_140001560"
    },
    {
      "addr": "0x140002820",
      "name": "sub_140002820"
    },
    {
      "addr": "0x150881efd",
      "name": "aToken",
      "string": "Token"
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
      "addr": "0x1400014b0",
      "name": "sub_1400014B0"
    },
    {
      "addr": "0x1508c5665",
      "name": "aAuthentication",
      "string": "AuthenticationType"
    },
    {
      "addr": "0x140008fd0",
      "name": "sub_140008FD0"
    },
    {
      "addr": "0x140009010",
      "name": "sub_140009010"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x140005c70",
      "name": "sub_140005C70"
    },
    {
      "addr": "0x150bbc481",
      "name": "Src"
    },
    {
      "addr": "0x150274bd8",
      "name": "off_150274BD8"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x140001290",
      "name": "nullsub_1"
    }
  ]
}
```
