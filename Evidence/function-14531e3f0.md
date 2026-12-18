# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x14531E3F0",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_14531E3F0(__int64 a1, __int64 a2)\n{\n  _QWORD *v2; // rbx\n  __int64 v4; // rdi\n  void (__fastcall *v5)(_QWORD, _QWORD *, _QWORD); // rax\n  __int64 v6; // rdx\n  __int64 v7; // rcx\n  __int64 v8; // rax\n  __int64 v9; // rbx\n  _OWORD *v10; // rdi\n  __int128 v11; // xmm0\n  void (__fastcall *v12)(_QWORD *); // rax\n  __int128 v14; // [rsp+20h] [rbp-30h] BYREF\n  __int128 v15; // [rsp+30h] [rbp-20h]\n  _QWORD *v16; // [rsp+48h] [rbp-8h]\n  __int64 v17; // [rsp+50h] [rbp+0h]\n\n  v17 = -2; /*0x14531e3fd*/\n  v2 = (_QWORD *)a2; /*0x14531e405*/\n  v4 = a2; /*0x14531e419*/\n  if ( *(_BYTE *)(a2 + 36) != 2 ) /*0x14531e41c*/\n    v4 = *(_QWORD *)a2; /*0x14531e41e*/\n  if ( v4 != 0 && *(_DWORD *)(a2 + 32) == 119407312 ) /*0x14531e412*/\n    goto LABEL_8; /*0x14531e42b*/\n  v5 = *(void (__fastcall **)(_QWORD, _QWORD *, _QWORD))(a2 + 56); /*0x14531e42d*/\n  if ( !v5 ) /*0x14531e434*/\n    goto LABEL_10; /*0x14531e434*/\n  v6 = *(_QWORD *)(a2 + 48); /*0x14531e436*/\n  if ( !v6 ) /*0x14531e43d*/\n  {\n    v16 = v2; /*0x14531e441*/\n    v5(0, v2, 0); /*0x14531e44b*/\n    v6 = v2[6]; /*0x14531e456*/\n  }\n  v4 = sub_14092BB00(v2[5], v6, 119407312, v4); /*0x14531e46c*/\n  if ( v4 ) /*0x14531e472*/\n  {\nLABEL_8:\n    v16 = v2; /*0x14531e474*/\n    v7 = *(_QWORD *)(v4 + 8); /*0x14531e478*/\n    if ( v7 ) /*0x14531e47f*/\n    {\n      sub_140E01A50(v7, (__int64)&v14); /*0x14531e485*/\n    }\n    else\n    {\n      *(_QWORD *)&v15 = 0; /*0x14531e4c6*/\n      *((_QWORD *)&v15 + 1) = 15; /*0x14531e4ce*/\n      v14 = *(_OWORD *)String; /*0x14531e4dd*/\n    }\n    v9 = v16[5]; /*0x14531e4e5*/\n    *(_QWORD *)(a1 + 16) = &sub_1409B1200; /*0x14531e4f0*/\n    *(_DWORD *)(a1 + 32) = 1921540822; /*0x14531e4f4*/\n    *(_QWORD *)(a1 + 24) = sub_1409B1410; /*0x14531e502*/\n    *(_BYTE *)(a1 + 36) = 1; /*0x14531e506*/\n    v10 = (_OWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14531e524*/\n                      off_1538E3BF8[0],\n                      32);\n    if ( !v10 ) /*0x14531e52a*/\n      sub_141320A60(32); /*0x14531e57d*/\n    v11 = v14; /*0x14531e52c*/\n    v10[1] = v15; /*0x14531e534*/\n    *v10 = v11; /*0x14531e538*/\n    *(_QWORD *)a1 = v10; /*0x14531e53b*/\n    *(_QWORD *)(a1 + 40) = v9; /*0x14531e53e*/\n    *(_QWORD *)(a1 + 48) = 0; /*0x14531e542*/\n    *(_QWORD *)(a1 + 56) = sub_1409B11E0; /*0x14531e551*/\n    v2 = v16; /*0x14531e555*/\n  }\n  else\n  {\nLABEL_10:\n    v8 = v2[5]; /*0x14531e48d*/\n    *(_QWORD *)(a1 + 16) = sub_14092A700; /*0x14531e498*/\n    *(_DWORD *)(a1 + 32) = 1219850847; /*0x14531e49c*/\n    *(_QWORD *)(a1 + 24) = 0; /*0x14531e4a3*/\n    *(_BYTE *)(a1 + 36) = 0; /*0x14531e4ab*/\n    *(_QWORD *)a1 = 0; /*0x14531e4af*/\n    *(_QWORD *)(a1 + 40) = v8; /*0x14531e4b6*/\n    *(_OWORD *)(a1 + 48) = 0; /*0x14531e4bd*/\n  }\n  v12 = (void (__fastcall *)(_QWORD *))v2[3]; /*0x14531e559*/\n  if ( v12 ) /*0x14531e560*/\n    v12(v2); /*0x14531e565*/\n  return a1; /*0x14531e56f*/\n}",
  "refs": [
    {
      "addr": "0x14092bb00",
      "name": "sub_14092BB00"
    },
    {
      "addr": "0x140e01a50",
      "name": "sub_140E01A50"
    },
    {
      "addr": "0x1503087c0",
      "name": "String"
    },
    {
      "addr": "0x1409b1200",
      "name": "sub_1409B1200"
    },
    {
      "addr": "0x1409b1410",
      "name": "sub_1409B1410"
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
      "addr": "0x1409b11e0",
      "name": "sub_1409B11E0"
    },
    {
      "addr": "0x14092a700",
      "name": "sub_14092A700"
    }
  ]
}
```
