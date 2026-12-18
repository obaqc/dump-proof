# Provider member lifecycle and use navigation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Match object bases before assigning member roles.

```json
{
  "functions": [
    {
      "addr": "0x14795FBC0",
      "code": "// Hidden C++ exception states: #wind=1\nchar __fastcall sub_14795FBC0(_QWORD **a1)\n{\n  __int64 v2; // rax\n  __int64 v3; // rdi\n  __int64 v4; // rax\n  __int64 v5; // rbx\n  char v6; // al\n  int v7; // eax\n  int v8; // ebx\n  int v9; // eax\n  __int64 v10; // rax\n  PSRWLOCK v11; // rcx\n  PSRWLOCK v12; // rax\n  bool v13; // zf\n  char result; // al\n  _BYTE *v15; // rax\n  volatile signed __int32 *v16; // rsi\n  char v17; // si\n  char v18; // di\n  volatile signed __int32 *v19; // rsi\n  char v20; // di\n  PSRWLOCK SRWLock; // [rsp+28h] [rbp-28h] BYREF\n  char v22; // [rsp+30h] [rbp-20h]\n  __int128 v23; // [rsp+38h] [rbp-18h]\n  __int64 v24; // [rsp+48h] [rbp-8h]\n  __int64 v25; // [rsp+50h] [rbp+0h]\n\n  v25 = -2; /*0x14795fbcd*/\n  v2 = ((__int64 (__fastcall *)(_QWORD **))(*a1)[13])(a1); /*0x14795fbdf*/\n  if ( v2 ) /*0x14795fbe8*/\n  {\n    v3 = v2; /*0x14795fbee*/\n    v4 = ((__int64 (__fastcall *)(_QWORD **))(*a1)[142])(a1); /*0x14795fbfe*/\n    if ( v4 && (v5 = v4, !((unsigned __int8 (__fastcall *)(_QWORD **))(*a1)[33])(a1)) ) /*0x14795fc21*/\n      v6 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v5 + 2760LL))(v5); /*0x14795fc43*/\n    else\n      v6 = (*(__int64 (__fastcall **)(_QWORD *))(*a1[58] + 1792LL))(a1[58]); /*0x14795fc34*/\n    if ( v6 ) /*0x14795fc4b*/\n      return 0; /*0x14795fc4b*/\n    v7 = sub_1433A9570(v3 + 8); /*0x14795fc55*/\n    if ( v7 != -1 ) /*0x14795fc5d*/\n    {\n      v8 = v7; /*0x14795fc5f*/\n      v9 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(v3 + 512) + 1128LL))(*(_QWORD *)(v3 + 512)); /*0x14795fc72*/\n      if ( v8 == 6 || v8 == 5 && v9 == 6 ) /*0x14795fc85*/\n        return 0; /*0x14795fc85*/\n    }\n  }\n  v10 = ((__int64 (__fastcall *)(_QWORD **))(*a1)[148])(a1); /*0x14795fc94*/\n  (*(void (__fastcall **)(__int64, PSRWLOCK *, __int64))(*(_QWORD *)v10 + 8LL))(v10, &SRWLock, 520); /*0x14795fcb1*/\n  v11 = SRWLock; /*0x14795fcb7*/\n  do /*0x14795fcd1*/\n  {\n    v12 = v11; /*0x14795fcc0*/\n    v11 = *((PSRWLOCK *)v11[1].Ptr + 71); /*0x14795fcc7*/\n  }\n  while ( v11 ); /*0x14795fcd1*/\n  v13 = LOBYTE(v12[2].Ptr) == 0; /*0x14795fcd3*/\n  result = 1; /*0x14795fcd7*/\n  if ( v13 ) /*0x14795fcd9*/\n  {\n    if ( ((unsigned __int8 (__fastcall *)(_QWORD **))(*a1)[32])(a1) ) /*0x14795fce8*/\n      return 0; /*0x14795fcf2*/\n    AcquireSRWLockShared(&stru_153959240); /*0x14795fd07*/\n    _InterlockedIncrement64(&qword_1539592A0); /*0x14795fd0c*/\n    ReleaseSRWLockShared(&stru_153959240); /*0x14795fd17*/\n    v15 = (_BYTE *)xmmword_1539592A8; /*0x14795fd1c*/\n    if ( (_QWORD)xmmword_1539592A8 && *(_BYTE *)xmmword_1539592A8 == 1 ) /*0x14795fd2b*/\n    {\n      if ( *((_QWORD *)&xmmword_1539592A8 + 1) ) /*0x14795fd37*/\n      {\n        _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_1539592A8 + 1) + 8LL)); /*0x14795fd39*/\n        v16 = *((volatile signed __int32 **)&xmmword_1539592A8 + 1); /*0x14795fd44*/\n        v15 = (_BYTE *)xmmword_1539592A8; /*0x14795fd44*/\n      }\n      else\n      {\n        v16 = nullptr; /*0x14795fd7f*/\n      }\n      SRWLock = &stru_153959240; /*0x14795fd88*/\n      v22 = 1; /*0x14795fd8c*/\n      *(_QWORD *)&v23 = v15; /*0x14795fd90*/\n      *((_QWORD *)&v23 + 1) = v16; /*0x14795fd94*/\n      v24 = qword_1539592B8; /*0x14795fd98*/\n      if ( v15 && *v15 == 1 ) /*0x14795fda4*/\n        result = (*(__int64 (__fastcall **)(__int64, __int64))(*(_QWORD *)qword_1539592B8 + 408LL))(qword_1539592B8, 23); /*0x14795fdb5*/\n      else\n        result = 0; /*0x14795fdbe*/\n      v23 = 0; /*0x14795fdc7*/\n      if ( v16 ) /*0x14795fdcd*/\n      {\n        if ( !_InterlockedDecrement(v16 + 2) ) /*0x14795fdcf*/\n        {\n          v18 = result; /*0x14795fdde*/\n          (**(void (__fastcall ***)(volatile signed __int32 *))v16)(v16); /*0x14795fde3*/\n          result = v18; /*0x14795fde9*/\n          if ( !_InterlockedDecrement(v16 + 3) ) /*0x14795fdeb*/\n          {\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v16 + 8LL))(v16); /*0x14795fdfb*/\n            result = v18; /*0x14795fe01*/\n          }\n        }\n        v19 = *((volatile signed __int32 **)&v23 + 1); /*0x14795fe03*/\n        v24 = 0; /*0x14795fe07*/\n        if ( *((_QWORD *)&v23 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v23 + 1) + 8LL)) ) /*0x14795fe18*/\n        {\n          v20 = result; /*0x14795fe22*/\n          (**(void (__fastcall ***)(volatile signed __int32 *))v19)(v19); /*0x14795fe2d*/\n          if ( !_InterlockedDecrement(v19 + 3) ) /*0x14795fe33*/\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v19 + 8LL))(v19); /*0x14795fe43*/\n          result = v20; /*0x14795fe49*/\n        }\n      }\n    }\n    else\n    {\n      SRWLock = nullptr; /*0x14795fd4d*/\n      v22 = 0; /*0x14795fd55*/\n      sub_140BA4320(&stru_153959240); /*0x14795fd60*/\n      result = 0; /*0x14795fd65*/\n    }\n    if ( v22 == 1 ) /*0x14795fd6b*/\n    {\n      v17 = result; /*0x14795fd71*/\n      sub_140BA4320(SRWLock); /*0x14795fd73*/\n      return v17; /*0x14795fd78*/\n    }\n  }\n  return result; /*0x14795fcf4*/\n}",
      "refs": [
        {
          "addr": "0x1433a9570",
          "name": "sub_1433A9570"
        },
        {
          "addr": "0x1500c3e08",
          "name": "AcquireSRWLockShared"
        },
        {
          "addr": "0x153959240",
          "name": "stru_153959240"
        },
        {
          "addr": "0x1539592a0",
          "name": "qword_1539592A0"
        },
        {
          "addr": "0x1500c3e2c",
          "name": "ReleaseSRWLockShared"
        },
        {
          "addr": "0x1539592a8",
          "name": "xmmword_1539592A8"
        },
        {
          "addr": "0x1539592b8",
          "name": "qword_1539592B8"
        },
        {
          "addr": "0x140ba4320",
          "name": "sub_140BA4320"
        }
      ]
    },
    {
      "addr": "0x14794BC20",
      "code": "// Hidden C++ exception states: #wind=4\n__int64 __fastcall sub_14794BC20(__int64 a1)\n{\n  __int64 v2; // rax\n  __int64 v3; // rdi\n  __int64 v4; // rax\n  __int64 v5; // rax\n  __int64 v6; // rax\n  __int64 v7; // rdi\n  __int64 v8; // rax\n  volatile signed __int32 *v9; // rcx\n  __int64 v10; // rax\n  volatile signed __int32 *v11; // rdi\n  volatile signed __int32 *v12; // rdi\n  __int64 v13; // rax\n  __int64 v14; // rax\n  __int64 v15; // rdi\n  __int64 v16; // rdx\n  _BYTE *v17; // rax\n  __int64 v18; // rcx\n  __int64 v19; // rax\n  __int64 *v20; // rdi\n  char v21; // al\n  __int64 v22; // rcx\n  __int64 v23; // rdi\n  volatile signed __int32 *v24; // rcx\n  __int64 v25; // rax\n  __int64 v26; // rcx\n  volatile signed __int32 *v27; // rdi\n  __int64 v28; // rbx\n  char v29; // r15\n  __int16 v30; // r14\n  unsigned int v31; // eax\n  __int64 result; // rax\n  __int128 v33; // [rsp+28h] [rbp-58h] BYREF\n  __int64 v34; // [rsp+38h] [rbp-48h]\n  __int128 *v35; // [rsp+60h] [rbp-20h] BYREF\n  char v36; // [rsp+A0h] [rbp+20h]\n  char v37; // [rsp+210h] [rbp+190h]\n  int v38; // [rsp+21Ch] [rbp+19Ch] BYREF\n  __int64 v39; // [rsp+220h] [rbp+1A0h]\n\n  v39 = -2; /*0x14794bc37*/\n  v2 = *(_QWORD *)(*(_QWORD *)(a1 + 480) + 216LL); /*0x14794bc4c*/\n  if ( v2 ) /*0x14794bc56*/\n  {\n    v3 = *(_QWORD *)(v2 + 16); /*0x14794bc58*/\n    v4 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 512LL))(a1); /*0x14794bc69*/\n    sub_1426CD9F0(v3, v4, 0); /*0x14794bc78*/\n  }\n  if ( *(_QWORD *)(a1 + 640) && (*(_DWORD *)(a1 + 648) & 0x3FFFF) != 0x3FFFF ) /*0x14794bc9b*/\n  {\n    if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1) ) /*0x14794bcae*/\n    {\n      (*(void (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 464) + 56LL))(*(_QWORD *)(a1 + 464)); /*0x14794bcc6*/\n      v5 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 512LL))(a1); /*0x14794bcd9*/\n      (*(void (__fastcall **)(__int64))(*(_QWORD *)v5 + 2360LL))(v5); /*0x14794bcef*/\n    }\n    else\n    {\n      v38 = 30; /*0x14794bcf7*/\n      sub_142B96100(&v33, &v38, &Src, qword_1502745A0); /*0x14794bd1d*/\n      (*(void (__fastcall **)(_QWORD, __int128 *))(**(_QWORD **)(a1 + 512) + 16LL))(*(_QWORD *)(a1 + 512), &v33); /*0x14794bd33*/\n      *(_QWORD *)&v33 = off_15047C650; /*0x14794bd41*/\n      sub_1443B0640(v36 + 1LL, &v38, &v35); /*0x14794bd58*/\n    }\n    v6 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1144LL))(a1); /*0x14794bd6a*/\n    if ( v6 ) /*0x14794bd73*/\n    {\n      v7 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v6 + 1392LL))(v6); /*0x14794bd8b*/\n      v8 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 104LL))(a1); /*0x14794bd98*/\n      sub_1475AC030(v8, v7, 0); /*0x14794bda7*/\n    }\n    v9 = *(volatile signed __int32 **)(a1 + 640); /*0x14794bdaf*/\n    *(_OWORD *)(a1 + 632) = 0; /*0x14794bdb6*/\n    if ( v9 && !_InterlockedDecrement(v9 + 3) ) /*0x14794bdc2*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v9 + 8LL))(v9); /*0x14794bdcf*/\n    *(_DWORD *)(a1 + 648) = -1; /*0x14794bdd5*/\n    v10 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 2184LL))(a1); /*0x14794bdec*/\n    sub_1413B89C0(v10); /*0x14794bdf5*/\n    (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)a1 + 1520LL))(a1, &v33); /*0x14794be0b*/\n    if ( (_QWORD)v33 ) /*0x14794be18*/\n    {\n      if ( *(_BYTE *)v33 ) /*0x14794be1e*/\n      {\nLABEL_16:\n        sub_141C116D0(v34); /*0x14794be30*/\n        v11 = *((volatile signed __int32 **)&v33 + 1); /*0x14794be3d*/\n        v33 = 0; /*0x14794be41*/\n        if ( v11 ) /*0x14794be48*/\n        {\n          if ( !_InterlockedDecrement(v11 + 2) ) /*0x14794be4a*/\n          {\n            (**(void (__fastcall ***)(volatile signed __int32 *))v11)(v11); /*0x14794be59*/\n            if ( !_InterlockedDecrement(v11 + 3) ) /*0x14794be5f*/\n              (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v11 + 8LL))(v11); /*0x14794be6f*/\n          }\n          v12 = *((volatile signed __int32 **)&v33 + 1); /*0x14794be75*/\n          v34 = 0; /*0x14794be79*/\n          if ( *((_QWORD *)&v33 + 1) ) /*0x14794be84*/\n          {\n            if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v33 + 1) + 8LL)) ) /*0x14794be86*/\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v12)(v12); /*0x14794be95*/\n              if ( !_InterlockedDecrement(v12 + 3) ) /*0x14794be9b*/\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v12 + 8LL))(v12); /*0x14794beab*/\n            }\n          }\n        }\n        v13 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 512LL))(a1); /*0x14794bebe*/\n        (*(void (__fastcall **)(__int64))(*(_QWORD *)v13 + 112LL))(v13); /*0x14794bed1*/\n        goto LABEL_25; /*0x14794bed1*/\n      }\n    }\n    else\n    {\n      *(_DWORD *)qword_153959138 = -559038242; /*0x14794c0e3*/\n      if ( *(_BYTE *)v33 ) /*0x14794c0ed*/\n        goto LABEL_16; /*0x14794c0f0*/\n    }\n    *(_DWORD *)qword_153959140 = -559038242; /*0x14794be2a*/\n    goto LABEL_16; /*0x14794be2a*/\n  }\nLABEL_25:\n  (*(void (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1); /*0x14794bed7*/\n  v14 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1144LL))(a1); /*0x14794bef7*/\n  if ( v14 ) /*0x14794bf00*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v14 + 3152LL))(v14); /*0x14794bf12*/\n  v15 = *(_QWORD *)(a1 + 480); /*0x14794bf1b*/\n  if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1) ) /*0x14794bf2c*/\n    v16 = (*(unsigned int (__fastcall **)(__int64))(*(_QWORD *)(*(_QWORD *)(a1 + 464) + 32LL) + 24LL))(*(_QWORD *)(a1 + 464) + 32LL); /*0x14794bf4f*/\n  else\n    v16 = 0; /*0x14794bf53*/\n  sub_141E2F120(v15, v16); /*0x14794bf58*/\n  v17 = *(_BYTE **)(a1 + 2872); /*0x14794bf5d*/\n  if ( v17 ) /*0x14794bf67*/\n  {\n    if ( *v17 ) /*0x14794bf69*/\n      goto LABEL_33; /*0x14794bf6c*/\n    goto LABEL_32; /*0x14794bf6c*/\n  }\n  *(_DWORD *)qword_153959D90 = -559038242; /*0x14794bfec*/\n  if ( !**(_BYTE **)(a1 + 2872) ) /*0x14794bffc*/\nLABEL_32:\n    *(_DWORD *)qword_153959D98 = -559038242; /*0x14794bf6e*/\nLABEL_33:\n  v18 = *(_QWORD *)(a1 + 2888); /*0x14794bf7b*/\n  *(_QWORD *)&v33 = off_150288930; /*0x14794bf89*/\n  *((_QWORD *)&v33 + 1) = a1; /*0x14794bf8d*/\n  v35 = &v33; /*0x14794bf95*/\n  sub_140CA33F0(v18); /*0x14794bf99*/\n  v19 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 2696LL))(a1); /*0x14794bfab*/\n  if ( v19 ) /*0x14794bfb4*/\n  {\n    v20 = (__int64 *)v19; /*0x14794bfb6*/\n    v21 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1); /*0x14794bfc6*/\n    v22 = *v20; /*0x14794bfcc*/\n    if ( v21 ) /*0x14794bfd1*/\n      (*(void (__fastcall **)(__int64 *, __int64))(v22 + 32))(v20, a1); /*0x14794bfdd*/\n    else\n      (*(void (__fastcall **)(__int64 *))(v22 + 40))(v20); /*0x14794c00e*/\n  }\n  v23 = *(_QWORD *)(a1 + 1776); /*0x14794c014*/\n  if ( v23 ) /*0x14794c01e*/\n  {\n    sub_140D138A0(v23 + 464); /*0x14794c027*/\n    v24 = *(volatile signed __int32 **)(v23 + 456); /*0x14794c02f*/\n    *(_OWORD *)(v23 + 448) = 0; /*0x14794c036*/\n    if ( v24 ) /*0x14794c040*/\n    {\n      if ( !_InterlockedDecrement(v24 + 3) ) /*0x14794c042*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v24 + 8LL))(v24); /*0x14794c04f*/\n    }\n  }\n  v37 = 0; /*0x14794c055*/\n  if ( *(_BYTE *)(a1 + 3488) == 1 ) /*0x14794c063*/\n  {\n    sub_142114A90(&v33, a1 + 3000); /*0x14794c070*/\n    v37 = 1; /*0x14794c076*/\n  }\n  if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1) /*0x14794c0a6*/\n    && (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 480LL))(a1) )\n  {\n    v25 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 472LL))(a1); /*0x14794c0c2*/\n    v26 = *(_QWORD *)(v25 + 112); /*0x14794c0c9*/\n    if ( v26 ) /*0x14794c0d0*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v26 + 8)); /*0x14794c0d2*/\n      v27 = *(volatile signed __int32 **)(v25 + 112); /*0x14794c0d6*/\n    }\n    else\n    {\n      v27 = nullptr; /*0x14794c0fb*/\n    }\n    v28 = *(_QWORD *)(v25 + 104); /*0x14794c0fd*/\n    if ( v28 ) /*0x14794c104*/\n    {\n      v29 = v37; /*0x14794c106*/\n      v30 = v33; /*0x14794c10e*/\n      if ( *(_BYTE *)(v28 + 760) == 1 ) /*0x14794c11a*/\n      {\n        sub_140A41B10(v28 + 200); /*0x14794c123*/\n        *(_BYTE *)(v28 + 760) = 0; /*0x14794c128*/\n      }\n      if ( v29 ) /*0x14794c132*/\n      {\n        if ( *(_BYTE *)(v28 + 770) ) /*0x14794c134*/\n        {\n          if ( *(_WORD *)(v28 + 768) == v30 ) /*0x14794c145*/\n          {\n            *(_BYTE *)(v28 + 770) = 0; /*0x14794c147*/\n            if ( *(_BYTE *)(v28 + 1336) == 1 ) /*0x14794c155*/\n            {\n              sub_140A41B10(v28 + 776); /*0x14794c15e*/\n              *(_BYTE *)(v28 + 1336) = 0; /*0x14794c163*/\n            }\n          }\n        }\n      }\n    }\n    if ( v27 ) /*0x14794c16d*/\n    {\n      if ( !_InterlockedDecrement(v27 + 2) ) /*0x14794c16f*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v27)(v27); /*0x14794c17e*/\n        if ( !_InterlockedDecrement(v27 + 3) ) /*0x14794c184*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v27 + 8LL))(v27); /*0x14794c194*/\n      }\n    }\n  }\n  v31 = sub_147948F80(a1); /*0x14794c19e*/\n  result = sub_1420E98C0(a1 + 2992, v31); /*0x14794c1b0*/\n  if ( v37 == 1 ) /*0x14794c1bd*/\n    return sub_140AC1670(&v33); /*0x14794c1c3*/\n  return result; /*0x14794c1c9*/\n}",
      "refs": [
        {
          "addr": "0x1426cd9f0",
          "name": "sub_1426CD9F0"
        },
        {
          "addr": "0x142b96100",
          "name": "sub_142B96100"
        },
        {
          "addr": "0x150bbc481",
          "name": "Src"
        },
        {
          "addr": "0x1502745a0",
          "name": "qword_1502745A0"
        },
        {
          "addr": "0x15047c650",
          "name": "off_15047C650"
        },
        {
          "addr": "0x1443b0640",
          "name": "sub_1443B0640"
        },
        {
          "addr": "0x1475ac030",
          "name": "sub_1475AC030"
        },
        {
          "addr": "0x1413b89c0",
          "name": "sub_1413B89C0"
        },
        {
          "addr": "0x141c116d0",
          "name": "sub_141C116D0"
        },
        {
          "addr": "0x153959138",
          "name": "qword_153959138"
        },
        {
          "addr": "0x153959140",
          "name": "qword_153959140"
        },
        {
          "addr": "0x141e2f120",
          "name": "sub_141E2F120"
        },
        {
          "addr": "0x153959d90",
          "name": "qword_153959D90"
        },
        {
          "addr": "0x153959d98",
          "name": "qword_153959D98"
        },
        {
          "addr": "0x150288930",
          "name": "off_150288930"
        },
        {
          "addr": "0x140ca33f0",
          "name": "sub_140CA33F0"
        },
        {
          "addr": "0x140d138a0",
          "name": "sub_140D138A0"
        },
        {
          "addr": "0x142114a90",
          "name": "sub_142114A90"
        },
        {
          "addr": "0x140a41b10",
          "name": "sub_140A41B10"
        },
        {
          "addr": "0x147948f80",
          "name": "sub_147948F80"
        },
        {
          "addr": "0x1420e98c0",
          "name": "sub_1420E98C0"
        },
        {
          "addr": "0x140ac1670",
          "name": "sub_140AC1670"
        }
      ]
    },
    {
      "addr": "0x147947D90",
      "code": "// Hidden C++ exception states: #wind=3\nvoid __fastcall sub_147947D90(__int64 a1)\n{\n  __int64 v2; // rcx\n  __int64 v3; // rcx\n  signed __int32 v4; // eax\n  signed __int32 v5; // ett\n  __int128 v6; // rax\n  __int64 v7; // rcx\n  __int64 v8; // r12\n  __int128 *v9; // r15\n  __int64 v10; // r14\n  __int64 (__fastcall *v11)(); // rax\n  __int64 v12; // r13\n  __int64 v13; // rax\n  _QWORD *v14; // r13\n  __int64 v15; // rcx\n  volatile signed __int32 *v16; // r15\n  volatile signed __int32 *v17; // r15\n  __int64 v18; // rax\n  __int64 v19; // [rsp+28h] [rbp-58h]\n  __int128 v20; // [rsp+30h] [rbp-50h]\n  __int128 v21; // [rsp+40h] [rbp-40h] BYREF\n  __int128 v22; // [rsp+50h] [rbp-30h]\n  PSRWLOCK SRWLock; // [rsp+68h] [rbp-18h]\n  char v24; // [rsp+70h] [rbp-10h]\n  __int128 v25; // [rsp+78h] [rbp-8h]\n  __int64 v26; // [rsp+88h] [rbp+8h]\n  __int64 v27; // [rsp+90h] [rbp+10h]\n\n  v27 = -2; /*0x147947dab*/\n  v2 = *(_QWORD *)(a1 + 3744); /*0x147947db6*/\n  if ( v2 && !(*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)v2 + 24LL))(v2) ) /*0x147947dd2*/\n  {\n    v20 = 0; /*0x147947de3*/\n    v3 = *(_QWORD *)(a1 + 2824); /*0x147947de7*/\n    if ( v3 ) /*0x147947df1*/\n    {\n      v4 = *(_DWORD *)(v3 + 8); /*0x147947df7*/\n      while ( v4 ) /*0x147947e02*/\n      {\n        v5 = v4; /*0x147947e07*/\n        v4 = _InterlockedCompareExchange((volatile signed __int32 *)(v3 + 8), v4 + 1, v4); /*0x147947e07*/\n        if ( v5 == v4 ) /*0x147947e0c*/\n        {\n          v20 = *(_OWORD *)(a1 + 2816); /*0x147947e1c*/\n          if ( (_QWORD)v20 ) /*0x147947e23*/\n          {\n            AcquireSRWLockShared(&stru_153958C80); /*0x147947e41*/\n            _InterlockedIncrement64(&qword_153958CE0); /*0x147947e46*/\n            ReleaseSRWLockShared(&stru_153958C80); /*0x147947e51*/\n            *(_QWORD *)&v6 = xmmword_153958CE8; /*0x147947e56*/\n            if ( (_QWORD)xmmword_153958CE8 && *(_BYTE *)xmmword_153958CE8 == 1 ) /*0x147947e65*/\n            {\n              if ( *((_QWORD *)&xmmword_153958CE8 + 1) ) /*0x147947e71*/\n              {\n                _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_153958CE8 + 1) + 8LL)); /*0x147947e77*/\n                v6 = xmmword_153958CE8; /*0x147947e7b*/\n              }\n              else\n              {\n                *((_QWORD *)&v6 + 1) = 0; /*0x147948144*/\n              }\n              v7 = qword_153958CF8; /*0x147948146*/\n              SRWLock = &stru_153958C80; /*0x14794814d*/\n              v24 = 1; /*0x147948151*/\n              v25 = v6; /*0x147948155*/\n              v26 = qword_153958CF8; /*0x14794815d*/\n              if ( (_QWORD)v6 && !*(_BYTE *)v6 ) /*0x14794816a*/\n              {\n                *(_DWORD *)qword_153958D00 = -559038242; /*0x14794817a*/\n                v7 = v26; /*0x147948180*/\n              }\n            }\n            else\n            {\n              SRWLock = nullptr; /*0x147947e8e*/\n              v24 = 0; /*0x147947e96*/\n              v25 = 0; /*0x147947e9d*/\n              v26 = 0; /*0x147947ea1*/\n              sub_140BA4320(&stru_153958C80); /*0x147947eb0*/\n              v7 = 0; /*0x147947eb5*/\n            }\n            v21 = 0; /*0x147947ebe*/\n            v22 = 0; /*0x147947ec2*/\n            v8 = *(_QWORD *)(v20 + 304); /*0x147947ec6*/\n            if ( *(_QWORD *)(v20 + 312) < 0x10u ) /*0x147947ed5*/\n              v9 = (__int128 *)(v20 + 288); /*0x147947ee0*/\n            else\n              v9 = *(__int128 **)(v20 + 288); /*0x147947ed7*/\n            if ( v8 < 0 ) /*0x147947eea*/\n              unknown_libname_5(v7, *((_QWORD *)&v6 + 1)); /*0x1479481aa*/\n            if ( (unsigned __int64)v8 > 0xF ) /*0x147947ef4*/\n            {\n              v19 = v7; /*0x147947f0f*/\n              v10 = 22; /*0x147947f1e*/\n              if ( (v8 | 0xFuLL) >= 0x17 ) /*0x147947f24*/\n                v10 = v8 | 0xF; /*0x147947f24*/\n              v11 = (*off_1538E3BF8[0])[1]; /*0x147947f32*/\n              if ( (v8 | 0xFuLL) < 0xFFF ) /*0x147947f3d*/\n              {\n                v14 = (_QWORD *)((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v11)( /*0x147947f72*/\n                                  off_1538E3BF8[0],\n                                  v10 + 1);\n                if ( !v14 ) /*0x147947f78*/\n                {\n                  sub_141320A60(v10 + 1); /*0x14794819c*/\n                  v14 = nullptr; /*0x1479481a2*/\n                }\n              }\n              else\n              {\n                v12 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v11)(off_1538E3BF8[0], v10 + 40); /*0x147947f4a*/\n                if ( !v12 ) /*0x147947f50*/\n                  sub_141320A60(v10 + 40); /*0x14794818d*/\n                v13 = v12; /*0x147947f56*/\n                v14 = (_QWORD *)((v12 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x147947f5d*/\n                *(v14 - 1) = v13; /*0x147947f61*/\n              }\n              *(_QWORD *)&v21 = v14; /*0x147947f7e*/\n              *(_QWORD *)&v22 = v8; /*0x147947f82*/\n              *((_QWORD *)&v22 + 1) = v10; /*0x147947f86*/\n              memcpy(v14, v9, v8 + 1); /*0x147947f96*/\n              v7 = v19; /*0x147947f9b*/\n            }\n            else\n            {\n              *(_QWORD *)&v22 = *(_QWORD *)(v20 + 304); /*0x147947ef6*/\n              *((_QWORD *)&v22 + 1) = 15; /*0x147947efa*/\n              v21 = *v9; /*0x147947f06*/\n            }\n            (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)v7 + 2208LL))(v7, &v21); /*0x147947fad*/\n            if ( *((_QWORD *)&v22 + 1) >= 0x10u ) /*0x147947fbf*/\n            {\n              v15 = v21; /*0x147947fc1*/\n              if ( (unsigned __int64)(*((_QWORD *)&v22 + 1) + 1LL) >= 0x1000 ) /*0x147947fd0*/\n              {\n                if ( (unsigned __int64)(v21 - 8 - *(_QWORD *)(v21 - 8)) >= 0x20 ) /*0x147947fe1*/\n                  invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1479481c3*/\n                v15 = *(_QWORD *)(v21 - 8); /*0x147947fee*/\n              }\n              sub_1500BAE10(v15); /*0x147947ff1*/\n            }\n            v16 = *((volatile signed __int32 **)&v25 + 1); /*0x147947ff9*/\n            v25 = 0; /*0x147947ffd*/\n            if ( v16 ) /*0x147948004*/\n            {\n              if ( !_InterlockedDecrement(v16 + 2) ) /*0x147948006*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v16)(v16); /*0x147948016*/\n                if ( !_InterlockedDecrement(v16 + 3) ) /*0x14794801c*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v16 + 8LL))(v16); /*0x14794802d*/\n              }\n              v17 = *((volatile signed __int32 **)&v25 + 1); /*0x147948033*/\n              v26 = 0; /*0x147948037*/\n              if ( *((_QWORD *)&v25 + 1) ) /*0x147948042*/\n              {\n                if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v25 + 1) + 8LL)) ) /*0x147948044*/\n                {\n                  (**(void (__fastcall ***)(volatile signed __int32 *))v17)(v17); /*0x147948054*/\n                  if ( !_InterlockedDecrement(v17 + 3) ) /*0x14794805a*/\n                    (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v17 + 8LL))(v17); /*0x14794806b*/\n                }\n              }\n            }\n            if ( v24 == 1 ) /*0x147948075*/\n              sub_140BA4320(SRWLock); /*0x14794807b*/\n            v18 = *(_QWORD *)((*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 3744) + 328LL))(*(_QWORD *)(a1 + 3744)) /*0x147948098*/\n                            + 16);\n            if ( v18 ) /*0x14794809f*/\n              (*(void (__fastcall **)(_QWORD))(**(_QWORD **)(v18 + 24) + 112LL))(*(_QWORD *)(v18 + 24)); /*0x1479480ac*/\n            (*(void (__fastcall **)(__int64))(*(_QWORD *)a1 + 512LL))(a1); /*0x1479480cc*/\n            _guard_dispatch_icall_fptr(); /*0x1479480f7*/\n          }\n          break; /*0x1479480f7*/\n        }\n      }\n    }\n    if ( *((_QWORD *)&v20 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v20 + 1) + 8LL)) ) /*0x147948104*/\n    {\n      (***((void (__fastcall ****)(_QWORD))&v20 + 1))(*((_QWORD *)&v20 + 1)); /*0x147948113*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v20 + 1) + 12LL)) ) /*0x147948119*/\n        (*(void (__fastcall **)(_QWORD))(**((_QWORD **)&v20 + 1) + 8LL))(*((_QWORD *)&v20 + 1)); /*0x147948129*/\n    }\n  }\n}",
      "refs": [
        {
          "addr": "0x1500c3e08",
          "name": "AcquireSRWLockShared"
        },
        {
          "addr": "0x153958c80",
          "name": "stru_153958C80"
        },
        {
          "addr": "0x153958ce0",
          "name": "qword_153958CE0"
        },
        {
          "addr": "0x1500c3e2c",
          "name": "ReleaseSRWLockShared"
        },
        {
          "addr": "0x153958ce8",
          "name": "xmmword_153958CE8"
        },
        {
          "addr": "0x153958cf8",
          "name": "qword_153958CF8"
        },
        {
          "addr": "0x153958d00",
          "name": "qword_153958D00"
        },
        {
          "addr": "0x140ba4320",
          "name": "sub_140BA4320"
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
          "addr": "0x1500cbf30",
          "name": "memcpy"
        },
        {
          "addr": "0x150cce8d0",
          "name": "_invoke_watson"
        },
        {
          "addr": "0x1500bae10",
          "name": "sub_1500BAE10"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        }
      ]
    }
  ]
}
```
