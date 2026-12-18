# NetherNet function 0x14296A6A0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm important layout/control flow with assembly.

```json
{
  "addr": "0x14296A6A0",
  "code": "_QWORD *__fastcall sub_14296A6A0(__int64 a1, _QWORD *a2)\n{\n  unsigned __int64 v3; // rax\n  unsigned __int64 v4; // rcx\n  unsigned __int64 v5; // rcx\n  __int64 v6; // r9\n  bool v7; // cc\n  signed __int64 v8; // rdi\n  __int64 v9; // rax\n  _QWORD *v10; // rbx\n  void *v11; // r14\n  __int64 v12; // rdx\n  __int64 v13; // rcx\n  _QWORD v15[5]; // [rsp+28h] [rbp-B0h] BYREF\n  _DWORD v16[16]; // [rsp+50h] [rbp-88h] BYREF\n  _DWORD v17[18]; // [rsp+90h] [rbp-48h] BYREF\n\n  if ( *(unsigned __int8 *)(a1 + 16) > 1u ) /*0x14296a6b6*/\n  {\n    if ( *(_BYTE *)(a1 + 16) != 2 ) /*0x14296a6de*/\n      sub_1408D2AB0(a1); /*0x14296a86f*/\n    v3 = *(_QWORD *)a1; /*0x14296a6e4*/\n    v4 = *(_QWORD *)(a1 + 8); /*0x14296a6e7*/\n    v16[0] = HIDWORD(v3); /*0x14296a708*/\n    v16[4] = WORD1(v3); /*0x14296a70c*/\n    v16[8] = (unsigned __int16)v3; /*0x14296a711*/\n    v16[12] = HIWORD(v4); /*0x14296a716*/\n    v17[0] = v4 >> 16; /*0x14296a71d*/\n    v17[4] = (unsigned __int16)v4; /*0x14296a725*/\n    v15[0] = 1188114; /*0x14296a72c*/\n    v15[1] = v16; /*0x14296a73a*/\n    v15[3] = \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}\"; /*0x14296a746*/\n    v15[4] = 40; /*0x14296a74b*/\n    sub_140005C70(a2); /*0x14296a761*/\n  }\n  else if ( *(_BYTE *)(a1 + 16) ) /*0x14296a6af*/\n  {\n    v5 = *(_QWORD *)a1; /*0x14296a76b*/\n    v6 = 0; /*0x14296a776*/\n    do /*0x14296a7bc*/\n    {\n      *((_BYTE *)&v16[15] + v6-- + 3) = (v5 % 0xA) | 0x30; /*0x14296a7aa*/\n      v7 = v5 <= 9; /*0x14296a7b5*/\n      v5 /= 0xAu; /*0x14296a7b9*/\n    }\n    while ( !v7 ); /*0x14296a7bc*/\n    v8 = -v6; /*0x14296a7c1*/\n    if ( -v6 < 21 ) /*0x14296a7c8*/\n    {\n      v10 = v15; /*0x14296a7e1*/\n      memmove(v15, (char *)v17 + v6, -v6); /*0x14296a7ef*/\n      *(_OWORD *)a2 = 0; /*0x14296a7f7*/\n      if ( v8 < 0 ) /*0x14296a7fd*/\n        unknown_libname_5(v13, v12); /*0x14296a874*/\n      if ( (unsigned __int64)v8 >= 0x10 ) /*0x14296a803*/\n      {\n        v11 = (void *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14296a828*/\n                        off_1538E3BF8[0],\n                        32);\n        if ( !v11 ) /*0x14296a82e*/\n          sub_141320A60(32); /*0x14296a868*/\n        *a2 = v11; /*0x14296a830*/\n        v9 = 31; /*0x14296a833*/\n      }\n      else\n      {\n        v9 = 15; /*0x14296a805*/\n        v11 = a2; /*0x14296a80a*/\n      }\n    }\n    else\n    {\n      *(_OWORD *)a2 = 0; /*0x14296a7cd*/\n      v9 = 15; /*0x14296a7d0*/\n      v8 = 0; /*0x14296a7d5*/\n      v10 = nullptr; /*0x14296a7d7*/\n      v11 = a2; /*0x14296a7d9*/\n    }\n    a2[2] = v8; /*0x14296a838*/\n    a2[3] = v9; /*0x14296a83c*/\n    memcpy(v11, v10, v8); /*0x14296a849*/\n    *((_BYTE *)v11 + v8) = 0; /*0x14296a84e*/\n  }\n  else\n  {\n    *(_OWORD *)a2 = 0; /*0x14296a6c3*/\n    a2[2] = 0; /*0x14296a6c6*/\n    a2[3] = 15; /*0x14296a6ce*/\n  }\n  return a2; /*0x14296a856*/\n}",
  "refs": [
    {
      "addr": "0x1408d2ab0",
      "name": "sub_1408D2AB0"
    },
    {
      "addr": "0x1507e11d0",
      "name": "a08x04x04x04x08",
      "string": "{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}"
    },
    {
      "addr": "0x140005c70",
      "name": "sub_140005C70"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1408aa060",
      "name": "unknown_libname_5"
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
      "addr": "0x1500cbf30",
      "name": "memcpy"
    }
  ]
}
```
