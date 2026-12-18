# Login function capture

Database: Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x145225120",
  "code": "// Hidden C++ exception states: #wind=10\n__int64 __fastcall sub_145225120(__int64 a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  int v8; // r12d\n  int v10; // r14d\n  __int128 v11; // xmm2\n  __int128 v12; // xmm3\n  void (__fastcall ***v13)(_QWORD, __int64); // r12\n  __int128 v14; // xmm2\n  __int128 v15; // xmm3\n  __int64 v16; // rbx\n  __int64 v17; // rcx\n  __int64 v18; // rcx\n  __int64 v19; // r14\n  __int64 v20; // r15\n  __int64 v21; // rax\n  __int64 v22; // rax\n  __int64 v23; // rax\n  void (__fastcall ***v24)(_QWORD, __int64); // rcx\n  __int64 v25; // rdi\n  __int64 v26; // rbx\n  __int64 v27; // r14\n  __int64 v28; // r15\n  __int64 v29; // r12\n  __int64 v30; // r13\n  __int64 v31; // rdx\n  __int64 v32; // rcx\n  __int128 v33; // xmm2\n  __int128 v34; // xmm3\n  __int64 v35; // rbx\n  __int128 v36; // xmm0\n  __int64 v37; // r14\n  __int128 v38; // xmm0\n  __int64 v39; // rcx\n  __int128 v40; // xmm1\n  __int128 v41; // xmm2\n  __int64 v42; // r14\n  __int64 v43; // r15\n  __int128 v44; // xmm2\n  __int128 v45; // xmm3\n  __int128 v46; // xmm2\n  __int128 v47; // xmm3\n  int v48; // [rsp+80h] [rbp-58h] BYREF\n  __int64 (__fastcall ***v49)(); // [rsp+88h] [rbp-50h]\n  char v50; // [rsp+90h] [rbp-48h]\n  __int128 v51; // [rsp+98h] [rbp-40h] BYREF\n  __int128 v52; // [rsp+A8h] [rbp-30h]\n  __int128 v53; // [rsp+B8h] [rbp-20h] BYREF\n  __int128 v54; // [rsp+C8h] [rbp-10h] BYREF\n  __int128 v55; // [rsp+D8h] [rbp+0h]\n  __int128 v56; // [rsp+E8h] [rbp+10h]\n  __int64 v57; // [rsp+F8h] [rbp+20h]\n  __int128 v58; // [rsp+108h] [rbp+30h] BYREF\n  __int128 v59; // [rsp+118h] [rbp+40h]\n  __int64 v60; // [rsp+128h] [rbp+50h]\n  __int128 v61; // [rsp+130h] [rbp+58h]\n  __int64 v62; // [rsp+140h] [rbp+68h]\n  char v63; // [rsp+148h] [rbp+70h]\n  __int128 v64; // [rsp+150h] [rbp+78h] BYREF\n  __int128 v65; // [rsp+160h] [rbp+88h]\n  __int128 v66; // [rsp+170h] [rbp+98h]\n  __int128 v67; // [rsp+180h] [rbp+A8h]\n  char v68; // [rsp+190h] [rbp+B8h]\n  __int128 v69; // [rsp+198h] [rbp+C0h] BYREF\n  __int128 v70; // [rsp+1A8h] [rbp+D0h]\n  __int128 v71; // [rsp+1B8h] [rbp+E0h]\n  __int128 v72; // [rsp+1C8h] [rbp+F0h]\n  char v73; // [rsp+1D8h] [rbp+100h]\n  __int64 v74; // [rsp+1E0h] [rbp+108h]\n  __int64 v75; // [rsp+1E8h] [rbp+110h]\n  _QWORD *v76; // [rsp+1F0h] [rbp+118h]\n  __int128 v77; // [rsp+1F8h] [rbp+120h] BYREF\n  __int128 v78; // [rsp+208h] [rbp+130h] BYREF\n  __int128 v79; // [rsp+218h] [rbp+140h]\n  __int128 v80; // [rsp+228h] [rbp+150h]\n  char v81; // [rsp+238h] [rbp+160h]\n  char v82; // [rsp+248h] [rbp+170h]\n  char v83; // [rsp+280h] [rbp+1A8h]\n  __int64 v84; // [rsp+288h] [rbp+1B0h]\n  __int64 v85; // [rsp+298h] [rbp+1C0h]\n  unsigned __int64 v86; // [rsp+2A0h] [rbp+1C8h]\n  __int64 v87; // [rsp+2B8h] [rbp+1E0h]\n  void (__fastcall ***v88)(_QWORD, __int64); // [rsp+2C0h] [rbp+1E8h]\n  __int128 v89; // [rsp+2C8h] [rbp+1F0h] BYREF\n  __int128 v90; // [rsp+2D8h] [rbp+200h] BYREF\n  _OWORD v91[2]; // [rsp+2E8h] [rbp+210h] BYREF\n  char v92; // [rsp+308h] [rbp+230h]\n  __int64 v93; // [rsp+310h] [rbp+238h]\n\n  v93 = -2; /*0x145225142*/\n  v8 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 96LL))(a1); /*0x145225166*/\n  (*(void (__fastcall **)(__int64))(*(_QWORD *)a1 + 8LL))(a1); /*0x145225177*/\n  if ( (unsigned int)(v8 - 3) >= 2 && v8 != 5 ) /*0x14522518b*/\n  {\n    v74 = 0; /*0x1452251bc*/\n    sub_141110730(a3, &v77); /*0x1452251d1*/\n    v92 = v81; /*0x1452251de*/\n    if ( v81 == 1 ) /*0x1452251e6*/\n    {\n      v10 = v77; /*0x1452251ec*/\n      LODWORD(v89) = v77; /*0x1452251f3*/\n      if ( (_DWORD)v77 == 2259 ) /*0x145225201*/\n        goto LABEL_7; /*0x145225201*/\n    }\n    else\n    {\n      v11 = v79; /*0x14522528a*/\n      v12 = v80; /*0x145225291*/\n      v89 = v77; /*0x145225298*/\n      v90 = v78; /*0x1452252a6*/\n      v78 = 0; /*0x1452252b0*/\n      v79 = 0; /*0x1452252b7*/\n      v91[0] = v11; /*0x1452252be*/\n      v80 = 0; /*0x1452252c5*/\n      v91[1] = v12; /*0x1452252cc*/\n      sub_1408D8440(&v78); /*0x1452252d3*/\n      if ( (v92 & 1) == 0 ) /*0x1452252df*/\n      {\n        v87 = 0; /*0x145225a9d*/\n        sub_1452272F0(&v89); /*0x145225aaf*/\n        v44 = v91[0]; /*0x145225ac3*/\n        v45 = v91[1]; /*0x145225aca*/\n        v77 = v89; /*0x145225ad1*/\n        v78 = v90; /*0x145225ad8*/\n        v90 = 0; /*0x145225ae2*/\n        memset(v91, 0, sizeof(v91)); /*0x145225ae9*/\n        v79 = v44; /*0x145225af0*/\n        v80 = v45; /*0x145225afe*/\n        sub_1408AF940(&v64, &v77); /*0x145225b10*/\n        goto LABEL_31; /*0x145225b15*/\n      }\n      v10 = v89; /*0x1452252e5*/\n      if ( (_DWORD)v89 == 2259 ) /*0x1452252f3*/\n      {\nLABEL_7:\n        v87 = 0; /*0x145225207*/\n        sub_141113BC0(a3, &v77, -1); /*0x145225223*/\n        v73 = v81; /*0x145225230*/\n        if ( v81 == 1 ) /*0x145225238*/\n        {\n          v70 = v78; /*0x14522524c*/\n          v69 = v77; /*0x145225253*/\n          *(_QWORD *)&v78 = 0; /*0x14522525a*/\n          *((_QWORD *)&v78 + 1) = 15; /*0x145225265*/\n          LOBYTE(v77) = 0; /*0x145225270*/\n        }\n        else\n        {\n          v14 = v79; /*0x145225317*/\n          v15 = v80; /*0x14522531e*/\n          v69 = v77; /*0x145225325*/\n          v70 = v78; /*0x14522532c*/\n          v78 = 0; /*0x145225336*/\n          v79 = 0; /*0x14522533d*/\n          v71 = v14; /*0x145225344*/\n          v80 = 0; /*0x14522534b*/\n          v72 = v15; /*0x145225352*/\n        }\n        sub_140CE9260(&v77); /*0x145225360*/\n        if ( (v73 & 1) != 0 ) /*0x14522536c*/\n        {\n          v52 = v70; /*0x145225380*/\n          v51 = v69; /*0x145225384*/\n          *(_QWORD *)&v70 = 0; /*0x145225388*/\n          *((_QWORD *)&v70 + 1) = 15; /*0x145225393*/\n          LOBYTE(v69) = 0; /*0x14522539e*/\n          v88 = nullptr; /*0x1452253a5*/\n          sub_140E17BF0(&v77, &v51); /*0x1452253bb*/\n          v16 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1452253db*/\n                  off_1538E3BF8[0],\n                  184);\n          if ( !v16 ) /*0x1452253e1*/\n            sub_141320A60(184); /*0x145225c0d*/\n          v76 = (_QWORD *)v16; /*0x1452253f1*/\n          sub_140E01200(v16, &v77); /*0x1452253f8*/\n          v13 = (void (__fastcall ***)(_QWORD, __int64))v76; /*0x145225405*/\n          *v76 = off_15030D4A8; /*0x14522540c*/\n          *(_QWORD *)&v77 = &off_1502867F0; /*0x145225417*/\n          if ( v86 >= 0x10 ) /*0x145225429*/\n          {\n            v17 = v84; /*0x14522542b*/\n            if ( v86 + 1 >= 0x1000 ) /*0x14522543d*/\n            {\n              if ( (unsigned __int64)(v84 - 8 - *(_QWORD *)(v84 - 8)) >= 0x20 ) /*0x14522544e*/\n                goto LABEL_80; /*0x14522544e*/\n              v17 = *(_QWORD *)(v84 - 8); /*0x14522545b*/\n            }\n            sub_1500BAE10(v17); /*0x14522545e*/\n          }\n          v85 = 0; /*0x145225463*/\n          v86 = 15; /*0x14522546e*/\n          LOBYTE(v84) = 0; /*0x145225479*/\n          if ( v83 == 1 ) /*0x145225487*/\n            sub_140E48E90((char *)&v77 + 8); /*0x145225490*/\n          v88 = v13; /*0x145225495*/\n          if ( !(unsigned __int8)sub_140E09690(v13) ) /*0x1452254a7*/\n          {\n            v48 = 22; /*0x145225ba3*/\n            v49 = &off_1502723F0; /*0x145225bb1*/\n            v50 = 1; /*0x145225bb5*/\n            v88 = v13; /*0x145225bb9*/\n            sub_1452274F0(&v77, &v48); /*0x145225bcb*/\n            sub_1408AF940(&v64, &v77); /*0x145225bdc*/\n            sub_14002AF30(&v51); /*0x145225be5*/\n            sub_140CE9260(&v69); /*0x145225bf1*/\n            if ( (v92 & 1) != 0 ) /*0x145225bfd*/\n              goto LABEL_41; /*0x145225bfd*/\n            goto LABEL_32; /*0x145225bfd*/\n          }\n          if ( *((_QWORD *)&v52 + 1) >= 0x10u ) /*0x1452254b5*/\n          {\n            v18 = v51; /*0x1452254b7*/\n            if ( (unsigned __int64)(*((_QWORD *)&v52 + 1) + 1LL) >= 0x1000 ) /*0x1452254c6*/\n            {\n              if ( (unsigned __int64)(v51 - 8 - *(_QWORD *)(v51 - 8)) >= 0x20 ) /*0x1452254d7*/\n                goto LABEL_80; /*0x1452254d7*/\n              v18 = *(_QWORD *)(v51 - 8); /*0x1452254e4*/\n            }\n            sub_1500BAE10(v18); /*0x1452254e7*/\n          }\n          sub_140CE9260(&v69); /*0x1452254f3*/\n          goto LABEL_30; /*0x1452254f3*/\n        }\n        v75 = 0; /*0x145225b1a*/\n        sub_1452273F0(&v69); /*0x145225b2c*/\n        v46 = v71; /*0x145225b40*/\n        v47 = v72; /*0x145225b47*/\n        v77 = v69; /*0x145225b4e*/\n        v78 = v70; /*0x145225b55*/\n        v70 = 0; /*0x145225b5f*/\n        v71 = 0; /*0x145225b66*/\n        v79 = v46; /*0x145225b6d*/\n        v72 = 0; /*0x145225b74*/\n        v80 = v47; /*0x145225b7b*/\n        sub_1408AF940(&v64, &v77); /*0x145225b8d*/\n        sub_140CE9260(&v69); /*0x145225b99*/\nLABEL_31:\n        v13 = nullptr; /*0x14522550a*/\n        if ( (v92 & 1) != 0 ) /*0x145225514*/\n          goto LABEL_41; /*0x145225514*/\nLABEL_32:\n        v19 = *((_QWORD *)&v91[0] + 1); /*0x14522551a*/\n        if ( *((_QWORD *)&v91[0] + 1) ) /*0x145225524*/\n        {\n          v20 = *(_QWORD *)&v91[1]; /*0x14522552d*/\n          if ( *((_QWORD *)&v91[0] + 1) != *(_QWORD *)&v91[1] ) /*0x145225537*/\n          {\n            do /*0x145225552*/\n            {\n              sub_1408D8380((char *)v91 + 8, v19); /*0x145225546*/\n              v19 += 64; /*0x14522554b*/\n            }\n            while ( v19 != v20 ); /*0x145225552*/\n            v19 = *((_QWORD *)&v91[0] + 1); /*0x145225554*/\n          }\n          if ( (unsigned __int64)(*((_QWORD *)&v91[1] + 1) - v19) >= 0x1000 ) /*0x14522556c*/\n          {\n            if ( (unsigned __int64)(v19 - 8 - *(_QWORD *)(v19 - 8)) >= 0x20 ) /*0x14522557d*/\n              goto LABEL_80; /*0x14522557d*/\n            v19 = *(_QWORD *)(v19 - 8); /*0x145225587*/\n          }\n          sub_1500BAE10(v19); /*0x14522558d*/\n          memset((char *)v91 + 8, 0, 24); /*0x145225595*/\n        }\n        sub_1408D8440(&v90); /*0x1452255a7*/\nLABEL_41:\n        if ( v13 ) /*0x1452255af*/\n          (**v13)(v13, 1); /*0x1452255c0*/\n        v63 = v68; /*0x1452255cd*/\n        if ( v68 ) /*0x1452255d2*/\n        {\n          LODWORD(v58) = v64; /*0x1452255db*/\n          v21 = *((_QWORD *)&v64 + 1); /*0x1452255de*/\n          *((_QWORD *)&v64 + 1) = 0; /*0x1452255e5*/\n          *((_QWORD *)&v58 + 1) = v21; /*0x1452255f0*/\n          sub_14531A510(&v64); /*0x1452255f8*/\n          v92 = 1; /*0x1452255fd*/\n          LODWORD(v89) = v58; /*0x145225607*/\n          v22 = *((_QWORD *)&v58 + 1); /*0x14522560d*/\n          *((_QWORD *)&v58 + 1) = 0; /*0x145225611*/\n          *((_QWORD *)&v89 + 1) = v22; /*0x145225619*/\n          sub_14531A510(&v58); /*0x145225624*/\n          *(_DWORD *)(a1 + 48) = v89; /*0x14522562f*/\n          v23 = *((_QWORD *)&v89 + 1); /*0x145225632*/\n          *((_QWORD *)&v89 + 1) = 0; /*0x145225639*/\n          v24 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 56); /*0x145225644*/\n          *(_QWORD *)(a1 + 56) = v23; /*0x145225648*/\n          if ( v24 ) /*0x14522564f*/\n            (**v24)(v24, 1); /*0x14522565c*/\n          v56 = 0; /*0x145225665*/\n          v55 = 0; /*0x145225669*/\n          v54 = 0; /*0x14522566d*/\n          v53 = 0; /*0x145225671*/\n          v57 = 1; /*0x145225675*/\n        }\n        else\n        {\n          v58 = v64; /*0x14522568a*/\n          v25 = v66; /*0x14522568e*/\n          v26 = *((_QWORD *)&v65 + 1); /*0x145225695*/\n          v27 = v65; /*0x14522569c*/\n          v59 = v65; /*0x1452256a3*/\n          v60 = v66; /*0x1452256ab*/\n          v28 = *((_QWORD *)&v67 + 1); /*0x1452256af*/\n          v29 = v67; /*0x1452256b6*/\n          v67 = 0; /*0x1452256c0*/\n          v30 = *((_QWORD *)&v66 + 1); /*0x1452256c7*/\n          v65 = 0; /*0x1452256ce*/\n          v66 = 0; /*0x1452256d5*/\n          *(_QWORD *)&v61 = v30; /*0x1452256dc*/\n          *((_QWORD *)&v61 + 1) = v29; /*0x1452256e0*/\n          v62 = v28; /*0x1452256e4*/\n          sub_14531A510(&v64); /*0x1452256ec*/\n          v92 = 0; /*0x1452256f1*/\n          v89 = v58; /*0x1452256fc*/\n          v59 = 0; /*0x145225703*/\n          v60 = 0; /*0x145225707*/\n          *(_QWORD *)&v90 = v27; /*0x14522570f*/\n          *((_QWORD *)&v90 + 1) = v26; /*0x145225716*/\n          *(_QWORD *)&v91[0] = v25; /*0x14522571d*/\n          v61 = 0; /*0x145225724*/\n          v62 = 0; /*0x145225728*/\n          *((_QWORD *)&v91[0] + 1) = v30; /*0x145225730*/\n          *(_QWORD *)&v91[1] = v29; /*0x145225737*/\n          *((_QWORD *)&v91[1] + 1) = v28; /*0x14522573e*/\n          sub_14531A510(&v58); /*0x145225749*/\n          v78 = xmmword_1503631E0; /*0x145225755*/\n          v77 = *(_OWORD *)byte_1503631D0; /*0x145225763*/\n          v82 = 0; /*0x14522576a*/\n          v31 = *((_QWORD *)&v90 + 1); /*0x145225771*/\n          if ( *((_QWORD *)&v90 + 1) == *(_QWORD *)&v91[0] ) /*0x14522577f*/\n          {\n            sub_1408E9DB0(&v90, *((_QWORD *)&v90 + 1), &v77); /*0x1452257a4*/\n            if ( v82 == 1 && *((_QWORD *)&v80 + 1) >= 0x10u ) /*0x1452257be*/\n            {\n              v32 = v79; /*0x1452257c0*/\n              if ( (unsigned __int64)(*((_QWORD *)&v80 + 1) + 1LL) >= 0x1000 ) /*0x1452257d2*/\n              {\n                if ( (unsigned __int64)(v79 - 8 - *(_QWORD *)(v79 - 8)) >= 0x20 ) /*0x1452257e3*/\n                  goto LABEL_80; /*0x1452257e3*/\n                v32 = *(_QWORD *)(v79 - 8); /*0x1452257f0*/\n              }\n              sub_1500BAE10(v32); /*0x1452257f3*/\n            }\n          }\n          else\n          {\n            *(_OWORD *)(*((_QWORD *)&v90 + 1) + 16LL) = xmmword_1503631E0; /*0x145225781*/\n            *(_OWORD *)v31 = *(_OWORD *)byte_1503631D0; /*0x145225785*/\n            *(_BYTE *)(v31 + 80) = 0; /*0x145225788*/\n            *((_QWORD *)&v90 + 1) += 88LL; /*0x14522578c*/\n          }\n          v33 = v91[0]; /*0x145225806*/\n          v34 = v91[1]; /*0x14522580d*/\n          v77 = v89; /*0x145225814*/\n          v78 = v90; /*0x14522581b*/\n          v90 = 0; /*0x145225825*/\n          memset(v91, 0, sizeof(v91)); /*0x14522582c*/\n          v79 = v33; /*0x145225833*/\n          v80 = v34; /*0x145225841*/\n          sub_1408AF940(&v53, &v77); /*0x145225853*/\n        }\n        sub_14531A510(&v89); /*0x145225860*/\n        v92 = v57; /*0x145225869*/\n        if ( (v57 & 1) != 0 ) /*0x145225871*/\n        {\n          *(_OWORD *)(a2 + 48) = 0; /*0x145225876*/\n          *(_OWORD *)(a2 + 32) = 0; /*0x14522587a*/\n          *(_OWORD *)(a2 + 16) = 0; /*0x14522587e*/\n          *(_OWORD *)a2 = 0; /*0x145225882*/\n          *(_QWORD *)(a2 + 64) = 0; /*0x145225885*/\n          *(_BYTE *)(a2 + 64) = 1; /*0x14522588d*/\n          return a2; /*0x145225891*/\n        }\n        v89 = v53; /*0x14522589e*/\n        v35 = *((_QWORD *)&v54 + 1); /*0x1452258a9*/\n        v90 = v54; /*0x1452258ad*/\n        v36 = v55; /*0x1452258b4*/\n        v54 = 0; /*0x1452258bb*/\n        v37 = v55; /*0x1452258bf*/\n        v55 = 0; /*0x1452258c3*/\n        v91[0] = v36; /*0x1452258c7*/\n        v38 = v56; /*0x1452258ce*/\n        v56 = 0; /*0x1452258d2*/\n        v91[1] = v38; /*0x1452258d6*/\n        sub_1408D8440(&v54); /*0x1452258dd*/\n        v78 = xmmword_15037D6D8; /*0x1452258f0*/\n        v77 = *(_OWORD *)&qword_15037D6C8; /*0x1452258fe*/\n        v82 = 0; /*0x145225905*/\n        if ( v35 == v37 ) /*0x14522590f*/\n        {\n          sub_1408E9DB0(&v90, v35, &v77); /*0x145225936*/\n          if ( v82 == 1 && *((_QWORD *)&v80 + 1) >= 0x10u ) /*0x145225950*/\n          {\n            v39 = v79; /*0x145225952*/\n            if ( (unsigned __int64)(*((_QWORD *)&v80 + 1) + 1LL) >= 0x1000 ) /*0x145225964*/\n            {\n              if ( (unsigned __int64)(v79 - 8 - *(_QWORD *)(v79 - 8)) >= 0x20 ) /*0x145225975*/\n                goto LABEL_80; /*0x145225975*/\n              v39 = *(_QWORD *)(v79 - 8); /*0x145225982*/\n            }\n            sub_1500BAE10(v39); /*0x145225985*/\n          }\n        }\n        else\n        {\n          *(_OWORD *)(v35 + 16) = xmmword_15037D6D8; /*0x145225911*/\n          *(_OWORD *)v35 = *(_OWORD *)&qword_15037D6C8; /*0x145225915*/\n          *(_BYTE *)(v35 + 80) = 0; /*0x145225918*/\n          *((_QWORD *)&v90 + 1) = v35 + 88; /*0x145225920*/\n        }\n        v40 = v91[0]; /*0x14522599f*/\n        v41 = v91[1]; /*0x1452259a6*/\n        v77 = v89; /*0x1452259ad*/\n        v78 = v90; /*0x1452259b4*/\n        v90 = 0; /*0x1452259c5*/\n        memset(v91, 0, sizeof(v91)); /*0x1452259cc*/\n        v79 = v40; /*0x1452259d3*/\n        v80 = v41; /*0x1452259e1*/\n        sub_1408AF940(a2, &v77); /*0x1452259f2*/\n        if ( (v92 & 1) != 0 ) /*0x1452259ff*/\n          return a2; /*0x1452259ff*/\n        v42 = *((_QWORD *)&v91[0] + 1); /*0x145225a05*/\n        if ( !*((_QWORD *)&v91[0] + 1) ) /*0x145225a0f*/\n        {\nLABEL_75:\n          sub_1408D8440(&v90); /*0x145225a90*/\n          return a2; /*0x145225a98*/\n        }\n        v43 = *(_QWORD *)&v91[1]; /*0x145225a18*/\n        if ( *((_QWORD *)&v91[0] + 1) != *(_QWORD *)&v91[1] ) /*0x145225a22*/\n        {\n          do /*0x145225a42*/\n          {\n            sub_1408D8380((char *)v91 + 8, v42); /*0x145225a36*/\n            v42 += 64; /*0x145225a3b*/\n          }\n          while ( v42 != v43 ); /*0x145225a42*/\n          v42 = *((_QWORD *)&v91[0] + 1); /*0x145225a44*/\n        }\n        if ( (unsigned __int64)(*((_QWORD *)&v91[1] + 1) - v42) < 0x1000 ) /*0x145225a5c*/\n        {\nLABEL_74:\n          sub_1500BAE10(v42); /*0x145225a7a*/\n          memset((char *)v91 + 8, 0, 24); /*0x145225a85*/\n          goto LABEL_75; /*0x145225a85*/\n        }\n        if ( (unsigned __int64)(v42 - 8 - *(_QWORD *)(v42 - 8)) < 0x20 ) /*0x145225a6d*/\n        {\n          v42 = *(_QWORD *)(v42 - 8); /*0x145225a77*/\n          goto LABEL_74; /*0x145225a77*/\n        }\nLABEL_80:\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x145225c18*/\n      }\n    }\n    *(_QWORD *)(a3 + 56) = *(_QWORD *)(a3 + 48); /*0x1452252fd*/\n    v13 = nullptr; /*0x145225301*/\nLABEL_30:\n    v68 = 1; /*0x1452254f8*/\n    LODWORD(v64) = v10; /*0x1452254ff*/\n    *((_QWORD *)&v64 + 1) = v13; /*0x145225503*/\n    goto LABEL_31; /*0x145225503*/\n  }\n  sub_145319CB0(a2, a4, a3, a1 + 48); /*0x145225199*/\n  return a2; /*0x1452251a1*/\n}",
  "refs": [
    {
      "addr": "0x141110730",
      "name": "sub_141110730"
    },
    {
      "addr": "0x1408d8440",
      "name": "sub_1408D8440"
    },
    {
      "addr": "0x1452272f0",
      "name": "sub_1452272F0"
    },
    {
      "addr": "0x1408af940",
      "name": "sub_1408AF940"
    },
    {
      "addr": "0x141113bc0",
      "name": "sub_141113BC0"
    },
    {
      "addr": "0x140ce9260",
      "name": "sub_140CE9260"
    },
    {
      "addr": "0x140e17bf0",
      "name": "sub_140E17BF0"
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
      "addr": "0x140e01200",
      "name": "sub_140E01200"
    },
    {
      "addr": "0x15030d4a8",
      "name": "off_15030D4A8"
    },
    {
      "addr": "0x1502867f0",
      "name": "off_1502867F0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x140e48e90",
      "name": "sub_140E48E90"
    },
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x1452274f0",
      "name": "sub_1452274F0"
    },
    {
      "addr": "0x14002af30",
      "name": "sub_14002AF30"
    },
    {
      "addr": "0x140e09690",
      "name": "sub_140E09690"
    },
    {
      "addr": "0x1452273f0",
      "name": "sub_1452273F0"
    },
    {
      "addr": "0x1408d8380",
      "name": "sub_1408D8380"
    },
    {
      "addr": "0x14531a510",
      "name": "sub_14531A510"
    },
    {
      "addr": "0x1503631e0",
      "name": "xmmword_1503631E0"
    },
    {
      "addr": "0x1503631d0",
      "name": "byte_1503631D0"
    },
    {
      "addr": "0x1408e9db0",
      "name": "sub_1408E9DB0"
    },
    {
      "addr": "0x15037d6d8",
      "name": "xmmword_15037D6D8"
    },
    {
      "addr": "0x15037d6c8",
      "name": "qword_15037D6C8"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x145319cb0",
      "name": "sub_145319CB0"
    }
  ]
}
```
