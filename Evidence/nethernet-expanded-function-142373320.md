# NetherNet function 0x142373320

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; check important operations against assembly.

```json
{
  "addr": "0x142373320",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_1423731A0(__int64 a1)\n{\n  __int64 v2; // rax\n  __int64 v3; // rcx\n  __int64 result; // rax\n  __int64 v5; // rcx\n  __int128 v6; // [rsp+30h] [rbp-50h] BYREF\n  __int64 v7; // [rsp+40h] [rbp-40h]\n  unsigned __int64 v8; // [rsp+48h] [rbp-38h]\n  __int128 v9; // [rsp+50h] [rbp-30h] BYREF\n  __int64 v10; // [rsp+60h] [rbp-20h]\n  unsigned __int64 v11; // [rsp+68h] [rbp-18h]\n  __int64 v12; // [rsp+70h] [rbp-10h]\n  __int64 v13; // [rsp+78h] [rbp-8h]\n\n  v13 = -2; /*0x1423731b2*/\n  *(_QWORD *)(a1 + 16) = &sub_142373340; /*0x1423731c4*/\n  *(_DWORD *)(a1 + 32) = 1256482372; /*0x1423731c8*/\n  *(_QWORD *)(a1 + 24) = sub_142373510; /*0x1423731d6*/\n  *(_BYTE *)(a1 + 36) = 1; /*0x1423731da*/\n  v2 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 192); /*0x1423731f1*/\n  if ( !v2 ) /*0x1423731fa*/\n  {\n    sub_141320A60(192); /*0x1423732d1*/\n    v2 = 0; /*0x1423732d6*/\n  }\n  v12 = v2; /*0x142373200*/\n  v6 = 0; /*0x142373207*/\n  v7 = 0; /*0x14237320b*/\n  v8 = 15; /*0x142373213*/\n  v9 = 0; /*0x14237321b*/\n  v10 = 0; /*0x14237321f*/\n  v11 = 15; /*0x142373227*/\n  sub_142319CF0(v2, &v9, &v6); /*0x14237323a*/\n  *(_QWORD *)a1 = v12; /*0x142373244*/\n  if ( v11 >= 0x10 ) /*0x14237324f*/\n  {\n    v3 = v9; /*0x142373251*/\n    if ( v11 + 1 >= 0x1000 ) /*0x142373260*/\n    {\n      if ( (unsigned __int64)(v9 - 8 - *(_QWORD *)(v9 - 8)) >= 0x20 ) /*0x142373271*/\n        goto LABEL_14; /*0x142373271*/\n      v3 = *(_QWORD *)(v9 - 8); /*0x14237327a*/\n    }\n    sub_1500BAE10(v3); /*0x14237327d*/\n  }\n  result = v8; /*0x142373282*/\n  if ( v8 < 0x10 ) /*0x14237328a*/\n    return result; /*0x14237328a*/\n  v5 = v6; /*0x14237328c*/\n  if ( v8 + 1 >= 0x1000 ) /*0x14237329b*/\n  {\n    if ( (unsigned __int64)(v6 - 8 - *(_QWORD *)(v6 - 8)) < 0x20 ) /*0x1423732ac*/\n    {\n      v5 = *(_QWORD *)(v6 - 8); /*0x1423732b5*/\n      return sub_1500BAE10(v5); /*0x1423732b5*/\n    }\nLABEL_14:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1423732de*/\n  }\n  return sub_1500BAE10(v5); /*0x1423732be*/\n}",
  "refs": [
    {
      "addr": "0x142373340",
      "name": "sub_142373340"
    },
    {
      "addr": "0x142373510",
      "name": "sub_142373510"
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
      "addr": "0x142319cf0",
      "name": "sub_142319CF0"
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
