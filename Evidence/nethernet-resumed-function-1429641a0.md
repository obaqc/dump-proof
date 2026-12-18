# NetherNet resumed function-1429641a0

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429641A0",
  "code": "__int64 __fastcall sub_1429641A0(__int64 a1, __int64 *a2, __int64 a3, __int64 a4, __int64 a5)\n{\n  __int64 v5; // rax\n  char v6; // dl\n\n  v5 = *a2; /*0x1429641a4*/\n  v6 = *((_BYTE *)a2 + 16); /*0x1429641a7*/\n  *(_DWORD *)a1 = 262188; /*0x1429641ab*/\n  if ( v6 != 1 ) /*0x1429641b4*/\n  {\n    *(_DWORD *)qword_1539D6320 = -559038242; /*0x142964200*/\n    goto LABEL_6; /*0x142964200*/\n  }\n  *(_QWORD *)(a1 + 4) = v5; /*0x1429641b6*/\n  *(_QWORD *)(a1 + 12) = 1; /*0x1429641ba*/\n  if ( *(_BYTE *)(a3 + 16) != 1 ) /*0x1429641c7*/\n  {\n    *(_DWORD *)qword_1539D6320 = -559038242; /*0x1429641d0*/\n    if ( *(_BYTE *)(a3 + 16) != 1 ) /*0x1429641db*/\nLABEL_6:\n      sub_1408D2AB0(a1); /*0x142964206*/\n  }\n  *(_QWORD *)(a1 + 20) = *(_QWORD *)a3; /*0x1429641e5*/\n  *(_QWORD *)(a1 + 28) = a4; /*0x1429641e9*/\n  *(_QWORD *)(a1 + 36) = a5; /*0x1429641ed*/\n  return a1; /*0x1429641f4*/\n}",
  "refs": [
    {
      "addr": "0x1539d6320",
      "name": "qword_1539D6320"
    },
    {
      "addr": "0x1408d2ab0",
      "name": "sub_1408D2AB0"
    }
  ]
}
```
