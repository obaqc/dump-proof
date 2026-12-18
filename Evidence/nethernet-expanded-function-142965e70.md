# NetherNet function 0x142965E70

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm important layout/control flow with assembly.

```json
{
  "addr": "0x142965E70",
  "code": "// Hidden C++ exception states: #wind=8\n__int64 __fastcall sub_142965E70(__int64 a1, __int64 a2)\n{\n  __int64 i; // rax\n  char *v4; // rdi\n  unsigned __int64 v5; // rbx\n  char v6; // r8\n  char v7; // dl\n  char v8; // r8\n  char v9; // dl\n  char v10; // r8\n  char v11; // dl\n  char v12; // r8\n  char v13; // dl\n  char v14; // r8\n  char v15; // dl\n  char v16; // r8\n  char v17; // dl\n  char v18; // r8\n  char v19; // dl\n  char v20; // r8\n  char v21; // dl\n  char v22; // r8\n  char v23; // dl\n  char v24; // r8\n  char v25; // dl\n  char v26; // r8\n  size_t v27; // rbx\n  __m128i *v28; // r15\n  __int64 v29; // rsi\n  __int64 v30; // rax\n  __int64 v31; // rcx\n  __m128i *v32; // rcx\n  char v33; // bl\n  unsigned __int8 *v34; // rdi\n  unsigned int v35; // esi\n  unsigned __int8 *v36; // rax\n  unsigned __int8 *v37; // rcx\n  __int64 *v38; // r9\n  char v39; // di\n  int v40; // ebx\n  int v41; // r14d\n  int *v42; // rax\n  _DWORD *v43; // rax\n  unsigned __int8 *v44; // rax\n  int v45; // ecx\n  void *v46; // rcx\n  __int64 v47; // rdi\n  __int64 v48; // rsi\n  __int64 v49; // rcx\n  _QWORD *v50; // rdi\n  _QWORD *v51; // rbx\n  size_t v52; // rdi\n  unsigned __int64 v53; // r15\n  _QWORD *v54; // r14\n  char *v55; // rsi\n  __int64 v56; // rcx\n  __int64 v57; // rcx\n  __m128i *v58; // rdi\n  __int64 v59; // rcx\n  __int64 v60; // rcx\n  __int128 v61; // xmm0\n  __int128 v62; // xmm0\n  __int128 v63; // xmm0\n  __m128i v64; // xmm0\n  __int64 v66; // rcx\n  char *v67; // rax\n  char v68; // cl\n  unsigned __int64 v69; // rcx\n  __int64 v70; // rsi\n  __int64 v71; // r15\n  __int64 v72; // r14\n  __int64 v73; // r13\n  __int64 v74; // r12\n  bool v75; // cf\n  size_t v76; // rbx\n  void *v77; // rcx\n  void *v78; // rdx\n  void *v79; // rdx\n  void *v80; // rdx\n  void *v81; // rdi\n  __m128i v82; // [rsp+30h] [rbp-50h] BYREF\n  _QWORD v83[2]; // [rsp+40h] [rbp-40h] BYREF\n  __int64 v84; // [rsp+50h] [rbp-30h]\n  _QWORD v85[2]; // [rsp+58h] [rbp-28h] BYREF\n  size_t v86; // [rsp+68h] [rbp-18h]\n  unsigned __int64 v87; // [rsp+70h] [rbp-10h]\n  char v88; // [rsp+78h] [rbp-8h]\n  __int128 v89; // [rsp+80h] [rbp+0h] BYREF\n  __int128 v90; // [rsp+90h] [rbp+10h]\n  __int128 v91; // [rsp+A0h] [rbp+20h] BYREF\n  __int128 v92; // [rsp+B0h] [rbp+30h]\n  __int128 v93; // [rsp+C0h] [rbp+40h] BYREF\n  __int128 v94; // [rsp+D0h] [rbp+50h]\n  __m128i v95; // [rsp+E0h] [rbp+60h] BYREF\n  __m128i v96; // [rsp+F0h] [rbp+70h] BYREF\n  __m128i v97; // [rsp+100h] [rbp+80h] BYREF\n  __int128 v98; // [rsp+110h] [rbp+90h]\n  char v99; // [rsp+120h] [rbp+A0h]\n  __int64 v100; // [rsp+128h] [rbp+A8h] BYREF\n  void *Buf1; // [rsp+130h] [rbp+B0h]\n  __int64 v102; // [rsp+138h] [rbp+B8h] BYREF\n  unsigned __int8 *v103; // [rsp+140h] [rbp+C0h] BYREF\n  unsigned __int8 *v104; // [rsp+148h] [rbp+C8h]\n  unsigned __int8 *v105; // [rsp+150h] [rbp+D0h]\n  size_t v106; // [rsp+158h] [rbp+D8h]\n  __m128i v107; // [rsp+160h] [rbp+E0h] BYREF\n  void *Block[2]; // [rsp+170h] [rbp+F0h]\n  __int128 v109; // [rsp+180h] [rbp+100h]\n  __int128 v110; // [rsp+190h] [rbp+110h]\n  __int64 v111; // [rsp+1A0h] [rbp+120h]\n  __int64 v112; // [rsp+1A8h] [rbp+128h]\n  int v113; // [rsp+1B0h] [rbp+130h]\n  __int64 v114; // [rsp+1B8h] [rbp+138h]\n  __int128 v115; // [rsp+1C0h] [rbp+140h] BYREF\n  char *v116; // [rsp+1D0h] [rbp+150h]\n  __int128 v117; // [rsp+1D8h] [rbp+158h] BYREF\n  __int64 v118; // [rsp+1E8h] [rbp+168h]\n  __int64 v119; // [rsp+1F0h] [rbp+170h]\n  __int64 v120; // [rsp+1F8h] [rbp+178h]\n  __int64 v121; // [rsp+200h] [rbp+180h]\n\n  v121 = -2; /*0x142965e8b*/\n  v89 = 0; /*0x142965e9d*/\n  *(_QWORD *)&v90 = 0; /*0x142965ea2*/\n  *((_QWORD *)&v90 + 1) = 15; /*0x142965eaa*/\n  v91 = 0; /*0x142965eb2*/\n  *(_QWORD *)&v92 = 0; /*0x142965eb7*/\n  *((_QWORD *)&v92 + 1) = 15; /*0x142965ebf*/\n  v93 = 0; /*0x142965ec7*/\n  *(_QWORD *)&v94 = 0; /*0x142965ecc*/\n  *((_QWORD *)&v94 + 1) = 15; /*0x142965ed4*/\n  v95 = 0; /*0x142965edc*/\n  v96.m128i_i64[0] = 0; /*0x142965ee1*/\n  v96.m128i_i64[1] = 15; /*0x142965ee9*/\n  v99 = 0; /*0x142965ef1*/\n  v84 = a2; /*0x142965f06*/\n  sub_140D17270(&v115, a2, &sub_140D15F50); /*0x142965f0a*/\n  for ( i = v115; ; i += 32 ) /*0x142965f1b*/\n  {\n    if ( i == *((_QWORD *)&v115 + 1) ) /*0x142965f37*/\n      goto LABEL_60; /*0x142965f37*/\n    v4 = (char *)i; /*0x142965f42*/\n    if ( *(_QWORD *)(i + 24) >= 0x10u ) /*0x142965f45*/\n      v4 = *(char **)i; /*0x142965f47*/\n    v5 = *(_QWORD *)(i + 16); /*0x142965f4a*/\n    if ( v5 >= 0xB ) /*0x142965f52*/\n    {\n      v6 = *v4 + 32; /*0x142965f63*/\n      if ( (unsigned __int8)(*v4 - 65) >= 0x1Au ) /*0x142965f67*/\n        v6 = *v4; /*0x142965f67*/\n      if ( v6 == 97 ) /*0x142965f6f*/\n      {\n        v7 = v4[1]; /*0x142965f71*/\n        v8 = v7 + 32; /*0x142965f81*/\n        if ( (unsigned __int8)(v7 - 65) >= 0x1Au ) /*0x142965f85*/\n          v8 = v4[1]; /*0x142965f85*/\n        if ( v8 == 61 ) /*0x142965f8d*/\n        {\n          v9 = v4[2]; /*0x142965f8f*/\n          v10 = v9 + 32; /*0x142965f9f*/\n          if ( (unsigned __int8)(v9 - 65) >= 0x1Au ) /*0x142965fa3*/\n            v10 = v4[2]; /*0x142965fa3*/\n          if ( v10 == 105 ) /*0x142965fab*/\n          {\n            v11 = v4[3]; /*0x142965fad*/\n            v12 = v11 + 32; /*0x142965fbd*/\n            if ( (unsigned __int8)(v11 - 65) >= 0x1Au ) /*0x142965fc1*/\n              v12 = v4[3]; /*0x142965fc1*/\n            if ( v12 == 100 ) /*0x142965fc9*/\n            {\n              v13 = v4[4]; /*0x142965fcf*/\n              v14 = v13 + 32; /*0x142965fdf*/\n              if ( (unsigned __int8)(v13 - 65) >= 0x1Au ) /*0x142965fe3*/\n                v14 = v4[4]; /*0x142965fe3*/\n              if ( v14 == 101 ) /*0x142965feb*/\n              {\n                v15 = v4[5]; /*0x142965ff1*/\n                v16 = v15 + 32; /*0x142966001*/\n                if ( (unsigned __int8)(v15 - 65) >= 0x1Au ) /*0x142966005*/\n                  v16 = v4[5]; /*0x142966005*/\n                if ( v16 == 110 ) /*0x14296600d*/\n                {\n                  v17 = v4[6]; /*0x142966013*/\n                  v18 = v17 + 32; /*0x142966023*/\n                  if ( (unsigned __int8)(v17 - 65) >= 0x1Au ) /*0x142966027*/\n                    v18 = v4[6]; /*0x142966027*/\n                  if ( v18 == 116 ) /*0x14296602f*/\n                  {\n                    v19 = v4[7]; /*0x142966035*/\n                    v20 = v19 + 32; /*0x142966045*/\n                    if ( (unsigned __int8)(v19 - 65) >= 0x1Au ) /*0x142966049*/\n                      v20 = v4[7]; /*0x142966049*/\n                    if ( v20 == 105 ) /*0x142966051*/\n                    {\n                      v21 = v4[8]; /*0x142966057*/\n                      v22 = v21 + 32; /*0x142966067*/\n                      if ( (unsigned __int8)(v21 - 65) >= 0x1Au ) /*0x14296606b*/\n                        v22 = v4[8]; /*0x14296606b*/\n                      if ( v22 == 116 ) /*0x142966073*/\n                      {\n                        v23 = v4[9]; /*0x142966079*/\n                        v24 = v23 + 32; /*0x142966089*/\n                        if ( (unsigned __int8)(v23 - 65) >= 0x1Au ) /*0x14296608d*/\n                          v24 = v4[9]; /*0x14296608d*/\n                        if ( v24 == 121 ) /*0x142966095*/\n                        {\n                          v25 = v4[10]; /*0x14296609b*/\n                          v26 = v25 + 32; /*0x1429660ab*/\n                          if ( (unsigned __int8)(v25 - 65) >= 0x1Au ) /*0x1429660af*/\n                            v26 = v4[10]; /*0x1429660af*/\n                          if ( v26 == 58 ) /*0x1429660b7*/\n                            break; /*0x1429660b7*/\n                        }\n                      }\n                    }\n                  }\n                }\n              }\n            }\n          }\n        }\n      }\n    }\n  }\n  v27 = v5 - 11; /*0x1429660bd*/\n  if ( v27 >= 0x15559 ) /*0x1429660c8*/\n  {\n    if ( !(unsigned __int8)sub_142965470(*((_QWORD *)&v115 + 1)) ) /*0x1429660ca*/\n    {\n      v107.m128i_i64[0] = (__int64)\"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x1429660db*/\n      v107.m128i_i32[2] = 1162; /*0x1429660e2*/\n      sub_14007FB40(&qword_1503B3B60, &v107, &byte_1508B080F); /*0x142966101*/\n    }\n    sub_1408AA4F0(&v115); /*0x14296610e*/\n    goto LABEL_63; /*0x142966113*/\n  }\n  v107 = 0; /*0x14296611c*/\n  if ( v27 >= 0x10 ) /*0x142966128*/\n  {\n    v29 = 22; /*0x142966143*/\n    if ( (v27 | 0xF) >= 0x17 ) /*0x142966148*/\n      v29 = v27 | 0xF; /*0x142966148*/\n    if ( (v27 | 0xF) < 0xFFF ) /*0x142966152*/\n    {\n      v28 = (__m128i *)sub_140B9FB50(v29 + 1); /*0x142966179*/\n    }\n    else\n    {\n      v30 = sub_140B9FB50(v29 + 40); /*0x142966158*/\n      v28 = (__m128i *)((v30 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x142966165*/\n      v28[-1].m128i_i64[1] = v30; /*0x142966169*/\n    }\n    v107.m128i_i64[0] = (__int64)v28; /*0x14296617c*/\n  }\n  else\n  {\n    v28 = &v107; /*0x14296612a*/\n    v29 = 15; /*0x142966131*/\n  }\n  Block[0] = (void *)v27; /*0x142966187*/\n  Block[1] = (void *)v29; /*0x14296618e*/\n  memcpy(v28, v4 + 11, v27); /*0x14296619e*/\n  v28->m128i_i8[v27] = 0; /*0x1429661a3*/\n  if ( v99 == 1 ) /*0x1429661af*/\n  {\n    if ( *((_QWORD *)&v98 + 1) >= 0x10u ) /*0x1429661bc*/\n    {\n      v31 = v97.m128i_i64[0]; /*0x1429661be*/\n      if ( (unsigned __int64)(*((_QWORD *)&v98 + 1) + 1LL) >= 0x1000 ) /*0x1429661d0*/\n      {\n        if ( (unsigned __int64)(v97.m128i_i64[0] - 8 - *(_QWORD *)(v97.m128i_i64[0] - 8)) >= 0x20 ) /*0x1429661e1*/\n          goto LABEL_255; /*0x1429661e1*/\n        v31 = *(_QWORD *)(v97.m128i_i64[0] - 8); /*0x1429661ee*/\n      }\n      sub_1500BAE10(v31); /*0x1429661f1*/\n    }\n    v98 = *(_OWORD *)Block; /*0x142966204*/\n    v97 = v107; /*0x14296620b*/\n  }\n  else\n  {\n    v98 = *(_OWORD *)Block; /*0x142966222*/\n    v97 = v107; /*0x142966229*/\n    v99 = 1; /*0x142966230*/\n  }\nLABEL_60:\n  sub_1408AA4F0(&v115); /*0x142966237*/\n  if ( v99 != 1 ) /*0x14296624d*/\n  {\nLABEL_63:\n    v33 = 0; /*0x142966270*/\n    goto LABEL_165; /*0x142966272*/\n  }\n  Buf1 = &v115; /*0x14296625e*/\n  if ( *((_QWORD *)&v98 + 1) < 0x10u ) /*0x142966265*/\n    v32 = &v97; /*0x142966277*/\n  else\n    v32 = (__m128i *)v97.m128i_i64[0]; /*0x142966267*/\n  v83[0] = v32; /*0x14296627e*/\n  v83[1] = v98; /*0x142966282*/\n  v34 = (unsigned __int8 *)v85; /*0x142966286*/\n  sub_140071700(v85, v83, 0); /*0x142966294*/\n  if ( !v88 ) /*0x14296629e*/\n  {\n    if ( !(unsigned __int8)((__int64 (*)(void))sub_142965470)() ) /*0x142966712*/\n    {\n      v107.m128i_i64[0] = (__int64)\"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x142966727*/\n      v107.m128i_i32[2] = 1266; /*0x14296672e*/\n      sub_14007FB40(&qword_1503B3B60, &v107, \"[Identity] Failed to base64-decode a=identity attribute\"); /*0x14296674d*/\n    }\nLABEL_159:\n    v33 = 0; /*0x142966a56*/\n    if ( v88 == 1 ) /*0x142966a5c*/\n      goto LABEL_160; /*0x142966a5c*/\n    goto LABEL_165; /*0x142966a5c*/\n  }\n  v82 = _mm_loadu_si128((const __m128i *)&xmmword_1503B38D0); /*0x1429662ac*/\n  if ( v87 >= 0x10 ) /*0x1429662ba*/\n    v34 = (unsigned __int8 *)v85[0]; /*0x1429662bc*/\n  v103 = v34; /*0x1429662c0*/\n  v104 = v34; /*0x1429662c7*/\n  v105 = &v34[v86]; /*0x1429662d1*/\n  v106 = v86; /*0x1429662d8*/\n  *(_OWORD *)Block = 0; /*0x1429662e3*/\n  v107 = 0; /*0x1429662eb*/\n  *(_QWORD *)&v109 = 0; /*0x1429662f3*/\n  *((_QWORD *)&v109 + 1) = 256; /*0x1429662fe*/\n  LODWORD(v111) = 2; /*0x142966309*/\n  v115 = (unsigned __int64)&v82; /*0x142966317*/\n  LOBYTE(v116) = 0; /*0x142966329*/\n  v117 = 0; /*0x142966330*/\n  v118 = 0; /*0x142966338*/\n  LODWORD(v110) = 0; /*0x142966343*/\n  *((_QWORD *)&v110 + 1) = 0; /*0x14296634d*/\n  sub_14299C860(&v107, &v103); /*0x142966366*/\n  LODWORD(v119) = 0; /*0x14296636b*/\n  if ( (_DWORD)v110 ) /*0x14296637c*/\n    goto LABEL_135; /*0x14296637c*/\n  v120 = a1; /*0x142966382*/\n  v35 = 2; /*0x142966389*/\n  while ( 2 )\n  {\n    v36 = v103; /*0x1429663e1*/\n    v37 = v105; /*0x1429663e8*/\n    if ( v103 == v105 || !*v103 ) /*0x1429663f8*/\n    {\n      if ( !v35 ) /*0x14296675a*/\n      {\n        LOBYTE(v36) = 1; /*0x142966794*/\n        LODWORD(v119) = (_DWORD)v36; /*0x142966796*/\n        goto LABEL_124; /*0x14296679c*/\n      }\n      v44 = (unsigned __int8 *)(v103 - v104); /*0x14296675c*/\n      a1 = v120; /*0x142966769*/\n      switch ( v35 ) /*0x142966788*/\n      {\n        case 2u: /*0x142966788*/\n          v45 = 1; /*0x14296709d*/\n          break; /*0x1429670a2*/\n        case 3u: /*0x142966788*/\n        case 0xCu: /*0x142966788*/\n          v45 = 4; /*0x1429667d3*/\n          break; /*0x1429667d8*/\n        case 4u: /*0x142966788*/\n          v45 = 5; /*0x142967093*/\n          break; /*0x142967098*/\n        case 5u: /*0x142966788*/\n          v45 = 6; /*0x142967089*/\n          break; /*0x14296708e*/\n        case 7u: /*0x142966788*/\n        case 0xBu: /*0x142966788*/\n        case 0xDu: /*0x142966788*/\n          v45 = 3; /*0x14296678a*/\n          break; /*0x14296678f*/\n        default:\n          v45 = 7; /*0x1429670a7*/\n          break; /*0x1429670ac*/\n      }\n      goto LABEL_134; /*0x1429670ac*/\n    }\n    v38 = qword_15031A060; /*0x14296641b*/\n    v39 = *((_BYTE *)qword_15031A060 + 11 * v35 + *((unsigned __int8 *)qword_150319F60 + *v103)); /*0x142966425*/\n    v40 = v39; /*0x142966436*/\n    switch ( v39 )\n    {\n      case 1:\n        v37 = v103; /*0x1429667da*/\n        goto LABEL_127; /*0x1429667da*/\n      case 3:\n      case 7:\n        v41 = 8; /*0x142966443*/\n        if ( v35 != 7 && v35 != 11 ) /*0x142966455*/\n        {\n          if ( v35 == 13 ) /*0x14296645e*/\n            v41 = 5; /*0x142966464*/\n          else\n            v41 = v35; /*0x1429665ab*/\n        }\n        v42 = (int *)Block[1]; /*0x1429665ae*/\n        if ( (__int64)(v109 - (unsigned __int64)Block[1]) <= 3 ) /*0x1429665c3*/\n        {\n          sub_141051E60(&v107, 1); /*0x1429666e6*/\n          v42 = (int *)Block[1]; /*0x1429666ec*/\n        }\n        Block[1] = v42 + 1; /*0x1429665cd*/\n        *v42 = v41; /*0x1429665d4*/\n        v43 = Block[1]; /*0x1429665d7*/\n        if ( (__int64)(v109 - (unsigned __int64)Block[1]) <= 3 ) /*0x1429665ec*/\n        {\n          sub_141051E60(&v107, 1); /*0x142966700*/\n          v43 = Block[1]; /*0x142966706*/\n        }\n        Block[1] = v43 + 1; /*0x1429665f6*/\n        *v43 = 0; /*0x1429665fd*/\n        if ( v39 == 3 ) /*0x142966615*/\n        {\n          if ( !(_BYTE)v116 ) /*0x142966619*/\n            LOBYTE(v116) = 1; /*0x14296661b*/\n          if ( ++*((_QWORD *)&v115 + 1) > *(_QWORD *)v115 ) /*0x142966636*/\n          {\nLABEL_121:\n            v44 = (unsigned __int8 *)(v103 - v104); /*0x14296679e*/\n            v45 = 16; /*0x1429667ac*/\n            goto LABEL_133; /*0x1429667b1*/\n          }\n          if ( *(_BYTE *)(v115 + 9) == 1 ) /*0x142966640*/\n          {\n            if ( *((_QWORD *)&v117 + 1) == v118 ) /*0x142966650*/\n            {\n              sub_14299DA40(&v117); /*0x1429666d6*/\n            }\n            else\n            {\n              LODWORD(v102) = 0; /*0x142966652*/\n              sub_1408D7FC0(*((_QWORD *)&v117 + 1), &v102, &v100); /*0x14296666d*/\n              *((_QWORD *)&v117 + 1) += 64LL; /*0x142966673*/\n            }\n          }\n        }\n        else\n        {\n          if ( !(_BYTE)v116 ) /*0x14296667f*/\n          {\n            LOBYTE(v116) = 1; /*0x142966681*/\n            if ( *(_BYTE *)(v115 + 8) ) /*0x142966688*/\n              goto LABEL_121; /*0x142966688*/\n          }\n          if ( ++*((_QWORD *)&v115 + 1) > *(_QWORD *)v115 ) /*0x1429666a6*/\n            goto LABEL_121; /*0x1429666a6*/\n        }\n        if ( v103 != v105 ) /*0x1429666ba*/\n          ++v103; /*0x1429666c3*/\n        goto LABEL_71; /*0x1429666ca*/\n      case 4:\n        LOBYTE(v38) = 1; /*0x14296657b*/\n        sub_14299C9C0(&v107, &v103, &v115, v38); /*0x14296657e*/\n        v40 = 4; /*0x142966584*/\n        goto LABEL_70; /*0x142966589*/\n      case 5:\n        sub_14299CD60(&v107, &v103, &v115); /*0x14296654a*/\n        v40 = 5; /*0x142966550*/\n        goto LABEL_70; /*0x142966555*/\n      case 6:\n        if ( v35 == 12 ) /*0x1429664bd*/\n        {\n          v44 = (unsigned __int8 *)(v103 - v104); /*0x142966807*/\nLABEL_130:\n          v45 = 4; /*0x14296680e*/\nLABEL_133:\n          a1 = v120; /*0x142966821*/\nLABEL_134:\n          LODWORD(v110) = v45; /*0x14296682c*/\n          *((_QWORD *)&v110 + 1) = v44; /*0x142966832*/\n          LODWORD(v119) = 0; /*0x142966839*/\n          goto LABEL_135; /*0x142966839*/\n        }\n        Block[1] = (char *)Block[1] - 8; /*0x1429664ce*/\n        v40 = *(_DWORD *)Block[1]; /*0x1429664d5*/\n        if ( *(_BYTE *)(v115 + 9) == 1 ) /*0x1429664e3*/\n        {\n          sub_1408BBBE0(*((_QWORD *)&v117 + 1) - 64LL); /*0x1429664f0*/\n          *((_QWORD *)&v117 + 1) -= 64LL; /*0x1429664f5*/\n          v36 = v103; /*0x1429664fd*/\n          v37 = v105; /*0x142966504*/\n        }\n        --*((_QWORD *)&v115 + 1); /*0x14296650b*/\n        if ( v40 == 2 ) /*0x14296651a*/\n          v40 = 0; /*0x14296651a*/\n        if ( v36 != v37 ) /*0x142966520*/\n          goto LABEL_90; /*0x142966520*/\nLABEL_91:\n        if ( v40 != 1 ) /*0x142966532*/\n        {\nLABEL_71:\n          sub_14299C860(&v107, &v103); /*0x1429663c7*/\n          v35 = v40; /*0x1429663d9*/\n          if ( (_DWORD)v110 ) /*0x1429663db*/\n            goto LABEL_123; /*0x1429663db*/\n          continue; /*0x1429663db*/\n        }\n        if ( !(_DWORD)v110 ) /*0x1429667ba*/\n        {\nLABEL_127:\n          v44 = (unsigned __int8 *)(v37 - v104); /*0x1429667e0*/\n          switch ( v35 ) /*0x1429667fe*/\n          {\n            case 0u: /*0x1429667fe*/\n              v45 = 2; /*0x142966800*/\n              break; /*0x142966805*/\n            case 2u: /*0x1429667fe*/\n              v45 = 1; /*0x142967101*/\n              break; /*0x142967106*/\n            case 3u: /*0x1429667fe*/\n            case 0xCu: /*0x1429667fe*/\n              goto LABEL_130;\n            case 4u: /*0x1429667fe*/\n              v45 = 5; /*0x1429670f7*/\n              break; /*0x1429670fc*/\n            case 5u: /*0x1429667fe*/\n              v45 = 6; /*0x14296710b*/\n              break; /*0x142967110*/\n            case 7u: /*0x1429667fe*/\n            case 0xBu: /*0x1429667fe*/\n            case 0xDu: /*0x1429667fe*/\n              goto LABEL_132;\n            default:\n              v45 = 7; /*0x142967115*/\n              break; /*0x14296711a*/\n          }\n          goto LABEL_133; /*0x14296711a*/\n        }\nLABEL_123:\n        LODWORD(v119) = 0; /*0x1429667bc*/\nLABEL_124:\n        a1 = v120; /*0x1429667c6*/\nLABEL_135:\n        v46 = Block[0]; /*0x142966843*/\n        Block[1] = Block[0]; /*0x14296684a*/\n        v47 = v117; /*0x142966851*/\n        if ( (_QWORD)v117 ) /*0x14296685b*/\n        {\n          v48 = *((_QWORD *)&v117 + 1); /*0x14296685d*/\n          if ( (_QWORD)v117 != *((_QWORD *)&v117 + 1) ) /*0x142966867*/\n          {\n            do /*0x14296687f*/\n            {\n              sub_1408BBBE0(v47); /*0x142966873*/\n              v47 += 64; /*0x142966878*/\n            }\n            while ( v47 != v48 ); /*0x14296687f*/\n            v47 = v117; /*0x142966881*/\n          }\n          if ( (unsigned __int64)(v118 - v47) >= 0x1000 ) /*0x142966899*/\n          {\n            if ( (unsigned __int64)(v47 - 8 - *(_QWORD *)(v47 - 8)) < 0x20 ) /*0x1429668aa*/\n            {\n              v47 = *(_QWORD *)(v47 - 8); /*0x1429668b4*/\n              goto LABEL_142; /*0x1429668b4*/\n            }\n            goto LABEL_255; /*0x1429668aa*/\n          }\nLABEL_142:\n          sub_1500BAE10(v47); /*0x1429668b7*/\n          v46 = Block[0]; /*0x1429668bf*/\n        }\n        free(v46); /*0x1429668c6*/\n        if ( v107.m128i_i64[1] ) /*0x1429668d6*/\n          sub_1500BAE10(v107.m128i_i64[1]); /*0x1429668dd*/\n        if ( !(_BYTE)v119 ) /*0x1429668e9*/\n        {\n          if ( !(unsigned __int8)((__int64 (*)(void))sub_142965470)() ) /*0x142966a19*/\n          {\n            v107.m128i_i64[0] = (__int64)\"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x142966a2a*/\n            v107.m128i_i32[2] = 1370; /*0x142966a31*/\n            sub_14007FB40( /*0x142966a50*/\n              &qword_1503B3B60,\n              &v107,\n              \"[Identity] a=identity payload is invalid JSON, is not an object, exceeds the nesting limit, or contains duplicate keys\");\n          }\n          goto LABEL_159; /*0x142966a50*/\n        }\n        v110 = 0; /*0x1429668f3*/\n        v109 = 0; /*0x1429668fb*/\n        *(_OWORD *)Block = 0; /*0x142966903*/\n        v107 = 0; /*0x14296690b*/\n        v111 = 0; /*0x142966913*/\n        v112 = 1024; /*0x14296691e*/\n        v113 = 0; /*0x142966929*/\n        v114 = 0; /*0x142966933*/\n        v50 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142966958*/\n                          off_1538E3BF8[0],\n                          40);\n        if ( !v50 ) /*0x14296695e*/\n          sub_141320A60(40); /*0x14296725f*/\n        *v50 = 0; /*0x142966964*/\n        v50[1] = 0x10000; /*0x14296696b*/\n        *((_OWORD *)v50 + 1) = 0; /*0x142966977*/\n        v50[4] = 0; /*0x14296697c*/\n        Block[0] = v50; /*0x142966984*/\n        Block[1] = v50; /*0x14296698b*/\n        v51 = (_QWORD *)v85[0]; /*0x142966992*/\n        v52 = v86; /*0x142966996*/\n        v53 = v87; /*0x14296699a*/\n        v54 = v85; /*0x1429669a2*/\n        v55 = (char *)v85; /*0x1429669a6*/\n        if ( v87 >= 0x10 ) /*0x1429669a9*/\n          v55 = (char *)v85[0]; /*0x1429669a9*/\n        if ( v86 >= 0x8000001 ) /*0x1429669b4*/\n        {\n          v107 = 0; /*0x1429669ba*/\n          goto LABEL_152; /*0x1429669ba*/\n        }\n        if ( v86 >= 0x6000000 )\n        {\n          LOBYTE(v49) = 1; /*0x142966d4e*/\n          sub_1425C1C80(\n            v49,\n            2,\n            17,\n            \"JSON document is approaching the maximum allowed size: %zu bytes loaded, %zu bytes maximum. Consider reducin\"\n            \"g or splitting the document where possible, or raise this issue if further increases in size are expected.\",\n            v86,\n            0x8000000u);\n          *(_QWORD *)&v115 = v55; /*0x142966d61*/\n          *((_QWORD *)&v115 + 1) = v55; /*0x142966d68*/\n          v67 = &v55[v52]; /*0x142966d6f*/\n          v116 = &v55[v52]; /*0x142966d73*/\n          *(_QWORD *)&v117 = v52; /*0x142966d7a*/\n          v103 = (unsigned __int8 *)&v115; /*0x142966d88*/\n          goto LABEL_194; /*0x142966d8f*/\n        }\n        *(_QWORD *)&v115 = v55; /*0x142966d91*/\n        *((_QWORD *)&v115 + 1) = v55; /*0x142966d98*/\n        v67 = &v55[v86]; /*0x142966d9f*/\n        v116 = &v55[v86]; /*0x142966da3*/\n        *(_QWORD *)&v117 = v86; /*0x142966daa*/\n        v103 = (unsigned __int8 *)&v115; /*0x142966db8*/\n        if ( v86 ) /*0x142966dc2*/\n        {\nLABEL_194:\n          v68 = *v55; /*0x142966dc4*/\n          if ( *v55 != -17 ) /*0x142966dca*/\n            goto LABEL_199; /*0x142966dca*/\n          if ( v53 >= 0x10 ) /*0x142966dd0*/\n            v54 = v51; /*0x142966dd0*/\n          v55 = (char *)v54 + 1; /*0x142966dd7*/\n          *(_QWORD *)&v115 = (char *)v54 + 1; /*0x142966dda*/\n          if ( v52 != 1 ) /*0x142966de5*/\n          {\n            v68 = *v55; /*0x142966de7*/\nLABEL_199:\n            if ( v68 == -69 ) /*0x142966ded*/\n            {\n              *(_QWORD *)&v115 = ++v55; /*0x142966df2*/\n              if ( v55 != v67 ) /*0x142966dfc*/\n              {\n                v68 = *v55; /*0x142966dfe*/\n                goto LABEL_202; /*0x142966dfe*/\n              }\n            }\n            else\n            {\nLABEL_202:\n              if ( v68 == -65 ) /*0x142966e04*/\n                *(_QWORD *)&v115 = v55 + 1; /*0x142966e09*/\n            }\n          }\n        }\n        sub_14299E200(&v107, &v103); /*0x142966e1e*/\n        if ( v113 || v107.m128i_i16[7] != 3 ) /*0x142966e39*/\n        {\nLABEL_152:\n          if ( !(unsigned __int8)((__int64 (*)(void))sub_142965470)() ) /*0x1429669c2*/\n          {\n            *(_QWORD *)&v115 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x1429669d3*/\n            DWORD2(v115) = 1458; /*0x1429669da*/\n            sub_14007FB40(&qword_1503B3B60, &v115, \"[Identity] a=identity payload is not a JSON object\"); /*0x1429669f9*/\n          }\n          goto LABEL_154; /*0x1429669f9*/\n        }\n        v69 = (unsigned __int64)&aAssertion[0x405000000000000LL]; /*0x142966e5c*/\n        *((_QWORD *)&v115 + 1) = &aAssertion[0x405000000000000LL]; /*0x142966e5f*/\n        *(_QWORD *)&v115 = 9; /*0x142966e66*/\n        v70 = v107.m128i_i64[1] & 0xFFFFFFFFFFFFLL; /*0x142966e81*/\n        v71 = v107.m128i_u32[0]; /*0x142966e84*/\n        v72 = v107.m128i_i64[1] & 0xFFFFFFFFFFFFLL; /*0x142966e8b*/\n        if ( !v107.m128i_i32[0] ) /*0x142966e91*/\n          goto LABEL_224; /*0x142966e91*/\n        v73 = a1; /*0x142966e97*/\n        v74 = 32LL * v107.m128i_u32[0]; /*0x142966e9d*/\n        v75 = (v69 & 0x1000000000000000LL) != 0; /*0x142966eb7*/\n        v76 = 9; /*0x142966ebc*/\n        if ( (v69 & 0x1000000000000000LL) != 0 ) /*0x142966ec1*/\n          v76 = (unsigned int)(13 - (char)((unsigned __int16)((unsigned __int64)\"assertion\" >> 32) >> 8)); /*0x142966ec1*/\n        v119 = v70 + v74; /*0x142966ec9*/\n        v77 = Buf1; /*0x142966ed0*/\n        if ( !v75 ) /*0x142966ed7*/\n          v77 = (void *)((unsigned __int64)\"assertion\" & 0xFFFFFFFFFFFFLL); /*0x142966ed7*/\n        Buf1 = v77; /*0x142966edb*/\n        v72 = v107.m128i_i64[1] & 0xFFFFFFFFFFFFLL; /*0x142966ee2*/\n        while ( 2 ) /*0x142966f04*/\n        {\n          if ( (*(_WORD *)(v72 + 14) & 0x1000) != 0 ) /*0x142966f04*/\n          {\n            if ( (_DWORD)v76 == 13 - *(char *)(v72 + 13) ) /*0x142966f1d*/\n            {\nLABEL_217:\n              v78 = (void *)(*(_QWORD *)(v72 + 8) & 0xFFFFFFFFFFFFLL); /*0x142966f1f*/\n              if ( (*(_WORD *)(v72 + 14) & 0x1000) != 0 ) /*0x142966f2b*/\n                v78 = (void *)v72; /*0x142966f2b*/\n              if ( Buf1 == v78 || !memcmp(Buf1, v78, v76) ) /*0x142966f3e*/\n                goto LABEL_223; /*0x142966f45*/\n            }\n          }\n          else if ( (_DWORD)v76 == *(_DWORD *)v72 ) /*0x142966f0b*/\n          {\n            goto LABEL_217; /*0x142966f0b*/\n          }\n          v72 += 32; /*0x142966ef0*/\n          v74 -= 32; /*0x142966ef4*/\n          if ( v74 ) /*0x142966ef8*/\n            continue; /*0x142966ef8*/\n          break;\n        }\n        v72 = v119; /*0x142966f49*/\nLABEL_223:\n        a1 = v73; /*0x142966f50*/\nLABEL_224:\n        if ( v72 == 32 * v71 + v70 || (*(_BYTE *)(v72 + 31) & 4) == 0 ) /*0x142966f68*/\n        {\n          if ( !(unsigned __int8)sub_14299C740() ) /*0x142966f6a*/\n          {\n            *(_QWORD *)&v115 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x142966f7f*/\n            DWORD2(v115) = 1507; /*0x142966f86*/\n            sub_14007FB40(&qword_1503B3B60, &v115, \"[Identity] a=identity envelope is missing string `assertion` field\"); /*0x142966fa5*/\n          }\n          goto LABEL_154; /*0x142966fab*/\n        }\n        sub_1427B0DD0(&v107, &v103, \"idp\"); /*0x142966fc5*/\n        if ( v103 == (unsigned __int8 *)((v107.m128i_i64[1] & 0xFFFFFFFFFFFFLL) + 32LL * v107.m128i_u32[0]) /*0x142966ff7*/\n          || *((_WORD *)v103 + 15) != 3 )\n        {\n          if ( !(unsigned __int8)sub_14299C740() ) /*0x1429670b1*/\n          {\n            *(_QWORD *)&v115 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x1429670c6*/\n            DWORD2(v115) = 1555; /*0x1429670cd*/\n            sub_14007FB40(&qword_1503B3B60, &v115, \"[Identity] a=identity envelope is missing object `idp` field\"); /*0x1429670ec*/\n          }\nLABEL_154:\n          v33 = 0; /*0x1429669ff*/\n        }\n        else\n        {\n          sub_1427B0DD0(v103 + 16, &v102, \"domain\"); /*0x14296700f*/\n          if ( v102 == (*((_QWORD *)v103 + 3) & 0xFFFFFFFFFFFFLL) + 32LL * *((unsigned int *)v103 + 4) /*0x14296703d*/\n            || (*(_BYTE *)(v102 + 31) & 4) == 0 )\n          {\n            if ( !(unsigned __int8)((__int64 (*)(void))sub_142965470)() ) /*0x142967043*/\n            {\n              *(_QWORD *)&v115 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x142967058*/\n              DWORD2(v115) = 1602; /*0x14296705f*/\n              sub_14007FB40( /*0x14296707e*/\n                &qword_1503B3B60,\n                &v115,\n                \"[Identity] a=identity envelope is missing string `idp.domain` field\");\n            }\n            goto LABEL_154; /*0x142967084*/\n          }\n          sub_1427B0DD0(v103 + 16, &v100, \"protocol\"); /*0x142967131*/\n          if ( v100 == (*((_QWORD *)v103 + 3) & 0xFFFFFFFFFFFFLL) + 32LL * *((unsigned int *)v103 + 4) /*0x14296715f*/\n            || (*(_BYTE *)(v100 + 31) & 4) == 0 )\n          {\n            if ( !(unsigned __int8)((__int64 (*)(void))sub_142965470)() ) /*0x142967161*/\n            {\n              *(_QWORD *)&v115 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x142967176*/\n              DWORD2(v115) = 1650; /*0x14296717d*/\n              sub_14007FB40( /*0x14296719c*/\n                &qword_1503B3B60,\n                &v115,\n                \"[Identity] a=identity envelope is missing string `idp.protocol` field\");\n            }\n            goto LABEL_154; /*0x1429671a2*/\n          }\n          v79 = (void *)(*(_QWORD *)(v72 + 24) & 0xFFFFFFFFFFFFLL); /*0x1429671be*/\n          if ( (*(_WORD *)(v72 + 30) & 0x1000) != 0 ) /*0x1429671d4*/\n            v79 = (void *)(v72 + 16); /*0x1429671d4*/\n          sub_14299C750(&v89, v79); /*0x1429671db*/\n          v80 = (void *)(*(_QWORD *)(v102 + 24) & 0xFFFFFFFFFFFFLL); /*0x1429671f6*/\n          if ( (*(_WORD *)(v102 + 30) & 0x1000) != 0 ) /*0x142967207*/\n            v80 = (void *)(v102 + 16); /*0x142967207*/\n          sub_14299C750(&v91, v80); /*0x142967212*/\n          v81 = (void *)(*(_QWORD *)(v100 + 24) & 0xFFFFFFFFFFFFLL); /*0x142967230*/\n          if ( (*(_WORD *)(v100 + 30) & 0x1000) != 0 ) /*0x142967243*/\n            v81 = (void *)(v100 + 16); /*0x142967243*/\n          v33 = 1; /*0x142967247*/\n          sub_14299C750(&v93, v81); /*0x14296724f*/\n        }\n        sub_1409DA440(&v107); /*0x142966a08*/\n        if ( v88 != 1 ) /*0x142966a11*/\n          goto LABEL_165; /*0x142966a11*/\nLABEL_160:\n        if ( v87 < 0x10 ) /*0x142966a66*/\n          goto LABEL_165; /*0x142966a66*/\n        v56 = v85[0]; /*0x142966a68*/\n        if ( v87 + 1 < 0x1000 ) /*0x142966a77*/\n          goto LABEL_164; /*0x142966a77*/\n        if ( (unsigned __int64)(v85[0] - 8LL - *(_QWORD *)(v85[0] - 8LL)) >= 0x20 ) /*0x142966a88*/\n          goto LABEL_255; /*0x142966a88*/\n        v56 = *(_QWORD *)(v85[0] - 8LL); /*0x142966a95*/\nLABEL_164:\n        sub_1500BAE10(v56); /*0x142966a98*/\nLABEL_165:\n        if ( v99 != 1 || *((_QWORD *)&v98 + 1) < 0x10u ) /*0x142966ab1*/\n          goto LABEL_171; /*0x142966ab1*/\n        v57 = v97.m128i_i64[0]; /*0x142966ab3*/\n        if ( (unsigned __int64)(*((_QWORD *)&v98 + 1) + 1LL) < 0x1000 ) /*0x142966ac5*/\n          goto LABEL_170; /*0x142966ac5*/\n        if ( (unsigned __int64)(v97.m128i_i64[0] - 8 - *(_QWORD *)(v97.m128i_i64[0] - 8)) >= 0x20 ) /*0x142966ad6*/\n          goto LABEL_255; /*0x142966ad6*/\n        v57 = *(_QWORD *)(v97.m128i_i64[0] - 8); /*0x142966ae3*/\nLABEL_170:\n        sub_1500BAE10(v57); /*0x142966ae6*/\nLABEL_171:\n        if ( !v33 ) /*0x142966aed*/\n        {\n          *(_BYTE *)(a1 + 128) = 0; /*0x142966c78*/\n          goto LABEL_183; /*0x142966c78*/\n        }\n        v58 = &v107; /*0x142966af3*/\n        sub_142965480(&v107, v84); /*0x142966b01*/\n        if ( Block[0] == (void *)18 ) /*0x142966b0f*/\n        {\n          if ( Block[1] >= (void *)0x10 ) /*0x142966b19*/\n            v58 = (__m128i *)v107.m128i_i64[0]; /*0x142966b1b*/\n          if ( _mm_movemask_epi8( /*0x142966b4b*/\n                 _mm_and_si128(\n                   _mm_cmpeq_epi8(_mm_cvtsi32_si128(v58[1].m128i_u16[0]), (__m128i)xmmword_1503B2CC0),\n                   _mm_cmpeq_epi8(_mm_loadu_si128(v58), (__m128i)xmmword_1503B2CB0))) == 0xFFFF )\n          {\n            if ( !(unsigned __int8)sub_142965470(v59) ) /*0x142966ca0*/\n            {\n              *(_QWORD *)&v115 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp\"; /*0x142966cb1*/\n              DWORD2(v115) = 2066; /*0x142966cb8*/\n              sub_14007FB40( /*0x142966cd7*/\n                &qword_1503B3B60,\n                &v115,\n                \"[Identity] Remote SDP has no a=fingerprint lines; rejecting identity assertion\");\n            }\n            *(_BYTE *)(a1 + 128) = 0; /*0x142966cdd*/\n            if ( Block[1] < (void *)0x10 ) /*0x142966cf1*/\n              goto LABEL_183; /*0x142966cf1*/\n            v66 = v107.m128i_i64[0]; /*0x142966cf3*/\n            if ( (unsigned __int64)Block[1] + 1 >= 0x1000 ) /*0x142966d05*/\n            {\n              if ( (unsigned __int64)(v107.m128i_i64[0] - 8 - *(_QWORD *)(v107.m128i_i64[0] - 8)) >= 0x20 ) /*0x142966d16*/\n                goto LABEL_255; /*0x142966d16*/\n              v66 = *(_QWORD *)(v107.m128i_i64[0] - 8); /*0x142966d23*/\n            }\n            sub_1500BAE10(v66); /*0x142966d26*/\n            goto LABEL_183; /*0x142966d2b*/\n          }\n        }\n        if ( v96.m128i_i64[1] < 0x10uLL ) /*0x142966b59*/\n          goto LABEL_181; /*0x142966b59*/\n        v60 = v95.m128i_i64[0]; /*0x142966b5b*/\n        if ( (unsigned __int64)(v96.m128i_i64[1] + 1) < 0x1000 ) /*0x142966b6a*/\n          goto LABEL_180; /*0x142966b6a*/\n        if ( (unsigned __int64)(v95.m128i_i64[0] - 8 - *(_QWORD *)(v95.m128i_i64[0] - 8)) >= 0x20 ) /*0x142966b7b*/\nLABEL_255:\n          invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14296726a*/\n        v60 = *(_QWORD *)(v95.m128i_i64[0] - 8); /*0x142966b88*/\nLABEL_180:\n        sub_1500BAE10(v60); /*0x142966b8b*/\nLABEL_181:\n        v96 = *(__m128i *)Block; /*0x142966b90*/\n        v95 = v107; /*0x142966ba6*/\n        Block[0] = nullptr; /*0x142966ba9*/\n        Block[1] = (void *)15; /*0x142966bb4*/\n        v107.m128i_i8[0] = 0; /*0x142966bbf*/\n        v61 = v89; /*0x142966bc6*/\n        *(_OWORD *)(a1 + 16) = v90; /*0x142966bce*/\n        *(_OWORD *)a1 = v61; /*0x142966bd4*/\n        *(_QWORD *)&v90 = 0; /*0x142966bd9*/\n        *((_QWORD *)&v90 + 1) = 15; /*0x142966be1*/\n        LOBYTE(v89) = 0; /*0x142966be9*/\n        v62 = v91; /*0x142966bf1*/\n        *(_OWORD *)(a1 + 48) = v92; /*0x142966bf8*/\n        *(_OWORD *)(a1 + 32) = v62; /*0x142966bfe*/\n        *(_QWORD *)&v92 = 0; /*0x142966c04*/\n        *((_QWORD *)&v92 + 1) = 15; /*0x142966c0c*/\n        LOBYTE(v91) = 0; /*0x142966c14*/\n        v63 = v93; /*0x142966c18*/\n        *(_OWORD *)(a1 + 80) = v94; /*0x142966c22*/\n        *(_OWORD *)(a1 + 64) = v63; /*0x142966c28*/\n        *(_QWORD *)&v94 = 0; /*0x142966c2e*/\n        *((_QWORD *)&v94 + 1) = 15; /*0x142966c36*/\n        LOBYTE(v93) = 0; /*0x142966c3e*/\n        v64 = _mm_loadu_si128(&v95); /*0x142966c42*/\n        *(__m128i *)(a1 + 112) = _mm_loadu_si128(&v96); /*0x142966c4b*/\n        *(__m128i *)(a1 + 96) = v64; /*0x142966c52*/\n        v96.m128i_i64[0] = 0; /*0x142966c59*/\n        v96.m128i_i64[1] = 15; /*0x142966c61*/\n        v95.m128i_i8[0] = 0; /*0x142966c69*/\n        *(_BYTE *)(a1 + 128) = 1; /*0x142966c6d*/\nLABEL_183:\n        sub_140923AA0(&v89); /*0x142966c81*/\n        return a1;\n      case 8:\n        sub_14299CD60(&v107, &v103, &v115); /*0x14296659b*/\n        v40 = 8; /*0x1429665a1*/\n        goto LABEL_70; /*0x1429665a6*/\n      case 9:\n        if ( v35 != 11 ) /*0x14296648b*/\n        {\n          Block[1] = (char *)Block[1] - 8; /*0x14296649c*/\n          v40 = *(_DWORD *)Block[1]; /*0x1429664a3*/\n          --*((_QWORD *)&v115 + 1); /*0x1429664a6*/\n          if ( v40 == 2 ) /*0x1429664b5*/\n            v40 = 0; /*0x1429664b5*/\nLABEL_90:\n          v103 = v36 + 1; /*0x142966522*/\n          v37 = v36 + 1; /*0x14296652c*/\n          goto LABEL_91; /*0x14296652c*/\n        }\n        v44 = (unsigned __int8 *)(v103 - v104); /*0x142966815*/\nLABEL_132:\n        v45 = 3; /*0x14296681c*/\n        goto LABEL_133; /*0x14296681c*/\n      case 11:\n      case 12:\n        ++v103; /*0x142966472*/\n        ++*((_DWORD *)Block[1] - 1); /*0x142966480*/\n        goto LABEL_71; /*0x142966483*/\n      case 13:\n        ++v103; /*0x14296655d*/\n        v40 = 13; /*0x142966564*/\n        goto LABEL_71; /*0x142966569*/\n      default:\n        sub_14299CD60(&v107, &v103, &v115); /*0x1429663b2*/\n        v40 = 0; /*0x1429663b8*/\nLABEL_70:\n        if ( !(_DWORD)v110 ) /*0x1429663c1*/\n          goto LABEL_71; /*0x1429663c1*/\n        goto LABEL_123; /*0x1429663c1*/\n    }\n  }\n}",
  "refs": [
    {
      "addr": "0x140d17270",
      "name": "sub_140D17270"
    },
    {
      "addr": "0x140d15f50",
      "name": "sub_140D15F50"
    },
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
      "addr": "0x1508b080f",
      "name": "byte_1508B080F"
    },
    {
      "addr": "0x142965470",
      "name": "sub_142965470"
    },
    {
      "addr": "0x1408aa4f0",
      "name": "sub_1408AA4F0"
    },
    {
      "addr": "0x140b9fb50",
      "name": "sub_140B9FB50"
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
      "addr": "0x140071700",
      "name": "sub_140071700"
    },
    {
      "addr": "0x1508b59b7",
      "name": "aIdentityFailed_0",
      "string": "[Identity] Failed to base64-decode a=identity attribute"
    },
    {
      "addr": "0x1503b38d0",
      "name": "xmmword_1503B38D0"
    },
    {
      "addr": "0x14299c860",
      "name": "sub_14299C860"
    },
    {
      "addr": "0x15031a060",
      "name": "qword_15031A060"
    },
    {
      "addr": "0x150319f60",
      "name": "qword_150319F60"
    },
    {
      "addr": "0x141051e60",
      "name": "sub_141051E60"
    },
    {
      "addr": "0x14299da40",
      "name": "sub_14299DA40"
    },
    {
      "addr": "0x1408d7fc0",
      "name": "sub_1408D7FC0"
    },
    {
      "addr": "0x14299c9c0",
      "name": "sub_14299C9C0"
    },
    {
      "addr": "0x14299cd60",
      "name": "sub_14299CD60"
    },
    {
      "addr": "0x1408bbbe0",
      "name": "sub_1408BBBE0"
    },
    {
      "addr": "0x150cccbe8",
      "name": "__imp_free"
    },
    {
      "addr": "0x15081ca84",
      "name": "aIdentityAIdent_0",
      "string": "[Identity] a=identity payload is invalid JSON, is not an object, exceeds the nesting limit, or contains duplicate keys"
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
      "addr": "0x1425c1c80",
      "name": "sub_1425C1C80"
    },
    {
      "addr": "0x150b70474",
      "name": "aJsonDocumentIs",
      "string": "JSON document is approaching the maximum allowed size: %zu bytes loaded, %zu bytes maximum. Consider reducing or splitting the document where possible, or raise this issue if further increases in size are expected."
    },
    {
      "addr": "0x14299e200",
      "name": "sub_14299E200"
    },
    {
      "addr": "0x15081abe0",
      "name": "aIdentityAIdent",
      "string": "[Identity] a=identity payload is not a JSON object"
    },
    {
      "addr": "0x15086ecf9",
      "name": "aAssertion",
      "string": "assertion"
    },
    {
      "addr": "0x1500cbf20",
      "name": "memcmp"
    },
    {
      "addr": "0x1508f1db8",
      "name": "aIdentityAIdent_1",
      "string": "[Identity] a=identity envelope is missing string `assertion` field"
    },
    {
      "addr": "0x14299c740",
      "name": "sub_14299C740"
    },
    {
      "addr": "0x1427b0dd0",
      "name": "sub_1427B0DD0"
    },
    {
      "addr": "0x150865232",
      "name": "aV2iIdp",
      "string": "v2i_idp"
    },
    {
      "addr": "0x1508f1d7b",
      "name": "aIdentityAIdent_3",
      "string": "[Identity] a=identity envelope is missing object `idp` field"
    },
    {
      "addr": "0x15087fa3f",
      "name": "aDomain",
      "string": "domain"
    },
    {
      "addr": "0x1508f1dfb",
      "name": "aIdentityAIdent_2",
      "string": "[Identity] a=identity envelope is missing string `idp.domain` field"
    },
    {
      "addr": "0x15088f546",
      "name": "aProtocol",
      "string": "protocol"
    },
    {
      "addr": "0x1508f1e3f",
      "name": "aIdentityAIdent_4",
      "string": "[Identity] a=identity envelope is missing string `idp.protocol` field"
    },
    {
      "addr": "0x14299c750",
      "name": "sub_14299C750"
    },
    {
      "addr": "0x1409da440",
      "name": "sub_1409DA440"
    },
    {
      "addr": "0x142965480",
      "name": "sub_142965480"
    },
    {
      "addr": "0x15086ec43",
      "name": "aIdentityRemote",
      "string": "[Identity] Remote SDP has no a=fingerprint lines; rejecting identity assertion"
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
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x140923aa0",
      "name": "sub_140923AA0"
    }
  ]
}
```
