# NetherNet function 0x142370DF0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm important layout/control flow with assembly.

```json
{
  "addr": "0x142370DF0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_142370DF0(__int64 a1, __int64 a2, __int64 a3, __int64 a4, __int64 a5)\n{\n  void (__fastcall *v8)(int, __int64); // rax\n  __int64 v9; // rcx\n  void (__fastcall *v10)(__int64); // rax\n  __int64 v11; // rax\n  void (__fastcall *v12)(int, __int64); // rcx\n  __int64 v13; // r14\n  __int128 v15; // [rsp+30h] [rbp-50h] BYREF\n  __int64 v16; // [rsp+40h] [rbp-40h]\n  __int64 v17; // [rsp+48h] [rbp-38h]\n  __int128 v18; // [rsp+50h] [rbp-30h] BYREF\n  __int64 v19; // [rsp+60h] [rbp-20h]\n  __int64 v20; // [rsp+68h] [rbp-18h]\n  __int64 v21; // [rsp+70h] [rbp-10h]\n  __int64 v22; // [rsp+78h] [rbp-8h]\n\n  v22 = -2; /*0x142370e05*/\n  v8 = *(void (__fastcall **)(int, __int64))(a3 + 56); /*0x142370e16*/\n  if ( v8 ) /*0x142370e1d*/\n  {\n    v9 = *(_QWORD *)(a3 + 48); /*0x142370e1f*/\n    if ( v9 ) /*0x142370e26*/\n      return (*(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64))(***(_QWORD ***)(v9 + 104) + 56LL))( /*0x142370e26*/\n               **(_QWORD **)(v9 + 104),\n               a2,\n               a3,\n               a4,\n               a5);\n    goto LABEL_12; /*0x142370e26*/\n  }\n  v10 = *(void (__fastcall **)(__int64))(a3 + 24); /*0x142370e31*/\n  if ( v10 ) /*0x142370e38*/\n    v10(a3); /*0x142370e3d*/\n  *(_QWORD *)(a3 + 16) = sub_142371040; /*0x142370e4a*/\n  *(_DWORD *)(a3 + 32) = -354619274; /*0x142370e4e*/\n  *(_QWORD *)(a3 + 24) = sub_141FBCD70; /*0x142370e5c*/\n  *(_BYTE *)(a3 + 36) = 1; /*0x142370e60*/\n  v11 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 128); /*0x142370e77*/\n  if ( !v11 ) /*0x142370e80*/\n  {\n    sub_141320A60(128); /*0x142370f56*/\n    v11 = 0; /*0x142370f5b*/\n  }\n  v21 = v11; /*0x142370e86*/\n  v15 = 0; /*0x142370e8d*/\n  v16 = 0; /*0x142370e91*/\n  v17 = 15; /*0x142370e99*/\n  v18 = 0; /*0x142370ea1*/\n  v19 = 0; /*0x142370ea5*/\n  v20 = 15; /*0x142370ead*/\n  sub_142319A80(v11, (size_t *)&v18, (size_t *)&v15); /*0x142370ec0*/\n  *(_QWORD *)a3 = v21; /*0x142370eca*/\n  v12 = *(void (__fastcall **)(int, __int64))(a3 + 56); /*0x142370ecd*/\n  v8 = sub_142371020; /*0x142370ed1*/\n  *(_QWORD *)(a3 + 56) = sub_142371020; /*0x142370ed8*/\n  if ( v12 == sub_142371020 ) /*0x142370edf*/\n    v9 = *(_QWORD *)(a3 + 48); /*0x142370ee1*/\n  else\n    v9 = 0; /*0x142370ee7*/\n  *(_QWORD *)(a3 + 48) = v9; /*0x142370ee9*/\n  if ( !v9 ) /*0x142370ef0*/\n  {\nLABEL_12:\n    v13 = *(_QWORD *)(a3 + 40); /*0x142370ef2*/\n    ((void (__fastcall *)(_QWORD, __int64, _QWORD))v8)(0, a3, 0); /*0x142370efe*/\n    v9 = *(_QWORD *)(a3 + 48); /*0x142370f05*/\n    if ( !v9 ) /*0x142370f0c*/\n      v9 = sub_14092B250(v13); /*0x142370f16*/\n  }\n  return (*(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64))(***(_QWORD ***)(v9 + 104) + 56LL))( /*0x142370f40*/\n           **(_QWORD **)(v9 + 104),\n           a2,\n           a3,\n           a4,\n           a5);\n}",
  "refs": [
    {
      "addr": "0x142371040",
      "name": "sub_142371040"
    },
    {
      "addr": "0x141fbcd70",
      "name": "sub_141FBCD70"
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
      "addr": "0x142319a80",
      "name": "sub_142319A80"
    },
    {
      "addr": "0x142371020",
      "name": "sub_142371020"
    },
    {
      "addr": "0x14092b250",
      "name": "sub_14092B250"
    }
  ]
}
```
