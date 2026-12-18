# NetherNet function 0x142371EA0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm significant operations with assembly.

```json
{
  "addr": "0x142371EA0",
  "code": "// Hidden C++ exception states: #wind=4\n_OWORD *__fastcall sub_142371EA0(__int64 a1, _OWORD *a2)\n{\n  char *v3; // rax\n  _BYTE v5[232]; // [rsp+28h] [rbp-58h] BYREF\n  _BYTE v6[272]; // [rsp+110h] [rbp+90h] BYREF\n  _OWORD v7[17]; // [rsp+220h] [rbp+1A0h] BYREF\n  _BYTE v8[272]; // [rsp+338h] [rbp+2B8h] BYREF\n  char v9; // [rsp+448h] [rbp+3C8h]\n  int v10; // [rsp+450h] [rbp+3D0h] BYREF\n  char *v11; // [rsp+458h] [rbp+3D8h]\n  __int64 v12; // [rsp+460h] [rbp+3E0h]\n  __int64 v13; // [rsp+468h] [rbp+3E8h]\n  __int64 v14; // [rsp+470h] [rbp+3F0h]\n  char v15; // [rsp+528h] [rbp+4A8h]\n  char v16; // [rsp+537h] [rbp+4B7h] BYREF\n  __int64 v17; // [rsp+538h] [rbp+4B8h]\n\n  v17 = -2; /*0x142371eb2*/\n  v10 = 104; /*0x142371ec0*/\n  v12 = 0; /*0x142371eca*/\n  v3 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142371ee8*/\n                 off_1538E3BF8[0],\n                 32);\n  if ( !v3 ) /*0x142371ef1*/\n  {\n    sub_141320A60(32); /*0x142372007*/\n    v3 = nullptr; /*0x14237200c*/\n  }\n  v11 = v3; /*0x142371ef7*/\n  v13 = 27; /*0x142371efe*/\n  v14 = 31; /*0x142371f09*/\n  strcpy(v3, \"Error in Json Serialization\"); /*0x142371f26*/\n  v15 = 0; /*0x142371f2d*/\n  sub_142362FE0(v5, &v10); /*0x142371f42*/\n  sub_142367600(v6, v5, &v16); /*0x142371f59*/\n  sub_142364250(v7, v6); /*0x142371f6d*/\n  v9 = 0; /*0x142371f73*/\n  sub_142342BE0(v8, v7); /*0x142371f88*/\n  sub_1423419F0(v7); /*0x142371f95*/\n  sub_1423419F0(v6); /*0x142371fa1*/\n  sub_142373970(v7, v8); /*0x142371fb5*/\n  *a2 = v7[0]; /*0x142371fc2*/\n  if ( v9 == 1 ) /*0x142371fcc*/\n    sub_1400010E0(v8); /*0x142371fd5*/\n  else\n    sub_1423419F0(v8); /*0x142371fe3*/\n  sub_142364390(v5); /*0x142371fec*/\n  return a2; /*0x142371ff4*/\n}",
  "refs": [
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x142362fe0",
      "name": "sub_142362FE0"
    },
    {
      "addr": "0x142367600",
      "name": "sub_142367600"
    },
    {
      "addr": "0x142364250",
      "name": "sub_142364250"
    },
    {
      "addr": "0x142342be0",
      "name": "sub_142342BE0"
    },
    {
      "addr": "0x1423419f0",
      "name": "sub_1423419F0"
    },
    {
      "addr": "0x142373970",
      "name": "sub_142373970"
    },
    {
      "addr": "0x1400010e0",
      "name": "sub_1400010E0"
    },
    {
      "addr": "0x142364390",
      "name": "sub_142364390"
    }
  ]
}
```
