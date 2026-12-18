# NetherNet function 0x142976650

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; check important operations against assembly.

```json
{
  "addr": "0x142976650",
  "code": "__int64 __fastcall sub_142976650(__int64 a1, __int64 a2)\n{\n  char *v4; // rbx\n  signed __int64 v5; // r14\n  unsigned __int64 v6; // r15\n  char *v7; // rcx\n  char *v8; // r15\n  __int64 v9; // r8\n  char *v10; // r15\n  __int128 v11; // xmm1\n  __int64 v12; // r12\n  bool v13; // cc\n  unsigned __int64 v14; // r15\n  char *v15; // r14\n  size_t v16; // rbx\n  const void *v17; // r9\n  void *v18; // r14\n  unsigned __int64 v19; // rax\n  __int128 v20; // xmm0\n\n  if ( a1 == a2 ) /*0x142976666*/\n  {\n    *(_DWORD *)(a1 + 32) = *(_DWORD *)(a2 + 32); /*0x142976742*/\n    *(_QWORD *)(a1 + 24) = *(_QWORD *)(a2 + 24); /*0x142976749*/\n    memcpy((void *)(a1 + 64), (const void *)(a2 + 64), 0xADu); /*0x14297675b*/\n    *(_DWORD *)(a1 + 240) = *(_DWORD *)(a2 + 240); /*0x142976766*/\n    *(_BYTE *)(a1 + 244) = *(_BYTE *)(a2 + 244); /*0x142976773*/\n    *(_BYTE *)(a1 + 272) = *(_BYTE *)(a2 + 272); /*0x142976780*/\n    *(_OWORD *)(a1 + 312) = *(_OWORD *)(a2 + 312); /*0x14297678d*/\n    *(_QWORD *)(a1 + 328) = *(_QWORD *)(a2 + 328); /*0x14297679b*/\n    v11 = *(_OWORD *)(a2 + 376); /*0x1429767a9*/\n    *(_OWORD *)(a1 + 360) = *(_OWORD *)(a2 + 360); /*0x1429767b0*/\n    *(_OWORD *)(a1 + 376) = v11; /*0x1429767b7*/\n  }\n  else\n  {\n    sub_1429A0740(a1, *(_QWORD *)a2, 0x4EC4EC4EC4EC4EC5LL * ((__int64)(*(_QWORD *)(a2 + 8) - *(_QWORD *)a2) >> 4)); /*0x14297668b*/\n    *(_DWORD *)(a1 + 32) = *(_DWORD *)(a2 + 32); /*0x142976693*/\n    *(_QWORD *)(a1 + 24) = *(_QWORD *)(a2 + 24); /*0x14297669a*/\n    sub_1429A0D00(a1 + 40, *(_QWORD *)(a2 + 40), (__int64)(*(_QWORD *)(a2 + 48) - *(_QWORD *)(a2 + 40)) >> 3); /*0x1429766b1*/\n    memcpy((void *)(a1 + 64), (const void *)(a2 + 64), 0xADu); /*0x1429766c4*/\n    *(_BYTE *)(a1 + 244) = *(_BYTE *)(a2 + 244); /*0x1429766d0*/\n    *(_DWORD *)(a1 + 240) = *(_DWORD *)(a2 + 240); /*0x1429766dc*/\n    v4 = *(char **)(a2 + 248); /*0x1429766e2*/\n    v5 = *(_QWORD *)(a2 + 256) - (_QWORD)v4; /*0x1429766f0*/\n    v6 = v5 >> 1; /*0x1429766f6*/\n    v7 = *(char **)(a1 + 248); /*0x1429766f9*/\n    if ( (unsigned __int64)v5 <= *(_QWORD *)(a1 + 264) - (_QWORD)v7 ) /*0x14297670d*/\n    {\n      v12 = *(_QWORD *)(a1 + 256) - (_QWORD)v7; /*0x1429767ca*/\n      v13 = v6 <= v12 >> 1; /*0x1429767d3*/\n      v14 = v6 - (v12 >> 1); /*0x1429767d3*/\n      if ( v13 ) /*0x1429767d6*/\n      {\n        v10 = &v7[v5]; /*0x142976802*/\n        memmove(v7, *(const void **)(a2 + 248), *(_QWORD *)(a2 + 256) - (_QWORD)v4); /*0x14297680c*/\n      }\n      else\n      {\n        memmove(v7, *(const void **)(a2 + 248), *(_QWORD *)(a1 + 256) - (_QWORD)v7); /*0x1429767de*/\n        v15 = *(char **)(a1 + 256); /*0x1429767e6*/\n        memmove(v15, &v4[v12], 2 * v14); /*0x1429767f7*/\n        v10 = &v15[2 * v14]; /*0x1429767fc*/\n      }\n    }\n    else\n    {\n      sub_1410EF040(a1 + 248, (__int64)(*(_QWORD *)(a2 + 256) - (_QWORD)v4) >> 1); /*0x142976720*/\n      v8 = *(char **)(a1 + 248); /*0x142976725*/\n      memmove(v8, v4, v5); /*0x142976732*/\n      v10 = &v8[v5]; /*0x142976737*/\n    }\n    *(_QWORD *)(a1 + 256) = v10; /*0x142976811*/\n    *(_BYTE *)(a1 + 272) = *(_BYTE *)(a2 + 272); /*0x14297681f*/\n    v16 = *(_QWORD *)(a2 + 296); /*0x142976825*/\n    if ( *(_QWORD *)(a2 + 304) < 0x10u ) /*0x142976834*/\n      v17 = (const void *)(a2 + 280); /*0x14297683f*/\n    else\n      v17 = *(const void **)(a2 + 280); /*0x142976836*/\n    v18 = (void *)(a1 + 280); /*0x142976846*/\n    v19 = *(_QWORD *)(a1 + 304); /*0x14297684d*/\n    if ( v16 <= v19 ) /*0x142976857*/\n    {\n      if ( v19 >= 0x10 ) /*0x14297686a*/\n        v18 = *(void **)(a1 + 280); /*0x14297686c*/\n      *(_QWORD *)(a1 + 296) = v16; /*0x142976873*/\n      memmove(v18, v17, v16); /*0x142976883*/\n      *((_BYTE *)v18 + v16) = 0; /*0x142976888*/\n    }\n    else\n    {\n      sub_1408D3000(a1 + 280, *(_QWORD *)(a2 + 296), v9, v17); /*0x14297685f*/\n    }\n    *(_QWORD *)(a1 + 328) = *(_QWORD *)(a2 + 328); /*0x142976894*/\n    *(_OWORD *)(a1 + 312) = *(_OWORD *)(a2 + 312); /*0x1429768a2*/\n    sub_1429A1110( /*0x1429768d3*/\n      a1 + 336,\n      *(_QWORD *)(a2 + 336),\n      0xCCCCCCCCCCCCCCCDuLL * ((__int64)(*(_QWORD *)(a2 + 344) - *(_QWORD *)(a2 + 336)) >> 3));\n    v20 = *(_OWORD *)(a2 + 360); /*0x1429768d8*/\n    *(_OWORD *)(a1 + 376) = *(_OWORD *)(a2 + 376); /*0x1429768e6*/\n    *(_OWORD *)(a1 + 360) = v20; /*0x1429768ed*/\n    sub_14134F350(a1 + 392, *(_QWORD *)(a2 + 392), (__int64)(*(_QWORD *)(a2 + 400) - *(_QWORD *)(a2 + 392)) >> 4); /*0x142976910*/\n  }\n  return a1; /*0x142976918*/\n}",
  "refs": [
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x1429a0740",
      "name": "sub_1429A0740"
    },
    {
      "addr": "0x1429a0d00",
      "name": "sub_1429A0D00"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1410ef040",
      "name": "sub_1410EF040"
    },
    {
      "addr": "0x1408d3000",
      "name": "sub_1408D3000"
    },
    {
      "addr": "0x1429a1110",
      "name": "sub_1429A1110"
    },
    {
      "addr": "0x14134f350",
      "name": "sub_14134F350"
    }
  ]
}
```
