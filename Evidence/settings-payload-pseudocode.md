# RequestNetworkSettings payload and exact selector entry

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Read-only IDA capture.

```json
{
  "decompiled": [
    {
      "addr": "0x146C7CBB0",
      "code": "__int64 __fastcall sub_146C7CBB0(__int64 a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  int v8; // r14d\n\n  v8 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 96LL))(a1); /*0x146c7cbd4*/\n  if ( (a4 & 0x100000000LL) != 0 ) /*0x146c7cbdc*/\n    v8 = a4; /*0x146c7cbdc*/\n  (*(void (__fastcall **)(__int64))(*(_QWORD *)a1 + 8LL))(a1); /*0x146c7cbee*/\n  if ( (unsigned int)(v8 - 3) < 2 || v8 == 5 ) /*0x146c7cc01*/\n    return sub_146D50BD0(a3, a1 + 48, a2); /*0x146c7cc17*/\n  else\n    return _guard_dispatch_icall_fptr(); /*0x146c7cc44*/\n}",
      "refs": [
        {
          "addr": "0x146d50bd0",
          "name": "sub_146D50BD0"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        }
      ]
    },
    {
      "addr": "0x146C7CC50",
      "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_146C7CC50(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int128 v5; // xmm2\n  __int128 v6; // xmm3\n  __int128 v7; // xmm2\n  __int128 v8; // xmm3\n  __int64 v9; // rbx\n  __int64 v10; // r14\n  __int128 v12; // xmm2\n  __int128 v13; // xmm3\n  __int128 v14; // xmm2\n  __int128 v15; // xmm3\n  __int64 v16; // r14\n  _OWORD v17[4]; // [rsp+78h] [rbp-50h] BYREF\n  _OWORD v18[4]; // [rsp+B8h] [rbp-10h] BYREF\n  int v19; // [rsp+F8h] [rbp+30h] BYREF\n  __int64 (__fastcall ***v20)(); // [rsp+100h] [rbp+38h]\n  char v21; // [rsp+108h] [rbp+40h]\n  __int128 v22; // [rsp+110h] [rbp+48h] BYREF\n  __int128 v23; // [rsp+120h] [rbp+58h] BYREF\n  __int128 v24; // [rsp+130h] [rbp+68h]\n  __int128 v25; // [rsp+140h] [rbp+78h]\n  char v26; // [rsp+150h] [rbp+88h]\n  __int128 v27; // [rsp+158h] [rbp+90h] BYREF\n  __int128 v28; // [rsp+168h] [rbp+A0h] BYREF\n  _OWORD v29[2]; // [rsp+178h] [rbp+B0h] BYREF\n  char v30; // [rsp+198h] [rbp+D0h]\n  __int64 v31; // [rsp+1A0h] [rbp+D8h]\n\n  v31 = -2; /*0x146c7cc6c*/\n  (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)a1 + 128LL))(a1, &v22); /*0x146c7cc8b*/\n  v30 = v26; /*0x146c7cc98*/\n  if ( v26 ) /*0x146c7cca0*/\n  {\n    if ( *(_BYTE *)(a3 + 64) || *(_QWORD *)(a3 + 48) != *(_QWORD *)(a3 + 56) ) /*0x146c7ccb4*/\n    {\n      v19 = 104; /*0x146c7ce14*/\n      v20 = &off_1502723F0; /*0x146c7ce22*/\n      v21 = 1; /*0x146c7ce26*/\n      sub_14110F080(&v27, &v19); /*0x146c7ce38*/\n      sub_1408AF940(&v22, &v27); /*0x146c7ce44*/\n      v30 = v26; /*0x146c7ce50*/\n      if ( !v26 ) /*0x146c7ce58*/\n      {\n        v12 = v24; /*0x146c7ce66*/\n        v13 = v25; /*0x146c7ce6a*/\n        v27 = v22; /*0x146c7ce6e*/\n        v28 = v23; /*0x146c7ce79*/\n        v23 = 0; /*0x146c7ce83*/\n        v24 = 0; /*0x146c7ce87*/\n        v29[0] = v12; /*0x146c7ce8b*/\n        v25 = 0; /*0x146c7ce92*/\n        v29[1] = v13; /*0x146c7ce96*/\n        sub_1408D8440(&v23); /*0x146c7ce9d*/\n        sub_146C7CFF0(&v27); /*0x146c7ceaa*/\n        v14 = v29[0]; /*0x146c7cebe*/\n        v15 = v29[1]; /*0x146c7cec5*/\n        v18[0] = v27; /*0x146c7cecc*/\n        v18[1] = v28; /*0x146c7ced0*/\n        v28 = 0; /*0x146c7ced4*/\n        memset(v29, 0, sizeof(v29)); /*0x146c7cedb*/\n        v18[2] = v14; /*0x146c7cee2*/\n        v18[3] = v15; /*0x146c7ceed*/\n        sub_1408AF940(a2, v18); /*0x146c7cef8*/\n        if ( (v30 & 1) != 0 ) /*0x146c7cf05*/\n          return a2; /*0x146c7cf05*/\n        v9 = *((_QWORD *)&v29[0] + 1); /*0x146c7cf0b*/\n        if ( !*((_QWORD *)&v29[0] + 1) ) /*0x146c7cf15*/\n          goto LABEL_14; /*0x146c7cf15*/\n        v16 = *(_QWORD *)&v29[1]; /*0x146c7cf22*/\n        if ( *((_QWORD *)&v29[0] + 1) == *(_QWORD *)&v29[1] ) /*0x146c7cf2c*/\n          goto LABEL_10; /*0x146c7cf2c*/\n        do /*0x146c7cf44*/\n        {\n          sub_1408D8380((char *)v29 + 8, v9); /*0x146c7cf38*/\n          v9 += 64; /*0x146c7cf3d*/\n        }\n        while ( v9 != v16 ); /*0x146c7cf44*/\n        goto LABEL_9; /*0x146c7cf44*/\n      }\n    }\n    *(_BYTE *)(a2 + 64) = 1; /*0x146c7ccba*/\n  }\n  else\n  {\n    v5 = v24; /*0x146c7cccb*/\n    v6 = v25; /*0x146c7cccf*/\n    v27 = v22; /*0x146c7ccd3*/\n    v28 = v23; /*0x146c7ccde*/\n    v23 = 0; /*0x146c7cce8*/\n    v24 = 0; /*0x146c7ccec*/\n    v29[0] = v5; /*0x146c7ccf0*/\n    v25 = 0; /*0x146c7ccf7*/\n    v29[1] = v6; /*0x146c7ccfb*/\n    sub_1408D8440(&v23); /*0x146c7cd02*/\n    sub_146C7CFF0(&v27); /*0x146c7cd0f*/\n    v7 = v29[0]; /*0x146c7cd23*/\n    v8 = v29[1]; /*0x146c7cd2a*/\n    v17[0] = v27; /*0x146c7cd31*/\n    v17[1] = v28; /*0x146c7cd35*/\n    v28 = 0; /*0x146c7cd39*/\n    memset(v29, 0, sizeof(v29)); /*0x146c7cd40*/\n    v17[2] = v7; /*0x146c7cd47*/\n    v17[3] = v8; /*0x146c7cd52*/\n    sub_1408AF940(a2, v17); /*0x146c7cd5d*/\n    if ( (v30 & 1) == 0 ) /*0x146c7cd6a*/\n    {\n      v9 = *((_QWORD *)&v29[0] + 1); /*0x146c7cd70*/\n      if ( !*((_QWORD *)&v29[0] + 1) ) /*0x146c7cd7a*/\n      {\nLABEL_14:\n        sub_1408D8440(&v28); /*0x146c7cdf0*/\n        return a2; /*0x146c7cdf7*/\n      }\n      v10 = *(_QWORD *)&v29[1]; /*0x146c7cd83*/\n      if ( *((_QWORD *)&v29[0] + 1) == *(_QWORD *)&v29[1] ) /*0x146c7cd8d*/\n      {\nLABEL_10:\n        if ( (unsigned __int64)(*((_QWORD *)&v29[1] + 1) - v9) >= 0x1000 ) /*0x146c7cdbc*/\n        {\n          if ( (unsigned __int64)(v9 - 8 - *(_QWORD *)(v9 - 8)) >= 0x20 ) /*0x146c7cdcd*/\n            invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x146c7cf5e*/\n          v9 = *(_QWORD *)(v9 - 8); /*0x146c7cdd7*/\n        }\n        sub_1500BAE10(v9); /*0x146c7cddd*/\n        memset((char *)v29 + 8, 0, 24); /*0x146c7cde5*/\n        goto LABEL_14; /*0x146c7cde5*/\n      }\n      do /*0x146c7cda2*/\n      {\n        sub_1408D8380((char *)v29 + 8, v9); /*0x146c7cd96*/\n        v9 += 64; /*0x146c7cd9b*/\n      }\n      while ( v9 != v10 ); /*0x146c7cda2*/\nLABEL_9:\n      v9 = *((_QWORD *)&v29[0] + 1); /*0x146c7cda4*/\n      goto LABEL_10; /*0x146c7cda4*/\n    }\n  }\n  return a2; /*0x146c7cdff*/\n}",
      "refs": [
        {
          "addr": "0x1502723f0",
          "name": "off_1502723F0"
        },
        {
          "addr": "0x14110f080",
          "name": "sub_14110F080"
        },
        {
          "addr": "0x1408af940",
          "name": "sub_1408AF940"
        },
        {
          "addr": "0x1408d8440",
          "name": "sub_1408D8440"
        },
        {
          "addr": "0x146c7cff0",
          "name": "sub_146C7CFF0"
        },
        {
          "addr": "0x1408d8380",
          "name": "sub_1408D8380"
        },
        {
          "addr": "0x150cce8d0",
          "name": "_invoke_watson"
        },
        {
          "addr": "0x1500bae10",
          "name": "sub_1500BAE10"
        }
      ]
    },
    {
      "addr": "0x146C7D720",
      "code": "// Hidden C++ exception states: #wind=5\n__int64 __fastcall sub_146C7D720(_DWORD *a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  int v8; // r15d\n  _DWORD *v9; // rdi\n  int v11; // eax\n  __int128 v12; // xmm2\n  __int128 v13; // xmm3\n  __int64 v14; // rdx\n  __int64 v15; // rcx\n  __int128 v16; // xmm2\n  __int64 v17; // r15\n  __int64 v18; // r12\n  __int128 v19; // xmm6\n  __int64 v20; // rbx\n  __int128 v21; // xmm7\n  __int64 v22; // r14\n  __int128 v23; // xmm9\n  __int64 v24; // rcx\n  __int128 v25; // xmm1\n  __int128 v26; // xmm2\n  __int64 v27; // r14\n  __int64 v28; // r15\n  __int64 v29; // rbx\n  __int128 v30; // xmm0\n  __int64 v31; // r14\n  __int128 v32; // xmm0\n  __int64 v33; // rcx\n  __int128 v34; // xmm1\n  __int128 v35; // xmm2\n  __int64 v36; // r14\n  __int64 v37; // r15\n  __int128 v38; // [rsp+B8h] [rbp-50h]\n  __int128 v39; // [rsp+C8h] [rbp-40h] BYREF\n  __int64 v40; // [rsp+D8h] [rbp-30h]\n  __int128 v41; // [rsp+E0h] [rbp-28h]\n  __int64 v42; // [rsp+F0h] [rbp-18h]\n  char v43; // [rsp+F8h] [rbp-10h]\n  __int128 v44; // [rsp+108h] [rbp+0h]\n  _OWORD v45[3]; // [rsp+118h] [rbp+10h] BYREF\n  __int128 v46; // [rsp+148h] [rbp+40h] BYREF\n  __int128 v47; // [rsp+158h] [rbp+50h] BYREF\n  __int128 v48; // [rsp+168h] [rbp+60h]\n  __int128 v49; // [rsp+178h] [rbp+70h]\n  __int64 v50; // [rsp+188h] [rbp+80h]\n  __int128 v51; // [rsp+198h] [rbp+90h]\n  __int128 v52; // [rsp+1A8h] [rbp+A0h] BYREF\n  __int128 v53; // [rsp+1B8h] [rbp+B0h]\n  __int128 v54; // [rsp+1C8h] [rbp+C0h]\n  char v55; // [rsp+1D8h] [rbp+D0h]\n  __int128 v56; // [rsp+1E8h] [rbp+E0h] BYREF\n  __int128 v57; // [rsp+1F8h] [rbp+F0h] BYREF\n  _OWORD v58[2]; // [rsp+208h] [rbp+100h] BYREF\n  char v59; // [rsp+228h] [rbp+120h]\n  char v60; // [rsp+238h] [rbp+130h]\n  __int128 v61; // [rsp+248h] [rbp+140h]\n  __int128 v62; // [rsp+258h] [rbp+150h] BYREF\n  _OWORD v63[2]; // [rsp+268h] [rbp+160h] BYREF\n  char v64; // [rsp+288h] [rbp+180h]\n  __int64 v65; // [rsp+290h] [rbp+188h]\n\n  v65 = -2; /*0x146c7d757*/\n  v8 = (*(__int64 (__fastcall **)(_DWORD *))(*(_QWORD *)a1 + 96LL))(a1); /*0x146c7d77b*/\n  v9 = a1 + 12; /*0x146c7d77e*/\n  (*(void (__fastcall **)(_DWORD *))(*(_QWORD *)a1 + 8LL))(a1); /*0x146c7d78e*/\n  if ( (unsigned int)(v8 - 3) >= 2 && v8 != 5 ) /*0x146c7d7a1*/\n  {\n    sub_141110730(a3, (__int64)&v56); /*0x146c7d7f1*/\n    v64 = v59; /*0x146c7d7fd*/\n    if ( v59 ) /*0x146c7d805*/\n    {\n      v11 = v56; /*0x146c7d807*/\n      if ( (_DWORD)v56 != 2259 ) /*0x146c7d812*/\n        *(_QWORD *)(a3 + 56) = *(_QWORD *)(a3 + 48); /*0x146c7d818*/\n      v55 = 1; /*0x146c7d81c*/\n      LODWORD(v51) = v11; /*0x146c7d823*/\n    }\n    else\n    {\n      v12 = v58[0]; /*0x146c7d83c*/\n      v13 = v58[1]; /*0x146c7d843*/\n      v61 = v56; /*0x146c7d84a*/\n      v62 = v57; /*0x146c7d85f*/\n      v57 = 0; /*0x146c7d869*/\n      memset(v58, 0, sizeof(v58)); /*0x146c7d870*/\n      v63[0] = v12; /*0x146c7d877*/\n      v63[1] = v13; /*0x146c7d885*/\n      sub_1408D8440(&v57); /*0x146c7d88c*/\n      v57 = xmmword_150568890; /*0x146c7d898*/\n      v56 = *(_OWORD *)byte_150568880; /*0x146c7d8a6*/\n      v60 = 0; /*0x146c7d8ad*/\n      v14 = *((_QWORD *)&v62 + 1); /*0x146c7d8b4*/\n      if ( *((_QWORD *)&v62 + 1) == *(_QWORD *)&v63[0] ) /*0x146c7d8c2*/\n      {\n        sub_1408E9DB0(&v62, *((_QWORD *)&v62 + 1), &v56); /*0x146c7d8e3*/\n        if ( v60 == 1 && *((_QWORD *)&v58[1] + 1) >= 0x10u ) /*0x146c7d8fd*/\n        {\n          v15 = *(_QWORD *)&v58[0]; /*0x146c7d8ff*/\n          if ( (unsigned __int64)(*((_QWORD *)&v58[1] + 1) + 1LL) >= 0x1000 ) /*0x146c7d911*/\n          {\n            if ( (unsigned __int64)(*(_QWORD *)&v58[0] - 8LL - *(_QWORD *)(*(_QWORD *)&v58[0] - 8LL)) >= 0x20 ) /*0x146c7d922*/\n              goto LABEL_67; /*0x146c7d922*/\n            v15 = *(_QWORD *)(*(_QWORD *)&v58[0] - 8LL); /*0x146c7d92f*/\n          }\n          sub_1500BAE10(v15); /*0x146c7d932*/\n        }\n      }\n      else\n      {\n        *(_OWORD *)(*((_QWORD *)&v62 + 1) + 16LL) = xmmword_150568890; /*0x146c7d8c4*/\n        *(_OWORD *)v14 = *(_OWORD *)byte_150568880; /*0x146c7d8c8*/\n        *(_BYTE *)(v14 + 80) = 0; /*0x146c7d8cb*/\n        *((_QWORD *)&v62 + 1) += 88LL; /*0x146c7d8cf*/\n      }\n      v16 = v63[0]; /*0x146c7d945*/\n      v44 = v61; /*0x146c7d94c*/\n      v56 = v61; /*0x146c7d950*/\n      memset(v45, 0, sizeof(v45)); /*0x146c7d961*/\n      v55 = 0; /*0x146c7d96d*/\n      v51 = v61; /*0x146c7d974*/\n      v57 = 0; /*0x146c7d97b*/\n      memset(v58, 0, sizeof(v58)); /*0x146c7d982*/\n      v52 = v62; /*0x146c7d98d*/\n      v62 = 0; /*0x146c7d9a6*/\n      memset(v63, 0, sizeof(v63)); /*0x146c7d9ad*/\n      v53 = v16; /*0x146c7d9b4*/\n      v54 = v63[1]; /*0x146c7d9c9*/\n      sub_1408D8440(&v57); /*0x146c7d9d0*/\n      sub_1408D8440(v45); /*0x146c7da4f*/\n      if ( (v64 & 1) == 0 ) /*0x146c7da5b*/\n      {\n        v17 = *((_QWORD *)&v63[0] + 1); /*0x146c7da61*/\n        if ( *((_QWORD *)&v63[0] + 1) ) /*0x146c7da6b*/\n        {\n          v18 = *(_QWORD *)&v63[1]; /*0x146c7da74*/\n          if ( *((_QWORD *)&v63[0] + 1) != *(_QWORD *)&v63[1] ) /*0x146c7da7e*/\n          {\n            do /*0x146c7da92*/\n            {\n              sub_1408D8380((char *)v63 + 8, v17); /*0x146c7da86*/\n              v17 += 64; /*0x146c7da8b*/\n            }\n            while ( v17 != v18 ); /*0x146c7da92*/\n            v17 = *((_QWORD *)&v63[0] + 1); /*0x146c7da94*/\n          }\n          if ( (unsigned __int64)(*((_QWORD *)&v63[1] + 1) - v17) >= 0x1000 ) /*0x146c7daac*/\n          {\n            if ( (unsigned __int64)(v17 - 8 - *(_QWORD *)(v17 - 8)) >= 0x20 ) /*0x146c7dabd*/\n              goto LABEL_67; /*0x146c7dabd*/\n            v17 = *(_QWORD *)(v17 - 8); /*0x146c7dac7*/\n          }\n          sub_1500BAE10(v17); /*0x146c7dacd*/\n          memset((char *)v63 + 8, 0, 24); /*0x146c7dad5*/\n        }\n        sub_1408D8440(&v62); /*0x146c7dae4*/\n      }\n    }\n    v43 = v55; /*0x146c7daf0*/\n    if ( (v55 & 1) != 0 ) /*0x146c7daf5*/\n    {\n      *v9 = v51; /*0x146c7dafd*/\n      v49 = 0; /*0x146c7db02*/\n      v48 = 0; /*0x146c7db06*/\n      v47 = 0; /*0x146c7db0a*/\n      v46 = 0; /*0x146c7db0e*/\n      v50 = 1; /*0x146c7db12*/\n    }\n    else\n    {\n      v19 = v52; /*0x146c7db30*/\n      v38 = v51; /*0x146c7db37*/\n      v20 = *((_QWORD *)&v52 + 1); /*0x146c7db46*/\n      v21 = v53; /*0x146c7db4d*/\n      v52 = 0; /*0x146c7db58*/\n      v22 = v53; /*0x146c7db60*/\n      v53 = 0; /*0x146c7db67*/\n      v23 = v54; /*0x146c7db6f*/\n      v54 = 0; /*0x146c7db77*/\n      sub_1408D8440(&v52); /*0x146c7db7f*/\n      v64 = 0; /*0x146c7db84*/\n      v61 = v38; /*0x146c7db8f*/\n      v39 = 0; /*0x146c7db96*/\n      v40 = 0; /*0x146c7db9b*/\n      v62 = v19; /*0x146c7dba3*/\n      v41 = 0; /*0x146c7dbaa*/\n      v42 = 0; /*0x146c7dbaf*/\n      v63[0] = v21; /*0x146c7dbb7*/\n      v63[1] = v23; /*0x146c7dbbe*/\n      sub_1408D8440(&v39); /*0x146c7dbc9*/\n      v57 = xmmword_1503631E0; /*0x146c7dbdc*/\n      v56 = *(_OWORD *)byte_1503631D0; /*0x146c7dbea*/\n      v60 = 0; /*0x146c7dbf1*/\n      if ( v20 == v22 ) /*0x146c7dbfb*/\n      {\n        sub_1408E9DB0(&v62, v20, &v56); /*0x146c7dc22*/\n        if ( v60 == 1 && *((_QWORD *)&v58[1] + 1) >= 0x10u ) /*0x146c7dc3c*/\n        {\n          v24 = *(_QWORD *)&v58[0]; /*0x146c7dc3e*/\n          if ( (unsigned __int64)(*((_QWORD *)&v58[1] + 1) + 1LL) >= 0x1000 ) /*0x146c7dc50*/\n          {\n            if ( (unsigned __int64)(*(_QWORD *)&v58[0] - 8LL - *(_QWORD *)(*(_QWORD *)&v58[0] - 8LL)) >= 0x20 ) /*0x146c7dc61*/\n              goto LABEL_67; /*0x146c7dc61*/\n            v24 = *(_QWORD *)(*(_QWORD *)&v58[0] - 8LL); /*0x146c7dc6e*/\n          }\n          sub_1500BAE10(v24); /*0x146c7dc71*/\n        }\n      }\n      else\n      {\n        *(_OWORD *)(v20 + 16) = xmmword_1503631E0; /*0x146c7dbfd*/\n        *(_OWORD *)v20 = *(_OWORD *)byte_1503631D0; /*0x146c7dc01*/\n        *(_BYTE *)(v20 + 80) = 0; /*0x146c7dc04*/\n        *((_QWORD *)&v62 + 1) = v20 + 88; /*0x146c7dc0c*/\n      }\n      v25 = v63[0]; /*0x146c7dc8b*/\n      v26 = v63[1]; /*0x146c7dc92*/\n      v56 = v61; /*0x146c7dc99*/\n      v57 = v62; /*0x146c7dca0*/\n      v62 = 0; /*0x146c7dcb1*/\n      memset(v63, 0, sizeof(v63)); /*0x146c7dcb8*/\n      v58[0] = v25; /*0x146c7dcbf*/\n      v58[1] = v26; /*0x146c7dccd*/\n      sub_1408AF940(&v46, &v56); /*0x146c7dcdf*/\n      if ( (v64 & 1) == 0 ) /*0x146c7dcec*/\n      {\n        v27 = *((_QWORD *)&v63[0] + 1); /*0x146c7dcf2*/\n        if ( *((_QWORD *)&v63[0] + 1) ) /*0x146c7dcfc*/\n        {\n          v28 = *(_QWORD *)&v63[1]; /*0x146c7dd09*/\n          if ( *((_QWORD *)&v63[0] + 1) != *(_QWORD *)&v63[1] ) /*0x146c7dd13*/\n          {\n            do /*0x146c7dd32*/\n            {\n              sub_1408D8380((char *)v63 + 8, v27); /*0x146c7dd26*/\n              v27 += 64; /*0x146c7dd2b*/\n            }\n            while ( v27 != v28 ); /*0x146c7dd32*/\n            v27 = *((_QWORD *)&v63[0] + 1); /*0x146c7dd34*/\n          }\n          if ( (unsigned __int64)(*((_QWORD *)&v63[1] + 1) - v27) >= 0x1000 ) /*0x146c7dd4c*/\n          {\n            if ( (unsigned __int64)(v27 - 8 - *(_QWORD *)(v27 - 8)) >= 0x20 ) /*0x146c7dd5d*/\n              goto LABEL_67; /*0x146c7dd5d*/\n            v27 = *(_QWORD *)(v27 - 8); /*0x146c7dd67*/\n          }\n          sub_1500BAE10(v27); /*0x146c7dd6d*/\n          memset((char *)v63 + 8, 0, 24); /*0x146c7dd75*/\n        }\n        sub_1408D8440(&v62); /*0x146c7dd83*/\n      }\n    }\n    v64 = v50; /*0x146c7dd8f*/\n    if ( (v50 & 1) != 0 ) /*0x146c7dd97*/\n    {\n      *(_OWORD *)(a2 + 48) = 0; /*0x146c7dd9c*/\n      *(_OWORD *)(a2 + 32) = 0; /*0x146c7dda0*/\n      *(_OWORD *)(a2 + 16) = 0; /*0x146c7dda4*/\n      *(_OWORD *)a2 = 0; /*0x146c7dda8*/\n      *(_QWORD *)(a2 + 64) = 0; /*0x146c7ddab*/\n      *(_BYTE *)(a2 + 64) = 1; /*0x146c7ddb3*/\n      return a2; /*0x146c7ddb7*/\n    }\n    v61 = v46; /*0x146c7ddc4*/\n    v29 = *((_QWORD *)&v47 + 1); /*0x146c7ddcf*/\n    v62 = v47; /*0x146c7ddd3*/\n    v30 = v48; /*0x146c7ddda*/\n    v47 = 0; /*0x146c7dde1*/\n    v31 = v48; /*0x146c7dde5*/\n    v48 = 0; /*0x146c7dde9*/\n    v63[0] = v30; /*0x146c7dded*/\n    v32 = v49; /*0x146c7ddf4*/\n    v49 = 0; /*0x146c7ddf8*/\n    v63[1] = v32; /*0x146c7ddfc*/\n    sub_1408D8440(&v47); /*0x146c7de03*/\n    v57 = xmmword_15037D6D8; /*0x146c7de16*/\n    v56 = *(_OWORD *)&qword_15037D6C8; /*0x146c7de24*/\n    v60 = 0; /*0x146c7de2b*/\n    if ( v29 == v31 ) /*0x146c7de35*/\n    {\n      sub_1408E9DB0(&v62, v29, &v56); /*0x146c7de5c*/\n      if ( v60 == 1 && *((_QWORD *)&v58[1] + 1) >= 0x10u ) /*0x146c7de76*/\n      {\n        v33 = *(_QWORD *)&v58[0]; /*0x146c7de78*/\n        if ( (unsigned __int64)(*((_QWORD *)&v58[1] + 1) + 1LL) >= 0x1000 ) /*0x146c7de8a*/\n        {\n          if ( (unsigned __int64)(*(_QWORD *)&v58[0] - 8LL - *(_QWORD *)(*(_QWORD *)&v58[0] - 8LL)) >= 0x20 ) /*0x146c7de9b*/\n            goto LABEL_67; /*0x146c7de9b*/\n          v33 = *(_QWORD *)(*(_QWORD *)&v58[0] - 8LL); /*0x146c7dea8*/\n        }\n        sub_1500BAE10(v33); /*0x146c7deab*/\n      }\n    }\n    else\n    {\n      *(_OWORD *)(v29 + 16) = xmmword_15037D6D8; /*0x146c7de37*/\n      *(_OWORD *)v29 = *(_OWORD *)&qword_15037D6C8; /*0x146c7de3b*/\n      *(_BYTE *)(v29 + 80) = 0; /*0x146c7de3e*/\n      *((_QWORD *)&v62 + 1) = v29 + 88; /*0x146c7de46*/\n    }\n    v34 = v63[0]; /*0x146c7dec5*/\n    v35 = v63[1]; /*0x146c7decc*/\n    v56 = v61; /*0x146c7ded3*/\n    v57 = v62; /*0x146c7deda*/\n    v62 = 0; /*0x146c7deeb*/\n    memset(v63, 0, sizeof(v63)); /*0x146c7def2*/\n    v58[0] = v34; /*0x146c7def9*/\n    v58[1] = v35; /*0x146c7df07*/\n    sub_1408AF940(a2, &v56); /*0x146c7df18*/\n    if ( (v64 & 1) != 0 ) /*0x146c7df25*/\n      return a2; /*0x146c7df25*/\n    v36 = *((_QWORD *)&v63[0] + 1); /*0x146c7df2b*/\n    if ( !*((_QWORD *)&v63[0] + 1) ) /*0x146c7df35*/\n    {\nLABEL_66:\n      sub_1408D8440(&v62); /*0x146c7dfac*/\n      return a2; /*0x146c7dfb4*/\n    }\n    v37 = *(_QWORD *)&v63[1]; /*0x146c7df3e*/\n    if ( *((_QWORD *)&v63[0] + 1) != *(_QWORD *)&v63[1] ) /*0x146c7df48*/\n    {\n      do /*0x146c7df62*/\n      {\n        sub_1408D8380((char *)v63 + 8, v36); /*0x146c7df56*/\n        v36 += 64; /*0x146c7df5b*/\n      }\n      while ( v36 != v37 ); /*0x146c7df62*/\n      v36 = *((_QWORD *)&v63[0] + 1); /*0x146c7df64*/\n    }\n    if ( (unsigned __int64)(*((_QWORD *)&v63[1] + 1) - v36) < 0x1000 ) /*0x146c7df7c*/\n    {\nLABEL_65:\n      sub_1500BAE10(v36); /*0x146c7df96*/\n      memset((char *)v63 + 8, 0, 24); /*0x146c7dfa1*/\n      goto LABEL_66; /*0x146c7dfa1*/\n    }\n    if ( (unsigned __int64)(v36 - 8 - *(_QWORD *)(v36 - 8)) < 0x20 ) /*0x146c7df8d*/\n    {\n      v36 = *(_QWORD *)(v36 - 8); /*0x146c7df93*/\n      goto LABEL_65; /*0x146c7df93*/\n    }\nLABEL_67:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x146c7dfb9*/\n  }\n  sub_146D515F0(a2, a4, a3, a1 + 12); /*0x146c7d7af*/\n  return a2; /*0x146c7d7b7*/\n}",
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
          "addr": "0x150568890",
          "name": "xmmword_150568890"
        },
        {
          "addr": "0x150568880",
          "name": "byte_150568880"
        },
        {
          "addr": "0x1408e9db0",
          "name": "sub_1408E9DB0"
        },
        {
          "addr": "0x1500bae10",
          "name": "sub_1500BAE10"
        },
        {
          "addr": "0x1408d8380",
          "name": "sub_1408D8380"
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
          "addr": "0x1408af940",
          "name": "sub_1408AF940"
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
          "addr": "0x146d515f0",
          "name": "sub_146D515F0"
        }
      ]
    },
    {
      "addr": "0x146C7CB80",
      "code": "__int64 sub_146C7CB80()\n{\n  return 193; /*0x146c7cb85*/\n}"
    }
  ],
  "bytes": {
    "result": [
      {
        "addr": "0x1503BDB8C",
        "data": "0x30 0x85 0x7a 0xf2"
      },
      {
        "addr": "0x1503BD000",
        "data": "0x0 0x3 0x9 0x40 0x1 0x0 0x0 0x0 0x40 0x7a 0xb9 0x42 0x1 0x0 0x0 0x0 0x0 0x3 0x9 0x40 0x1 0x0 0x0 0x0"
      },
      {
        "addr": "0x150817842",
        "data": "0x52 0x65 0x71 0x75 0x65 0x73 0x74 0x4e 0x65 0x74 0x77 0x6f 0x72 0x6b 0x53 0x65 0x74 0x74 0x69 0x6e 0x67 0x73 0x50 0x61 0x63 0x6b 0x65 0x74"
      }
    ]
  },
  "notes": "Switch entry for selector 193 is base 0x1503BD888 + 4*193 = 0x1503BDB8C. Earlier identity capture also contains an unrelated exploratory read at 0x1503BDA8C; that is not case 193."
}
```
