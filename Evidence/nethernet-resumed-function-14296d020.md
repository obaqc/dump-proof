# NetherNet resumed function-14296d020

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x14296D020",
  "code": "// Hidden C++ exception states: #wind=16\n__int64 __fastcall sub_14296D020(__m128i *a1, __int64 a2, __int64 a3, unsigned __int16 a4)\n{\n  __int64 v8; // rax\n  __int64 v9; // rcx\n  __int64 (__fastcall *v10)(__int64, __int64, _QWORD); // rax\n  int v11; // eax\n  __int64 v12; // rdx\n  int v13; // eax\n  __int32 v14; // r15d\n  int v15; // eax\n  DWORD LastError; // eax\n  DWORD v17; // r15d\n  unsigned int v18; // eax\n  __int64 v19; // rdx\n  int v20; // eax\n  __int64 v21; // rdx\n  __int64 (__fastcall ***v22)(); // rcx\n  int v23; // r15d\n  __int64 v24; // rcx\n  int v25; // eax\n  __int64 v26; // rcx\n  void (__fastcall ***v27)(_QWORD, __int64); // rcx\n  __int64 result; // rax\n  __m128i v29; // xmm6\n  __int64 v30; // rax\n  __int64 v31; // rcx\n  __int64 (__fastcall *v32)(__int64, __int64, __int64); // rax\n  int v33; // eax\n  __int64 v34; // rdx\n  unsigned int v35; // eax\n  unsigned __int64 v36; // rdi\n  void (__fastcall ***v37)(_QWORD, __int64); // rbx\n  unsigned int v38; // eax\n  void (__fastcall ***v39)(_QWORD, __int64); // rcx\n  DWORD v40; // eax\n  unsigned int v41; // eax\n  int v42; // ebx\n  __int64 v43; // rcx\n  unsigned int v44; // eax\n  __int64 v45; // rbx\n  __int64 v46; // rax\n  __int64 v47; // rbx\n  __int64 v48; // rax\n  __m128i v49; // [rsp+350h] [rbp-50h] BYREF\n  __m128i v50; // [rsp+360h] [rbp-40h] BYREF\n  int v51; // [rsp+370h] [rbp-30h]\n  unsigned __int64 v52; // [rsp+378h] [rbp-28h]\n  __int64 v53; // [rsp+3B8h] [rbp+18h]\n  __int64 v54; // [rsp+3C0h] [rbp+20h]\n  __int64 v55; // [rsp+3C8h] [rbp+28h]\n  __m128i v56; // [rsp+3D0h] [rbp+30h] BYREF\n  unsigned __int8 v57; // [rsp+3E0h] [rbp+40h]\n  __int64 v58; // [rsp+3F0h] [rbp+50h]\n  __int64 v59; // [rsp+3F8h] [rbp+58h]\n\n  v59 = -2; /*0x14296d03c*/\n  v8 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(*(_QWORD *)a2 + 8LL))(a2, 23, 2); /*0x14296d065*/\n  if ( !v8 ) /*0x14296d06e*/\n  {\n    LastError = GetLastError(); /*0x14296d0bf*/\n    if ( LastError ) /*0x14296d0c7*/\n    {\n      v17 = LastError; /*0x14296d0c9*/\n      v18 = std::_Winerror_map(LastError); /*0x14296d0ce*/\n      v19 = v17; /*0x14296d0d6*/\n      if ( v18 ) /*0x14296d0d9*/\n        v19 = v18; /*0x14296d0d9*/\n    }\n    else\n    {\n      v19 = 0; /*0x14296d126*/\n    }\n    v56.m128i_i32[0] = v19; /*0x14296d128*/\n    v22 = &off_1502723F0; /*0x14296d12b*/\n    v56.m128i_i64[1] = (__int64)&off_1502723F0; /*0x14296d132*/\n    v57 = 1; /*0x14296d136*/\n    v50.m128i_i32[0] = 100; /*0x14296d13a*/\n    v50.m128i_i64[1] = (__int64)&off_1502723F0; /*0x14296d141*/\n    goto LABEL_29; /*0x14296d145*/\n  }\n  v9 = v8; /*0x14296d070*/\n  v10 = *(__int64 (__fastcall **)(__int64, __int64, _QWORD))(*(_QWORD *)v8 + 136LL); /*0x14296d076*/\n  v58 = v9; /*0x14296d085*/\n  v11 = v10(v9, 4, 0); /*0x14296d089*/\n  v12 = *(_QWORD *)v58; /*0x14296d094*/\n  if ( v11 ) /*0x14296d099*/\n  {\n    v13 = (*(__int64 (**)(void))(v12 + 104))(); /*0x14296d09f*/\n    v14 = v13; /*0x14296d0a6*/\n    if ( v13 ) /*0x14296d0ab*/\n    {\nLABEL_4:\n      v15 = std::_Winerror_map(v13); /*0x14296d0b1*/\n      goto LABEL_22; /*0x14296d0ba*/\n    }\n  }\n  else\n  {\n    v20 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(v12 + 136))(v58, 14, 1); /*0x14296d0f0*/\n    v21 = *(_QWORD *)v58; /*0x14296d0fb*/\n    if ( v20 ) /*0x14296d100*/\n    {\n      v13 = (*(__int64 (**)(void))(v21 + 104))(); /*0x14296d106*/\n      v14 = v13; /*0x14296d10d*/\n      if ( v13 ) /*0x14296d112*/\n        goto LABEL_4; /*0x14296d112*/\n    }\n    else\n    {\n      (*(void (__fastcall **)(__int64, __int64, __int64))(v21 + 136))(v58, 1, 0x8000); /*0x14296d15c*/\n      sub_14006F3F0(&v50, qword_153B53510, a4); /*0x14296d172*/\n      v23 = (*(__int64 (__fastcall **)(__int64, __m128i *))(*(_QWORD *)v58 + 24LL))(v58, &v50); /*0x14296d18e*/\n      if ( v52 >= 0x10 ) /*0x14296d199*/\n      {\n        v24 = v50.m128i_i64[0]; /*0x14296d19b*/\n        if ( v52 + 1 >= 0x1000 ) /*0x14296d1aa*/\n        {\n          if ( (unsigned __int64)(v50.m128i_i64[0] - 8 - *(_QWORD *)(v50.m128i_i64[0] - 8)) >= 0x20 ) /*0x14296d1bb*/\n            goto LABEL_77; /*0x14296d1bb*/\n          v24 = *(_QWORD *)(v50.m128i_i64[0] - 8); /*0x14296d1c8*/\n        }\n        sub_1500BAE10(v24); /*0x14296d1cb*/\n      }\n      if ( !v23 ) /*0x14296d1d3*/\n      {\n        sub_140073370(&qword_153B534F0, &v49); /*0x14296d40c*/\n        v50 = _mm_loadu_si128(&v49); /*0x14296d417*/\n        v51 = 0; /*0x14296d41c*/\n        sub_140082770(v58, 15, &v50, 20); /*0x14296d436*/\n        (*(void (__fastcall **)(__int64, __int64, _QWORD))(*(_QWORD *)v58 + 136LL))(v58, 16, 0); /*0x14296d452*/\n        v56.m128i_i64[0] = v58; /*0x14296d45d*/\n        goto LABEL_58; /*0x14296d461*/\n      }\n      v25 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v58 + 104LL))(v58); /*0x14296d1e4*/\n      v14 = v25; /*0x14296d1eb*/\n      if ( v25 ) /*0x14296d1f0*/\n      {\n        v15 = std::_Winerror_map(v25); /*0x14296d1f5*/\nLABEL_22:\n        if ( v15 ) /*0x14296d1fd*/\n          v14 = v15; /*0x14296d1fd*/\n        goto LABEL_26; /*0x14296d1fd*/\n      }\n    }\n  }\n  v14 = 0; /*0x14296d203*/\nLABEL_26:\n  v56.m128i_i32[0] = v14; /*0x14296d206*/\n  v56.m128i_i64[1] = (__int64)&off_1502723F0; /*0x14296d211*/\n  v57 = 1; /*0x14296d215*/\n  (**(void (__fastcall ***)(__int64, __int64))v58)(v58, 1); /*0x14296d228*/\n  if ( !v57 ) /*0x14296d234*/\n    goto LABEL_58; /*0x14296d234*/\n  v50.m128i_i32[0] = 100; /*0x14296d23a*/\n  v50.m128i_i64[1] = (__int64)&off_1502723F0; /*0x14296d241*/\n  if ( v57 != 1 ) /*0x14296d247*/\n    sub_1408D2AB0(v26); /*0x14296d64b*/\n  v22 = (__int64 (__fastcall ***)())v56.m128i_i64[1]; /*0x14296d24d*/\n  v19 = v56.m128i_u32[0]; /*0x14296d251*/\nLABEL_29:\n  if ( !((unsigned __int8 (__fastcall *)(__int64 (__fastcall ***)(), __int64, __m128i *))(*v22)[5])(v22, v19, &v50) /*0x14296d284*/\n    && !(*(unsigned __int8 (__fastcall **)(__int64, __m128i *, _QWORD))(*(_QWORD *)v50.m128i_i64[1] + 32LL))(\n          v50.m128i_i64[1],\n          &v56,\n          v50.m128i_u32[0]) )\n  {\n    v30 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(*(_QWORD *)a2 + 8LL))(a2, 2, 2); /*0x14296d2ba*/\n    v31 = v30; /*0x14296d2c1*/\n    if ( !v30 ) /*0x14296d2c7*/\n    {\n      v40 = GetLastError(); /*0x14296d31d*/\n      if ( v40 ) /*0x14296d325*/\n      {\n        v36 = v40; /*0x14296d32b*/\n        v41 = std::_Winerror_map(v40); /*0x14296d32f*/\n        if ( v41 ) /*0x14296d337*/\n          v36 = v41; /*0x14296d337*/\n      }\n      else\n      {\n        v36 = 0; /*0x14296d46d*/\n      }\n      goto LABEL_67; /*0x14296d337*/\n    }\n    v32 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(*(_QWORD *)v30 + 136LL); /*0x14296d2cc*/\n    v58 = v31; /*0x14296d2de*/\n    v33 = v32(v31, 14, 1); /*0x14296d2e2*/\n    v34 = *(_QWORD *)v58; /*0x14296d2ed*/\n    if ( v33 ) /*0x14296d2f2*/\n    {\n      v35 = (*(__int64 (**)(void))(v34 + 104))(); /*0x14296d2f8*/\n      v36 = v35; /*0x14296d2ff*/\n      v37 = (void (__fastcall ***)(_QWORD, __int64))v58; /*0x14296d301*/\n      if ( v35 ) /*0x14296d307*/\n      {\n        v38 = std::_Winerror_map(v35); /*0x14296d30f*/\n        v39 = v37; /*0x14296d315*/\n        goto LABEL_50; /*0x14296d318*/\n      }\n      v36 = 0; /*0x14296d463*/\n      v39 = (void (__fastcall ***)(_QWORD, __int64))v58; /*0x14296d465*/\n      goto LABEL_66; /*0x14296d468*/\n    }\n    (*(void (__fastcall **)(__int64, __int64, __int64))(v34 + 136))(v58, 1, 0x8000); /*0x14296d351*/\n    sub_14006F3F0(&v50, qword_153B53530, a4); /*0x14296d367*/\n    v42 = (*(__int64 (__fastcall **)(__int64, __m128i *))(*(_QWORD *)v58 + 24LL))(v58, &v50); /*0x14296d383*/\n    if ( v52 < 0x10 ) /*0x14296d38d*/\n    {\nLABEL_47:\n      if ( !v42 ) /*0x14296d3ca*/\n      {\n        if ( v57 ) /*0x14296d478*/\n        {\n          v56.m128i_i64[0] = v58; /*0x14296d47e*/\n          v57 = 0; /*0x14296d482*/\n          goto LABEL_58; /*0x14296d482*/\n        }\n        v27 = (void (__fastcall ***)(_QWORD, __int64))v56.m128i_i64[0]; /*0x14296d5ee*/\n        v56.m128i_i64[0] = v58; /*0x14296d5f2*/\n        if ( v27 ) /*0x14296d5f9*/\n          (**v27)(v27, 1); /*0x14296d60a*/\n        goto LABEL_31; /*0x14296d610*/\n      }\n      v44 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v58 + 104LL))(v58); /*0x14296d3da*/\n      v36 = v44; /*0x14296d3e1*/\n      if ( v44 ) /*0x14296d3e5*/\n      {\n        v38 = std::_Winerror_map(v44); /*0x14296d3ed*/\n        v39 = (void (__fastcall ***)(_QWORD, __int64))v58; /*0x14296d3f3*/\nLABEL_50:\n        if ( v38 ) /*0x14296d3f9*/\n          v36 = v38; /*0x14296d3f9*/\n        goto LABEL_66; /*0x14296d3f9*/\n      }\n      v36 = 0; /*0x14296d57b*/\n      v39 = (void (__fastcall ***)(_QWORD, __int64))v58; /*0x14296d57d*/\nLABEL_66:\n      (**v39)(v39, 1); /*0x14296d581*/\nLABEL_67:\n      result = v57; /*0x14296d592*/\n      v29 = _mm_unpacklo_epi64((__m128i)v36, (__m128i)(unsigned __int64)&off_1502723F0); /*0x14296d5a7*/\n      if ( v57 != 1 ) /*0x14296d5ae*/\n      {\n        if ( !v57 && v56.m128i_i64[0] ) /*0x14296d5bb*/\n          result = (**(__int64 (__fastcall ***)(__int64, __int64))v56.m128i_i64[0])(v56.m128i_i64[0], 1); /*0x14296d5c8*/\n        v57 = 1; /*0x14296d5ce*/\n      }\n      goto LABEL_72; /*0x14296d5ce*/\n    }\n    v43 = v50.m128i_i64[0]; /*0x14296d38f*/\n    if ( v52 + 1 < 0x1000 ) /*0x14296d39e*/\n    {\nLABEL_46:\n      sub_1500BAE10(v43); /*0x14296d3bf*/\n      goto LABEL_47; /*0x14296d3bf*/\n    }\n    if ( (unsigned __int64)(v50.m128i_i64[0] - 8 - *(_QWORD *)(v50.m128i_i64[0] - 8)) < 0x20 ) /*0x14296d3af*/\n    {\n      v43 = *(_QWORD *)(v50.m128i_i64[0] - 8); /*0x14296d3bc*/\n      goto LABEL_46; /*0x14296d3bc*/\n    }\nLABEL_77:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14296d657*/\n  }\nLABEL_31:\n  result = v57; /*0x14296d286*/\n  if ( v57 ) /*0x14296d28c*/\n  {\n    if ( v57 != 1 ) /*0x14296d295*/\n      sub_1408D2AB0(v27); /*0x14296d651*/\n    v29 = _mm_load_si128(&v56); /*0x14296d29b*/\nLABEL_72:\n    *a1 = v29; /*0x14296d5d2*/\n    a1[1].m128i_i8[0] = 1; /*0x14296d5d6*/\n    return result; /*0x14296d5ed*/\n  }\nLABEL_58:\n  v45 = v56.m128i_i64[0]; /*0x14296d486*/\n  v54 = v56.m128i_i64[0]; /*0x14296d49f*/\n  v46 = _guard_dispatch_icall_fptr(); /*0x14296d4a8*/\n  if ( !v46 ) /*0x14296d4af*/\n  {\n    v54 = v45; /*0x14296d615*/\n    sub_141320A60(344); /*0x14296d621*/\n    v46 = 0; /*0x14296d626*/\n  }\n  v58 = v46; /*0x14296d4b5*/\n  sub_140071840(v46, v45); /*0x14296d4bf*/\n  v47 = v58; /*0x14296d4cc*/\n  *(_QWORD *)v58 = off_1503B2D80; /*0x14296d4d0*/\n  *(_QWORD *)(v47 + 280) = off_1503B2E38; /*0x14296d4da*/\n  *(_QWORD *)(v47 + 336) = 0; /*0x14296d4e1*/\n  v55 = v47; /*0x14296d4ec*/\n  sub_142967CE0(v47, &v50, a3); /*0x14296d4fa*/\n  if ( (_BYTE)v51 ) /*0x14296d507*/\n  {\n    *a1 = _mm_loadu_si128(&v50); /*0x14296d50e*/\n    a1[1].m128i_i8[0] = 1; /*0x14296d512*/\n    return (**(__int64 (__fastcall ***)(__int64, __int64))v47)(v47, 1); /*0x14296d524*/\n  }\n  else\n  {\n    v55 = 0; /*0x14296d544*/\n    v48 = _guard_dispatch_icall_fptr(); /*0x14296d551*/\n    if ( !v48 ) /*0x14296d558*/\n    {\n      v55 = 0; /*0x14296d62e*/\n      sub_141320A60(400); /*0x14296d63e*/\n      v48 = 0; /*0x14296d643*/\n    }\n    v53 = v48; /*0x14296d55e*/\n    sub_1400861D0(v48, v47); /*0x14296d568*/\n    result = v53; /*0x14296d56e*/\n    a1->m128i_i64[0] = v53; /*0x14296d572*/\n    a1[1].m128i_i8[0] = 0; /*0x14296d575*/\n  }\n  return result; /*0x14296d5da*/\n}",
  "refs": [
    {
      "addr": "0x150ccd218",
      "name": "__imp_GetLastError"
    },
    {
      "addr": "0x1500caac0",
      "name": "?_Winerror_map@std@@YAHH@Z"
    },
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x14006f3f0",
      "name": "sub_14006F3F0"
    },
    {
      "addr": "0x153b53510",
      "name": "qword_153B53510"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x140073370",
      "name": "sub_140073370"
    },
    {
      "addr": "0x153b534f0",
      "name": "qword_153B534F0"
    },
    {
      "addr": "0x140082770",
      "name": "sub_140082770"
    },
    {
      "addr": "0x1408d2ab0",
      "name": "sub_1408D2AB0"
    },
    {
      "addr": "0x153b53530",
      "name": "qword_153B53530"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x140071840",
      "name": "sub_140071840"
    },
    {
      "addr": "0x1503b2d80",
      "name": "off_1503B2D80"
    },
    {
      "addr": "0x1503b2e38",
      "name": "off_1503B2E38"
    },
    {
      "addr": "0x142967ce0",
      "name": "sub_142967CE0"
    },
    {
      "addr": "0x1400861d0",
      "name": "sub_1400861D0"
    }
  ]
}
```
