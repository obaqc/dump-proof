# NetherNet function 0x1429ADAA0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; object bases require verification.

```json
{
  "addr": "0x1429ADAA0",
  "code": "__int64 __fastcall sub_1429ADAA0(_QWORD **a1, __int64 a2)\n{\n  _QWORD **v2; // rdi\n  _QWORD *v3; // rsi\n  unsigned __int64 v4; // r12\n  __int64 v5; // rax\n  char *v6; // rbx\n  unsigned __int64 v7; // rbp\n  unsigned __int64 v8; // rcx\n  unsigned __int64 v9; // r15\n  size_t v10; // r13\n  __int64 v11; // r14\n  __int64 v12; // rax\n  unsigned __int64 v13; // r15\n  unsigned __int64 v14; // r12\n  size_t v15; // r14\n  __int64 v16; // rbp\n  size_t v17; // r12\n  __int64 v18; // rbp\n  char *v19; // rcx\n  const void *v20; // rdx\n  size_t v21; // r15\n  char *v22; // rcx\n  __int64 v23; // rcx\n  unsigned __int64 v24; // r12\n  unsigned __int64 v25; // r14\n  __int64 v26; // r14\n  unsigned __int64 v27; // r12\n  __int64 v28; // rcx\n  __int64 v29; // rax\n\n  v2 = (_QWORD **)*a1; /*0x1429adab0*/\n  v3 = (_QWORD *)**a1; /*0x1429adab3*/\n  v4 = v3[25]; /*0x1429adab6*/\n  v5 = v3[27]; /*0x1429adabd*/\n  if ( v4 > v5 + 1 ) /*0x1429adacb*/\n  {\n    v6 = (char *)v3[24]; /*0x1429adacd*/\n    goto LABEL_25; /*0x1429adad4*/\n  }\n  v7 = (v4 == 0) + v4; /*0x1429adae0*/\n  do /*0x1429adb12*/\n  {\n    v8 = 0xAAAAAAAAAAAAAAALL - v7; /*0x1429adaf3*/\n    if ( 0xAAAAAAAAAAAAAAALL - v7 < v7 ) /*0x1429adaf9*/\n      unknown_libname_3(); /*0x1429add90*/\n    v9 = v7; /*0x1429adaff*/\n    v7 *= 2LL; /*0x1429adb02*/\n  }\n  while ( v7 == v4 || v7 < 8 ); /*0x1429adb12*/\n  if ( v7 >> 61 ) /*0x1429adb19*/\n    goto LABEL_31; /*0x1429adb19*/\n  v10 = v3[26]; /*0x1429adb23*/\n  if ( v7 < 0x200 ) /*0x1429adb38*/\n  {\n    v6 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 1))( /*0x1429adb99*/\n                   off_1538E3BF8[0],\n                   16 * v9);\n    if ( !v6 ) /*0x1429adb9f*/\n    {\n      sub_141320A60(16 * v9); /*0x1429add71*/\n      v6 = nullptr; /*0x1429add76*/\n    }\n    goto LABEL_14; /*0x1429add76*/\n  }\n  if ( v7 >= 0x1FFFFFFFFFFFFFFCLL ) /*0x1429adb47*/\n  {\nLABEL_31:\n    LOBYTE(a2) = v7 == v4 || v7 < 8; /*0x1429adb12*/\n    LOBYTE(v8) = v7 == v4; /*0x1429adb08*/\n    sub_1408AA080(v8, a2); /*0x1429add95*/\n  }\n  v11 = 16 * v9 + 39; /*0x1429adb4d*/\n  v12 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], v11); /*0x1429adb62*/\n  if ( !v12 ) /*0x1429adb6b*/\n  {\n    sub_141320A60(v11); /*0x1429add83*/\n    v12 = 0; /*0x1429add88*/\n  }\n  v6 = (char *)((v12 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x1429adb78*/\n  *((_QWORD *)v6 - 1) = v12; /*0x1429adb7c*/\nLABEL_14:\n  v13 = v9 & 0x7FFFFFFFFFFFFFFFLL; /*0x1429adba5*/\n  do /*0x1429adbc9*/\n  {\n    v14 = v7; /*0x1429adbc0*/\n    v7 *= 2LL; /*0x1429adbc3*/\n  }\n  while ( v14 <= v13 ); /*0x1429adbc9*/\n  v15 = 8 * v10; /*0x1429adbcf*/\n  v16 = v3[25]; /*0x1429adbd7*/\n  v17 = v14 - v16; /*0x1429adbde*/\n  v18 = v16 - v10; /*0x1429adbeb*/\n  memmove(&v6[8 * v10], (const void *)(8 * v10 + v3[24]), 8 * v18); /*0x1429adbf9*/\n  v19 = &v6[8 * v10 + 8 * v18]; /*0x1429adbfe*/\n  v20 = (const void *)v3[24]; /*0x1429adc05*/\n  v21 = v10 - v17; /*0x1429adc0c*/\n  if ( v10 <= v17 ) /*0x1429adc0f*/\n  {\n    memmove(v19, v20, 8 * v10); /*0x1429adc47*/\n    memset(&v6[8 * v10 + 8 * v18 + v15], 0, 8 * (v17 - v10)); /*0x1429adc5e*/\n    v22 = v6; /*0x1429adc63*/\n  }\n  else\n  {\n    v15 = 8 * v17; /*0x1429adc11*/\n    memmove(v19, v20, 8 * v17); /*0x1429adc1c*/\n    memmove(v6, (const void *)(8 * v17 + v3[24]), 8 * v21); /*0x1429adc36*/\n    v22 = &v6[8 * v21]; /*0x1429adc3b*/\n  }\n  memset(v22, 0, v15); /*0x1429adc6b*/\n  v23 = v3[24]; /*0x1429adc70*/\n  if ( v23 ) /*0x1429adc7a*/\n  {\n    if ( (unsigned __int64)(8LL * v3[25]) >= 0x1000 ) /*0x1429adc8e*/\n    {\n      if ( (unsigned __int64)(v23 - 8 - *(_QWORD *)(v23 - 8)) >= 0x20 ) /*0x1429adc9f*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1429addad*/\n      v23 = *(_QWORD *)(v23 - 8); /*0x1429adca9*/\n    }\n    sub_1500BAE10(v23); /*0x1429adcac*/\n  }\n  v3[24] = v6; /*0x1429adcb1*/\n  v4 = v3[25] + v17; /*0x1429adcb8*/\n  v3[25] = v4; /*0x1429adcbf*/\n  v5 = v3[27]; /*0x1429adcc6*/\nLABEL_25:\n  v24 = v4 - 1; /*0x1429adccd*/\n  v25 = v24 & v3[26]; /*0x1429adcd7*/\n  v3[26] = v25; /*0x1429adcda*/\n  v26 = v5 + v25; /*0x1429adce1*/\n  v27 = v26 & v24; /*0x1429adce4*/\n  v28 = *(_QWORD *)&v6[8 * v27]; /*0x1429adce7*/\n  if ( !v28 ) /*0x1429adcee*/\n  {\n    v29 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x1429add03*/\n    if ( !v29 ) /*0x1429add0c*/\n    {\n      sub_141320A60(24); /*0x1429add64*/\n      v29 = 0; /*0x1429add69*/\n    }\n    *(_QWORD *)(v3[24] + 8 * v27) = v29; /*0x1429add15*/\n    v28 = *(_QWORD *)(v3[24] + 8 * (v26 & (v3[25] - 1LL))); /*0x1429add2d*/\n  }\n  sub_14007B630(v28, v2 + 1); /*0x1429add38*/\n  ++v3[27]; /*0x1429add3d*/\n  return sub_14298AF20(v3); /*0x1429add47*/\n}",
  "refs": [
    {
      "addr": "0x140010e60",
      "name": "unknown_libname_3"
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
      "addr": "0x1408aa080",
      "name": "sub_1408AA080"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x14007b630",
      "name": "sub_14007B630"
    },
    {
      "addr": "0x14298af20",
      "name": "sub_14298AF20"
    }
  ]
}
```
