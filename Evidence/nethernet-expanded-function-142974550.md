# NetherNet function 0x142974550

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm important layout/control flow with assembly.

```json
{
  "addr": "0x142974550",
  "code": "// Hidden C++ exception states: #wind=23\n__int64 __fastcall sub_142974550(_QWORD *a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  __int64 v5; // rdi\n  __int64 v6; // rcx\n  __int64 v7; // rax\n  __int64 v8; // rcx\n  __int64 v9; // rdi\n  __int64 v10; // rdx\n  __int64 v11; // rcx\n  __int128 v12; // xmm1\n  __int128 v13; // xmm2\n  __int128 v14; // xmm3\n  int v15; // eax\n  __int64 v16; // rcx\n  __int64 v17; // r14\n  __int64 *v18; // rdi\n  __int64 *v19; // rbx\n  volatile signed __int32 *v20; // rsi\n  int v21; // eax\n  __int64 v22; // r12\n  __int64 v23; // r15\n  __int64 v24; // rcx\n  __int64 v25; // rdi\n  __m256i *v26; // rax\n  char v27; // si\n  __int64 v28; // rcx\n  __m256i *v29; // rax\n  char v30; // si\n  __int64 v31; // rcx\n  _QWORD *v32; // rsi\n  _QWORD *v33; // r10\n  int v34; // esi\n  unsigned __int16 v35; // ax\n  int v36; // ecx\n  int v37; // edx\n  unsigned __int16 v38; // cx\n  __int64 v39; // rcx\n  __int64 v40; // rax\n  __int64 *v41; // rdx\n  volatile signed __int32 *v42; // rsi\n  __int64 v43; // rbx\n  __int64 v44; // rdi\n  __int64 v45; // rax\n  __int64 v46; // rcx\n  __int64 v47; // rax\n  __int64 (__fastcall **v48)(); // rsi\n  __int64 (__fastcall **v49)(); // rdi\n  __int64 v50; // r12\n  __int64 (__fastcall **v51)(); // rsi\n  __int64 v52; // r8\n  __m256i *v53; // r15\n  const void *v54; // r9\n  size_t v55; // rsi\n  __m256i *v56; // rdi\n  __m256i *v57; // r9\n  size_t v58; // rsi\n  _QWORD *v59; // rdi\n  __m256i *v60; // r9\n  size_t v61; // rsi\n  _QWORD *v62; // rdi\n  __int64 (__fastcall **v63)(); // r15\n  __int64 v64; // r14\n  signed __int64 v65; // rbx\n  unsigned __int64 v66; // rax\n  unsigned __int64 v67; // rcx\n  unsigned __int64 v68; // r14\n  __int64 v69; // rdx\n  __int64 v70; // rdi\n  __int64 v71; // rsi\n  __int64 v72; // rax\n  unsigned __int64 v73; // rsi\n  __int64 v74; // rax\n  __int64 v75; // rsi\n  __int64 v76; // r14\n  __int64 (__fastcall **v77)(); // rbx\n  __int64 v78; // rcx\n  __int64 v79; // rax\n  __int64 v80; // rcx\n  __int64 (__fastcall **v81)(); // rbx\n  __int64 v82; // r13\n  __int64 v83; // rsi\n  __int64 v84; // r8\n  void (__fastcall ***v85)(_QWORD, __int64); // rcx\n  __int64 v86; // rdi\n  __int64 v87; // rdx\n  __int64 v88; // rcx\n  _QWORD *v89; // r15\n  __int64 v90; // rax\n  __int64 v91; // rsi\n  __int128 *v92; // r14\n  __int64 v93; // rbx\n  __int64 (__fastcall *v94)(); // rax\n  __int64 v95; // r15\n  __int64 v96; // rax\n  _QWORD *v97; // r15\n  __int16 v98; // bx\n  __int64 v99; // rsi\n  __int64 v100; // rdx\n  __int64 v101; // rax\n  __int64 v102; // rcx\n  __int64 v103; // rsi\n  __int64 v104; // r14\n  __int128 v105; // xmm0\n  _BYTE *v106; // rcx\n  __int128 v107; // rdi\n  __int64 v108; // rax\n  __int64 v109; // rsi\n  __int64 v110; // rcx\n  __int64 v111; // rsi\n  __int64 v112; // rdi\n  __int64 v113; // rax\n  volatile signed __int32 *v114; // rbx\n  __int64 v115; // rcx\n  __int64 v116; // rsi\n  volatile signed __int32 *v117; // rsi\n  char v119; // al\n  unsigned __int16 v120; // di\n  __int64 v121; // r14\n  int v122; // eax\n  int v123; // ecx\n  unsigned __int16 v124; // ax\n  __int64 v125; // rcx\n  __int64 v126; // rax\n  __int64 *v127; // rdx\n  volatile signed __int32 *v128; // rsi\n  __int64 (__fastcall **v129)(); // [rsp+A0h] [rbp-38h] BYREF\n  __int64 (__fastcall **v130)(); // [rsp+A8h] [rbp-30h]\n  __int64 (__fastcall **v131)(); // [rsp+B0h] [rbp-28h]\n  int v132; // [rsp+C0h] [rbp-18h]\n  int v133; // [rsp+F8h] [rbp+20h]\n  int v134; // [rsp+208h] [rbp+130h]\n  unsigned int v135; // [rsp+20Ch] [rbp+134h]\n  char v136; // [rsp+212h] [rbp+13Ah]\n  __int64 *v137; // [rsp+228h] [rbp+150h] BYREF\n  __int64 *v138; // [rsp+230h] [rbp+158h]\n  __int64 *v139; // [rsp+238h] [rbp+160h]\n  _QWORD v140[2]; // [rsp+240h] [rbp+168h] BYREF\n  _QWORD v141[2]; // [rsp+250h] [rbp+178h] BYREF\n  __int64 v142; // [rsp+260h] [rbp+188h]\n  __m256i v143; // [rsp+268h] [rbp+190h] BYREF\n  _QWORD v144[3]; // [rsp+2A0h] [rbp+1C8h] BYREF\n  unsigned __int64 v145; // [rsp+2B8h] [rbp+1E0h]\n  _QWORD v146[3]; // [rsp+2C0h] [rbp+1E8h] BYREF\n  unsigned __int64 v147; // [rsp+2D8h] [rbp+200h]\n  __int128 v148; // [rsp+338h] [rbp+260h] BYREF\n  __int128 v149; // [rsp+348h] [rbp+270h] BYREF\n  __int128 v150; // [rsp+358h] [rbp+280h]\n  unsigned __int64 v151; // [rsp+370h] [rbp+298h]\n  _QWORD v152[4]; // [rsp+378h] [rbp+2A0h] BYREF\n  __int128 v153; // [rsp+398h] [rbp+2C0h] BYREF\n  __int128 v154; // [rsp+3A8h] [rbp+2D0h]\n  __int64 (__fastcall **v155)(); // [rsp+3C0h] [rbp+2E8h] BYREF\n  _BYTE v156[24]; // [rsp+3C8h] [rbp+2F0h] BYREF\n  __int64 v157; // [rsp+3E0h] [rbp+308h]\n  __int64 v158; // [rsp+3E8h] [rbp+310h]\n  __int64 v159; // [rsp+3F0h] [rbp+318h]\n  __int64 v160; // [rsp+3F8h] [rbp+320h]\n  __int64 v161; // [rsp+400h] [rbp+328h]\n  __int64 (__fastcall **v162)(); // [rsp+408h] [rbp+330h]\n  __int64 v163; // [rsp+410h] [rbp+338h]\n  __int64 v164; // [rsp+418h] [rbp+340h]\n  __int64 v165; // [rsp+420h] [rbp+348h]\n\n  v165 = -2; /*0x142974572*/\n  v163 = a4; /*0x14297457d*/\n  v159 = a2; /*0x142974587*/\n  v161 = (__int64)a1; /*0x142974595*/\n  *a1 = &off_150270BF0; /*0x14297459c*/\n  v5 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x1429745b9*/\n  if ( !v5 ) /*0x1429745bf*/\n    sub_141320A60(24); /*0x142975d9a*/\n  *(_QWORD *)(v5 + 8) = 0x100000001LL; /*0x1429745cf*/\n  *(_QWORD *)v5 = off_150270C00; /*0x1429745da*/\n  *(_BYTE *)(v5 + 16) = 1; /*0x1429745e4*/\n  v6 = v161; /*0x1429745e8*/\n  *(_QWORD *)(v161 + 8) = v5 + 16; /*0x1429745ef*/\n  *(_QWORD *)(v6 + 16) = v5; /*0x1429745f3*/\n  *(_QWORD *)v6 = off_1503B4750; /*0x1429745fe*/\n  *(_OWORD *)(v6 + 24) = 0; /*0x142974604*/\n  v7 = *(_QWORD *)(v159 + 32); /*0x14297460f*/\n  if ( v7 ) /*0x142974616*/\n    _InterlockedIncrement((volatile signed __int32 *)(v7 + 8)); /*0x142974618*/\n  v8 = v159; /*0x14297461c*/\n  v9 = v161; /*0x142974627*/\n  *(_QWORD *)(v161 + 24) = *(_QWORD *)(v159 + 24); /*0x14297462e*/\n  *(_QWORD *)(v9 + 32) = *(_QWORD *)(v8 + 32); /*0x142974636*/\n  *(_QWORD *)(v9 + 40) = *(_QWORD *)(v8 + 40); /*0x14297463e*/\n  *(_QWORD *)v9 = off_1503B2FF0; /*0x142974649*/\n  *(_QWORD *)(v9 + 48) = &off_1503B3040; /*0x142974653*/\n  *(_QWORD *)(v9 + 56) = off_1503B30F0; /*0x14297465e*/\n  *(_QWORD *)(v9 + 64) = off_1503B3100; /*0x142974669*/\n  *(_DWORD *)(v9 + 72) = 1; /*0x14297466d*/\n  *(_QWORD *)(v9 + 80) = 0; /*0x142974674*/\n  *(_OWORD *)(v9 + 88) = *(_OWORD *)a3; /*0x14297467f*/\n  *(_QWORD *)(v9 + 104) = *(_QWORD *)(a3 + 16); /*0x142974687*/\n  *(_OWORD *)(v9 + 136) = 0; /*0x142974692*/\n  *(_OWORD *)(v9 + 152) = 0; /*0x142974699*/\n  *(_OWORD *)(v9 + 168) = 0; /*0x1429746a0*/\n  *(_OWORD *)(v9 + 184) = 0; /*0x1429746a7*/\n  *(_QWORD *)(v9 + 200) = 0; /*0x1429746ae*/\n  *(_OWORD *)(v9 + 112) = 0; /*0x1429746b9*/\n  *(_DWORD *)(v9 + 128) = 0; /*0x1429746bd*/\n  Mtx_init_in_situ((_Mtx_t)(v9 + 128), 2); /*0x1429746cc*/\n  *(_DWORD *)(v9 + 208) = 0; /*0x1429746d8*/\n  *(_OWORD *)(v9 + 216) = 0; /*0x1429746e2*/\n  *(_OWORD *)(v9 + 232) = 0; /*0x1429746e9*/\n  *(_OWORD *)(v9 + 248) = 0; /*0x1429746f0*/\n  *(_OWORD *)(v9 + 264) = 0; /*0x1429746f7*/\n  *(_QWORD *)(v9 + 280) = 0; /*0x1429746fe*/\n  Mtx_init_in_situ((_Mtx_t)(v9 + 208), 2); /*0x14297470e*/\n  v142 = v9 + 288; /*0x14297471a*/\n  ((void (*)(void))sub_140078C70)(); /*0x142974721*/\n  v10 = v161; /*0x142974727*/\n  *(_BYTE *)(v161 + 704) = 0; /*0x14297472e*/\n  v11 = v163; /*0x142974735*/\n  *(_BYTE *)(v10 + 705) = *(_BYTE *)(v163 + 3185); /*0x142974743*/\n  v12 = *(_OWORD *)(v11 + 3208); /*0x142974750*/\n  v13 = *(_OWORD *)(v11 + 3224); /*0x142974757*/\n  v14 = *(_OWORD *)(v11 + 3240); /*0x14297475e*/\n  *(_OWORD *)(v10 + 712) = *(_OWORD *)(v11 + 3192); /*0x142974765*/\n  *(_OWORD *)(v10 + 728) = v12; /*0x14297476c*/\n  *(_OWORD *)(v10 + 744) = v13; /*0x142974773*/\n  *(_OWORD *)(v10 + 760) = v14; /*0x14297477a*/\n  *(_OWORD *)(v10 + 776) = 0; /*0x14297478b*/\n  *(_OWORD *)(v10 + 792) = 0; /*0x142974792*/\n  *(_OWORD *)(v10 + 808) = 0; /*0x142974799*/\n  sub_14007BD50(v10 + 824); /*0x1429747a0*/\n  v15 = *(_DWORD *)(v163 + 3176); /*0x1429747ad*/\n  v16 = 0; /*0x1429747b3*/\n  if ( v15 > 0 ) /*0x1429747b7*/\n    v16 = (unsigned int)v15; /*0x1429747b7*/\n  *(_QWORD *)(v161 + 832) = v16; /*0x1429747c1*/\n  sub_140078C70(&v129); /*0x1429747cc*/\n  v17 = v163; /*0x1429747d2*/\n  if ( *(_BYTE *)(v163 + 3184) == 1 ) /*0x1429747e1*/\n    v136 |= 2u; /*0x1429747e3*/\n  v132 = 1; /*0x1429747ea*/\n  v133 = 1; /*0x1429747f1*/\n  if ( *(_WORD *)(v163 + 3180) )\n  {\n    v134 = *(unsigned __int16 *)(v163 + 3180); /*0x142974804*/\n    v135 = *(_WORD *)(v163 + 3182) == 0 ? -1u : *(_WORD *)(v163 + 3182);\n  }\n  v18 = v137; /*0x142974825*/\n  v19 = v138; /*0x14297482c*/\n  if ( v137 != v138 ) /*0x142974836*/\n  {\n    do /*0x142974847*/\n    {\n      v20 = (volatile signed __int32 *)v18[1]; /*0x142974849*/\n      if ( v20 ) /*0x142974850*/\n      {\n        if ( !_InterlockedDecrement(v20 + 2) ) /*0x142974852*/\n        {\n          (**(void (__fastcall ***)(volatile signed __int32 *))v20)(v20); /*0x142974861*/\n          if ( !_InterlockedDecrement(v20 + 3) ) /*0x142974867*/\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v20 + 8LL))(v20); /*0x142974877*/\n        }\n      }\n      v18 += 2; /*0x142974840*/\n    }\n    while ( v18 != v19 ); /*0x142974847*/\n    v138 = v137; /*0x142974886*/\n  }\n  v21 = *(_DWORD *)(v17 + 3080); /*0x14297488d*/\n  if ( v21 > 0 ) /*0x142974896*/\n  {\n    v22 = v163 + 1544; /*0x1429748a3*/\n    v23 = 0; /*0x1429748b1*/\n    while ( 1 ) /*0x1429748f2*/\n    {\n      if ( *(_WORD *)(v22 + 96 * v23 + 42) < *(_WORD *)(v22 + 96 * v23 + 40) ) /*0x142974906*/\n        goto LABEL_24; /*0x142974906*/\n      v25 = v22 + 96 * v23; /*0x142974908*/\n      v155 = &off_1502747D8; /*0x14297490b*/\n      memset(v156, 0, 20); /*0x142974912*/\n      sub_140A9CD10((void *)v25, &v143, \"0.0.0.0\"); /*0x14297492b*/\n      v26 = &v143; /*0x142974939*/\n      if ( v143.m256i_i64[3] >= 0x10uLL ) /*0x14297493c*/\n        v26 = (__m256i *)v143.m256i_i64[0]; /*0x14297493e*/\n      *(_QWORD *)&v148 = v26; /*0x14297494c*/\n      *((_QWORD *)&v148 + 1) = v143.m256i_i64[2]; /*0x142974953*/\n      if ( !(unsigned __int8)sub_140073D00(&v148, &v155) ) /*0x142974968*/\n        break; /*0x142974968*/\n      v27 = sub_140073220(&v155); /*0x142974983*/\n      if ( v143.m256i_i64[3] >= 0x10uLL ) /*0x142974990*/\n      {\n        v28 = v143.m256i_i64[0]; /*0x142974992*/\n        if ( (unsigned __int64)(v143.m256i_i64[3] + 1) >= 0x1000 ) /*0x1429749a4*/\n        {\n          if ( (unsigned __int64)(v143.m256i_i64[0] - 8 - *(_QWORD *)(v143.m256i_i64[0] - 8)) >= 0x20 ) /*0x1429749b5*/\n            goto LABEL_222; /*0x1429749b5*/\n          v28 = *(_QWORD *)(v143.m256i_i64[0] - 8); /*0x1429749c2*/\n        }\n        sub_1500BAE10(v28); /*0x1429749c5*/\n      }\n      if ( !v27 ) /*0x1429749cd*/\n      {\n        v152[0] = &off_1502747D8; /*0x1429749d3*/\n        memset(&v152[1], 0, 20); /*0x1429749e1*/\n        sub_140A9CD10((void *)(v25 + 48), &v143, \"0.0.0.0\"); /*0x1429749f9*/\n        v29 = &v143; /*0x142974a07*/\n        if ( v143.m256i_i64[3] >= 0x10uLL ) /*0x142974a0a*/\n          v29 = (__m256i *)v143.m256i_i64[0]; /*0x142974a0c*/\n        v140[0] = v29; /*0x142974a1a*/\n        v140[1] = v143.m256i_i64[2]; /*0x142974a21*/\n        if ( !(unsigned __int8)sub_140073D00(v140, v152) ) /*0x142974a3e*/\n          break; /*0x142974a3e*/\n        v30 = sub_140073220(v152); /*0x142974a51*/\n        if ( v143.m256i_i64[3] >= 0x10uLL ) /*0x142974a5e*/\n        {\n          v31 = v143.m256i_i64[0]; /*0x142974a60*/\n          if ( (unsigned __int64)(v143.m256i_i64[3] + 1) >= 0x1000 ) /*0x142974a72*/\n          {\n            if ( (unsigned __int64)(v143.m256i_i64[0] - 8 - *(_QWORD *)(v143.m256i_i64[0] - 8)) >= 0x20 ) /*0x142974a83*/\n              goto LABEL_222; /*0x142974a83*/\n            v31 = *(_QWORD *)(v143.m256i_i64[0] - 8); /*0x142974a90*/\n          }\n          sub_1500BAE10(v31); /*0x142974a93*/\n        }\n        if ( !v30 ) /*0x142974a9b*/\n        {\n          v32 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142974abb*/\n                            off_1538E3BF8[0],\n                            104);\n          if ( !v32 ) /*0x142974ac1*/\n            sub_141320A60(104); /*0x142974c50*/\n          v32[1] = 0x100000001LL; /*0x142974ad1*/\n          *v32 = off_1503B3C60; /*0x142974adc*/\n          v33 = v32; /*0x142974adf*/\n          v34 = *(_DWORD *)(v25 + 88); /*0x142974ae2*/\n          v143.m256i_i64[0] = (__int64)&off_1502747D8; /*0x142974ae5*/\n          v143.m256i_i32[2] = v152[1]; /*0x142974af2*/\n          *(_OWORD *)((char *)&v143.m256i_u64[1] + 4) = *(_OWORD *)((char *)&v152[1] + 4); /*0x142974b0a*/\n          v35 = *(_WORD *)(v25 + 42); /*0x142974b0d*/\n          v36 = *(_DWORD *)(v25 + 40); /*0x142974b11*/\n          v37 = *(_DWORD *)v156; /*0x142974b14*/\n          v33[2] = off_1503B3688; /*0x142974b21*/\n          v33[3] = &off_1502747D8; /*0x142974b25*/\n          *((_DWORD *)v33 + 8) = v37; /*0x142974b29*/\n          *(_OWORD *)((char *)v33 + 36) = *(_OWORD *)&v156[4]; /*0x142974b32*/\n          v38 = ((_WORD)v36 == 0) + (_WORD)v36; /*0x142974b3b*/\n          *((_WORD *)v33 + 28) = v38; /*0x142974b3e*/\n          if ( v38 <= v35 ) /*0x142974b46*/\n            v38 = v35; /*0x142974b46*/\n          *((_WORD *)v33 + 29) = v38; /*0x142974b49*/\n          v164 = (__int64)v33; /*0x142974b4e*/\n          sub_140073810(&v143, v33 + 8); /*0x142974b5c*/\n          v39 = v164; /*0x142974b62*/\n          v40 = v164 + 16; /*0x142974b6c*/\n          *(_DWORD *)(v164 + 96) = v34; /*0x142974b70*/\n          v143.m256i_i64[0] = v40; /*0x142974b73*/\n          v143.m256i_i64[1] = v39; /*0x142974b7a*/\n          v41 = v138; /*0x142974b81*/\n          if ( v138 == v139 ) /*0x142974b8f*/\n          {\n            sub_1416E6F00(&v137, v138, &v143); /*0x142974bfd*/\n            v42 = (volatile signed __int32 *)v143.m256i_i64[1]; /*0x142974c03*/\n            if ( v143.m256i_i64[1] ) /*0x142974c0d*/\n            {\n              if ( !_InterlockedDecrement((volatile signed __int32 *)(v143.m256i_i64[1] + 8)) ) /*0x142974c13*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v42)(v42); /*0x142974c26*/\n                if ( !_InterlockedDecrement(v42 + 3) ) /*0x142974c2c*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v42 + 8LL))(v42); /*0x142974c40*/\n              }\n            }\n          }\n          else\n          {\n            *v138 = v40; /*0x142974b91*/\n            v41[1] = v39; /*0x142974b94*/\n            v138 += 2; /*0x142974b98*/\n          }\n        }\n      }\nLABEL_23:\n      v21 = *(_DWORD *)(v163 + 3080); /*0x1429748d6*/\nLABEL_24:\n      if ( ++v23 >= v21 ) /*0x1429748ec*/\n        goto LABEL_58; /*0x1429748ec*/\n    }\n    if ( v143.m256i_i64[3] >= 0x10uLL ) /*0x142974bbb*/\n    {\n      v24 = v143.m256i_i64[0]; /*0x142974bc1*/\n      if ( (unsigned __int64)(v143.m256i_i64[3] + 1) >= 0x1000 ) /*0x142974bd3*/\n      {\n        if ( (unsigned __int64)(v143.m256i_i64[0] - 8 - *(_QWORD *)(v143.m256i_i64[0] - 8)) >= 0x20 ) /*0x142974be8*/\n          goto LABEL_222; /*0x142974be8*/\n        v24 = *(_QWORD *)(v143.m256i_i64[0] - 8); /*0x1429748ce*/\n      }\n      sub_1500BAE10(v24); /*0x1429748d1*/\n    }\n    goto LABEL_23; /*0x1429748d1*/\n  }\nLABEL_58:\n  v43 = v163; /*0x142974c5b*/\n  if ( *(_BYTE *)(v163 + 3120) == 1 && *(_WORD *)(v163 + 3180) ) /*0x142974c6f*/\n  {\n    v44 = v163 + 3088; /*0x142974c7d*/\n    v155 = &off_1502747D8; /*0x142974c8b*/\n    memset(v156, 0, 20); /*0x142974c95*/\n    v45 = *(_QWORD *)(v163 + 3104); /*0x142974ca6*/\n    v46 = v163 + 3088; /*0x142974cb5*/\n    if ( *(_QWORD *)(v163 + 3112) >= 0x10u ) /*0x142974cb8*/\n      v46 = *(_QWORD *)(v163 + 3088); /*0x142974cba*/\n    v141[0] = v46; /*0x142974cc1*/\n    v141[1] = v45; /*0x142974cc8*/\n    if ( (unsigned __int8)sub_140073D00(v141, &v155) && !(unsigned __int8)sub_140073220(&v155) ) /*0x142974cf6*/\n    {\n      sub_140073810(&v155, &v143); /*0x1429754f4*/\n      if ( (unsigned __int8)sub_140073DB0(&v143) ) /*0x142975501*/\n      {\n        v43 = v163; /*0x14297550f*/\n      }\n      else\n      {\n        sub_140073810(&v155, v152); /*0x142975bf7*/\n        v119 = sub_140073E40(v152); /*0x142975c04*/\n        v43 = v163; /*0x142975c0c*/\n        if ( !v119 ) /*0x142975c13*/\n        {\n          v120 = v135; /*0x142975c19*/\n          sub_140074400(v152, 2); /*0x142975c2c*/\n          v121 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142975c4c*/\n                   off_1538E3BF8[0],\n                   104);\n          if ( !v121 ) /*0x142975c52*/\n            sub_141320A60(104); /*0x142975e19*/\n          *(_QWORD *)(v121 + 8) = 0x100000001LL; /*0x142975c62*/\n          *(_QWORD *)v121 = off_1503B3C60; /*0x142975c6d*/\n          v143.m256i_i64[0] = (__int64)&off_1502747D8; /*0x142975c70*/\n          v143.m256i_i32[2] = *(_DWORD *)v156; /*0x142975c7d*/\n          *(_OWORD *)((char *)&v143.m256i_u64[1] + 4) = *(_OWORD *)&v156[4]; /*0x142975c8a*/\n          v43 = v163; /*0x142975c91*/\n          v122 = *(_DWORD *)(v163 + 3180); /*0x142975c98*/\n          v123 = v152[1]; /*0x142975c9e*/\n          *(_QWORD *)(v121 + 16) = off_1503B3688; /*0x142975cab*/\n          *(_QWORD *)(v121 + 24) = &off_1502747D8; /*0x142975caf*/\n          *(_DWORD *)(v121 + 32) = v123; /*0x142975cb3*/\n          *(_OWORD *)(v121 + 36) = *(_OWORD *)((char *)&v152[1] + 4); /*0x142975cbe*/\n          v124 = ((_WORD)v122 == 0) + (_WORD)v122; /*0x142975cc7*/\n          *(_WORD *)(v121 + 56) = v124; /*0x142975cca*/\n          if ( v124 <= v120 ) /*0x142975cd2*/\n            v124 = v120; /*0x142975cd2*/\n          *(_WORD *)(v121 + 58) = v124; /*0x142975cd5*/\n          v164 = v121; /*0x142975ce5*/\n          sub_140073810(&v143, v121 + 64); /*0x142975cec*/\n          v125 = v164; /*0x142975cf2*/\n          v126 = v164 + 16; /*0x142975cfc*/\n          *(_DWORD *)(v164 + 96) = 0; /*0x142975d00*/\n          v143.m256i_i64[0] = v126; /*0x142975d07*/\n          v143.m256i_i64[1] = v125; /*0x142975d0e*/\n          v127 = v138; /*0x142975d15*/\n          if ( v138 == v139 ) /*0x142975d23*/\n          {\n            sub_1416E6F00(&v137, v138, &v143); /*0x142975d47*/\n            v128 = (volatile signed __int32 *)v143.m256i_i64[1]; /*0x142975d4d*/\n            if ( v143.m256i_i64[1] ) /*0x142975d57*/\n            {\n              if ( !_InterlockedDecrement((volatile signed __int32 *)(v143.m256i_i64[1] + 8)) ) /*0x142975d5d*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v128)(v128); /*0x142975d70*/\n                if ( !_InterlockedDecrement(v128 + 3) ) /*0x142975d76*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v128 + 8LL))(v128); /*0x142975d8a*/\n              }\n            }\n          }\n          else\n          {\n            *v138 = v126; /*0x142975d25*/\n            v127[1] = v125; /*0x142975d28*/\n            v138 += 2; /*0x142975d2c*/\n          }\n        }\n      }\n    }\n    else\n    {\n      v43 = v163; /*0x142974cfc*/\n      v47 = *(_QWORD *)(v163 + 3104); /*0x142974d03*/\n      if ( *(_QWORD *)(v163 + 3112) >= 0x10u ) /*0x142974d12*/\n        v44 = *(_QWORD *)(v163 + 3088); /*0x142974d14*/\n      *(_QWORD *)&v153 = v44; /*0x142974d1b*/\n      *((_QWORD *)&v153 + 1) = v47; /*0x142974d22*/\n      v143.m256i_i64[0] = 13; /*0x142974d29*/\n      v143.m256i_i64[1] = (__int64)&v153; /*0x142974d3b*/\n      v152[0] = \"Invalid default public UDP address '{}'.\"; /*0x142974d49*/\n      v152[1] = 40; /*0x142974d50*/\n      *(_QWORD *)&v149 = \"NetherNet::SimpleNetworkInterfaceImpl::InitializeConfiguration\"; /*0x142974d62*/\n      *((_QWORD *)&v149 + 1) = 62; /*0x142974d69*/\n      sub_140D044C0(0, 1, 0, 12, 8, &v149, 495, v152, &v143); /*0x142974db8*/\n    }\n  }\n  v48 = v129; /*0x142974dbd*/\n  v49 = v130; /*0x142974dc1*/\n  if ( v129 != v130 ) /*0x142974dc8*/\n  {\n    do /*0x142974de2*/\n    {\n      sub_140078AD0(v48); /*0x142974dd3*/\n      v48 += 26; /*0x142974dd8*/\n    }\n    while ( v48 != v49 ); /*0x142974de2*/\n    v130 = v129; /*0x142974de8*/\n  }\n  if ( *(int *)(v43 + 1536) > 0 ) /*0x142974df3*/\n  {\n    v50 = 0; /*0x142974df9*/\n    while ( 1 ) /*0x142974e5d*/\n    {\n      sub_1400784D0(&v143); /*0x142974e5d*/\n      v53 = (__m256i *)(v163 + 96 * v50); /*0x142974e6b*/\n      if ( &v143 != v53 ) /*0x142974e75*/\n      {\n        v54 = (const void *)(v163 + 96 * v50); /*0x142974e7c*/\n        if ( v53->m256i_i64[3] >= 0x10uLL ) /*0x142974e7f*/\n          v54 = (const void *)v53->m256i_i64[0]; /*0x142974e81*/\n        v55 = v53->m256i_u64[2]; /*0x142974e84*/\n        if ( v55 <= v143.m256i_i64[3] ) /*0x142974e92*/\n        {\n          v56 = &v143; /*0x142974eb0*/\n          if ( v143.m256i_i64[3] >= 0x10uLL ) /*0x142974eb7*/\n            v56 = (__m256i *)v143.m256i_i64[0]; /*0x142974eb9*/\n          v143.m256i_i64[2] = v53->m256i_i64[2]; /*0x142974ec0*/\n          memmove(v56, v54, v55); /*0x142974ed0*/\n          v56->m256i_i8[v55] = 0; /*0x142974ed5*/\n        }\n        else\n        {\n          sub_1408D3000(&v143, v53->m256i_i64[2], v52, v54); /*0x142974e9a*/\n        }\n      }\n      v57 = v53 + 1; /*0x142974ed9*/\n      if ( v144 != (_QWORD *)&v53[1] ) /*0x142974ee7*/\n      {\n        if ( v53[1].m256i_i64[3] >= 0x10uLL ) /*0x142974eee*/\n          v57 = (__m256i *)v53[1].m256i_i64[0]; /*0x142974ef0*/\n        v58 = v53[1].m256i_u64[2]; /*0x142974ef4*/\n        if ( v58 <= v145 ) /*0x142974f02*/\n        {\n          v59 = v144; /*0x142974f20*/\n          if ( v145 >= 0x10 ) /*0x142974f2b*/\n            v59 = (_QWORD *)v144[0]; /*0x142974f2d*/\n          v144[2] = v53[1].m256i_i64[2]; /*0x142974f34*/\n          memmove(v59, v57, v58); /*0x142974f44*/\n          *((_BYTE *)v59 + v58) = 0; /*0x142974f49*/\n        }\n        else\n        {\n          sub_1408D3000(v144, v53[1].m256i_i64[2], v52, v57); /*0x142974f0e*/\n        }\n      }\n      v60 = v53 + 2; /*0x142974f4d*/\n      if ( v146 != (_QWORD *)&v53[2] ) /*0x142974f5b*/\n      {\n        if ( v53[2].m256i_i64[3] >= 0x10uLL ) /*0x142974f62*/\n          v60 = (__m256i *)v53[2].m256i_i64[0]; /*0x142974f64*/\n        v61 = v53[2].m256i_u64[2]; /*0x142974f68*/\n        if ( v61 <= v147 ) /*0x142974f76*/\n        {\n          v62 = v146; /*0x142974f90*/\n          if ( v147 >= 0x10 ) /*0x142974f9b*/\n            v62 = (_QWORD *)v146[0]; /*0x142974f9d*/\n          v146[2] = v53[2].m256i_i64[2]; /*0x142974fa4*/\n          memmove(v62, v60, v61); /*0x142974fb4*/\n          *((_BYTE *)v62 + v61) = 0; /*0x142974fb9*/\n        }\n        else\n        {\n          sub_1408D3000(v146, v53[2].m256i_i64[2], v52, v60); /*0x142974f82*/\n        }\n      }\n      v63 = v130; /*0x142974fbd*/\n      if ( v130 != v131 ) /*0x142974fc5*/\n      {\n        sub_140078550(v130, &v143); /*0x142974fcd*/\n        v130 += 26; /*0x142974fd3*/\n        v64 = v163; /*0x142974fdb*/\n        goto LABEL_75; /*0x142974fe2*/\n      }\n      v65 = (char *)v130 - (char *)v129; /*0x142974ff3*/\n      v66 = 0x4EC4EC4EC4EC4EC5LL * (((char *)v130 - (char *)v129) >> 4); /*0x142975008*/\n      v67 = 0x13B13B13B13B13BLL - (v66 >> 1); /*0x142975023*/\n      v68 = v66 + (v66 >> 1); /*0x142975026*/\n      if ( v68 <= v66 + 1 ) /*0x14297502c*/\n        v68 = v66 + 1; /*0x14297502c*/\n      if ( v66 > v67 ) /*0x142975033*/\n        v68 = 0x13B13B13B13B13BLL; /*0x142975033*/\n      if ( v68 >= 0x13B13B13B13B13CLL ) /*0x142975044*/\n        sub_1408AA080(v67, 0x13B13B13B13B13BLL); /*0x142975e24*/\n      v69 = 208 * v68; /*0x14297504a*/\n      v158 = 208 * v68; /*0x142975054*/\n      v151 = v66 + 1; /*0x14297505b*/\n      if ( !v68 ) /*0x142975062*/\n        goto LABEL_115; /*0x142975062*/\n      if ( v68 < 0x14 ) /*0x142975068*/\n        break; /*0x142975068*/\n      if ( v68 == 0x13B13B13B13B13BLL ) /*0x142975077*/\n        sub_1408AA080(v67, v69); /*0x142975e44*/\n      v70 = v69 + 39; /*0x14297508f*/\n      v71 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)()))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0]); /*0x142975099*/\n      if ( !v71 ) /*0x14297509f*/\n        sub_141320A60(v70); /*0x1429752a9*/\n      v72 = v71; /*0x1429750a5*/\n      v73 = (v71 + 39) & 0xFFFFFFFFFFFFFFE0uLL; /*0x1429750ac*/\n      *(_QWORD *)(v73 - 8) = v72; /*0x1429750b0*/\n      v74 = v73; /*0x1429750b4*/\nLABEL_116:\n      v75 = v74 + v65; /*0x1429750e2*/\n      v155 = (__int64 (__fastcall **)())&v129; /*0x1429750f8*/\n      v162 = (__int64 (__fastcall **)())v74; /*0x1429750ff*/\n      *(_QWORD *)v156 = v74; /*0x142975106*/\n      *(_QWORD *)&v156[8] = v68; /*0x14297510d*/\n      v76 = v74 + v65 + 208; /*0x142975114*/\n      *(_QWORD *)&v156[16] = v76; /*0x142975117*/\n      v157 = v76; /*0x14297511e*/\n      sub_140078550(v74 + v65, &v143); /*0x14297512b*/\n      *(_QWORD *)&v156[16] = v75; /*0x142975131*/\n      v51 = v129; /*0x142975138*/\n      v77 = v130; /*0x14297513c*/\n      if ( v63 != v130 ) /*0x142975143*/\n      {\n        if ( v129 != v63 ) /*0x14297514c*/\n        {\n          v78 = 0; /*0x14297514e*/\n          do /*0x142975186*/\n          {\n            v164 = v78; /*0x142975150*/\n            sub_140078550((char *)v162 + v78, (char *)v51 + v78); /*0x142975165*/\n            v78 = v164 + 208; /*0x14297517c*/\n          }\n          while ( (__int64 (__fastcall **)())((char *)v51 + v164 + 208) != v63 ); /*0x142975186*/\n          v77 = v130; /*0x142975188*/\n        }\n        *(_QWORD *)&v156[16] = v162; /*0x142975193*/\n        if ( v63 != v77 ) /*0x14297519d*/\n        {\n          v79 = 0; /*0x1429751a3*/\n          v160 = v76; /*0x1429751a5*/\n          do /*0x1429751ea*/\n          {\n            v164 = v79; /*0x1429751b4*/\n            sub_140078550(v76 + v79, (char *)v63 + v79); /*0x1429751bf*/\n            v76 = v160; /*0x1429751e0*/\n            v79 = v164 + 208; /*0x1429751e7*/\n          }\n          while ( (__int64 (__fastcall **)())((char *)v63 + v164 + 208) != v77 ); /*0x1429751ea*/\n        }\n        goto LABEL_128; /*0x1429751ea*/\n      }\n      if ( v129 != v63 ) /*0x1429751f1*/\n      {\n        v80 = 0; /*0x1429751f3*/\n        do /*0x142975236*/\n        {\n          v164 = v80; /*0x142975200*/\n          sub_140078550((char *)v162 + v80, (char *)v51 + v80); /*0x142975215*/\n          v80 = v164 + 208; /*0x14297522c*/\n        }\n        while ( (__int64 (__fastcall **)())((char *)v51 + v164 + 208) != v63 ); /*0x142975236*/\nLABEL_128:\n        v51 = v129; /*0x142975238*/\n      }\n      *(_QWORD *)v156 = 0; /*0x14297523c*/\n      v64 = v163; /*0x14297524a*/\n      if ( v51 ) /*0x142975251*/\n      {\n        v81 = v130; /*0x142975257*/\n        if ( v51 != v130 ) /*0x14297525e*/\n        {\n          do /*0x142975272*/\n          {\n            sub_140078AD0(v51); /*0x142975263*/\n            v51 += 26; /*0x142975268*/\n          }\n          while ( v51 != v81 ); /*0x142975272*/\n          v51 = v129; /*0x142975274*/\n        }\n        if ( (unsigned __int64)((char *)v131 - (char *)v51) >= 0x1000 ) /*0x142975286*/\n        {\n          if ( (unsigned __int64)((char *)(v51 - 1) - (char *)*(v51 - 1)) >= 0x20 ) /*0x14297529b*/\n            goto LABEL_222; /*0x14297529b*/\n          v51 = (__int64 (__fastcall **)())*(v51 - 1); /*0x142974e09*/\n        }\n        sub_1500BAE10(v51); /*0x142974e0f*/\n      }\n      v129 = v162; /*0x142974e1b*/\n      v130 = &v162[26 * v151]; /*0x142974e2d*/\n      v131 = (__int64 (__fastcall **)())((char *)v162 + v158); /*0x142974e3b*/\nLABEL_75:\n      sub_140078AD0(&v143); /*0x142974e3f*/\n      if ( ++v50 >= *(int *)(v64 + 1536) ) /*0x142974e54*/\n        goto LABEL_136; /*0x142974e54*/\n    }\n    v74 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)()))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0]); /*0x1429750c7*/\n    if ( v74 ) /*0x1429750d1*/\n      goto LABEL_116; /*0x1429750d1*/\n    sub_141320A60(v158); /*0x1429750da*/\nLABEL_115:\n    v74 = 0; /*0x1429750e0*/\n    goto LABEL_116; /*0x1429750e0*/\n  }\nLABEL_136:\n  sub_142976650(v142, &v129); /*0x1429752b4*/\n  if ( *(_BYTE *)(v163 + 3168) == 1 ) /*0x1429752d3*/\n  {\n    v82 = qword_1539AF3E0; /*0x1429752d9*/\n    if ( !qword_1539AF3E0 ) /*0x1429752e3*/\n    {\n      v83 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142975303*/\n              off_1538E3BF8[0],\n              112);\n      if ( !v83 ) /*0x142975309*/\n        sub_141320A60(112); /*0x142975dea*/\n      v143.m256i_i64[0] = (__int64)\"Main Thread\"; /*0x142975316*/\n      v143.m256i_i64[1] = 11; /*0x14297531d*/\n      LOWORD(v84) = 60; /*0x142975332*/\n      v164 = v83; /*0x142975337*/\n      sub_141108090(v83, &v143, v84); /*0x14297533e*/\n      v85 = (void (__fastcall ***)(_QWORD, __int64))qword_1539AF3E0; /*0x142975344*/\n      v82 = v164; /*0x14297534b*/\n      qword_1539AF3E0 = v164; /*0x142975352*/\n      if ( v85 ) /*0x14297535c*/\n      {\n        (**v85)(v85, 1); /*0x142975369*/\n        v82 = qword_1539AF3E0; /*0x14297536f*/\n      }\n    }\n    if ( (_QWORD)xmmword_1539AF430 ) /*0x142975380*/\n    {\n      if ( *(_BYTE *)xmmword_1539AF430 ) /*0x142975386*/\n        goto LABEL_145; /*0x142975389*/\n    }\n    else\n    {\n      *(_DWORD *)qword_153958D20 = -559038242; /*0x1429754cb*/\n      if ( *(_BYTE *)xmmword_1539AF430 ) /*0x1429754d8*/\n      {\nLABEL_145:\n        v86 = qword_1539AF440; /*0x142975398*/\n        v89 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429753b9*/\n                          off_1538E3BF8[0],\n                          744);\n        if ( !v89 ) /*0x1429753bf*/\n          sub_141320A60(744); /*0x142975daa*/\n        v89[1] = 0x100000001LL; /*0x1429753cf*/\n        *v89 = off_150369420; /*0x1429753da*/\n        v143.m256i_i64[0] = (__int64)off_1503B3B80; /*0x1429753e4*/\n        v143.m256i_i64[1] = v161; /*0x1429753f2*/\n        v153 = 0; /*0x1429753fc*/\n        v154 = 0; /*0x142975403*/\n        v90 = v163; /*0x14297540a*/\n        v91 = *(_QWORD *)(v163 + 3144); /*0x142975411*/\n        if ( *(_QWORD *)(v163 + 3152) < 0x10u ) /*0x142975420*/\n          v92 = (__int128 *)(v163 + 3128); /*0x14297542b*/\n        else\n          v92 = *(__int128 **)(v163 + 3128); /*0x142975422*/\n        v164 = (__int64)v89; /*0x142975435*/\n        if ( v91 < 0 ) /*0x14297543c*/\n          unknown_libname_5(v88, v87); /*0x142975e4a*/\n        if ( (unsigned __int64)v91 > 0xF ) /*0x142975446*/\n        {\n          v93 = 22; /*0x142975475*/\n          if ( (v91 | 0xFuLL) >= 0x17 ) /*0x14297547a*/\n            v93 = v91 | 0xF; /*0x14297547a*/\n          v94 = (*off_1538E3BF8[0])[1]; /*0x142975488*/\n          if ( (v91 | 0xFuLL) < 0xFFF ) /*0x142975493*/\n          {\n            v97 = (_QWORD *)((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v94)( /*0x142975529*/\n                              off_1538E3BF8[0],\n                              v93 + 1);\n            if ( !v97 ) /*0x14297552f*/\n            {\n              sub_141320A60(v93 + 1); /*0x142975e06*/\n              v97 = nullptr; /*0x142975e0c*/\n            }\n          }\n          else\n          {\n            v95 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v94)(off_1538E3BF8[0], v93 + 40); /*0x1429754a7*/\n            if ( !v95 ) /*0x1429754ad*/\n              sub_141320A60(v93 + 40); /*0x142975df8*/\n            v96 = v95; /*0x1429754b3*/\n            v97 = (_QWORD *)((v95 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x1429754ba*/\n            *(v97 - 1) = v96; /*0x1429754be*/\n          }\n          *(_QWORD *)&v153 = v97; /*0x142975535*/\n          *(_QWORD *)&v154 = v91; /*0x14297553c*/\n          *((_QWORD *)&v154 + 1) = v93; /*0x142975543*/\n          memcpy(v97, v92, v91 + 1); /*0x142975556*/\n          v90 = v163; /*0x14297555b*/\n          v89 = (_QWORD *)v164; /*0x142975562*/\n        }\n        else\n        {\n          *(_QWORD *)&v154 = v91; /*0x142975448*/\n          *((_QWORD *)&v154 + 1) = 15; /*0x14297544f*/\n          v153 = *v92; /*0x14297545e*/\n        }\n        v98 = *(_WORD *)(v90 + 3160); /*0x142975569*/\n        v150 = v154; /*0x14297557e*/\n        v149 = v153; /*0x142975593*/\n        *(_QWORD *)&v154 = 0; /*0x14297559a*/\n        *((_QWORD *)&v154 + 1) = 15; /*0x1429755a5*/\n        LOBYTE(v153) = 0; /*0x1429755b0*/\n        v89[2] = &off_150270BF0; /*0x1429755be*/\n        v99 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429755dc*/\n                off_1538E3BF8[0],\n                24);\n        if ( !v99 ) /*0x1429755e2*/\n          sub_141320A60(24); /*0x142975dba*/\n        *(_QWORD *)(v99 + 8) = 0x100000001LL; /*0x1429755f2*/\n        *(_QWORD *)v99 = off_150270C00; /*0x1429755fd*/\n        *(_BYTE *)(v99 + 16) = 1; /*0x142975607*/\n        v100 = v164; /*0x14297560b*/\n        *(_QWORD *)(v164 + 24) = v99 + 16; /*0x142975612*/\n        *(_QWORD *)(v100 + 32) = v99; /*0x142975616*/\n        *(_QWORD *)(v100 + 16) = off_1503B4750; /*0x142975621*/\n        *(_OWORD *)(v100 + 40) = 0; /*0x142975628*/\n        v101 = *(_QWORD *)(v159 + 32); /*0x142975633*/\n        if ( v101 ) /*0x14297563a*/\n          _InterlockedIncrement((volatile signed __int32 *)(v101 + 8)); /*0x14297563c*/\n        v162 = (__int64 (__fastcall **)())(v100 + 16); /*0x142975644*/\n        v102 = v159; /*0x14297564b*/\n        *(_QWORD *)(v100 + 40) = *(_QWORD *)(v159 + 24); /*0x142975656*/\n        *(_QWORD *)(v100 + 48) = *(_QWORD *)(v102 + 32); /*0x14297565e*/\n        *(_QWORD *)(v100 + 56) = *(_QWORD *)(v102 + 40); /*0x142975666*/\n        *(_QWORD *)(v100 + 72) = sub_1429A57C0; /*0x142975671*/\n        *(_QWORD *)(v100 + 80) = sub_1429A57A0; /*0x14297567c*/\n        *(_QWORD *)(v100 + 88) = sub_1429A55E0; /*0x142975687*/\n        *(_QWORD *)(v100 + 64) = &off_1503B47A0; /*0x142975692*/\n        *(_OWORD *)(v100 + 96) = 0; /*0x142975696*/\n        v103 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429756b4*/\n                 off_1538E3BF8[0],\n                 40);\n        if ( !v103 ) /*0x1429756ba*/\n          sub_141320A60(40); /*0x142975dca*/\n        v104 = v164; /*0x1429756c0*/\n        v160 = v164 + 64; /*0x1429756cb*/\n        *(_QWORD *)v103 = v103; /*0x1429756d2*/\n        *(_QWORD *)(v103 + 8) = v103; /*0x1429756d5*/\n        *(_QWORD *)(v103 + 16) = v103; /*0x1429756d9*/\n        *(_WORD *)(v103 + 24) = 257; /*0x1429756dd*/\n        *(_QWORD *)(v104 + 96) = v103; /*0x1429756e3*/\n        *(_QWORD *)(v104 + 16) = &off_1503B36A0; /*0x1429756ee*/\n        *(_QWORD *)(v104 + 64) = &off_1503B36F8; /*0x1429756f9*/\n        *(_WORD *)(v104 + 112) = v98; /*0x1429756fd*/\n        v163 = v104 + 120; /*0x142975706*/\n        v105 = v149; /*0x14297570d*/\n        *(_OWORD *)(v104 + 136) = v150; /*0x14297571b*/\n        *(_OWORD *)(v104 + 120) = v105; /*0x142975723*/\n        *(_QWORD *)&v150 = 0; /*0x142975728*/\n        *((_QWORD *)&v150 + 1) = 15; /*0x142975733*/\n        LOBYTE(v149) = 0; /*0x14297573e*/\n        v158 = v104 + 152; /*0x14297574c*/\n        v151 = v104 + 160; /*0x14297575a*/\n        *(_OWORD *)(v104 + 168) = 0; /*0x14297576b*/\n        *(_OWORD *)(v104 + 152) = 0; /*0x142975773*/\n        v152[1] = 29285; /*0x14297577b*/\n        v152[2] = 10; /*0x142975786*/\n        v152[3] = 15; /*0x142975791*/\n        v152[0] = 0x7672655370747448LL; /*0x1429757a6*/\n        sub_141109CE0(v104 + 184, v86, v82, v152); /*0x1429757c6*/\n        v106 = *(_BYTE **)(v104 + 40); /*0x1429757d0*/\n        if ( !v106 ) /*0x1429757d6*/\n        {\n          *(_DWORD *)qword_1539D6490 = -559038242; /*0x1429757df*/\n          v106 = *(_BYTE **)(v104 + 40); /*0x1429757e5*/\n        }\n        v159 = v104 + 184; /*0x1429757e8*/\n        if ( !*v106 ) /*0x1429757ef*/\n          *(_DWORD *)qword_1539D6498 = -559038242; /*0x1429757fb*/\n        *(_QWORD *)&v107 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(v104 + 56) + 16LL))(*(_QWORD *)(v104 + 56)); /*0x142975813*/\n        Lock_shared_ptr_spin_lock(); /*0x142975816*/\n        v148 = 0; /*0x14297581e*/\n        v108 = *(_QWORD *)(v107 + 8); /*0x142975825*/\n        if ( v108 ) /*0x14297582c*/\n        {\n          _InterlockedIncrement((volatile signed __int32 *)(v108 + 8)); /*0x14297582e*/\n          *((_QWORD *)&v107 + 1) = *(_QWORD *)(v107 + 8); /*0x142975832*/\n        }\n        else\n        {\n          *((_QWORD *)&v107 + 1) = 0; /*0x142975838*/\n        }\n        *(_QWORD *)&v107 = *(_QWORD *)v107; /*0x14297583a*/\n        v148 = v107; /*0x14297583d*/\n        Unlock_shared_ptr_spin_lock(); /*0x14297584b*/\n        if ( (_QWORD)v107 ) /*0x142975853*/\n        {\n          v155 = v162; /*0x14297585c*/\n          *(_QWORD *)&v156[8] = sub_1429A61F0; /*0x14297586a*/\n          *(_QWORD *)&v156[16] = sub_1429AEC50; /*0x142975878*/\n          (*(void (__fastcall **)(_QWORD, __int64 (__fastcall ***)(), _QWORD *, _QWORD *))(*(_QWORD *)v107 + 8LL))( /*0x14297589e*/\n            v107,\n            &v155,\n            v140,\n            v141);\n        }\n        if ( *((_QWORD *)&v107 + 1) ) /*0x1429758a8*/\n        {\n          if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v107 + 1) + 8LL)) ) /*0x1429758aa*/\n          {\n            (***((void (__fastcall ****)(_QWORD))&v107 + 1))(*((_QWORD *)&v107 + 1)); /*0x1429758b9*/\n            if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v107 + 1) + 12LL)) ) /*0x1429758bf*/\n              (*(void (__fastcall **)(_QWORD))(**((_QWORD **)&v107 + 1) + 8LL))(*((_QWORD *)&v107 + 1)); /*0x1429758cf*/\n          }\n        }\n        v109 = v164; /*0x1429758e0*/\n        if ( *((_QWORD *)&v150 + 1) >= 0x10u ) /*0x1429758e7*/\n        {\n          v110 = v149; /*0x1429758e9*/\n          if ( (unsigned __int64)(*((_QWORD *)&v150 + 1) + 1LL) >= 0x1000 ) /*0x1429758fb*/\n          {\n            if ( (unsigned __int64)(v149 - 8 - *(_QWORD *)(v149 - 8)) >= 0x20 ) /*0x14297590c*/\n              goto LABEL_222; /*0x14297590c*/\n            v110 = *(_QWORD *)(v149 - 8); /*0x142975919*/\n          }\n          sub_1500BAE10(v110); /*0x14297591c*/\n        }\n        *(_QWORD *)(v109 + 16) = off_1503B3700; /*0x142975928*/\n        *(_QWORD *)(v109 + 64) = off_1503B3758; /*0x142975933*/\n        *(_QWORD *)(v109 + 520) = &off_1503B3760; /*0x14297593e*/\n        *(_OWORD *)(v109 + 528) = 0; /*0x142975948*/\n        v111 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142975969*/\n                 off_1538E3BF8[0],\n                 256);\n        if ( !v111 ) /*0x14297596f*/\n          sub_141320A60(256); /*0x142975dda*/\n        *(_QWORD *)v111 = v111; /*0x142975975*/\n        *(_QWORD *)(v111 + 8) = v111; /*0x142975978*/\n        *(_QWORD *)(v111 + 16) = v111; /*0x14297597c*/\n        *(_WORD *)(v111 + 24) = 257; /*0x142975980*/\n        v112 = v164; /*0x142975986*/\n        *(_QWORD *)(v164 + 528) = v111; /*0x14297598d*/\n        *(_QWORD *)(v112 + 552) = v112 + 552; /*0x14297599b*/\n        *(_QWORD *)(v112 + 560) = v112 + 552; /*0x1429759a2*/\n        *(_DWORD *)(v112 + 568) = 0; /*0x1429759a9*/\n        *(_QWORD *)(v112 + 544) = &off_1502867F0; /*0x1429759ba*/\n        *(_DWORD *)(v112 + 576) = 0; /*0x1429759c8*/\n        *(_OWORD *)(v112 + 584) = 0; /*0x1429759d5*/\n        *(_OWORD *)(v112 + 600) = 0; /*0x1429759dc*/\n        *(_OWORD *)(v112 + 616) = 0; /*0x1429759e3*/\n        *(_OWORD *)(v112 + 632) = 0; /*0x1429759ea*/\n        *(_QWORD *)(v112 + 648) = 0; /*0x1429759f1*/\n        Mtx_init_in_situ((_Mtx_t)(v112 + 576), 2); /*0x142975a01*/\n        *(_QWORD *)(v112 + 656) = 0; /*0x142975a06*/\n        *(_QWORD *)(v112 + 544) = off_15026EF60; /*0x142975a18*/\n        *(_QWORD *)(v112 + 664) = &off_150272268; /*0x142975a26*/\n        *(_OWORD *)(v112 + 672) = 0; /*0x142975a34*/\n        v160 = v112 + 672; /*0x142975a45*/\n        if ( v143.m256i_i64[0] ) /*0x142975a4c*/\n        {\n          (*(void (__fastcall **)(__m256i *))v143.m256i_i64[0])(&v143); /*0x142975a58*/\n          v113 = v143.m256i_i64[0]; /*0x142975a5e*/\n        }\n        else\n        {\n          v113 = 0; /*0x142975a67*/\n        }\n        v163 = v112 + 528; /*0x142975a70*/\n        v158 = v112 + 544; /*0x142975a7e*/\n        v143.m256i_i64[0] = 0; /*0x142975a85*/\n        *(_QWORD *)(v112 + 672) = v113; /*0x142975a90*/\n        sub_14007BD50(v112 + 736); /*0x142975a9e*/\n        v114 = (volatile signed __int32 *)v164; /*0x142975aaf*/\n        if ( *((_QWORD *)&v154 + 1) < 0x10u ) /*0x142975ab6*/\n          goto LABEL_200; /*0x142975ab6*/\n        v115 = v153; /*0x142975ab8*/\n        if ( (unsigned __int64)(*((_QWORD *)&v154 + 1) + 1LL) < 0x1000 ) /*0x142975aca*/\n        {\nLABEL_199:\n          sub_1500BAE10(v115); /*0x142975aeb*/\nLABEL_200:\n          v116 = v161 + 48; /*0x142975af0*/\n          if ( v143.m256i_i64[0] ) /*0x142975b0c*/\n            (*(void (__fastcall **)(__m256i *))(v143.m256i_i64[0] + 8))(&v143); /*0x142975b19*/\n          *(_OWORD *)v143.m256i_i8 = 0; /*0x142975b22*/\n          _InterlockedIncrement(v114 + 2); /*0x142975b29*/\n          v143.m256i_i64[0] = (__int64)(v114 + 130); /*0x142975b2d*/\n          v143.m256i_i64[1] = (__int64)v114; /*0x142975b34*/\n          (*(void (__fastcall **)(__int64, __m256i *))(*(_QWORD *)v116 + 64LL))(v116, &v143); /*0x142975b4c*/\n          v117 = (volatile signed __int32 *)v143.m256i_i64[1]; /*0x142975b57*/\n          if ( v143.m256i_i64[1] ) /*0x142975b61*/\n          {\n            if ( !_InterlockedDecrement((volatile signed __int32 *)(v143.m256i_i64[1] + 8)) ) /*0x142975b63*/\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v117)(v117); /*0x142975b72*/\n              if ( !_InterlockedDecrement(v117 + 3) ) /*0x142975b78*/\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v117 + 8LL))(v117); /*0x142975b88*/\n            }\n          }\n          if ( !_InterlockedDecrement(v114 + 2) ) /*0x142975b8e*/\n          {\n            (**(void (__fastcall ***)(volatile signed __int32 *))v114)(v114); /*0x142975ba3*/\n            if ( !_InterlockedDecrement(v114 + 3) ) /*0x142975ba9*/\n              (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v114 + 8LL))(v114); /*0x142975bb8*/\n          }\n          goto LABEL_209; /*0x142975bb8*/\n        }\n        if ( (unsigned __int64)(v153 - 8 - *(_QWORD *)(v153 - 8)) < 0x20 ) /*0x142975adb*/\n        {\n          v115 = *(_QWORD *)(v153 - 8); /*0x142975ae8*/\n          goto LABEL_199; /*0x142975ae8*/\n        }\nLABEL_222:\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142975e2a*/\n      }\n    }\n    *(_DWORD *)qword_153958D28 = -559038242; /*0x142975392*/\n    goto LABEL_145; /*0x142975392*/\n  }\nLABEL_209:\n  sub_140079470(&v129); /*0x142975bbe*/\n  return v161; /*0x142975bce*/\n}",
  "refs": [
    {
      "addr": "0x150270bf0",
      "name": "off_150270BF0"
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
      "addr": "0x150270c00",
      "name": "off_150270C00"
    },
    {
      "addr": "0x1503b4750",
      "name": "off_1503B4750"
    },
    {
      "addr": "0x1503b2ff0",
      "name": "off_1503B2FF0"
    },
    {
      "addr": "0x1503b3040",
      "name": "off_1503B3040"
    },
    {
      "addr": "0x1503b30f0",
      "name": "off_1503B30F0"
    },
    {
      "addr": "0x1503b3100",
      "name": "off_1503B3100"
    },
    {
      "addr": "0x1500ca900",
      "name": "_Mtx_init_in_situ"
    },
    {
      "addr": "0x140078c70",
      "name": "sub_140078C70"
    },
    {
      "addr": "0x14007bd50",
      "name": "sub_14007BD50"
    },
    {
      "addr": "0x1502747d8",
      "name": "off_1502747D8"
    },
    {
      "addr": "0x140a9cd10",
      "name": "sub_140A9CD10"
    },
    {
      "addr": "0x150b42796",
      "name": "a0000_4",
      "string": "0.0.0.0"
    },
    {
      "addr": "0x140073d00",
      "name": "sub_140073D00"
    },
    {
      "addr": "0x140073220",
      "name": "sub_140073220"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1503b3c60",
      "name": "off_1503B3C60"
    },
    {
      "addr": "0x1503b3688",
      "name": "off_1503B3688"
    },
    {
      "addr": "0x140073810",
      "name": "sub_140073810"
    },
    {
      "addr": "0x1416e6f00",
      "name": "sub_1416E6F00"
    },
    {
      "addr": "0x140073e40",
      "name": "sub_140073E40"
    },
    {
      "addr": "0x140074400",
      "name": "sub_140074400"
    },
    {
      "addr": "0x140073db0",
      "name": "sub_140073DB0"
    },
    {
      "addr": "0x150b8100b",
      "name": "aInvalidDefault",
      "string": "Invalid default public UDP address '{}'."
    },
    {
      "addr": "0x150877e9c",
      "name": "aNethernetSimpl",
      "string": "NetherNet::SimpleNetworkInterfaceImpl::InitializeConfiguration"
    },
    {
      "addr": "0x140d044c0",
      "name": "sub_140D044C0"
    },
    {
      "addr": "0x140078ad0",
      "name": "sub_140078AD0"
    },
    {
      "addr": "0x1400784d0",
      "name": "sub_1400784D0"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1408d3000",
      "name": "sub_1408D3000"
    },
    {
      "addr": "0x140078550",
      "name": "sub_140078550"
    },
    {
      "addr": "0x1408aa080",
      "name": "sub_1408AA080"
    },
    {
      "addr": "0x142976650",
      "name": "sub_142976650"
    },
    {
      "addr": "0x1539af3e0",
      "name": "qword_1539AF3E0"
    },
    {
      "addr": "0x1509091ca",
      "name": "aMainThread",
      "string": "Main Thread"
    },
    {
      "addr": "0x141108090",
      "name": "sub_141108090"
    },
    {
      "addr": "0x1539af430",
      "name": "xmmword_1539AF430"
    },
    {
      "addr": "0x153958d20",
      "name": "qword_153958D20"
    },
    {
      "addr": "0x1539af440",
      "name": "qword_1539AF440"
    },
    {
      "addr": "0x150369420",
      "name": "off_150369420"
    },
    {
      "addr": "0x1503b3b80",
      "name": "off_1503B3B80"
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
      "addr": "0x1429a57c0",
      "name": "sub_1429A57C0"
    },
    {
      "addr": "0x1429a57a0",
      "name": "sub_1429A57A0"
    },
    {
      "addr": "0x1429a55e0",
      "name": "sub_1429A55E0"
    },
    {
      "addr": "0x1503b47a0",
      "name": "off_1503B47A0"
    },
    {
      "addr": "0x1503b36a0",
      "name": "off_1503B36A0"
    },
    {
      "addr": "0x1503b36f8",
      "name": "off_1503B36F8"
    },
    {
      "addr": "0x141109ce0",
      "name": "sub_141109CE0"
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
      "addr": "0x1429a61f0",
      "name": "sub_1429A61F0"
    },
    {
      "addr": "0x1429aec50",
      "name": "sub_1429AEC50"
    },
    {
      "addr": "0x1503b3700",
      "name": "off_1503B3700"
    },
    {
      "addr": "0x1503b3758",
      "name": "off_1503B3758"
    },
    {
      "addr": "0x1503b3760",
      "name": "off_1503B3760"
    },
    {
      "addr": "0x1502867f0",
      "name": "off_1502867F0"
    },
    {
      "addr": "0x15026ef60",
      "name": "off_15026EF60"
    },
    {
      "addr": "0x150272268",
      "name": "off_150272268"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x153958d28",
      "name": "qword_153958D28"
    },
    {
      "addr": "0x140079470",
      "name": "sub_140079470"
    }
  ]
}
```
