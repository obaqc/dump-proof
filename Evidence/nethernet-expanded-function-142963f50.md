# NetherNet function 0x142963F50

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142963F50",
  "code": "__int64 __fastcall sub_142963F50(__int64 a1, __int64 *a2, __int64 a3)\n{\n  __int64 v3; // rax\n  char v4; // dl\n\n  v3 = *a2; /*0x142963f54*/\n  v4 = *((_BYTE *)a2 + 16); /*0x142963f57*/\n  *(_DWORD *)a1 = 131104; /*0x142963f5b*/\n  if ( v4 != 1 ) /*0x142963f64*/\n  {\n    *(_DWORD *)qword_1539D6320 = -559038242; /*0x142963faa*/\n    goto LABEL_6; /*0x142963faa*/\n  }\n  *(_QWORD *)(a1 + 4) = v3; /*0x142963f66*/\n  *(_QWORD *)(a1 + 12) = 1; /*0x142963f6a*/\n  if ( *(_BYTE *)(a3 + 16) != 1 ) /*0x142963f77*/\n  {\n    *(_DWORD *)qword_1539D6320 = -559038242; /*0x142963f80*/\n    if ( *(_BYTE *)(a3 + 16) != 1 ) /*0x142963f8b*/\nLABEL_6:\n      sub_1408D2AB0(a1); /*0x142963fb0*/\n  }\n  *(_QWORD *)(a1 + 20) = *(_QWORD *)a3; /*0x142963f90*/\n  *(_DWORD *)(a1 + 28) = 0; /*0x142963f94*/\n  return a1; /*0x142963f9e*/\n}",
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
