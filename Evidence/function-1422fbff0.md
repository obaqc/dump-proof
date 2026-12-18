# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x1422FBFF0",
  "code": "// Hidden C++ exception states: #wind=24\n_QWORD *__fastcall sub_1422FBFF0(__int64 a1, _QWORD *a2, __int128 *a3, __int64 *a4, _QWORD *Src)\n{\n  __int64 v6; // rdx\n  _QWORD *v7; // rdi\n  signed __int32 v8; // eax\n  signed __int32 v9; // ett\n  __int64 v10; // r12\n  __int64 v11; // rdi\n  volatile signed __int32 *v12; // rcx\n  unsigned __int64 v13; // rbx\n  __int64 v14; // r14\n  unsigned __int8 v15; // r15\n  __int64 v16; // rdx\n  __int64 v17; // rcx\n  __int64 v18; // r8\n  __int64 v19; // rdx\n  __int64 v20; // r13\n  __int64 v21; // rdx\n  __int64 v22; // rbx\n  __int64 v23; // rdi\n  volatile signed __int32 *v24; // rcx\n  volatile signed __int32 *v25; // rdi\n  __int64 v27; // r15\n  __int64 (__fastcall *v28)(); // rax\n  __int64 v29; // r14\n  __int64 v30; // rax\n  _QWORD *v31; // r14\n  __int64 v32; // rdx\n  __int64 v33; // r8\n  __int64 v34; // r14\n  __int64 v35; // rdi\n  volatile signed __int32 *v36; // rcx\n  __int64 v37; // rax\n  unsigned __int64 v38; // rcx\n  __int64 v39; // rcx\n  __int64 v40; // rax\n  unsigned __int64 v41; // rcx\n  const char **v42; // rbx\n  __int64 v43; // rdx\n  __int64 v44; // rcx\n  __int64 (__fastcall **v45)(); // rdx\n  __int64 v46; // rbx\n  volatile signed __int32 *v47; // rcx\n  _QWORD *v48; // rax\n  __int64 v49; // r15\n  __int128 *v50; // rax\n  __int64 v51; // rdi\n  __int64 (__fastcall *v52)(); // rax\n  __int64 v53; // r13\n  __int64 v54; // rax\n  _QWORD *v55; // r13\n  __int64 v56; // rcx\n  volatile signed __int32 *v57; // rbx\n  __int64 v58; // rcx\n  const char *v59; // rcx\n  __int64 v60; // rbx\n  unsigned __int64 v61; // rdi\n  unsigned __int64 v62; // r14\n  __int64 v63; // r9\n  _QWORD *v64; // r12\n  __int64 v65; // r15\n  __int64 v66; // rax\n  _QWORD *v67; // r14\n  void (__fastcall **v68)(__int128 *, char *); // rax\n  char *v69; // r13\n  __int64 v70; // rax\n  volatile signed __int32 *v71; // r15\n  char *v72; // r12\n  __int64 v73; // rax\n  volatile signed __int32 *v74; // rcx\n  volatile signed __int32 *v75; // r15\n  __int64 v76; // rcx\n  signed __int32 v77; // eax\n  signed __int32 v78; // ett\n  __int64 v79; // rax\n  volatile signed __int32 *v80; // r15\n  __int64 v81; // rdi\n  volatile signed __int32 *v82; // rdi\n  volatile signed __int32 *v83; // rdi\n  volatile signed __int32 *v84; // rdi\n  volatile signed __int32 *v85; // rdi\n  volatile signed __int32 *v86; // rdi\n  __int64 v87; // rcx\n  __int64 v88; // rcx\n  _QWORD *v89; // rdi\n  __int64 v90; // rcx\n  _QWORD *v91; // rdi\n  _BYTE *v92; // rdi\n  __int64 v93; // r14\n  __int64 v94; // r15\n  __int64 v95; // rdx\n  _BYTE *v96; // rdi\n  __int64 v97; // r14\n  __int64 v98; // r15\n  __int64 v99; // rdx\n  _BYTE v100[128]; // [rsp+358h] [rbp-50h] BYREF\n  size_t v101[4]; // [rsp+3D8h] [rbp+30h] BYREF\n  _QWORD v102[2]; // [rsp+3F8h] [rbp+50h] BYREF\n  int v103; // [rsp+408h] [rbp+60h]\n  _BYTE *v104; // [rsp+410h] [rbp+68h]\n  __int64 v105; // [rsp+418h] [rbp+70h]\n  _BYTE v106[256]; // [rsp+420h] [rbp+78h] BYREF\n  _BYTE *v107; // [rsp+520h] [rbp+178h]\n  __int64 v108; // [rsp+528h] [rbp+180h]\n  _BYTE v109[384]; // [rsp+530h] [rbp+188h] BYREF\n  __int16 v110; // [rsp+6B0h] [rbp+308h]\n  char v111; // [rsp+6B2h] [rbp+30Ah]\n  unsigned __int64 v112; // [rsp+6B8h] [rbp+310h]\n  __int64 v113; // [rsp+6C0h] [rbp+318h]\n  __int16 v114; // [rsp+6C8h] [rbp+320h]\n  __int64 (__fastcall **v115)(); // [rsp+6D0h] [rbp+328h] BYREF\n  __int16 v116; // [rsp+6D8h] [rbp+330h]\n  __int128 v117; // [rsp+6E0h] [rbp+338h]\n  __int128 v118; // [rsp+6F0h] [rbp+348h] BYREF\n  void *v119[2]; // [rsp+700h] [rbp+358h]\n  __int128 v120; // [rsp+710h] [rbp+368h]\n  __int64 v121; // [rsp+720h] [rbp+378h]\n  __int128 v122; // [rsp+728h] [rbp+380h]\n  char *v123; // [rsp+738h] [rbp+390h]\n  __int128 v124; // [rsp+740h] [rbp+398h]\n  void *v125[2]; // [rsp+750h] [rbp+3A8h]\n  __int64 v126; // [rsp+760h] [rbp+3B8h]\n  __int64 v127; // [rsp+768h] [rbp+3C0h]\n  int v128; // [rsp+770h] [rbp+3C8h]\n  char v129; // [rsp+774h] [rbp+3CCh]\n  __int64 (__fastcall **v130)(); // [rsp+778h] [rbp+3D0h] BYREF\n  __int16 v131; // [rsp+780h] [rbp+3D8h]\n  __int128 v132; // [rsp+788h] [rbp+3E0h]\n  __int128 v133; // [rsp+798h] [rbp+3F0h] BYREF\n  void *v134[2]; // [rsp+7A8h] [rbp+400h]\n  __int128 v135; // [rsp+7B8h] [rbp+410h]\n  __int64 v136; // [rsp+7C8h] [rbp+420h]\n  __int128 v137; // [rsp+7D0h] [rbp+428h]\n  char *v138; // [rsp+7E0h] [rbp+438h]\n  __int128 v139; // [rsp+7E8h] [rbp+440h]\n  void *Block[2]; // [rsp+7F8h] [rbp+450h]\n  __int64 v141; // [rsp+808h] [rbp+460h]\n  __int64 v142; // [rsp+810h] [rbp+468h]\n  int v143; // [rsp+818h] [rbp+470h]\n  char v144; // [rsp+81Ch] [rbp+474h]\n  char v145; // [rsp+820h] [rbp+478h]\n  __int64 v146; // [rsp+824h] [rbp+47Ch]\n  char v147; // [rsp+830h] [rbp+488h]\n  __int64 (__fastcall **v148)(); // [rsp+838h] [rbp+490h] BYREF\n  __int64 (__fastcall *v149)(); // [rsp+840h] [rbp+498h]\n  __int128 v150; // [rsp+878h] [rbp+4D0h] BYREF\n  __int64 v151; // [rsp+888h] [rbp+4E0h]\n  _QWORD v152[4]; // [rsp+898h] [rbp+4F0h] BYREF\n  _QWORD v153[2]; // [rsp+8B8h] [rbp+510h] BYREF\n  __int64 v154; // [rsp+8C8h] [rbp+520h]\n  __int64 (__fastcall *v155)(); // [rsp+8D0h] [rbp+528h]\n  _QWORD v156[4]; // [rsp+8D8h] [rbp+530h] BYREF\n  char v157[96]; // [rsp+8F8h] [rbp+550h] BYREF\n  _QWORD v158[3]; // [rsp+958h] [rbp+5B0h] BYREF\n  unsigned __int64 v159; // [rsp+970h] [rbp+5C8h]\n  __int128 v160; // [rsp+978h] [rbp+5D0h]\n  __int128 v161; // [rsp+988h] [rbp+5E0h]\n  _QWORD *v162; // [rsp+998h] [rbp+5F0h]\n  char *v163; // [rsp+9A0h] [rbp+5F8h]\n  unsigned __int64 v164; // [rsp+9A8h] [rbp+600h] BYREF\n  char *v165; // [rsp+9B0h] [rbp+608h]\n  __int64 v166; // [rsp+9B8h] [rbp+610h]\n  int v167; // [rsp+9C0h] [rbp+618h]\n  const char *v168; // [rsp+9C8h] [rbp+620h] BYREF\n  __int64 v169; // [rsp+9D0h] [rbp+628h]\n  const char *v170; // [rsp+9D8h] [rbp+630h]\n  unsigned __int64 v171; // [rsp+9E0h] [rbp+638h]\n  __int128 v172; // [rsp+9E8h] [rbp+640h]\n  char v173; // [rsp+9F8h] [rbp+650h]\n  __int64 v174; // [rsp+A00h] [rbp+658h]\n  __int128 v175; // [rsp+A08h] [rbp+660h] BYREF\n  __int128 v176; // [rsp+A18h] [rbp+670h]\n  __int128 v177; // [rsp+A28h] [rbp+680h]\n  _Mtx_t v178; // [rsp+A40h] [rbp+698h]\n  __int128 v179; // [rsp+A48h] [rbp+6A0h]\n  __int128 v180; // [rsp+A58h] [rbp+6B0h] BYREF\n  __int128 v181; // [rsp+A68h] [rbp+6C0h] BYREF\n  volatile signed __int32 *v182; // [rsp+A78h] [rbp+6D0h]\n  unsigned __int64 v183; // [rsp+A80h] [rbp+6D8h]\n  int v184; // [rsp+A88h] [rbp+6E0h]\n  int v185; // [rsp+A98h] [rbp+6F0h]\n  __int128 *v186; // [rsp+AA0h] [rbp+6F8h]\n  int v187; // [rsp+AA8h] [rbp+700h]\n  int v188; // [rsp+AB8h] [rbp+710h]\n  __int128 v189; // [rsp+AC8h] [rbp+720h] BYREF\n  __int128 v190; // [rsp+AD8h] [rbp+730h]\n  unsigned __int128 v191; // [rsp+B08h] [rbp+760h]\n  __int128 v192; // [rsp+B18h] [rbp+770h] BYREF\n  __int128 v193; // [rsp+B28h] [rbp+780h]\n  char v194; // [rsp+B38h] [rbp+790h]\n  unsigned __int128 v195; // [rsp+B58h] [rbp+7B0h] BYREF\n  void *v196; // [rsp+B68h] [rbp+7C0h]\n  __int64 v197; // [rsp+B70h] [rbp+7C8h]\n\n  v197 = -2; /*0x1422fc012*/\n  v177 = 0; /*0x1422fc023*/\n  v6 = *(_QWORD *)(a1 + 32); /*0x1422fc02a*/\n  if ( !v6 ) /*0x1422fc031*/\n  {\nLABEL_6:\n    v11 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 56); /*0x1422fc06c*/\n    if ( !v11 ) /*0x1422fc08c*/\n      sub_141320A60(56); /*0x1422fd99d*/\n    *(_QWORD *)(v11 + 8) = 0x100000001LL; /*0x1422fc0a0*/\n    *(_QWORD *)v11 = off_150271C30; /*0x1422fc0ab*/\n    *(_OWORD *)(v11 + 24) = 0; /*0x1422fc0b1*/\n    *(_QWORD *)(v11 + 16) = off_150271C50; /*0x1422fc0bc*/\n    *(_QWORD *)(v11 + 40) = &off_150271C70; /*0x1422fc0c7*/\n    *(_DWORD *)(v11 + 48) = 24; /*0x1422fc0cb*/\n    *(_BYTE *)(v11 + 52) = 1; /*0x1422fc0d2*/\n    _InterlockedIncrement((volatile signed __int32 *)(v11 + 8)); /*0x1422fc0d6*/\n    _InterlockedIncrement((volatile signed __int32 *)(v11 + 12)); /*0x1422fc0de*/\n    *(_QWORD *)(v11 + 24) = v11 + 16; /*0x1422fc0e2*/\n    v12 = *(volatile signed __int32 **)(v11 + 32); /*0x1422fc0e6*/\n    *(_QWORD *)(v11 + 32) = v11; /*0x1422fc0ea*/\n    if ( v12 && !_InterlockedDecrement(v12 + 3) ) /*0x1422fc0f3*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v12 + 8LL))(v12); /*0x1422fc100*/\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(v11 + 8)) ) /*0x1422fc106*/\n    {\n      (**(void (__fastcall ***)(__int64))v11)(v11); /*0x1422fc11f*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(v11 + 12)) ) /*0x1422fc125*/\n        (*(void (__fastcall **)(__int64))(*(_QWORD *)v11 + 8LL))(v11); /*0x1422fc137*/\n    }\n    *a2 = v11 + 16; /*0x1422fc13d*/\n    a2[1] = v11; /*0x1422fc140*/\n    goto LABEL_58; /*0x1422fc144*/\n  }\n  v7 = Src; /*0x1422fc033*/\n  v8 = *(_DWORD *)(v6 + 8); /*0x1422fc03a*/\n  do /*0x1422fc052*/\n  {\n    if ( !v8 ) /*0x1422fc042*/\n    {\n      v10 = v177; /*0x1422fc149*/\n      if ( (_QWORD)v177 ) /*0x1422fc153*/\n        goto LABEL_16; /*0x1422fc153*/\n      goto LABEL_6; /*0x1422fc153*/\n    }\n    v9 = v8; /*0x1422fc04c*/\n    v8 = _InterlockedCompareExchange((volatile signed __int32 *)(v6 + 8), v8 + 1, v8); /*0x1422fc04c*/\n  }\n  while ( v9 != v8 ); /*0x1422fc052*/\n  v177 = *(_OWORD *)(a1 + 24); /*0x1422fc05c*/\n  v10 = v177; /*0x1422fc058*/\n  if ( !(_QWORD)v177 ) /*0x1422fc066*/\n    goto LABEL_6; /*0x1422fc066*/\nLABEL_16:\n  v151 = *((_QWORD *)a3 + 2); /*0x1422fc159*/\n  v150 = *a3; /*0x1422fc168*/\n  v13 = *a4; /*0x1422fc16f*/\n  v14 = a4[1]; /*0x1422fc172*/\n  v15 = *((_BYTE *)a4 + 16); /*0x1422fc176*/\n  v178 = (_Mtx_t)(v10 + 56); /*0x1422fc180*/\n  if ( Mtx_lock((_Mtx_t)(v10 + 56)) ) /*0x1422fc187*/\n  {\n    std::_Throw_Cpp_error(5); /*0x1422fda3b*/\n    goto LABEL_270; /*0x1422fda3b*/\n  }\n  if ( *(_DWORD *)(v10 + 132) == 0x7FFFFFFF ) /*0x1422fc1a0*/\n  {\nLABEL_270:\n    *(_DWORD *)(v10 + 132) = 2147483646; /*0x1422fda41*/\n    std::_Throw_Cpp_error(6); /*0x1422fda52*/\n    goto LABEL_271; /*0x1422fda52*/\n  }\n  if ( v15 > 1u ) /*0x1422fc1ad*/\n  {\n    if ( v15 == 2 ) /*0x1422fc1be*/\n    {\n      v16 = v13 ^ (522133279 * v14); /*0x1422fc1cb*/\n      goto LABEL_24; /*0x1422fc1ce*/\n    }\nLABEL_271:\n    sub_140279C90(); /*0x1422fda58*/\n  }\n  if ( v15 ) /*0x1422fc1b1*/\n  {\n    v196 = (void *)v10; /*0x1422fc1d3*/\n    v7 = Src; /*0x1422fc254*/\n    v16 = 0x100000001B3LL /*0x1422fc282*/\n        * (HIBYTE(v13)\n         ^ (0x100000001B3LL\n          * ((0x100000001B3LL\n            * ((0x100000001B3LL\n              * ((0x100000001B3LL\n                * ((0x100000001B3LL\n                  * ((0x100000001B3LL * ((0x100000001B3LL * ((unsigned __int8)v13 ^ 0xCBF29CE484222325uLL)) ^ BYTE1(v13)))\n                   ^ BYTE2(v13)))\n                 ^ BYTE3(v13)))\n               ^ BYTE4(v13)))\n             ^ BYTE5(v13)))\n           ^ BYTE6(v13))));\n  }\n  else\n  {\n    v16 = 0; /*0x1422fc1b3*/\n  }\nLABEL_24:\n  v17 = *(_QWORD *)(v10 + 144); /*0x1422fc286*/\n  v18 = *(_QWORD *)(v10 + 160); /*0x1422fc296*/\n  v19 = 16 * (*(_QWORD *)(v10 + 184) & v16); /*0x1422fc29e*/\n  v20 = *(_QWORD *)(v18 + v19 + 8); /*0x1422fc2a2*/\n  if ( v20 == v17 ) /*0x1422fc2aa*/\n  {\nLABEL_48:\n    v23 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 56); /*0x1422fc37a*/\n    if ( !v23 ) /*0x1422fc39a*/\n      sub_141320A60(56); /*0x1422fd9ad*/\n    *(_QWORD *)(v23 + 8) = 0x100000001LL; /*0x1422fc3ae*/\n    *(_QWORD *)v23 = off_150271C30; /*0x1422fc3b9*/\n    *(_OWORD *)(v23 + 24) = 0; /*0x1422fc3bf*/\n    *(_QWORD *)(v23 + 16) = off_150271C50; /*0x1422fc3ca*/\n    *(_QWORD *)(v23 + 40) = &off_150271C70; /*0x1422fc3d5*/\n    *(_DWORD *)(v23 + 48) = 24; /*0x1422fc3d9*/\n    *(_BYTE *)(v23 + 52) = 1; /*0x1422fc3e0*/\n    _InterlockedIncrement((volatile signed __int32 *)(v23 + 8)); /*0x1422fc3e4*/\n    _InterlockedIncrement((volatile signed __int32 *)(v23 + 12)); /*0x1422fc3ec*/\n    *(_QWORD *)(v23 + 24) = v23 + 16; /*0x1422fc3f0*/\n    v24 = *(volatile signed __int32 **)(v23 + 32); /*0x1422fc3f4*/\n    *(_QWORD *)(v23 + 32) = v23; /*0x1422fc3f8*/\n    if ( v24 && !_InterlockedDecrement(v24 + 3) ) /*0x1422fc401*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v24 + 8LL))(v24); /*0x1422fc40e*/\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(v23 + 8)) ) /*0x1422fc414*/\n    {\n      (**(void (__fastcall ***)(__int64))v23)(v23); /*0x1422fc42d*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(v23 + 12)) ) /*0x1422fc433*/\n        (*(void (__fastcall **)(__int64))(*(_QWORD *)v23 + 8LL))(v23); /*0x1422fc445*/\n    }\n    *a2 = v23 + 16; /*0x1422fc44b*/\n    a2[1] = v23; /*0x1422fc44e*/\n  }\n  else\n  {\n    v21 = *(_QWORD *)(v18 + v19); /*0x1422fc2b0*/\n    if ( v15 ) /*0x1422fc2b7*/\n    {\n      if ( v15 == 2 ) /*0x1422fc2bc*/\n      {\n        if ( *(_BYTE *)(v20 + 32) != 2 ) /*0x1422fc2c5*/\n          goto LABEL_30; /*0x1422fc2c5*/\nLABEL_28:\n        if ( v13 != *(_QWORD *)(v20 + 16) || v14 != *(_QWORD *)(v20 + 24) ) /*0x1422fc2d1*/\n        {\nLABEL_30:\n          while ( v20 != v21 ) /*0x1422fc2d6*/\n          {\n            v20 = *(_QWORD *)(v20 + 8); /*0x1422fc2dc*/\n            if ( *(_BYTE *)(v20 + 32) == 2 ) /*0x1422fc2e5*/\n              goto LABEL_28; /*0x1422fc2e5*/\n          }\n          goto LABEL_48; /*0x1422fc2d6*/\n        }\n      }\n      else\n      {\n        while ( *(_BYTE *)(v20 + 32) != 1 || v13 != *(_QWORD *)(v20 + 16) ) /*0x1422fc2ff*/\n        {\n          if ( v20 == v21 ) /*0x1422fc304*/\n            goto LABEL_48; /*0x1422fc304*/\n          v20 = *(_QWORD *)(v20 + 8); /*0x1422fc2f0*/\n        }\n      }\n    }\n    else\n    {\n      while ( *(_BYTE *)(v20 + 32) ) /*0x1422fc319*/\n      {\n        if ( v20 == v21 ) /*0x1422fc31e*/\n          goto LABEL_48; /*0x1422fc31e*/\n        v20 = *(_QWORD *)(v20 + 8); /*0x1422fc310*/\n      }\n    }\n    if ( v20 == v17 ) /*0x1422fc325*/\n      goto LABEL_48; /*0x1422fc325*/\n    v175 = 0; /*0x1422fc32a*/\n    v176 = 0; /*0x1422fc331*/\n    v22 = v7[2]; /*0x1422fc338*/\n    if ( v7[3] >= 0x10u ) /*0x1422fc341*/\n      v7 = (_QWORD *)*v7; /*0x1422fc343*/\n    if ( v22 < 0 ) /*0x1422fc349*/\n      unknown_libname_5(v17, v21); /*0x1422fda78*/\n    if ( (unsigned __int64)v22 > 0xF ) /*0x1422fc353*/\n    {\n      v27 = 22; /*0x1422fc4be*/\n      if ( (v22 | 0xFuLL) >= 0x17 ) /*0x1422fc4c4*/\n        v27 = v22 | 0xF; /*0x1422fc4c4*/\n      v28 = (*off_1538E3BF8[0])[1]; /*0x1422fc4d2*/\n      if ( (v22 | 0xFuLL) < 0xFFF ) /*0x1422fc4dd*/\n      {\n        v31 = (_QWORD *)((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v28)(off_1538E3BF8[0], v27 + 1); /*0x1422fc512*/\n        if ( !v31 ) /*0x1422fc518*/\n        {\n          sub_141320A60(v27 + 1); /*0x1422fd9f1*/\n          v31 = nullptr; /*0x1422fd9f7*/\n        }\n      }\n      else\n      {\n        v29 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v28)(off_1538E3BF8[0], v27 + 40); /*0x1422fc4ea*/\n        if ( !v29 ) /*0x1422fc4f0*/\n          sub_141320A60(v27 + 40); /*0x1422fd9e2*/\n        v30 = v29; /*0x1422fc4f6*/\n        v31 = (_QWORD *)((v29 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x1422fc4fd*/\n        *(v31 - 1) = v30; /*0x1422fc501*/\n      }\n      *(_QWORD *)&v175 = v31; /*0x1422fc51e*/\n      *(_QWORD *)&v176 = v22; /*0x1422fc525*/\n      *((_QWORD *)&v176 + 1) = v27; /*0x1422fc52c*/\n      memcpy(v31, v7, v22 + 1); /*0x1422fc53f*/\n    }\n    else\n    {\n      *(_QWORD *)&v176 = v22; /*0x1422fc359*/\n      *((_QWORD *)&v176 + 1) = 15; /*0x1422fc360*/\n      v175 = *(_OWORD *)v7; /*0x1422fc36e*/\n    }\n    sub_14296A6A0(&v150, v101); /*0x1422fc550*/\n    sub_142319A80((__int64)v100, v101, (size_t *)&v175); /*0x1422fc568*/\n    v34 = *(_QWORD *)(v10 + 248); /*0x1422fc571*/\n    v102[1] = v34 + 296; /*0x1422fc580*/\n    v103 = -1; /*0x1422fc584*/\n    v104 = v106; /*0x1422fc58f*/\n    v105 = 0x800000000LL; /*0x1422fc59d*/\n    v107 = v109; /*0x1422fc5a8*/\n    v108 = 0x800000000LL; /*0x1422fc5af*/\n    v110 = -4; /*0x1422fc5b6*/\n    v111 = 1; /*0x1422fc5bf*/\n    v112 = 0xFFFFFFFF00000000uLL; /*0x1422fc5d0*/\n    v113 = 0; /*0x1422fc5d7*/\n    v114 = 0; /*0x1422fc5e2*/\n    v102[0] = off_150280B88; /*0x1422fc5f2*/\n    v116 = 0; /*0x1422fc5f6*/\n    v115 = off_150280B90; /*0x1422fc606*/\n    v117 = 0; /*0x1422fc617*/\n    v118 = 0; /*0x1422fc61e*/\n    *(_OWORD *)v119 = 0; /*0x1422fc625*/\n    v120 = 0; /*0x1422fc62c*/\n    v121 = 256; /*0x1422fc633*/\n    v122 = 0; /*0x1422fc63e*/\n    v123 = (char *)&v118 + 8; /*0x1422fc645*/\n    v124 = 0; /*0x1422fc64c*/\n    *(_OWORD *)v125 = 0; /*0x1422fc653*/\n    v126 = 0; /*0x1422fc65a*/\n    v127 = 512; /*0x1422fc665*/\n    v128 = 324; /*0x1422fc670*/\n    v129 = 0; /*0x1422fc67a*/\n    v131 = 0; /*0x1422fc681*/\n    v130 = off_150280D60; /*0x1422fc691*/\n    v132 = 0; /*0x1422fc69f*/\n    v133 = 0; /*0x1422fc6a6*/\n    *(_OWORD *)v134 = 0; /*0x1422fc6ad*/\n    v135 = 0; /*0x1422fc6b4*/\n    v136 = 256; /*0x1422fc6bb*/\n    v137 = 0; /*0x1422fc6c6*/\n    v138 = (char *)&v133 + 8; /*0x1422fc6cd*/\n    *(_OWORD *)Block = 0; /*0x1422fc6d4*/\n    v139 = 0; /*0x1422fc6db*/\n    v141 = 0; /*0x1422fc6e2*/\n    v142 = 512; /*0x1422fc6ed*/\n    v143 = 324; /*0x1422fc6f8*/\n    v144 = 0; /*0x1422fc702*/\n    v145 = 32; /*0x1422fc709*/\n    v146 = 4; /*0x1422fc710*/\n    v147 = 0; /*0x1422fc71b*/\n    *((_QWORD *)&v181 + 1) = 0; /*0x1422fc722*/\n    *(_QWORD *)&v181 = off_150392D90; /*0x1422fc734*/\n    if ( !qword_153958688 ) /*0x1422fc743*/\n      sub_14092AC20(v109, v32, v33); /*0x1422fc745*/\n    v152[2] = &sub_142371040; /*0x1422fc760*/\n    v152[3] = 0; /*0x1422fc767*/\n    LODWORD(v153[0]) = -354619274; /*0x1422fc772*/\n    BYTE4(v153[0]) = 4; /*0x1422fc77c*/\n    v152[0] = v100; /*0x1422fc783*/\n    v153[1] = v34 + 320; /*0x1422fc78a*/\n    v154 = 0; /*0x1422fc791*/\n    v155 = sub_142371020; /*0x1422fc7a3*/\n    if ( !(unsigned __int8)sub_142C7DEA0(v102, &v115, v152, &v181) ) /*0x1422fc7ca*/\n    {\n      v35 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1422fc80c*/\n              off_1538E3BF8[0],\n              56);\n      if ( !v35 ) /*0x1422fc812*/\n        sub_141320A60(56); /*0x1422fd9c3*/\n      *(_QWORD *)(v35 + 8) = 0x100000001LL; /*0x1422fc826*/\n      *(_QWORD *)v35 = off_150271C30; /*0x1422fc831*/\n      *(_OWORD *)(v35 + 24) = 0; /*0x1422fc837*/\n      *(_QWORD *)(v35 + 16) = off_150271C50; /*0x1422fc842*/\n      *(_QWORD *)(v35 + 40) = &off_150271C70; /*0x1422fc84d*/\n      *(_DWORD *)(v35 + 48) = 33; /*0x1422fc851*/\n      *(_BYTE *)(v35 + 52) = 1; /*0x1422fc858*/\n      _InterlockedIncrement((volatile signed __int32 *)(v35 + 8)); /*0x1422fc85c*/\n      _InterlockedIncrement((volatile signed __int32 *)(v35 + 12)); /*0x1422fc864*/\n      *(_QWORD *)(v35 + 24) = v35 + 16; /*0x1422fc868*/\n      v36 = *(volatile signed __int32 **)(v35 + 32); /*0x1422fc86c*/\n      *(_QWORD *)(v35 + 32) = v35; /*0x1422fc870*/\n      if ( v36 && !_InterlockedDecrement(v36 + 3) ) /*0x1422fc879*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v36 + 8LL))(v36); /*0x1422fc886*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(v35 + 8)) ) /*0x1422fc88c*/\n      {\n        (**(void (__fastcall ***)(__int64))v35)(v35); /*0x1422fc8a5*/\n        if ( !_InterlockedDecrement((volatile signed __int32 *)(v35 + 12)) ) /*0x1422fc8ab*/\n          (*(void (__fastcall **)(__int64))(*(_QWORD *)v35 + 8LL))(v35); /*0x1422fc8bd*/\n      }\n      *a2 = v35 + 16; /*0x1422fc8c3*/\n      a2[1] = v35; /*0x1422fc8c6*/\n      goto LABEL_224; /*0x1422fc8ca*/\n    }\n    if ( v147 == 1 ) /*0x1422fc7d3*/\n      sub_140B4E930(&v130, v158); /*0x1422fc7e7*/\n    else\n      sub_140B4E930(&v115, v158); /*0x1422fc8d9*/\n    v37 = *(_QWORD *)(v20 + 40); /*0x1422fc8df*/\n    v38 = *(_QWORD *)(v20 + 48); /*0x1422fc8e3*/\n    LODWORD(v181) = HIDWORD(v37); /*0x1422fc904*/\n    LODWORD(v182) = WORD1(v37); /*0x1422fc90a*/\n    v184 = (unsigned __int16)v37; /*0x1422fc911*/\n    v185 = HIWORD(v38); /*0x1422fc918*/\n    v187 = v38 >> 16; /*0x1422fc91e*/\n    v188 = (unsigned __int16)v38; /*0x1422fc925*/\n    *(_QWORD *)&v189 = 1188114; /*0x1422fc92b*/\n    *((_QWORD *)&v189 + 1) = &v181; /*0x1422fc936*/\n    v168 = \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}\"; /*0x1422fc944*/\n    v169 = 40; /*0x1422fc94b*/\n    sub_140005C70(&v192); /*0x1422fc96b*/\n    sub_142319CF0((__int64)v152, &v192, v158); /*0x1422fc986*/\n    if ( *((_QWORD *)&v193 + 1) < 0x10u ) /*0x1422fc99a*/\n      goto LABEL_92; /*0x1422fc99a*/\n    v39 = v192; /*0x1422fc99c*/\n    if ( (unsigned __int64)(*((_QWORD *)&v193 + 1) + 1LL) < 0x1000 ) /*0x1422fc9ae*/\n      goto LABEL_91; /*0x1422fc9ae*/\n    if ( (unsigned __int64)(v192 - 8 - *(_QWORD *)(v192 - 8)) >= 0x20 ) /*0x1422fc9bf*/\n      goto LABEL_272; /*0x1422fc9bf*/\n    v39 = *(_QWORD *)(v192 - 8); /*0x1422fc9cc*/\nLABEL_91:\n    sub_1500BAE10(v39); /*0x1422fc9cf*/\nLABEL_92:\n    v40 = *(_QWORD *)(v20 + 40); /*0x1422fc9d4*/\n    v41 = *(_QWORD *)(v20 + 48); /*0x1422fc9d8*/\n    LODWORD(v181) = HIDWORD(v40); /*0x1422fc9f9*/\n    LODWORD(v182) = WORD1(v40); /*0x1422fc9ff*/\n    v184 = (unsigned __int16)v40; /*0x1422fca06*/\n    v185 = HIWORD(v41); /*0x1422fca0d*/\n    v187 = v41 >> 16; /*0x1422fca13*/\n    v188 = (unsigned __int16)v41; /*0x1422fca1a*/\n    *(_QWORD *)&v192 = 1188114; /*0x1422fca20*/\n    *((_QWORD *)&v192 + 1) = &v181; /*0x1422fca2b*/\n    *(_QWORD *)&v189 = \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}\"; /*0x1422fca32*/\n    *((_QWORD *)&v189 + 1) = 40; /*0x1422fca39*/\n    v42 = &v168; /*0x1422fca44*/\n    sub_140005C70(&v168); /*0x1422fca5c*/\n    sub_142371820(*(_QWORD *)(v10 + 248), &v181, v152); /*0x1422fca78*/\n    if ( !(_BYTE)v184 ) /*0x1422fca85*/\n    {\n      v46 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1422fcada*/\n              off_1538E3BF8[0],\n              72);\n      if ( !v46 ) /*0x1422fcae0*/\n        sub_141320A60(72); /*0x1422fda04*/\n      *(_QWORD *)(v46 + 8) = 0x100000001LL; /*0x1422fcaf4*/\n      *(_QWORD *)v46 = off_15035B9D0; /*0x1422fcaff*/\n      *(_DWORD *)(v46 + 48) = 104; /*0x1422fcb02*/\n      *(_QWORD *)(v46 + 56) = &off_1502723F0; /*0x1422fcb10*/\n      *(_OWORD *)(v46 + 24) = 0; /*0x1422fcb17*/\n      *(_QWORD *)(v46 + 16) = off_15035B9F0; /*0x1422fcb22*/\n      *(_QWORD *)(v46 + 40) = &off_15035BA10; /*0x1422fcb2d*/\n      *(_BYTE *)(v46 + 64) = 1; /*0x1422fcb31*/\n      _InterlockedIncrement((volatile signed __int32 *)(v46 + 8)); /*0x1422fcb35*/\n      _InterlockedIncrement((volatile signed __int32 *)(v46 + 12)); /*0x1422fcb3d*/\n      *(_QWORD *)(v46 + 24) = v46 + 16; /*0x1422fcb41*/\n      v47 = *(volatile signed __int32 **)(v46 + 32); /*0x1422fcb45*/\n      *(_QWORD *)(v46 + 32) = v46; /*0x1422fcb49*/\n      if ( v47 && !_InterlockedDecrement(v47 + 3) ) /*0x1422fcb52*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v47 + 8LL))(v47); /*0x1422fcb5f*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(v46 + 8)) ) /*0x1422fcb65*/\n      {\n        (**(void (__fastcall ***)(__int64))v46)(v46); /*0x1422fcb7e*/\n        if ( !_InterlockedDecrement((volatile signed __int32 *)(v46 + 12)) ) /*0x1422fcb84*/\n          (*(void (__fastcall **)(__int64))(*(_QWORD *)v46 + 8LL))(v46); /*0x1422fcb96*/\n      }\n      *(_QWORD *)&v192 = v46 + 16; /*0x1422fcb9c*/\n      *((_QWORD *)&v192 + 1) = v46; /*0x1422fcba3*/\n      sub_142371EA0(*(_QWORD *)(v10 + 248), &v189); /*0x1422fcbb9*/\n      *(_QWORD *)&v179 = v46 + 16; /*0x1422fcbbf*/\n      *((_QWORD *)&v179 + 1) = v46; /*0x1422fcbc6*/\n      v180 = v189; /*0x1422fcbd4*/\n      goto LABEL_137; /*0x1422fcbdb*/\n    }\n    v44 = *(_QWORD *)(*(_QWORD *)(v10 + 248) + 480LL); /*0x1422fca8f*/\n    if ( v44 ) /*0x1422fca99*/\n    {\n      if ( (unsigned __int64)v155 < 0x10 ) /*0x1422fcaae*/\n        v45 = (__int64 (__fastcall **)())v153; /*0x1422fcbe0*/\n      else\n        v45 = (__int64 (__fastcall **)())v153[0]; /*0x1422fcab4*/\n      v148 = v45; /*0x1422fcbe7*/\n      v149 = (__int64 (__fastcall *)())v154; /*0x1422fcbee*/\n      if ( v156[3] < 0x10u ) /*0x1422fcbfd*/\n        v48 = v156; /*0x1422fcc08*/\n      else\n        v48 = (_QWORD *)v156[0]; /*0x1422fcbff*/\n      v164 = (unsigned __int64)v48; /*0x1422fcc16*/\n      v165 = (char *)v156[2]; /*0x1422fcc1d*/\n      (*(void (__fastcall **)(__int64, unsigned __int64 *, __int64 (__fastcall ***)()))(*(_QWORD *)v44 + 8LL))( /*0x1422fcc39*/\n        v44,\n        &v164,\n        &v148);\n    }\n    v193 = 0; /*0x1422fcc4b*/\n    v192 = 0; /*0x1422fcc52*/\n    v49 = v154; /*0x1422fcc59*/\n    if ( (unsigned __int64)v155 < 0x10 ) /*0x1422fcc68*/\n      v50 = (__int128 *)v153; /*0x1422fcc73*/\n    else\n      v50 = (__int128 *)v153[0]; /*0x1422fcc6a*/\n    if ( v154 < 0 ) /*0x1422fcc7d*/\n      unknown_libname_5(v44, v43); /*0x1422fda7e*/\n    if ( (unsigned __int64)v154 > 0xF ) /*0x1422fcc87*/\n    {\n      v196 = v50; /*0x1422fccaa*/\n      v51 = 22; /*0x1422fccbc*/\n      if ( (v154 | 0xFuLL) >= 0x17 ) /*0x1422fccc1*/\n        v51 = v154 | 0xF; /*0x1422fccc1*/\n      v52 = (*off_1538E3BF8[0])[1]; /*0x1422fcccf*/\n      if ( (v154 | 0xFuLL) < 0xFFF ) /*0x1422fccda*/\n      {\n        v55 = (_QWORD *)((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v52)(off_1538E3BF8[0], v51 + 1); /*0x1422fcd0f*/\n        if ( !v55 ) /*0x1422fcd15*/\n        {\n          sub_141320A60(v51 + 1); /*0x1422fda22*/\n          v55 = nullptr; /*0x1422fda28*/\n        }\n      }\n      else\n      {\n        v53 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v52)(off_1538E3BF8[0], v51 + 40); /*0x1422fcce7*/\n        if ( !v53 ) /*0x1422fcced*/\n          sub_141320A60(v51 + 40); /*0x1422fda13*/\n        v54 = v53; /*0x1422fccf3*/\n        v55 = (_QWORD *)((v53 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x1422fccfa*/\n        *(v55 - 1) = v54; /*0x1422fccfe*/\n      }\n      *(_QWORD *)&v192 = v55; /*0x1422fcd1b*/\n      *(_QWORD *)&v193 = v49; /*0x1422fcd22*/\n      *((_QWORD *)&v193 + 1) = v51; /*0x1422fcd29*/\n      memcpy(v55, v196, v49 + 1); /*0x1422fcd40*/\n    }\n    else\n    {\n      *(_QWORD *)&v193 = v154; /*0x1422fcc89*/\n      *((_QWORD *)&v193 + 1) = 15; /*0x1422fcc90*/\n      v192 = *v50; /*0x1422fcc9e*/\n    }\n    v194 = 1; /*0x1422fcd45*/\n    if ( v171 >= 0x10 ) /*0x1422fcd5b*/\n      v42 = (const char **)v168; /*0x1422fcd5d*/\n    *(_QWORD *)&v189 = v42; /*0x1422fcd64*/\n    *((_QWORD *)&v189 + 1) = v170; /*0x1422fcd6b*/\n    sub_140BA5540(&v195, &v189); /*0x1422fcd80*/\n    _guard_dispatch_icall_fptr(); /*0x1422fcdb8*/\n    if ( v194 != 1 || *((_QWORD *)&v193 + 1) < 0x10u ) /*0x1422fcdd0*/\n      goto LABEL_133; /*0x1422fcdd0*/\n    v56 = v192; /*0x1422fcdd2*/\n    if ( (unsigned __int64)(*((_QWORD *)&v193 + 1) + 1LL) < 0x1000 ) /*0x1422fcde4*/\n      goto LABEL_132; /*0x1422fcde4*/\n    if ( (unsigned __int64)(v192 - 8 - *(_QWORD *)(v192 - 8)) >= 0x20 ) /*0x1422fcdf5*/\n      goto LABEL_272; /*0x1422fcdf5*/\n    v56 = *(_QWORD *)(v192 - 8); /*0x1422fce02*/\nLABEL_132:\n    sub_1500BAE10(v56); /*0x1422fce05*/\nLABEL_133:\n    sub_1423720E0(*(_QWORD *)(v10 + 248), &v192, v152, &v189); /*0x1422fce0a*/\n    v179 = v190; /*0x1422fce34*/\n    v190 = 0; /*0x1422fce3e*/\n    v180 = v192; /*0x1422fce4c*/\n    v57 = *((volatile signed __int32 **)&v189 + 1); /*0x1422fce53*/\n    if ( *((_QWORD *)&v189 + 1) ) /*0x1422fce5d*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v189 + 1) + 8LL)) ) /*0x1422fce5f*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v57)(v57); /*0x1422fce6e*/\n        if ( !_InterlockedDecrement(v57 + 3) ) /*0x1422fce74*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v57 + 8LL))(v57); /*0x1422fce84*/\n      }\n    }\nLABEL_137:\n    if ( (_BYTE)v184 != 1 || v183 < 0x10 ) /*0x1422fce9e*/\n      goto LABEL_143; /*0x1422fce9e*/\n    v58 = v181; /*0x1422fcea0*/\n    if ( v183 + 1 < 0x1000 ) /*0x1422fceb2*/\n      goto LABEL_142; /*0x1422fceb2*/\n    if ( (unsigned __int64)(v181 - 8 - *(_QWORD *)(v181 - 8)) >= 0x20 ) /*0x1422fcec3*/\n      goto LABEL_272; /*0x1422fcec3*/\n    v58 = *(_QWORD *)(v181 - 8); /*0x1422fced0*/\nLABEL_142:\n    sub_1500BAE10(v58); /*0x1422fced3*/\nLABEL_143:\n    if ( v171 < 0x10 ) /*0x1422fcee3*/\n      goto LABEL_148; /*0x1422fcee3*/\n    v59 = v168; /*0x1422fcee5*/\n    if ( v171 + 1 < 0x1000 ) /*0x1422fcef7*/\n      goto LABEL_147; /*0x1422fcef7*/\n    if ( (unsigned __int64)&v168[-*((_QWORD *)v168 - 1) - 8] >= 0x20 ) /*0x1422fcf08*/\n      goto LABEL_272; /*0x1422fcf08*/\n    v59 = *((const char **)v168 - 1); /*0x1422fcf15*/\nLABEL_147:\n    sub_1500BAE10(v59); /*0x1422fcf18*/\nLABEL_148:\n    v164 = 0xBB994DF42F2409A3uLL; /*0x1422fcf1d*/\n    v165 = \"-\"; /*0x1422fcf3c*/\n    v166 = 1; /*0x1422fcf43*/\n    v167 = 202; /*0x1422fcf4e*/\n    v148 = off_1503867E8; /*0x1422fcf5f*/\n    v149 = sub_140CE7750; /*0x1422fcf6d*/\n    sub_14231A000(&v180, *(_QWORD *)(v10 + 24), &v148, &v164); /*0x1422fcf87*/\n    v60 = *(_QWORD *)(v10 + 24); /*0x1422fcf8c*/\n    v168 = \"Bedrock::Threading::Async<NetherNet::ESessionError> __cdecl JsonRpc::WebRtcComponent::sendJsonRpcSignal(Nethe\" /*0x1422fcf98*/\n           \"rNet::NetworkID, NetherNet::NetworkID, const std::string &)\";\n    v169 = 168; /*0x1422fcf9f*/\n    v170 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src/common/network/services/signaling/WebRtcComponent.cpp\"; /*0x1422fcfb1*/\n    v171 = 81; /*0x1422fcfb8*/\n    v172 = xmmword_150390CA0; /*0x1422fcfca*/\n    v173 = 0; /*0x1422fcfd1*/\n    v174 = 0; /*0x1422fcfd8*/\n    v62 = *((_QWORD *)&v179 + 1); /*0x1422fcfea*/\n    v61 = v179; /*0x1422fcfea*/\n    v179 = 0; /*0x1422fcff4*/\n    *((_QWORD *)&v189 + 1) = 0; /*0x1422fcffb*/\n    *(_QWORD *)&v189 = off_150391D90; /*0x1422fd00d*/\n    v161 = 0; /*0x1422fd014*/\n    v160 = 0; /*0x1422fd01b*/\n    v191 = __PAIR128__(v62, v61); /*0x1422fd022*/\n    v64 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1422fd04a*/\n                      off_1538E3BF8[0],\n                      432);\n    if ( !v64 ) /*0x1422fd050*/\n      sub_141320A60(432); /*0x1422fd9d3*/\n    v64[1] = 0x100000001LL; /*0x1422fd060*/\n    *v64 = off_150277C40; /*0x1422fd06c*/\n    v195 = 0; /*0x1422fd073*/\n    if ( v62 ) /*0x1422fd07d*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v62 + 8)); /*0x1422fd07f*/\n      v65 = *((_QWORD *)&v191 + 1); /*0x1422fd08b*/\n      v61 = v191; /*0x1422fd08b*/\n    }\n    else\n    {\n      v65 = 0; /*0x1422fd094*/\n    }\n    *(_QWORD *)&v195 = v61; /*0x1422fd097*/\n    *((_QWORD *)&v195 + 1) = v65; /*0x1422fd09e*/\n    v192 = 0; /*0x1422fd0a5*/\n    if ( (_QWORD)v189 ) /*0x1422fd0b6*/\n    {\n      (*(void (__fastcall **)(__int128 *, __int128 *))v189)(&v189, &v192); /*0x1422fd0c9*/\n      v66 = v189; /*0x1422fd0cf*/\n    }\n    else\n    {\n      v66 = 0; /*0x1422fd0d8*/\n    }\n    *(_QWORD *)&v189 = 0; /*0x1422fd0da*/\n    *(_QWORD *)&v192 = v66; /*0x1422fd0e5*/\n    if ( !v60 ) /*0x1422fd0ef*/\n      sub_1408ADBD0(); /*0x1422fd9b8*/\n    v196 = v64; /*0x1422fd0f5*/\n    v67 = v64 + 2; /*0x1422fd0fc*/\n    LOBYTE(v63) = 1; /*0x1422fd10e*/\n    sub_140FF9380(v64 + 2, v60, &v168, v63); /*0x1422fd111*/\n    v181 = 0; /*0x1422fd11a*/\n    if ( (_QWORD)v192 ) /*0x1422fd12b*/\n    {\n      (*(void (__fastcall **)(__int128 *, __int128 *))v192)(&v192, &v181); /*0x1422fd13e*/\n      v68 = (void (__fastcall **)(__int128 *, char *))v192; /*0x1422fd144*/\n    }\n    else\n    {\n      v68 = nullptr; /*0x1422fd14d*/\n    }\n    v69 = (char *)v196; /*0x1422fd14f*/\n    *(_QWORD *)&v192 = 0; /*0x1422fd156*/\n    *(_QWORD *)&v181 = v68; /*0x1422fd161*/\n    *(_OWORD *)((char *)v196 + 168) = 0; /*0x1422fd168*/\n    *((_QWORD *)v69 + 20) = &off_150272B00; /*0x1422fd177*/\n    *((_QWORD *)v69 + 23) = &off_150391D30; /*0x1422fd185*/\n    *((_OWORD *)v69 + 12) = 0; /*0x1422fd18c*/\n    if ( v68 ) /*0x1422fd197*/\n    {\n      (*v68)(&v181, v69 + 192); /*0x1422fd1aa*/\n      v70 = v181; /*0x1422fd1b0*/\n    }\n    else\n    {\n      v70 = 0; /*0x1422fd1b9*/\n    }\n    *(_QWORD *)&v181 = 0; /*0x1422fd1bb*/\n    *((_QWORD *)v69 + 24) = v70; /*0x1422fd1c6*/\n    *((_DWORD *)v69 + 64) = 0; /*0x1422fd1cd*/\n    *((_QWORD *)v69 + 33) = &off_150272280; /*0x1422fd1df*/\n    v69[272] = 1; /*0x1422fd1e6*/\n    v69[284] = 0; /*0x1422fd1ee*/\n    *((_QWORD *)v69 + 2) = off_150391CB0; /*0x1422fd1fd*/\n    *((_QWORD *)v69 + 20) = off_150391CE0; /*0x1422fd208*/\n    *((_QWORD *)v69 + 23) = off_150391D00; /*0x1422fd216*/\n    *((_DWORD *)v69 + 72) = 0; /*0x1422fd224*/\n    *(_OWORD *)(v69 + 296) = 0; /*0x1422fd22f*/\n    *(_OWORD *)(v69 + 312) = 0; /*0x1422fd237*/\n    *(_OWORD *)(v69 + 328) = 0; /*0x1422fd23f*/\n    *(_OWORD *)(v69 + 344) = 0; /*0x1422fd247*/\n    *((_QWORD *)v69 + 45) = 0; /*0x1422fd24f*/\n    Mtx_init_in_situ((_Mtx_t)(v69 + 288), 2); /*0x1422fd25f*/\n    *((_DWORD *)v69 + 92) = v61 == 0; /*0x1422fd26c*/\n    *(_OWORD *)(v69 + 376) = 0; /*0x1422fd273*/\n    *(_OWORD *)(v69 + 385) = 0; /*0x1422fd27b*/\n    *((_QWORD *)v69 + 51) = v61; /*0x1422fd283*/\n    *((_QWORD *)v69 + 52) = v65; /*0x1422fd28a*/\n    v195 = 0; /*0x1422fd291*/\n    *((_QWORD *)v69 + 53) = 0; /*0x1422fd298*/\n    if ( !*((_QWORD *)v69 + 24) ) /*0x1422fd2a3*/\n      *(_DWORD *)qword_1539CAAE0 = -559038242; /*0x1422fd2b4*/\n    if ( (_QWORD)v192 ) /*0x1422fd2c4*/\n      (*(void (__fastcall **)(__int128 *))(v192 + 8))(&v192); /*0x1422fd2d1*/\n    v71 = *((volatile signed __int32 **)&v195 + 1); /*0x1422fd2d7*/\n    if ( *((_QWORD *)&v195 + 1) ) /*0x1422fd2e1*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v195 + 1) + 8LL)) ) /*0x1422fd2e3*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v71)(v71); /*0x1422fd2f3*/\n        if ( !_InterlockedDecrement(v71 + 3) ) /*0x1422fd2f9*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v71 + 8LL))(v71); /*0x1422fd30a*/\n      }\n    }\n    v72 = v69 + 160; /*0x1422fd310*/\n    v162 = v67; /*0x1422fd317*/\n    v163 = v69; /*0x1422fd31e*/\n    v73 = *((_QWORD *)v69 + 22); /*0x1422fd325*/\n    if ( !v73 || !*(_DWORD *)(v73 + 8) ) /*0x1422fd331*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)v69 + 2); /*0x1422fd337*/\n      _InterlockedIncrement((volatile signed __int32 *)v69 + 3); /*0x1422fd340*/\n      *((_QWORD *)v69 + 21) = v72; /*0x1422fd345*/\n      v74 = *((volatile signed __int32 **)v69 + 22); /*0x1422fd34c*/\n      *((_QWORD *)v69 + 22) = v69; /*0x1422fd353*/\n      if ( v74 && !_InterlockedDecrement(v74 + 3) ) /*0x1422fd35f*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v74 + 8LL))(v74); /*0x1422fd36c*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)v69 + 2) ) /*0x1422fd372*/\n      {\n        (**(void (__fastcall ***)(void *))v69)(v69); /*0x1422fd38b*/\n        if ( !_InterlockedDecrement((volatile signed __int32 *)v69 + 3) ) /*0x1422fd391*/\n          (*(void (__fastcall **)(char *))(*(_QWORD *)v69 + 8LL))(v69); /*0x1422fd3a4*/\n      }\n    }\n    v192 = 0; /*0x1422fd3ad*/\n    _InterlockedIncrement((volatile signed __int32 *)v69 + 2); /*0x1422fd3b4*/\n    *(_QWORD *)&v192 = v67; /*0x1422fd3b9*/\n    *((_QWORD *)&v192 + 1) = v69; /*0x1422fd3c0*/\n    (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)v60 + 24LL))(v60, &v192); /*0x1422fd3d8*/\n    v75 = *((volatile signed __int32 **)&v191 + 1); /*0x1422fd3e6*/\n    if ( (_QWORD)v191 ) /*0x1422fd3f0*/\n    {\n      v195 = v191; /*0x1422fd3f6*/\n      v191 = 0; /*0x1422fd407*/\n      v76 = *((_QWORD *)v69 + 22); /*0x1422fd40e*/\n      if ( !v76 ) /*0x1422fd418*/\nLABEL_268:\n        sub_1408DADB0(); /*0x1422fda30*/\n      v77 = *(_DWORD *)(v76 + 8); /*0x1422fd41e*/\n      do /*0x1422fd440*/\n      {\n        if ( !v77 ) /*0x1422fd432*/\n          goto LABEL_268; /*0x1422fd432*/\n        v78 = v77; /*0x1422fd43b*/\n        v77 = _InterlockedCompareExchange((volatile signed __int32 *)(v76 + 8), v77 + 1, v77); /*0x1422fd43b*/\n      }\n      while ( v78 != v77 ); /*0x1422fd440*/\n      v79 = *((_QWORD *)v69 + 21); /*0x1422fd442*/\n      v80 = *((volatile signed __int32 **)v69 + 22); /*0x1422fd449*/\n      v81 = v79 - 144; /*0x1422fd450*/\n      if ( !v79 ) /*0x1422fd45a*/\n        v81 = 0; /*0x1422fd45a*/\n      if ( v80 ) /*0x1422fd461*/\n      {\n        _InterlockedIncrement(v80 + 3); /*0x1422fd463*/\n        if ( !_InterlockedDecrement(v80 + 2) ) /*0x1422fd468*/\n        {\n          (**(void (__fastcall ***)(volatile signed __int32 *))v80)(v80); /*0x1422fd47f*/\n          if ( !_InterlockedDecrement(v80 + 3) ) /*0x1422fd485*/\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v80 + 8LL))(v80); /*0x1422fd494*/\n          v69 = (char *)v196; /*0x1422fd49d*/\n        }\n      }\n      else\n      {\n        v81 = 0; /*0x1422fd4a6*/\n      }\n      *(_QWORD *)&v181 = off_150391D60; /*0x1422fd4b6*/\n      *((_QWORD *)&v181 + 1) = v81; /*0x1422fd4bd*/\n      v182 = v80; /*0x1422fd4c4*/\n      v186 = &v181; /*0x1422fd4d2*/\n      (*(void (__fastcall **)(_QWORD))(*(_QWORD *)v195 + 16LL))(v195); /*0x1422fd4e0*/\n      v82 = *((volatile signed __int32 **)&v195 + 1); /*0x1422fd4e7*/\n      if ( *((_QWORD *)&v195 + 1) ) /*0x1422fd4f1*/\n      {\n        if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v195 + 1) + 8LL)) ) /*0x1422fd4f3*/\n        {\n          (**(void (__fastcall ***)(volatile signed __int32 *))v82)(v82); /*0x1422fd502*/\n          if ( !_InterlockedDecrement(v82 + 3) ) /*0x1422fd508*/\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v82 + 8LL))(v82); /*0x1422fd518*/\n        }\n      }\n      v75 = *((volatile signed __int32 **)&v191 + 1); /*0x1422fd51e*/\n    }\n    if ( v75 ) /*0x1422fd528*/\n    {\n      if ( !_InterlockedDecrement(v75 + 2) ) /*0x1422fd52a*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v75)(v75); /*0x1422fd53a*/\n        if ( !_InterlockedDecrement(v75 + 3) ) /*0x1422fd540*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v75 + 8LL))(v75); /*0x1422fd551*/\n      }\n    }\n    v83 = *((volatile signed __int32 **)&v160 + 1); /*0x1422fd557*/\n    if ( *((_QWORD *)&v160 + 1) ) /*0x1422fd561*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v160 + 1) + 8LL)) ) /*0x1422fd563*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v83)(v83); /*0x1422fd572*/\n        if ( !_InterlockedDecrement(v83 + 3) ) /*0x1422fd578*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v83 + 8LL))(v83); /*0x1422fd588*/\n      }\n    }\n    if ( (_QWORD)v189 ) /*0x1422fd598*/\n      (*(void (__fastcall **)(__int128 *))(v189 + 8))(&v189); /*0x1422fd5a5*/\n    v181 = 0; /*0x1422fd5ae*/\n    _InterlockedIncrement((volatile signed __int32 *)v69 + 2); /*0x1422fd5b5*/\n    *(_QWORD *)&v181 = v67; /*0x1422fd5ba*/\n    *((_QWORD *)&v181 + 1) = v69; /*0x1422fd5c1*/\n    sub_14110A7C0(v60, &v181); /*0x1422fd5d2*/\n    v84 = *((volatile signed __int32 **)&v161 + 1); /*0x1422fd5d8*/\n    if ( *((_QWORD *)&v161 + 1) ) /*0x1422fd5e2*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v161 + 1) + 8LL)) ) /*0x1422fd5e4*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v84)(v84); /*0x1422fd5f3*/\n        if ( !_InterlockedDecrement(v84 + 3) ) /*0x1422fd5f9*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v84 + 8LL))(v84); /*0x1422fd609*/\n      }\n    }\n    *a2 = v72; /*0x1422fd60f*/\n    a2[1] = v69; /*0x1422fd612*/\n    v85 = *((volatile signed __int32 **)&v180 + 1); /*0x1422fd616*/\n    if ( *((_QWORD *)&v180 + 1) ) /*0x1422fd620*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v180 + 1) + 8LL)) ) /*0x1422fd622*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v85)(v85); /*0x1422fd631*/\n        if ( !_InterlockedDecrement(v85 + 3) ) /*0x1422fd637*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v85 + 8LL))(v85); /*0x1422fd647*/\n      }\n    }\n    v86 = *((volatile signed __int32 **)&v179 + 1); /*0x1422fd64d*/\n    if ( *((_QWORD *)&v179 + 1) ) /*0x1422fd65b*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v179 + 1) + 8LL)) ) /*0x1422fd65d*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v86)(v86); /*0x1422fd66c*/\n        if ( !_InterlockedDecrement(v86 + 3) ) /*0x1422fd672*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v86 + 8LL))(v86); /*0x1422fd682*/\n      }\n    }\n    sub_14091E260(v157); /*0x1422fd68f*/\n    sub_14091E260(v152); /*0x1422fd69b*/\n    if ( v159 < 0x10 ) /*0x1422fd6ab*/\n      goto LABEL_224; /*0x1422fd6ab*/\n    v87 = v158[0]; /*0x1422fd6ad*/\n    if ( v159 + 1 < 0x1000 ) /*0x1422fd6bf*/\n      goto LABEL_223; /*0x1422fd6bf*/\n    if ( (unsigned __int64)(v158[0] - 8LL - *(_QWORD *)(v158[0] - 8LL)) >= 0x20 ) /*0x1422fd6d0*/\n      goto LABEL_272; /*0x1422fd6d0*/\n    v87 = *(_QWORD *)(v158[0] - 8LL); /*0x1422fd6dd*/\nLABEL_223:\n    sub_1500BAE10(v87); /*0x1422fd6e0*/\nLABEL_224:\n    v102[0] = off_150280B88; /*0x1422fd6e5*/\n    v130 = off_150280D60; /*0x1422fd6f7*/\n    free(Block[0]); /*0x1422fd705*/\n    if ( *((_QWORD *)&v139 + 1) ) /*0x1422fd715*/\n      sub_1500BAE10(*((_QWORD *)&v139 + 1)); /*0x1422fd71c*/\n    free(v134[1]); /*0x1422fd728*/\n    if ( v134[0] ) /*0x1422fd738*/\n      sub_1500BAE10(v134[0]); /*0x1422fd73f*/\n    v88 = v132; /*0x1422fd744*/\n    if ( (_QWORD)v132 ) /*0x1422fd74e*/\n    {\n      if ( (_QWORD)v133 - (_QWORD)v132 >= 0x1000u ) /*0x1422fd761*/\n      {\n        if ( (unsigned __int64)(v132 - 8 - *(_QWORD *)(v132 - 8)) < 0x20 ) /*0x1422fd772*/\n        {\n          v89 = a2; /*0x1422fd778*/\n          v88 = *(_QWORD *)(v132 - 8); /*0x1422fd77f*/\n          goto LABEL_233; /*0x1422fd782*/\n        }\nLABEL_272:\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1422fda5e*/\n      }\n      v89 = a2; /*0x1422fd784*/\nLABEL_233:\n      sub_1500BAE10(v88); /*0x1422fd787*/\n      v132 = 0; /*0x1422fd796*/\n      *(_QWORD *)&v133 = 0; /*0x1422fd799*/\n      a2 = v89; /*0x1422fd7a1*/\n    }\n    v115 = off_150280B90; /*0x1422fd7ab*/\n    free(v125[0]); /*0x1422fd7b9*/\n    if ( *((_QWORD *)&v124 + 1) ) /*0x1422fd7c9*/\n      sub_1500BAE10(*((_QWORD *)&v124 + 1)); /*0x1422fd7d0*/\n    free(v119[1]); /*0x1422fd7dc*/\n    if ( v119[0] ) /*0x1422fd7ec*/\n      sub_1500BAE10(v119[0]); /*0x1422fd7f3*/\n    v90 = v117; /*0x1422fd7f8*/\n    if ( (_QWORD)v117 ) /*0x1422fd802*/\n    {\n      if ( (_QWORD)v118 - (_QWORD)v117 < 0x1000u ) /*0x1422fd815*/\n      {\n        v91 = a2; /*0x1422fd838*/\n      }\n      else\n      {\n        if ( (unsigned __int64)(v117 - 8 - *(_QWORD *)(v117 - 8)) >= 0x20 ) /*0x1422fd826*/\n          goto LABEL_272; /*0x1422fd826*/\n        v91 = a2; /*0x1422fd82c*/\n        v90 = *(_QWORD *)(v117 - 8); /*0x1422fd833*/\n      }\n      sub_1500BAE10(v90); /*0x1422fd842*/\n      v117 = 0; /*0x1422fd84a*/\n      *(_QWORD *)&v118 = 0; /*0x1422fd84d*/\n      a2 = v91; /*0x1422fd855*/\n    }\n    v102[0] = off_1502746F8; /*0x1422fd85f*/\n    v92 = v107; /*0x1422fd863*/\n    if ( (_DWORD)v108 ) /*0x1422fd87d*/\n    {\n      v93 = 48LL * (unsigned int)v108; /*0x1422fd883*/\n      v94 = 0; /*0x1422fd887*/\n      do /*0x1422fd8a0*/\n      {\n        if ( v92[v94 + 16] == 1 ) /*0x1422fd8a8*/\n        {\n          v95 = *(_QWORD *)&v92[v94 + 8]; /*0x1422fd8aa*/\n          if ( (v95 & 0x80000000000000LL) != 0 ) /*0x1422fd8b4*/\n            (*((void (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 4))( /*0x1422fd8cb*/\n              off_1538E3BF8[0],\n              (v95 & 0xFF00FFFFFFFFFFFFuLL) - 8);\n          *(_QWORD *)&v92[v94 + 8] = 0; /*0x1422fd890*/\n        }\n        v94 += 48; /*0x1422fd899*/\n      }\n      while ( v93 != v94 ); /*0x1422fd8a0*/\n      v92 = v107; /*0x1422fd8d4*/\n    }\n    if ( v109 != v92 && v92 ) /*0x1422fd8f1*/\n      (*((void (__fastcall **)(__int64 (__fastcall ***)(), _BYTE *))*off_1538E3BF8[0] + 2))(off_1538E3BF8[0], v92); /*0x1422fd8fd*/\n    v96 = v104; /*0x1422fd904*/\n    if ( (_DWORD)v105 ) /*0x1422fd90f*/\n    {\n      v97 = 32LL * (unsigned int)v105; /*0x1422fd911*/\n      v98 = 0; /*0x1422fd915*/\n      do /*0x1422fd930*/\n      {\n        if ( v96[v98 + 16] == 1 ) /*0x1422fd938*/\n        {\n          v99 = *(_QWORD *)&v96[v98 + 8]; /*0x1422fd93a*/\n          if ( (v99 & 0x80000000000000LL) != 0 ) /*0x1422fd944*/\n            (*((void (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 4))( /*0x1422fd95b*/\n              off_1538E3BF8[0],\n              (v99 & 0xFF00FFFFFFFFFFFFuLL) - 8);\n          *(_QWORD *)&v96[v98 + 8] = 0; /*0x1422fd920*/\n        }\n        v98 += 32; /*0x1422fd929*/\n      }\n      while ( v97 != v98 ); /*0x1422fd930*/\n      v96 = v104; /*0x1422fd964*/\n    }\n    if ( v106 != v96 && v96 ) /*0x1422fd977*/\n      (*((void (__fastcall **)(__int64 (__fastcall ***)(), _BYTE *))*off_1538E3BF8[0] + 2))(off_1538E3BF8[0], v96); /*0x1422fd983*/\n    sub_140923AA0(v100); /*0x1422fd98e*/\n  }\n  Mtx_unlock(v178); /*0x1422fc459*/\nLABEL_58:\n  v25 = *((volatile signed __int32 **)&v177 + 1); /*0x1422fc45e*/\n  if ( *((_QWORD *)&v177 + 1) ) /*0x1422fc468*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v177 + 1) + 8LL)) ) /*0x1422fc46a*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v25)(v25); /*0x1422fc479*/\n      if ( !_InterlockedDecrement(v25 + 3) ) /*0x1422fc47f*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v25 + 8LL))(v25); /*0x1422fc48f*/\n    }\n  }\n  return a2; /*0x1422fc498*/\n}",
  "refs": [
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x150271c30",
      "name": "off_150271C30"
    },
    {
      "addr": "0x150271c50",
      "name": "off_150271C50"
    },
    {
      "addr": "0x150271c70",
      "name": "off_150271C70"
    },
    {
      "addr": "0x1500caa90",
      "name": "?_Throw_Cpp_error@std@@YAXH@Z"
    },
    {
      "addr": "0x1500caa80",
      "name": "_Mtx_lock"
    },
    {
      "addr": "0x140279c90",
      "name": "sub_140279C90"
    },
    {
      "addr": "0x1408aa060",
      "name": "unknown_libname_5"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x14296a6a0",
      "name": "sub_14296A6A0"
    },
    {
      "addr": "0x142319a80",
      "name": "sub_142319A80"
    },
    {
      "addr": "0x150280b88",
      "name": "off_150280B88"
    },
    {
      "addr": "0x150280b90",
      "name": "off_150280B90"
    },
    {
      "addr": "0x150280d60",
      "name": "off_150280D60"
    },
    {
      "addr": "0x150392d90",
      "name": "off_150392D90"
    },
    {
      "addr": "0x14092ac20",
      "name": "sub_14092AC20"
    },
    {
      "addr": "0x153958688",
      "name": "qword_153958688"
    },
    {
      "addr": "0x142371040",
      "name": "sub_142371040"
    },
    {
      "addr": "0x142371020",
      "name": "sub_142371020"
    },
    {
      "addr": "0x142c7dea0",
      "name": "sub_142C7DEA0"
    },
    {
      "addr": "0x140b4e930",
      "name": "sub_140B4E930"
    },
    {
      "addr": "0x1507e11d0",
      "name": "a08x04x04x04x08",
      "string": "{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}"
    },
    {
      "addr": "0x140005c70",
      "name": "sub_140005C70"
    },
    {
      "addr": "0x142319cf0",
      "name": "sub_142319CF0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x142371820",
      "name": "sub_142371820"
    },
    {
      "addr": "0x15035b9d0",
      "name": "off_15035B9D0"
    },
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x15035b9f0",
      "name": "off_15035B9F0"
    },
    {
      "addr": "0x15035ba10",
      "name": "off_15035BA10"
    },
    {
      "addr": "0x142371ea0",
      "name": "sub_142371EA0"
    },
    {
      "addr": "0x140ba5540",
      "name": "sub_140BA5540"
    },
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x1423720e0",
      "name": "sub_1423720E0"
    },
    {
      "addr": "0x150b8482d",
      "name": "asc_150B8482D",
      "string": "----------------"
    },
    {
      "addr": "0x1503867e8",
      "name": "off_1503867E8"
    },
    {
      "addr": "0x140ce7750",
      "name": "sub_140CE7750"
    },
    {
      "addr": "0x14231a000",
      "name": "sub_14231A000"
    },
    {
      "addr": "0x150ba1111",
      "name": "aBedrockThreadi_73",
      "string": "Bedrock::Threading::Async<NetherNet::ESessionError> __cdecl JsonRpc::WebRtcComponent::sendJsonRpcSignal(NetherNet::NetworkID, NetherNet::NetworkID, const std::string &)"
    },
    {
      "addr": "0x15085bc5d",
      "name": "aDAWork1SHandhe_86",
      "string": "D:\\a\\_work\\1\\s\\handheld/src/common/network/services/signaling/WebRtcComponent.cpp"
    },
    {
      "addr": "0x150390ca0",
      "name": "xmmword_150390CA0"
    },
    {
      "addr": "0x150391d90",
      "name": "off_150391D90"
    },
    {
      "addr": "0x150277c40",
      "name": "off_150277C40"
    },
    {
      "addr": "0x1408adbd0",
      "name": "sub_1408ADBD0"
    },
    {
      "addr": "0x140ff9380",
      "name": "sub_140FF9380"
    },
    {
      "addr": "0x150272b00",
      "name": "off_150272B00"
    },
    {
      "addr": "0x150391d30",
      "name": "off_150391D30"
    },
    {
      "addr": "0x150272280",
      "name": "off_150272280"
    },
    {
      "addr": "0x150391cb0",
      "name": "off_150391CB0"
    },
    {
      "addr": "0x150391ce0",
      "name": "off_150391CE0"
    },
    {
      "addr": "0x150391d00",
      "name": "off_150391D00"
    },
    {
      "addr": "0x1500ca900",
      "name": "_Mtx_init_in_situ"
    },
    {
      "addr": "0x1539caae0",
      "name": "qword_1539CAAE0"
    },
    {
      "addr": "0x1408dadb0",
      "name": "sub_1408DADB0"
    },
    {
      "addr": "0x150391d60",
      "name": "off_150391D60"
    },
    {
      "addr": "0x14110a7c0",
      "name": "sub_14110A7C0"
    },
    {
      "addr": "0x14091e260",
      "name": "sub_14091E260"
    },
    {
      "addr": "0x150cccbe8",
      "name": "__imp_free"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1502746f8",
      "name": "off_1502746F8"
    },
    {
      "addr": "0x140923aa0",
      "name": "sub_140923AA0"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    }
  ]
}
```
