# Existing sender evidence navigation snapshot

Retained source: delivery-function-143fdaa70.md. Read-only source capture reused 2026-12-18.

```json
{
  "addr": "0x143FDAA70",
  "code": "__int64 __fastcall sub_143FDAA70(__int64 a1, __int64 a2)\n{\n  _BYTE *v3; // rax\n  __int64 perf_frequency; // rdi\n  __int64 result; // rax\n  __int64 v6; // rdx\n  __int64 v7; // kr00_8\n  __int64 v8; // rax\n  __int64 v9; // rdx\n  __int64 v10; // rt2\n  __int64 v11; // rcx\n  __int64 v12; // rax\n  __int64 v13; // rdx\n\n  v3 = *(_BYTE **)(a1 + 8); /*0x143fdaa79*/\n  if ( v3 && !*v3 ) /*0x143fdaa82*/\n    *(_DWORD *)qword_1539C6280 = -559038242; /*0x143fdaa8e*/\n  *(_QWORD *)(a2 + 512) = *(_QWORD *)(a1 + 24); /*0x143fdaa98*/\n  perf_frequency = Query_perf_frequency(); /*0x143fdaaa4*/\n  result = Query_perf_counter(); /*0x143fdaaa7*/\n  if ( perf_frequency == 24000000 ) /*0x143fdaab3*/\n  {\n    v7 = result; /*0x143fdaad7*/\n    result = 1000000000 * (result / 24000000); /*0x143fdab02*/\n    v6 = result + 1000000000 * (v7 % 24000000) / 24000000; /*0x143fdab1a*/\n  }\n  else if ( perf_frequency == 10000000 ) /*0x143fdaabc*/\n  {\n    v6 = 100 * result; /*0x143fdaabe*/\n  }\n  else\n  {\n    if ( (perf_frequency | (unsigned __int64)result) >> 32 ) /*0x143fdab25*/\n    {\n      v10 = result % perf_frequency; /*0x143fdab2d*/\n      v8 = result / perf_frequency; /*0x143fdab2d*/\n      v9 = v10; /*0x143fdab2d*/\n    }\n    else\n    {\n      v9 = (unsigned int)result % (unsigned int)perf_frequency; /*0x143fdab34*/\n      v8 = (unsigned int)result / (unsigned int)perf_frequency; /*0x143fdab34*/\n    }\n    v11 = 1000000000 * v8; /*0x143fdab36*/\n    v12 = 1000000000 * v9; /*0x143fdab3d*/\n    if ( (perf_frequency | (unsigned __int64)(1000000000 * v9)) >> 32 ) /*0x143fdab4a*/\n    {\n      result = v12 / perf_frequency; /*0x143fdab52*/\n      v13 = result; /*0x143fdab55*/\n    }\n    else\n    {\n      result = (unsigned int)v12 / (unsigned int)perf_frequency; /*0x143fdab5c*/\n      v13 = (unsigned int)result; /*0x143fdab5e*/\n    }\n    v6 = v11 + v13; /*0x143fdab60*/\n  }\n  *(_QWORD *)(a2 + 832) = v6; /*0x143fdab63*/\n  *(_BYTE *)(a2 + 476) = 1; /*0x143fdab6a*/\n  *(_BYTE *)(a2 + 144) = 5; /*0x143fdab71*/\n  return result; /*0x143fdab78*/\n}",
  "refs": [
    {
      "addr": "0x1539c6280",
      "name": "qword_1539C6280"
    },
    {
      "addr": "0x1500ca9b0",
      "name": "_Query_perf_frequency"
    },
    {
      "addr": "0x1500ca9c0",
      "name": "_Query_perf_counter"
    }
  ]
}
```
