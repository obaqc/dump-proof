# NetherNet function 0x14296F7B0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14296F7B0",
  "code": "void __fastcall sub_14296F7B0(_QWORD *a1)\n{\n  __int64 v2; // rcx\n  __int64 *v3; // rsi\n  unsigned __int64 v4; // rax\n  __int64 v5; // rcx\n\n  v2 = a1[4]; /*0x14296f7b9*/\n  if ( v2 ) /*0x14296f7c0*/\n  {\n    if ( (unsigned __int64)(a1[6] - v2) >= 0x1000 ) /*0x14296f7d0*/\n    {\n      if ( (unsigned __int64)(v2 - 8 - *(_QWORD *)(v2 - 8)) >= 0x20 ) /*0x14296f7e1*/\n        goto LABEL_14; /*0x14296f7e1*/\n      v2 = *(_QWORD *)(v2 - 8); /*0x14296f7e7*/\n    }\n    sub_1500BAE10(v2); /*0x14296f7ee*/\n    *((_OWORD *)a1 + 2) = 0; /*0x14296f7f6*/\n    a1[6] = 0; /*0x14296f7f9*/\n  }\n  v3 = (__int64 *)a1[3]; /*0x14296f801*/\n  if ( v3 ) /*0x14296f808*/\n  {\n    v4 = v3[3]; /*0x14296f80a*/\n    if ( v4 < 0x10 ) /*0x14296f812*/\n    {\nLABEL_12:\n      sub_1500BAE10(v3); /*0x14296f844*/\n      return; /*0x14296f852*/\n    }\n    v5 = *v3; /*0x14296f814*/\n    if ( v4 + 1 < 0x1000 ) /*0x14296f822*/\n    {\nLABEL_11:\n      sub_1500BAE10(v5); /*0x14296f83f*/\n      goto LABEL_12; /*0x14296f83f*/\n    }\n    if ( (unsigned __int64)(v5 - 8 - *(_QWORD *)(v5 - 8)) < 0x20 ) /*0x14296f833*/\n    {\n      v5 = *(_QWORD *)(v5 - 8); /*0x14296f83c*/\n      goto LABEL_11; /*0x14296f83c*/\n    }\nLABEL_14:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14296f85e*/\n  }\n}",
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
