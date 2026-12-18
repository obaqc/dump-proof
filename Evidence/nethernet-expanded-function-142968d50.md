# NetherNet function 0x142968D50

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142968D50",
  "code": "unsigned __int64 __fastcall sub_142968D50(_QWORD *a1)\n{\n  __int64 v2; // rcx\n  unsigned __int64 result; // rax\n  __int64 v4; // rcx\n\n  v2 = a1[10]; /*0x142968d59*/\n  if ( v2 ) /*0x142968d60*/\n  {\n    if ( (unsigned __int64)(a1[12] - v2) >= 0x1000 ) /*0x142968d70*/\n    {\n      if ( (unsigned __int64)(v2 - 8 - *(_QWORD *)(v2 - 8)) >= 0x20 ) /*0x142968d81*/\n        goto LABEL_12; /*0x142968d81*/\n      v2 = *(_QWORD *)(v2 - 8); /*0x142968d87*/\n    }\n    sub_1500BAE10(v2); /*0x142968d8e*/\n    *((_OWORD *)a1 + 5) = 0; /*0x142968d96*/\n    a1[12] = 0; /*0x142968d99*/\n  }\n  result = a1[9]; /*0x142968da1*/\n  if ( result >= 0x10 ) /*0x142968da9*/\n  {\n    v4 = a1[6]; /*0x142968dab*/\n    if ( result + 1 < 0x1000 ) /*0x142968dba*/\n    {\nLABEL_10:\n      result = sub_1500BAE10(v4); /*0x142968dd7*/\n      goto LABEL_11; /*0x142968dd7*/\n    }\n    if ( (unsigned __int64)(v4 - 8 - *(_QWORD *)(v4 - 8)) < 0x20 ) /*0x142968dcb*/\n    {\n      v4 = *(_QWORD *)(v4 - 8); /*0x142968dd4*/\n      goto LABEL_10; /*0x142968dd4*/\n    }\nLABEL_12:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142968df7*/\n  }\nLABEL_11:\n  a1[8] = 0; /*0x142968ddc*/\n  a1[9] = 15; /*0x142968de4*/\n  *((_BYTE *)a1 + 48) = 0; /*0x142968dec*/\n  return result; /*0x142968df0*/\n}",
  "refs": [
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
