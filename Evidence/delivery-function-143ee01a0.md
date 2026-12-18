# Login context constructor pseudocode

Windows Client 26.70.i64; session ab1c78d6; AMD64. Recovered types are approximations.

```json
{
  "addr": "0x143EE01A0",
  "code": "// Hidden C++ exception states: #wind=5\n_QWORD *__fastcall sub_143EE01A0(__int64 a1, __int64 a2)\n{\n  __int64 v4; // rdi\n  _QWORD *v5; // rax\n  __int64 *v6; // rcx\n  __int64 v7; // rdi\n  _QWORD *v8; // rcx\n  __int128 v9; // xmm0\n  __int64 v10; // rdx\n  _BYTE *v11; // rcx\n  __int64 v12; // rdi\n  __int64 v13; // r8\n  _QWORD *v14; // r14\n  __int64 v15; // rax\n  __int64 v16; // rbx\n  __int64 v17; // rax\n  volatile signed __int32 *v18; // rdi\n  _BYTE *v19; // rax\n  __int64 v20; // rdi\n  _QWORD *v21; // rbx\n  void (__fastcall **v22)(__int64, __int64); // rax\n  __int64 v23; // rax\n  __int64 v24; // rax\n  __int64 v25; // rax\n  __int64 v26; // rax\n  void (__fastcall **v27)(__int64 *, __int64); // rax\n  __int64 *v28; // rsi\n  __int64 v29; // rax\n  int v31; // [rsp+ACh] [rbp-1Ch] BYREF\n  _QWORD *v32; // [rsp+B0h] [rbp-18h]\n  char v33; // [rsp+BFh] [rbp-9h] BYREF\n  __int64 v34; // [rsp+C0h] [rbp-8h]\n\n  v34 = -2; /*0x143ee01bb*/\n  sub_1479C1AF0(); /*0x143ee01c9*/\n  *(_QWORD *)a1 = off_15045BEC0; /*0x143ee01d5*/\n  *(_QWORD *)(a1 + 704) = off_15045C730; /*0x143ee01df*/\n  v32 = (_QWORD *)a1; /*0x143ee01e9*/\n  *(_OWORD *)(a1 + 712) = 0; /*0x143ee01ed*/\n  v4 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 136); /*0x143ee020e*/\n  if ( !v4 ) /*0x143ee0214*/\n    sub_141320A60(136); /*0x143ee0684*/\n  v5 = v32; /*0x143ee021a*/\n  v6 = v32 + 89; /*0x143ee021e*/\n  *(_QWORD *)v4 = v4; /*0x143ee0229*/\n  *(_QWORD *)(v4 + 8) = v4; /*0x143ee022c*/\n  *(_QWORD *)(v4 + 16) = v4; /*0x143ee0230*/\n  *(_WORD *)(v4 + 24) = 257; /*0x143ee0234*/\n  *v6 = v4; /*0x143ee023a*/\n  *(_OWORD *)(v5 + 95) = 0; /*0x143ee025a*/\n  v5[97] = 0; /*0x143ee0261*/\n  *(_OWORD *)(v5 + 91) = 0; /*0x143ee026c*/\n  *(_OWORD *)((char *)v5 + 740) = 0; /*0x143ee0273*/\n  v5[98] = 15; /*0x143ee027a*/\n  v7 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 48); /*0x143ee029f*/\n  if ( !v7 ) /*0x143ee02a5*/\n    sub_141320A60(48); /*0x143ee0694*/\n  v8 = v32; /*0x143ee02ab*/\n  *(_QWORD *)v7 = v32; /*0x143ee02ba*/\n  *(_OWORD *)(v7 + 8) = 0; /*0x143ee02c0*/\n  *(_OWORD *)(v7 + 24) = 0; /*0x143ee02c4*/\n  *(_QWORD *)(v7 + 40) = 0; /*0x143ee02c8*/\n  v8[99] = v7; /*0x143ee02d0*/\n  *((_BYTE *)v8 + 816) = 0; /*0x143ee02d7*/\n  *(_OWORD *)(v8 + 103) = xmmword_1539DF030; /*0x143ee02e5*/\n  *(_OWORD *)(v8 + 105) = 0; /*0x143ee02ec*/\n  *(_OWORD *)(v8 + 107) = 0; /*0x143ee02f3*/\n  *(_OWORD *)(v8 + 109) = 0; /*0x143ee02fa*/\n  *(_OWORD *)(v8 + 111) = 0; /*0x143ee0301*/\n  *(_OWORD *)(v8 + 113) = 0; /*0x143ee0308*/\n  *(_OWORD *)(v8 + 115) = 0; /*0x143ee030f*/\n  *(_OWORD *)(v8 + 117) = 0; /*0x143ee0316*/\n  *(_OWORD *)(v8 + 119) = 0; /*0x143ee031d*/\n  *((_DWORD *)v8 + 242) = 4; /*0x143ee0324*/\n  *((_DWORD *)v8 + 244) = *(_DWORD *)(a2 + 528); /*0x143ee0334*/\n  *(_OWORD *)(v8 + 125) = 0; /*0x143ee0345*/\n  *(_OWORD *)(v8 + 123) = 0; /*0x143ee034c*/\n  v9 = *(_OWORD *)(a2 + 536); /*0x143ee0353*/\n  *(_OWORD *)(v8 + 125) = *(_OWORD *)(a2 + 552); /*0x143ee0361*/\n  *(_OWORD *)(v8 + 123) = v9; /*0x143ee0368*/\n  *(_QWORD *)(a2 + 552) = 0; /*0x143ee036f*/\n  *(_QWORD *)(a2 + 560) = 15; /*0x143ee037a*/\n  *(_BYTE *)(a2 + 536) = 0; /*0x143ee0385*/\n  v8[127] = 0; /*0x143ee038c*/\n  v12 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x143ee03b1*/\n  if ( !v12 ) /*0x143ee03b7*/\n    sub_141320A60(24); /*0x143ee06a4*/\n  *(_QWORD *)(v12 + 8) = 0x100000001LL; /*0x143ee03c7*/\n  *(_QWORD *)v12 = off_150270C00; /*0x143ee03d2*/\n  *(_BYTE *)(v12 + 16) = 1; /*0x143ee03dc*/\n  v14 = v32; /*0x143ee03e0*/\n  v32[128] = v12 + 16; /*0x143ee03e4*/\n  v14[129] = v12; /*0x143ee03eb*/\n  v15 = *(_QWORD *)(a2 + 496); /*0x143ee03f2*/\n  *(_QWORD *)(a2 + 496) = 0; /*0x143ee03f9*/\n  v14[130] = v15; /*0x143ee0404*/\n  *(_OWORD *)(v14 + 131) = *(_OWORD *)(a2 + 504); /*0x143ee0412*/\n  v14[133] = *(_QWORD *)(a2 + 520); /*0x143ee0421*/\n  *((_BYTE *)v14 + 1072) = 0; /*0x143ee0428*/\n  v16 = *(_QWORD *)(a2 + 568); /*0x143ee0437*/\n  *(_OWORD *)(v14 + 135) = 0; /*0x143ee0441*/\n  v14[137] = 0; /*0x143ee0449*/\n  v17 = *(_QWORD *)(v16 + 16); /*0x143ee0454*/\n  if ( v17 ) /*0x143ee045b*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v17 + 8)); /*0x143ee045d*/\n    v18 = (volatile signed __int32 *)v14[136]; /*0x143ee0461*/\n    v19 = *(_BYTE **)(v16 + 8); /*0x143ee046c*/\n    *(_OWORD *)(v14 + 135) = *(_OWORD *)(v16 + 8); /*0x143ee0470*/\n    if ( v18 ) /*0x143ee047b*/\n    {\n      if ( !_InterlockedDecrement(v18 + 2) ) /*0x143ee047d*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v18)(v18); /*0x143ee048c*/\n        if ( !_InterlockedDecrement(v18 + 3) ) /*0x143ee0492*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v18 + 8LL))(v18); /*0x143ee04a2*/\n      }\n      v19 = (_BYTE *)v14[135]; /*0x143ee04a8*/\n    }\n  }\n  else\n  {\n    v19 = *(_BYTE **)(v16 + 8); /*0x143ee04ad*/\n    v14[135] = v19; /*0x143ee04b1*/\n    v14[136] = 0; /*0x143ee04b8*/\n  }\n  if ( !v19 ) /*0x143ee04ca*/\n    goto LABEL_32; /*0x143ee04ca*/\n  v14[137] = v16; /*0x143ee04d0*/\n  if ( !*v19 ) /*0x143ee04d7*/\n    goto LABEL_32; /*0x143ee04d7*/\n  v20 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 64); /*0x143ee0505*/\n  if ( !v20 ) /*0x143ee050b*/\n    sub_141320A60(64); /*0x143ee06b4*/\n  v31 = 0; /*0x143ee0511*/\n  sub_1442B00E0(v20, &v31, &v33); /*0x143ee0527*/\n  v21 = v32; /*0x143ee052d*/\n  v32[138] = v20; /*0x143ee0535*/\n  *(_OWORD *)(v21 + 139) = 0; /*0x143ee053f*/\n  v22 = *(void (__fastcall ***)(__int64, __int64))(a2 + 432); /*0x143ee0546*/\n  if ( v22 ) /*0x143ee0550*/\n  {\n    (*v22)(a2 + 432, (__int64)(v21 + 139)); /*0x143ee0566*/\n    v23 = *(_QWORD *)(a2 + 432); /*0x143ee056c*/\n  }\n  else\n  {\n    v23 = 0; /*0x143ee0571*/\n  }\n  *(_QWORD *)(a2 + 432) = 0; /*0x143ee0573*/\n  v21[139] = v23; /*0x143ee057e*/\n  *(_OWORD *)(v21 + 147) = 0; /*0x143ee0585*/\n  v24 = *(_QWORD *)(a2 + 584); /*0x143ee058c*/\n  if ( v24 ) /*0x143ee0596*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v24 + 8)); /*0x143ee0598*/\n    v25 = *(_QWORD *)(a2 + 584); /*0x143ee059c*/\n  }\n  else\n  {\n    v25 = 0; /*0x143ee05a5*/\n  }\n  v11 = *(_BYTE **)(a2 + 576); /*0x143ee05a7*/\n  v21[147] = v11; /*0x143ee05ae*/\n  v21[148] = v25; /*0x143ee05b5*/\n  v21[149] = *(_QWORD *)(a2 + 592); /*0x143ee05c3*/\n  if ( !v11 || !*v11 ) /*0x143ee05d3*/\nLABEL_32:\n    sub_1408ADBD0(v11, v10, v13); /*0x143ee0679*/\n  *((_OWORD *)v21 + 75) = 0; /*0x143ee05df*/\n  v26 = *(_QWORD *)(a2 + 608); /*0x143ee05e6*/\n  if ( v26 ) /*0x143ee05f0*/\n    _InterlockedIncrement((volatile signed __int32 *)(v26 + 8)); /*0x143ee05f2*/\n  v21[150] = *(_QWORD *)(a2 + 600); /*0x143ee05fd*/\n  v21[151] = *(_QWORD *)(a2 + 608); /*0x143ee060b*/\n  v21[152] = *(_QWORD *)(a2 + 616); /*0x143ee0619*/\n  *(_OWORD *)(v21 + 153) = 0; /*0x143ee0620*/\n  v27 = *(void (__fastcall ***)(__int64 *, __int64))(a2 + 624); /*0x143ee0627*/\n  v28 = (__int64 *)(a2 + 624); /*0x143ee062e*/\n  if ( v27 ) /*0x143ee0638*/\n  {\n    (*v27)(v28, (__int64)(v21 + 153)); /*0x143ee0647*/\n    v29 = *v28; /*0x143ee064d*/\n  }\n  else\n  {\n    v29 = 0; /*0x143ee0652*/\n  }\n  *v28 = 0; /*0x143ee0654*/\n  v21[153] = v29; /*0x143ee065b*/\n  return v21; /*0x143ee0665*/\n}",
  "refs": [
    {
      "addr": "0x1479c1af0",
      "name": "sub_1479C1AF0"
    },
    {
      "addr": "0x15045bec0",
      "name": "off_15045BEC0"
    },
    {
      "addr": "0x15045c730",
      "name": "off_15045C730"
    },
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x1539df030",
      "name": "xmmword_1539DF030"
    },
    {
      "addr": "0x150270c00",
      "name": "off_150270C00"
    },
    {
      "addr": "0x1442b00e0",
      "name": "sub_1442B00E0"
    },
    {
      "addr": "0x1408adbd0",
      "name": "sub_1408ADBD0"
    }
  ]
}
```
