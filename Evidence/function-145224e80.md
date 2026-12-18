# IDA function capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x145224E80",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_145224E80(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int64 v6; // r14\n  volatile signed __int32 *v7; // rbx\n  __int64 v8; // rcx\n  __int128 v10; // [rsp+78h] [rbp-50h] BYREF\n  __int128 v11; // [rsp+88h] [rbp-40h] BYREF\n  __int128 v12; // [rsp+98h] [rbp-30h]\n  _OWORD v13[2]; // [rsp+A8h] [rbp-20h] BYREF\n  __int128 v14; // [rsp+C8h] [rbp+0h]\n  __int128 v15; // [rsp+D8h] [rbp+10h] BYREF\n  __int128 v16; // [rsp+E8h] [rbp+20h]\n  __int64 v17; // [rsp+100h] [rbp+38h]\n\n  v17 = -2; /*0x145224e9b*/\n  v14 = 0; /*0x145224eb3*/\n  v16 = 0; /*0x145224eb7*/\n  v15 = 0; /*0x145224ebb*/\n  memset(v13, 0, sizeof(v13)); /*0x145224ec3*/\n  v12 = 0; /*0x145224ec7*/\n  v11 = 0; /*0x145224ecb*/\n  v10 = 0; /*0x145224ecf*/\n  DWORD2(v14) = 1063256064; /*0x145224ed3*/\n  sub_14092ADE0((char *)&v11 + 8, 8); /*0x145224edf*/\n  v15 = 0; /*0x145224ee5*/\n  *(_QWORD *)&v16 = 0; /*0x145224ee9*/\n  BYTE9(v16) = 0; /*0x145224ef1*/\n  *(_QWORD *)&v10 = &off_150270BF0; /*0x145224efc*/\n  v6 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x145224f1a*/\n  if ( !v6 ) /*0x145224f20*/\n    sub_141320A60(24); /*0x14522502b*/\n  *(_QWORD *)(v6 + 8) = 0x100000001LL; /*0x145224f30*/\n  *(_QWORD *)v6 = off_150270C00; /*0x145224f3b*/\n  *(_BYTE *)(v6 + 16) = 1; /*0x145224f45*/\n  *((_QWORD *)&v10 + 1) = v6 + 16; /*0x145224f4a*/\n  *(_QWORD *)&v11 = v6; /*0x145224f4e*/\n  *(_QWORD *)&v10 = off_1502746F0; /*0x145224f59*/\n  sub_145224D60(&v10); /*0x145224f61*/\n  (*(void (__fastcall **)(__int64, __int64, __int64, __int128 *))(*(_QWORD *)a1 + 128LL))(a1, a2, a3, &v10); /*0x145224f7e*/\n  *(_QWORD *)&v10 = &off_150270BF0; /*0x145224f89*/\n  **((_BYTE **)&v10 + 1) = 0; /*0x145224f91*/\n  v7 = (volatile signed __int32 *)v11; /*0x145224f94*/\n  if ( (_QWORD)v11 ) /*0x145224f9b*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(v11 + 8)) ) /*0x145224f9d*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v7)(v7); /*0x145224fac*/\n      if ( !_InterlockedDecrement(v7 + 3) ) /*0x145224fb2*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v7 + 8LL))(v7); /*0x145224fc2*/\n    }\n  }\n  sub_1409D9A90(&v15); /*0x145224fcb*/\n  sub_14092B110((char *)v13 + 8); /*0x145224fd4*/\n  v8 = *((_QWORD *)&v11 + 1); /*0x145224fd9*/\n  if ( *((_QWORD *)&v11 + 1) ) /*0x145224fe0*/\n  {\n    if ( *((_QWORD *)&v12 + 1) - *((_QWORD *)&v11 + 1) >= 0x1000u ) /*0x145224ff0*/\n    {\n      if ( (unsigned __int64)(*((_QWORD *)&v11 + 1) - 8LL - *(_QWORD *)(*((_QWORD *)&v11 + 1) - 8LL)) >= 0x20 ) /*0x145225001*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x145225049*/\n      v8 = *(_QWORD *)(*((_QWORD *)&v11 + 1) - 8LL); /*0x145225007*/\n    }\n    sub_1500BAE10(v8); /*0x14522500a*/\n  }\n  return a2; /*0x145225012*/\n}",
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
