# IDA evidence

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x140001560",
  "code": "__int64 __fastcall sub_140001560(__int64 a1, const char *a2)\n{\n  _QWORD *v4; // rdi\n  unsigned int v5; // r15d\n  _BYTE *v6; // rax\n  _BYTE *v7; // r14\n\n  *(_BYTE *)(a1 + 8) = 4; /*0x140001571*/\n  v4 = (_QWORD *)sub_140B9FB50(8); /*0x14000157f*/\n  if ( *((_QWORD *)a2 + 3) >= 0x10u ) /*0x140001587*/\n    a2 = *(const char **)a2; /*0x140001589*/\n  v5 = strlen(a2); /*0x140001594*/\n  v6 = malloc(v5 + 1); /*0x14000159a*/\n  v7 = v6; /*0x1400015a0*/\n  if ( v6 ) /*0x1400015a6*/\n  {\n    memcpy(v6, a2, v5); /*0x1400015b4*/\n    v7[v5] = 0; /*0x1400015b9*/\n  }\n  *v4 = v7; /*0x1400015be*/\n  *(_QWORD *)a1 = v4; /*0x1400015c1*/\n  return a1; /*0x1400015c7*/\n}",
  "refs": [
    {
      "addr": "0x140b9fb50",
      "name": "sub_140B9FB50"
    },
    {
      "addr": "0x1500cc370",
      "name": "strlen"
    },
    {
      "addr": "0x150cccbf0",
      "name": "__imp_malloc"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    }
  ]
}
```
