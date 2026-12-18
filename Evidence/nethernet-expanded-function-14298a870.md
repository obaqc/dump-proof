# NetherNet function 0x14298A870

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; check important operations against assembly.

```json
{
  "addr": "0x14298A870",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_14298A870(__int64 a1, char a2, const void *a3, size_t a4, int a5)\n{\n  __int64 v9; // rcx\n  _BYTE v11[24]; // [rsp+28h] [rbp-48h] BYREF\n  _BYTE v12[24]; // [rsp+40h] [rbp-30h] BYREF\n  __int64 v13; // [rsp+58h] [rbp-18h] BYREF\n  __int64 v14; // [rsp+60h] [rbp-10h]\n  __int64 v15; // [rsp+70h] [rbp+0h]\n\n  v15 = -2; /*0x14298a881*/\n  sub_14007B660(&v13, a4 + 1); /*0x14298a8a0*/\n  sub_14007BA20(&v13, *(_QWORD *)(v13 + 8) - v14); /*0x14298a8b4*/\n  *(_BYTE *)(*(_QWORD *)(v13 + 16) + v14) = a2; /*0x14298a8c6*/\n  if ( v13 ) /*0x14298a8d1*/\n  {\n    sub_14007BA20(&v13, *(_QWORD *)(v13 + 8) - v14); /*0x14298a8df*/\n    v9 = v14 + *(_QWORD *)(v13 + 16); /*0x14298a8ed*/\n  }\n  else\n  {\n    v9 = 0; /*0x14298a8f3*/\n  }\n  memcpy((void *)(v9 + 1), a3, a4); /*0x14298a902*/\n  if ( a5 ) /*0x14298a90a*/\n  {\n    if ( a5 == 1 ) /*0x14298a910*/\n    {\n      sub_14007B630(v11, &v13); /*0x14298a924*/\n      sub_14298A9B0(a1 + 280, v11); /*0x14298a930*/\n    }\n  }\n  else\n  {\n    sub_14007B630(v12, &v13); /*0x14298a94a*/\n    sub_14298A9B0(a1 + 528, v12); /*0x14298a956*/\n  }\n  return sub_14007B7D0(&v13); /*0x14298a966*/\n}",
  "refs": [
    {
      "addr": "0x14007b660",
      "name": "sub_14007B660"
    },
    {
      "addr": "0x14007ba20",
      "name": "sub_14007BA20"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x14007b630",
      "name": "sub_14007B630"
    },
    {
      "addr": "0x14298a9b0",
      "name": "sub_14298A9B0"
    },
    {
      "addr": "0x14007b7d0",
      "name": "sub_14007B7D0"
    }
  ]
}
```
