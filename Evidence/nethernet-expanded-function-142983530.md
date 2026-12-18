# NetherNet function 0x142983530

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142983530",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_142983530(__int64 a1, __int64 a2)\n{\n  _BYTE *v3; // rbx\n  __int64 v4; // r12\n  const char *v5; // rbx\n  size_t v6; // rax\n  const char *v7; // rbx\n  size_t v8; // rax\n  const char *v9; // rbx\n  size_t v10; // rax\n  const char *v11; // rbx\n  size_t v12; // rax\n  _BYTE *v13; // r13\n  _BYTE *v14; // r13\n  _BYTE *v15; // r13\n  signed __int64 v16; // r13\n  unsigned __int64 v17; // rax\n  unsigned __int64 v18; // rsi\n  unsigned __int64 v19; // rcx\n  unsigned __int64 v20; // rdi\n  __int64 v21; // r15\n  __int64 v22; // r14\n  __int64 v23; // rax\n  char *v24; // r14\n  signed __int64 v25; // rbx\n  unsigned __int64 v26; // rax\n  unsigned __int64 v27; // rsi\n  unsigned __int64 v28; // rcx\n  unsigned __int64 v29; // rdi\n  __int64 v30; // r15\n  __int64 v31; // r14\n  __int64 v32; // rax\n  char *v33; // r14\n  signed __int64 v34; // rbx\n  unsigned __int64 v35; // rax\n  unsigned __int64 v36; // rsi\n  unsigned __int64 v37; // rcx\n  unsigned __int64 v38; // rdi\n  __int64 v39; // r15\n  __int64 v40; // r14\n  __int64 v41; // rax\n  char *v42; // r14\n  signed __int64 v43; // rbx\n  unsigned __int64 v44; // rax\n  unsigned __int64 v45; // rsi\n  unsigned __int64 v46; // rcx\n  unsigned __int64 v47; // rdi\n  __int64 v48; // r15\n  __int64 v49; // r14\n  __int64 v50; // rax\n  char *v51; // r14\n  char *v52; // r8\n  char *v53; // rcx\n  const void *v54; // rdx\n  void *v55; // rcx\n  char *v56; // r8\n  char *v57; // rcx\n  const void *v58; // rdx\n  void *v59; // rcx\n  char *v60; // r8\n  char *v61; // rcx\n  const void *v62; // rdx\n  void *v63; // rcx\n  char *v64; // r8\n  char *v65; // rcx\n  const void *v66; // rdx\n  void *v67; // rcx\n  __int64 result; // rax\n  __int64 v69[8]; // [rsp+28h] [rbp-58h] BYREF\n  _BYTE v70[16]; // [rsp+68h] [rbp-18h] BYREF\n  _BYTE v71[16]; // [rsp+78h] [rbp-8h] BYREF\n  __int64 v72; // [rsp+88h] [rbp+8h]\n  __int64 v73; // [rsp+90h] [rbp+10h]\n\n  v73 = -2; /*0x14298354b*/\n  v72 = a1; /*0x142983556*/\n  if ( dword_1539D6340 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142983579*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539D6340); /*0x142984185*/\n    if ( dword_1539D6340 == -1 ) /*0x142984191*/\n    {\n      atexit(sub_142984330); /*0x14298419e*/\n      Init_thread_footer(&dword_1539D6340); /*0x1429841aa*/\n    }\n  }\n  if ( dword_1539D6360 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x14298359e*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539D6360); /*0x1429841bb*/\n    if ( dword_1539D6360 == -1 ) /*0x1429841c7*/\n    {\n      atexit(sub_1429843B0); /*0x1429841d4*/\n      Init_thread_footer(&dword_1539D6360); /*0x1429841e0*/\n    }\n  }\n  if ( dword_1539D6380 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x1429835c3*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539D6380); /*0x1429841f1*/\n    if ( dword_1539D6380 == -1 ) /*0x1429841fd*/\n    {\n      atexit(sub_142984430); /*0x14298420a*/\n      Init_thread_footer(&dword_1539D6380); /*0x142984216*/\n    }\n  }\n  if ( dword_1539D63A0 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x1429835e8*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539D63A0); /*0x142984227*/\n    if ( dword_1539D63A0 == -1 ) /*0x142984233*/\n    {\n      atexit(sub_1429844B0); /*0x142984240*/\n      Init_thread_footer(&dword_1539D63A0); /*0x14298424c*/\n    }\n  }\n  sub_14007AA30(a2, v71); /*0x1429835f5*/\n  sub_14007AA90(a2, v70); /*0x142983602*/\n  while ( (unsigned __int8)sub_14007A2F0(v71, v70) ) /*0x14298364a*/\n  {\n    v4 = sub_14007A2E0(v71); /*0x14298365a*/\n    if ( dword_1539D63B8 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x14298367c*/\n                                     + 4LL) )\n    {\n      sub_1500BE3C0(&dword_1539D63B8); /*0x142983f19*/\n      if ( dword_1539D63B8 == -1 ) /*0x142983f25*/\n      {\n        qword_1539D63A8 = (void *)\"transport\"; /*0x142983f32*/\n        qword_1539D63B0 = strlen(\"transport\"); /*0x142983f3e*/\n        Init_thread_footer(&dword_1539D63B8); /*0x142983f4c*/\n      }\n    }\n    if ( dword_1539D63D0 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x1429836a1*/\n                                     + 4LL) )\n    {\n      sub_1500BE3C0(&dword_1539D63D0); /*0x142983f5d*/\n      if ( dword_1539D63D0 == -1 ) /*0x142983f69*/\n      {\n        qword_1539D63C0 = (void *)\"local-candidate\"; /*0x142983f76*/\n        qword_1539D63C8 = strlen(\"local-candidate\"); /*0x142983f82*/\n        Init_thread_footer(&dword_1539D63D0); /*0x142983f90*/\n      }\n    }\n    if ( dword_1539D63E8 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x1429836c6*/\n                                     + 4LL) )\n    {\n      sub_1500BE3C0(&dword_1539D63E8); /*0x142983fa1*/\n      if ( dword_1539D63E8 == -1 ) /*0x142983fad*/\n      {\n        qword_1539D63D8 = (void *)\"remote-candidate\"; /*0x142983fba*/\n        qword_1539D63E0 = strlen(\"remote-candidate\"); /*0x142983fc6*/\n        Init_thread_footer(&dword_1539D63E8); /*0x142983fd4*/\n      }\n    }\n    if ( dword_1539D6400 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x1429836eb*/\n                                     + 4LL) )\n    {\n      sub_1500BE3C0(&dword_1539D6400); /*0x142983fe5*/\n      if ( dword_1539D6400 == -1 ) /*0x142983ff1*/\n      {\n        qword_1539D63F0 = (void *)\"candidate-pair\"; /*0x142983ffe*/\n        qword_1539D63F8 = strlen(\"candidate-pair\"); /*0x14298400a*/\n        Init_thread_footer(&dword_1539D6400); /*0x142984018*/\n      }\n    }\n    v5 = (const char *)(*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v4 + 16LL))(v4); /*0x142983703*/\n    v6 = strlen(v5); /*0x142983709*/\n    if ( qword_1539D63B0 == v6 && (!v6 || !memcmp(qword_1539D63A8, v5, v6)) ) /*0x14298372d*/\n    {\n      v3 = *(&xmmword_1539D6328 + 1); /*0x142983610*/\n      if ( *(&xmmword_1539D6328 + 1) != (void *)qword_1539D6338 ) /*0x14298361e*/\n      {\n        *(_QWORD *)*(&xmmword_1539D6328 + 1) = v4; /*0x142983624*/\n        *(&xmmword_1539D6328 + 1) = (char *)*(&xmmword_1539D6328 + 1) + 8; /*0x142983627*/\n        goto LABEL_8; /*0x142983627*/\n      }\n      v16 = (_BYTE *)*(&xmmword_1539D6328 + 1) - (_BYTE *)xmmword_1539D6328; /*0x14298388d*/\n      v17 = ((_BYTE *)*(&xmmword_1539D6328 + 1) - (_BYTE *)xmmword_1539D6328) >> 3; /*0x142983897*/\n      v18 = v17 + 1; /*0x14298389b*/\n      v19 = 0x1FFFFFFFFFFFFFFFLL - (v17 >> 1); /*0x1429838b2*/\n      v20 = v17 + (v17 >> 1); /*0x1429838b5*/\n      if ( v20 <= v17 + 1 ) /*0x1429838bb*/\n        v20 = v17 + 1; /*0x1429838bb*/\n      if ( v17 > v19 ) /*0x1429838c2*/\n        v20 = 0x1FFFFFFFFFFFFFFFLL; /*0x1429838c2*/\n      if ( v20 >> 61 ) /*0x1429838c9*/\n        sub_1408AA080(v19, 0x1FFFFFFFFFFFFFFFLL); /*0x142984146*/\n      if ( v20 ) /*0x1429838d6*/\n      {\n        if ( v20 >= 0x200 ) /*0x1429838eb*/\n        {\n          if ( v20 >= 0x1FFFFFFFFFFFFFFCLL ) /*0x1429838fe*/\n            sub_1408AA080(v19, 0x1FFFFFFFFFFFFFFFLL); /*0x142984178*/\n          v21 = 8 * v20 + 39; /*0x142983904*/\n          v22 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142983920*/\n                  off_1538E3BF8[0],\n                  v21);\n          if ( !v22 ) /*0x142983926*/\n            sub_141320A60(v21); /*0x142983edd*/\n          v23 = v22; /*0x14298392c*/\n          v24 = (char *)((v22 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x142983933*/\n          *((_QWORD *)v24 - 1) = v23; /*0x142983937*/\n          goto LABEL_79; /*0x14298393b*/\n        }\n        v24 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 1))( /*0x142983b7a*/\n                        off_1538E3BF8[0],\n                        8 * v20);\n        if ( !v24 ) /*0x142983b80*/\n        {\n          sub_141320A60(8 * v20); /*0x142983b85*/\n          goto LABEL_78; /*0x142983b85*/\n        }\n      }\n      else\n      {\nLABEL_78:\n        v24 = nullptr; /*0x142983b8b*/\n      }\nLABEL_79:\n      *(_QWORD *)&v24[v16] = v4; /*0x142983b8e*/\n      if ( v3 == *(&xmmword_1539D6328 + 1) ) /*0x142983b99*/\n      {\n        v54 = xmmword_1539D6328; /*0x142983bc9*/\n        v53 = v24; /*0x142983bd3*/\n        v52 = (char *)(v3 - (_BYTE *)xmmword_1539D6328); /*0x142983bd6*/\n      }\n      else\n      {\n        memmove(v24, xmmword_1539D6328, v3 - (_BYTE *)xmmword_1539D6328); /*0x142983bb2*/\n        v52 = (char *)((_BYTE *)*(&xmmword_1539D6328 + 1) - v3); /*0x142983bbe*/\n        v53 = &v24[v16 + 8]; /*0x142983bc1*/\n        v54 = v3; /*0x142983bc4*/\n      }\n      memmove(v53, v54, (size_t)v52); /*0x142983bd9*/\n      v55 = xmmword_1539D6328; /*0x142983bde*/\n      if ( xmmword_1539D6328 ) /*0x142983be8*/\n      {\n        if ( (unsigned __int64)(qword_1539D6338 - (_QWORD)xmmword_1539D6328) >= 0x1000 ) /*0x142983bfb*/\n        {\n          if ( (unsigned __int64)xmmword_1539D6328 - *((_QWORD *)xmmword_1539D6328 - 1) - 8 >= 0x20 ) /*0x142983c0c*/\n            goto LABEL_142; /*0x142983c0c*/\n          v55 = *((void **)xmmword_1539D6328 - 1); /*0x142983c16*/\n        }\n        sub_1500BAE10(v55); /*0x142983c19*/\n      }\n      xmmword_1539D6328 = v24; /*0x142983c1e*/\n      *(&xmmword_1539D6328 + 1) = &v24[8 * v18]; /*0x142983c29*/\n      qword_1539D6338 = (__int64)&v24[8 * v20]; /*0x142983c34*/\n      goto LABEL_8; /*0x142983c3b*/\n    }\n    v7 = (const char *)(*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v4 + 16LL))(v4); /*0x14298374c*/\n    v8 = strlen(v7); /*0x142983752*/\n    if ( qword_1539D63C8 == v8 && (!v8 || !memcmp(qword_1539D63C0, v7, v8)) ) /*0x142983776*/\n    {\n      v14 = *(&xmmword_1539D6348 + 1); /*0x142983840*/\n      if ( *(&xmmword_1539D6348 + 1) != (void *)qword_1539D6358 ) /*0x14298384e*/\n      {\n        *(_QWORD *)*(&xmmword_1539D6348 + 1) = v4; /*0x142983854*/\n        *(&xmmword_1539D6348 + 1) = (char *)*(&xmmword_1539D6348 + 1) + 8; /*0x142983858*/\n        goto LABEL_8; /*0x142983860*/\n      }\n      v25 = (_BYTE *)*(&xmmword_1539D6348 + 1) - (_BYTE *)xmmword_1539D6348; /*0x142983943*/\n      v26 = ((_BYTE *)*(&xmmword_1539D6348 + 1) - (_BYTE *)xmmword_1539D6348) >> 3; /*0x14298394d*/\n      v27 = v26 + 1; /*0x142983951*/\n      v28 = 0x1FFFFFFFFFFFFFFFLL - (v26 >> 1); /*0x142983968*/\n      v29 = v26 + (v26 >> 1); /*0x14298396b*/\n      if ( v29 <= v26 + 1 ) /*0x142983971*/\n        v29 = v26 + 1; /*0x142983971*/\n      if ( v26 > v28 ) /*0x142983978*/\n        v29 = 0x1FFFFFFFFFFFFFFFLL; /*0x142983978*/\n      if ( v29 >> 61 ) /*0x14298397f*/\n        sub_1408AA080(v28, 0x1FFFFFFFFFFFFFFFLL); /*0x142984166*/\n      if ( v29 ) /*0x14298398c*/\n      {\n        if ( v29 >= 0x200 ) /*0x1429839a1*/\n        {\n          if ( v29 >= 0x1FFFFFFFFFFFFFFCLL ) /*0x1429839b4*/\n            sub_1408AA080(v28, 0x1FFFFFFFFFFFFFFFLL); /*0x142984256*/\n          v30 = 8 * v29 + 39; /*0x1429839ba*/\n          v31 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429839d6*/\n                  off_1538E3BF8[0],\n                  v30);\n          if ( !v31 ) /*0x1429839dc*/\n            sub_141320A60(v30); /*0x142983eeb*/\n          v32 = v31; /*0x1429839e2*/\n          v33 = (char *)((v31 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x1429839e9*/\n          *((_QWORD *)v33 - 1) = v32; /*0x1429839ed*/\n          goto LABEL_91; /*0x1429839f1*/\n        }\n        v33 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 1))( /*0x142983c58*/\n                        off_1538E3BF8[0],\n                        8 * v29);\n        if ( !v33 ) /*0x142983c5e*/\n        {\n          sub_141320A60(8 * v29); /*0x142983c63*/\n          goto LABEL_90; /*0x142983c63*/\n        }\n      }\n      else\n      {\nLABEL_90:\n        v33 = nullptr; /*0x142983c69*/\n      }\nLABEL_91:\n      *(_QWORD *)&v33[v25] = v4; /*0x142983c6c*/\n      if ( v14 == *(&xmmword_1539D6348 + 1) ) /*0x142983c77*/\n      {\n        v58 = xmmword_1539D6348; /*0x142983ca7*/\n        v57 = v33; /*0x142983cb1*/\n        v56 = (char *)(v14 - (_BYTE *)xmmword_1539D6348); /*0x142983cb4*/\n      }\n      else\n      {\n        memmove(v33, xmmword_1539D6348, v14 - (_BYTE *)xmmword_1539D6348); /*0x142983c90*/\n        v56 = (char *)((_BYTE *)*(&xmmword_1539D6348 + 1) - v14); /*0x142983c9c*/\n        v57 = &v33[v25 + 8]; /*0x142983c9f*/\n        v58 = v14; /*0x142983ca2*/\n      }\n      memmove(v57, v58, (size_t)v56); /*0x142983cb7*/\n      v59 = xmmword_1539D6348; /*0x142983cbc*/\n      if ( xmmword_1539D6348 ) /*0x142983cc6*/\n      {\n        if ( (unsigned __int64)(qword_1539D6358 - (_QWORD)xmmword_1539D6348) >= 0x1000 ) /*0x142983cd9*/\n        {\n          if ( (unsigned __int64)xmmword_1539D6348 - *((_QWORD *)xmmword_1539D6348 - 1) - 8 >= 0x20 ) /*0x142983cea*/\n            goto LABEL_142; /*0x142983cea*/\n          v59 = *((void **)xmmword_1539D6348 - 1); /*0x142983cf4*/\n        }\n        sub_1500BAE10(v59); /*0x142983cf7*/\n      }\n      xmmword_1539D6348 = v33; /*0x142983cfc*/\n      *(&xmmword_1539D6348 + 1) = &v33[8 * v27]; /*0x142983d07*/\n      qword_1539D6358 = (__int64)&v33[8 * v29]; /*0x142983d12*/\n      goto LABEL_8; /*0x142983d19*/\n    }\n    v9 = (const char *)(*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v4 + 16LL))(v4); /*0x142983795*/\n    v10 = strlen(v9); /*0x14298379b*/\n    if ( qword_1539D63E0 != v10 || v10 && memcmp(qword_1539D63D8, v9, v10) ) /*0x1429837bf*/\n    {\n      v11 = (const char *)(*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v4 + 16LL))(v4); /*0x1429837de*/\n      v12 = strlen(v11); /*0x1429837e4*/\n      if ( qword_1539D63F8 != v12 || v12 && memcmp(qword_1539D63F0, v11, v12) ) /*0x142983808*/\n        goto LABEL_8; /*0x14298380f*/\n      v13 = *(&xmmword_1539D6388 + 1); /*0x142983815*/\n      if ( *(&xmmword_1539D6388 + 1) != (void *)qword_1539D6398 ) /*0x142983823*/\n      {\n        *(_QWORD *)*(&xmmword_1539D6388 + 1) = v4; /*0x142983829*/\n        *(&xmmword_1539D6388 + 1) = (char *)*(&xmmword_1539D6388 + 1) + 8; /*0x14298382d*/\n        goto LABEL_8; /*0x142983835*/\n      }\n      v43 = (_BYTE *)*(&xmmword_1539D6388 + 1) - (_BYTE *)xmmword_1539D6388; /*0x142983aaf*/\n      v44 = ((_BYTE *)*(&xmmword_1539D6388 + 1) - (_BYTE *)xmmword_1539D6388) >> 3; /*0x142983ab9*/\n      v45 = v44 + 1; /*0x142983abd*/\n      v46 = 0x1FFFFFFFFFFFFFFFLL - (v44 >> 1); /*0x142983ad4*/\n      v47 = v44 + (v44 >> 1); /*0x142983ad7*/\n      if ( v47 <= v44 + 1 ) /*0x142983add*/\n        v47 = v44 + 1; /*0x142983add*/\n      if ( v44 > v46 ) /*0x142983ae4*/\n        v47 = 0x1FFFFFFFFFFFFFFFLL; /*0x142983ae4*/\n      if ( v47 >> 61 ) /*0x142983aeb*/\n        sub_1408AA080(v46, 0x1FFFFFFFFFFFFFFFLL); /*0x142984172*/\n      if ( v47 ) /*0x142983af8*/\n      {\n        if ( v47 >= 0x200 ) /*0x142983b0d*/\n        {\n          if ( v47 >= 0x1FFFFFFFFFFFFFFCLL ) /*0x142983b20*/\n            sub_1408AA080(v46, 0x1FFFFFFFFFFFFFFFLL); /*0x142984262*/\n          v48 = 8 * v47 + 39; /*0x142983b26*/\n          v49 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142983b42*/\n                  off_1538E3BF8[0],\n                  v48);\n          if ( !v49 ) /*0x142983b48*/\n            sub_141320A60(v48); /*0x142983f07*/\n          v50 = v49; /*0x142983b4e*/\n          v51 = (char *)((v49 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x142983b55*/\n          *((_QWORD *)v51 - 1) = v50; /*0x142983b59*/\n          goto LABEL_115; /*0x142983b5d*/\n        }\n        v51 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 1))( /*0x142983e14*/\n                        off_1538E3BF8[0],\n                        8 * v47);\n        if ( !v51 ) /*0x142983e1a*/\n        {\n          sub_141320A60(8 * v47); /*0x142983e1f*/\n          goto LABEL_114; /*0x142983e1f*/\n        }\n      }\n      else\n      {\nLABEL_114:\n        v51 = nullptr; /*0x142983e25*/\n      }\nLABEL_115:\n      *(_QWORD *)&v51[v43] = v4; /*0x142983e28*/\n      if ( v13 == *(&xmmword_1539D6388 + 1) ) /*0x142983e33*/\n      {\n        v66 = xmmword_1539D6388; /*0x142983e63*/\n        v65 = v51; /*0x142983e6d*/\n        v64 = (char *)(v13 - (_BYTE *)xmmword_1539D6388); /*0x142983e70*/\n      }\n      else\n      {\n        memmove(v51, xmmword_1539D6388, v13 - (_BYTE *)xmmword_1539D6388); /*0x142983e4c*/\n        v64 = (char *)((_BYTE *)*(&xmmword_1539D6388 + 1) - v13); /*0x142983e58*/\n        v65 = &v51[v43 + 8]; /*0x142983e5b*/\n        v66 = v13; /*0x142983e5e*/\n      }\n      memmove(v65, v66, (size_t)v64); /*0x142983e73*/\n      v67 = xmmword_1539D6388; /*0x142983e78*/\n      if ( xmmword_1539D6388 ) /*0x142983e82*/\n      {\n        if ( (unsigned __int64)(qword_1539D6398 - (_QWORD)xmmword_1539D6388) >= 0x1000 ) /*0x142983e95*/\n        {\n          if ( (unsigned __int64)xmmword_1539D6388 - *((_QWORD *)xmmword_1539D6388 - 1) - 8 >= 0x20 ) /*0x142983ea6*/\nLABEL_142:\n            invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14298414c*/\n          v67 = *((void **)xmmword_1539D6388 - 1); /*0x142983eb0*/\n        }\n        sub_1500BAE10(v67); /*0x142983eb3*/\n      }\n      xmmword_1539D6388 = v51; /*0x142983eb8*/\n      *(&xmmword_1539D6388 + 1) = &v51[8 * v45]; /*0x142983ec3*/\n      qword_1539D6398 = (__int64)&v51[8 * v47]; /*0x142983ece*/\n      goto LABEL_8; /*0x142983ed5*/\n    }\n    v15 = *(&xmmword_1539D6368 + 1); /*0x142983865*/\n    if ( *(&xmmword_1539D6368 + 1) != (void *)qword_1539D6378 ) /*0x142983873*/\n    {\n      *(_QWORD *)*(&xmmword_1539D6368 + 1) = v4; /*0x142983879*/\n      *(&xmmword_1539D6368 + 1) = (char *)*(&xmmword_1539D6368 + 1) + 8; /*0x14298387d*/\n      goto LABEL_8; /*0x142983885*/\n    }\n    v34 = (_BYTE *)*(&xmmword_1539D6368 + 1) - (_BYTE *)xmmword_1539D6368; /*0x1429839f9*/\n    v35 = ((_BYTE *)*(&xmmword_1539D6368 + 1) - (_BYTE *)xmmword_1539D6368) >> 3; /*0x142983a03*/\n    v36 = v35 + 1; /*0x142983a07*/\n    v37 = 0x1FFFFFFFFFFFFFFFLL - (v35 >> 1); /*0x142983a1e*/\n    v38 = v35 + (v35 >> 1); /*0x142983a21*/\n    if ( v38 <= v35 + 1 ) /*0x142983a27*/\n      v38 = v35 + 1; /*0x142983a27*/\n    if ( v35 > v37 ) /*0x142983a2e*/\n      v38 = 0x1FFFFFFFFFFFFFFFLL; /*0x142983a2e*/\n    if ( v38 >> 61 ) /*0x142983a35*/\n      sub_1408AA080(v37, 0x1FFFFFFFFFFFFFFFLL); /*0x14298416c*/\n    if ( !v38 ) /*0x142983a42*/\n      goto LABEL_102; /*0x142983a42*/\n    if ( v38 >= 0x200 ) /*0x142983a57*/\n    {\n      if ( v38 >= 0x1FFFFFFFFFFFFFFCLL ) /*0x142983a6a*/\n        sub_1408AA080(v37, 0x1FFFFFFFFFFFFFFFLL); /*0x14298425c*/\n      v39 = 8 * v38 + 39; /*0x142983a70*/\n      v40 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142983a8c*/\n              off_1538E3BF8[0],\n              v39);\n      if ( !v40 ) /*0x142983a92*/\n        sub_141320A60(v39); /*0x142983ef9*/\n      v41 = v40; /*0x142983a98*/\n      v42 = (char *)((v40 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x142983a9f*/\n      *((_QWORD *)v42 - 1) = v41; /*0x142983aa3*/\n      goto LABEL_103; /*0x142983aa7*/\n    }\n    v42 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 1))( /*0x142983d36*/\n                    off_1538E3BF8[0],\n                    8 * v38);\n    if ( !v42 ) /*0x142983d3c*/\n    {\n      sub_141320A60(8 * v38); /*0x142983d41*/\nLABEL_102:\n      v42 = nullptr; /*0x142983d47*/\n    }\nLABEL_103:\n    *(_QWORD *)&v42[v34] = v4; /*0x142983d4a*/\n    if ( v15 == *(&xmmword_1539D6368 + 1) ) /*0x142983d55*/\n    {\n      v62 = xmmword_1539D6368; /*0x142983d85*/\n      v61 = v42; /*0x142983d8f*/\n      v60 = (char *)(v15 - (_BYTE *)xmmword_1539D6368); /*0x142983d92*/\n    }\n    else\n    {\n      memmove(v42, xmmword_1539D6368, v15 - (_BYTE *)xmmword_1539D6368); /*0x142983d6e*/\n      v60 = (char *)((_BYTE *)*(&xmmword_1539D6368 + 1) - v15); /*0x142983d7a*/\n      v61 = &v42[v34 + 8]; /*0x142983d7d*/\n      v62 = v15; /*0x142983d80*/\n    }\n    memmove(v61, v62, (size_t)v60); /*0x142983d95*/\n    v63 = xmmword_1539D6368; /*0x142983d9a*/\n    if ( xmmword_1539D6368 ) /*0x142983da4*/\n    {\n      if ( (unsigned __int64)(qword_1539D6378 - (_QWORD)xmmword_1539D6368) >= 0x1000 ) /*0x142983db7*/\n      {\n        if ( (unsigned __int64)xmmword_1539D6368 - *((_QWORD *)xmmword_1539D6368 - 1) - 8 >= 0x20 ) /*0x142983dc8*/\n          goto LABEL_142; /*0x142983dc8*/\n        v63 = *((void **)xmmword_1539D6368 - 1); /*0x142983dd2*/\n      }\n      sub_1500BAE10(v63); /*0x142983dd5*/\n    }\n    xmmword_1539D6368 = v42; /*0x142983dda*/\n    *(&xmmword_1539D6368 + 1) = &v42[8 * v36]; /*0x142983de5*/\n    qword_1539D6378 = (__int64)&v42[8 * v38]; /*0x142983df0*/\nLABEL_8:\n    sub_14007A270(v71); /*0x142983630*/\n  }\n  sub_14007A220(v70); /*0x142984026*/\n  sub_14007A220(v71); /*0x14298402f*/\n  v69[0] = (__int64)xmmword_1539D6388; /*0x142984054*/\n  v69[1] = ((_BYTE *)*(&xmmword_1539D6388 + 1) - (_BYTE *)xmmword_1539D6388) >> 3; /*0x142984058*/\n  v69[2] = (__int64)xmmword_1539D6368; /*0x142984071*/\n  v69[3] = ((_BYTE *)*(&xmmword_1539D6368 + 1) - (_BYTE *)xmmword_1539D6368) >> 3; /*0x142984075*/\n  v69[4] = (__int64)xmmword_1539D6348; /*0x14298408e*/\n  v69[5] = ((_BYTE *)*(&xmmword_1539D6348 + 1) - (_BYTE *)xmmword_1539D6348) >> 3; /*0x142984092*/\n  v69[6] = (__int64)xmmword_1539D6328; /*0x1429840ab*/\n  v69[7] = ((_BYTE *)*(&xmmword_1539D6328 + 1) - (_BYTE *)xmmword_1539D6328) >> 3; /*0x1429840af*/\n  sub_14B65A010((_Mtx_t)(v72 + 1048), (__int64)v69); /*0x1429840c8*/\n  if ( xmmword_1539D6328 != *(&xmmword_1539D6328 + 1) ) /*0x1429840dc*/\n    *(&xmmword_1539D6328 + 1) = xmmword_1539D6328; /*0x1429840de*/\n  if ( xmmword_1539D6348 != *(&xmmword_1539D6348 + 1) ) /*0x1429840f3*/\n    *(&xmmword_1539D6348 + 1) = xmmword_1539D6348; /*0x1429840f5*/\n  if ( xmmword_1539D6368 != *(&xmmword_1539D6368 + 1) ) /*0x14298410a*/\n    *(&xmmword_1539D6368 + 1) = xmmword_1539D6368; /*0x14298410c*/\n  if ( xmmword_1539D6388 != *(&xmmword_1539D6388 + 1) ) /*0x142984121*/\n    *(&xmmword_1539D6388 + 1) = xmmword_1539D6388; /*0x142984123*/\n  result = v72; /*0x14298412a*/\n  *(_BYTE *)(v72 + 57) = 0; /*0x14298412e*/\n  return result; /*0x142984132*/\n}",
  "refs": [
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x1539d6340",
      "name": "dword_1539D6340"
    },
    {
      "addr": "0x1500bae50",
      "name": "atexit"
    },
    {
      "addr": "0x142984330",
      "name": "sub_142984330"
    },
    {
      "addr": "0x1500be480",
      "name": "_Init_thread_footer"
    },
    {
      "addr": "0x153910ee8",
      "name": "TlsIndex"
    },
    {
      "addr": "0x1539d6360",
      "name": "dword_1539D6360"
    },
    {
      "addr": "0x1429843b0",
      "name": "sub_1429843B0"
    },
    {
      "addr": "0x1539d6380",
      "name": "dword_1539D6380"
    },
    {
      "addr": "0x142984430",
      "name": "sub_142984430"
    },
    {
      "addr": "0x1539d63a0",
      "name": "dword_1539D63A0"
    },
    {
      "addr": "0x1429844b0",
      "name": "sub_1429844B0"
    },
    {
      "addr": "0x14007aa30",
      "name": "sub_14007AA30"
    },
    {
      "addr": "0x14007aa90",
      "name": "sub_14007AA90"
    },
    {
      "addr": "0x14007a2e0",
      "name": "sub_14007A2E0"
    },
    {
      "addr": "0x1539d63b8",
      "name": "dword_1539D63B8"
    },
    {
      "addr": "0x1539d63a8",
      "name": "qword_1539D63A8"
    },
    {
      "addr": "0x1500f9ace",
      "name": "aTransport",
      "string": "transport"
    },
    {
      "addr": "0x1539d63b0",
      "name": "qword_1539D63B0"
    },
    {
      "addr": "0x1500cc370",
      "name": "strlen"
    },
    {
      "addr": "0x1539d63d0",
      "name": "dword_1539D63D0"
    },
    {
      "addr": "0x1539d63c0",
      "name": "qword_1539D63C0"
    },
    {
      "addr": "0x1500f99e0",
      "name": "aLocalCandidate",
      "string": "local-candidate"
    },
    {
      "addr": "0x1539d63c8",
      "name": "qword_1539D63C8"
    },
    {
      "addr": "0x1539d63e8",
      "name": "dword_1539D63E8"
    },
    {
      "addr": "0x1539d63d8",
      "name": "qword_1539D63D8"
    },
    {
      "addr": "0x1500f99f0",
      "name": "aRemoteCandidat",
      "string": "remote-candidate"
    },
    {
      "addr": "0x1539d63e0",
      "name": "qword_1539D63E0"
    },
    {
      "addr": "0x1539d6400",
      "name": "dword_1539D6400"
    },
    {
      "addr": "0x1539d63f0",
      "name": "qword_1539D63F0"
    },
    {
      "addr": "0x1500f99af",
      "name": "aCandidatePair",
      "string": "candidate-pair"
    },
    {
      "addr": "0x1539d63f8",
      "name": "qword_1539D63F8"
    },
    {
      "addr": "0x1539d6328",
      "name": "xmmword_1539D6328"
    },
    {
      "addr": "0x1539d6338",
      "name": "qword_1539D6338"
    },
    {
      "addr": "0x1408aa080",
      "name": "sub_1408AA080"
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
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1500cbf20",
      "name": "memcmp"
    },
    {
      "addr": "0x1539d6348",
      "name": "xmmword_1539D6348"
    },
    {
      "addr": "0x1539d6358",
      "name": "qword_1539D6358"
    },
    {
      "addr": "0x1539d6388",
      "name": "xmmword_1539D6388"
    },
    {
      "addr": "0x1539d6398",
      "name": "qword_1539D6398"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1539d6368",
      "name": "xmmword_1539D6368"
    },
    {
      "addr": "0x1539d6378",
      "name": "qword_1539D6378"
    },
    {
      "addr": "0x14007a270",
      "name": "sub_14007A270"
    },
    {
      "addr": "0x14007a2f0",
      "name": "sub_14007A2F0"
    },
    {
      "addr": "0x14007a220",
      "name": "sub_14007A220"
    },
    {
      "addr": "0x14b65a010",
      "name": "sub_14B65A010"
    }
  ]
}
```
