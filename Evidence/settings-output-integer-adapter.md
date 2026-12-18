# Output integer adapter and caller navigation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "integerAdapter": {
    "addr": "0x141035A60",
    "asm": {
      "name": "sub_141035A60",
      "start_ea": "0x141035a60",
      "segment": ".text",
      "lines": [
        {
          "addr": "141035a60",
          "instruction": "mov rcx, [rcx+8]",
          "label": "sub_141035A60"
        },
        {
          "addr": "141035a64",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "141035a67",
          "instruction": "mov rax, [rax+78h]"
        },
        {
          "addr": "141035a6b",
          "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "141035a72",
          "instruction": "lea r8, aVarint64; \"VarInt64\"",
          "refs": [
            {
              "addr": "0x150b2f262",
              "name": "aVarint64",
              "string": "VarInt64"
            }
          ]
        },
        {
          "addr": "141035a79",
          "instruction": "xor r9d, r9d"
        },
        {
          "addr": "141035a7c",
          "instruction": "jmp r10"
        }
      ]
    },
    "instruction_count": 7,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "outputPath": {
    "addr": "0x143F114C0",
    "code": "// Hidden C++ exception states: #wind=12\n_OWORD *__fastcall sub_143F114C0(__int64 a1, _OWORD *a2)\n{\n  _QWORD *v3; // r12\n  __int64 v4; // rax\n  int v5; // r9d\n  __int64 v6; // r8\n  int v7; // edx\n  __int64 v8; // rax\n  __int64 v9; // rsi\n  char v10; // cl\n  __int64 v11; // rax\n  unsigned int v12; // eax\n  __int64 v13; // rcx\n  __int64 v14; // rcx\n  int v15; // ebx\n  int i; // edi\n  __int64 v17; // rdi\n  __int64 v18; // rax\n  __int64 v19; // rsi\n  __int64 v20; // r9\n  void *v21; // rdi\n  __int64 v22; // r14\n  int v23; // edi\n  __int64 v24; // rsi\n  float v25; // xmm0_4\n  unsigned __int64 v26; // rcx\n  float v27; // xmm7_4\n  unsigned __int64 v28; // rdi\n  float v29; // xmm0_4\n  unsigned __int64 v30; // rdx\n  unsigned __int64 v31; // r8\n  __int128 *v32; // rax\n  __int128 *v33; // rcx\n  __int128 *v34; // rcx\n  unsigned __int64 v35; // r13\n  __int64 v36; // rdx\n  __int64 v37; // rcx\n  __int128 *v38; // rdi\n  __int64 v39; // rsi\n  unsigned __int64 v40; // r12\n  __int64 (__fastcall *v41)(); // rax\n  __int64 v42; // rbx\n  __int64 v43; // rax\n  _QWORD *v44; // rbx\n  __int64 v45; // rbx\n  _QWORD *v46; // r15\n  __int64 v47; // rcx\n  _QWORD *v48; // rax\n  _QWORD *v49; // rcx\n  __int64 v50; // rdi\n  __int128 v51; // xmm0\n  unsigned __int64 v52; // rax\n  float v53; // xmm0_4\n  float v54; // xmm1_4\n  __int64 v55; // rdx\n  _QWORD *v56; // rax\n  __int64 v57; // rcx\n  _QWORD *v58; // rdx\n  __int64 *v59; // rcx\n  __int64 v60; // rax\n  __int64 v61; // rbx\n  _QWORD *v62; // rdx\n  __int64 v63; // rsi\n  unsigned __int64 v64; // rax\n  __int64 v65; // rcx\n  __int64 v66; // rcx\n  __int64 v67; // rcx\n  __int64 v68; // rdi\n  __int64 v69; // rax\n  char v70; // bl\n  __int64 v71; // rdx\n  volatile signed __int32 *v72; // rax\n  volatile signed __int32 *v73; // rdi\n  __int64 v74; // rcx\n  __int64 v75; // rcx\n  volatile signed __int32 *v76; // rsi\n  __int64 v77; // rcx\n  __int64 v78; // rcx\n  __int64 v79; // rcx\n  __int64 v80; // rcx\n  __int64 v81; // rdi\n  char v82; // al\n  char v83; // bl\n  _OWORD Src[32]; // [rsp+98h] [rbp-50h] BYREF\n  _BYTE v86[16]; // [rsp+298h] [rbp+1B0h] BYREF\n  __int128 v87; // [rsp+2A8h] [rbp+1C0h] BYREF\n  __int64 (__fastcall **v88)(); // [rsp+2B8h] [rbp+1D0h] BYREF\n  __int64 v89; // [rsp+2C0h] [rbp+1D8h]\n  const char *v90; // [rsp+2F8h] [rbp+210h] BYREF\n  __int64 v91; // [rsp+300h] [rbp+218h]\n  __int128 v92; // [rsp+308h] [rbp+220h]\n  __int64 v93; // [rsp+318h] [rbp+230h]\n  __int64 v94; // [rsp+320h] [rbp+238h]\n  char v95; // [rsp+328h] [rbp+240h]\n  __int64 v96; // [rsp+330h] [rbp+248h]\n  __int64 v97; // [rsp+338h] [rbp+250h] BYREF\n  bool v98; // [rsp+340h] [rbp+258h]\n  __int64 v99; // [rsp+348h] [rbp+260h]\n  _OWORD *v100; // [rsp+350h] [rbp+268h]\n  __int128 v101; // [rsp+358h] [rbp+270h] BYREF\n  unsigned __int64 v102; // [rsp+370h] [rbp+288h] BYREF\n  __int128 v103; // [rsp+378h] [rbp+290h] BYREF\n  __int128 v104; // [rsp+388h] [rbp+2A0h]\n  __int64 v105; // [rsp+398h] [rbp+2B0h]\n  __int128 v106; // [rsp+3B0h] [rbp+2C8h]\n  __int64 v107; // [rsp+3C0h] [rbp+2D8h] BYREF\n  volatile signed __int32 *v108; // [rsp+3C8h] [rbp+2E0h]\n  _QWORD *v109; // [rsp+3D0h] [rbp+2E8h]\n  __int128 v110; // [rsp+3D8h] [rbp+2F0h]\n  float v111; // [rsp+3E8h] [rbp+300h] BYREF\n  _QWORD *v112; // [rsp+3F0h] [rbp+308h] BYREF\n  __int64 v113; // [rsp+3F8h] [rbp+310h]\n  __int128 v114; // [rsp+400h] [rbp+318h]\n  __int64 v115; // [rsp+410h] [rbp+328h]\n  __int64 v116; // [rsp+418h] [rbp+330h]\n  unsigned __int64 v117; // [rsp+420h] [rbp+338h]\n  _QWORD v118[2]; // [rsp+428h] [rbp+340h] BYREF\n  __int128 v119; // [rsp+438h] [rbp+350h] BYREF\n  __int64 v120; // [rsp+448h] [rbp+360h]\n  unsigned __int64 v121; // [rsp+450h] [rbp+368h]\n  __int64 v122; // [rsp+458h] [rbp+370h]\n  __int64 v123; // [rsp+460h] [rbp+378h]\n\n  v123 = -2; /*0x143f114e9*/\n  v3 = *(_QWORD **)(a1 + 8); /*0x143f114f7*/\n  v4 = v3[3]; /*0x143f114fb*/\n  v5 = 3 * *(unsigned __int8 *)(v4 + 68); /*0x143f11504*/\n  v6 = *(_QWORD *)(v4 + 48); /*0x143f11508*/\n  v99 = a1; /*0x143f1150c*/\n  sub_143D8E8E0((unsigned int)Src, *(_QWORD *)(a1 + 16), v6, 0, v5); /*0x143f11523*/\n  v8 = *(_QWORD *)&Src[0]; /*0x143f11528*/\n  v9 = *v3; /*0x143f1152c*/\n  *v3 = *(_QWORD *)&Src[0]; /*0x143f11530*/\n  if ( v9 ) /*0x143f11537*/\n  {\n    sub_143D91030(v9); /*0x143f1153c*/\n    sub_1500BAE10(v9); /*0x143f11549*/\n    v8 = *v3; /*0x143f1154e*/\n  }\n  v10 = *(_BYTE *)(v3[3] + 137LL); /*0x143f11557*/\n  *(_BYTE *)(v8 + 5708) = v10; /*0x143f1155e*/\n  if ( !*(_BYTE *)(v8 + 5709) ) /*0x143f11564*/\n    *(_BYTE *)(v8 + 5709) = v10; /*0x143f1156d*/\n  v11 = v3[3]; /*0x143f11573*/\n  if ( *(_BYTE *)(v11 + 68) == 1 && !*(_BYTE *)(v11 + 137) ) /*0x143f1157e*/\n  {\n    v12 = *(_DWORD *)(v11 + 64); /*0x143f11587*/\n    v13 = *v3; /*0x143f1158e*/\n    v97 = v12; /*0x143f11592*/\n    v98 = (v12 & 0x80000000) == 0; /*0x143f11599*/\n    sub_143D90BD0(v13, &v97); /*0x143f115a7*/\n  }\n  v118[0] = off_150318BA0; /*0x143f115bb*/\n  v118[1] = v3 + 29; /*0x143f115c2*/\n  if ( !*((_BYTE *)v3 + 304) ) /*0x143f115c9*/\n  {\n    v14 = *v3; /*0x143f115db*/\n    v15 = *(_DWORD *)(v3[3] + 60LL); /*0x143f115e4*/\n    if ( v15 ) /*0x143f115e9*/\n    {\n      for ( i = 0; i != v15; ++i ) /*0x143f115f9*/\n      {\n        v86[8] = 0; /*0x143f11600*/\n        sub_143DA5500(v14, i, (unsigned int)v118, 0, (__int64)v86); /*0x143f11614*/\n        v14 = *v3; /*0x143f1161b*/\n      }\n    }\n    if ( *(_BYTE *)(v14 + 4587) == 1 ) /*0x143f1162a*/\n    {\n      v17 = v14; /*0x143f1163a*/\n      v18 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(v14 + 80) + 680LL))(*(_QWORD *)(v14 + 80)); /*0x143f11640*/\n      v19 = v17; /*0x143f1164d*/\n      LOBYTE(v20) = 1; /*0x143f11656*/\n      sub_143D9F6F0(v17, v118, v18, v20); /*0x143f11659*/\n    }\n    else\n    {\n      v19 = v14; /*0x143f11660*/\n      v21 = (void *)(v14 + 576); /*0x143f11663*/\n      LOBYTE(v7) = -1; /*0x143f11677*/\n      memset(Src, v7, sizeof(Src)); /*0x143f11679*/\n      sub_141033970(v118, Src, 512); /*0x143f1168e*/\n      memcpy(v21, Src, 0x200u); /*0x143f1169f*/\n    }\n    sub_143D9E260(v19); /*0x143f116aa*/\n  }\n  if ( !v3[1] || *(_BYTE *)(v3[3] + 137LL) != 1 ) /*0x143f116c7*/\n    goto LABEL_145; /*0x143f116c7*/\n  v100 = a2; /*0x143f116cd*/\n  v22 = *(_QWORD *)(*v3 + 552LL); /*0x143f116dc*/\n  v23 = (*(__int16 *)(*(_QWORD *)(*v3 + 88LL) + 202LL) >> 4) - (*(__int16 *)(*(_QWORD *)(*v3 + 88LL) + 200LL) >> 4); /*0x143f116f7*/\n  if ( (__int16)((*(__int16 *)(*(_QWORD *)(*v3 + 88LL) + 202LL) >> 4) /*0x143f1170e*/\n               - (*(__int16 *)(*(_QWORD *)(*v3 + 88LL) + 200LL) >> 4)) >= (__int16)(20165\n                                                                                  * ((unsigned int)(*(_DWORD *)(*v3 + 560LL)\n                                                                                                  - v22) >> 3)) )\n    LOWORD(v23) = 20165 * ((unsigned int)(*(_DWORD *)(*v3 + 560LL) - v22) >> 3); /*0x143f1170e*/\n  v24 = (__int16)v23; /*0x143f11711*/\n  LODWORD(Src[0]) = 0; /*0x143f11715*/\n  sub_1408AB0E0(&v111, Src, &v102); /*0x143f1172e*/\n  if ( (v23 & 0x8000u) != 0 ) /*0x143f11736*/\n  {\n    v26 = ((unsigned __int64)(__int16)v23 >> 1) | v23 & 1; /*0x143f1174c*/\n    v25 = (float)(int)v26 + (float)(int)v26; /*0x143f11754*/\n  }\n  else\n  {\n    v25 = (float)(__int16)v23; /*0x143f1173b*/\n  }\n  v27 = v111; /*0x143f11758*/\n  v28 = (unsigned int)(int)ceilf(v25 / v111); /*0x143f11789*/\n  if ( v113 < 0 ) /*0x143f11796*/\n    v29 = (float)(int)(((unsigned __int64)v113 >> 1) | v113 & 1) /*0x143f117b6*/\n        + (float)(int)(((unsigned __int64)v113 >> 1) | v113 & 1);\n  else\n    v29 = (float)(int)v113; /*0x143f1179b*/\n  v30 = (unsigned int)(int)ceilf(v29 / v27); /*0x143f117db*/\n  if ( v28 > v30 ) /*0x143f117e1*/\n    v30 = v28; /*0x143f117e1*/\n  if ( v30 > v117 ) /*0x143f117ec*/\n    sub_14275EC30(&v111); /*0x143f117f5*/\n  v119 = 0; /*0x143f117fe*/\n  v120 = 0; /*0x143f11805*/\n  v121 = 15; /*0x143f11810*/\n  v122 = v22 + 104 * v24; /*0x143f11822*/\n  v109 = v3; /*0x143f11829*/\n  while ( v22 != v122 ) /*0x143f11850*/\n  {\n    v120 = 0; /*0x143f11856*/\n    v32 = &v119; /*0x143f11869*/\n    if ( v121 >= 0x10 ) /*0x143f11870*/\n      v32 = (__int128 *)v119; /*0x143f11872*/\n    *(_BYTE *)v32 = 0; /*0x143f11879*/\n    v33 = &v119; /*0x143f1188b*/\n    if ( v121 >= 0x10 ) /*0x143f11892*/\n      v33 = (__int128 *)v119; /*0x143f11894*/\n    *(_OWORD *)((char *)Src + 8) = 0; /*0x143f1189f*/\n    *((_QWORD *)&Src[1] + 1) = 0; /*0x143f118a2*/\n    *(_QWORD *)&Src[2] = 15; /*0x143f118aa*/\n    *((_QWORD *)&Src[2] + 1) = v33; /*0x143f118b2*/\n    Src[3] = (unsigned __int64)v120; /*0x143f118b6*/\n    LOBYTE(Src[4]) = 0; /*0x143f118c2*/\n    *(_QWORD *)&Src[0] = &off_15031CD20; /*0x143f118cd*/\n    *((_QWORD *)&Src[4] + 1) = &v119; /*0x143f118d8*/\n    v90 = (const char *)off_150318C00; /*0x143f118e3*/\n    v91 = (__int64)Src; /*0x143f118ee*/\n    LOBYTE(v31) = 1; /*0x143f118ff*/\n    sub_14713A030(v22, &v90, v31); /*0x143f11902*/\n    v34 = &v119; /*0x143f11910*/\n    if ( v121 >= 0x10 ) /*0x143f11917*/\n      v34 = (__int128 *)v119; /*0x143f11919*/\n    v35 = sub_140B97A90(v34, v120, 0); /*0x143f11930*/\n    if ( (unsigned __int8)sub_1423A5E80(v109[1], v35) ) /*0x143f11941*/\n      goto LABEL_99; /*0x143f11949*/\n    v102 = v35; /*0x143f1194f*/\n    v104 = 0; /*0x143f1195d*/\n    v103 = 0; /*0x143f11961*/\n    v38 = &v119; /*0x143f1196c*/\n    if ( v121 >= 0x10 ) /*0x143f11973*/\n      v38 = (__int128 *)v119; /*0x143f11975*/\n    v39 = v120; /*0x143f1197c*/\n    if ( v120 < 0 ) /*0x143f11986*/\n      unknown_libname_5(v37, v36); /*0x143f12307*/\n    if ( (unsigned __int64)v120 > 0xF ) /*0x143f11990*/\n    {\n      v40 = 22; /*0x143f119cb*/\n      if ( (v120 | 0xFuLL) >= 0x17 ) /*0x143f119d1*/\n        v40 = v120 | 0xF; /*0x143f119d1*/\n      v41 = (*off_1538E3BF8[0])[1]; /*0x143f119df*/\n      if ( (v120 | 0xFuLL) < 0xFFF ) /*0x143f119ea*/\n      {\n        v44 = (_QWORD *)((__int64 (__fastcall *)(__int64 (__fastcall ***)(), unsigned __int64))v41)( /*0x143f11a27*/\n                          off_1538E3BF8[0],\n                          v40 + 1);\n        if ( !v44 ) /*0x143f11a2d*/\n        {\n          sub_141320A60(v40 + 1); /*0x143f11e8c*/\n          v44 = nullptr; /*0x143f11e92*/\n        }\n      }\n      else\n      {\n        v42 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), unsigned __int64))v41)(off_1538E3BF8[0], v40 + 40); /*0x143f119fb*/\n        if ( !v42 ) /*0x143f11a01*/\n          sub_141320A60(v40 + 40); /*0x143f11e7e*/\n        v43 = v42; /*0x143f11a07*/\n        v44 = (_QWORD *)((v42 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x143f11a0e*/\n        *(v44 - 1) = v43; /*0x143f11a12*/\n      }\n      *(_QWORD *)&v103 = v44; /*0x143f11a33*/\n      *(_QWORD *)&v104 = v39; /*0x143f11a3a*/\n      *((_QWORD *)&v104 + 1) = v40; /*0x143f11a41*/\n      memcpy(v44, v38, v39 + 1); /*0x143f11a54*/\n    }\n    else\n    {\n      *(_QWORD *)&v104 = v120; /*0x143f11992*/\n      *((_QWORD *)&v104 + 1) = 15; /*0x143f11999*/\n      v103 = *v38; /*0x143f119a7*/\n      v40 = 15; /*0x143f119aa*/\n    }\n    v31 = 0x100000001B3LL /*0x143f11ad1*/\n        * ((0x100000001B3LL\n          * ((0x100000001B3LL\n            * ((0x100000001B3LL * ((0x100000001B3LL * ((unsigned __int8)v35 ^ 0xCBF29CE484222325uLL)) ^ BYTE1(v35)))\n             ^ BYTE2(v35)))\n           ^ BYTE3(v35)))\n         ^ BYTE4(v35));\n    v45 = 0x100000001B3LL * (HIBYTE(v35) ^ (0x100000001B3LL * ((0x100000001B3LL * (v31 ^ BYTE5(v35))) ^ BYTE6(v35)))); /*0x143f11aec*/\n    v46 = v112; /*0x143f11afa*/\n    v47 = 16 * (v45 & v116); /*0x143f11b08*/\n    v48 = *(_QWORD **)(v114 + v47 + 8); /*0x143f11b0c*/\n    if ( v48 == v112 ) /*0x143f11b14*/\n      goto LABEL_63; /*0x143f11b14*/\n    if ( v35 != v48[2] ) /*0x143f11b1a*/\n    {\n      v49 = *(_QWORD **)(v114 + v47); /*0x143f11b1c*/\n      while ( v48 != v49 ) /*0x143f11b23*/\n      {\n        v48 = (_QWORD *)v48[1]; /*0x143f11b25*/\n        if ( v35 == v48[2] ) /*0x143f11b2d*/\n          goto LABEL_60; /*0x143f11b2d*/\n      }\n      v46 = v48; /*0x143f11b3f*/\nLABEL_63:\n      if ( v113 == 0x492492492492492LL ) /*0x143f11b53*/\n        std::_Xlength_error(\"unordered_map/set too long\"); /*0x143f1232e*/\n      v88 = (__int64 (__fastcall **)())&v112; /*0x143f11b60*/\n      v50 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x143f11b81*/\n              off_1538E3BF8[0],\n              56);\n      if ( !v50 ) /*0x143f11b87*/\n        sub_141320A60(56); /*0x143f11e70*/\n      v89 = v50; /*0x143f11b8d*/\n      *(_QWORD *)(v50 + 16) = v35; /*0x143f11b94*/\n      v51 = v103; /*0x143f11b9f*/\n      *(_OWORD *)(v50 + 40) = v104; /*0x143f11ba6*/\n      *(_OWORD *)(v50 + 24) = v51; /*0x143f11baa*/\n      *(_QWORD *)&v104 = 0; /*0x143f11bae*/\n      *((_QWORD *)&v104 + 1) = 15; /*0x143f11bb9*/\n      LOBYTE(v103) = 0; /*0x143f11bc4*/\n      v52 = v113 + 1; /*0x143f11bd2*/\n      if ( v113 + 1 < 0 ) /*0x143f11bd5*/\n        v53 = (float)(int)((v52 >> 1) | v52 & 1) + (float)(int)((v52 >> 1) | v52 & 1); /*0x143f11bf5*/\n      else\n        v53 = (float)(int)v52; /*0x143f11bda*/\n      if ( (v117 & 0x8000000000000000uLL) != 0LL ) /*0x143f11c03*/\n        v54 = (float)(int)((v117 >> 1) | v117 & 1) + (float)(int)((v117 >> 1) | v117 & 1); /*0x143f11c25*/\n      else\n        v54 = (float)(int)v117; /*0x143f11c08*/\n      if ( (float)(v53 / v54) > v111 ) /*0x143f11c3b*/\n      {\n        ceilf(v53 / v111); /*0x143f11c45*/\n        sub_14275EC30(&v111); /*0x143f11c9e*/\n        v46 = v112; /*0x143f11cae*/\n        v31 = v114; /*0x143f11cb5*/\n        v55 = 16 * (v45 & v116); /*0x143f11cbc*/\n        v56 = *(_QWORD **)(v114 + v55 + 8); /*0x143f11cc0*/\n        if ( v56 != v112 ) /*0x143f11cc8*/\n        {\n          v57 = *(_QWORD *)(v50 + 16); /*0x143f11cca*/\n          if ( v57 == v56[2] ) /*0x143f11cd2*/\n          {\nLABEL_78:\n            v46 = (_QWORD *)*v56; /*0x143f11cef*/\n          }\n          else\n          {\n            v58 = *(_QWORD **)(v114 + v55); /*0x143f11cd4*/\n            while ( v56 != v58 ) /*0x143f11ce3*/\n            {\n              v56 = (_QWORD *)v56[1]; /*0x143f11ce5*/\n              if ( v57 == v56[2] ) /*0x143f11ced*/\n                goto LABEL_78; /*0x143f11ced*/\n            }\n            v46 = v56; /*0x143f11cf4*/\n          }\n        }\n      }\n      v89 = 0; /*0x143f11d00*/\n      v59 = (__int64 *)v46[1]; /*0x143f11d0b*/\n      ++v113; /*0x143f11d0f*/\n      *(_QWORD *)v50 = v46; /*0x143f11d16*/\n      *(_QWORD *)(v50 + 8) = v59; /*0x143f11d19*/\n      *v59 = v50; /*0x143f11d1d*/\n      v46[1] = v50; /*0x143f11d20*/\n      v60 = v114; /*0x143f11d24*/\n      v61 = 16 * (v116 & v45); /*0x143f11d32*/\n      v62 = *(_QWORD **)(v114 + v61); /*0x143f11d36*/\n      if ( v62 != v112 ) /*0x143f11d41*/\n      {\n        if ( v62 == v46 ) /*0x143f11d46*/\n        {\n          *(_QWORD *)(v114 + v61) = v50; /*0x143f11d5c*/\n        }\n        else if ( *(__int64 **)(v114 + v61 + 8) == v59 ) /*0x143f11d4d*/\n        {\nLABEL_85:\n          *(_QWORD *)(v60 + v61 + 8) = v50; /*0x143f11d55*/\n        }\n        v63 = v89; /*0x143f11d60*/\n        if ( v89 ) /*0x143f11d6a*/\n        {\n          v64 = *(_QWORD *)(v89 + 48); /*0x143f11d6c*/\n          if ( v64 >= 0x10 ) /*0x143f11d74*/\n          {\n            v65 = *(_QWORD *)(v89 + 24); /*0x143f11d76*/\n            if ( v64 + 1 >= 0x1000 ) /*0x143f11d85*/\n            {\n              if ( (unsigned __int64)(v65 - 8 - *(_QWORD *)(v65 - 8)) >= 0x20 ) /*0x143f11d96*/\n                goto LABEL_150; /*0x143f11d96*/\n              v65 = *(_QWORD *)(v65 - 8); /*0x143f11da3*/\n            }\n            sub_1500BAE10(v65); /*0x143f11da6*/\n          }\n          *(_QWORD *)(v63 + 40) = 0; /*0x143f11dab*/\n          *(_QWORD *)(v63 + 48) = 15; /*0x143f11db3*/\n          *(_BYTE *)(v63 + 24) = 0; /*0x143f11dbb*/\n          sub_1500BAE10(v63); /*0x143f11dc7*/\n        }\n        v40 = *((_QWORD *)&v104 + 1); /*0x143f11dcc*/\n        if ( *((_QWORD *)&v104 + 1) < 0x10u ) /*0x143f11dd7*/\n          goto LABEL_99; /*0x143f11dd7*/\n        goto LABEL_95; /*0x143f11dd7*/\n      }\n      *(_QWORD *)(v114 + v61) = v50; /*0x143f11d51*/\n      goto LABEL_85; /*0x143f11d51*/\n    }\nLABEL_60:\n    if ( v40 < 0x10 ) /*0x143f11b34*/\n      goto LABEL_99; /*0x143f11b34*/\nLABEL_95:\n    v66 = v103; /*0x143f11dd9*/\n    if ( v40 + 1 >= 0x1000 ) /*0x143f11dec*/\n    {\n      if ( (unsigned __int64)(v103 - 8 - *(_QWORD *)(v103 - 8)) >= 0x20 ) /*0x143f11dfd*/\n        goto LABEL_150; /*0x143f11dfd*/\n      v66 = *(_QWORD *)(v103 - 8); /*0x143f11e0a*/\n    }\n    sub_1500BAE10(v66); /*0x143f11e0d*/\nLABEL_99:\n    *(_QWORD *)&Src[0] = &off_150286938; /*0x143f11e12*/\n    v3 = v109; /*0x143f11e25*/\n    if ( *(_QWORD *)&Src[2] >= 0x10u ) /*0x143f11e2c*/\n    {\n      v67 = *((_QWORD *)&Src[0] + 1); /*0x143f11e32*/\n      if ( (unsigned __int64)(*(_QWORD *)&Src[2] + 1LL) >= 0x1000 ) /*0x143f11e41*/\n      {\n        if ( (unsigned __int64)(*((_QWORD *)&Src[0] + 1) - 8LL - *(_QWORD *)(*((_QWORD *)&Src[0] + 1) - 8LL)) >= 0x20 ) /*0x143f11e56*/\n          goto LABEL_150; /*0x143f11e56*/\n        v67 = *(_QWORD *)(*((_QWORD *)&Src[0] + 1) - 8LL); /*0x143f11e63*/\n      }\n      sub_1500BAE10(v67); /*0x143f11840*/\n    }\n    v22 += 104; /*0x143f11845*/\n  }\n  v90 = \"handle ClientCacheMissResponsePacket\"; /*0x143f11ea0*/\n  v91 = 36; /*0x143f11ea7*/\n  v92 = 0; /*0x143f11eb5*/\n  v93 = 0; /*0x143f11ebc*/\n  v95 = 0; /*0x143f11ec7*/\n  v96 = 0; /*0x143f11ece*/\n  v94 = -4294967286LL; /*0x143f11ee3*/\n  v68 = *(_QWORD *)(*(_QWORD *)(v99 + 16) + 440LL); /*0x143f11ef5*/\n  sub_1413E69D0(&v102, &v111); /*0x143f11f0a*/\n  v106 = 0; /*0x143f11f10*/\n  v69 = v3[2]; /*0x143f11f17*/\n  a2 = v100; /*0x143f11f1f*/\n  if ( v69 ) /*0x143f11f26*/\n  {\n    *(_QWORD *)&v106 = v3[1]; /*0x143f11f2d*/\n    *((_QWORD *)&v106 + 1) = v69; /*0x143f11f34*/\n    _InterlockedIncrement((volatile signed __int32 *)(v69 + 12)); /*0x143f11f3b*/\n  }\n  v110 = 0; /*0x143f11f42*/\n  v70 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v68 + 72LL))(v68); /*0x143f11f5a*/\n  sub_1413E69D0(Src, &v102); /*0x143f11f67*/\n  Src[4] = v106; /*0x143f11f7b*/\n  v106 = 0; /*0x143f11f82*/\n  v89 = 0; /*0x143f11f85*/\n  v88 = off_15045CD30; /*0x143f11f97*/\n  v122 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 80); /*0x143f11fb7*/\n  if ( !v122 ) /*0x143f11fc6*/\n    sub_141320A60(80); /*0x143f122fc*/\n  sub_1413E69D0(v122, Src); /*0x143f11fd7*/\n  v71 = v122; /*0x143f11fe5*/\n  *(_OWORD *)(v122 + 64) = Src[4]; /*0x143f11fec*/\n  Src[4] = 0; /*0x143f11ff8*/\n  v89 = v71; /*0x143f11ffb*/\n  v87 = v110; /*0x143f12009*/\n  v110 = 0; /*0x143f12010*/\n  sub_1408D8660((unsigned int)&v107, v68, (unsigned int)&v90, (unsigned int)&v87, v70, (__int64)&v88); /*0x143f1203f*/\n  v101 = 0; /*0x143f12045*/\n  if ( v108 ) /*0x143f12056*/\n  {\n    _InterlockedIncrement(v108 + 2); /*0x143f12058*/\n    v72 = v108; /*0x143f1205c*/\n  }\n  else\n  {\n    v72 = nullptr; /*0x143f12065*/\n  }\n  *(_QWORD *)&v101 = v107; /*0x143f1206e*/\n  *((_QWORD *)&v101 + 1) = v72; /*0x143f12075*/\n  sub_14110A7C0(v68, &v101); /*0x143f12086*/\n  v73 = v108; /*0x143f1208c*/\n  v74 = *((_QWORD *)&Src[4] + 1); /*0x143f12093*/\n  if ( *((_QWORD *)&Src[4] + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&Src[4] + 1) + 12LL)) ) /*0x143f1209c*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v74 + 8LL))(v74); /*0x143f120a9*/\n  v75 = *((_QWORD *)&Src[1] + 1); /*0x143f120af*/\n  if ( !*((_QWORD *)&Src[1] + 1) ) /*0x143f120b6*/\n    goto LABEL_118; /*0x143f120b6*/\n  if ( *((_QWORD *)&Src[2] + 1) - *((_QWORD *)&Src[1] + 1) < 0x1000u ) /*0x143f120c6*/\n    goto LABEL_117; /*0x143f120c6*/\n  if ( (unsigned __int64)(*((_QWORD *)&Src[1] + 1) - 8LL - *(_QWORD *)(*((_QWORD *)&Src[1] + 1) - 8LL)) >= 0x20 ) /*0x143f120d7*/\n    goto LABEL_150; /*0x143f120d7*/\n  v75 = *(_QWORD *)(*((_QWORD *)&Src[1] + 1) - 8LL); /*0x143f120e1*/\nLABEL_117:\n  sub_1500BAE10(v75); /*0x143f120e4*/\n  *(_OWORD *)((char *)&Src[1] + 8) = 0; /*0x143f120f0*/\n  *((_QWORD *)&Src[2] + 1) = 0; /*0x143f120f3*/\nLABEL_118:\n  sub_1408AA5E0((char *)Src + 8); /*0x143f120fb*/\n  v76 = *((volatile signed __int32 **)&v110 + 1); /*0x143f12104*/\n  if ( *((_QWORD *)&v110 + 1) ) /*0x143f1210e*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v110 + 1) + 8LL)) ) /*0x143f12110*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v76)(v76); /*0x143f1211f*/\n      if ( !_InterlockedDecrement(v76 + 3) ) /*0x143f12125*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v76 + 8LL))(v76); /*0x143f12135*/\n    }\n  }\n  if ( v73 ) /*0x143f1213e*/\n  {\n    if ( !_InterlockedDecrement(v73 + 2) ) /*0x143f12140*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v73)(v73); /*0x143f1214f*/\n      if ( !_InterlockedDecrement(v73 + 3) ) /*0x143f12155*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v73 + 8LL))(v73); /*0x143f12165*/\n    }\n  }\n  v77 = *((_QWORD *)&v106 + 1); /*0x143f1216b*/\n  if ( *((_QWORD *)&v106 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v106 + 1) + 12LL)) ) /*0x143f12177*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v77 + 8LL))(v77); /*0x143f12184*/\n  v78 = v104; /*0x143f1218a*/\n  if ( !(_QWORD)v104 ) /*0x143f12194*/\n    goto LABEL_134; /*0x143f12194*/\n  if ( (unsigned __int64)(v105 - v104) < 0x1000 ) /*0x143f121a7*/\n    goto LABEL_133; /*0x143f121a7*/\n  if ( (unsigned __int64)(v104 - 8 - *(_QWORD *)(v104 - 8)) >= 0x20 ) /*0x143f121b8*/\n    goto LABEL_150; /*0x143f121b8*/\n  v78 = *(_QWORD *)(v104 - 8); /*0x143f121c2*/\nLABEL_133:\n  sub_1500BAE10(v78); /*0x143f121c5*/\n  v104 = 0; /*0x143f121d4*/\n  v105 = 0; /*0x143f121d7*/\nLABEL_134:\n  sub_1408AA5E0(&v103); /*0x143f121df*/\n  if ( v121 < 0x10 ) /*0x143f121f6*/\n    goto LABEL_139; /*0x143f121f6*/\n  v79 = v119; /*0x143f121f8*/\n  if ( v121 + 1 < 0x1000 ) /*0x143f1220a*/\n    goto LABEL_138; /*0x143f1220a*/\n  if ( (unsigned __int64)(v119 - 8 - *(_QWORD *)(v119 - 8)) >= 0x20 ) /*0x143f1221b*/\n    goto LABEL_150; /*0x143f1221b*/\n  v79 = *(_QWORD *)(v119 - 8); /*0x143f12228*/\nLABEL_138:\n  sub_1500BAE10(v79); /*0x143f1222b*/\nLABEL_139:\n  v80 = v114; /*0x143f12230*/\n  if ( !(_QWORD)v114 ) /*0x143f1223a*/\n    goto LABEL_144; /*0x143f1223a*/\n  if ( (unsigned __int64)(v115 - v114) < 0x1000 ) /*0x143f1224d*/\n    goto LABEL_143; /*0x143f1224d*/\n  if ( (unsigned __int64)(v114 - 8 - *(_QWORD *)(v114 - 8)) >= 0x20 ) /*0x143f1225e*/\nLABEL_150:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x143f1230d*/\n  v80 = *(_QWORD *)(v114 - 8); /*0x143f12268*/\nLABEL_143:\n  sub_1500BAE10(v80); /*0x143f1226b*/\n  v114 = 0; /*0x143f1227a*/\n  v115 = 0; /*0x143f1227d*/\nLABEL_144:\n  sub_1408AA5E0(&v112); /*0x143f12285*/\nLABEL_145:\n  v81 = *v3; /*0x143f12291*/\n  v82 = sub_1410333F0(v118); /*0x143f1229c*/\n  if ( v82 ) /*0x143f122a3*/\n  {\n    v83 = v82; /*0x143f122a5*/\n    do /*0x143f122c5*/\n    {\n      *(_BYTE *)(v81 + (unsigned __int8)sub_1410333F0(v118) + 4329) = 1; /*0x143f122bb*/\n      --v83; /*0x143f122c3*/\n    }\n    while ( v83 ); /*0x143f122c5*/\n  }\n  *a2 = xmmword_1539AF368; /*0x143f122ce*/\n  return a2; /*0x143f122d5*/\n}",
    "refs": [
      {
        "addr": "0x143d8e8e0",
        "name": "sub_143D8E8E0"
      },
      {
        "addr": "0x143d91030",
        "name": "sub_143D91030"
      },
      {
        "addr": "0x1500bae10",
        "name": "sub_1500BAE10"
      },
      {
        "addr": "0x143d90bd0",
        "name": "sub_143D90BD0"
      },
      {
        "addr": "0x150318ba0",
        "name": "off_150318BA0"
      },
      {
        "addr": "0x143da5500",
        "name": "sub_143DA5500"
      },
      {
        "addr": "0x143d9f6f0",
        "name": "sub_143D9F6F0"
      },
      {
        "addr": "0x1500cbf40",
        "name": "memset"
      },
      {
        "addr": "0x141033970",
        "name": "sub_141033970"
      },
      {
        "addr": "0x1500cbf30",
        "name": "memcpy"
      },
      {
        "addr": "0x143d9e260",
        "name": "sub_143D9E260"
      },
      {
        "addr": "0x1408ab0e0",
        "name": "sub_1408AB0E0"
      },
      {
        "addr": "0x1500cc220",
        "name": "ceilf"
      },
      {
        "addr": "0x14275ec30",
        "name": "sub_14275EC30"
      },
      {
        "addr": "0x15031cd20",
        "name": "off_15031CD20"
      },
      {
        "addr": "0x150318c00",
        "name": "off_150318C00"
      },
      {
        "addr": "0x14713a030",
        "name": "sub_14713A030"
      },
      {
        "addr": "0x140b97a90",
        "name": "sub_140B97A90"
      },
      {
        "addr": "0x1423a5e80",
        "name": "sub_1423A5E80"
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
        "addr": "0x1500ca8e0",
        "name": "?_Xlength_error@std@@YAXPEBD@Z"
      },
      {
        "addr": "0x1508a5598",
        "name": "aUnorderedMapSe",
        "string": "unordered_map/set too long"
      },
      {
        "addr": "0x150286938",
        "name": "off_150286938"
      },
      {
        "addr": "0x1508180ce",
        "name": "aHandleClientca",
        "string": "handle ClientCacheMissResponsePacket"
      },
      {
        "addr": "0x1413e69d0",
        "name": "sub_1413E69D0"
      },
      {
        "addr": "0x15045cd30",
        "name": "off_15045CD30"
      },
      {
        "addr": "0x1408d8660",
        "name": "sub_1408D8660"
      },
      {
        "addr": "0x14110a7c0",
        "name": "sub_14110A7C0"
      },
      {
        "addr": "0x1408aa5e0",
        "name": "sub_1408AA5E0"
      },
      {
        "addr": "0x150cce8d0",
        "name": "_invoke_watson"
      },
      {
        "addr": "0x1410333f0",
        "name": "sub_1410333F0"
      },
      {
        "addr": "0x1539af368",
        "name": "xmmword_1539AF368"
      }
    ]
  }
}
```
