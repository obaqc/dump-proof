# NetherNet function 0x14298A2E0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14298A2E0",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_14298A2E0(\n        __int64 a1,\n        _QWORD *a2,\n        void (__fastcall ***a3)(__int64, __int64),\n        void (__fastcall ***a4)(__int64, __int64))\n{\n  __int64 v8; // r15\n  __int64 v9; // rax\n  void (__fastcall **v10)(__int64, __int64); // rax\n  void (__fastcall **v11)(__int64, __int64); // rax\n  _QWORD *v12; // r14\n\n  *(_QWORD *)a1 = &off_150270BF0; /*0x14298a310*/\n  v8 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x14298a32d*/\n  if ( !v8 ) /*0x14298a333*/\n    sub_141320A60(24); /*0x14298a4cc*/\n  *(_QWORD *)(v8 + 8) = 0x100000001LL; /*0x14298a343*/\n  *(_QWORD *)v8 = off_150270C00; /*0x14298a34e*/\n  *(_BYTE *)(v8 + 16) = 1; /*0x14298a358*/\n  *(_QWORD *)(a1 + 8) = v8 + 16; /*0x14298a35d*/\n  *(_QWORD *)(a1 + 16) = v8; /*0x14298a361*/\n  *(_QWORD *)a1 = off_1503B4750; /*0x14298a36c*/\n  *(_OWORD *)(a1 + 24) = 0; /*0x14298a372*/\n  v9 = a2[4]; /*0x14298a376*/\n  if ( v9 ) /*0x14298a37d*/\n    _InterlockedIncrement((volatile signed __int32 *)(v9 + 8)); /*0x14298a37f*/\n  *(_QWORD *)(a1 + 24) = a2[3]; /*0x14298a387*/\n  *(_QWORD *)(a1 + 32) = a2[4]; /*0x14298a38f*/\n  *(_QWORD *)(a1 + 40) = a2[5]; /*0x14298a397*/\n  *(_QWORD *)a1 = off_1503B3300; /*0x14298a3a2*/\n  *(_QWORD *)(a1 + 48) = off_1503B3350; /*0x14298a3ac*/\n  *(_OWORD *)(a1 + 56) = 0; /*0x14298a3b0*/\n  if ( *a3 ) /*0x14298a3b4*/\n  {\n    (**a3)((__int64)a3, a1 + 56); /*0x14298a3c6*/\n    v10 = *a3; /*0x14298a3cc*/\n  }\n  else\n  {\n    v10 = nullptr; /*0x14298a3d1*/\n  }\n  *a3 = nullptr; /*0x14298a3d3*/\n  *(_QWORD *)(a1 + 56) = v10; /*0x14298a3da*/\n  *(_OWORD *)(a1 + 120) = 0; /*0x14298a3e1*/\n  if ( *a4 ) /*0x14298a3e5*/\n  {\n    (**a4)((__int64)a4, a1 + 120); /*0x14298a3f7*/\n    v11 = *a4; /*0x14298a3fd*/\n  }\n  else\n  {\n    v11 = nullptr; /*0x14298a402*/\n  }\n  *a4 = nullptr; /*0x14298a404*/\n  *(_QWORD *)(a1 + 120) = v11; /*0x14298a40b*/\n  *(_OWORD *)(a1 + 184) = 0; /*0x14298a40f*/\n  *(_OWORD *)(a1 + 200) = 0; /*0x14298a416*/\n  *(_QWORD *)(a1 + 216) = 0; /*0x14298a41d*/\n  v12 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14298a442*/\n                    off_1538E3BF8[0],\n                    16);\n  if ( !v12 ) /*0x14298a448*/\n    sub_141320A60(16); /*0x14298a4dc*/\n  v12[1] = 0; /*0x14298a455*/\n  *(_QWORD *)(a1 + 184) = v12; /*0x14298a45d*/\n  *v12 = a1 + 184; /*0x14298a464*/\n  *(_DWORD *)(a1 + 224) = 3; /*0x14298a467*/\n  *(_QWORD *)(a1 + 232) = 0; /*0x14298a471*/\n  sub_14007BD50(a1 + 240); /*0x14298a483*/\n  if ( *a3 ) /*0x14298a489*/\n    ((void (__fastcall *)(void (__fastcall ***)(__int64, __int64)))(*a3)[1])(a3); /*0x14298a498*/\n  if ( *a4 ) /*0x14298a49e*/\n    ((void (__fastcall *)(void (__fastcall ***)(__int64, __int64)))(*a4)[1])(a4); /*0x14298a4ad*/\n  return a1; /*0x14298a4b6*/\n}",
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
      "addr": "0x1503b3300",
      "name": "off_1503B3300"
    },
    {
      "addr": "0x1503b3350",
      "name": "off_1503B3350"
    },
    {
      "addr": "0x14007bd50",
      "name": "sub_14007BD50"
    }
  ]
}
```
