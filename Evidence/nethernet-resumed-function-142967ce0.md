# NetherNet function 0x142967CE0

IDA session 5a58d8ce; Windows Client 26.70.i64; 2026-12-18. Pseudocode navigation; inspect assembly for layout claims.

```json
{
  "addr": "0x142967CE0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_142967CE0(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int64 v6; // r14\n  __int64 v7; // r14\n  int v8; // eax\n  __int64 v9; // rax\n  __int64 v10; // rbx\n  __int64 (__fastcall ****v11)(); // r15\n  __int64 (__fastcall ***v12)(); // rax\n  __int128 v13; // xmm0\n  char v14; // r14\n  char v15; // cl\n  __int64 v16; // rcx\n  __int64 v17; // rbx\n  __int64 v18; // rax\n  __int64 v19; // rax\n  __int64 v20; // r14\n  __int64 v22; // [rsp+70h] [rbp-58h] BYREF\n  __int128 v23; // [rsp+78h] [rbp-50h] BYREF\n  __int64 v24; // [rsp+88h] [rbp-40h] BYREF\n  char v25; // [rsp+90h] [rbp-38h]\n  __int128 v26; // [rsp+98h] [rbp-30h] BYREF\n  __int64 (__fastcall ***v27)(); // [rsp+A8h] [rbp-20h]\n  char v28; // [rsp+BFh] [rbp-9h] BYREF\n  __int64 v29; // [rsp+C0h] [rbp-8h]\n\n  v29 = -2; /*0x142967cfb*/\n  v6 = *(_QWORD *)(a1 + 336); /*0x142967d0c*/\n  *(_QWORD *)(a1 + 336) = 0; /*0x142967d13*/\n  if ( v6 ) /*0x142967d21*/\n  {\n    sub_1429A5020(v6); /*0x142967d26*/\n    sub_1500BAE10(v6); /*0x142967d33*/\n  }\n  v22 = a3; /*0x142967d38*/\n  v7 = sub_1400574A0(); /*0x142967d41*/\n  v8 = sub_14005E7C0(v7); /*0x142967d47*/\n  v26 = 0; /*0x142967d4f*/\n  v27 = nullptr; /*0x142967d53*/\n  if ( v8 ) /*0x142967d5d*/\n    sub_140BA0200(&v26, v8, &v28); /*0x142967d6a*/\n  v9 = sub_14005B0B0(); /*0x142967d70*/\n  if ( v9 ) /*0x142967d78*/\n  {\n    v10 = v9; /*0x142967d7e*/\n    v11 = (__int64 (__fastcall ****)())&v23 + 1; /*0x142967d81*/\n    if ( (unsigned int)sub_14005B830(v9, v7, 0) == 1 /*0x142967dc1*/\n      && (unsigned int)sub_14005B840(v10, &v22, 8) == 1\n      && (unsigned int)sub_14005B970(v10, v26, 0) == 1 )\n    {\n      v11 = (__int64 (__fastcall ****)())&v24; /*0x142967dc3*/\n      v12 = v27; /*0x142967dc7*/\n      v27 = nullptr; /*0x142967dcb*/\n      v13 = v26; /*0x142967dd3*/\n      v26 = 0; /*0x142967dda*/\n      v23 = v13; /*0x142967dde*/\n      v14 = 1; /*0x142967de2*/\n      v15 = 0; /*0x142967de5*/\n    }\n    else\n    {\n      LODWORD(v23) = sub_140068F30(); /*0x142967dee*/\n      v15 = 1; /*0x142967df1*/\n      v12 = &off_1538F9C90; /*0x142967df3*/\n      v14 = 0; /*0x142967dfa*/\n    }\n    *v11 = v12; /*0x142967dfd*/\n    v25 = v15; /*0x142967e00*/\n    sub_14005B0D0(v10); /*0x142967e06*/\n  }\n  else\n  {\n    LODWORD(v23) = sub_140068F30(); /*0x142967e12*/\n    *((_QWORD *)&v23 + 1) = &off_1538F9C90; /*0x142967e1c*/\n    v25 = 1; /*0x142967e20*/\n    v14 = 0; /*0x142967e24*/\n  }\n  v16 = v26; /*0x142967e27*/\n  if ( (_QWORD)v26 ) /*0x142967e2e*/\n  {\n    if ( (unsigned __int64)((unsigned __int64)v27 - v26) >= 0x1000 ) /*0x142967e3e*/\n    {\n      if ( (unsigned __int64)(v26 - 8 - *(_QWORD *)(v26 - 8)) >= 0x20 ) /*0x142967e4f*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142967f3c*/\n      v16 = *(_QWORD *)(v26 - 8); /*0x142967e59*/\n    }\n    sub_1500BAE10(v16); /*0x142967e5c*/\n  }\n  if ( v14 ) /*0x142967e64*/\n  {\n    v17 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 64); /*0x142967e84*/\n    if ( !v17 ) /*0x142967e8a*/\n      sub_141320A60(64); /*0x142967f1e*/\n    v18 = sub_140062210(); /*0x142967e90*/\n    *(_QWORD *)v17 = sub_140062240; /*0x142967e9c*/\n    *(_QWORD *)(v17 + 8) = v18; /*0x142967e9f*/\n    v19 = v24; /*0x142967ea3*/\n    *(_OWORD *)(v17 + 16) = v23; /*0x142967eab*/\n    *(_QWORD *)(v17 + 32) = v19; /*0x142967eaf*/\n    *(_OWORD *)(v17 + 40) = 0; /*0x142967eb6*/\n    *(_QWORD *)(v17 + 56) = 0; /*0x142967eba*/\n    v20 = *(_QWORD *)(a1 + 336); /*0x142967ec2*/\n    *(_QWORD *)(a1 + 336) = v17; /*0x142967ec9*/\n    if ( v20 ) /*0x142967ed3*/\n    {\n      sub_1429A5020(v20); /*0x142967ed8*/\n      sub_1500BAE10(v20); /*0x142967ee5*/\n    }\n    *(_OWORD *)a2 = 0; /*0x142967eea*/\n    *(_QWORD *)(a2 + 16) = 0; /*0x142967eed*/\n  }\n  else\n  {\n    *(_OWORD *)a2 = v23; /*0x142967efb*/\n    *(_BYTE *)(a2 + 16) = 1; /*0x142967efe*/\n  }\n  return a2; /*0x142967f05*/\n}",
  "refs": [
    {
      "addr": "0x1429a5020",
      "name": "sub_1429A5020"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1400574a0",
      "name": "sub_1400574A0"
    },
    {
      "addr": "0x14005e7c0",
      "name": "sub_14005E7C0"
    },
    {
      "addr": "0x140ba0200",
      "name": "sub_140BA0200"
    },
    {
      "addr": "0x14005b0b0",
      "name": "sub_14005B0B0"
    },
    {
      "addr": "0x140068f30",
      "name": "sub_140068F30"
    },
    {
      "addr": "0x1538f9c90",
      "name": "off_1538F9C90"
    },
    {
      "addr": "0x14005b830",
      "name": "sub_14005B830"
    },
    {
      "addr": "0x14005b840",
      "name": "sub_14005B840"
    },
    {
      "addr": "0x14005b970",
      "name": "sub_14005B970"
    },
    {
      "addr": "0x14005b0d0",
      "name": "sub_14005B0D0"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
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
      "addr": "0x140062210",
      "name": "sub_140062210"
    },
    {
      "addr": "0x140062240",
      "name": "sub_140062240"
    }
  ]
}
```
