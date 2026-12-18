# NetherNet function 0x1423713F0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; verify significant claims in assembly.

```json
{
  "addr": "0x1423713F0",
  "code": "__int64 *__fastcall sub_1423713F0(_QWORD *a1)\n{\n  int v1; // edx\n  __int64 v2; // r9\n  __int64 v3; // r8\n  __int64 *result; // rax\n  __int64 v5; // r9\n  __int64 v6; // r10\n  __int64 v7; // rdx\n  _QWORD *v8; // rsi\n\n  if ( dword_1539CB420 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142371414*/\n                                   + 4LL) )\n  {\n    v8 = a1; /*0x142371483*/\n    sub_1500BE3C0(&dword_1539CB420); /*0x142371489*/\n    a1 = v8; /*0x14237148e*/\n    if ( dword_1539CB420 == -1 ) /*0x142371498*/\n    {\n      sub_1423714D0(&qword_1539CB3A0); /*0x1423714a5*/\n      atexit(sub_142371610); /*0x1423714b1*/\n      Init_thread_footer(&dword_1539CB420); /*0x1423714bd*/\n      a1 = v8; /*0x1423714c2*/\n    }\n  }\n  v1 = *(_DWORD *)(qword_1539CB3A0 + 4); /*0x14237141d*/\n  v2 = *a1 + 8LL * (v1 & ((unsigned int)((a1[1] - *a1) >> 3) - 1)); /*0x142371434*/\n  v3 = a1[4]; /*0x142371438*/\n  result = &qword_1539CB3A0; /*0x14237143c*/\n  while ( 1 ) /*0x142371450*/\n  {\n    v5 = *(_QWORD *)v2; /*0x142371450*/\n    if ( v5 == -1 ) /*0x142371457*/\n      break; /*0x142371457*/\n    v6 = 3 * v5; /*0x142371459*/\n    v2 = v3 + 24 * v5; /*0x14237145d*/\n    if ( *(_DWORD *)(v2 + 8) == v1 ) /*0x142371466*/\n    {\n      v7 = v3 + 8 * v6; /*0x142371468*/\n      if ( a1[5] != v7 ) /*0x142371470*/\n        return *(__int64 **)(v7 + 16); /*0x142371472*/\n      return result; /*0x142371472*/\n    }\n  }\n  return result; /*0x142371476*/\n}",
  "refs": [
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x1539cb420",
      "name": "dword_1539CB420"
    },
    {
      "addr": "0x1423714d0",
      "name": "sub_1423714D0"
    },
    {
      "addr": "0x1539cb3a0",
      "name": "qword_1539CB3A0"
    },
    {
      "addr": "0x1500bae50",
      "name": "atexit"
    },
    {
      "addr": "0x142371610",
      "name": "sub_142371610"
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
