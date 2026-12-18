# NetherNet function 0x142964CD0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm important layout/control flow with assembly.

```json
{
  "addr": "0x142964CD0",
  "code": "// Hidden C++ exception states: #wind=3\n__m128i *__fastcall sub_142964CD0(__m128i *a1, __int64 a2, __int64 a3)\n{\n  __int64 v5; // rcx\n  __m128i *v6; // rbx\n  __int64 v7; // rcx\n  __m128i v8; // xmm1\n  __int64 v9; // rdx\n  __int64 v10; // rcx\n  __int64 v11; // rbx\n  void *v12; // r14\n  __m128i *v13; // r15\n  size_t v14; // r13\n  __int64 (__fastcall *v15)(); // rax\n  __int64 v16; // r15\n  __int64 v17; // rax\n  __int64 v18; // rcx\n  __m128i v19; // xmm0\n  __int64 v20; // rdx\n  __int64 v21; // rcx\n  __int64 v22; // rdi\n  void *v23; // rbx\n  __m128i *v24; // r14\n  size_t v25; // r13\n  __int64 (__fastcall *v26)(); // rax\n  __int64 v27; // r14\n  __int64 v28; // rax\n  __int64 v29; // rcx\n  __m128i v30; // xmm0\n  __int64 v31; // rcx\n  __m128i v32; // xmm0\n  __m128i v33; // xmm0\n  __m128i v34; // xmm0\n  __m128i v35; // xmm0\n  __int64 v36; // rcx\n  __int64 v37; // rcx\n  __int64 v38; // rcx\n  __int128 v40; // [rsp+88h] [rbp-50h] BYREF\n  __int64 v41; // [rsp+98h] [rbp-40h]\n  unsigned __int64 v42; // [rsp+A0h] [rbp-38h]\n  __m128i v43; // [rsp+B0h] [rbp-28h] BYREF\n  __m128i v44; // [rsp+C0h] [rbp-18h] BYREF\n  char v45; // [rsp+D0h] [rbp-8h]\n  __m128i v46; // [rsp+D8h] [rbp+0h] BYREF\n  __m128i v47; // [rsp+E8h] [rbp+10h]\n  __m128i v48; // [rsp+F8h] [rbp+20h]\n  __m128i v49; // [rsp+108h] [rbp+30h]\n  __m128i v50; // [rsp+118h] [rbp+40h]\n  __m128i v51; // [rsp+128h] [rbp+50h]\n  __m128i v52; // [rsp+138h] [rbp+60h] BYREF\n  __m128i v53; // [rsp+148h] [rbp+70h] BYREF\n  void *Src; // [rsp+158h] [rbp+80h] BYREF\n  size_t Size; // [rsp+160h] [rbp+88h]\n  __m128i v56; // [rsp+168h] [rbp+90h] BYREF\n  __m128i v57; // [rsp+178h] [rbp+A0h]\n  __m128i v58; // [rsp+188h] [rbp+B0h] BYREF\n  __m128i v59; // [rsp+198h] [rbp+C0h] BYREF\n  __int64 v60; // [rsp+1B0h] [rbp+D8h]\n\n  v60 = -2; /*0x142964cf2*/\n  v40 = 0; /*0x142964d07*/\n  v41 = 0; /*0x142964d0c*/\n  v42 = 15; /*0x142964d14*/\n  if ( !(*(unsigned __int8 (__fastcall **)(__int64, __int128 *))(*(_QWORD *)a3 + 96LL))(a3, &v40) ) /*0x142964d33*/\n  {\n    if ( !(unsigned __int8)sub_142965470(v5) ) /*0x142964e72*/\n    {\n      v46.m128i_i64[0] = (__int64)\"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x142964e83*/\n      v46.m128i_i32[2] = 1786; /*0x142964e87*/\n      sub_14007FB40(&qword_1503B3B60, &v46, \"[Identity] Failed to serialize local SDP for identity assertion\"); /*0x142964e9f*/\n    }\n    a1[8].m128i_i8[0] = 0; /*0x142964ea5*/\n    goto LABEL_63; /*0x142964eac*/\n  }\n  v6 = &v56; /*0x142964d39*/\n  sub_142965480(&v56, &v40); /*0x142964d47*/\n  if ( v57.m128i_i64[0] == 18 ) /*0x142964d55*/\n  {\n    if ( v57.m128i_i64[1] >= 0x10uLL ) /*0x142964d5f*/\n      v6 = (__m128i *)v56.m128i_i64[0]; /*0x142964d61*/\n    if ( _mm_movemask_epi8( /*0x142964d91*/\n           _mm_and_si128(\n             _mm_cmpeq_epi8(_mm_cvtsi32_si128(v6[1].m128i_u16[0]), (__m128i)xmmword_1503B2CC0),\n             _mm_cmpeq_epi8(_mm_loadu_si128(v6), (__m128i)xmmword_1503B2CB0))) == 0xFFFF )\n    {\n      if ( !(unsigned __int8)sub_142965470(v7) ) /*0x142964f08*/\n      {\n        v46.m128i_i64[0] = (__int64)\"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x142964f19*/\n        v46.m128i_i32[2] = 1850; /*0x142964f1d*/\n        sub_14007FB40( /*0x142964f35*/\n          &qword_1503B3B60,\n          &v46,\n          \"[Identity] Local SDP has no a=fingerprint lines; skipping identity assertion\");\n      }\n      goto LABEL_21; /*0x142964f35*/\n    }\n  }\n  (*(void (__fastcall **)(__int64, __m128i *, __m128i *))(*(_QWORD *)a2 + 8LL))(a2, &v43, &v56); /*0x142964dac*/\n  if ( !v45 ) /*0x142964db7*/\n  {\nLABEL_21:\n    a1[8].m128i_i8[0] = 0; /*0x142964f3b*/\n    goto LABEL_58; /*0x142964f42*/\n  }\n  v48 = 0; /*0x142964dc0*/\n  v49.m128i_i64[0] = 0; /*0x142964dc4*/\n  v49.m128i_i64[1] = 15; /*0x142964dcc*/\n  v50 = 0; /*0x142964dd4*/\n  v51.m128i_i64[0] = 0; /*0x142964dd8*/\n  v51.m128i_i64[1] = 15; /*0x142964de0*/\n  v52 = 0; /*0x142964de8*/\n  v53.m128i_i64[0] = 0; /*0x142964dec*/\n  v53.m128i_i64[1] = 15; /*0x142964df4*/\n  v8 = _mm_loadu_si128(&v44); /*0x142964e01*/\n  v46 = _mm_loadu_si128(&v43); /*0x142964e06*/\n  v47 = v8; /*0x142964e0b*/\n  v44.m128i_i64[0] = 0; /*0x142964e10*/\n  v44.m128i_i64[1] = 15; /*0x142964e18*/\n  v43.m128i_i8[0] = 0; /*0x142964e20*/\n  (*(void (__fastcall **)(__int64, void **))(*(_QWORD *)a2 + 16LL))(a2, &Src); /*0x142964e35*/\n  v58 = 0; /*0x142964e3c*/\n  v11 = Size; /*0x142964e43*/\n  if ( (Size & 0x8000000000000000uLL) != 0LL ) /*0x142964e4d*/\n    unknown_libname_5(v10, v9); /*0x142965380*/\n  v12 = Src; /*0x142964e53*/\n  if ( Size >= 0x10 ) /*0x142964e5e*/\n  {\n    v14 = 22; /*0x142964ebc*/\n    if ( (Size | 0xF) >= 0x17 ) /*0x142964ec2*/\n      v14 = Size | 0xF; /*0x142964ec2*/\n    v15 = (*off_1538E3BF8[0])[1]; /*0x142964ed0*/\n    if ( (Size | 0xF) < 0xFFF ) /*0x142964edb*/\n    {\n      v13 = (__m128i *)((__int64 (__fastcall *)(__int64 (__fastcall ***)(), size_t))v15)(off_1538E3BF8[0], v14 + 1); /*0x142964f55*/\n      if ( !v13 ) /*0x142964f5b*/\n      {\n        sub_141320A60(v14 + 1); /*0x142965339*/\n        v13 = nullptr; /*0x14296533f*/\n      }\n    }\n    else\n    {\n      v16 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), size_t))v15)(off_1538E3BF8[0], v14 + 40); /*0x142964eeb*/\n      if ( !v16 ) /*0x142964ef1*/\n        sub_141320A60(v14 + 40); /*0x14296532b*/\n      v17 = v16; /*0x142964ef7*/\n      v13 = (__m128i *)((v16 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x142964efe*/\n      v13[-1].m128i_i64[1] = v17; /*0x142964f02*/\n    }\n    v58.m128i_i64[0] = (__int64)v13; /*0x142964f61*/\n  }\n  else\n  {\n    v13 = &v58; /*0x142964e60*/\n    v14 = 15; /*0x142964e67*/\n  }\n  v59.m128i_i64[0] = v11; /*0x142964f68*/\n  v59.m128i_i64[1] = v14; /*0x142964f6f*/\n  memcpy(v13, v12, v11); /*0x142964f7f*/\n  v13->m128i_i8[v11] = 0; /*0x142964f84*/\n  if ( v49.m128i_i64[1] >= 0x10uLL ) /*0x142964f91*/\n  {\n    v18 = v48.m128i_i64[0]; /*0x142964f93*/\n    if ( (unsigned __int64)(v49.m128i_i64[1] + 1) >= 0x1000 ) /*0x142964fa2*/\n    {\n      if ( (unsigned __int64)(v48.m128i_i64[0] - 8 - *(_QWORD *)(v48.m128i_i64[0] - 8)) >= 0x20 ) /*0x142964fb3*/\n        goto LABEL_69; /*0x142964fb3*/\n      v18 = *(_QWORD *)(v48.m128i_i64[0] - 8); /*0x142964fc0*/\n    }\n    sub_1500BAE10(v18); /*0x142964fc3*/\n  }\n  v19 = _mm_load_si128(&v58); /*0x142964fcc*/\n  v49 = _mm_load_si128(&v59); /*0x142964fdc*/\n  v48 = v19; /*0x142964fe3*/\n  (*(void (__fastcall **)(__int64, void **))(*(_QWORD *)a2 + 24LL))(a2, &Src); /*0x142964ffa*/\n  v58 = 0; /*0x142965004*/\n  v22 = Size; /*0x14296500c*/\n  if ( (Size & 0x8000000000000000uLL) != 0LL ) /*0x142965016*/\n    unknown_libname_5(v21, v20); /*0x142965386*/\n  v23 = Src; /*0x14296501c*/\n  if ( Size >= 0x10 ) /*0x142965027*/\n  {\n    v25 = 22; /*0x142965043*/\n    if ( (Size | 0xF) >= 0x17 ) /*0x142965049*/\n      v25 = Size | 0xF; /*0x142965049*/\n    v26 = (*off_1538E3BF8[0])[1]; /*0x142965057*/\n    if ( (Size | 0xF) < 0xFFF ) /*0x142965062*/\n    {\n      v24 = (__m128i *)((__int64 (__fastcall *)(__int64 (__fastcall ***)(), size_t))v26)(off_1538E3BF8[0], v25 + 1); /*0x14296509d*/\n      if ( !v24 ) /*0x1429650a3*/\n      {\n        sub_141320A60(v25 + 1); /*0x142965358*/\n        v24 = nullptr; /*0x14296535e*/\n      }\n    }\n    else\n    {\n      v27 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), size_t))v26)(off_1538E3BF8[0], v25 + 40); /*0x142965072*/\n      if ( !v27 ) /*0x142965078*/\n        sub_141320A60(v25 + 40); /*0x14296534a*/\n      v28 = v27; /*0x14296507e*/\n      v24 = (__m128i *)((v27 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x142965085*/\n      v24[-1].m128i_i64[1] = v28; /*0x142965089*/\n    }\n    v58.m128i_i64[0] = (__int64)v24; /*0x1429650a9*/\n  }\n  else\n  {\n    v24 = &v58; /*0x142965029*/\n    v25 = 15; /*0x142965030*/\n  }\n  v59.m128i_i64[0] = v22; /*0x1429650b0*/\n  v59.m128i_i64[1] = v25; /*0x1429650b7*/\n  memcpy(v24, v23, v22); /*0x1429650c7*/\n  v24->m128i_i8[v22] = 0; /*0x1429650cc*/\n  if ( v51.m128i_i64[1] >= 0x10uLL ) /*0x1429650d9*/\n  {\n    v29 = v50.m128i_i64[0]; /*0x1429650db*/\n    if ( (unsigned __int64)(v51.m128i_i64[1] + 1) >= 0x1000 ) /*0x1429650ea*/\n    {\n      if ( (unsigned __int64)(v50.m128i_i64[0] - 8 - *(_QWORD *)(v50.m128i_i64[0] - 8)) >= 0x20 ) /*0x1429650fb*/\n        goto LABEL_69; /*0x1429650fb*/\n      v29 = *(_QWORD *)(v50.m128i_i64[0] - 8); /*0x142965108*/\n    }\n    sub_1500BAE10(v29); /*0x14296510b*/\n  }\n  v30 = _mm_load_si128(&v58); /*0x142965114*/\n  v51 = _mm_load_si128(&v59); /*0x142965124*/\n  v50 = v30; /*0x142965129*/\n  if ( v53.m128i_i64[1] >= 0x10uLL ) /*0x142965135*/\n  {\n    v31 = v52.m128i_i64[0]; /*0x142965137*/\n    if ( (unsigned __int64)(v53.m128i_i64[1] + 1) >= 0x1000 ) /*0x142965146*/\n    {\n      if ( (unsigned __int64)(v52.m128i_i64[0] - 8 - *(_QWORD *)(v52.m128i_i64[0] - 8)) >= 0x20 ) /*0x142965157*/\n        goto LABEL_69; /*0x142965157*/\n      v31 = *(_QWORD *)(v52.m128i_i64[0] - 8); /*0x142965164*/\n    }\n    sub_1500BAE10(v31); /*0x142965167*/\n  }\n  v53 = v57; /*0x14296517e*/\n  v52 = v56; /*0x142965182*/\n  v57.m128i_i64[0] = 0; /*0x142965185*/\n  v57.m128i_i64[1] = 15; /*0x142965190*/\n  v56.m128i_i8[0] = 0; /*0x14296519b*/\n  v32 = v46; /*0x1429651a2*/\n  a1[1] = v47; /*0x1429651aa*/\n  *a1 = v32; /*0x1429651ae*/\n  v47.m128i_i64[0] = 0; /*0x1429651b1*/\n  v47.m128i_i64[1] = 15; /*0x1429651b9*/\n  v46.m128i_i8[0] = 0; /*0x1429651c1*/\n  v33 = v48; /*0x1429651c5*/\n  a1[3] = v49; /*0x1429651d0*/\n  a1[2] = v33; /*0x1429651d4*/\n  v49.m128i_i64[0] = 0; /*0x1429651d8*/\n  v49.m128i_i64[1] = 15; /*0x1429651e0*/\n  v48.m128i_i8[0] = 0; /*0x1429651e8*/\n  v34 = v50; /*0x1429651ec*/\n  a1[5] = v51; /*0x1429651f3*/\n  a1[4] = v34; /*0x1429651f7*/\n  v51.m128i_i64[0] = 0; /*0x1429651fb*/\n  v51.m128i_i64[1] = 15; /*0x142965203*/\n  v50.m128i_i8[0] = 0; /*0x14296520b*/\n  v35 = _mm_loadu_si128(&v52); /*0x14296520f*/\n  a1[7] = _mm_loadu_si128(&v53); /*0x142965218*/\n  a1[6] = v35; /*0x14296521d*/\n  v53.m128i_i64[0] = 0; /*0x142965222*/\n  v53.m128i_i64[1] = 15; /*0x14296522a*/\n  v52.m128i_i8[0] = 0; /*0x142965232*/\n  a1[8].m128i_i8[0] = 1; /*0x142965236*/\n  sub_140923AA0(&v46); /*0x142965240*/\n  if ( v45 == 1 && v44.m128i_i64[1] >= 0x10uLL ) /*0x142965253*/\n  {\n    v36 = v43.m128i_i64[0]; /*0x142965255*/\n    if ( (unsigned __int64)(v44.m128i_i64[1] + 1) >= 0x1000 ) /*0x142965264*/\n    {\n      if ( (unsigned __int64)(v43.m128i_i64[0] - 8 - *(_QWORD *)(v43.m128i_i64[0] - 8)) >= 0x20 ) /*0x142965275*/\n        goto LABEL_69; /*0x142965275*/\n      v36 = *(_QWORD *)(v43.m128i_i64[0] - 8); /*0x142965282*/\n    }\n    sub_1500BAE10(v36); /*0x142965285*/\n  }\nLABEL_58:\n  if ( v57.m128i_i64[1] >= 0x10uLL ) /*0x142965295*/\n  {\n    v37 = v56.m128i_i64[0]; /*0x142965297*/\n    if ( (unsigned __int64)(v57.m128i_i64[1] + 1) >= 0x1000 ) /*0x1429652a9*/\n    {\n      if ( (unsigned __int64)(v56.m128i_i64[0] - 8 - *(_QWORD *)(v56.m128i_i64[0] - 8)) >= 0x20 ) /*0x1429652ba*/\n        goto LABEL_69; /*0x1429652ba*/\n      v37 = *(_QWORD *)(v56.m128i_i64[0] - 8); /*0x1429652c7*/\n    }\n    sub_1500BAE10(v37); /*0x1429652ca*/\n  }\nLABEL_63:\n  if ( v42 >= 0x10 ) /*0x1429652d7*/\n  {\n    v38 = v40; /*0x1429652d9*/\n    if ( v42 + 1 < 0x1000 ) /*0x1429652e8*/\n    {\nLABEL_67:\n      sub_1500BAE10(v38); /*0x142965305*/\n      return a1; /*0x142965305*/\n    }\n    if ( (unsigned __int64)(v40 - 8 - *(_QWORD *)(v40 - 8)) < 0x20 ) /*0x1429652f9*/\n    {\n      v38 = *(_QWORD *)(v40 - 8); /*0x142965302*/\n      goto LABEL_67; /*0x142965302*/\n    }\nLABEL_69:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142965366*/\n  }\n  return a1; /*0x14296530d*/\n}",
  "refs": [
    {
      "addr": "0x150860033",
      "name": "aDAWork1SHandhe_122",
      "string": "D:\\a\\_work\\1\\s\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp"
    },
    {
      "addr": "0x14007fb40",
      "name": "sub_14007FB40"
    },
    {
      "addr": "0x1503b3b60",
      "name": "qword_1503B3B60"
    },
    {
      "addr": "0x15086ec03",
      "name": "aIdentityFailed",
      "string": "[Identity] Failed to serialize local SDP for identity assertion"
    },
    {
      "addr": "0x142965470",
      "name": "sub_142965470"
    },
    {
      "addr": "0x142965480",
      "name": "sub_142965480"
    },
    {
      "addr": "0x15086ec92",
      "name": "aIdentityLocalS",
      "string": "[Identity] Local SDP has no a=fingerprint lines; skipping identity assertion"
    },
    {
      "addr": "0x1503b2cc0",
      "name": "xmmword_1503B2CC0"
    },
    {
      "addr": "0x1503b2cb0",
      "name": "xmmword_1503B2CB0"
    },
    {
      "addr": "0x1408aa060",
      "name": "unknown_libname_5"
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
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x140923aa0",
      "name": "sub_140923AA0"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
