# Network packetization callee investigation

Windows Client 26.70.i64; AMD64; session ab1c78d6. Check truncation markers; caller relationship is not handler identification.

```json
{
  "addr": "0x142B6FC90",
  "code": "void __fastcall sub_142B6FC90(__int64 a1, __int64 a2, int a3)\n{\n  __int64 v3; // r14\n  __int64 v4; // r15\n  int v7; // ebp\n  __int64 v8; // r15\n  __int64 v9; // r12\n  __int64 v10; // rsi\n  __int64 perf_frequency; // rdi\n  __int64 perf_counter; // rax\n  __int64 v13; // rax\n  __int64 v14; // rax\n  __int64 v15; // rdx\n  __int64 v16; // rt2\n  __int64 v17; // rcx\n  __int64 v18; // rax\n  __int64 v19; // rax\n\n  v3 = *(_QWORD *)(a1 + 192); /*0x142b6fc9e*/\n  v4 = *(_QWORD *)(a1 + 200) - v3; /*0x142b6fcac*/\n  if ( v4 ) /*0x142b6fcaf*/\n  {\n    v7 = *(_DWORD *)(a2 + 168); /*0x142b6fcbb*/\n    v8 = v4 >> 3; /*0x142b6fcc1*/\n    v9 = 0; /*0x142b6fcc5*/\n    while ( 1 ) /*0x142b6fcdc*/\n    {\n      v10 = *(_QWORD *)(v3 + 8 * v9); /*0x142b6fcdc*/\n      if ( *(_DWORD *)(v10 + 168) == v7 ) /*0x142b6fce6*/\n      {\n        if ( (unsigned __int8)sub_142B644A0(*(_QWORD *)(v3 + 8 * v9), a2) ) /*0x142b6fcee*/\n          break; /*0x142b6fcee*/\n      }\n      if ( v8 == ++v9 ) /*0x142b6fcd6*/\n        return; /*0x142b6fcd6*/\n    }\n    *(_BYTE *)(v10 + 409) = 1; /*0x142b6fcf7*/\n    *(_DWORD *)(v10 + 412) = a3; /*0x142b6fcfe*/\n    perf_frequency = Query_perf_frequency(); /*0x142b6fd09*/\n    perf_counter = Query_perf_counter(); /*0x142b6fd0c*/\n    if ( perf_frequency == 24000000 ) /*0x142b6fd18*/\n    {\n      v13 = 1000000000 * (perf_counter / 24000000) + 1000000000 * (perf_counter % 24000000) / 24000000; /*0x142b6fd82*/\n    }\n    else if ( perf_frequency == 10000000 ) /*0x142b6fd21*/\n    {\n      v13 = 100 * perf_counter; /*0x142b6fd23*/\n    }\n    else\n    {\n      if ( (perf_frequency | (unsigned __int64)perf_counter) >> 32 ) /*0x142b6fd8d*/\n      {\n        v16 = perf_counter % perf_frequency; /*0x142b6fd95*/\n        v14 = perf_counter / perf_frequency; /*0x142b6fd95*/\n        v15 = v16; /*0x142b6fd95*/\n      }\n      else\n      {\n        v15 = (unsigned int)perf_counter % (unsigned int)perf_frequency; /*0x142b6fd9c*/\n        v14 = (unsigned int)perf_counter / (unsigned int)perf_frequency; /*0x142b6fd9c*/\n      }\n      v17 = 1000000000 * v14; /*0x142b6fd9e*/\n      v18 = 1000000000 * v15; /*0x142b6fda5*/\n      if ( (perf_frequency | (unsigned __int64)(1000000000 * v15)) >> 32 ) /*0x142b6fdb2*/\n        v19 = v18 / perf_frequency; /*0x142b6fdba*/\n      else\n        v19 = (unsigned int)v18 / (unsigned int)perf_frequency; /*0x142b6fdc1*/\n      v13 = v17 + v19; /*0x142b6fdc3*/\n    }\n    *(_QWORD *)(v10 + 304) = v13; /*0x142b6fdc6*/\n  }\n}",
  "refs": [
    {
      "addr": "0x142b644a0",
      "name": "sub_142B644A0"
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
