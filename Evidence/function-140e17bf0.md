# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x140E17BF0",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_140E17BF0(__int64 a1)\n{\n  _OWORD v3[2]; // [rsp+20h] [rbp-60h] BYREF\n  _BYTE v4[16]; // [rsp+40h] [rbp-40h] BYREF\n  __int128 v5; // [rsp+50h] [rbp-30h]\n  __int128 v6; // [rsp+60h] [rbp-20h]\n  _BYTE v7[16]; // [rsp+70h] [rbp-10h] BYREF\n  __int128 v8; // [rsp+80h] [rbp+0h]\n  __int128 v9; // [rsp+90h] [rbp+10h]\n  char v10; // [rsp+A0h] [rbp+20h]\n  __int128 v11; // [rsp+B0h] [rbp+30h] BYREF\n  __int128 v12; // [rsp+C0h] [rbp+40h]\n  _BYTE v13[16]; // [rsp+D0h] [rbp+50h] BYREF\n  __int128 v14; // [rsp+E0h] [rbp+60h]\n  __int128 v15; // [rsp+F0h] [rbp+70h]\n  _BYTE v16[16]; // [rsp+100h] [rbp+80h] BYREF\n  __int128 v17; // [rsp+110h] [rbp+90h]\n  __int128 v18; // [rsp+120h] [rbp+A0h]\n  char v19; // [rsp+130h] [rbp+B0h]\n  _BYTE v20[16]; // [rsp+138h] [rbp+B8h] BYREF\n  __int64 v21; // [rsp+148h] [rbp+C8h]\n\n  v21 = -2; /*0x140e17c02*/\n  sub_140E014E0(&v11); /*0x140e17c14*/\n  v10 = 0; /*0x140e17c20*/\n  if ( v19 == 1 ) /*0x140e17c2b*/\n  {\n    v3[1] = v12; /*0x140e17c39*/\n    v3[0] = v11; /*0x140e17c3d*/\n    *(_QWORD *)&v12 = 0; /*0x140e17c41*/\n    *((_QWORD *)&v12 + 1) = 15; /*0x140e17c49*/\n    LOBYTE(v11) = 0; /*0x140e17c51*/\n    sub_140001920(v4, v13); /*0x140e17c5d*/\n    v5 = v14; /*0x140e17c6a*/\n    v6 = v15; /*0x140e17c6e*/\n    *(_QWORD *)&v15 = 0; /*0x140e17c72*/\n    *((_QWORD *)&v15 + 1) = 15; /*0x140e17c7a*/\n    LOBYTE(v14) = 0; /*0x140e17c82*/\n    sub_140001920(v7, v16); /*0x140e17c91*/\n    v8 = v17; /*0x140e17ca4*/\n    v9 = v18; /*0x140e17ca8*/\n    *(_QWORD *)&v18 = 0; /*0x140e17cac*/\n    *((_QWORD *)&v18 + 1) = 15; /*0x140e17cb7*/\n    LOBYTE(v17) = 0; /*0x140e17cc2*/\n    v10 = 1; /*0x140e17cc9*/\n  }\n  sub_140E17AB0(a1, v3, v20); /*0x140e17cd7*/\n  sub_1400010E0(v20); /*0x140e17ce0*/\n  if ( v19 == 1 ) /*0x140e17cec*/\n    sub_140E48E90(&v11); /*0x140e17cf2*/\n  return a1; /*0x140e17cfa*/\n}",
  "refs": [
    {
      "addr": "0x140e014e0",
      "name": "sub_140E014E0"
    },
    {
      "addr": "0x140001920",
      "name": "sub_140001920"
    },
    {
      "addr": "0x140e17ab0",
      "name": "sub_140E17AB0"
    },
    {
      "addr": "0x1400010e0",
      "name": "sub_1400010E0"
    },
    {
      "addr": "0x140e48e90",
      "name": "sub_140E48E90"
    }
  ]
}
```
