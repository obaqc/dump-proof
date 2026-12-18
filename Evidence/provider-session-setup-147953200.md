# Provider setup caller navigation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Check for explicit truncation.

```json
{
  "addr": "0x147953200",
  "code": "// Hidden C++ exception states: #wind=15\n_QWORD *__fastcall sub_147953200(__int64 a1, _QWORD *a2, __int64 a3)\n{\n  _QWORD *v4; // rsi\n  __int64 v6; // rax\n  void (__fastcall ***v7)(_QWORD, __int64); // rcx\n  __int64 v8; // rdx\n  __int64 v9; // rdi\n  signed __int32 v10; // eax\n  signed __int32 v11; // ett\n  volatile signed __int32 *v12; // r14\n  __int128 v13; // xmm0\n  volatile signed __int32 *v14; // rcx\n  __int64 v15; // rcx\n  signed __int32 v16; // eax\n  signed __int32 v17; // ett\n  volatile signed __int32 *v18; // r14\n  __int64 v19; // rcx\n  volatile signed __int32 *v20; // r14\n  volatile signed __int32 *v21; // r14\n  __int64 v22; // rax\n  int v23; // ecx\n  __int64 v24; // rcx\n  __int64 v25; // rax\n  __int64 v26; // rcx\n  __int64 v27; // rdi\n  __int64 v28; // r14\n  __int64 v29; // rax\n  __int64 v30; // rcx\n  volatile signed __int32 *v31; // r14\n  volatile signed __int32 *v32; // rcx\n  _BYTE *v33; // rbx\n  void (__fastcall ***v34)(_QWORD, __int64); // rcx\n  __int16 v36; // ax\n  __int64 v37; // rbx\n  __int128 v38; // kr00_16\n  __int64 v39; // rdx\n  __int64 v40; // rcx\n  _QWORD *v41; // rdi\n  __int64 v42; // r8\n  __int64 v43; // r9\n  __int64 v44; // rax\n  _QWORD *v45; // rdi\n  void (__fastcall **v46)(__int128 *, __int64); // rax\n  _QWORD *v47; // r12\n  __int64 v48; // rax\n  volatile signed __int32 *v49; // r14\n  _QWORD *v50; // r15\n  __int64 v51; // rax\n  volatile signed __int32 *v52; // rcx\n  __int64 v53; // rcx\n  volatile signed __int32 *v54; // r14\n  __int64 v55; // rdx\n  signed __int32 v56; // eax\n  signed __int32 v57; // ett\n  _QWORD *v58; // rbx\n  _QWORD *v59; // rsi\n  __int64 v60; // rax\n  volatile signed __int32 *v61; // r15\n  __int64 v62; // r13\n  __int64 v63; // r12\n  volatile signed __int32 *v64; // r14\n  volatile signed __int32 *v65; // rdi\n  volatile signed __int32 *v66; // rdi\n  _QWORD v67[4]; // [rsp+220h] [rbp-50h] BYREF\n  __int128 v68; // [rsp+240h] [rbp-30h]\n  char v69; // [rsp+250h] [rbp-20h]\n  __int64 v70; // [rsp+258h] [rbp-18h]\n  __int128 v71; // [rsp+260h] [rbp-10h]\n  __int128 v72; // [rsp+270h] [rbp+0h]\n  _QWORD *v73; // [rsp+288h] [rbp+18h]\n  _QWORD *v74; // [rsp+290h] [rbp+20h]\n  __int64 v75; // [rsp+298h] [rbp+28h]\n  __int128 v76; // [rsp+2A0h] [rbp+30h] BYREF\n  __int16 v77; // [rsp+2B0h] [rbp+40h]\n  __int128 v78; // [rsp+2E0h] [rbp+70h] BYREF\n  __int64 v79; // [rsp+2F0h] [rbp+80h]\n  __int128 v80; // [rsp+320h] [rbp+B0h] BYREF\n  __int128 v81; // [rsp+330h] [rbp+C0h]\n  __int128 v82; // [rsp+340h] [rbp+D0h]\n  _QWORD *v83; // [rsp+358h] [rbp+E8h]\n  __int128 v84; // [rsp+360h] [rbp+F0h] BYREF\n  volatile signed __int32 *v85; // [rsp+370h] [rbp+100h]\n  unsigned __int64 v86; // [rsp+378h] [rbp+108h]\n  __int128 *v87; // [rsp+398h] [rbp+128h]\n  _BYTE *v88; // [rsp+3A0h] [rbp+130h]\n  __int64 v89; // [rsp+3A8h] [rbp+138h]\n\n  v89 = -2; /*0x147953222*/\n  v4 = a2; /*0x147953230*/\n  v6 = *(_QWORD *)(a3 + 8); /*0x147953236*/\n  *(_QWORD *)(a3 + 8) = 0; /*0x14795323a*/\n  v7 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 2704); /*0x147953242*/\n  *(_QWORD *)(a1 + 2704) = v6; /*0x147953249*/\n  if ( v7 ) /*0x147953253*/\n    (**v7)(v7, 1); /*0x147953260*/\n  if ( !*(_BYTE *)(a3 + 16) && *(_BYTE *)(a1 + 3328) == 1 ) /*0x147953273*/\n    *(_BYTE *)(a1 + 3320) = *(_BYTE *)(a3 + 17); /*0x147953279*/\n  v88 = (_BYTE *)a3; /*0x14795327f*/\n  LOBYTE(a2) = 1; /*0x147953297*/\n  (*(void (__fastcall **)(_QWORD, _QWORD *))(**(_QWORD **)(a1 + 304) + 248LL))(*(_QWORD *)(a1 + 304), a2); /*0x147953299*/\n  (*(void (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 304) + 256LL))(*(_QWORD *)(a1 + 304)); /*0x1479532b1*/\n  (*(void (__fastcall **)(_QWORD, __int128 *))(**(_QWORD **)(a1 + 304) + 1240LL))(*(_QWORD *)(a1 + 304), &v78); /*0x1479532cd*/\n  v9 = a1 - 160; /*0x1479532d4*/\n  if ( (_QWORD)v78 && *(_BYTE *)v78 == 1 ) /*0x1479532eb*/\n  {\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v79 + 16LL))(v79); /*0x1479532ff*/\n    v67[0] = 0; /*0x147953306*/\n    *(_QWORD *)&v84 = off_1505B5060; /*0x147953315*/\n    *((_QWORD *)&v84 + 1) = a1 - 160; /*0x14795331c*/\n    _guard_dispatch_icall_fptr(); /*0x14795335a*/\n    if ( (_QWORD)v84 ) /*0x147953368*/\n      (*(void (__fastcall **)(__int128 *))(v84 + 8))(&v84); /*0x147953375*/\n    if ( &v76 != (__int128 *)(a1 + 3656) ) /*0x147953385*/\n    {\n      v84 = 0; /*0x14795338e*/\n      v8 = *(_QWORD *)(a1 + 3664); /*0x147953395*/\n      if ( v8 ) /*0x14795339f*/\n      {\n        v10 = *(_DWORD *)(v8 + 8); /*0x1479533a1*/\n        while ( v10 ) /*0x1479533b2*/\n        {\n          v11 = v10; /*0x1479533b8*/\n          v10 = _InterlockedCompareExchange((volatile signed __int32 *)(v8 + 8), v10 + 1, v10); /*0x1479533b8*/\n          if ( v11 == v10 ) /*0x1479533be*/\n          {\n            v84 = *(_OWORD *)(a1 + 3656); /*0x1479533c6*/\n            v8 = v84; /*0x1479533c3*/\n            if ( !(_QWORD)v84 ) /*0x1479533d0*/\n              goto LABEL_19; /*0x1479533d0*/\n            goto LABEL_18; /*0x1479533d0*/\n          }\n        }\n        v8 = v84; /*0x1479533d4*/\n        if ( !(_QWORD)v84 ) /*0x1479533de*/\n          goto LABEL_19; /*0x1479533de*/\nLABEL_18:\n        (*(void (__fastcall **)(_QWORD))(**(_QWORD **)(v8 + 40) + 8LL))(*(_QWORD *)(v8 + 40)); /*0x1479533e0*/\n      }\nLABEL_19:\n      v12 = *((volatile signed __int32 **)&v84 + 1); /*0x1479533f2*/\n      if ( *((_QWORD *)&v84 + 1) ) /*0x1479533fc*/\n      {\n        if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v84 + 1) + 8LL)) ) /*0x1479533fe*/\n        {\n          (**(void (__fastcall ***)(volatile signed __int32 *))v12)(v12); /*0x14795340e*/\n          if ( !_InterlockedDecrement(v12 + 3) ) /*0x147953414*/\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v12 + 8LL))(v12); /*0x147953425*/\n        }\n      }\n      v13 = v76; /*0x14795342b*/\n      v76 = 0; /*0x147953432*/\n      v14 = *(volatile signed __int32 **)(a1 + 3664); /*0x147953436*/\n      *(_OWORD *)(a1 + 3656) = v13; /*0x14795343d*/\n      if ( v14 && !_InterlockedDecrement(v14 + 3) ) /*0x147953449*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v14 + 8LL))(v14); /*0x147953456*/\n    }\n    v84 = 0; /*0x14795345f*/\n    v15 = *((_QWORD *)&v76 + 1); /*0x147953466*/\n    if ( *((_QWORD *)&v76 + 1) ) /*0x14795346d*/\n    {\n      v16 = *(_DWORD *)(*((_QWORD *)&v76 + 1) + 8LL); /*0x14795346f*/\n      while ( v16 ) /*0x147953482*/\n      {\n        v17 = v16; /*0x147953487*/\n        v16 = _InterlockedCompareExchange((volatile signed __int32 *)(v15 + 8), v16 + 1, v16); /*0x147953487*/\n        if ( v17 == v16 ) /*0x14795348c*/\n        {\n          v8 = v76; /*0x147953492*/\n          v84 = v76; /*0x147953496*/\n          if ( !(_QWORD)v76 ) /*0x1479534a0*/\n            goto LABEL_34; /*0x1479534a0*/\n          goto LABEL_33; /*0x1479534a0*/\n        }\n      }\n      v8 = v84; /*0x1479534a4*/\n      if ( !(_QWORD)v84 ) /*0x1479534ae*/\n        goto LABEL_34; /*0x1479534ae*/\nLABEL_33:\n      (*(void (__fastcall **)(_QWORD))(**(_QWORD **)(v8 + 40) + 8LL))(*(_QWORD *)(v8 + 40)); /*0x1479534b0*/\n    }\nLABEL_34:\n    v18 = *((volatile signed __int32 **)&v84 + 1); /*0x1479534c2*/\n    if ( *((_QWORD *)&v84 + 1) ) /*0x1479534cc*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v84 + 1) + 8LL)) ) /*0x1479534ce*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v18)(v18); /*0x1479534de*/\n        if ( !_InterlockedDecrement(v18 + 3) ) /*0x1479534e4*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v18 + 8LL))(v18); /*0x1479534f5*/\n      }\n    }\n    v19 = *((_QWORD *)&v76 + 1); /*0x1479534fb*/\n    if ( *((_QWORD *)&v76 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v76 + 1) + 12LL)) ) /*0x147953504*/\n      (*(void (__fastcall **)(__int64))(*(_QWORD *)v19 + 8LL))(v19); /*0x147953511*/\n    if ( v67[0] ) /*0x14795351e*/\n      (**(void (__fastcall ***)(_QWORD, __int64))v67[0])(v67[0], 1); /*0x14795352b*/\n  }\n  v20 = *((volatile signed __int32 **)&v78 + 1); /*0x147953534*/\n  v78 = 0; /*0x147953538*/\n  if ( v20 ) /*0x14795353f*/\n  {\n    if ( !_InterlockedDecrement(v20 + 2) ) /*0x147953541*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v20)(v20); /*0x147953551*/\n      if ( !_InterlockedDecrement(v20 + 3) ) /*0x147953557*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v20 + 8LL))(v20); /*0x147953568*/\n    }\n    v21 = *((volatile signed __int32 **)&v78 + 1); /*0x14795356e*/\n    v79 = 0; /*0x147953572*/\n    if ( *((_QWORD *)&v78 + 1) ) /*0x147953580*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v78 + 1) + 8LL)) ) /*0x147953582*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v21)(v21); /*0x147953592*/\n        if ( !_InterlockedDecrement(v21 + 3) ) /*0x147953598*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v21 + 8LL))(v21); /*0x1479535a9*/\n      }\n    }\n  }\n  if ( v88[16] ) /*0x1479535b6*/\n  {\n    LOWORD(v8) = 78; /*0x1479535c7*/\n    sub_140CE59E0(&v84, v8, 0); /*0x1479535ce*/\n    if ( Mtx_lock((_Mtx_t)&dword_1539A5478) ) /*0x1479535da*/\n    {\n      std::_Throw_Cpp_error(5); /*0x1479540aa*/\n    }\n    else if ( dword_1539A54C4 != 0x7FFFFFFF ) /*0x1479535f1*/\n    {\n      v22 = qword_1539A5470; /*0x1479535f7*/\n      if ( qword_1539A5470 ) /*0x147953601*/\n      {\n        v23 = *(_DWORD *)(qword_1539A5470 + 3960) + 1; /*0x147953609*/\n        *(_DWORD *)(qword_1539A5470 + 3960) = v23; /*0x14795360b*/\n        v24 = 3LL * (v23 & 0xFFF); /*0x147953617*/\n        *(_DWORD *)(v22 + 4 * v24 + 3976) = DWORD2(v84); /*0x147953621*/\n        *(_QWORD *)(v22 + 4 * v24 + 3968) = v84; /*0x14795362f*/\n      }\n      Mtx_unlock((_Mtx_t)&dword_1539A5478); /*0x14795363e*/\n      v25 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v9 + 936LL))(a1 - 160); /*0x147953650*/\n      sub_143F00B60(v25, &v84, 1); /*0x147953667*/\n      sub_147952F40((_QWORD *)(a1 - 160), 0, (__int64)&v84); /*0x147953679*/\n      if ( v86 < 0x10 ) /*0x14795368a*/\n      {\nLABEL_61:\n        v27 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1479536c4*/\n                off_1538E3BF8[0],\n                56);\n        if ( !v27 ) /*0x1479536e4*/\n          goto LABEL_73; /*0x1479536e4*/\n        goto LABEL_74; /*0x1479536e4*/\n      }\n      v26 = v84; /*0x14795368c*/\n      if ( v86 + 1 < 0x1000 ) /*0x14795369e*/\n      {\nLABEL_60:\n        sub_1500BAE10(v26); /*0x1479536bf*/\n        goto LABEL_61; /*0x1479536bf*/\n      }\n      if ( (unsigned __int64)(v84 - 8 - *(_QWORD *)(v84 - 8)) < 0x20 ) /*0x1479536af*/\n      {\n        v26 = *(_QWORD *)(v84 - 8); /*0x1479536bc*/\n        goto LABEL_60; /*0x1479536bc*/\n      }\nLABEL_159:\n      invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1479540c5*/\n    }\n    dword_1539A54C4 = 2147483646; /*0x1479540b0*/\n    std::_Throw_Cpp_error(6); /*0x1479540bf*/\n    goto LABEL_159; /*0x1479540bf*/\n  }\n  if ( *v88 != 1 ) /*0x1479536fd*/\n  {\n    if ( v88[1] != 1 ) /*0x14795376f*/\n    {\n      v27 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x147953922*/\n              off_1538E3BF8[0],\n              56);\n      if ( !v27 ) /*0x147953928*/\n        sub_141320A60(56); /*0x147954084*/\n      v31 = (volatile signed __int32 *)(v27 + 8); /*0x14795392e*/\n      *(_QWORD *)(v27 + 8) = 0x100000001LL; /*0x14795393c*/\n      *(_QWORD *)v27 = off_150271C30; /*0x147953947*/\n      *(_OWORD *)(v27 + 24) = 0; /*0x14795394d*/\n      *(_QWORD *)(v27 + 16) = off_150271C50; /*0x147953958*/\n      *(_QWORD *)(v27 + 40) = &off_150271C70; /*0x147953963*/\n      *(_DWORD *)(v27 + 48) = 3; /*0x147953967*/\n      goto LABEL_75; /*0x14795396e*/\n    }\n    v29 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v9 + 936LL))(a1 - 160); /*0x147953782*/\n    sub_143F00B60(v29, &v84, 0); /*0x147953796*/\n    sub_147952F40((_QWORD *)(a1 - 160), 2, (__int64)&v84); /*0x1479537ab*/\n    if ( v86 >= 0x10 ) /*0x1479537bc*/\n    {\n      v30 = v84; /*0x1479537be*/\n      if ( v86 + 1 >= 0x1000 ) /*0x1479537d0*/\n      {\n        if ( (unsigned __int64)(v84 - 8 - *(_QWORD *)(v84 - 8)) >= 0x20 ) /*0x1479537e1*/\n          goto LABEL_159; /*0x1479537e1*/\n        v30 = *(_QWORD *)(v84 - 8); /*0x1479537ee*/\n      }\n      sub_1500BAE10(v30); /*0x1479537f1*/\n    }\n    v27 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 56); /*0x147953810*/\n    if ( !v27 ) /*0x147953816*/\nLABEL_73:\n      sub_141320A60(56); /*0x14795408f*/\nLABEL_74:\n    v31 = (volatile signed __int32 *)(v27 + 8); /*0x14795381c*/\n    *(_QWORD *)(v27 + 8) = 0x100000001LL; /*0x14795382a*/\n    *(_QWORD *)v27 = off_150271C30; /*0x147953835*/\n    *(_OWORD *)(v27 + 24) = 0; /*0x14795383b*/\n    *(_QWORD *)(v27 + 16) = off_150271C50; /*0x147953846*/\n    *(_QWORD *)(v27 + 40) = &off_150271C70; /*0x147953851*/\n    *(_DWORD *)(v27 + 48) = 0; /*0x147953855*/\nLABEL_75:\n    *(_BYTE *)(v27 + 52) = 1; /*0x14795385c*/\n    _InterlockedIncrement((volatile signed __int32 *)(v27 + 8)); /*0x147953860*/\n    _InterlockedIncrement((volatile signed __int32 *)(v27 + 12)); /*0x147953868*/\n    *(_QWORD *)(v27 + 24) = v27 + 16; /*0x14795386c*/\n    v32 = *(volatile signed __int32 **)(v27 + 32); /*0x147953870*/\n    *(_QWORD *)(v27 + 32) = v27; /*0x147953874*/\n    if ( v32 && !_InterlockedDecrement(v32 + 3) ) /*0x14795387d*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v32 + 8LL))(v32); /*0x14795388a*/\n    if ( !_InterlockedDecrement(v31) ) /*0x147953890*/\n    {\n      (**(void (__fastcall ***)(__int64))v27)(v27); /*0x1479538a6*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(v27 + 12)) ) /*0x1479538ac*/\n        (*(void (__fastcall **)(__int64))(*(_QWORD *)v27 + 8LL))(v27); /*0x1479538bc*/\n    }\n    *v4 = v27 + 16; /*0x1479538c2*/\n    v4[1] = v27; /*0x1479538c5*/\n    v33 = v88; /*0x1479538c9*/\n    goto LABEL_82; /*0x1479538c9*/\n  }\n  v28 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v9 + 936LL))(a1 - 160); /*0x147953713*/\n  if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)v9 + 1096LL))(a1 - 160) ) /*0x147953723*/\n  {\n    v84 = 0; /*0x147953735*/\n    v85 = nullptr; /*0x14795373c*/\n    v86 = 15; /*0x147953747*/\n    sub_140F4ADC0(&v80, &v84); /*0x147953760*/\n  }\n  else\n  {\n    v84 = 0; /*0x147953973*/\n    v85 = nullptr; /*0x14795397a*/\n    v86 = 15; /*0x147953985*/\n    sub_143F01850(v28, &v78); /*0x147953997*/\n    sub_147952170(&v80, *(_QWORD *)(a1 + 1424), &v78, &v84); /*0x1479539b6*/\n  }\n  v36 = *(_WORD *)v88; /*0x1479539c3*/\n  v37 = *(_QWORD *)(a1 + 1424); /*0x1479539c6*/\n  v67[0] = \"virtual Bedrock::Threading::Async<ClientGameSetupResult> __cdecl ClientInstance::setupClientGame(SetupClientGameInfo)\"; /*0x1479539d4*/\n  v67[1] = 117; /*0x1479539d8*/\n  v67[2] = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld\\\\src-client\\\\common\\\\client\\\\game\\\\ClientInstance.cpp\"; /*0x1479539e7*/\n  v67[3] = 72; /*0x1479539eb*/\n  v68 = xmmword_1505B2FC0; /*0x1479539fa*/\n  v69 = 0; /*0x1479539fe*/\n  v70 = 0; /*0x147953a02*/\n  v38 = v80; /*0x147953a11*/\n  v80 = 0; /*0x147953a1b*/\n  *(_QWORD *)&v76 = off_1505B4D48; /*0x147953a29*/\n  *((_QWORD *)&v76 + 1) = v9; /*0x147953a2d*/\n  v77 = v36; /*0x147953a31*/\n  v72 = 0; /*0x147953a35*/\n  v71 = 0; /*0x147953a39*/\n  v82 = v38; /*0x147953a3d*/\n  v41 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x147953a65*/\n                    off_1538E3BF8[0],\n                    448);\n  if ( !v41 ) /*0x147953a6b*/\n    sub_141320A60(448); /*0x147954074*/\n  v41[1] = 0x100000001LL; /*0x147953a7b*/\n  *v41 = off_150270B40; /*0x147953a86*/\n  v81 = 0; /*0x147953a8c*/\n  if ( *((_QWORD *)&v38 + 1) ) /*0x147953a96*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&v38 + 1) + 8LL)); /*0x147953a98*/\n    v38 = v82; /*0x147953aab*/\n  }\n  v81 = v38; /*0x147953ab0*/\n  v78 = 0; /*0x147953abe*/\n  if ( (_QWORD)v76 ) /*0x147953ac9*/\n  {\n    (*(void (__fastcall **)(__int128 *, __int128 *))v76)(&v76, &v78); /*0x147953ad6*/\n    v44 = v76; /*0x147953adc*/\n  }\n  else\n  {\n    v44 = 0; /*0x147953ae2*/\n  }\n  *(_QWORD *)&v76 = 0; /*0x147953ae4*/\n  *(_QWORD *)&v78 = v44; /*0x147953aec*/\n  if ( !v37 ) /*0x147953af3*/\n    sub_1408ADBD0(v40, v39, v42); /*0x147954069*/\n  v83 = v41; /*0x147953af9*/\n  v45 = v41 + 2; /*0x147953b00*/\n  LOBYTE(v43) = 1; /*0x147953b0e*/\n  sub_140FF9380(v45, v37, v67, v43); /*0x147953b11*/\n  v84 = 0; /*0x147953b1a*/\n  if ( (_QWORD)v78 ) /*0x147953b28*/\n  {\n    (*(void (__fastcall **)(__int128 *, __int128 *))v78)(&v78, &v84); /*0x147953b38*/\n    v46 = (void (__fastcall **)(__int128 *, __int64))v78; /*0x147953b3e*/\n  }\n  else\n  {\n    v46 = nullptr; /*0x147953b44*/\n  }\n  v47 = v83; /*0x147953b46*/\n  *(_QWORD *)&v78 = 0; /*0x147953b4d*/\n  *(_QWORD *)&v84 = v46; /*0x147953b55*/\n  *(_OWORD *)(v83 + 21) = 0; /*0x147953b5c*/\n  v47[20] = &off_150272B00; /*0x147953b6c*/\n  v47[23] = &off_1505B4D20; /*0x147953b7b*/\n  *((_OWORD *)v47 + 12) = 0; /*0x147953b83*/\n  if ( v46 ) /*0x147953b8f*/\n  {\n    (*v46)(&v84, (__int64)(v47 + 24)); /*0x147953ba3*/\n    v48 = v84; /*0x147953ba9*/\n  }\n  else\n  {\n    v48 = 0; /*0x147953bb2*/\n  }\n  *(_QWORD *)&v84 = 0; /*0x147953bb4*/\n  v47[24] = v48; /*0x147953bbf*/\n  *((_OWORD *)v47 + 16) = 0; /*0x147953bc7*/\n  v47[34] = 0; /*0x147953bd0*/\n  v47[35] = 15; /*0x147953bdc*/\n  *((_BYTE *)v47 + 288) = 1; /*0x147953be8*/\n  *((_BYTE *)v47 + 300) = 0; /*0x147953bf1*/\n  v47[2] = off_1505B4CA0; /*0x147953c01*/\n  v47[20] = off_1505B4CD0; /*0x147953c0d*/\n  v47[23] = off_1505B4CF0; /*0x147953c1c*/\n  *((_DWORD *)v47 + 76) = 0; /*0x147953c2c*/\n  *(_OWORD *)(v47 + 39) = 0; /*0x147953c38*/\n  *(_OWORD *)(v47 + 41) = 0; /*0x147953c41*/\n  *(_OWORD *)(v47 + 43) = 0; /*0x147953c4a*/\n  *(_OWORD *)(v47 + 45) = 0; /*0x147953c53*/\n  v47[47] = 0; /*0x147953c5c*/\n  Mtx_init_in_situ((_Mtx_t)(v47 + 38), 2); /*0x147953c6d*/\n  *((_DWORD *)v47 + 96) = (_QWORD)v38 == 0; /*0x147953c7a*/\n  *(_OWORD *)(v47 + 49) = 0; /*0x147953c82*/\n  *(_OWORD *)((char *)v47 + 401) = 0; /*0x147953c8b*/\n  *(_OWORD *)(v47 + 53) = v38; /*0x147953c94*/\n  v81 = 0; /*0x147953ca4*/\n  v47[55] = 0; /*0x147953cab*/\n  if ( !v47[24] ) /*0x147953cb7*/\n    *(_DWORD *)qword_153ABD570 = -559038242; /*0x147953cc9*/\n  if ( (_QWORD)v78 ) /*0x147953cd6*/\n    (*(void (__fastcall **)(__int128 *))(v78 + 8))(&v78); /*0x147953ce0*/\n  v49 = *((volatile signed __int32 **)&v81 + 1); /*0x147953ce6*/\n  if ( *((_QWORD *)&v81 + 1) ) /*0x147953cf0*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v81 + 1) + 8LL)) ) /*0x147953cf2*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v49)(v49); /*0x147953d02*/\n      if ( !_InterlockedDecrement(v49 + 3) ) /*0x147953d08*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v49 + 8LL))(v49); /*0x147953d19*/\n    }\n  }\n  v50 = v47 + 20; /*0x147953d1f*/\n  v73 = v45; /*0x147953d27*/\n  v74 = v47; /*0x147953d2b*/\n  v51 = v47[22]; /*0x147953d2f*/\n  if ( !v51 || !*(_DWORD *)(v51 + 8) ) /*0x147953d3c*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)v47 + 2); /*0x147953d42*/\n    _InterlockedIncrement((volatile signed __int32 *)v47 + 3); /*0x147953d4d*/\n    v47[21] = v50; /*0x147953d53*/\n    v52 = (volatile signed __int32 *)v47[22]; /*0x147953d5b*/\n    v47[22] = v47; /*0x147953d63*/\n    if ( v52 && !_InterlockedDecrement(v52 + 3) ) /*0x147953d70*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v52 + 8LL))(v52); /*0x147953d7d*/\n    if ( !_InterlockedDecrement((volatile signed __int32 *)v47 + 2) ) /*0x147953d83*/\n    {\n      (*(void (__fastcall **)(_QWORD *))*v47)(v47); /*0x147953d9a*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)v47 + 3) ) /*0x147953da0*/\n        (*(void (__fastcall **)(_QWORD *))(*v47 + 8LL))(v47); /*0x147953db1*/\n    }\n  }\n  v78 = 0; /*0x147953dba*/\n  _InterlockedIncrement((volatile signed __int32 *)v47 + 2); /*0x147953dbe*/\n  *(_QWORD *)&v78 = v45; /*0x147953dc4*/\n  *((_QWORD *)&v78 + 1) = v47; /*0x147953dc8*/\n  (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)v37 + 24LL))(v37, &v78); /*0x147953dda*/\n  v54 = *((volatile signed __int32 **)&v82 + 1); /*0x147953de8*/\n  v53 = v82; /*0x147953de8*/\n  if ( (_QWORD)v82 ) /*0x147953df2*/\n  {\n    v81 = v82; /*0x147953df8*/\n    v82 = 0; /*0x147953e09*/\n    v55 = v47[22]; /*0x147953e10*/\n    if ( !v55 ) /*0x147953e1b*/\nLABEL_156:\n      sub_1408DADB0(); /*0x14795409f*/\n    v56 = *(_DWORD *)(v55 + 8); /*0x147953e21*/\n    do /*0x147953e42*/\n    {\n      if ( !v56 ) /*0x147953e32*/\n        goto LABEL_156; /*0x147953e32*/\n      v57 = v56; /*0x147953e3c*/\n      v56 = _InterlockedCompareExchange((volatile signed __int32 *)(v55 + 8), v56 + 1, v56); /*0x147953e3c*/\n    }\n    while ( v57 != v56 ); /*0x147953e42*/\n    v75 = v37; /*0x147953e44*/\n    v58 = v4; /*0x147953e48*/\n    v59 = v47 + 20; /*0x147953e4b*/\n    v60 = v47[21]; /*0x147953e4e*/\n    v61 = (volatile signed __int32 *)v47[22]; /*0x147953e56*/\n    v62 = v60 - 144; /*0x147953e5e*/\n    if ( !v60 ) /*0x147953e68*/\n      v62 = 0; /*0x147953e68*/\n    if ( v61 ) /*0x147953e6f*/\n    {\n      _InterlockedIncrement(v61 + 3); /*0x147953e71*/\n      if ( !_InterlockedDecrement(v61 + 2) ) /*0x147953e76*/\n      {\n        v63 = v53; /*0x147953e7d*/\n        (**(void (__fastcall ***)(volatile signed __int32 *))v61)(v61); /*0x147953e89*/\n        if ( !_InterlockedDecrement(v61 + 3) ) /*0x147953e93*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v61 + 8LL))(v61); /*0x147953ea2*/\n        v53 = v63; /*0x147953ea8*/\n        v47 = v83; /*0x147953eab*/\n      }\n    }\n    else\n    {\n      v62 = 0; /*0x147953eb4*/\n    }\n    *(_QWORD *)&v84 = off_1505B4C50; /*0x147953ebe*/\n    *((_QWORD *)&v84 + 1) = v62; /*0x147953ec5*/\n    v85 = v61; /*0x147953ecc*/\n    v87 = &v84; /*0x147953eda*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v53 + 16LL))(v53); /*0x147953ee8*/\n    v50 = v59; /*0x147953ef2*/\n    if ( v54 ) /*0x147953ef5*/\n    {\n      if ( !_InterlockedDecrement(v54 + 2) ) /*0x147953ef7*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v54)(v54); /*0x147953f07*/\n        if ( !_InterlockedDecrement(v54 + 3) ) /*0x147953f0d*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v54 + 8LL))(v54); /*0x147953f1e*/\n      }\n    }\n    v54 = *((volatile signed __int32 **)&v82 + 1); /*0x147953f24*/\n    v4 = v58; /*0x147953f2b*/\n    v37 = v75; /*0x147953f2e*/\n  }\n  if ( v54 ) /*0x147953f35*/\n  {\n    if ( !_InterlockedDecrement(v54 + 2) ) /*0x147953f37*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v54)(v54); /*0x147953f47*/\n      if ( !_InterlockedDecrement(v54 + 3) ) /*0x147953f4d*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v54 + 8LL))(v54); /*0x147953f5e*/\n    }\n  }\n  v64 = *((volatile signed __int32 **)&v71 + 1); /*0x147953f64*/\n  if ( *((_QWORD *)&v71 + 1) ) /*0x147953f6b*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v71 + 1) + 8LL)) ) /*0x147953f6d*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v64)(v64); /*0x147953f7d*/\n      if ( !_InterlockedDecrement(v64 + 3) ) /*0x147953f83*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v64 + 8LL))(v64); /*0x147953f94*/\n    }\n  }\n  if ( (_QWORD)v76 ) /*0x147953fa1*/\n    (*(void (__fastcall **)(__int128 *))(v76 + 8))(&v76); /*0x147953fab*/\n  v84 = 0; /*0x147953fb4*/\n  _InterlockedIncrement((volatile signed __int32 *)v47 + 2); /*0x147953fbb*/\n  *(_QWORD *)&v84 = v45; /*0x147953fc1*/\n  *((_QWORD *)&v84 + 1) = v47; /*0x147953fc8*/\n  sub_14110A7C0(v37, &v84); /*0x147953fd9*/\n  v65 = *((volatile signed __int32 **)&v72 + 1); /*0x147953fdf*/\n  if ( *((_QWORD *)&v72 + 1) ) /*0x147953fe6*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v72 + 1) + 8LL)) ) /*0x147953fe8*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v65)(v65); /*0x147953ff7*/\n      if ( !_InterlockedDecrement(v65 + 3) ) /*0x147953ffd*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v65 + 8LL))(v65); /*0x14795400d*/\n    }\n  }\n  *v4 = v50; /*0x147954013*/\n  v4[1] = v47; /*0x147954016*/\n  v66 = *((volatile signed __int32 **)&v80 + 1); /*0x14795401a*/\n  v33 = v88; /*0x147954024*/\n  if ( *((_QWORD *)&v80 + 1) ) /*0x14795402b*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v80 + 1) + 8LL)) ) /*0x147954031*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v66)(v66); /*0x147954044*/\n      if ( !_InterlockedDecrement(v66 + 3) ) /*0x14795404a*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v66 + 8LL))(v66); /*0x14795405e*/\n    }\n  }\nLABEL_82:\n  v34 = *((void (__fastcall ****)(_QWORD, __int64))v33 + 1); /*0x1479538d0*/\n  if ( v34 ) /*0x1479538d7*/\n    (**v34)(v34, 1); /*0x1479538e4*/\n  return v4; /*0x1479538ed*/\n}",
  "refs": [
    {
      "addr": "0x1505b5060",
      "name": "off_1505B5060"
    },
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x140ce59e0",
      "name": "sub_140CE59E0"
    },
    {
      "addr": "0x1500caa90",
      "name": "?_Throw_Cpp_error@std@@YAXH@Z"
    },
    {
      "addr": "0x1539a5470",
      "name": "qword_1539A5470"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    },
    {
      "addr": "0x1539a5478",
      "name": "dword_1539A5478"
    },
    {
      "addr": "0x143f00b60",
      "name": "sub_143F00B60"
    },
    {
      "addr": "0x147952f40",
      "name": "sub_147952F40"
    },
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1539a54c4",
      "name": "dword_1539A54C4"
    },
    {
      "addr": "0x1500caa80",
      "name": "_Mtx_lock"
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
      "addr": "0x140f4adc0",
      "name": "sub_140F4ADC0"
    },
    {
      "addr": "0x143f01850",
      "name": "sub_143F01850"
    },
    {
      "addr": "0x147952170",
      "name": "sub_147952170"
    },
    {
      "addr": "0x150b87fd4",
      "name": "aVirtualBedrock_125",
      "string": "virtual Bedrock::Threading::Async<ClientGameSetupResult> __cdecl ClientInstance::setupClientGame(SetupClientGameInfo)"
    },
    {
      "addr": "0x1508622d9",
      "name": "aDAWork1SHandhe_258",
      "string": "D:\\a\\_work\\1\\s\\handheld\\src-client\\common\\client\\game\\ClientInstance.cpp"
    },
    {
      "addr": "0x1505b2fc0",
      "name": "xmmword_1505B2FC0"
    },
    {
      "addr": "0x1505b4d48",
      "name": "off_1505B4D48"
    },
    {
      "addr": "0x150270b40",
      "name": "off_150270B40"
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
      "addr": "0x1505b4d20",
      "name": "off_1505B4D20"
    },
    {
      "addr": "0x1505b4ca0",
      "name": "off_1505B4CA0"
    },
    {
      "addr": "0x1505b4cd0",
      "name": "off_1505B4CD0"
    },
    {
      "addr": "0x1505b4cf0",
      "name": "off_1505B4CF0"
    },
    {
      "addr": "0x1500ca900",
      "name": "_Mtx_init_in_situ"
    },
    {
      "addr": "0x153abd570",
      "name": "qword_153ABD570"
    },
    {
      "addr": "0x1408dadb0",
      "name": "sub_1408DADB0"
    },
    {
      "addr": "0x1505b4c50",
      "name": "off_1505B4C50"
    },
    {
      "addr": "0x14110a7c0",
      "name": "sub_14110A7C0"
    }
  ]
}
```
