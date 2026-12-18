# NetherNet function 0x14298A060

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; object bases require verification.

```json
{
  "addr": "0x14298A060",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_14298A060(__int64 a1, _QWORD *a2, void (__fastcall ***a3)(__int64, __int64))\n{\n  __int64 v6; // r14\n  __int64 v7; // rax\n  _QWORD *v8; // r14\n  void (__fastcall **v9)(__int64, __int64); // rax\n  _QWORD v11[8]; // [rsp+60h] [rbp-58h] BYREF\n  _QWORD v12[8]; // [rsp+A0h] [rbp-18h] BYREF\n  _QWORD v13[8]; // [rsp+E0h] [rbp+28h] BYREF\n  _QWORD v14[9]; // [rsp+120h] [rbp+68h] BYREF\n\n  v14[8] = -2; /*0x14298a07c*/\n  *(_QWORD *)a1 = &off_150270BF0; /*0x14298a097*/\n  v6 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x14298a0b4*/\n  if ( !v6 ) /*0x14298a0ba*/\n    sub_141320A60(24); /*0x14298a28b*/\n  *(_QWORD *)(v6 + 8) = 0x100000001LL; /*0x14298a0ca*/\n  *(_QWORD *)v6 = off_150270C00; /*0x14298a0d5*/\n  *(_BYTE *)(v6 + 16) = 1; /*0x14298a0df*/\n  *(_QWORD *)(a1 + 8) = v6 + 16; /*0x14298a0e4*/\n  *(_QWORD *)(a1 + 16) = v6; /*0x14298a0e8*/\n  *(_QWORD *)a1 = off_1503B4750; /*0x14298a0f3*/\n  *(_OWORD *)(a1 + 24) = 0; /*0x14298a0f9*/\n  v7 = a2[4]; /*0x14298a0fd*/\n  if ( v7 ) /*0x14298a104*/\n    _InterlockedIncrement((volatile signed __int32 *)(v7 + 8)); /*0x14298a106*/\n  *(_QWORD *)(a1 + 24) = a2[3]; /*0x14298a10e*/\n  *(_QWORD *)(a1 + 32) = a2[4]; /*0x14298a116*/\n  *(_QWORD *)(a1 + 40) = a2[5]; /*0x14298a11e*/\n  *(_QWORD *)a1 = off_1503B32B0; /*0x14298a129*/\n  *(_QWORD *)(a1 + 48) = 0x3FFFF; /*0x14298a12c*/\n  *(_OWORD *)(a1 + 56) = 0; /*0x14298a138*/\n  *(_OWORD *)(a1 + 72) = 0; /*0x14298a13c*/\n  *(_OWORD *)(a1 + 88) = 0; /*0x14298a140*/\n  *(_OWORD *)(a1 + 104) = 0; /*0x14298a144*/\n  *(_OWORD *)(a1 + 120) = 0; /*0x14298a148*/\n  Mtx_init_in_situ((_Mtx_t)(a1 + 56), 2); /*0x14298a151*/\n  *(_OWORD *)(a1 + 152) = 0; /*0x14298a156*/\n  *(_OWORD *)(a1 + 136) = 0; /*0x14298a15d*/\n  *(_QWORD *)(a1 + 168) = 0; /*0x14298a164*/\n  v8 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14298a189*/\n                   off_1538E3BF8[0],\n                   16);\n  if ( !v8 ) /*0x14298a18f*/\n    sub_141320A60(16); /*0x14298a29b*/\n  v8[1] = 0; /*0x14298a19c*/\n  *(_QWORD *)(a1 + 136) = v8; /*0x14298a1a4*/\n  *v8 = a1 + 136; /*0x14298a1ab*/\n  *(_OWORD *)(a1 + 176) = 0; /*0x14298a1b1*/\n  if ( *a3 ) /*0x14298a1b8*/\n  {\n    (**a3)((__int64)a3, a1 + 176); /*0x14298a1cd*/\n    v9 = *a3; /*0x14298a1d3*/\n  }\n  else\n  {\n    v9 = nullptr; /*0x14298a1d8*/\n  }\n  *a3 = nullptr; /*0x14298a1da*/\n  *(_QWORD *)(a1 + 176) = v9; /*0x14298a1e1*/\n  *(_BYTE *)(a1 + 272) = 0; /*0x14298a1e8*/\n  v11[0] = off_1503B3E98; /*0x14298a1fd*/\n  v11[1] = a1; /*0x14298a201*/\n  v12[0] = off_1503B3E80; /*0x14298a20c*/\n  v12[1] = a1; /*0x14298a210*/\n  sub_14298A2E0(a1 + 280, a2, v12, v11); /*0x14298a21f*/\n  v13[0] = off_1503B3EC8; /*0x14298a22b*/\n  v13[1] = a1; /*0x14298a22f*/\n  v14[0] = off_1503B3EB0; /*0x14298a23a*/\n  v14[1] = a1; /*0x14298a23e*/\n  sub_14298A2E0(a1 + 528, a2, v14, v13); /*0x14298a254*/\n  if ( *a3 ) /*0x14298a259*/\n    ((void (__fastcall *)(void (__fastcall ***)(__int64, __int64)))(*a3)[1])(a3); /*0x14298a268*/\n  return a1; /*0x14298a271*/\n}",
  "refs": [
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
      "addr": "0x1503b4750",
      "name": "off_1503B4750"
    },
    {
      "addr": "0x1503b32b0",
      "name": "off_1503B32B0"
    },
    {
      "addr": "0x1500ca900",
      "name": "_Mtx_init_in_situ"
    },
    {
      "addr": "0x1503b3e98",
      "name": "off_1503B3E98"
    },
    {
      "addr": "0x1503b3e80",
      "name": "off_1503B3E80"
    },
    {
      "addr": "0x14298a2e0",
      "name": "sub_14298A2E0"
    },
    {
      "addr": "0x1503b3ec8",
      "name": "off_1503B3EC8"
    },
    {
      "addr": "0x1503b3eb0",
      "name": "off_1503B3EB0"
    }
  ]
}
```
