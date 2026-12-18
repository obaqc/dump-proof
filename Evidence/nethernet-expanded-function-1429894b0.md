# NetherNet function 0x1429894B0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; object bases require verification.

```json
{
  "addr": "0x1429894B0",
  "code": "// Hidden C++ exception states: #wind=6\nbool __fastcall sub_1429894B0(__int64 a1, __int128 *a2, __int64 a3, int a4)\n{\n  __int64 v4; // r15\n  _Mtx_t v7; // r14\n  struct _Mtx_internal_imp_t *v8; // rbx\n  __int64 v9; // rax\n  bool v10; // zf\n  __int64 v11; // r12\n  char *v12; // rax\n  char *v13; // rbx\n  char *v14; // r13\n  signed __int64 v15; // r14\n  unsigned __int64 v16; // rax\n  __int64 v17; // r15\n  __int64 v18; // rax\n  unsigned __int64 v19; // r15\n  __int64 v20; // rcx\n  char *v21; // r8\n  __int64 v22; // rdx\n  struct _Mtx_internal_imp_t *v23; // rsi\n  unsigned __int64 v24; // r14\n  char *v25; // rax\n  __int64 v26; // rcx\n  char *v27; // r14\n  char *v28; // r15\n  char v29; // bl\n  _BYTE *v30; // rax\n  _QWORD *v31; // r12\n  unsigned __int64 v32; // rax\n  __int128 v33; // xmm0\n  __int64 v34; // rax\n  volatile signed __int32 *v35; // r15\n  __int64 v36; // r13\n  __int64 v37; // r12\n  unsigned __int64 v38; // rax\n  __int128 v39; // xmm0\n  __int64 v40; // r15\n  struct _Mtx_internal_imp_t *v41; // r13\n  _QWORD *v42; // r14\n  _QWORD *v43; // r12\n  __int64 v44; // rbx\n  __int64 v45; // rdi\n  _QWORD *v46; // rbx\n  _QWORD *v47; // r14\n  __int64 v49; // r14\n  unsigned __int64 v50; // rcx\n  __int64 v51; // rdx\n  __int128 v52; // xmm1\n  __int128 v53; // xmm2\n  __int128 v54; // [rsp+88h] [rbp-50h] BYREF\n  __int64 v55; // [rsp+98h] [rbp-40h]\n  __int128 v56; // [rsp+A8h] [rbp-30h]\n  __int64 (__fastcall *v57)(); // [rsp+B8h] [rbp-20h]\n  __int128 v58; // [rsp+C8h] [rbp-10h] BYREF\n  __int64 (__fastcall *v59)(); // [rsp+D8h] [rbp+0h]\n  __int64 (__fastcall *v60)(); // [rsp+E0h] [rbp+8h]\n  _BYTE v61[16]; // [rsp+E8h] [rbp+10h] BYREF\n  __int128 *v62; // [rsp+F8h] [rbp+20h]\n  char *v63; // [rsp+100h] [rbp+28h]\n  __int128 v64; // [rsp+108h] [rbp+30h]\n  _BYTE v65[16]; // [rsp+118h] [rbp+40h] BYREF\n  __int128 v66; // [rsp+128h] [rbp+50h] BYREF\n  unsigned __int64 v67; // [rsp+138h] [rbp+60h]\n  int v68; // [rsp+144h] [rbp+6Ch]\n  __int128 v69; // [rsp+148h] [rbp+70h]\n  unsigned __int64 v70; // [rsp+158h] [rbp+80h]\n  _Mtx_t v71; // [rsp+168h] [rbp+90h]\n  _Mtx_t v72; // [rsp+170h] [rbp+98h]\n  char v73; // [rsp+17Eh] [rbp+A6h] BYREF\n  char v74; // [rsp+17Fh] [rbp+A7h] BYREF\n  __int64 v75; // [rsp+180h] [rbp+A8h]\n\n  v75 = -2; /*0x1429894d2*/\n  v7 = (_Mtx_t)a1; /*0x1429894e3*/\n  v54 = *a2; /*0x1429894e9*/\n  v62 = a2; /*0x1429894ed*/\n  v55 = *((_QWORD *)a2 + 2); /*0x1429894f5*/\n  v8 = (struct _Mtx_internal_imp_t *)(a1 + 48); /*0x1429894f9*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 48)) ) /*0x142989500*/\n  {\n    std::_Throw_Cpp_error(5); /*0x142989ba8*/\n    goto LABEL_94; /*0x142989ba8*/\n  }\n  if ( *((_DWORD *)v7 + 31) == 0x7FFFFFFF ) /*0x142989515*/\n  {\nLABEL_94:\n    *((_DWORD *)v7 + 31) = 2147483646; /*0x142989bad*/\n    std::_Throw_Cpp_error(6); /*0x142989bba*/\n    goto LABEL_95; /*0x142989bba*/\n  }\n  v63 = (char *)v7 + 128; /*0x142989526*/\n  v9 = sub_1429A8F20((char *)v7 + 128, &v54); /*0x14298952a*/\n  v10 = v9 == *((_QWORD *)v7 + 16); /*0x14298952f*/\n  v68 = a4; /*0x142989536*/\n  if ( v10 ) /*0x142989539*/\n  {\n    v69 = 0; /*0x14298965c*/\n    v70 = 0; /*0x142989660*/\n    v23 = nullptr; /*0x14298966b*/\n    goto LABEL_39; /*0x14298966d*/\n  }\n  v11 = v9; /*0x14298953f*/\n  v71 = v8; /*0x142989542*/\n  v12 = *(char **)(v9 + 56); /*0x142989549*/\n  v13 = *(char **)(v11 + 64); /*0x14298954d*/\n  if ( v12 != v13 ) /*0x142989555*/\n  {\nLABEL_13:\n    while ( 1 ) /*0x1429895fd*/\n    {\n      v20 = *(_QWORD *)v12; /*0x1429895fd*/\n      if ( *(_QWORD *)v12 ) /*0x1429895fd*/\n      {\n        if ( *(_QWORD *)(*(_QWORD *)(v20 + 96) + 128LL) == a3 ) /*0x142989610*/\n          break; /*0x142989610*/\n      }\n      v12 += 8; /*0x1429895f0*/\n      if ( v12 == v13 ) /*0x1429895f7*/\n        goto LABEL_6; /*0x1429895f7*/\n    }\n    v21 = v13 - 8; /*0x142989616*/\n    while ( v21 != v12 ) /*0x142989623*/\n    {\n      v13 = v21; /*0x142989629*/\n      v22 = *(_QWORD *)v21; /*0x14298962c*/\n      if ( *(_QWORD *)v21 ) /*0x14298962c*/\n      {\n        v21 -= 8; /*0x142989638*/\n        if ( *(_QWORD *)(*(_QWORD *)(v22 + 96) + 128LL) == a3 ) /*0x142989643*/\n          continue; /*0x142989643*/\n      }\n      *(_QWORD *)v12 = v22; /*0x142989645*/\n      *(_QWORD *)v13 = v20; /*0x142989648*/\n      v12 += 8; /*0x14298964b*/\n      if ( v13 != v12 ) /*0x142989652*/\n        goto LABEL_13; /*0x142989652*/\n      goto LABEL_6; /*0x142989652*/\n    }\n  }\n  v13 = v12; /*0x14298955b*/\nLABEL_6:\n  v72 = v7; /*0x14298955e*/\n  v14 = *(char **)(v11 + 64); /*0x142989565*/\n  v69 = 0; /*0x142989576*/\n  v70 = 0; /*0x14298957a*/\n  v15 = v14 - v13; /*0x142989585*/\n  if ( v14 != v13 ) /*0x142989585*/\n  {\n    v16 = (v14 - v13) >> 3; /*0x14298958e*/\n    if ( v16 >> 61 ) /*0x142989595*/\n      unknown_libname_1(v16 >> 61); /*0x142989bfb*/\n    if ( v16 < 0x200 ) /*0x1429895a5*/\n    {\n      v19 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), signed __int64))*off_1538E3BF8[0] + 1))( /*0x14298969d*/\n              off_1538E3BF8[0],\n              v15);\n      if ( !v19 ) /*0x1429896a3*/\n      {\n        sub_141320A60(v15); /*0x142989b95*/\n        v19 = 0; /*0x142989b9b*/\n      }\n    }\n    else\n    {\n      v17 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), signed __int64))*off_1538E3BF8[0] + 1))( /*0x1429895c7*/\n              off_1538E3BF8[0],\n              v15 + 39);\n      if ( !v17 ) /*0x1429895cd*/\n        sub_141320A60(v15 + 39); /*0x142989b87*/\n      v18 = v17; /*0x1429895d3*/\n      v19 = (v17 + 39) & 0xFFFFFFFFFFFFFFE0uLL; /*0x1429895da*/\n      *(_QWORD *)(v19 - 8) = v18; /*0x1429895de*/\n    }\n    *(_QWORD *)&v69 = v19; /*0x1429896a9*/\n    v70 = v19 + v15; /*0x1429896b1*/\n    v24 = v15 - 8; /*0x1429896b8*/\n    if ( v24 >= 0x98 /*0x1429896e7*/\n      && ((unsigned __int64)v13 >= v19 + (v24 & 0xFFFFFFFFFFFFFFF8uLL) + 8\n       || v19 >= (unsigned __int64)&v13[(v24 & 0xFFFFFFFFFFFFFFF8uLL) + 8]) )\n    {\n      v49 = (v24 >> 3) + 1; /*0x142989b24*/\n      v50 = v49 & 0xFFFFFFFFFFFFFFFCuLL; /*0x142989b2a*/\n      v23 = (struct _Mtx_internal_imp_t *)(v19 + 8 * (v49 & 0xFFFFFFFFFFFFFFFCuLL)); /*0x142989b2e*/\n      v25 = &v13[8 * (v49 & 0xFFFFFFFFFFFFFFFCuLL)]; /*0x142989b32*/\n      v51 = 0; /*0x142989b36*/\n      do /*0x142989b64*/\n      {\n        v52 = *(_OWORD *)&v13[8 * v51]; /*0x142989b40*/\n        v53 = *(_OWORD *)&v13[8 * v51 + 16]; /*0x142989b44*/\n        *(_OWORD *)&v13[8 * v51] = 0; /*0x142989b49*/\n        *(_OWORD *)&v13[8 * v51 + 16] = 0; /*0x142989b4d*/\n        *(_OWORD *)(v19 + 8 * v51) = v52; /*0x142989b52*/\n        *(_OWORD *)(v19 + 8 * v51 + 16) = v53; /*0x142989b57*/\n        v51 += 4; /*0x142989b5d*/\n      }\n      while ( v50 != v51 ); /*0x142989b64*/\n      if ( v49 == v50 ) /*0x142989b69*/\n      {\nLABEL_30:\n        *((_QWORD *)&v69 + 1) = v23; /*0x14298971a*/\n        v27 = *(char **)(v11 + 64); /*0x14298971e*/\n        if ( v13 != v27 ) /*0x142989726*/\n        {\n          v28 = v13; /*0x142989728*/\n          do /*0x142989737*/\n          {\n            if ( *(_QWORD *)v28 ) /*0x142989739*/\n              (***(void (__fastcall ****)(_QWORD, __int64))v28)(*(_QWORD *)v28, 1); /*0x14298974c*/\n            v28 += 8; /*0x142989730*/\n          }\n          while ( v28 != v27 ); /*0x142989737*/\n          *(_QWORD *)(v11 + 64) = v13; /*0x142989754*/\n        }\n        goto LABEL_36; /*0x142989754*/\n      }\n    }\n    else\n    {\n      v23 = (struct _Mtx_internal_imp_t *)v19; /*0x1429896ed*/\n      v25 = v13; /*0x1429896f0*/\n    }\n    do /*0x142989718*/\n    {\n      v26 = *(_QWORD *)v25; /*0x142989700*/\n      *(_QWORD *)v25 = 0; /*0x142989703*/\n      *(_QWORD *)v23 = v26; /*0x14298970a*/\n      v23 = (struct _Mtx_internal_imp_t *)((char *)v23 + 8); /*0x14298970d*/\n      v25 += 8; /*0x142989711*/\n    }\n    while ( v25 != v14 ); /*0x142989718*/\n    goto LABEL_30; /*0x142989718*/\n  }\n  v23 = nullptr; /*0x142989672*/\nLABEL_36:\n  if ( *(char **)(v11 + 56) == v13 ) /*0x14298975e*/\n    sub_1429AB510(v63, v11); /*0x142989767*/\n  v7 = v72; /*0x14298976c*/\n  v8 = v71; /*0x142989773*/\nLABEL_39:\n  Mtx_unlock(v8); /*0x14298977a*/\n  v71 = (_Mtx_t)v69; /*0x142989789*/\n  if ( (struct _Mtx_internal_imp_t *)v69 != v23 ) /*0x142989790*/\n  {\n    v4 = *((_QWORD *)v23 - 1); /*0x142989792*/\n    if ( *(_BYTE *)(v4 + 52) != 1 || (v29 = 1, *(_DWORD *)(v4 + 48) != 1) ) /*0x1429897a4*/\n      v29 = *(_BYTE *)(v4 + 58); /*0x1429897a6*/\n    if ( !Mtx_lock((_Mtx_t)(v4 + 1048)) ) /*0x1429897b5*/\n    {\n      v72 = (_Mtx_t)(v4 + 1048); /*0x1429897c2*/\n      if ( *(_DWORD *)(v4 + 1124) != 0x7FFFFFFF ) /*0x1429897d4*/\n      {\n        sub_14B657430(v4 + 1128, v65); /*0x1429897e8*/\n        Mtx_unlock(v72); /*0x1429897f5*/\n        goto LABEL_47; /*0x1429897fa*/\n      }\nLABEL_96:\n      *(_DWORD *)(v4 + 1124) = 2147483646; /*0x142989bcb*/\n      std::_Throw_Cpp_error(6); /*0x142989bdb*/\n      goto LABEL_97; /*0x142989bdb*/\n    }\nLABEL_95:\n    std::_Throw_Cpp_error(5); /*0x142989bc0*/\n    goto LABEL_96; /*0x142989bc5*/\n  }\n  v29 = 0; /*0x1429897fc*/\n  sub_140001000(v65, 0); /*0x142989804*/\nLABEL_47:\n  v30 = *((_BYTE **)v7 + 3); /*0x14298980a*/\n  if ( v30 ) /*0x142989811*/\n  {\n    if ( *v30 ) /*0x142989813*/\n      goto LABEL_50; /*0x142989816*/\n    goto LABEL_49; /*0x142989816*/\n  }\n  *(_DWORD *)qword_1539D6490 = -559038242; /*0x142989884*/\n  if ( !**((_BYTE **)v7 + 3) ) /*0x142989891*/\nLABEL_49:\n    *(_DWORD *)qword_1539D6498 = -559038242; /*0x142989818*/\nLABEL_50:\n  v31 = (_QWORD *)(*(__int64 (__fastcall **)(_QWORD))(**((_QWORD **)v7 + 5) + 8LL))(*((_QWORD *)v7 + 5)); /*0x142989825*/\n  v32 = v70; /*0x14298983a*/\n  v70 = 0; /*0x142989841*/\n  v33 = v69; /*0x14298984c*/\n  v69 = 0; /*0x142989853*/\n  v66 = v33; /*0x142989857*/\n  v67 = v32; /*0x14298985b*/\n  Lock_shared_ptr_spin_lock(); /*0x14298985f*/\n  v64 = 0; /*0x142989864*/\n  v34 = v31[1]; /*0x142989868*/\n  if ( v34 ) /*0x142989870*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v34 + 8)); /*0x142989872*/\n    v35 = (volatile signed __int32 *)v31[1]; /*0x142989876*/\n  }\n  else\n  {\n    v35 = nullptr; /*0x142989895*/\n  }\n  *(_QWORD *)&v64 = *v31; /*0x14298989c*/\n  v36 = v64; /*0x142989898*/\n  *((_QWORD *)&v64 + 1) = v35; /*0x1429898a0*/\n  Unlock_shared_ptr_spin_lock(); /*0x1429898a4*/\n  if ( v36 ) /*0x1429898ac*/\n  {\n    v37 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x1429898cc*/\n    if ( !v37 ) /*0x1429898d2*/\n      sub_141320A60(24); /*0x142989b79*/\n    v38 = v67; /*0x1429898d8*/\n    v67 = 0; /*0x1429898dc*/\n    v39 = v66; /*0x1429898e4*/\n    v66 = 0; /*0x1429898eb*/\n    *(_OWORD *)v37 = v39; /*0x1429898ef*/\n    *(_QWORD *)(v37 + 16) = v38; /*0x1429898f4*/\n    *(_QWORD *)&v58 = v37; /*0x1429898f9*/\n    v59 = sub_1429ACC30; /*0x142989904*/\n    v60 = sub_1429ACBD0; /*0x14298990f*/\n    (*(void (__fastcall **)(__int64, __int128 *, char *, char *))(*(_QWORD *)v36 + 8LL))(v36, &v58, &v73, &v74); /*0x142989930*/\n  }\n  if ( v35 ) /*0x14298993a*/\n  {\n    if ( !_InterlockedDecrement(v35 + 2) ) /*0x14298993c*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v35)(v35); /*0x14298994c*/\n      if ( !_InterlockedDecrement(v35 + 3) ) /*0x142989952*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v35 + 8LL))(v35); /*0x142989963*/\n    }\n  }\n  v40 = v66; /*0x142989969*/\n  if ( (_QWORD)v66 ) /*0x142989970*/\n  {\n    v41 = v7; /*0x142989972*/\n    v42 = *((_QWORD **)&v66 + 1); /*0x142989975*/\n    if ( (_QWORD)v66 != *((_QWORD *)&v66 + 1) ) /*0x14298997c*/\n    {\n      v43 = (_QWORD *)v66; /*0x14298997e*/\n      do /*0x142989997*/\n      {\n        if ( *v43 ) /*0x142989999*/\n          (**(void (__fastcall ***)(_QWORD, __int64))*v43)(*v43, 1); /*0x1429899ad*/\n        ++v43; /*0x142989990*/\n      }\n      while ( v43 != v42 ); /*0x142989997*/\n    }\n    if ( v67 - v40 < 0x1000 ) /*0x1429899c3*/\n    {\n      v7 = v41; /*0x1429899e6*/\n    }\n    else\n    {\n      if ( (unsigned __int64)(v40 - 8 - *(_QWORD *)(v40 - 8)) >= 0x20 ) /*0x1429899d4*/\n        goto LABEL_97; /*0x1429899d4*/\n      v7 = v41; /*0x1429899da*/\n      v40 = *(_QWORD *)(v40 - 8); /*0x1429899e1*/\n    }\n    sub_1500BAE10(v40); /*0x1429899ec*/\n  }\n  if ( (v29 & 1) != 0 ) /*0x1429899f4*/\n  {\n    v44 = *((_QWORD *)v7 + 20); /*0x1429899f6*/\n    sub_140001920(v61, v65); /*0x142989a05*/\n    v56 = *v62; /*0x142989a11*/\n    v57 = *((__int64 (__fastcall **)())v62 + 2); /*0x142989a19*/\n    if ( *(_QWORD *)(v44 + 80) ) /*0x142989a1d*/\n    {\n      sub_140001920(&v66, v61); /*0x142989a31*/\n      v58 = v56; /*0x142989a3a*/\n      v59 = v57; /*0x142989a42*/\n      _guard_dispatch_icall_fptr(); /*0x142989a67*/\n    }\n    sub_1400010E0(v61); /*0x142989a6f*/\n  }\n  sub_1400010E0(v65); /*0x142989a78*/\n  v45 = v69; /*0x142989a7d*/\n  if ( (_QWORD)v69 ) /*0x142989a84*/\n  {\n    v46 = *((_QWORD **)&v69 + 1); /*0x142989a86*/\n    if ( (_QWORD)v69 != *((_QWORD *)&v69 + 1) ) /*0x142989a8d*/\n    {\n      v47 = (_QWORD *)v69; /*0x142989a8f*/\n      do /*0x142989aa7*/\n      {\n        if ( *v47 ) /*0x142989aa9*/\n          (**(void (__fastcall ***)(_QWORD, __int64))*v47)(*v47, 1); /*0x142989abc*/\n        ++v47; /*0x142989aa0*/\n      }\n      while ( v47 != v46 ); /*0x142989aa7*/\n    }\n    if ( v70 - v45 < 0x1000 ) /*0x142989ad5*/\n      goto LABEL_87; /*0x142989ad5*/\n    if ( (unsigned __int64)(v45 - 8 - *(_QWORD *)(v45 - 8)) < 0x20 ) /*0x142989ae6*/\n    {\n      v45 = *(_QWORD *)(v45 - 8); /*0x142989af0*/\nLABEL_87:\n      sub_1500BAE10(v45); /*0x142989af3*/\n      return v71 != v23; /*0x142989af6*/\n    }\nLABEL_97:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142989be1*/\n  }\n  return v71 != v23; /*0x142989b05*/\n}",
  "refs": [
    {
      "addr": "0x1500caa90",
      "name": "?_Throw_Cpp_error@std@@YAXH@Z"
    },
    {
      "addr": "0x1500caa80",
      "name": "_Mtx_lock"
    },
    {
      "addr": "0x1429a8f20",
      "name": "sub_1429A8F20"
    },
    {
      "addr": "0x140003a50",
      "name": "unknown_libname_1"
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
      "addr": "0x1429ab510",
      "name": "sub_1429AB510"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    },
    {
      "addr": "0x14b657430",
      "name": "sub_14B657430"
    },
    {
      "addr": "0x140001000",
      "name": "sub_140001000"
    },
    {
      "addr": "0x1539d6490",
      "name": "qword_1539D6490"
    },
    {
      "addr": "0x1539d6498",
      "name": "qword_1539D6498"
    },
    {
      "addr": "0x1500cad30",
      "name": "_Lock_shared_ptr_spin_lock"
    },
    {
      "addr": "0x1500cad40",
      "name": "_Unlock_shared_ptr_spin_lock"
    },
    {
      "addr": "0x1429acc30",
      "name": "sub_1429ACC30"
    },
    {
      "addr": "0x1429acbd0",
      "name": "sub_1429ACBD0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x140001920",
      "name": "sub_140001920"
    },
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x1400010e0",
      "name": "sub_1400010E0"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
