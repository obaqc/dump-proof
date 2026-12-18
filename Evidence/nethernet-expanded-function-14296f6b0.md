# NetherNet function 0x14296F6B0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14296F6B0",
  "code": "void __fastcall sub_14296F6B0(__int64 **a1)\n{\n  __int64 *v1; // rsi\n  unsigned __int64 v2; // rax\n  __int64 v3; // rcx\n\n  v1 = *a1; /*0x14296f6b5*/\n  if ( *a1 ) /*0x14296f6b5*/\n  {\n    v2 = v1[3]; /*0x14296f6bd*/\n    if ( v2 >= 0x10 ) /*0x14296f6c5*/\n    {\n      v3 = *v1; /*0x14296f6c7*/\n      if ( v2 + 1 >= 0x1000 ) /*0x14296f6d5*/\n      {\n        if ( (unsigned __int64)(v3 - 8 - *(_QWORD *)(v3 - 8)) >= 0x20 ) /*0x14296f6e6*/\n          invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14296f722*/\n        v3 = *(_QWORD *)(v3 - 8); /*0x14296f6ef*/\n      }\n      sub_1500BAE10(v3); /*0x14296f6f2*/\n    }\n    sub_1500BAE10(v1); /*0x14296f704*/\n  }\n}",
  "refs": [
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    }
  ]
}
```
