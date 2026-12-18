# IDA capture: skin-json

Database: Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x140E07AC0",
  "code": "// Hidden C++ exception states: #wind=53\n__int64 __fastcall sub_140E07AC0(__int64 a1, _QWORD *a2)\n{\n  __int64 v4; // rax\n  __int64 v5; // r9\n  __int64 v6; // rax\n  __int64 v7; // rcx\n  __int64 v8; // rax\n  __int64 v9; // rax\n  __int64 v10; // r9\n  __int64 v11; // rax\n  __int64 v12; // rcx\n  __int64 v13; // rax\n  __int64 v14; // rax\n  __int64 v15; // r9\n  __int64 *v16; // rax\n  __int64 v17; // rdx\n  __int64 v18; // rdx\n  __int64 v19; // rax\n  _QWORD *v20; // rdi\n  __int64 v21; // rcx\n  __int64 v22; // r9\n  __int64 v23; // rax\n  __int64 v24; // rcx\n  __int64 v25; // rcx\n  _QWORD *v26; // rsi\n  __int64 v27; // r9\n  __int64 v28; // rax\n  __int64 v29; // r9\n  __int64 v30; // rcx\n  __int64 v31; // rcx\n  __int64 *v32; // rax\n  __int64 v33; // rdx\n  __int64 v34; // rdx\n  __int64 v35; // rax\n  __int64 v36; // rdx\n  __int64 v37; // rcx\n  __int64 v38; // rax\n  __int64 v39; // rdx\n  __int64 v40; // rax\n  unsigned int *v41; // rsi\n  unsigned int *i; // r12\n  __int64 v43; // rax\n  __int64 v44; // r9\n  __int64 v45; // rax\n  __int64 v46; // rcx\n  __int64 v47; // rax\n  __int64 v48; // rax\n  __int64 v49; // rax\n  __int64 v50; // rax\n  __int64 v51; // rax\n  __int64 v52; // rdi\n  __int64 v53; // rax\n  __int64 v54; // rcx\n  __int64 v55; // rax\n  __int64 v56; // rdx\n  __int64 v57; // rcx\n  __int64 v58; // rax\n  __int64 v59; // rdx\n  __int64 v60; // rax\n  __int64 v61; // r14\n  __int64 j; // rsi\n  __int64 v63; // rax\n  unsigned __int64 v64; // rcx\n  __int64 v65; // rax\n  __int64 v66; // rcx\n  __int64 v67; // rax\n  __int64 v68; // rax\n  __int64 v69; // rax\n  __int64 v70; // rax\n  __int64 v71; // rax\n  __int64 v72; // rax\n  __int64 v73; // rax\n  __int64 v74; // rdx\n  __int64 *v75; // r14\n  __int64 v76; // rax\n  __int64 v77; // rax\n  __int64 v78; // rdx\n  __int64 v79; // rax\n  __int64 k; // r12\n  __int64 v81; // rcx\n  __int64 v82; // rsi\n  __int64 v83; // rax\n  _QWORD *v84; // rbx\n  __int64 v85; // rdi\n  __int64 v86; // rax\n  __int64 v87; // rax\n  __int64 v88; // rax\n  __int64 v89; // rax\n  __int64 v90; // rax\n  __int64 v91; // rax\n  __int64 v92; // rax\n  _BYTE v94[16]; // [rsp+28h] [rbp-58h] BYREF\n  const char *v95; // [rsp+38h] [rbp-48h]\n  __int64 v96; // [rsp+40h] [rbp-40h]\n  __int64 *v97; // [rsp+48h] [rbp-38h]\n  _QWORD *v98; // [rsp+50h] [rbp-30h]\n  _QWORD v99[2]; // [rsp+58h] [rbp-28h] BYREF\n  __int64 v100; // [rsp+68h] [rbp-18h]\n  _QWORD v101[2]; // [rsp+70h] [rbp-10h] BYREF\n  __int64 v102; // [rsp+80h] [rbp+0h]\n  unsigned __int64 v103; // [rsp+88h] [rbp+8h]\n  int v104; // [rsp+90h] [rbp+10h]\n  int v105; // [rsp+A0h] [rbp+20h]\n  int v106; // [rsp+B0h] [rbp+30h]\n  int v107; // [rsp+C0h] [rbp+40h]\n  _QWORD v108[2]; // [rsp+D0h] [rbp+50h] BYREF\n  unsigned int v109; // [rsp+E0h] [rbp+60h]\n  unsigned __int64 v110; // [rsp+E8h] [rbp+68h]\n  __int64 v111; // [rsp+F0h] [rbp+70h]\n\n  v111 = -2; /*0x140e07adb*/\n  sub_140001560(v101, *a2); /*0x140e07af0*/\n  v4 = sub_140002820(a1, \"SkinId\"); /*0x140e07b00*/\n  sub_1400019B0(v4, v101); /*0x140e07b10*/\n  sub_1400010E0(v101); /*0x140e07b18*/\n  LOBYTE(v5) = 1; /*0x140e07b2c*/\n  sub_141DC6360(v101, *(_QWORD *)(a2[1] + 32LL), *(_QWORD *)(a2[1] + 40LL), v5); /*0x140e07b2f*/\n  sub_140001560(v108, v101); /*0x140e07b3c*/\n  v6 = sub_140002820(a1, \"SkinData\"); /*0x140e07b4c*/\n  sub_1400019B0(v6, v108); /*0x140e07b5c*/\n  sub_1400010E0(v108); /*0x140e07b64*/\n  if ( v103 >= 0x10 ) /*0x140e07b71*/\n  {\n    v7 = v101[0]; /*0x140e07b73*/\n    if ( v103 + 1 >= 0x1000 ) /*0x140e07b82*/\n    {\n      if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e07b93*/\n        goto LABEL_88; /*0x140e07b93*/\n      v7 = *(_QWORD *)(v101[0] - 8LL); /*0x140e07ba0*/\n    }\n    sub_1500BAE10(v7); /*0x140e07ba3*/\n  }\n  sub_1400014A0(v101, *(unsigned int *)(a2[1] + 4LL)); /*0x140e07bb3*/\n  v8 = sub_140002820(a1, \"SkinImageWidth\"); /*0x140e07bc3*/\n  sub_1400019B0(v8, v101); /*0x140e07bd3*/\n  sub_1400010E0(v101); /*0x140e07bdb*/\n  sub_1400014A0(v101, *(unsigned int *)(a2[1] + 8LL)); /*0x140e07beb*/\n  v9 = sub_140002820(a1, \"SkinImageHeight\"); /*0x140e07bfb*/\n  sub_1400019B0(v9, v101); /*0x140e07c07*/\n  sub_1400010E0(v101); /*0x140e07c0f*/\n  LOBYTE(v10) = 1; /*0x140e07c23*/\n  sub_141DC6360(v101, *(_QWORD *)(a2[3] + 32LL), *(_QWORD *)(a2[3] + 40LL), v10); /*0x140e07c26*/\n  sub_140001560(v108, v101); /*0x140e07c33*/\n  v11 = sub_140002820(a1, \"CapeData\"); /*0x140e07c43*/\n  sub_1400019B0(v11, v108); /*0x140e07c53*/\n  sub_1400010E0(v108); /*0x140e07c5b*/\n  if ( v103 >= 0x10 ) /*0x140e07c68*/\n  {\n    v12 = v101[0]; /*0x140e07c6a*/\n    if ( v103 + 1 >= 0x1000 ) /*0x140e07c79*/\n    {\n      if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e07c8a*/\n        goto LABEL_88; /*0x140e07c8a*/\n      v12 = *(_QWORD *)(v101[0] - 8LL); /*0x140e07c97*/\n    }\n    sub_1500BAE10(v12); /*0x140e07c9a*/\n  }\n  sub_1400014A0(v101, *(unsigned int *)(a2[3] + 4LL)); /*0x140e07caa*/\n  v13 = sub_140002820(a1, &dword_1508A03F4); /*0x140e07cba*/\n  sub_1400019B0(v13, v101); /*0x140e07cca*/\n  sub_1400010E0(v101); /*0x140e07cd2*/\n  sub_1400014A0(v101, *(unsigned int *)(a2[3] + 8LL)); /*0x140e07ce2*/\n  v14 = sub_140002820(a1, word_150814082); /*0x140e07cf2*/\n  sub_1400019B0(v14, v101); /*0x140e07cfe*/\n  sub_1400010E0(v101); /*0x140e07d06*/\n  v16 = (__int64 *)a2[4]; /*0x140e07d0b*/\n  v17 = *v16; /*0x140e07d0f*/\n  if ( *(_QWORD *)(*v16 + 88) < 0x10u ) /*0x140e07d1b*/\n    v18 = v17 + 64; /*0x140e07d23*/\n  else\n    v18 = *(_QWORD *)(v17 + 64); /*0x140e07d1d*/\n  LOBYTE(v15) = 1; /*0x140e07d2a*/\n  sub_141DC6360(v101, v18, *(unsigned int *)(*v16 + 80), v15); /*0x140e07d2d*/\n  sub_140001560(v108, v101); /*0x140e07d3a*/\n  v19 = sub_140002820(a1, &xmmword_1508A2D7F); /*0x140e07d4a*/\n  v20 = v108; /*0x140e07d50*/\n  sub_1400019B0(v19, v108); /*0x140e07d5a*/\n  sub_1400010E0(v108); /*0x140e07d62*/\n  if ( v103 >= 0x10 ) /*0x140e07d6f*/\n  {\n    v21 = v101[0]; /*0x140e07d71*/\n    if ( v103 + 1 >= 0x1000 ) /*0x140e07d80*/\n    {\n      if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e07d91*/\n        goto LABEL_88; /*0x140e07d91*/\n      v21 = *(_QWORD *)(v101[0] - 8LL); /*0x140e07d9e*/\n    }\n    sub_1500BAE10(v21); /*0x140e07da1*/\n  }\n  sub_1400036A0(*(_QWORD *)a2[4] + 248LL, v108); /*0x140e07db5*/\n  if ( v110 >= 0x10 ) /*0x140e07dc3*/\n    v20 = (_QWORD *)v108[0]; /*0x140e07dc5*/\n  LOBYTE(v22) = 1; /*0x140e07dd0*/\n  sub_141DC6360(v101, v20, v109, v22); /*0x140e07dd3*/\n  sub_140001560(v99, v101); /*0x140e07de1*/\n  v23 = sub_140002820(a1, &xmmword_15091D77E); /*0x140e07df1*/\n  sub_1400019B0(v23, v99); /*0x140e07e01*/\n  sub_1400010E0(v99); /*0x140e07e09*/\n  if ( v103 >= 0x10 ) /*0x140e07e16*/\n  {\n    v24 = v101[0]; /*0x140e07e18*/\n    if ( v103 + 1 >= 0x1000 ) /*0x140e07e27*/\n    {\n      if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e07e38*/\n        goto LABEL_88; /*0x140e07e38*/\n      v24 = *(_QWORD *)(v101[0] - 8LL); /*0x140e07e45*/\n    }\n    sub_1500BAE10(v24); /*0x140e07e48*/\n  }\n  v102 = 0; /*0x140e07e4d*/\n  v103 = 15; /*0x140e07e55*/\n  LOBYTE(v101[0]) = 0; /*0x140e07e5d*/\n  if ( v110 >= 0x10 ) /*0x140e07e69*/\n  {\n    v25 = v108[0]; /*0x140e07e6b*/\n    if ( v110 + 1 >= 0x1000 ) /*0x140e07e7a*/\n    {\n      if ( (unsigned __int64)(v108[0] - 8LL - *(_QWORD *)(v108[0] - 8LL)) >= 0x20 ) /*0x140e07e8b*/\n        goto LABEL_88; /*0x140e07e8b*/\n      v25 = *(_QWORD *)(v108[0] - 8LL); /*0x140e07e98*/\n    }\n    sub_1500BAE10(v25); /*0x140e07e9b*/\n  }\n  v26 = v108; /*0x140e07eac*/\n  sub_140FE6960(*(_QWORD *)a2[4] + 264LL, v108); /*0x140e07eb3*/\n  if ( v110 >= 0x10 ) /*0x140e07ec1*/\n    v26 = (_QWORD *)v108[0]; /*0x140e07ec3*/\n  LOBYTE(v27) = 1; /*0x140e07ece*/\n  sub_141DC6360(v101, v26, v109, v27); /*0x140e07ed1*/\n  sub_140001560(v99, v101); /*0x140e07edf*/\n  v28 = sub_140002820(a1, &xmmword_15087CA41); /*0x140e07eef*/\n  sub_1400019B0(v28, v99); /*0x140e07eff*/\n  sub_1400010E0(v99); /*0x140e07f07*/\n  if ( v103 >= 0x10 ) /*0x140e07f14*/\n  {\n    v30 = v101[0]; /*0x140e07f16*/\n    if ( v103 + 1 >= 0x1000 ) /*0x140e07f25*/\n    {\n      if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e07f36*/\n        goto LABEL_88; /*0x140e07f36*/\n      v30 = *(_QWORD *)(v101[0] - 8LL); /*0x140e07f43*/\n    }\n    sub_1500BAE10(v30); /*0x140e07f46*/\n  }\n  v102 = 0; /*0x140e07f4b*/\n  v103 = 15; /*0x140e07f53*/\n  LOBYTE(v101[0]) = 0; /*0x140e07f5b*/\n  if ( v110 >= 0x10 ) /*0x140e07f67*/\n  {\n    v31 = v108[0]; /*0x140e07f69*/\n    if ( v110 + 1 >= 0x1000 ) /*0x140e07f78*/\n    {\n      if ( (unsigned __int64)(v108[0] - 8LL - *(_QWORD *)(v108[0] - 8LL)) >= 0x20 ) /*0x140e07f89*/\n        goto LABEL_88; /*0x140e07f89*/\n      v31 = *(_QWORD *)(v108[0] - 8LL); /*0x140e07f96*/\n    }\n    sub_1500BAE10(v31); /*0x140e07f99*/\n  }\n  v32 = (__int64 *)a2[4]; /*0x140e07f9e*/\n  v33 = *v32; /*0x140e07fa2*/\n  if ( *(_QWORD *)(*v32 + 336) < 0x10u ) /*0x140e07fb4*/\n    v34 = v33 + 312; /*0x140e07fbf*/\n  else\n    v34 = *(_QWORD *)(v33 + 312); /*0x140e07fb6*/\n  LOBYTE(v29) = 1; /*0x140e07fcd*/\n  sub_141DC6360(v101, v34, *(unsigned int *)(*v32 + 328), v29); /*0x140e07fd0*/\n  sub_140001560(v108, v101); /*0x140e07fdd*/\n  v35 = sub_140002820(a1, &xmmword_15091E558); /*0x140e07fed*/\n  sub_1400019B0(v35, v108); /*0x140e07ffd*/\n  sub_1400010E0(v108); /*0x140e08005*/\n  if ( v103 >= 0x10 ) /*0x140e08012*/\n  {\n    v37 = v101[0]; /*0x140e08014*/\n    if ( v103 + 1 >= 0x1000 ) /*0x140e08023*/\n    {\n      if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e08034*/\n        goto LABEL_88; /*0x140e08034*/\n      v37 = *(_QWORD *)(v101[0] - 8LL); /*0x140e08041*/\n    }\n    sub_1500BAE10(v37); /*0x140e08044*/\n  }\n  LOBYTE(v36) = 6; /*0x140e0804d*/\n  sub_140001000(v101, v36); /*0x140e0804f*/\n  v100 = a1; /*0x140e0805c*/\n  v38 = sub_140002820(a1, &xmmword_15091F014); /*0x140e08063*/\n  sub_1400019B0(v38, v101); /*0x140e08073*/\n  sub_1400010E0(v101); /*0x140e0807b*/\n  v98 = a2; /*0x140e08080*/\n  v40 = *(_QWORD *)a2[4]; /*0x140e08088*/\n  v41 = *(unsigned int **)(v40 + 224); /*0x140e0808b*/\n  for ( i = *(unsigned int **)(v40 + 232); v41 != i; v41 += 16 ) /*0x140e080b2*/\n  {\n    LOBYTE(v39) = 7; /*0x140e080c3*/\n    sub_140001000(v108, v39); /*0x140e080c5*/\n    sub_1400014A0(v101, *v41); /*0x140e080cf*/\n    v43 = sub_140002820(v108, \"Type\"); /*0x140e080df*/\n    sub_1400019B0(v43, v101); /*0x140e080eb*/\n    sub_1400010E0(v101); /*0x140e080f3*/\n    LOBYTE(v44) = 1; /*0x140e08103*/\n    sub_141DC6360(v101, *((_QWORD *)v41 + 5), *((_QWORD *)v41 + 6), v44); /*0x140e08106*/\n    sub_140001560(v99, v101); /*0x140e08112*/\n    v45 = sub_140002820(v108, \"Image\"); /*0x140e08122*/\n    sub_1400019B0(v45, v99); /*0x140e0812e*/\n    sub_1400010E0(v99); /*0x140e08136*/\n    if ( v103 >= 0x10 ) /*0x140e08143*/\n    {\n      v46 = v101[0]; /*0x140e08145*/\n      if ( v103 + 1 >= 0x1000 ) /*0x140e08154*/\n      {\n        if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e08165*/\n          goto LABEL_88; /*0x140e08165*/\n        v46 = *(_QWORD *)(v101[0] - 8LL); /*0x140e08172*/\n      }\n      sub_1500BAE10(v46); /*0x140e08175*/\n    }\n    sub_1400014A0(v101, v41[3]); /*0x140e08180*/\n    v47 = sub_140002820(v108, \"ImageWidth\"); /*0x140e08190*/\n    sub_1400019B0(v47, v101); /*0x140e0819c*/\n    sub_1400010E0(v101); /*0x140e081a4*/\n    sub_1400014A0(v101, v41[4]); /*0x140e081af*/\n    v48 = sub_140002820(v108, \"ImageHeight\"); /*0x140e081bf*/\n    sub_1400019B0(v48, v101); /*0x140e081cb*/\n    sub_1400010E0(v101); /*0x140e081d3*/\n    sub_1400014E0(v101); /*0x140e081e4*/\n    v49 = sub_140002820(v108, \"Frames\"); /*0x140e081f4*/\n    sub_1400019B0(v49, v101); /*0x140e08200*/\n    sub_1400010E0(v101); /*0x140e08208*/\n    sub_1400014A0(v101, v41[1]); /*0x140e08213*/\n    v50 = sub_140002820(v108, \"AnimationExpression\"); /*0x140e0821f*/\n    sub_1400019B0(v50, v101); /*0x140e0822b*/\n    sub_1400010E0(v101); /*0x140e08233*/\n    v51 = sub_140002820(v100, &xmmword_15091F014); /*0x140e08240*/\n    sub_140002DE0(v51, v108); /*0x140e0824c*/\n    sub_1400010E0(v108); /*0x140e08255*/\n  }\n  sub_143556290(v101); /*0x140e08280*/\n  sub_140001560(v108, v101); /*0x140e0828d*/\n  v52 = v100; /*0x140e0829a*/\n  v53 = sub_140002820(v100, \"ArmSize\"); /*0x140e082a1*/\n  sub_1400019B0(v53, v108); /*0x140e082b1*/\n  sub_1400010E0(v108); /*0x140e082b9*/\n  if ( v103 >= 0x10 ) /*0x140e082c6*/\n  {\n    v54 = v101[0]; /*0x140e082c8*/\n    if ( v103 + 1 >= 0x1000 ) /*0x140e082d7*/\n    {\n      if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e082e8*/\n        goto LABEL_88; /*0x140e082e8*/\n      v54 = *(_QWORD *)(v101[0] - 8LL); /*0x140e082f5*/\n    }\n    sub_1500BAE10(v54); /*0x140e082f8*/\n  }\n  sub_140B9AE60(*(_QWORD *)v98[4] + 472LL, v101); /*0x140e08310*/\n  sub_140001560(v108, v101); /*0x140e0831d*/\n  v55 = sub_140002820(v52, \"SkinColor\"); /*0x140e0832d*/\n  sub_1400019B0(v55, v108); /*0x140e0833d*/\n  sub_1400010E0(v108); /*0x140e08345*/\n  if ( v103 < 0x10 ) /*0x140e08352*/\n    goto LABEL_68; /*0x140e08352*/\n  v57 = v101[0]; /*0x140e08354*/\n  if ( v103 + 1 >= 0x1000 ) /*0x140e08363*/\n  {\n    if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) < 0x20 ) /*0x140e08374*/\n    {\n      v57 = *(_QWORD *)(v101[0] - 8LL); /*0x140e08381*/\n      goto LABEL_67; /*0x140e08381*/\n    }\nLABEL_88:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x140e0892f*/\n  }\nLABEL_67:\n  sub_1500BAE10(v57); /*0x140e08384*/\nLABEL_68:\n  LOBYTE(v56) = 6; /*0x140e08389*/\n  sub_140001000(v101, v56); /*0x140e08392*/\n  v58 = sub_140002820(v52, \"PersonaPieces\"); /*0x140e083a2*/\n  sub_1400019B0(v58, v101); /*0x140e083ae*/\n  sub_1400010E0(v101); /*0x140e083b6*/\n  v60 = *(_QWORD *)v98[4]; /*0x140e083bf*/\n  v61 = *(_QWORD *)(v60 + 376); /*0x140e083c2*/\n  for ( j = *(_QWORD *)(v60 + 384); v61 != j; v61 += 96 ) /*0x140e083e9*/\n  {\n    LOBYTE(v59) = 7; /*0x140e083f3*/\n    sub_140001000(v94, v59); /*0x140e083f5*/\n    v63 = *(_QWORD *)(v61 + 40); /*0x140e083fa*/\n    v64 = *(_QWORD *)(v61 + 48); /*0x140e083fe*/\n    LODWORD(v101[0]) = HIDWORD(v63); /*0x140e0841f*/\n    LODWORD(v102) = WORD1(v63); /*0x140e08422*/\n    v104 = (unsigned __int16)v63; /*0x140e08426*/\n    v105 = HIWORD(v64); /*0x140e0842a*/\n    v106 = v64 >> 16; /*0x140e0842d*/\n    v107 = (unsigned __int16)v64; /*0x140e08431*/\n    v99[0] = 1188114; /*0x140e08434*/\n    v99[1] = v101; /*0x140e0843c*/\n    v95 = \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}\"; /*0x140e08447*/\n    v96 = 40; /*0x140e0844b*/\n    sub_140005C70(v108); /*0x140e0845e*/\n    sub_140001560(v101, v108); /*0x140e0846a*/\n    v65 = sub_140002820(v94, \"PackId\"); /*0x140e0847a*/\n    sub_1400019B0(v65, v101); /*0x140e08486*/\n    sub_1400010E0(v101); /*0x140e0848e*/\n    if ( v110 >= 0x10 ) /*0x140e0849b*/\n    {\n      v66 = v108[0]; /*0x140e0849d*/\n      if ( v110 + 1 >= 0x1000 ) /*0x140e084ac*/\n      {\n        if ( (unsigned __int64)(v108[0] - 8LL - *(_QWORD *)(v108[0] - 8LL)) >= 0x20 ) /*0x140e084bd*/\n          goto LABEL_88; /*0x140e084bd*/\n        v66 = *(_QWORD *)(v108[0] - 8LL); /*0x140e084ca*/\n      }\n      sub_1500BAE10(v66); /*0x140e084cd*/\n    }\n    sub_140001560(v101, v61); /*0x140e084d9*/\n    v67 = sub_140002820(v94, \"PieceId\"); /*0x140e084e9*/\n    sub_1400019B0(v67, v101); /*0x140e084f5*/\n    sub_1400010E0(v101); /*0x140e084fd*/\n    sub_1400015F0(v101, *(unsigned __int8 *)(v61 + 56)); /*0x140e0850a*/\n    v68 = sub_140002820(v94, \"IsDefault\"); /*0x140e0851a*/\n    sub_1400019B0(v68, v101); /*0x140e08526*/\n    sub_1400010E0(v101); /*0x140e0852e*/\n    v69 = sub_143557770(*(unsigned int *)(v61 + 32), 0); /*0x140e08539*/\n    sub_140001560(v101, v69); /*0x140e08545*/\n    v70 = sub_140002820(v94, \"PieceType\"); /*0x140e08555*/\n    sub_1400019B0(v70, v101); /*0x140e08561*/\n    sub_1400010E0(v101); /*0x140e08569*/\n    sub_140001560(v101, v61 + 64); /*0x140e08575*/\n    v71 = sub_140002820(v94, \"ProductId\"); /*0x140e08581*/\n    sub_1400019B0(v71, v101); /*0x140e0858d*/\n    sub_1400010E0(v101); /*0x140e08595*/\n    v72 = sub_140002820(v100, \"PersonaPieces\"); /*0x140e085a2*/\n    sub_140002DE0(v72, v94); /*0x140e085ae*/\n    sub_1400010E0(v94); /*0x140e085b7*/\n  }\n  LOBYTE(v59) = 6; /*0x140e085cd*/\n  sub_140001000(v101, v59); /*0x140e085cf*/\n  v73 = sub_140002820(v100, \"PieceTintColors\"); /*0x140e085e0*/\n  sub_1400019B0(v73, v101); /*0x140e085f0*/\n  sub_1400010E0(v101); /*0x140e085f8*/\n  v75 = *(__int64 **)(*(_QWORD *)v98[4] + 416LL); /*0x140e08608*/\n  v97 = v75; /*0x140e0861e*/\n  while ( 1 ) /*0x140e08630*/\n  {\n    v75 = (__int64 *)*v75; /*0x140e08630*/\n    if ( v75 == v97 ) /*0x140e08637*/\n      break; /*0x140e08637*/\n    LOBYTE(v74) = 7; /*0x140e08640*/\n    sub_140001000(v108, v74); /*0x140e08642*/\n    v76 = sub_143557770(*((unsigned int *)v75 + 4), 0); /*0x140e0864d*/\n    sub_140001560(v101, v76); /*0x140e08659*/\n    v77 = sub_140002820(v108, \"PieceType\"); /*0x140e08669*/\n    sub_1400019B0(v77, v101); /*0x140e08675*/\n    sub_1400010E0(v101); /*0x140e0867d*/\n    LOBYTE(v78) = 6; /*0x140e08686*/\n    sub_140001000(v101, v78); /*0x140e08688*/\n    v79 = sub_140002820(v108, \"Colors\"); /*0x140e08694*/\n    sub_1400019B0(v79, v101); /*0x140e086a0*/\n    sub_1400010E0(v101); /*0x140e086a8*/\n    for ( k = 20; k != 84; k += 16 ) /*0x140e086ad*/\n    {\n      v82 = sub_140002820(v108, \"Colors\"); /*0x140e086e5*/\n      sub_140B9AE60((char *)v75 + k, v101); /*0x140e086ef*/\n      sub_140001560(v99, v101); /*0x140e086fb*/\n      sub_140002DE0(v82, v99); /*0x140e08707*/\n      sub_1400010E0(v99); /*0x140e08710*/\n      if ( v103 >= 0x10 ) /*0x140e0871d*/\n      {\n        v81 = v101[0]; /*0x140e0871f*/\n        if ( v103 + 1 >= 0x1000 ) /*0x140e0872e*/\n        {\n          if ( (unsigned __int64)(v101[0] - 8LL - *(_QWORD *)(v101[0] - 8LL)) >= 0x20 ) /*0x140e0873f*/\n            goto LABEL_88; /*0x140e0873f*/\n          v81 = *(_QWORD *)(v101[0] - 8LL); /*0x140e086c7*/\n        }\n        sub_1500BAE10(v81); /*0x140e086ca*/\n      }\n    }\n    v83 = sub_140002820(v100, \"PieceTintColors\"); /*0x140e0875b*/\n    sub_140002DE0(v83, v108); /*0x140e08767*/\n    sub_1400010E0(v108); /*0x140e08770*/\n  }\n  v84 = v98; /*0x140e0877a*/\n  LOBYTE(v74) = *(_BYTE *)(*(_QWORD *)v98[4] + 488LL) == 2; /*0x140e0878c*/\n  sub_1400015F0(v101, v74); /*0x140e08793*/\n  v85 = v100; /*0x140e087a0*/\n  v86 = sub_140002820(v100, \"TrustedSkin\"); /*0x140e087a7*/\n  sub_1400019B0(v86, v101); /*0x140e087b7*/\n  sub_1400010E0(v101); /*0x140e087bf*/\n  sub_1400015F0(v101, *(unsigned __int8 *)(*(_QWORD *)v84[4] + 489LL)); /*0x140e087d6*/\n  v87 = sub_140002820(v85, \"PremiumSkin\"); /*0x140e087e6*/\n  sub_1400019B0(v87, v101); /*0x140e087f2*/\n  sub_1400010E0(v101); /*0x140e087fa*/\n  sub_1400015F0(v101, *(unsigned __int8 *)(*(_QWORD *)v84[4] + 490LL)); /*0x140e08811*/\n  v88 = sub_140002820(v85, \"PersonaSkin\"); /*0x140e08821*/\n  sub_1400019B0(v88, v101); /*0x140e0882d*/\n  sub_1400010E0(v101); /*0x140e08835*/\n  sub_1400015F0(v101, *(unsigned __int8 *)(*(_QWORD *)v84[4] + 493LL)); /*0x140e0884c*/\n  v89 = sub_140002820(v85, \"OverrideSkin\"); /*0x140e0885c*/\n  sub_1400019B0(v89, v101); /*0x140e08868*/\n  sub_1400010E0(v101); /*0x140e08870*/\n  sub_1400015F0(v101, *(unsigned __int8 *)(*(_QWORD *)v84[4] + 491LL)); /*0x140e08887*/\n  v90 = sub_140002820(v85, &xmmword_15087F12D); /*0x140e08897*/\n  sub_1400019B0(v90, v101); /*0x140e088a3*/\n  sub_1400010E0(v101); /*0x140e088ab*/\n  sub_140001560(v101, v84[2]); /*0x140e088b8*/\n  v91 = sub_140002820(v85, \"CapeId\"); /*0x140e088c8*/\n  sub_1400019B0(v91, v101); /*0x140e088d4*/\n  sub_1400010E0(v101); /*0x140e088dc*/\n  sub_140001560(v101, *(_QWORD *)v84[4] + 496LL); /*0x140e088f1*/\n  v92 = sub_140002820(v85, \"ProfileHash\"); /*0x140e08901*/\n  sub_1400019B0(v92, v101); /*0x140e0890d*/\n  return sub_1400010E0(v101); /*0x140e0891b*/\n}",
  "refs": [
    {
      "addr": "0x140001560",
      "name": "sub_140001560"
    },
    {
      "addr": "0x140002820",
      "name": "sub_140002820"
    },
    {
      "addr": "0x15090a6d0",
      "name": "aSkinid",
      "string": "SkinId"
    },
    {
      "addr": "0x1400019b0",
      "name": "sub_1400019B0"
    },
    {
      "addr": "0x1400010e0",
      "name": "sub_1400010E0"
    },
    {
      "addr": "0x141dc6360",
      "name": "sub_141DC6360"
    },
    {
      "addr": "0x15091e5a4",
      "name": "aSkindata",
      "string": "SkinData"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1400014a0",
      "name": "sub_1400014A0"
    },
    {
      "addr": "0x1508a03e5",
      "name": "aSkinimagewidth",
      "string": "SkinImageWidth"
    },
    {
      "addr": "0x150814072",
      "name": "aSkinimageheigh",
      "string": "SkinImageHeight"
    },
    {
      "addr": "0x15091ef5e",
      "name": "aCapedata",
      "string": "CapeData"
    },
    {
      "addr": "0x1508a03f4",
      "name": "dword_1508A03F4"
    },
    {
      "addr": "0x150814082",
      "name": "word_150814082"
    },
    {
      "addr": "0x1508a2d7f",
      "name": "xmmword_1508A2D7F"
    },
    {
      "addr": "0x1400036a0",
      "name": "sub_1400036A0"
    },
    {
      "addr": "0x15091d77e",
      "name": "xmmword_15091D77E"
    },
    {
      "addr": "0x140fe6960",
      "name": "sub_140FE6960"
    },
    {
      "addr": "0x15087ca41",
      "name": "xmmword_15087CA41"
    },
    {
      "addr": "0x15091e558",
      "name": "xmmword_15091E558"
    },
    {
      "addr": "0x140001000",
      "name": "sub_140001000"
    },
    {
      "addr": "0x15091f014",
      "name": "xmmword_15091F014"
    },
    {
      "addr": "0x1508c6608",
      "name": "aType_3",
      "string": "Type"
    },
    {
      "addr": "0x1508e0401",
      "name": "aImage",
      "string": "Image"
    },
    {
      "addr": "0x1508a03f8",
      "name": "aImagewidth",
      "string": "ImageWidth"
    },
    {
      "addr": "0x150814086",
      "name": "aImageheight",
      "string": "ImageHeight"
    },
    {
      "addr": "0x1400014e0",
      "name": "sub_1400014E0"
    },
    {
      "addr": "0x15083805c",
      "name": "aFrames_0",
      "string": "Frames"
    },
    {
      "addr": "0x15087b94b",
      "name": "aAnimationexpre",
      "string": "AnimationExpression"
    },
    {
      "addr": "0x140002de0",
      "name": "sub_140002DE0"
    },
    {
      "addr": "0x143556290",
      "name": "sub_143556290"
    },
    {
      "addr": "0x1508b0bfe",
      "name": "aArmsize",
      "string": "ArmSize"
    },
    {
      "addr": "0x140b9ae60",
      "name": "sub_140B9AE60"
    },
    {
      "addr": "0x150846feb",
      "name": "aSkincolor",
      "string": "SkinColor"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x15083b578",
      "name": "aPersonapieces",
      "string": "PersonaPieces"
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
      "addr": "0x15090a951",
      "name": "aPackid",
      "string": "PackId"
    },
    {
      "addr": "0x15090b816",
      "name": "aPieceid",
      "string": "PieceId"
    },
    {
      "addr": "0x1400015f0",
      "name": "sub_1400015F0"
    },
    {
      "addr": "0x150810f47",
      "name": "aIsdefault",
      "string": "IsDefault"
    },
    {
      "addr": "0x143557770",
      "name": "sub_143557770"
    },
    {
      "addr": "0x1508c5f21",
      "name": "aPiecetype",
      "string": "PieceType"
    },
    {
      "addr": "0x150909e30",
      "name": "aProductid",
      "string": "ProductId"
    },
    {
      "addr": "0x150825ef7",
      "name": "aPiecetintcolor",
      "string": "PieceTintColors"
    },
    {
      "addr": "0x150825f29",
      "name": "aColors",
      "string": "Colors"
    },
    {
      "addr": "0x15087f07e",
      "name": "aTrustedskin",
      "string": "TrustedSkin"
    },
    {
      "addr": "0x15087f005",
      "name": "aPremiumskin",
      "string": "PremiumSkin"
    },
    {
      "addr": "0x15087f13f",
      "name": "aPersonaskin",
      "string": "PersonaSkin"
    },
    {
      "addr": "0x15087f040",
      "name": "aOverrideskin",
      "string": "OverrideSkin"
    },
    {
      "addr": "0x15087f12d",
      "name": "xmmword_15087F12D"
    },
    {
      "addr": "0x15090b564",
      "name": "aCapeid",
      "string": "CapeId"
    },
    {
      "addr": "0x1508a16de",
      "name": "aProfilehash",
      "string": "ProfileHash"
    }
  ]
}
```
