# NetherNet function 0x14237F940

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14237F940",
  "code": "__int64 *__fastcall sub_14237F940(_QWORD *a1)\n{\n  int v1; // edx\n  __int64 v2; // r9\n  __int64 v3; // r8\n  __int64 *result; // rax\n  __int64 v5; // r9\n  __int64 v6; // r10\n  __int64 v7; // rdx\n  _QWORD *v8; // rsi\n\n  if ( dword_1539CBE60 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x14237f964*/\n                                   + 4LL) )\n  {\n    v8 = a1; /*0x14237f9d3*/\n    sub_1500BE3C0(&dword_1539CBE60); /*0x14237f9d9*/\n    a1 = v8; /*0x14237f9de*/\n    if ( dword_1539CBE60 == -1 ) /*0x14237f9e8*/\n    {\n      sub_14237FAC0(&qword_1539CBDE0); /*0x14237f9f5*/\n      atexit(sub_14237FC10); /*0x14237fa01*/\n      Init_thread_footer(&dword_1539CBE60); /*0x14237fa0d*/\n      a1 = v8; /*0x14237fa12*/\n    }\n  }\n  v1 = *(_DWORD *)(qword_1539CBDE0 + 4); /*0x14237f96d*/\n  v2 = *a1 + 8LL * (v1 & ((unsigned int)((a1[1] - *a1) >> 3) - 1)); /*0x14237f984*/\n  v3 = a1[4]; /*0x14237f988*/\n  result = &qword_1539CBDE0; /*0x14237f98c*/\n  while ( 1 ) /*0x14237f9a0*/\n  {\n    v5 = *(_QWORD *)v2; /*0x14237f9a0*/\n    if ( v5 == -1 ) /*0x14237f9a7*/\n      break; /*0x14237f9a7*/\n    v6 = 3 * v5; /*0x14237f9a9*/\n    v2 = v3 + 24 * v5; /*0x14237f9ad*/\n    if ( *(_DWORD *)(v2 + 8) == v1 ) /*0x14237f9b6*/\n    {\n      v7 = v3 + 8 * v6; /*0x14237f9b8*/\n      if ( a1[5] != v7 ) /*0x14237f9c0*/\n        return *(__int64 **)(v7 + 16); /*0x14237f9c2*/\n      return result; /*0x14237f9c2*/\n    }\n  }\n  return result; /*0x14237f9c6*/\n}",
  "refs": [
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x1539cbe60",
      "name": "dword_1539CBE60"
    },
    {
      "addr": "0x14237fac0",
      "name": "sub_14237FAC0"
    },
    {
      "addr": "0x1539cbde0",
      "name": "qword_1539CBDE0"
    },
    {
      "addr": "0x1500bae50",
      "name": "atexit"
    },
    {
      "addr": "0x14237fc10",
      "name": "sub_14237FC10"
    },
    {
      "addr": "0x1500be480",
      "name": "_Init_thread_footer"
    },
    {
      "addr": "0x153910ee8",
      "name": "TlsIndex"
    }
  ]
}
```
