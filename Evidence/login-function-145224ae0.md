# Login function capture

Database: Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x145224ae0",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_145224AE0(__int64 a1, __int64 a2)\n{\n  __int64 v4; // rbx\n  volatile signed __int32 *v5; // rdi\n  __int64 result; // rax\n  __int64 v7; // rcx\n  __int128 v8; // [rsp+78h] [rbp-50h] BYREF\n  __int128 v9; // [rsp+88h] [rbp-40h] BYREF\n  __int128 v10; // [rsp+98h] [rbp-30h]\n  _OWORD v11[2]; // [rsp+A8h] [rbp-20h] BYREF\n  __int128 v12; // [rsp+C8h] [rbp+0h]\n  __int128 v13; // [rsp+D8h] [rbp+10h] BYREF\n  __int128 v14; // [rsp+E8h] [rbp+20h]\n  __int64 v15; // [rsp+100h] [rbp+38h]\n\n  v15 = -2; /*0x145224af9*/\n  v12 = 0; /*0x145224b0e*/\n  v14 = 0; /*0x145224b12*/\n  v13 = 0; /*0x145224b16*/\n  memset(v11, 0, sizeof(v11)); /*0x145224b1e*/\n  v10 = 0; /*0x145224b22*/\n  v9 = 0; /*0x145224b26*/\n  v8 = 0; /*0x145224b2a*/\n  DWORD2(v12) = 1063256064; /*0x145224b2e*/\n  sub_14092ADE0((char *)&v9 + 8, 8); /*0x145224b3a*/\n  v13 = 0; /*0x145224b40*/\n  *(_QWORD *)&v14 = 0; /*0x145224b44*/\n  BYTE9(v14) = 0; /*0x145224b4c*/\n  *(_QWORD *)&v8 = &off_150270BF0; /*0x145224b57*/\n  v4 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x145224b75*/\n  if ( !v4 ) /*0x145224b7b*/\n    sub_141320A60(24); /*0x145224c7a*/\n  *(_QWORD *)(v4 + 8) = 0x100000001LL; /*0x145224b8b*/\n  *(_QWORD *)v4 = off_150270C00; /*0x145224b96*/\n  *(_BYTE *)(v4 + 16) = 1; /*0x145224ba0*/\n  *((_QWORD *)&v8 + 1) = v4 + 16; /*0x145224ba4*/\n  *(_QWORD *)&v9 = v4; /*0x145224ba8*/\n  *(_QWORD *)&v8 = off_1502746F0; /*0x145224bb3*/\n  sub_145224D60(&v8); /*0x145224bbb*/\n  (*(void (__fastcall **)(__int64, __int64, __int128 *))(*(_QWORD *)a1 + 56LL))(a1, a2, &v8); /*0x145224bd2*/\n  *(_QWORD *)&v8 = &off_150270BF0; /*0x145224bdd*/\n  **((_BYTE **)&v8 + 1) = 0; /*0x145224be5*/\n  v5 = (volatile signed __int32 *)v9; /*0x145224be8*/\n  if ( (_QWORD)v9 ) /*0x145224bef*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(v9 + 8)) ) /*0x145224bf1*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v5)(v5); /*0x145224c00*/\n      if ( !_InterlockedDecrement(v5 + 3) ) /*0x145224c06*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v5 + 8LL))(v5); /*0x145224c16*/\n    }\n  }\n  sub_1409D9A90(&v13); /*0x145224c1f*/\n  result = sub_14092B110((char *)v11 + 8); /*0x145224c28*/\n  v7 = *((_QWORD *)&v9 + 1); /*0x145224c2d*/\n  if ( *((_QWORD *)&v9 + 1) ) /*0x145224c34*/\n  {\n    if ( *((_QWORD *)&v10 + 1) - *((_QWORD *)&v9 + 1) >= 0x1000u ) /*0x145224c44*/\n    {\n      if ( (unsigned __int64)(*((_QWORD *)&v9 + 1) - 8LL - *(_QWORD *)(*((_QWORD *)&v9 + 1) - 8LL)) >= 0x20 ) /*0x145224c55*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x145224c98*/\n      v7 = *(_QWORD *)(*((_QWORD *)&v9 + 1) - 8LL); /*0x145224c5b*/\n    }\n    return sub_1500BAE10(v7); /*0x145224c5e*/\n  }\n  return result; /*0x145224c63*/\n}",
  "refs": [
    {
      "addr": "0x14092ade0",
      "name": "sub_14092ADE0"
    },
    {
      "addr": "0x150270bf0",
      "name": "off_150270BF0"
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
      "addr": "0x150270c00",
      "name": "off_150270C00"
    },
    {
      "addr": "0x1502746f0",
      "name": "off_1502746F0"
    },
    {
      "addr": "0x145224d60",
      "name": "sub_145224D60"
    },
    {
      "addr": "0x1409d9a90",
      "name": "sub_1409D9A90"
    },
    {
      "addr": "0x14092b110",
      "name": "sub_14092B110"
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
