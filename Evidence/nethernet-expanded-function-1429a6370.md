# NetherNet function 0x1429A6370

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429A6370",
  "code": "// Hidden C++ exception states: #wind=14\nvoid __fastcall sub_1429A6370(_QWORD **a1, __int64 a2, unsigned __int16 **a3)\n{\n  unsigned __int64 v3; // rbx\n  unsigned __int16 *v4; // r13\n  _QWORD *v5; // rsi\n  unsigned __int16 *v6; // rdi\n  __int64 perf_frequency; // r14\n  __int64 perf_counter; // rax\n  __int64 v9; // rax\n  __int128 v10; // xmm3\n  __int64 v11; // rax\n  __int64 v12; // rbx\n  __int128 v13; // xmm0\n  __int64 v14; // rbx\n  __int64 v15; // rax\n  __int64 v16; // rax\n  __int64 v17; // rdx\n  __int64 v18; // rt2\n  __int64 v19; // rcx\n  __int64 v20; // rax\n  __int64 v21; // rax\n  unsigned __int16 v22; // r8\n  __int64 v23; // r12\n  __int64 v24; // r14\n  const char *v25; // r11\n  unsigned __int64 v26; // r15\n  __int64 v27; // rcx\n  const char *v28; // rdx\n  __int64 v29; // rbx\n  __int64 v30; // rax\n  __int64 v31; // r9\n  __int64 v32; // rax\n  __int64 v33; // rdx\n  __int64 v34; // rt2\n  __int64 v35; // rcx\n  __int64 v36; // rax\n  __int64 v37; // r9\n  __m512i *v38; // r9\n  __int128 v39; // xmm2\n  __int64 v40; // rax\n  __int64 v41; // r15\n  char v42; // bl\n  const char *v43; // rcx\n  __int128 v44; // xmm1\n  _QWORD *v45; // r11\n  __int64 **v46; // rdx\n  __int64 *v47; // rcx\n  __int64 v48; // r8\n  _QWORD *v49; // r14\n  __int64 v50; // r9\n  __int64 *v51; // rax\n  char v52; // r9\n  __int64 *v53; // r8\n  __int64 *v54; // r14\n  __int64 *v55; // r8\n  __int64 *v56; // r9\n  __int64 *v57; // r8\n  __int64 *v58; // r9\n  __int64 *v59; // r8\n  __int64 v60; // rdx\n  __int64 **v61; // rdx\n  __int64 *v62; // rax\n  __int64 **v63; // rdx\n  __int64 *v64; // r9\n  __int64 *v65; // r10\n  __int64 *v66; // r9\n  __int64 *v67; // r10\n  char v68; // dl\n  __int64 *v69; // rdx\n  __int64 *v70; // r8\n  _QWORD *v71; // r8\n  __int64 v72; // r9\n  _QWORD *v73; // r9\n  __int64 *v74; // r8\n  __int64 v75; // r9\n  __int64 **v76; // r9\n  __int64 v77; // r9\n  char v78; // r10\n  char v79; // r10\n  __int64 *v80; // r9\n  __int64 v81; // r10\n  __int64 **v82; // r10\n  __int64 v83; // r11\n  __int64 v84; // r9\n  __int64 v85; // r10\n  _QWORD *v86; // r10\n  __int64 v87; // r11\n  __int64 *v88; // r8\n  __int64 v89; // r9\n  __int64 **v90; // r9\n  __int64 v91; // r10\n  __int64 v92; // r9\n  __int64 **v93; // r9\n  __int64 v94; // r10\n  __int64 v95; // rax\n  __int16 v96; // ax\n  __int64 v97; // rax\n  __int64 v98; // rax\n  char v99; // al\n  const char *v100; // rax\n  unsigned __int64 v101; // rcx\n  __int64 v102; // rdx\n  __int64 v103; // r14\n  unsigned __int64 v104; // rcx\n  __int64 v105; // rdx\n  __int64 v106; // r14\n  __int128 v107; // xmm0\n  __int128 v108; // xmm1\n  _BYTE v109[32]; // [rsp+90h] [rbp-48h] BYREF\n  __int64 v110; // [rsp+B0h] [rbp-28h] BYREF\n  char v111; // [rsp+C0h] [rbp-18h]\n  __int64 v112; // [rsp+C8h] [rbp-10h] BYREF\n  char v113; // [rsp+D8h] [rbp+0h]\n  __int64 v114; // [rsp+E0h] [rbp+8h] BYREF\n  char v115; // [rsp+F0h] [rbp+18h]\n  __int64 v116; // [rsp+F8h] [rbp+20h] BYREF\n  char v117; // [rsp+108h] [rbp+30h]\n  unsigned __int64 v118; // [rsp+110h] [rbp+38h] BYREF\n  __int64 v119; // [rsp+118h] [rbp+40h]\n  __int64 v120; // [rsp+120h] [rbp+48h]\n  __int128 v121; // [rsp+128h] [rbp+50h] BYREF\n  _OWORD v122[2]; // [rsp+138h] [rbp+60h]\n  __m256i v123; // [rsp+158h] [rbp+80h] BYREF\n  __int64 v124; // [rsp+178h] [rbp+A0h] BYREF\n  const char *v125; // [rsp+180h] [rbp+A8h] BYREF\n  __int64 v126; // [rsp+188h] [rbp+B0h]\n  char v127; // [rsp+190h] [rbp+B8h]\n  char v128; // [rsp+198h] [rbp+C0h]\n  __int64 v129; // [rsp+1A0h] [rbp+C8h]\n  char v130; // [rsp+1B0h] [rbp+D8h]\n  __m512i v131; // [rsp+1B8h] [rbp+E0h] BYREF\n  __int128 v132; // [rsp+1F8h] [rbp+120h]\n  __int128 v133; // [rsp+208h] [rbp+130h]\n  __int64 v134; // [rsp+218h] [rbp+140h]\n  char v135; // [rsp+220h] [rbp+148h]\n  char v136; // [rsp+228h] [rbp+150h]\n  __m512i v137; // [rsp+230h] [rbp+158h] BYREF\n  __int128 v138; // [rsp+270h] [rbp+198h]\n  __int128 v139; // [rsp+280h] [rbp+1A8h]\n  __int64 v140; // [rsp+290h] [rbp+1B8h]\n  char v141; // [rsp+298h] [rbp+1C0h]\n  unsigned __int128 v142; // [rsp+2A0h] [rbp+1C8h]\n  __int64 v143; // [rsp+2B0h] [rbp+1D8h]\n  __m512i v144; // [rsp+2B8h] [rbp+1E0h] BYREF\n  __int128 v145; // [rsp+2F8h] [rbp+220h]\n  __int128 v146; // [rsp+308h] [rbp+230h] BYREF\n  __int64 v147; // [rsp+318h] [rbp+240h]\n  char v148; // [rsp+320h] [rbp+248h]\n  const char *v149; // [rsp+330h] [rbp+258h]\n  __int64 v150; // [rsp+338h] [rbp+260h]\n  __int64 v151; // [rsp+340h] [rbp+268h]\n\n  v151 = -2; /*0x1429a6392*/\n  v3 = (unsigned __int64)a3[1]; /*0x1429a639d*/\n  if ( v3 < 0x14 ) /*0x1429a63a5*/\n    return; /*0x1429a63a5*/\n  v4 = *a3; /*0x1429a63ab*/\n  if ( v3 < **a3 ) /*0x1429a63b6*/\n    return; /*0x1429a63b6*/\n  v5 = *a1; /*0x1429a63bc*/\n  if ( *(_QWORD *)(v4 + 6) < 2u )\n  {\n    v6 = a3[4]; /*0x1429a6439*/\n    switch ( v4[1] )\n    {\n      case 0u:\n        v144.m512i_i64[3] = 0; /*0x1429a65fa*/\n        v144.m512i_i64[0] = *(_QWORD *)(v4 + 2); /*0x1429a6609*/\n        v144.m512i_i8[16] = 1; /*0x1429a6610*/\n        v12 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429a6631*/\n                off_1538E3BF8[0],\n                80);\n        if ( !v12 ) /*0x1429a6637*/\n          sub_141320A60(80); /*0x1429a7827*/\n        v150 = v12; /*0x1429a6643*/\n        sub_14006F440(v12, v6); /*0x1429a664a*/\n        v131.m512i_i64[2] = v144.m512i_i64[2]; /*0x1429a665e*/\n        *(_OWORD *)v131.m512i_i8 = *(_OWORD *)v144.m512i_i8; /*0x1429a666c*/\n        v144.m512i_i64[3] = 0; /*0x1429a6673*/\n        v131.m512i_i64[3] = v150; /*0x1429a6685*/\n        v135 = 3; /*0x1429a668c*/\n        sub_1409151A0(v5 + 63, &v131); /*0x1429a669a*/\n        sub_14299FC80(v135 + 1LL, &v131); /*0x1429a66b2*/\n        goto LABEL_17; /*0x1429a66b7*/\n      case 1u:\n        if ( v3 < 0x18 ) /*0x1429a66c0*/\n          return; /*0x1429a66c0*/\n        memset(&v144.m512i_u64[3], 0, 32); /*0x1429a66d0*/\n        v144.m512i_i64[0] = *(_QWORD *)(v4 + 2); /*0x1429a66db*/\n        v144.m512i_i8[16] = 1; /*0x1429a66e2*/\n        sub_14296F580(&v131, v6); /*0x1429a66f3*/\n        sub_14296F620(&v144.m512i_u64[3], &v131); /*0x1429a670a*/\n        sub_14296F6B0(&v131); /*0x1429a6712*/\n        sub_142968AF0(&v144.m512i_u64[4], v4 + 12, (char *)v4 + v3); /*0x1429a6728*/\n        v131.m512i_i64[2] = v144.m512i_i64[2]; /*0x1429a673c*/\n        *(_OWORD *)v131.m512i_i8 = *(_OWORD *)v144.m512i_i8; /*0x1429a674a*/\n        *(_OWORD *)&v131.m512i_u64[3] = *(_OWORD *)&v144.m512i_u64[3]; /*0x1429a6758*/\n        v13 = *(_OWORD *)&v144.m512i_u64[5]; /*0x1429a675f*/\n        memset(&v144.m512i_u64[3], 0, 32); /*0x1429a6769*/\n        *(_OWORD *)&v131.m512i_u64[5] = v13; /*0x1429a6777*/\n        v135 = 4; /*0x1429a677e*/\n        sub_1409151A0(v5 + 63, &v131); /*0x1429a678c*/\n        sub_14299FC80(v135 + 1LL, &v131); /*0x1429a67a4*/\n        sub_14296F7B0(&v144); /*0x1429a67b0*/\n        goto LABEL_17; /*0x1429a67b0*/\n      case 2u:\n        if ( v3 < 0x20 ) /*0x1429a6481*/\n          return; /*0x1429a6481*/\n        *(_OWORD *)&v144.m512i_u64[6] = 0; /*0x1429a648a*/\n        *(_QWORD *)&v145 = 0; /*0x1429a6491*/\n        *((_QWORD *)&v145 + 1) = 15; /*0x1429a649c*/\n        v146 = 0; /*0x1429a64a7*/\n        v147 = 0; /*0x1429a64ae*/\n        v144.m512i_i64[0] = *(_QWORD *)(v4 + 2); /*0x1429a64bd*/\n        v144.m512i_i8[16] = 1; /*0x1429a64c4*/\n        v144.m512i_i64[3] = *(_QWORD *)(v4 + 10); /*0x1429a64cf*/\n        v144.m512i_i8[40] = 1; /*0x1429a64d6*/\n        sub_14006FCF0(v6, &v131); /*0x1429a64e7*/\n        sub_1408B1D90(&v144.m512i_u64[6], &v131); /*0x1429a6508*/\n        sub_14002AF30(&v131); /*0x1429a6510*/\n        sub_142968AF0(&v146, v4 + 16, (char *)v4 + v3); /*0x1429a6522*/\n        v10 = v146; /*0x1429a6544*/\n        v131 = v144; /*0x1429a654b*/\n        v132 = v145; /*0x1429a6570*/\n        *(_QWORD *)&v145 = 0; /*0x1429a6577*/\n        *((_QWORD *)&v145 + 1) = 15; /*0x1429a6582*/\n        v144.m512i_i8[48] = 0; /*0x1429a658d*/\n        v11 = v147; /*0x1429a6594*/\n        v147 = 0; /*0x1429a659b*/\n        v146 = 0; /*0x1429a65a9*/\n        v133 = v10; /*0x1429a65b0*/\n        v134 = v11; /*0x1429a65b7*/\n        v135 = 1; /*0x1429a65be*/\n        sub_1409151A0(v5 + 63, &v131); /*0x1429a65cc*/\n        sub_14299FC80(v135 + 1LL, &v131); /*0x1429a65e4*/\n        sub_142968D50(&v144); /*0x1429a65f0*/\nLABEL_17:\n        if ( *(_QWORD *)(v4 + 2) ) /*0x1429a67b5*/\n        {\n          if ( v4[1] ) /*0x1429a67c0*/\n          {\n            sub_1408B8460(&v125); /*0x1429a67da*/\n            v144.m512i_i64[0] = *(_QWORD *)(v4 + 2); /*0x1429a67e3*/\n            v144.m512i_i8[16] = 1; /*0x1429a67ea*/\n            if ( (unsigned __int8)sub_14296B250(v5 + 42, &v144, v6, v125) ) /*0x1429a6805*/\n            {\n              v14 = *(_QWORD *)(v4 + 2); /*0x1429a6816*/\n              v15 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429a682d*/\n                      off_1538E3BF8[0],\n                      32);\n              if ( !v15 ) /*0x1429a6836*/\n              {\n                sub_141320A60(32); /*0x1429a783a*/\n                v15 = 0; /*0x1429a783f*/\n              }\n              *(_QWORD *)v15 = v5; /*0x1429a683c*/\n              *(_QWORD *)(v15 + 8) = v14; /*0x1429a683f*/\n              *(_BYTE *)(v15 + 24) = 1; /*0x1429a6843*/\n              v131.m512i_i64[0] = v15; /*0x1429a6847*/\n              v131.m512i_i64[1] = 32; /*0x1429a684e*/\n              v131.m512i_i64[2] = (__int64)sub_1429A6270; /*0x1429a6860*/\n              v131.m512i_i64[3] = (__int64)sub_1429A7CC0; /*0x1429a686e*/\n              sub_1429637E0(v5 + 6, &v131, &v121); /*0x1429a6883*/\n            }\n          }\n        }\n        return; /*0x1429a6888*/\n      case 3u:\n      case 4u:\n        perf_frequency = Query_perf_frequency(); /*0x1429a6452*/\n        perf_counter = Query_perf_counter(); /*0x1429a6455*/\n        if ( perf_frequency == 24000000 ) /*0x1429a6461*/\n        {\n          v9 = 1000000000 * (perf_counter / 24000000) + 1000000000 * (perf_counter % 24000000) / 24000000; /*0x1429a691a*/\n        }\n        else if ( perf_frequency == 10000000 ) /*0x1429a646e*/\n        {\n          v9 = 100 * perf_counter; /*0x1429a6474*/\n        }\n        else\n        {\n          if ( (perf_frequency | (unsigned __int64)perf_counter) >> 32 ) /*0x1429a6925*/\n          {\n            v18 = perf_counter % perf_frequency; /*0x1429a692d*/\n            v16 = perf_counter / perf_frequency; /*0x1429a692d*/\n            v17 = v18; /*0x1429a692d*/\n          }\n          else\n          {\n            v17 = (unsigned int)perf_counter % (unsigned int)perf_frequency; /*0x1429a6934*/\n            v16 = (unsigned int)perf_counter / (unsigned int)perf_frequency; /*0x1429a6934*/\n          }\n          v19 = 1000000000 * v16; /*0x1429a6937*/\n          v20 = 1000000000 * v17; /*0x1429a693e*/\n          if ( (perf_frequency | (unsigned __int64)(1000000000 * v17)) >> 32 ) /*0x1429a694b*/\n            v21 = v20 / perf_frequency; /*0x1429a6953*/\n          else\n            v21 = (unsigned int)v20 / (unsigned int)perf_frequency; /*0x1429a695a*/\n          v9 = v19 + v21; /*0x1429a695d*/\n        }\n        if ( v3 < 0x2C || *(_QWORD *)(v4 + 6) != 1 || (v22 = v4[1], v3 != *v4 || (unsigned __int16)(v22 - 3) >= 2u) ) /*0x1429a698d*/\n        {\n          v136 = 0; /*0x1429a69fb*/\n          v141 = 0; /*0x1429a6a02*/\n          v28 = \"rejecting malformed reliable packet\"; /*0x1429a6a09*/\n          *(_QWORD *)&v142 = \"rejecting malformed reliable packet\"; /*0x1429a6a10*/\n          *((_QWORD *)&v142 + 1) = 35; /*0x1429a6a17*/\n          v27 = 35; /*0x1429a6a22*/\n          goto LABEL_38; /*0x1429a6a22*/\n        }\n        v23 = *(_QWORD *)(v4 + 2); /*0x1429a6997*/\n        v24 = *(_QWORD *)(v4 + 10); /*0x1429a699b*/\n        v25 = *(const char **)(v4 + 14); /*0x1429a699f*/\n        v26 = *(_QWORD *)(v4 + 18); /*0x1429a69a3*/\n        v118 = v26; /*0x1429a69a7*/\n        v27 = 50; /*0x1429a69ab*/\n        v28 = \"rejecting reliable packet with invalid identifiers\"; /*0x1429a69b0*/\n        if ( !v23 || v24 == 0 || v25 == nullptr || v26 == 0 ) /*0x1429a69d0*/\n          goto LABEL_36; /*0x1429a69d7*/\n        if ( v22 == 4 ) /*0x1429a6d2b*/\n        {\n          if ( v3 == 44 ) /*0x1429a6d31*/\n          {\n            v149 = v25; /*0x1429a6d33*/\n            sub_142968880(v5 + 99, &v121, &v118); /*0x1429a6d4c*/\n            v41 = v121; /*0x1429a6d51*/\n            if ( (_QWORD)v121 != v5[99] ) /*0x1429a6d58*/\n            {\n              if ( (unsigned __int8)sub_140070720(v6, v121 + 152) ) /*0x1429a6d68*/\n              {\n                v42 = 0; /*0x1429a6d75*/\n                v43 = v149; /*0x1429a6d77*/\n              }\n              else\n              {\n                v42 = 1; /*0x1429a7458*/\n                if ( *((_DWORD *)v6 + 10) == *(_DWORD *)(v41 + 192) ) /*0x1429a7461*/\n                {\n                  v43 = v149; /*0x1429a7463*/\n                }\n                else\n                {\n                  LOWORD(v150) = sub_14006F630(v6); /*0x1429a7474*/\n                  v96 = sub_14006F630(v41 + 152); /*0x1429a7482*/\n                  v43 = v149; /*0x1429a748e*/\n                  if ( (_WORD)v150 == v96 ) /*0x1429a7495*/\n                  {\n                    v97 = sub_14006F620(v6); /*0x1429a749a*/\n                    sub_1400738D0(v97, &v144); /*0x1429a74ac*/\n                    v98 = sub_14006F620(v41 + 152); /*0x1429a74b8*/\n                    sub_1400738D0(v98, &v125); /*0x1429a74c7*/\n                    v99 = sub_140073230(&v144, &v125); /*0x1429a74d6*/\n                    v43 = v149; /*0x1429a74db*/\n                    v42 = v99 ^ 1; /*0x1429a74e4*/\n                  }\n                }\n              }\n              if ( v43 != (const char *)v5[104] /*0x1429a750f*/\n                || *(_BYTE *)(v41 + 80) != 1\n                || v23 != *(_QWORD *)(v41 + 64)\n                || *(_BYTE *)(v41 + 56) != 1\n                || ((v24 == *(_QWORD *)(v41 + 40)) & (unsigned __int8)~v42) == 0 )\n              {\n                v136 = 0; /*0x1429a7515*/\n                v141 = 0; /*0x1429a751c*/\n                v100 = \"rejecting ACK that does not match its pending message\"; /*0x1429a7523*/\nLABEL_212:\n                *(_QWORD *)&v142 = v100; /*0x1429a752a*/\n                *((_QWORD *)&v142 + 1) = 53; /*0x1429a7531*/\n                v27 = 53; /*0x1429a753c*/\n                goto LABEL_227; /*0x1429a7541*/\n              }\n              v5[103] -= *(_QWORD *)(v41 + 136); /*0x1429a77d6*/\n              sub_1429688E0(v5 + 99, &v144, v41); /*0x1429a77ee*/\n            }\n            v136 = 0; /*0x1429a77f3*/\n            v141 = 0; /*0x1429a77fa*/\n            v142 = 0; /*0x1429a7804*/\n            v27 = 0; /*0x1429a780b*/\n            goto LABEL_227; /*0x1429a780b*/\n          }\n          v27 = 37; /*0x1429a6d9a*/\n          v28 = \"rejecting ACK with unexpected payload\"; /*0x1429a6d9f*/\nLABEL_36:\n          v136 = 0; /*0x1429a69dd*/\n          v141 = 0; /*0x1429a69e4*/\n          v142 = __PAIR128__(v27, (unsigned __int64)v28); /*0x1429a69eb*/\n          goto LABEL_38; /*0x1429a69f9*/\n        }\n        if ( v3 < 0x4C ) /*0x1429a6d87*/\n        {\n          v27 = 36; /*0x1429a6d89*/\n          v28 = \"rejecting undersized wrapped message\"; /*0x1429a6d8e*/\n          goto LABEL_36; /*0x1429a6d95*/\n        }\n        v149 = v25; /*0x1429a6dab*/\n        v150 = v9; /*0x1429a6db2*/\n        v110 = 0; /*0x1429a6db9*/\n        v111 = 1; /*0x1429a6dc1*/\n        v112 = 0; /*0x1429a6dc5*/\n        v113 = 1; /*0x1429a6dcd*/\n        sub_142963F50(&v123, &v110, &v112); /*0x1429a6de0*/\n        v44 = *(_OWORD *)(v4 + 30); /*0x1429a6dea*/\n        *(_OWORD *)v123.m256i_i8 = *(_OWORD *)(v4 + 22); /*0x1429a6def*/\n        *(_OWORD *)&v123.m256i_u64[2] = v44; /*0x1429a6df6*/\n        if ( v123.m256i_i16[1] != 2 /*0x1429a6e4b*/\n          || *(__int64 *)((char *)&v123.m256i_i64[1] + 4) != 1\n          || v123.m256i_u16[0] < 0x20uLL\n          || v3 - 44 < v123.m256i_u16[0]\n          || *(__int64 *)((char *)v123.m256i_i64 + 4) != v23\n          || *(__int64 *)((char *)&v123.m256i_i64[2] + 4) != v24 )\n        {\n          v136 = 0; /*0x1429a7424*/\n          v141 = 0; /*0x1429a742b*/\n          *(_QWORD *)&v142 = \"rejecting invalid wrapped message\"; /*0x1429a7439*/\n          *((_QWORD *)&v142 + 1) = 33; /*0x1429a7440*/\n          v27 = 33; /*0x1429a744b*/\n          goto LABEL_227; /*0x1429a7450*/\n        }\n        v143 = v24; /*0x1429a6e51*/\n        v45 = v5 + 101; /*0x1429a6e58*/\n        v46 = (__int64 **)v5[101]; /*0x1429a6e5f*/\n        v47 = *v46; /*0x1429a6e66*/\n        v48 = v150; /*0x1429a6e6c*/\n        if ( *v46 == (__int64 *)v46 )\n        {\nLABEL_75:\n          v125 = v149; /*0x1429a6e79*/\n          v126 = v143; /*0x1429a6e8e*/\n          v128 = 1; /*0x1429a6e95*/\n          v129 = v23; /*0x1429a6e9c*/\n          v130 = 1; /*0x1429a6ea3*/\n          v49 = v45; /*0x1429a6ebb*/\n          sub_142968970(v45, &v124, &v125); /*0x1429a6ebe*/\n          v50 = v124; /*0x1429a6ec3*/\n          if ( v124 == *v49 )\n          {\n            if ( v5[102] >= 0x100u )\n            {\n              v136 = 0; /*0x1429a6ee4*/\n              v141 = 0; /*0x1429a6eeb*/\n              *(_QWORD *)&v142 = \"reliable receive window limit reached\"; /*0x1429a6ef9*/\n              *((_QWORD *)&v142 + 1) = 37; /*0x1429a6f00*/\n              v27 = 37; /*0x1429a6f0b*/\nLABEL_227:\n              if ( !v27 )\n              {\nLABEL_39:\n                if ( v136 == 1 )\n                {\n                  v29 = Query_perf_frequency(); /*0x1429a6a94*/\n                  v30 = Query_perf_counter(); /*0x1429a6a97*/\n                  if ( v29 == 24000000 )\n                  {\n                    v31 = 1000000000 * (v30 / 24000000) + 1000000000 * (v30 % 24000000) / 24000000; /*0x1429a6b0d*/\n                  }\n                  else if ( v29 == 10000000 )\n                  {\n                    v31 = 100 * v30; /*0x1429a6aae*/\n                  }\n                  else\n                  {\n                    if ( (v29 | (unsigned __int64)v30) >> 32 ) /*0x1429a6b18*/\n                    {\n                      v34 = v30 % v29; /*0x1429a6b20*/\n                      v32 = v30 / v29; /*0x1429a6b20*/\n                      v33 = v34; /*0x1429a6b20*/\n                    }\n                    else\n                    {\n                      v33 = (unsigned int)v30 % (unsigned int)v29; /*0x1429a6b27*/\n                      v32 = (unsigned int)v30 / (unsigned int)v29; /*0x1429a6b27*/\n                    }\n                    v35 = 1000000000 * v32; /*0x1429a6b29*/\n                    v36 = 1000000000 * v33; /*0x1429a6b30*/\n                    v37 = (v29 | (unsigned __int64)(1000000000 * v33)) >> 32\n                        ? v36 / v29\n                        : (unsigned int)v36 / (unsigned int)v29;\n                    v31 = v35 + v37; /*0x1429a6b54*/\n                  }\n                  v125 = *(const char **)(v4 + 2); /*0x1429a6b5b*/\n                  v127 = 1; /*0x1429a6b62*/\n                  sub_14296B250(v5 + 42, &v125, v6, v31); /*0x1429a6b7a*/\n                  if ( v131.m512i_i64[3] < 0x10uLL ) /*0x1429a6b96*/\n                    v38 = &v131; /*0x1429a6ba1*/\n                  else\n                    LODWORD(v38) = v131.m512i_i32[0]; /*0x1429a6b98*/\n                  sub_14296F1C0( /*0x1429a6bc0*/\n                    (_DWORD)v5,\n                    (unsigned int)&v121,\n                    (_DWORD)v5 + 632,\n                    (_DWORD)v38,\n                    v131.m512i_i64[2],\n                    (__int64)&v131.m512i_i64[4]);\n                  if ( (_DWORD)v121 )\n                  {\n                    (*(void (__fastcall **)(_QWORD, __m512i *))(**((_QWORD **)&v121 + 1) + 16LL))( /*0x1429a6be1*/\n                      *((_QWORD *)&v121 + 1),\n                      &v144);\n                    v123.m256i_i64[0] = (__int64)\"[LAN] ACK send failed: {}\";\n                    v123.m256i_i64[1] = 25; /*0x1429a6bf6*/\n                    sub_14296A610(v5, &v123, &v144); /*0x1429a6c12*/\n                    sub_14002AF30(&v144); /*0x1429a6c1f*/\n                  }\n                }\n                if ( v141 == 1 ) /*0x1429a6c32*/\n                {\n                  v144 = v137; /*0x1429a6c4a*/\n                  v39 = v139; /*0x1429a6c6d*/\n                  v145 = v138; /*0x1429a6c7b*/\n                  *(_QWORD *)&v138 = 0; /*0x1429a6c82*/\n                  *((_QWORD *)&v138 + 1) = 15; /*0x1429a6c8d*/\n                  v137.m512i_i8[48] = 0; /*0x1429a6c98*/\n                  v40 = v140; /*0x1429a6c9f*/\n                  v140 = 0; /*0x1429a6ca6*/\n                  v139 = 0; /*0x1429a6cb4*/\n                  v146 = v39; /*0x1429a6cbb*/\n                  v147 = v40; /*0x1429a6cc2*/\n                  v148 = 1; /*0x1429a6cc9*/\n                  sub_1409151A0(v5 + 63, &v144); /*0x1429a6cda*/\n                  sub_14299FC80(v148 + 1LL, &v144); /*0x1429a6cf2*/\n                }\n                sub_14299F2D0(&v137); /*0x1429a6cfa*/\n                sub_14299F3A0(&v131); /*0x1429a6d06*/\n                return; /*0x1429a6d06*/\n              }\n              v28 = (const char *)v142; /*0x1429a7816*/\nLABEL_38:\n              v125 = v28; /*0x1429a6a27*/\n              v126 = v27; /*0x1429a6a2e*/\n              v144.m512i_i64[0] = 13; /*0x1429a6a35*/\n              v144.m512i_i64[1] = (__int64)&v125; /*0x1429a6a47*/\n              *(_QWORD *)&v121 = \"[LAN] {}\"; /*0x1429a6a55*/\n              *((_QWORD *)&v121 + 1) = 8; /*0x1429a6a59*/\n              (*(void (__fastcall **)(_QWORD *, __int64, __int128 *, __m512i *))(*v5 + 64LL))(v5, 3, &v121, &v144); /*0x1429a6a7b*/\n              goto LABEL_39; /*0x1429a6a7b*/\n            }\n            memset(&v144, 0, 48); /*0x1429a7557*/\n            sub_1429A5250(v5 + 101, &v121, &v125, &v144); /*0x1429a7577*/\n            v50 = v121; /*0x1429a757c*/\n            v124 = v121; /*0x1429a7580*/\n          }\n          v101 = *(_QWORD *)(v50 + 88); /*0x1429a7587*/\n          if ( v26 > v101 ) /*0x1429a7591*/\n          {\n            v102 = 256; /*0x1429a759d*/\n            if ( v26 - v101 < 0x100 ) /*0x1429a75a2*/\n              v102 = v26 - v101; /*0x1429a75a2*/\n            v103 = v50; /*0x1429a75a6*/\n            sub_142968A40(v50 + 96, v102); /*0x1429a75a9*/\n            v50 = v103; /*0x1429a75ae*/\n            *(_QWORD *)(v103 + 88) = v26; /*0x1429a75b1*/\n            v101 = v26; /*0x1429a75b5*/\n          }\n          v104 = v101 - v26; /*0x1429a75b8*/\n          if ( v104 < 0x100 ) /*0x1429a75c2*/\n          {\n            v105 = *(_QWORD *)(v50 + 8 * (v104 >> 6) + 96); /*0x1429a75cf*/\n            v120 = 1LL << v104; /*0x1429a75dd*/\n            v119 = v105; /*0x1429a75e1*/\n            *(_QWORD *)(v50 + 8 * (v104 >> 6) + 96) = v105 | (1LL << v104); /*0x1429a75e9*/\n            *(_QWORD *)(v50 + 128) = v150; /*0x1429a75f5*/\n            v136 = 0; /*0x1429a75fc*/\n            v141 = 0; /*0x1429a7603*/\n            v142 = 0; /*0x1429a760d*/\n            v114 = v143; /*0x1429a761b*/\n            v115 = 1; /*0x1429a761f*/\n            v116 = v23; /*0x1429a7623*/\n            v117 = 1; /*0x1429a7627*/\n            sub_1429641A0((unsigned int)&v121, (unsigned int)&v114, (unsigned int)&v116, (_DWORD)v149, v26); /*0x1429a7643*/\n            memset(&v144, 0, 32); /*0x1429a7650*/\n            v106 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429a7671*/\n                     off_1538E3BF8[0],\n                     48);\n            if ( !v106 ) /*0x1429a7677*/\n              sub_141320A60(48); /*0x1429a784c*/\n            v144.m512i_i64[0] = v106; /*0x1429a767d*/\n            v144.m512i_i64[2] = 44; /*0x1429a7684*/\n            v144.m512i_i64[3] = 47; /*0x1429a768f*/\n            v107 = v121; /*0x1429a769a*/\n            v108 = v122[0]; /*0x1429a769e*/\n            *(_OWORD *)(v106 + 28) = *(_OWORD *)((char *)v122 + 12); /*0x1429a76a6*/\n            *(_OWORD *)(v106 + 16) = v108; /*0x1429a76ab*/\n            *(_OWORD *)v106 = v107; /*0x1429a76b0*/\n            *(_BYTE *)(v106 + 44) = 0; /*0x1429a76b4*/\n            sub_14006F440(&v144.m512i_u64[4], v6); /*0x1429a76c3*/\n            sub_14299F170(&v131, &v144); /*0x1429a76d7*/\n            sub_14020EFF0(&v144); /*0x1429a76e4*/\n            if ( (v120 & v119) == 0 ) /*0x1429a76f1*/\n            {\n              *(_OWORD *)&v144.m512i_u64[6] = 0; /*0x1429a76fa*/\n              *(_QWORD *)&v145 = 0; /*0x1429a7701*/\n              *((_QWORD *)&v145 + 1) = 15; /*0x1429a770c*/\n              v146 = 0; /*0x1429a7717*/\n              v147 = 0; /*0x1429a771e*/\n              v144.m512i_i64[0] = v23; /*0x1429a7729*/\n              v144.m512i_i8[16] = 1; /*0x1429a7730*/\n              v144.m512i_i64[3] = v143; /*0x1429a773e*/\n              v144.m512i_i8[40] = 1; /*0x1429a7745*/\n              sub_14006FCF0(v6, v109); /*0x1429a7753*/\n              sub_1408B1D90(&v144.m512i_u64[6], v109); /*0x1429a776e*/\n              sub_14002AF30(v109); /*0x1429a7776*/\n              sub_142968AF0(&v146, v4 + 38, (char *)v4 + v3); /*0x1429a7788*/\n              sub_142968B80(&v137, &v144); /*0x1429a779f*/\n              sub_142968D50(&v144); /*0x1429a77a7*/\n            }\n            v27 = *((_QWORD *)&v142 + 1); /*0x1429a77ac*/\n            goto LABEL_227; /*0x1429a77b3*/\n          }\n          v136 = 0; /*0x1429a77b5*/\n          v141 = 0; /*0x1429a77bc*/\n          v100 = \"rejecting reliable message outside the receive window\"; /*0x1429a77c3*/\n          goto LABEL_212; /*0x1429a77ca*/\n        }\n        break; /*0x1429a77ca*/\n      default:\n        v131.m512i_i64[0] = 0; /*0x1429a688d*/\n        v131.m512i_i64[1] = (__int64)&v144; /*0x1429a689f*/\n        v125 = \"Unknown DiscoveryPacketType recieved, not processing further\"; /*0x1429a68ad*/\n        v126 = 60; /*0x1429a68b4*/\n        goto LABEL_5; /*0x1429a68bf*/\n    }\n    while ( 1 ) /*0x1429a6f46*/\n    {\n      v51 = (__int64 *)v47[2]; /*0x1429a6f46*/\n      v52 = *((_BYTE *)v51 + 25); /*0x1429a6f4a*/\n      if ( v48 - v47[16] >= 60000000000LL ) /*0x1429a6f5c*/\n        break; /*0x1429a6f5c*/\n      if ( v52 ) /*0x1429a7031*/\n      {\n        do /*0x1429a704c*/\n        {\n          v54 = (__int64 *)v47[1]; /*0x1429a7033*/\n          if ( *((_BYTE *)v54 + 25) ) /*0x1429a7037*/\n            break; /*0x1429a703c*/\n          v62 = v47; /*0x1429a7042*/\n          v47 = (__int64 *)v47[1]; /*0x1429a7045*/\n        }\n        while ( v62 == (__int64 *)v54[2] ); /*0x1429a704c*/\n      }\n      else\n      {\n        do /*0x1429a7060*/\n        {\n          v54 = v51; /*0x1429a7056*/\n          v51 = (__int64 *)*v51; /*0x1429a7059*/\n        }\n        while ( !*((_BYTE *)v51 + 25) ); /*0x1429a7060*/\n      }\nLABEL_79:\n      v47 = v54; /*0x1429a6f30*/\n      if ( v54 == (__int64 *)v46 ) /*0x1429a6f36*/\n        goto LABEL_75; /*0x1429a6f36*/\n    }\n    v53 = (__int64 *)v47[2]; /*0x1429a6f62*/\n    if ( v52 ) /*0x1429a6f68*/\n    {\n      v54 = (__int64 *)v47[1]; /*0x1429a6f6a*/\n      if ( !*((_BYTE *)v54 + 25) ) /*0x1429a6f6e*/\n      {\n        v55 = v47; /*0x1429a6f79*/\n        do /*0x1429a6f95*/\n        {\n          v56 = v55; /*0x1429a6f7c*/\n          v55 = v54; /*0x1429a6f7f*/\n          if ( v56 != (__int64 *)v54[2] ) /*0x1429a6f86*/\n            break; /*0x1429a6f86*/\n          v54 = (__int64 *)v54[1]; /*0x1429a6f8c*/\n        }\n        while ( !*((_BYTE *)v54 + 25) ); /*0x1429a6f95*/\n      }\n      if ( !*(_BYTE *)(*v47 + 25) ) /*0x1429a706d*/\n        v51 = (__int64 *)*v47; /*0x1429a7072*/\nLABEL_107:\n      v59 = (__int64 *)v47[1]; /*0x1429a7076*/\n      if ( !*((_BYTE *)v51 + 25) ) /*0x1429a707a*/\n      {\n        v51[1] = (__int64)v59; /*0x1429a7080*/\n        v46 = (__int64 **)*v45; /*0x1429a7084*/\n      }\n      if ( v46[1] == v47 ) /*0x1429a708b*/\n      {\n        v46[1] = v51; /*0x1429a7098*/\n      }\n      else if ( (__int64 *)*v59 == v47 ) /*0x1429a7090*/\n      {\n        *v59 = (__int64)v51; /*0x1429a709e*/\n      }\n      else\n      {\n        v59[2] = (__int64)v51; /*0x1429a7092*/\n      }\n      v63 = (__int64 **)*v45; /*0x1429a70a1*/\n      if ( *(__int64 **)*v45 == v47 ) /*0x1429a70a7*/\n      {\n        v64 = v59; /*0x1429a70c2*/\n        if ( !*((_BYTE *)v51 + 25) ) /*0x1429a70be*/\n        {\n          v65 = v51; /*0x1429a70c7*/\n          do /*0x1429a70d5*/\n          {\n            v64 = v65; /*0x1429a70ca*/\n            v65 = (__int64 *)*v65; /*0x1429a70cd*/\n          }\n          while ( !*((_BYTE *)v65 + 25) ); /*0x1429a70d5*/\n        }\n        *v63 = v64; /*0x1429a70d7*/\n        v63 = (__int64 **)*v45; /*0x1429a70da*/\n        if ( *(__int64 **)(*v45 + 16LL) != v47 ) /*0x1429a70e1*/\n        {\nLABEL_116:\n          if ( *((_BYTE *)v47 + 24) == 1 ) /*0x1429a70b3*/\n            goto LABEL_133; /*0x1429a70b3*/\n          goto LABEL_199; /*0x1429a70b3*/\n        }\n      }\n      else if ( v63[2] != v47 ) /*0x1429a70ad*/\n      {\n        goto LABEL_116; /*0x1429a70ad*/\n      }\n      v66 = v59; /*0x1429a70e7*/\n      if ( !*((_BYTE *)v51 + 25) ) /*0x1429a70e3*/\n      {\n        v67 = v51; /*0x1429a70ec*/\n        do /*0x1429a70fb*/\n        {\n          v66 = v67; /*0x1429a70ef*/\n          v67 = (__int64 *)v67[2]; /*0x1429a70f2*/\n        }\n        while ( !*((_BYTE *)v67 + 25) ); /*0x1429a70fb*/\n      }\n      v63[2] = v66; /*0x1429a70fd*/\n      if ( *((_BYTE *)v47 + 24) == 1 ) /*0x1429a7105*/\n        goto LABEL_133; /*0x1429a7105*/\n      goto LABEL_199; /*0x1429a7105*/\n    }\n    do /*0x1429a6fa7*/\n    {\n      v54 = v53; /*0x1429a6f9c*/\n      v53 = (__int64 *)*v53; /*0x1429a6f9f*/\n    }\n    while ( !*((_BYTE *)v53 + 25) ); /*0x1429a6fa7*/\n    v57 = (__int64 *)v47[2]; /*0x1429a6fa9*/\n    do /*0x1429a6fb7*/\n    {\n      v58 = v57; /*0x1429a6fac*/\n      v57 = (__int64 *)*v57; /*0x1429a6faf*/\n    }\n    while ( !*((_BYTE *)v57 + 25) ); /*0x1429a6fb7*/\n    if ( *(_BYTE *)(*v47 + 25) ) /*0x1429a6fbc*/\n      goto LABEL_107; /*0x1429a6fbc*/\n    v51 = (__int64 *)v58[2]; /*0x1429a6fc7*/\n    if ( v58 == v47 ) /*0x1429a6fce*/\n      goto LABEL_107; /*0x1429a6fce*/\n    *(_QWORD *)(*v47 + 8) = v58; /*0x1429a6fd4*/\n    *v58 = *v47; /*0x1429a6fdb*/\n    v59 = v58; /*0x1429a6fde*/\n    if ( v58 != (__int64 *)v47[2] ) /*0x1429a6fe5*/\n    {\n      v59 = (__int64 *)v58[1]; /*0x1429a6fe7*/\n      if ( !*((_BYTE *)v51 + 25) ) /*0x1429a6feb*/\n        v51[1] = (__int64)v59; /*0x1429a6ff1*/\n      *v59 = (__int64)v51; /*0x1429a6ff5*/\n      v60 = v47[2]; /*0x1429a6ff8*/\n      v58[2] = v60; /*0x1429a6ffc*/\n      *(_QWORD *)(v60 + 8) = v58; /*0x1429a7000*/\n      v45 = v5 + 101; /*0x1429a7004*/\n    }\n    if ( *(__int64 **)(*v45 + 8LL) == v47 ) /*0x1429a7012*/\n    {\n      *(_QWORD *)(*v45 + 8LL) = v58; /*0x1429a710c*/\n    }\n    else\n    {\n      v61 = (__int64 **)v47[1]; /*0x1429a7018*/\n      if ( *v61 == v47 ) /*0x1429a701f*/\n        *v61 = v58; /*0x1429a7112*/\n      else\n        v61[2] = v58; /*0x1429a7025*/\n    }\n    v58[1] = v47[1]; /*0x1429a7119*/\n    v68 = *((_BYTE *)v58 + 24); /*0x1429a711d*/\n    *((_BYTE *)v58 + 24) = *((_BYTE *)v47 + 24); /*0x1429a7127*/\n    *((_BYTE *)v47 + 24) = v68; /*0x1429a712b*/\n    v45 = v5 + 101; /*0x1429a712e*/\n    if ( *((_BYTE *)v47 + 24) != 1 ) /*0x1429a7139*/\n    {\nLABEL_199:\n      v95 = v5[102]; /*0x1429a7405*/\n      if ( v95 ) /*0x1429a740f*/\n        v5[102] = v95 - 1; /*0x1429a7418*/\n      sub_1500BAE10(v47); /*0x1429a6f1a*/\n      v45 = v5 + 101; /*0x1429a6f1f*/\n      v46 = (__int64 **)v5[101]; /*0x1429a6f26*/\n      v48 = v150; /*0x1429a6f29*/\n      goto LABEL_79; /*0x1429a6f29*/\n    }\n    while ( 1 ) /*0x1429a7149*/\n    {\nLABEL_133:\n      if ( v51 == *(__int64 **)(*v45 + 8LL) ) /*0x1429a7150*/\n      {\nLABEL_198:\n        *((_BYTE *)v51 + 24) = 1; /*0x1429a7401*/\n        goto LABEL_199; /*0x1429a7401*/\n      }\n      v69 = v51; /*0x1429a7156*/\n      if ( *((_BYTE *)v51 + 24) != 1 ) /*0x1429a715d*/\n        goto LABEL_197; /*0x1429a715d*/\n      v51 = v59; /*0x1429a7163*/\n      v70 = (__int64 *)*v59; /*0x1429a7166*/\n      if ( v69 == v70 ) /*0x1429a716c*/\n      {\n        v70 = (__int64 *)v51[2]; /*0x1429a71b3*/\n        if ( !*((_BYTE *)v70 + 24) ) /*0x1429a71b7*/\n        {\n          *((_BYTE *)v70 + 24) = 1; /*0x1429a71c2*/\n          *((_BYTE *)v51 + 24) = 0; /*0x1429a71c7*/\n          v74 = (__int64 *)v51[2]; /*0x1429a71cb*/\n          v75 = *v74; /*0x1429a71cf*/\n          v51[2] = *v74; /*0x1429a71d2*/\n          if ( !*(_BYTE *)(v75 + 25) ) /*0x1429a71d6*/\n            *(_QWORD *)(v75 + 8) = v51; /*0x1429a71dd*/\n          v76 = (__int64 **)v51[1]; /*0x1429a71e1*/\n          v74[1] = (__int64)v76; /*0x1429a71e5*/\n          if ( v51 == *(__int64 **)(*v45 + 8LL) ) /*0x1429a71f0*/\n          {\n            *(_QWORD *)(*v45 + 8LL) = v74; /*0x1429a723f*/\n          }\n          else if ( v51 == *v76 ) /*0x1429a71f5*/\n          {\n            *v76 = v74; /*0x1429a7245*/\n          }\n          else\n          {\n            v76[2] = v74; /*0x1429a71f7*/\n          }\n          *v74 = (__int64)v51; /*0x1429a7248*/\n          v51[1] = (__int64)v74; /*0x1429a724b*/\n          v70 = (__int64 *)v51[2]; /*0x1429a724f*/\n        }\n        if ( !*((_BYTE *)v70 + 25) ) /*0x1429a7253*/\n        {\n          v79 = *(_BYTE *)(v70[2] + 24); /*0x1429a726a*/\n          if ( *(_BYTE *)(*v70 + 24) != 1 ) /*0x1429a726f*/\n          {\n            if ( v79 == 1 ) /*0x1429a72d1*/\n            {\n              *(_BYTE *)(*v70 + 24) = 1; /*0x1429a72d7*/\n              *((_BYTE *)v70 + 24) = 0; /*0x1429a72dc*/\n              v84 = *v70; /*0x1429a72e1*/\n              v85 = *(_QWORD *)(*v70 + 16); /*0x1429a72e4*/\n              *v70 = v85; /*0x1429a72e8*/\n              if ( !*(_BYTE *)(v85 + 25) ) /*0x1429a72eb*/\n                *(_QWORD *)(v85 + 8) = v70; /*0x1429a72f2*/\n              v86 = (_QWORD *)v70[1]; /*0x1429a72f6*/\n              *(_QWORD *)(v84 + 8) = v86; /*0x1429a72fa*/\n              v87 = v5[101]; /*0x1429a7305*/\n              if ( v70 == *(__int64 **)(v87 + 8) ) /*0x1429a730c*/\n              {\n                *(_QWORD *)(v87 + 8) = v84; /*0x1429a7389*/\n              }\n              else if ( v70 == (__int64 *)v86[2] ) /*0x1429a7312*/\n              {\n                v86[2] = v84; /*0x1429a738f*/\n              }\n              else\n              {\n                *v86 = v84; /*0x1429a7314*/\n              }\n              *(_QWORD *)(v84 + 16) = v70; /*0x1429a7393*/\n              v70[1] = v84; /*0x1429a7397*/\n              v70 = (__int64 *)v51[2]; /*0x1429a739b*/\n            }\nLABEL_188:\n            *((_BYTE *)v70 + 24) = *((_BYTE *)v51 + 24); /*0x1429a739f*/\n            *((_BYTE *)v51 + 24) = 1; /*0x1429a73a8*/\n            *(_BYTE *)(v70[2] + 24) = 1; /*0x1429a73b0*/\n            v88 = (__int64 *)v51[2]; /*0x1429a73b5*/\n            v92 = *v88; /*0x1429a73b9*/\n            v51[2] = *v88; /*0x1429a73bc*/\n            if ( !*(_BYTE *)(v92 + 25) ) /*0x1429a73c0*/\n              *(_QWORD *)(v92 + 8) = v51; /*0x1429a73c7*/\n            v93 = (__int64 **)v51[1]; /*0x1429a73cb*/\n            v88[1] = (__int64)v93; /*0x1429a73cf*/\n            v94 = v5[101]; /*0x1429a73da*/\n            if ( v51 == *(__int64 **)(v94 + 8) ) /*0x1429a73e1*/\n            {\n              *(_QWORD *)(v94 + 8) = v88; /*0x1429a73ee*/\n            }\n            else if ( v51 == *v93 ) /*0x1429a73e6*/\n            {\n              *v93 = v88; /*0x1429a73f4*/\n            }\n            else\n            {\n              v93[2] = v88; /*0x1429a73e8*/\n            }\n            *v88 = (__int64)v51; /*0x1429a73f7*/\nLABEL_196:\n            v51[1] = (__int64)v88; /*0x1429a73fa*/\nLABEL_197:\n            v51 = v69; /*0x1429a73fe*/\n            goto LABEL_198; /*0x1429a73fe*/\n          }\n          if ( v79 != 1 ) /*0x1429a7275*/\n            goto LABEL_188; /*0x1429a7275*/\n          goto LABEL_131; /*0x1429a7275*/\n        }\n      }\n      else\n      {\n        if ( !*((_BYTE *)v70 + 24) ) /*0x1429a716e*/\n        {\n          *((_BYTE *)v70 + 24) = 1; /*0x1429a7179*/\n          *((_BYTE *)v51 + 24) = 0; /*0x1429a717e*/\n          v71 = (_QWORD *)*v51; /*0x1429a7182*/\n          v72 = *(_QWORD *)(*v51 + 16); /*0x1429a7185*/\n          *v51 = v72; /*0x1429a7189*/\n          if ( !*(_BYTE *)(v72 + 25) ) /*0x1429a718c*/\n            *(_QWORD *)(v72 + 8) = v51; /*0x1429a7193*/\n          v73 = (_QWORD *)v51[1]; /*0x1429a7197*/\n          v71[1] = v73; /*0x1429a719b*/\n          if ( v51 == *(__int64 **)(*v45 + 8LL) ) /*0x1429a71a6*/\n          {\n            *(_QWORD *)(*v45 + 8LL) = v71; /*0x1429a71fd*/\n          }\n          else if ( v51 == (__int64 *)v73[2] ) /*0x1429a71ac*/\n          {\n            v73[2] = v71; /*0x1429a7203*/\n          }\n          else\n          {\n            *v73 = v71; /*0x1429a71ae*/\n          }\n          v71[2] = v51; /*0x1429a7207*/\n          v51[1] = (__int64)v71; /*0x1429a720b*/\n          v70 = (__int64 *)*v51; /*0x1429a720f*/\n        }\n        if ( !*((_BYTE *)v70 + 25) ) /*0x1429a7212*/\n        {\n          v77 = v70[2]; /*0x1429a7220*/\n          v78 = *(_BYTE *)(*v70 + 24); /*0x1429a7229*/\n          if ( *(_BYTE *)(v77 + 24) != 1 ) /*0x1429a722e*/\n          {\n            if ( v78 == 1 ) /*0x1429a7284*/\n            {\n              *(_BYTE *)(v77 + 24) = 1; /*0x1429a728a*/\n              *((_BYTE *)v70 + 24) = 0; /*0x1429a728f*/\n              v80 = (__int64 *)v70[2]; /*0x1429a7294*/\n              v81 = *v80; /*0x1429a7298*/\n              v70[2] = *v80; /*0x1429a729b*/\n              if ( !*(_BYTE *)(v81 + 25) ) /*0x1429a729f*/\n                *(_QWORD *)(v81 + 8) = v70; /*0x1429a72a6*/\n              v82 = (__int64 **)v70[1]; /*0x1429a72aa*/\n              v80[1] = (__int64)v82; /*0x1429a72ae*/\n              v83 = v5[101]; /*0x1429a72b9*/\n              if ( v70 == *(__int64 **)(v83 + 8) ) /*0x1429a72c0*/\n              {\n                *(_QWORD *)(v83 + 8) = v80; /*0x1429a7319*/\n              }\n              else if ( v70 == *v82 ) /*0x1429a72c5*/\n              {\n                *v82 = v80; /*0x1429a731f*/\n              }\n              else\n              {\n                v82[2] = v80; /*0x1429a72c7*/\n              }\n              *v80 = (__int64)v70; /*0x1429a7322*/\n              v70[1] = (__int64)v80; /*0x1429a7325*/\n              v70 = (__int64 *)*v51; /*0x1429a7329*/\n            }\nLABEL_177:\n            *((_BYTE *)v70 + 24) = *((_BYTE *)v51 + 24); /*0x1429a732c*/\n            *((_BYTE *)v51 + 24) = 1; /*0x1429a7335*/\n            *(_BYTE *)(*v70 + 24) = 1; /*0x1429a733c*/\n            v88 = (__int64 *)*v51; /*0x1429a7341*/\n            v89 = *(_QWORD *)(*v51 + 16); /*0x1429a7344*/\n            *v51 = v89; /*0x1429a7348*/\n            if ( !*(_BYTE *)(v89 + 25) ) /*0x1429a734b*/\n              *(_QWORD *)(v89 + 8) = v51; /*0x1429a7352*/\n            v90 = (__int64 **)v51[1]; /*0x1429a7356*/\n            v88[1] = (__int64)v90; /*0x1429a735a*/\n            v91 = v5[101]; /*0x1429a7365*/\n            if ( v51 == *(__int64 **)(v91 + 8) ) /*0x1429a736c*/\n            {\n              *(_QWORD *)(v91 + 8) = v88; /*0x1429a7379*/\n            }\n            else if ( v51 == v90[2] ) /*0x1429a7372*/\n            {\n              v90[2] = v88; /*0x1429a737f*/\n            }\n            else\n            {\n              *v90 = v88; /*0x1429a7374*/\n            }\n            v88[2] = (__int64)v51; /*0x1429a7383*/\n            goto LABEL_196; /*0x1429a7387*/\n          }\n          if ( v78 != 1 ) /*0x1429a7234*/\n            goto LABEL_177; /*0x1429a7234*/\nLABEL_131:\n          *((_BYTE *)v70 + 24) = 0; /*0x1429a7140*/\n        }\n      }\n      v59 = (__int64 *)v51[1]; /*0x1429a7145*/\n    }\n  }\n  v144.m512i_i64[0] = *(_QWORD *)(v4 + 6); /*0x1429a63c9*/\n  v131.m512i_i64[0] = 4; /*0x1429a63d0*/\n  v131.m512i_i64[1] = (__int64)&v144; /*0x1429a63e2*/\n  v125 = \"[LAN] rejecting unsupported protocol version {}\"; /*0x1429a63f0*/\n  v126 = 47; /*0x1429a63f7*/\nLABEL_5:\n  (*(void (__fastcall **)(_QWORD *, __int64, const char **, __m512i *))(*v5 + 64LL))(v5, 3, &v125, &v131); /*0x1429a6402*/\n}",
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
      "addr": "0x14006f440",
      "name": "sub_14006F440"
    },
    {
      "addr": "0x1409151a0",
      "name": "sub_1409151A0"
    },
    {
      "addr": "0x14299fc80",
      "name": "sub_14299FC80"
    },
    {
      "addr": "0x14296f580",
      "name": "sub_14296F580"
    },
    {
      "addr": "0x14296f620",
      "name": "sub_14296F620"
    },
    {
      "addr": "0x14296f6b0",
      "name": "sub_14296F6B0"
    },
    {
      "addr": "0x142968af0",
      "name": "sub_142968AF0"
    },
    {
      "addr": "0x14296f7b0",
      "name": "sub_14296F7B0"
    },
    {
      "addr": "0x14006fcf0",
      "name": "sub_14006FCF0"
    },
    {
      "addr": "0x1408b1d90",
      "name": "sub_1408B1D90"
    },
    {
      "addr": "0x14002af30",
      "name": "sub_14002AF30"
    },
    {
      "addr": "0x142968d50",
      "name": "sub_142968D50"
    },
    {
      "addr": "0x1408b8460",
      "name": "sub_1408B8460"
    },
    {
      "addr": "0x1429a6270",
      "name": "sub_1429A6270"
    },
    {
      "addr": "0x1429a7cc0",
      "name": "sub_1429A7CC0"
    },
    {
      "addr": "0x1429637e0",
      "name": "sub_1429637E0"
    },
    {
      "addr": "0x14296b250",
      "name": "sub_14296B250"
    },
    {
      "addr": "0x1500ca9b0",
      "name": "_Query_perf_frequency"
    },
    {
      "addr": "0x1500ca9c0",
      "name": "_Query_perf_counter"
    },
    {
      "addr": "0x150816d80",
      "name": "aRejectingMalfo",
      "string": "rejecting malformed reliable packet"
    },
    {
      "addr": "0x1508285c3",
      "name": "aRejectingRelia",
      "string": "rejecting reliable packet with invalid identifiers"
    },
    {
      "addr": "0x142968880",
      "name": "sub_142968880"
    },
    {
      "addr": "0x14006f630",
      "name": "sub_14006F630"
    },
    {
      "addr": "0x14006f620",
      "name": "sub_14006F620"
    },
    {
      "addr": "0x1400738d0",
      "name": "sub_1400738D0"
    },
    {
      "addr": "0x140073230",
      "name": "sub_140073230"
    },
    {
      "addr": "0x140070720",
      "name": "sub_140070720"
    },
    {
      "addr": "0x1508de89b",
      "name": "aRejectingAckTh",
      "string": "rejecting ACK that does not match its pending message"
    },
    {
      "addr": "0x1429688e0",
      "name": "sub_1429688E0"
    },
    {
      "addr": "0x1509041bf",
      "name": "aRejectingAckWi",
      "string": "rejecting ACK with unexpected payload"
    },
    {
      "addr": "0x1508dea0d",
      "name": "aRejectingUnder",
      "string": "rejecting undersized wrapped message"
    },
    {
      "addr": "0x142963f50",
      "name": "sub_142963F50"
    },
    {
      "addr": "0x1508de9eb",
      "name": "aRejectingInval",
      "string": "rejecting invalid wrapped message"
    },
    {
      "addr": "0x142968970",
      "name": "sub_142968970"
    },
    {
      "addr": "0x1509017c9",
      "name": "aReliableReceiv",
      "string": "reliable receive window limit reached"
    },
    {
      "addr": "0x14296f1c0",
      "name": "sub_14296F1C0"
    },
    {
      "addr": "0x1507e061d",
      "name": "aLanAckSendFail",
      "string": "[LAN] ACK send failed: {}"
    },
    {
      "addr": "0x14296a610",
      "name": "sub_14296A610"
    },
    {
      "addr": "0x14299f2d0",
      "name": "sub_14299F2D0"
    },
    {
      "addr": "0x14299f3a0",
      "name": "sub_14299F3A0"
    },
    {
      "addr": "0x1507de1b7",
      "name": "aLan",
      "string": "[LAN] {}"
    },
    {
      "addr": "0x1429a5250",
      "name": "sub_1429A5250"
    },
    {
      "addr": "0x142968a40",
      "name": "sub_142968A40"
    },
    {
      "addr": "0x1429641a0",
      "name": "sub_1429641A0"
    },
    {
      "addr": "0x14299f170",
      "name": "sub_14299F170"
    },
    {
      "addr": "0x14020eff0",
      "name": "sub_14020EFF0"
    },
    {
      "addr": "0x142968b80",
      "name": "sub_142968B80"
    },
    {
      "addr": "0x1507f527b",
      "name": "aRejectingRelia_0",
      "string": "rejecting reliable message outside the receive window"
    },
    {
      "addr": "0x150852264",
      "name": "aUnknownDiscove",
      "string": "Unknown DiscoveryPacketType recieved, not processing further"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1507dd6e8",
      "name": "aLanRejectingUn",
      "string": "[LAN] rejecting unsupported protocol version {}"
    }
  ]
}
```
