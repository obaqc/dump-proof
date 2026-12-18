# NetherNet function 0x14296F620

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14296F620",
  "code": "__int64 **__fastcall sub_14296F620(__int64 **a1, __int64 **a2)\n{\n  __int64 *v3; // rax\n  __int64 *v4; // rdi\n  unsigned __int64 v5; // rax\n  __int64 v6; // rcx\n\n  v3 = *a2; /*0x14296f629*/\n  *a2 = nullptr; /*0x14296f62c*/\n  v4 = *a1; /*0x14296f633*/\n  *a1 = v3; /*0x14296f636*/\n  if ( v4 ) /*0x14296f63c*/\n  {\n    v5 = v4[3]; /*0x14296f63e*/\n    if ( v5 >= 0x10 ) /*0x14296f646*/\n    {\n      v6 = *v4; /*0x14296f648*/\n      if ( v5 + 1 >= 0x1000 ) /*0x14296f656*/\n      {\n        if ( (unsigned __int64)(v6 - 8 - *(_QWORD *)(v6 - 8)) >= 0x20 ) /*0x14296f667*/\n          invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14296f6a2*/\n        v6 = *(_QWORD *)(v6 - 8); /*0x14296f670*/\n      }\n      sub_1500BAE10(v6); /*0x14296f673*/\n    }\n    sub_1500BAE10(v4); /*0x14296f680*/\n  }\n  return a1; /*0x14296f688*/\n}",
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
