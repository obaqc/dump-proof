# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x1453190A0",
  "code": "// Hidden C++ exception states: #wind=5\n__int64 __fastcall sub_1453190A0(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int64 result; // rax\n  unsigned int v6; // ecx\n  _BYTE *v7; // rsi\n  __int64 v8; // r15\n  __int64 v9; // r12\n  __int64 v10; // rdx\n  _BYTE *v11; // rsi\n  __int64 v12; // r14\n  __int64 v13; // r15\n  __int64 v14; // rdx\n  _QWORD v15[2]; // [rsp+28h] [rbp-58h] BYREF\n  int v16; // [rsp+38h] [rbp-48h]\n  _BYTE *v17; // [rsp+40h] [rbp-40h]\n  __int64 v18; // [rsp+48h] [rbp-38h]\n  _BYTE v19[256]; // [rsp+50h] [rbp-30h] BYREF\n  _BYTE *v20; // [rsp+150h] [rbp+D0h]\n  __int64 v21; // [rsp+158h] [rbp+D8h]\n  _BYTE v22[384]; // [rsp+160h] [rbp+E0h] BYREF\n  __int16 v23; // [rsp+2E0h] [rbp+260h]\n  char v24; // [rsp+2E2h] [rbp+262h]\n  unsigned __int64 v25; // [rsp+2E8h] [rbp+268h]\n  __int64 v26; // [rsp+2F0h] [rbp+270h]\n  __int16 v27; // [rsp+2F8h] [rbp+278h]\n  _QWORD v28[4]; // [rsp+300h] [rbp+280h] BYREF\n  int v29; // [rsp+320h] [rbp+2A0h]\n  char v30; // [rsp+324h] [rbp+2A4h]\n  __int64 v31; // [rsp+328h] [rbp+2A8h]\n  __int64 v32; // [rsp+330h] [rbp+2B0h]\n  __int64 (__fastcall *v33)(); // [rsp+338h] [rbp+2B8h]\n  __int64 (__fastcall **v34)(); // [rsp+340h] [rbp+2C0h] BYREF\n  __int16 v35; // [rsp+348h] [rbp+2C8h]\n  __int64 v36; // [rsp+350h] [rbp+2D0h]\n  _QWORD v37[9]; // [rsp+358h] [rbp+2D8h] BYREF\n\n  v37[2] = -2; /*0x1453190b9*/\n  v35 = 0; /*0x1453190ca*/\n  v34 = off_1503C2420; /*0x1453190da*/\n  v36 = a3; /*0x1453190e1*/\n  v15[1] = a1; /*0x1453190e8*/\n  v15[0] = off_1502746F8; /*0x1453190f3*/\n  v16 = -1; /*0x1453190f7*/\n  v17 = v19; /*0x145319102*/\n  v18 = 0x800000000LL; /*0x145319110*/\n  v20 = v22; /*0x14531911b*/\n  v21 = 0x800000000LL; /*0x145319122*/\n  v23 = -4; /*0x145319129*/\n  v24 = 1; /*0x145319132*/\n  v25 = 0xFFFFFFFF00000000uLL; /*0x145319143*/\n  v26 = 0; /*0x14531914a*/\n  v27 = 0; /*0x145319155*/\n  v37[1] = 0; /*0x14531915e*/\n  v37[0] = off_1504D1AB0; /*0x145319170*/\n  if ( !qword_153958688 ) /*0x14531917f*/\n    sub_14092AC20(); /*0x145319181*/\n  v28[2] = sub_1453195E0; /*0x145319192*/\n  v28[3] = 0; /*0x145319199*/\n  v29 = 119407312; /*0x1453191a4*/\n  v30 = 4; /*0x1453191ae*/\n  v28[0] = a2; /*0x1453191b5*/\n  v31 = a1 + 24; /*0x1453191bc*/\n  v32 = 0; /*0x1453191c3*/\n  v33 = sub_1453195C0; /*0x1453191d5*/\n  result = sub_142C7DEA0(v15, &v34, v28, v37); /*0x1453191f5*/\n  v6 = v21; /*0x1453191fb*/\n  if ( !(_BYTE)result ) /*0x145319203*/\n  {\n    if ( (_DWORD)v21 ) /*0x145319207*/\n    {\n      result = sub_142C7E830(v20 + 8, v28); /*0x14531921b*/\n      v6 = v21; /*0x145319221*/\n    }\n    else\n    {\n      v6 = 0; /*0x145319229*/\n    }\n  }\n  v15[0] = off_1502746F8; /*0x14531922b*/\n  v7 = v20; /*0x14531922f*/\n  if ( v6 ) /*0x145319242*/\n  {\n    result = 16LL * v6; /*0x145319246*/\n    v8 = 48LL * v6; /*0x14531924a*/\n    v9 = 0; /*0x14531924e*/\n    do /*0x145319270*/\n    {\n      if ( v7[v9 + 16] == 1 ) /*0x145319278*/\n      {\n        v10 = *(_QWORD *)&v7[v9 + 8]; /*0x14531927a*/\n        if ( (v10 & 0x80000000000000LL) != 0 ) /*0x145319284*/\n          result = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 4))( /*0x14531929b*/\n                     off_1538E3BF8[0],\n                     (v10 & 0xFF00FFFFFFFFFFFFuLL) - 8);\n        *(_QWORD *)&v7[v9 + 8] = 0; /*0x145319260*/\n      }\n      v9 += 48; /*0x145319269*/\n    }\n    while ( v8 != v9 ); /*0x145319270*/\n    v7 = v20; /*0x1453192a4*/\n  }\n  if ( v22 != v7 && v7 ) /*0x1453192ba*/\n    result = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), _BYTE *))*off_1538E3BF8[0] + 2))( /*0x1453192c6*/\n               off_1538E3BF8[0],\n               v7);\n  v11 = v17; /*0x1453192cd*/\n  if ( (_DWORD)v18 ) /*0x1453192d8*/\n  {\n    v12 = 32LL * (unsigned int)v18; /*0x1453192da*/\n    v13 = 0; /*0x1453192de*/\n    do /*0x145319300*/\n    {\n      if ( v11[v13 + 16] == 1 ) /*0x145319308*/\n      {\n        v14 = *(_QWORD *)&v11[v13 + 8]; /*0x14531930a*/\n        if ( (v14 & 0x80000000000000LL) != 0 ) /*0x145319314*/\n          result = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 4))( /*0x14531932b*/\n                     off_1538E3BF8[0],\n                     (v14 & 0xFF00FFFFFFFFFFFFuLL) - 8);\n        *(_QWORD *)&v11[v13 + 8] = 0; /*0x1453192f0*/\n      }\n      v13 += 32; /*0x1453192f9*/\n    }\n    while ( v12 != v13 ); /*0x145319300*/\n    v11 = v17; /*0x145319334*/\n  }\n  if ( v19 != v11 ) /*0x14531933b*/\n  {\n    if ( v11 ) /*0x145319347*/\n      return (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), _BYTE *))*off_1538E3BF8[0] + 2))( /*0x145319353*/\n               off_1538E3BF8[0],\n               v11);\n  }\n  return result; /*0x14531935a*/\n}",
  "refs": [
    {
      "addr": "0x1503c2420",
      "name": "off_1503C2420"
    },
    {
      "addr": "0x1502746f8",
      "name": "off_1502746F8"
    },
    {
      "addr": "0x1504d1ab0",
      "name": "off_1504D1AB0"
    },
    {
      "addr": "0x14092ac20",
      "name": "sub_14092AC20"
    },
    {
      "addr": "0x153958688",
      "name": "qword_153958688"
    },
    {
      "addr": "0x1453195e0",
      "name": "sub_1453195E0"
    },
    {
      "addr": "0x1453195c0",
      "name": "sub_1453195C0"
    },
    {
      "addr": "0x142c7dea0",
      "name": "sub_142C7DEA0"
    },
    {
      "addr": "0x142c7e830",
      "name": "sub_142C7E830"
    },
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    }
  ]
}
```
