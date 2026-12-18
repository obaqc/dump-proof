# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x140E09690",
  "code": "// Hidden C++ exception states: #wind=25\n__int64 __fastcall sub_140E09690(__int64 a1)\n{\n  _QWORD *v1; // rdi\n  unsigned __int64 v2; // rax\n  unsigned __int64 v3; // r8\n  unsigned __int64 v4; // rdx\n  bool v5; // r10\n  char v6; // r11\n  unsigned __int64 v7; // r9\n  bool v8; // r13\n  char v9; // bl\n  char v10; // bl\n  int v11; // r10d\n  __int128 *v12; // rdi\n  __int64 v13; // rcx\n  bool v14; // r11\n  char v15; // si\n  char v16; // r10\n  char v17; // bl\n  char v18; // bl\n  int v19; // r11d\n  __int64 v20; // rcx\n  __int64 v21; // rcx\n  __int64 v22; // rcx\n  __int64 v23; // rbx\n  __int64 v24; // rdi\n  __int64 v25; // rsi\n  __int64 v26; // rax\n  char v27; // bl\n  __int64 v28; // r9\n  __int64 v29; // rbx\n  __int64 v30; // rdi\n  __int64 v31; // rsi\n  __int64 v32; // rax\n  __int64 v33; // r9\n  char v34; // bl\n  __int64 v35; // rcx\n  __int64 v36; // rcx\n  __int64 v37; // rcx\n  __int64 v38; // rcx\n  __int64 v39; // rcx\n  __int64 v40; // rcx\n  char *v41; // rax\n  __int64 v42; // rdi\n  __int64 v43; // rcx\n  unsigned __int8 v44; // r12\n  __int64 v45; // rsi\n  __int64 v46; // r14\n  __int64 v47; // r15\n  __int64 v48; // rax\n  __int64 v49; // r9\n  __int64 result; // rax\n  int v51; // ecx\n  unsigned int v52; // ecx\n  int v53; // edx\n  char *v54; // rax\n  __int64 v55; // rax\n  __int64 v56; // rcx\n  __int64 v57; // rsi\n  __int64 v58; // rax\n  int v59; // r12d\n  __int64 v60; // rax\n  unsigned int v61; // eax\n  __int64 v62; // rax\n  __int64 v63; // rcx\n  __int64 v64; // rax\n  __int64 v65; // rax\n  int v66; // r13d\n  __int64 v67; // rcx\n  __int64 v68; // rcx\n  __int128 *v69; // rcx\n  __int64 v70; // rax\n  __int64 v71; // rcx\n  __int64 v72; // rax\n  __int64 v73; // rax\n  int v74; // r12d\n  __int64 v75; // rcx\n  __int64 v76; // rcx\n  __int64 v77; // rsi\n  _QWORD *v78; // r14\n  _QWORD *v79; // rbx\n  _QWORD *v80; // rdi\n  __int64 v81; // r8\n  __int64 v82; // rdx\n  _QWORD *v83; // rsi\n  char *v84; // rdx\n  char *v85; // rdx\n  char *v86; // rdx\n  _QWORD v87[3]; // [rsp+80h] [rbp-58h] BYREF\n  unsigned __int64 v88; // [rsp+98h] [rbp-40h]\n  unsigned __int64 v89; // [rsp+A0h] [rbp-38h]\n  unsigned __int64 v90; // [rsp+A8h] [rbp-30h]\n  _QWORD v91[3]; // [rsp+B0h] [rbp-28h] BYREF\n  unsigned __int64 v92; // [rsp+C8h] [rbp-10h]\n  _QWORD v93[3]; // [rsp+D0h] [rbp-8h] BYREF\n  unsigned __int64 v94; // [rsp+E8h] [rbp+10h]\n  _QWORD *v95; // [rsp+F0h] [rbp+18h]\n  _QWORD v96[3]; // [rsp+F8h] [rbp+20h] BYREF\n  unsigned __int64 v97; // [rsp+110h] [rbp+38h]\n  _QWORD Buf1[2]; // [rsp+118h] [rbp+40h] BYREF\n  unsigned __int64 v99; // [rsp+128h] [rbp+50h]\n  unsigned __int64 v100; // [rsp+130h] [rbp+58h]\n  _QWORD v101[2]; // [rsp+138h] [rbp+60h] BYREF\n  unsigned __int64 v102; // [rsp+148h] [rbp+70h]\n  unsigned __int64 v103; // [rsp+150h] [rbp+78h]\n  _QWORD v104[2]; // [rsp+158h] [rbp+80h] BYREF\n  unsigned __int64 v105; // [rsp+168h] [rbp+90h]\n  unsigned __int64 v106; // [rsp+170h] [rbp+98h]\n  _QWORD v107[2]; // [rsp+178h] [rbp+A0h] BYREF\n  unsigned __int64 v108; // [rsp+188h] [rbp+B0h]\n  unsigned __int64 v109; // [rsp+190h] [rbp+B8h]\n  __int128 v110; // [rsp+198h] [rbp+C0h] BYREF\n  unsigned __int64 v111; // [rsp+1A8h] [rbp+D0h]\n  unsigned __int64 v112; // [rsp+1B0h] [rbp+D8h]\n  __int64 v113; // [rsp+1B8h] [rbp+E0h]\n  __int64 v114; // [rsp+1C0h] [rbp+E8h]\n\n  v114 = -2; /*0x140e096b2*/\n  if ( *(_BYTE *)(a1 + 136) != 1 ) /*0x140e096c4*/\n    return 0; /*0x140e096c4*/\n  v1 = Buf1; /*0x140e096ca*/\n  v113 = a1; /*0x140e096ce*/\n  sub_140E06010(a1, Buf1); /*0x140e096d8*/\n  v2 = v100; /*0x140e096e1*/\n  if ( v100 >= 0x10 ) /*0x140e096e9*/\n    v1 = (_QWORD *)Buf1[0]; /*0x140e096eb*/\n  if ( v99 ) /*0x140e096f2*/\n  {\n    v3 = 0; /*0x140e096f8*/\n    v4 = 0; /*0x140e096fb*/\n    v5 = 0; /*0x140e096fd*/\n    v6 = 0; /*0x140e09700*/\n    v7 = 0; /*0x140e09703*/\n    v8 = 0; /*0x140e09706*/\n    do /*0x140e0971f*/\n    {\n      v9 = *((_BYTE *)v1 + v3); /*0x140e0971f*/\n      if ( v8 ) /*0x140e09727*/\n      {\n        v8 = 1; /*0x140e0972d*/\n        if ( (v7 & 1) == 0 ) /*0x140e09734*/\n        {\n          if ( v9 == 92 ) /*0x140e09739*/\n          {\n            LOBYTE(v7) = 1; /*0x140e097e2*/\n            goto LABEL_7; /*0x140e097e5*/\n          }\n          v8 = v9 != 34; /*0x140e09744*/\n        }\n        v7 = 0; /*0x140e09710*/\n      }\n      else if ( (v6 & 1) != 0 ) /*0x140e09754*/\n      {\n        if ( v9 == 13 || v9 == 10 ) /*0x140e0975e*/\n          goto LABEL_21; /*0x140e0975e*/\n        v6 = 1; /*0x140e09760*/\n        v8 = 0; /*0x140e09763*/\n      }\n      else\n      {\n        if ( v5 ) /*0x140e09770*/\n        {\n          v5 = 1; /*0x140e09776*/\n          if ( v9 == 42 && v3 + 1 < v99 ) /*0x140e09785*/\n          {\n            v5 = *((_BYTE *)v1 + v3 + 1) != 47; /*0x140e0978d*/\n            if ( *((_BYTE *)v1 + v3 + 1) == 47 ) /*0x140e09791*/\n              ++v3; /*0x140e09791*/\n          }\nLABEL_21:\n          v8 = 0; /*0x140e097a0*/\n          v6 = 0; /*0x140e097a3*/\n          goto LABEL_7; /*0x140e097a6*/\n        }\n        if ( v9 == 34 ) /*0x140e097ae*/\n        {\n          v8 = 1; /*0x140e097ea*/\nLABEL_34:\n          v6 = 0; /*0x140e09833*/\n          v5 = 0; /*0x140e09836*/\n          goto LABEL_7; /*0x140e09839*/\n        }\n        if ( v9 == 47 ) /*0x140e097b3*/\n        {\n          v10 = 15; /*0x140e097b9*/\n          if ( v3 + 1 >= v99 ) /*0x140e097be*/\n            goto LABEL_33; /*0x140e097be*/\n          v11 = *((unsigned __int8 *)v1 + v3 + 1); /*0x140e097c0*/\n          if ( v11 == 47 ) /*0x140e097c9*/\n          {\n            v8 = 0; /*0x140e0983e*/\n            v6 = 1; /*0x140e09841*/\n            v5 = 0; /*0x140e09844*/\n            ++v3; /*0x140e09847*/\n            goto LABEL_7; /*0x140e0984a*/\n          }\n          if ( v11 != 42 ) /*0x140e097cf*/\n          {\nLABEL_33:\n            v4 -= (v10 == 93) & (unsigned __int8)(v4 != 0); /*0x140e09818*/\n            v8 = 0; /*0x140e09830*/\n            goto LABEL_34; /*0x140e09830*/\n          }\n          v5 = 1; /*0x140e097d1*/\n          v8 = 0; /*0x140e097d4*/\n          v6 = 0; /*0x140e097d7*/\n          ++v3; /*0x140e097da*/\n        }\n        else\n        {\n          v10 = v9 & 0xDF; /*0x140e097ef*/\n          if ( v10 != 91 ) /*0x140e097f5*/\n            goto LABEL_33; /*0x140e097f5*/\n          ++v4; /*0x140e097f7*/\n          v8 = 0; /*0x140e097fa*/\n          v6 = 0; /*0x140e097fd*/\n          v5 = 0; /*0x140e09803*/\n          if ( v4 > 0x40 ) /*0x140e0980d*/\n            goto LABEL_77; /*0x140e0980d*/\n        }\n      }\nLABEL_7:\n      ++v3; /*0x140e09713*/\n    }\n    while ( v3 < v99 ); /*0x140e0971f*/\n  }\n  v12 = &v110; /*0x140e0984f*/\n  sub_140E06270(v113, &v110); /*0x140e09860*/\n  v13 = v110; /*0x140e09871*/\n  if ( v112 >= 0x10 ) /*0x140e0987f*/\n    v12 = (__int128 *)v110; /*0x140e0987f*/\n  if ( v111 ) /*0x140e09886*/\n  {\n    v7 = 0; /*0x140e0988c*/\n    v3 = 0; /*0x140e0988f*/\n    v14 = 0; /*0x140e09892*/\n    v15 = 0; /*0x140e09895*/\n    v16 = 0; /*0x140e09897*/\n    v8 = 0; /*0x140e0989a*/\n    do /*0x140e098af*/\n    {\n      v17 = *((_BYTE *)v12 + v7); /*0x140e098af*/\n      if ( v8 ) /*0x140e098b8*/\n      {\n        v8 = 1; /*0x140e098be*/\n        if ( (v16 & 1) == 0 ) /*0x140e098c5*/\n        {\n          if ( v17 == 92 ) /*0x140e098cb*/\n          {\n            v16 = 1; /*0x140e09971*/\n            goto LABEL_41; /*0x140e09974*/\n          }\n          v8 = v17 != 34; /*0x140e098d7*/\n        }\n        v16 = 0; /*0x140e098a0*/\n      }\n      else if ( (v15 & 1) != 0 ) /*0x140e098e4*/\n      {\n        if ( v17 == 13 || v17 == 10 ) /*0x140e098f0*/\n          goto LABEL_55; /*0x140e098f0*/\n        v15 = 1; /*0x140e098f2*/\n        v8 = 0; /*0x140e098f5*/\n      }\n      else\n      {\n        if ( v14 ) /*0x140e09900*/\n        {\n          v14 = 1; /*0x140e09906*/\n          if ( v17 == 42 && v7 + 1 < v111 ) /*0x140e09915*/\n          {\n            v14 = *((_BYTE *)v12 + v7 + 1) != 47; /*0x140e0991d*/\n            if ( *((_BYTE *)v12 + v7 + 1) == 47 ) /*0x140e09921*/\n              ++v7; /*0x140e09921*/\n          }\nLABEL_55:\n          v8 = 0; /*0x140e09930*/\n          v15 = 0; /*0x140e09933*/\n          goto LABEL_41; /*0x140e09935*/\n        }\n        if ( v17 == 34 ) /*0x140e0993d*/\n        {\n          v8 = 1; /*0x140e09979*/\nLABEL_68:\n          v15 = 0; /*0x140e099bd*/\n          v14 = 0; /*0x140e099bf*/\n          goto LABEL_41; /*0x140e099c2*/\n        }\n        if ( v17 == 47 ) /*0x140e09943*/\n        {\n          v18 = 15; /*0x140e09949*/\n          if ( v7 + 1 >= v111 ) /*0x140e0994e*/\n            goto LABEL_67; /*0x140e0994e*/\n          v19 = *((unsigned __int8 *)v12 + v7 + 1); /*0x140e09950*/\n          if ( v19 == 47 ) /*0x140e09959*/\n          {\n            v8 = 0; /*0x140e099c7*/\n            v15 = 1; /*0x140e099ca*/\n            v14 = 0; /*0x140e099cd*/\n            ++v7; /*0x140e099d0*/\n            goto LABEL_41; /*0x140e099d3*/\n          }\n          if ( v19 != 42 ) /*0x140e0995f*/\n          {\nLABEL_67:\n            v3 -= (v18 == 93) & (unsigned __int8)(v3 != 0); /*0x140e099a3*/\n            v8 = 0; /*0x140e099ba*/\n            goto LABEL_68; /*0x140e099ba*/\n          }\n          v14 = 1; /*0x140e09961*/\n          v8 = 0; /*0x140e09964*/\n          v15 = 0; /*0x140e09967*/\n          ++v7; /*0x140e09969*/\n        }\n        else\n        {\n          v18 = v17 & 0xDF; /*0x140e0997e*/\n          if ( v18 != 91 ) /*0x140e09984*/\n            goto LABEL_67; /*0x140e09984*/\n          ++v3; /*0x140e09986*/\n          v8 = 0; /*0x140e09989*/\n          v15 = 0; /*0x140e0998c*/\n          v14 = 0; /*0x140e09991*/\n          if ( v3 > 0x40 ) /*0x140e0999b*/\n            goto LABEL_71; /*0x140e0999b*/\n        }\n      }\nLABEL_41:\n      ++v7; /*0x140e098a3*/\n    }\n    while ( v7 < v111 ); /*0x140e098af*/\n  }\n  v8 = 1; /*0x140e099d8*/\nLABEL_71:\n  if ( v112 >= 0x10 ) /*0x140e099df*/\n  {\n    if ( v112 + 1 >= 0x1000 ) /*0x140e099ec*/\n    {\n      if ( (unsigned __int64)(v110 - 8 - *(_QWORD *)(v110 - 8)) >= 0x20 ) /*0x140e099fd*/\n        goto LABEL_236; /*0x140e099fd*/\n      v13 = *(_QWORD *)(v110 - 8); /*0x140e09a0a*/\n    }\n    sub_1500BAE10(v13); /*0x140e09a0d*/\n  }\n  v2 = v100; /*0x140e09a12*/\nLABEL_77:\n  if ( v2 >= 0x10 ) /*0x140e09a1a*/\n  {\n    v20 = Buf1[0]; /*0x140e09a1c*/\n    if ( v2 + 1 >= 0x1000 ) /*0x140e09a2b*/\n    {\n      if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e09a3c*/\n        goto LABEL_236; /*0x140e09a3c*/\n      v20 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e09a49*/\n    }\n    sub_1500BAE10(v20); /*0x140e09a4c*/\n  }\n  sub_140E06730(v113, Buf1, v3, v7); /*0x140e09a5c*/\n  v90 = v99; /*0x140e09a65*/\n  if ( v100 >= 0x10 ) /*0x140e09a71*/\n  {\n    v21 = Buf1[0]; /*0x140e09a73*/\n    if ( v100 + 1 >= 0x1000 ) /*0x140e09a82*/\n    {\n      if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e09a93*/\n        goto LABEL_236; /*0x140e09a93*/\n      v21 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e09aa0*/\n    }\n    sub_1500BAE10(v21); /*0x140e09aa3*/\n  }\n  sub_140E02340(v113, Buf1); /*0x140e09ab3*/\n  v89 = v99; /*0x140e09abc*/\n  if ( v100 >= 0x10 ) /*0x140e09ac8*/\n  {\n    v22 = Buf1[0]; /*0x140e09aca*/\n    if ( v100 + 1 >= 0x1000 ) /*0x140e09ad9*/\n    {\n      if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e09aea*/\n        goto LABEL_236; /*0x140e09aea*/\n      v22 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e09af7*/\n    }\n    sub_1500BAE10(v22); /*0x140e09afa*/\n  }\n  v99 = 15; /*0x140e09aff*/\n  v100 = 15; /*0x140e09b07*/\n  strcpy((char *)Buf1, \"SkinImageHeight\"); /*0x140e09b19*/\n  v23 = v113; /*0x140e09b33*/\n  v24 = sub_140E076A0(v113, Buf1); /*0x140e09b43*/\n  HIBYTE(v110) = 0; /*0x140e09b46*/\n  v111 = 14; /*0x140e09b51*/\n  v112 = 15; /*0x140e09b5c*/\n  strcpy((char *)&v110, \"SkinImageWidth\"); /*0x140e09b67*/\n  v25 = sub_140E076A0(v23, &v110); /*0x140e09b8f*/\n  v96[1] = 0; /*0x140e09b92*/\n  v96[2] = 8; /*0x140e09b9a*/\n  v97 = 15; /*0x140e09ba2*/\n  v96[0] = 0x617461446E696B53LL; /*0x140e09bb4*/\n  v26 = sub_140E076A0(v23, v96); /*0x140e09bbf*/\n  v27 = 1; /*0x140e09bc5*/\n  LOBYTE(v28) = 1; /*0x140e09bd0*/\n  if ( (unsigned __int8)sub_143564FF0(v26, v25, v24, v28) ) /*0x140e09bd3*/\n  {\n    v91[2] = 15; /*0x140e09be1*/\n    v92 = 15; /*0x140e09be9*/\n    strcpy((char *)v91, \"CapeImageHeight\"); /*0x140e09bfb*/\n    v29 = v113; /*0x140e09c0b*/\n    v30 = sub_140E076A0(v113, v91); /*0x140e09c1b*/\n    HIBYTE(v93[1]) = 0; /*0x140e09c1e*/\n    v93[2] = 14; /*0x140e09c26*/\n    v94 = 15; /*0x140e09c2e*/\n    strcpy((char *)v93, \"CapeImageWidth\"); /*0x140e09c36*/\n    v31 = sub_140E076A0(v29, v93); /*0x140e09c4b*/\n    v87[1] = 0; /*0x140e09c4e*/\n    v87[2] = 8; /*0x140e09c56*/\n    v88 = 15; /*0x140e09c5e*/\n    v87[0] = 0x6174614465706143LL; /*0x140e09c70*/\n    v32 = sub_140E076A0(v29, v87); /*0x140e09c7b*/\n    LOBYTE(v33) = 1; /*0x140e09c8a*/\n    v34 = sub_143564FF0(v32, v31, v30, v33); /*0x140e09c93*/\n    if ( v88 >= 0x10 ) /*0x140e09c9d*/\n    {\n      v35 = v87[0]; /*0x140e09c9f*/\n      if ( v88 + 1 >= 0x1000 ) /*0x140e09cae*/\n      {\n        if ( (unsigned __int64)(v87[0] - 8LL - *(_QWORD *)(v87[0] - 8LL)) >= 0x20 ) /*0x140e09cbf*/\n          goto LABEL_236; /*0x140e09cbf*/\n        v35 = *(_QWORD *)(v87[0] - 8LL); /*0x140e09ccc*/\n      }\n      sub_1500BAE10(v35); /*0x140e09ccf*/\n    }\n    if ( v94 >= 0x10 ) /*0x140e09cdc*/\n    {\n      v36 = v93[0]; /*0x140e09cde*/\n      if ( v94 + 1 >= 0x1000 ) /*0x140e09ced*/\n      {\n        if ( (unsigned __int64)(v93[0] - 8LL - *(_QWORD *)(v93[0] - 8LL)) >= 0x20 ) /*0x140e09cfe*/\n          goto LABEL_236; /*0x140e09cfe*/\n        v36 = *(_QWORD *)(v93[0] - 8LL); /*0x140e09d0b*/\n      }\n      sub_1500BAE10(v36); /*0x140e09d0e*/\n    }\n    if ( v92 >= 0x10 ) /*0x140e09d1b*/\n    {\n      v37 = v91[0]; /*0x140e09d1d*/\n      if ( v92 + 1 >= 0x1000 ) /*0x140e09d2c*/\n      {\n        if ( (unsigned __int64)(v91[0] - 8LL - *(_QWORD *)(v91[0] - 8LL)) >= 0x20 ) /*0x140e09d3d*/\n          goto LABEL_236; /*0x140e09d3d*/\n        v37 = *(_QWORD *)(v91[0] - 8LL); /*0x140e09d4a*/\n      }\n      sub_1500BAE10(v37); /*0x140e09d4d*/\n    }\n    v27 = v34 ^ 1; /*0x140e09d52*/\n  }\n  if ( v97 >= 0x10 ) /*0x140e09d5d*/\n  {\n    v38 = v96[0]; /*0x140e09d5f*/\n    if ( v97 + 1 >= 0x1000 ) /*0x140e09d6e*/\n    {\n      if ( (unsigned __int64)(v96[0] - 8LL - *(_QWORD *)(v96[0] - 8LL)) >= 0x20 ) /*0x140e09d7f*/\n        goto LABEL_236; /*0x140e09d7f*/\n      v38 = *(_QWORD *)(v96[0] - 8LL); /*0x140e09d8c*/\n    }\n    sub_1500BAE10(v38); /*0x140e09d8f*/\n  }\n  if ( v112 >= 0x10 ) /*0x140e09d9f*/\n  {\n    v39 = v110; /*0x140e09da1*/\n    if ( v112 + 1 >= 0x1000 ) /*0x140e09db3*/\n    {\n      if ( (unsigned __int64)(v110 - 8 - *(_QWORD *)(v110 - 8)) >= 0x20 ) /*0x140e09dc4*/\n        goto LABEL_236; /*0x140e09dc4*/\n      v39 = *(_QWORD *)(v110 - 8); /*0x140e09dd1*/\n    }\n    sub_1500BAE10(v39); /*0x140e09dd4*/\n  }\n  if ( v100 >= 0x10 ) /*0x140e09de1*/\n  {\n    v40 = Buf1[0]; /*0x140e09de3*/\n    if ( v100 + 1 >= 0x1000 ) /*0x140e09df2*/\n    {\n      if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e09e03*/\n        goto LABEL_236; /*0x140e09e03*/\n      v40 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e09e10*/\n    }\n    sub_1500BAE10(v40); /*0x140e09e13*/\n  }\n  if ( v27 ) /*0x140e09e1a*/\n    return 0; /*0x140e09e1a*/\n  Buf1[1] = 0; /*0x140e09e20*/\n  v41 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x140e09e3b*/\n                  off_1538E3BF8[0],\n                  32);\n  if ( !v41 ) /*0x140e09e44*/\n  {\n    sub_141320A60(32); /*0x140e0a80b*/\n    v41 = nullptr; /*0x140e0a810*/\n  }\n  Buf1[0] = v41; /*0x140e09e4a*/\n  v99 = 17; /*0x140e09e4e*/\n  v100 = 31; /*0x140e09e56*/\n  strcpy(v41, \"AnimatedImageData\"); /*0x140e09e65*/\n  v42 = sub_140E076A0(v113, Buf1); /*0x140e09e7f*/\n  if ( v100 >= 0x10 ) /*0x140e09e8a*/\n  {\n    v43 = Buf1[0]; /*0x140e09e8c*/\n    if ( v100 + 1 >= 0x1000 ) /*0x140e09e9b*/\n    {\n      if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e09eac*/\n        goto LABEL_236; /*0x140e09eac*/\n      v43 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e09eb9*/\n    }\n    sub_1500BAE10(v43); /*0x140e09ebc*/\n  }\n  if ( (unsigned int)sub_1400023A0(v42) > 0x3E7 ) /*0x140e09ece*/\n    return 0; /*0x140e09ece*/\n  sub_140003820(v42, Buf1); /*0x140e09edb*/\n  sub_140003870(v42, &v110); /*0x140e09eeb*/\n  while ( 1 ) /*0x140e09f0c*/\n  {\n    v44 = sub_140001350(Buf1, &v110); /*0x140e09f0c*/\n    if ( v44 ) /*0x140e09f11*/\n      break; /*0x140e09f11*/\n    v45 = sub_1400012C0(Buf1); /*0x140e09f1c*/\n    if ( !(unsigned __int8)sub_140002440(v45) ) /*0x140e09f22*/\n      break; /*0x140e09f22*/\n    v46 = sub_140002B80(v45, \"ImageHeight\"); /*0x140e09f3c*/\n    v47 = sub_140002B80(v45, \"ImageWidth\"); /*0x140e09f4f*/\n    v48 = sub_140002B80(v45, \"Image\"); /*0x140e09f5c*/\n    LOBYTE(v49) = 1; /*0x140e09f6b*/\n    if ( !(unsigned __int8)sub_143564FF0(v48, v47, v46, v49) ) /*0x140e09f6e*/\n      break; /*0x140e09f6e*/\n    sub_1400012E0(Buf1); /*0x140e09f7b*/\n  }\n  nullsub_1(&v110); /*0x140e09f8d*/\n  nullsub_1(Buf1); /*0x140e09f96*/\n  result = 0; /*0x140e09f9b*/\n  if ( v89 > 0x30 ) /*0x140e09fa2*/\n    return result; /*0x140e09fa2*/\n  if ( (v44 & v8) == 0 ) /*0x140e09fab*/\n    return result; /*0x140e09fab*/\n  if ( v90 > 0x2C ) /*0x140e09fb6*/\n    return result; /*0x140e09fb6*/\n  v51 = sub_140E068C0(v113); /*0x140e09fc8*/\n  result = 0; /*0x140e09fca*/\n  v52 = v51 + 1; /*0x140e09fcc*/\n  if ( v52 > 0x10 ) /*0x140e09fd1*/\n    return result; /*0x140e09fd1*/\n  v53 = 95805; /*0x140e09fd7*/\n  if ( !_bittest(&v53, v52) ) /*0x140e09fdc*/\n    return result; /*0x140e09fdf*/\n  Buf1[1] = 0; /*0x140e09fe5*/\n  v54 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x140e0a000*/\n                  off_1538E3BF8[0],\n                  32);\n  if ( !v54 ) /*0x140e0a009*/\n  {\n    sub_141320A60(32); /*0x140e0a820*/\n    v54 = nullptr; /*0x140e0a825*/\n  }\n  Buf1[0] = v54; /*0x140e0a00f*/\n  v99 = 17; /*0x140e0a013*/\n  v100 = 31; /*0x140e0a01b*/\n  strcpy(v54, \"AnimatedImageData\"); /*0x140e0a023*/\n  v55 = sub_140E076A0(v113, Buf1); /*0x140e0a037*/\n  sub_140001710(&v110, v55); /*0x140e0a047*/\n  if ( v100 >= 0x10 ) /*0x140e0a055*/\n  {\n    v56 = Buf1[0]; /*0x140e0a057*/\n    if ( v100 + 1 >= 0x1000 ) /*0x140e0a066*/\n    {\n      if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e0a077*/\n        goto LABEL_236; /*0x140e0a077*/\n      v56 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e0a084*/\n    }\n    sub_1500BAE10(v56); /*0x140e0a087*/\n  }\n  sub_140003820(&v110, Buf1); /*0x140e0a098*/\n  sub_140003870(&v110, v96); /*0x140e0a0a9*/\n  while ( !(unsigned __int8)sub_140001350(Buf1, v96) ) /*0x140e0a0de*/\n  {\n    v57 = sub_1400012C0(Buf1); /*0x140e0a0e9*/\n    v58 = sub_140002B80(v57, \"Type\"); /*0x140e0a0f2*/\n    v59 = sub_140001FD0(v58, 0); /*0x140e0a103*/\n    v60 = sub_140002B80(v57, \"AnimationExpression\"); /*0x140e0a10c*/\n    v61 = sub_140001FD0(v60, 0); /*0x140e0a117*/\n    if ( (unsigned int)(v59 - 1) > 2 || v61 > 1 ) /*0x140e0a12d*/\n    {\n      nullsub_1(v96); /*0x140e0a347*/\n      nullsub_1(Buf1); /*0x140e0a350*/\n      v69 = &v110; /*0x140e0a355*/\n      goto LABEL_195; /*0x140e0a35c*/\n    }\n    sub_1400012E0(Buf1); /*0x140e0a136*/\n  }\n  nullsub_1(v96); /*0x140e0a142*/\n  nullsub_1(Buf1); /*0x140e0a14b*/\n  sub_1400010E0(&v110); /*0x140e0a157*/\n  BYTE5(Buf1[1]) = 0; /*0x140e0a15c*/\n  HIWORD(Buf1[1]) = 0; /*0x140e0a15c*/\n  v99 = 13; /*0x140e0a164*/\n  v100 = 15; /*0x140e0a16c*/\n  strcpy((char *)Buf1, \"PersonaPiece\"); /*0x140e0a17e*/\n  v62 = sub_140E076A0(v113, Buf1); /*0x140e0a19b*/\n  sub_140001710(v96, v62); /*0x140e0a1a8*/\n  if ( v100 >= 0x10 ) /*0x140e0a1b6*/\n  {\n    v63 = Buf1[0]; /*0x140e0a1b8*/\n    if ( v100 + 1 >= 0x1000 ) /*0x140e0a1c7*/\n    {\n      if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e0a1d8*/\n        goto LABEL_236; /*0x140e0a1d8*/\n      v63 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e0a1e5*/\n    }\n    sub_1500BAE10(v63); /*0x140e0a1e8*/\n  }\n  sub_140003820(v96, v91); /*0x140e0a1f6*/\n  sub_140003870(v96, v93); /*0x140e0a204*/\n  while ( 1 ) /*0x140e0a230*/\n  {\n    if ( (unsigned __int8)sub_140001350(v91, v93) ) /*0x140e0a236*/\n    {\n      nullsub_1(v93); /*0x140e0a365*/\n      nullsub_1(v91); /*0x140e0a36e*/\n      sub_1400010E0(v96); /*0x140e0a377*/\n      v99 = 15; /*0x140e0a37c*/\n      v100 = 15; /*0x140e0a384*/\n      strcpy((char *)Buf1, \"PieceTintColors\"); /*0x140e0a396*/\n      v70 = sub_140E076A0(v113, Buf1); /*0x140e0a3b7*/\n      sub_140001710(v96, v70); /*0x140e0a3c4*/\n      if ( v100 < 0x10 ) /*0x140e0a3d2*/\n      {\nLABEL_180:\n        sub_140003820(v96, v91); /*0x140e0a40a*/\n        sub_140003870(v96, v93); /*0x140e0a420*/\n        while ( !(unsigned __int8)sub_140001350(v91, v93) ) /*0x140e0a45e*/\n        {\n          v72 = sub_1400012C0(v91); /*0x140e0a467*/\n          v73 = sub_140002B80(v72, \"PieceType\"); /*0x140e0a473*/\n          v110 = 0; /*0x140e0a479*/\n          v111 = 0; /*0x140e0a480*/\n          v112 = 15; /*0x140e0a48b*/\n          sub_140001DC0(v73, Buf1, &v110); /*0x140e0a49f*/\n          v74 = sub_1435575F0(Buf1); /*0x140e0a4ad*/\n          if ( v100 >= 0x10 ) /*0x140e0a4b8*/\n          {\n            v75 = Buf1[0]; /*0x140e0a4ba*/\n            if ( v100 + 1 >= 0x1000 ) /*0x140e0a4c9*/\n            {\n              if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e0a4da*/\n                goto LABEL_236; /*0x140e0a4da*/\n              v75 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e0a4e7*/\n            }\n            sub_1500BAE10(v75); /*0x140e0a4ea*/\n          }\n          v99 = 0; /*0x140e0a4ef*/\n          v100 = 15; /*0x140e0a4f7*/\n          LOBYTE(Buf1[0]) = 0; /*0x140e0a4ff*/\n          if ( v112 >= 0x10 ) /*0x140e0a50e*/\n          {\n            v76 = v110; /*0x140e0a510*/\n            if ( v112 + 1 >= 0x1000 ) /*0x140e0a522*/\n            {\n              if ( (unsigned __int64)(v110 - 8 - *(_QWORD *)(v110 - 8)) >= 0x20 ) /*0x140e0a533*/\n                goto LABEL_236; /*0x140e0a533*/\n              v76 = *(_QWORD *)(v110 - 8); /*0x140e0a540*/\n            }\n            sub_1500BAE10(v76); /*0x140e0a543*/\n          }\n          if ( (unsigned int)(v74 - 1) >= 0x1C ) /*0x140e0a54f*/\n            goto LABEL_194; /*0x140e0a54f*/\n          sub_1400012E0(v91); /*0x140e0a554*/\n        }\n        nullsub_1(v93); /*0x140e0a59b*/\n        nullsub_1(v91); /*0x140e0a5a4*/\n        sub_1400010E0(v96); /*0x140e0a5ad*/\n        v95 = Buf1; /*0x140e0a5b2*/\n        v77 = v113; /*0x140e0a5b6*/\n        sub_140E01EF0(v113, Buf1); /*0x140e0a5c3*/\n        v78 = v101; /*0x140e0a5c9*/\n        v95 = v101; /*0x140e0a5cd*/\n        sub_140E021A0(v77, v101); /*0x140e0a5d7*/\n        v79 = v104; /*0x140e0a5dd*/\n        v95 = v104; /*0x140e0a5e4*/\n        sub_140E024E0(v77, v104); /*0x140e0a5ee*/\n        v80 = v107; /*0x140e0a5f4*/\n        v95 = v107; /*0x140e0a5fb*/\n        sub_140E026B0(v77, v107); /*0x140e0a605*/\n        v81 = v99; /*0x140e0a60f*/\n        v82 = (__int64)Buf1; /*0x140e0a61b*/\n        v83 = Buf1; /*0x140e0a61f*/\n        if ( v100 >= 0x10 ) /*0x140e0a622*/\n          v83 = (_QWORD *)Buf1[0]; /*0x140e0a622*/\n        if ( v99 == 13 ) /*0x140e0a62a*/\n        {\n          v81 = *v83 ^ 0x705F6C61636F6C7ELL | *(_QWORD *)((char *)v83 + 5) ^ 0x726579616C705F6CLL; /*0x140e0a641*/\n          if ( !v81 ) /*0x140e0a644*/\n          {\nLABEL_235:\n            sub_140E0AF00(Buf1, v82, v81); /*0x140e0a7f5*/\n            return 0; /*0x140e0a7fe*/\n          }\n        }\n        else if ( v99 < 7 ) /*0x140e0a64f*/\n        {\n          goto LABEL_207; /*0x140e0a64f*/\n        }\n        if ( v100 >= 0x10 ) /*0x140e0a655*/\n          v82 = Buf1[0]; /*0x140e0a655*/\n        if ( (_QWORD *)sub_1500C2360(v83, v82 + 7, \"server_\", 7) == v83 ) /*0x140e0a675*/\n          goto LABEL_235; /*0x140e0a675*/\nLABEL_207:\n        if ( v103 >= 0x10 ) /*0x140e0a68b*/\n          v78 = (_QWORD *)v101[0]; /*0x140e0a68b*/\n        if ( v102 == 13 ) /*0x140e0a693*/\n        {\n          v82 = *v78 ^ 0x705F6C61636F6C7ELL; /*0x140e0a698*/\n          v81 = v82 | *(_QWORD *)((char *)v78 + 5) ^ 0x726579616C705F6CLL; /*0x140e0a6aa*/\n          if ( !v81 ) /*0x140e0a6ad*/\n            goto LABEL_235; /*0x140e0a6ad*/\n        }\n        else if ( v102 < 7 ) /*0x140e0a6b8*/\n        {\n          goto LABEL_216; /*0x140e0a6b8*/\n        }\n        v84 = (char *)v101 + 7; /*0x140e0a6c2*/\n        if ( v103 >= 0x10 ) /*0x140e0a6c6*/\n          v84 = (char *)(v101[0] + 7LL); /*0x140e0a6c6*/\n        if ( (_QWORD *)sub_1500C2360(v78, v84, \"server_\", 7) == v78 ) /*0x140e0a6e2*/\n          goto LABEL_235; /*0x140e0a6e2*/\nLABEL_216:\n        if ( v106 >= 0x10 ) /*0x140e0a701*/\n          v79 = (_QWORD *)v104[0]; /*0x140e0a701*/\n        if ( v105 == 13 ) /*0x140e0a709*/\n        {\n          v82 = *v79 ^ 0x705F6C61636F6C7ELL; /*0x140e0a70e*/\n          v81 = v82 | *(_QWORD *)((char *)v79 + 5) ^ 0x726579616C705F6CLL; /*0x140e0a720*/\n          if ( !v81 ) /*0x140e0a723*/\n            goto LABEL_235; /*0x140e0a723*/\n        }\n        else if ( v105 < 7 ) /*0x140e0a72e*/\n        {\n          goto LABEL_225; /*0x140e0a72e*/\n        }\n        v85 = (char *)v104 + 7; /*0x140e0a738*/\n        if ( v106 >= 0x10 ) /*0x140e0a73f*/\n          v85 = (char *)(v104[0] + 7LL); /*0x140e0a73f*/\n        if ( (_QWORD *)sub_1500C2360(v79, v85, \"server_\", 7) == v79 ) /*0x140e0a75b*/\n          goto LABEL_235; /*0x140e0a75b*/\nLABEL_225:\n        v82 = v108; /*0x140e0a761*/\n        if ( v109 >= 0x10 ) /*0x140e0a77a*/\n          v80 = (_QWORD *)v107[0]; /*0x140e0a77a*/\n        if ( v108 == 13 ) /*0x140e0a782*/\n        {\n          v82 = *v80 ^ 0x705F6C61636F6C7ELL; /*0x140e0a787*/\n          v81 = v82 | *(_QWORD *)((char *)v80 + 5) ^ 0x726579616C705F6CLL; /*0x140e0a799*/\n          if ( !v81 ) /*0x140e0a79c*/\n            goto LABEL_235; /*0x140e0a79c*/\n        }\n        else if ( v108 < 7 ) /*0x140e0a7a4*/\n        {\n          goto LABEL_234; /*0x140e0a7a4*/\n        }\n        v86 = (char *)v107 + 7; /*0x140e0a7ae*/\n        if ( v109 >= 0x10 ) /*0x140e0a7b5*/\n          v86 = (char *)(v107[0] + 7LL); /*0x140e0a7b5*/\n        if ( (_QWORD *)sub_1500C2360(v80, v86, \"server_\", 7) == v80 ) /*0x140e0a7d1*/\n          goto LABEL_235; /*0x140e0a7d1*/\nLABEL_234:\n        sub_140E0AF00(Buf1, v82, v81); /*0x140e0a7d3*/\n        return (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v113 + 8LL))(v113); /*0x140e0a7f0*/\n      }\n      v71 = Buf1[0]; /*0x140e0a3d4*/\n      if ( v100 + 1 < 0x1000 ) /*0x140e0a3e3*/\n      {\nLABEL_179:\n        sub_1500BAE10(v71); /*0x140e0a404*/\n        goto LABEL_180; /*0x140e0a404*/\n      }\n      if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) < 0x20 ) /*0x140e0a3f4*/\n      {\n        v71 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e0a401*/\n        goto LABEL_179; /*0x140e0a401*/\n      }\nLABEL_236:\n      invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x140e0a82d*/\n    }\n    v64 = sub_1400012C0(v91); /*0x140e0a247*/\n    v65 = sub_140002B80(v64, \"PieceType\"); /*0x140e0a253*/\n    v110 = 0; /*0x140e0a259*/\n    v111 = 0; /*0x140e0a260*/\n    v112 = 15; /*0x140e0a26b*/\n    sub_140001DC0(v65, Buf1, &v110); /*0x140e0a27f*/\n    v66 = sub_1435575F0(Buf1); /*0x140e0a28d*/\n    if ( v100 >= 0x10 ) /*0x140e0a298*/\n    {\n      v67 = Buf1[0]; /*0x140e0a29a*/\n      if ( v100 + 1 >= 0x1000 ) /*0x140e0a2a9*/\n      {\n        if ( (unsigned __int64)(Buf1[0] - 8LL - *(_QWORD *)(Buf1[0] - 8LL)) >= 0x20 ) /*0x140e0a2ba*/\n          goto LABEL_236; /*0x140e0a2ba*/\n        v67 = *(_QWORD *)(Buf1[0] - 8LL); /*0x140e0a2c7*/\n      }\n      sub_1500BAE10(v67); /*0x140e0a2ca*/\n    }\n    v99 = 0; /*0x140e0a2cf*/\n    v100 = 15; /*0x140e0a2d7*/\n    LOBYTE(Buf1[0]) = 0; /*0x140e0a2df*/\n    if ( v112 >= 0x10 ) /*0x140e0a2ee*/\n    {\n      v68 = v110; /*0x140e0a2f0*/\n      if ( v112 + 1 >= 0x1000 ) /*0x140e0a302*/\n      {\n        if ( (unsigned __int64)(v110 - 8 - *(_QWORD *)(v110 - 8)) >= 0x20 ) /*0x140e0a313*/\n          goto LABEL_236; /*0x140e0a313*/\n        v68 = *(_QWORD *)(v110 - 8); /*0x140e0a320*/\n      }\n      sub_1500BAE10(v68); /*0x140e0a323*/\n    }\n    if ( (unsigned int)(v66 - 1) >= 0x1C ) /*0x140e0a32f*/\n      break; /*0x140e0a32f*/\n    sub_1400012E0(v91); /*0x140e0a338*/\n  }\nLABEL_194:\n  nullsub_1(v93); /*0x140e0a55f*/\n  nullsub_1(v91); /*0x140e0a56c*/\n  v69 = (__int128 *)v96; /*0x140e0a571*/\nLABEL_195:\n  sub_1400010E0(v69); /*0x140e0a575*/\n  return 0; /*0x140e0a57c*/\n}",
  "refs": [
    {
      "addr": "0x140e06010",
      "name": "sub_140E06010"
    },
    {
      "addr": "0x140e06270",
      "name": "sub_140E06270"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x140e06730",
      "name": "sub_140E06730"
    },
    {
      "addr": "0x140e02340",
      "name": "sub_140E02340"
    },
    {
      "addr": "0x140e076a0",
      "name": "sub_140E076A0"
    },
    {
      "addr": "0x143564ff0",
      "name": "sub_143564FF0"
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
      "addr": "0x1400023a0",
      "name": "sub_1400023A0"
    },
    {
      "addr": "0x140003820",
      "name": "sub_140003820"
    },
    {
      "addr": "0x140003870",
      "name": "sub_140003870"
    },
    {
      "addr": "0x140001350",
      "name": "sub_140001350"
    },
    {
      "addr": "0x1400012c0",
      "name": "sub_1400012C0"
    },
    {
      "addr": "0x140002440",
      "name": "sub_140002440"
    },
    {
      "addr": "0x140002b80",
      "name": "sub_140002B80"
    },
    {
      "addr": "0x150814086",
      "name": "aImageheight",
      "string": "ImageHeight"
    },
    {
      "addr": "0x1508a03f8",
      "name": "aImagewidth",
      "string": "ImageWidth"
    },
    {
      "addr": "0x1508e0401",
      "name": "aImage",
      "string": "Image"
    },
    {
      "addr": "0x1400012e0",
      "name": "sub_1400012E0"
    },
    {
      "addr": "0x140001290",
      "name": "nullsub_1"
    },
    {
      "addr": "0x140e068c0",
      "name": "sub_140E068C0"
    },
    {
      "addr": "0x140001710",
      "name": "sub_140001710"
    },
    {
      "addr": "0x1508c6608",
      "name": "aType_3",
      "string": "Type"
    },
    {
      "addr": "0x140001fd0",
      "name": "sub_140001FD0"
    },
    {
      "addr": "0x15087b94b",
      "name": "aAnimationexpre",
      "string": "AnimationExpression"
    },
    {
      "addr": "0x1400010e0",
      "name": "sub_1400010E0"
    },
    {
      "addr": "0x1508c5f21",
      "name": "aPiecetype",
      "string": "PieceType"
    },
    {
      "addr": "0x140001dc0",
      "name": "sub_140001DC0"
    },
    {
      "addr": "0x1435575f0",
      "name": "sub_1435575F0"
    },
    {
      "addr": "0x140e01ef0",
      "name": "sub_140E01EF0"
    },
    {
      "addr": "0x140e021a0",
      "name": "sub_140E021A0"
    },
    {
      "addr": "0x140e024e0",
      "name": "sub_140E024E0"
    },
    {
      "addr": "0x140e026b0",
      "name": "sub_140E026B0"
    },
    {
      "addr": "0x140e0af00",
      "name": "sub_140E0AF00"
    },
    {
      "addr": "0x1500c2360",
      "name": "sub_1500C2360"
    },
    {
      "addr": "0x150921c6f",
      "name": "aServer_0",
      "string": "server_"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
