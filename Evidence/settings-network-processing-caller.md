# Network receive-caller navigation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "addr": "0x142B67790",
  "code": "// Hidden C++ exception states: #wind=11\n__int64 __fastcall sub_142B67790(_QWORD *a1, char a2)\n{\n  __int64 v4; // rdx\n  unsigned __int8 v5; // al\n  __int64 v6; // rdx\n  __int64 v7; // r8\n  _BYTE *v8; // rcx\n  _QWORD *v9; // rcx\n  __int64 v10; // rax\n  volatile signed __int32 *v11; // r15\n  _BYTE *v12; // rax\n  _QWORD *v13; // rsi\n  volatile signed __int32 *v14; // r15\n  volatile signed __int32 *v15; // r15\n  __int64 v16; // rbx\n  _QWORD *v17; // r15\n  __int64 v18; // r12\n  __int64 v19; // rsi\n  __int64 v20; // rdx\n  __int64 v21; // r13\n  __int64 v22; // rcx\n  __int64 v23; // r13\n  __int64 v24; // rcx\n  volatile signed __int32 *v25; // rcx\n  __int64 v26; // rax\n  __int64 v27; // rcx\n  __int64 v28; // r14\n  char v29; // al\n  __int64 v30; // r8\n  __int64 v31; // rcx\n  __int64 v32; // rax\n  __int64 v33; // rsi\n  __int64 v34; // r14\n  __int64 v35; // rcx\n  volatile signed __int32 *v36; // rbx\n  volatile signed __int32 *v37; // rbx\n  __int64 v38; // rcx\n  __int64 result; // rax\n  int v40; // r8d\n  __int128 v41; // [rsp+198h] [rbp-50h] BYREF\n  const char *v42; // [rsp+1A8h] [rbp-40h] BYREF\n  __int64 v43; // [rsp+1B0h] [rbp-38h]\n  __int128 v44; // [rsp+1B8h] [rbp-30h]\n  __int128 v45; // [rsp+1C8h] [rbp-20h]\n  char v46; // [rsp+1D8h] [rbp-10h]\n  __int64 v47; // [rsp+1E0h] [rbp-8h]\n  __int64 v48; // [rsp+1E8h] [rbp+0h]\n  char v49; // [rsp+1F0h] [rbp+8h]\n  __int128 v50; // [rsp+1F8h] [rbp+10h] BYREF\n  __int64 *v51; // [rsp+208h] [rbp+20h]\n  char v52; // [rsp+210h] [rbp+28h]\n  char v53[8]; // [rsp+218h] [rbp+30h] BYREF\n  __int64 v54; // [rsp+220h] [rbp+38h]\n  __int128 v55; // [rsp+228h] [rbp+40h]\n  __int64 v56; // [rsp+238h] [rbp+50h] BYREF\n  __int64 v57; // [rsp+240h] [rbp+58h]\n  __m128i v58; // [rsp+248h] [rbp+60h] BYREF\n  _QWORD *v59; // [rsp+258h] [rbp+70h]\n  __int128 v60; // [rsp+260h] [rbp+78h]\n  char v61; // [rsp+280h] [rbp+98h]\n  __int128 v62; // [rsp+288h] [rbp+A0h] BYREF\n  __int128 v63; // [rsp+298h] [rbp+B0h]\n  __int64 v64; // [rsp+2B0h] [rbp+C8h]\n  unsigned __int8 v65; // [rsp+2BFh] [rbp+D7h]\n  __int64 v66; // [rsp+2C0h] [rbp+D8h]\n\n  v66 = -2; /*0x142b677b2*/\n  if ( dword_1539D8988 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b677e2*/\n                                   + 4LL) )\n    goto LABEL_79; /*0x142b677e2*/\n  while ( 1 ) /*0x142b677ef*/\n  {\n    v51 = qword_1539D8850; /*0x142b677ef*/\n    v52 = 0; /*0x142b677f3*/\n    v54 = 0; /*0x142b677fb*/\n    v61 = 0; /*0x142b67803*/\n    v52 = sub_1448024D0(qword_1539D8850, v53, &v58); /*0x142b67819*/\n    LOBYTE(v4) = 44; /*0x142b6782a*/\n    v5 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))(*off_1538E3C00)[2])(off_1538E3C00, v4); /*0x142b6782c*/\n    v8 = (_BYTE *)a1[11]; /*0x142b67833*/\n    if ( !v8 ) /*0x142b6783a*/\n    {\n      *(_DWORD *)qword_1539A8528 = -559038242; /*0x142b678eb*/\n      if ( *(_BYTE *)a1[11] ) /*0x142b678f5*/\n        goto LABEL_5; /*0x142b678f8*/\nLABEL_4:\n      *(_DWORD *)qword_1539A8530 = -559038242; /*0x142b67845*/\n      goto LABEL_5; /*0x142b6784c*/\n    }\n    if ( !*v8 ) /*0x142b67840*/\n      goto LABEL_4; /*0x142b67843*/\nLABEL_5:\n    v65 = v5; /*0x142b67852*/\n    if ( !*(_QWORD *)(a1[13] + 24LL) ) /*0x142b6785c*/\n      goto LABEL_42; /*0x142b6785c*/\n    v9 = (_QWORD *)a1[32]; /*0x142b67867*/\n    if ( !v9 ) /*0x142b67871*/\n      goto LABEL_77; /*0x142b67871*/\n    v58 = 0; /*0x142b6787a*/\n    v59 = nullptr; /*0x142b6787e*/\n    v10 = v9[14]; /*0x142b67886*/\n    if ( v10 ) /*0x142b6788d*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v10 + 8)); /*0x142b6788f*/\n      v11 = (volatile signed __int32 *)v58.m128i_i64[1]; /*0x142b67893*/\n      v12 = (_BYTE *)v9[13]; /*0x142b6789b*/\n      v58 = *(__m128i *)(v9 + 13); /*0x142b6789f*/\n      if ( v11 ) /*0x142b678a6*/\n      {\n        if ( !_InterlockedDecrement(v11 + 2) ) /*0x142b678a8*/\n        {\n          v13 = v9; /*0x142b678b5*/\n          (**(void (__fastcall ***)(volatile signed __int32 *))v11)(v11); /*0x142b678bb*/\n          v9 = v13; /*0x142b678c1*/\n          if ( !_InterlockedDecrement(v11 + 3) ) /*0x142b678c4*/\n          {\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v11 + 8LL))(v11); /*0x142b678d5*/\n            v9 = v13; /*0x142b678db*/\n          }\n        }\n        v12 = (_BYTE *)v58.m128i_i64[0]; /*0x142b678de*/\n      }\n    }\n    else\n    {\n      v12 = (_BYTE *)v9[13]; /*0x142b67903*/\n      v58 = (__m128i)(unsigned __int64)v12; /*0x142b67907*/\n    }\n    if ( !v12 || (v59 = v9, !*v12) ) /*0x142b67920*/\nLABEL_77:\n      sub_1408ADBD0(v9, v6, v7); /*0x142b67e0d*/\n    (*(void (__fastcall **)(_QWORD *))(*v9 + 112LL))(v9); /*0x142b67930*/\n    v14 = (volatile signed __int32 *)v58.m128i_i64[1]; /*0x142b6793a*/\n    v58 = 0; /*0x142b6793e*/\n    if ( v14 ) /*0x142b67945*/\n    {\n      if ( !_InterlockedDecrement(v14 + 2) ) /*0x142b67947*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v14)(v14); /*0x142b67957*/\n        if ( !_InterlockedDecrement(v14 + 3) ) /*0x142b6795d*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v14 + 8LL))(v14); /*0x142b6796e*/\n      }\n      v15 = (volatile signed __int32 *)v58.m128i_i64[1]; /*0x142b67974*/\n      v59 = nullptr; /*0x142b67978*/\n      if ( v58.m128i_i64[1] ) /*0x142b67983*/\n      {\n        if ( !_InterlockedDecrement((volatile signed __int32 *)(v58.m128i_i64[1] + 8)) ) /*0x142b67985*/\n        {\n          (**(void (__fastcall ***)(volatile signed __int32 *))v15)(v15); /*0x142b67995*/\n          if ( !_InterlockedDecrement(v15 + 3) ) /*0x142b6799b*/\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v15 + 8LL))(v15); /*0x142b679ac*/\n        }\n      }\n    }\n    v16 = a1[27]; /*0x142b679b2*/\n    if ( !v16 ) /*0x142b679bc*/\n      goto LABEL_42; /*0x142b679bc*/\n    if ( Mtx_lock((_Mtx_t)(v16 + 32)) ) /*0x142b679c9*/\n    {\n      std::_Throw_Cpp_error(5); /*0x142b67ea4*/\nLABEL_82:\n      *(_DWORD *)(v16 + 108) = 2147483646; /*0x142b67eaa*/\n      std::_Throw_Cpp_error(6); /*0x142b67eb6*/\nLABEL_83:\n      invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142b67ebc*/\n    }\n    if ( *(_DWORD *)(v16 + 108) == 0x7FFFFFFF ) /*0x142b679dd*/\n      goto LABEL_82; /*0x142b679dd*/\n    v17 = *(_QWORD **)(v16 + 368); /*0x142b679e3*/\n    *(_QWORD *)(v16 + 368) = 0; /*0x142b679ea*/\n    v18 = *(_QWORD *)(v16 + 352); /*0x142b679f5*/\n    v19 = *(_QWORD *)(v16 + 360); /*0x142b679fc*/\n    *(_OWORD *)(v16 + 352) = 0; /*0x142b67a06*/\n    v58.m128i_i64[0] = v18; /*0x142b67a0d*/\n    v58.m128i_i64[1] = v19; /*0x142b67a11*/\n    v59 = v17; /*0x142b67a15*/\n    Mtx_unlock((_Mtx_t)(v16 + 32)); /*0x142b67a1c*/\n    v21 = v18; /*0x142b67a21*/\n    if ( v18 == v19 ) /*0x142b67a27*/\n      break; /*0x142b67a27*/\n    while ( 1 ) /*0x142b67a30*/\n    {\n      v22 = *(_QWORD *)(v21 + 56); /*0x142b67a30*/\n      if ( !v22 ) /*0x142b67a37*/\n        break; /*0x142b67a37*/\n      (*(void (__fastcall **)(__int64))(*(_QWORD *)v22 + 16LL))(v22); /*0x142b67a44*/\n      v21 += 64; /*0x142b67a4b*/\n      if ( v21 == v19 ) /*0x142b67a52*/\n        goto LABEL_32; /*0x142b67a52*/\n    }\n    std::_Xbad_function_call(); /*0x142b67e13*/\nLABEL_79:\n    sub_1500BE3C0(&dword_1539D8988); /*0x142b67e19*/\n    if ( dword_1539D8988 == -1 ) /*0x142b67e2c*/\n    {\n      v42 = \"Network - run events\"; /*0x142b67e39*/\n      v43 = 20; /*0x142b67e3d*/\n      v62 = *(_OWORD *)&off_1503BC380; /*0x142b67e4c*/\n      LOBYTE(v40) = 1; /*0x142b67e79*/\n      sub_140B4F110( /*0x142b67e7c*/\n        (unsigned int)qword_1539D8850,\n        (unsigned int)&v62,\n        v40,\n        (unsigned int)&v42,\n        0,\n        (__int64)off_1503BC178);\n      atexit(sub_142B8CF70); /*0x142b67e89*/\n      Init_thread_footer(&dword_1539D8988); /*0x142b67e95*/\n    }\n  }\nLABEL_32:\n  if ( v18 ) /*0x142b67a57*/\n  {\n    if ( v18 != v19 ) /*0x142b67a5c*/\n    {\n      v23 = v18; /*0x142b67a5e*/\n      do /*0x142b67a77*/\n      {\n        v24 = *(_QWORD *)(v23 + 56); /*0x142b67a79*/\n        if ( v24 ) /*0x142b67a80*/\n        {\n          LOBYTE(v20) = v23 != v24; /*0x142b67a85*/\n          (*(void (__fastcall **)(__int64, __int64))(*(_QWORD *)v24 + 32LL))(v24, v20); /*0x142b67a8f*/\n          *(_QWORD *)(v23 + 56) = 0; /*0x142b67a95*/\n        }\n        v23 += 64; /*0x142b67a70*/\n      }\n      while ( v23 != v19 ); /*0x142b67a77*/\n    }\n    if ( (unsigned __int64)v17 - v18 >= 0x1000 ) /*0x142b67aa9*/\n    {\n      if ( (unsigned __int64)(v18 - 8 - *(_QWORD *)(v18 - 8)) >= 0x20 ) /*0x142b67abb*/\n        goto LABEL_83; /*0x142b67abb*/\n      v18 = *(_QWORD *)(v18 - 8); /*0x142b67ac5*/\n    }\n    sub_1500BAE10(v18); /*0x142b67ace*/\n  }\nLABEL_42:\n  *(_QWORD *)&v62 = a1; /*0x142b67adb*/\n  BYTE8(v62) = a2; /*0x142b67ae2*/\n  if ( !*(_BYTE *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) + 288LL) ) /*0x142b67afc*/\n    _dyn_tls_on_demand_init(); /*0x142b67b05*/\n  v25 = *(volatile signed __int32 **)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b67b1d*/\n                                    + 10496LL);\n  if ( v25 ) /*0x142b67b27*/\n  {\n    v26 = *(_QWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) + 10488LL); /*0x142b67b3c*/\n    _InterlockedIncrement(v25 + 3); /*0x142b67b43*/\n    *(_QWORD *)&v63 = v26; /*0x142b67b47*/\n    *((_QWORD *)&v63 + 1) = v25; /*0x142b67b4e*/\n    _InterlockedIncrement(v25 + 3); /*0x142b67b55*/\n    if ( !_InterlockedDecrement(v25 + 3) ) /*0x142b67b59*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v25 + 8LL))(v25); /*0x142b67b66*/\n    if ( a2 ) /*0x142b67b6f*/\n    {\nLABEL_48:\n      sub_142B6C910((__int64 *)&v62, &v58); /*0x142b67b71*/\n      goto LABEL_71; /*0x142b67b81*/\n    }\n  }\n  else\n  {\n    v63 = 0; /*0x142b67b90*/\n    if ( a2 ) /*0x142b67b96*/\n      goto LABEL_48; /*0x142b67b96*/\n  }\n  v27 = a1[35]; /*0x142b67b98*/\n  if ( !v27 || (*(unsigned int (__fastcall **)(__int64))(*(_QWORD *)(v27 + 24) + 8LL))(v27 + 24) ) /*0x142b67bb0*/\n  {\n    v42 = \"NetworkSystem::runEvents task\"; /*0x142b67bc6*/\n    v43 = 29; /*0x142b67bca*/\n    v47 = 0; /*0x142b67bd2*/\n    v44 = 0; /*0x142b67bdd*/\n    v45 = 0; /*0x142b67be1*/\n    v46 = 0; /*0x142b67be5*/\n    v28 = a1[37]; /*0x142b67be9*/\n    v55 = 0; /*0x142b67bf0*/\n    v29 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v28 + 72LL))(v28); /*0x142b67bfe*/\n    v49 = BYTE8(v62); /*0x142b67c0c*/\n    v48 = v62; /*0x142b67c16*/\n    v30 = *((_QWORD *)&v63 + 1); /*0x142b67c1a*/\n    v64 = *((_QWORD *)&v63 + 1); /*0x142b67c24*/\n    if ( *((_QWORD *)&v63 + 1) ) /*0x142b67c2b*/\n    {\n      v31 = v63; /*0x142b67c2d*/\n      _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&v63 + 1) + 12LL)); /*0x142b67c34*/\n      v58.m128i_i64[0] = (__int64)off_1503BC390; /*0x142b67c40*/\n      v58.m128i_i64[1] = v48; /*0x142b67c48*/\n      LOBYTE(v59) = v49; /*0x142b67c50*/\n      *(_QWORD *)&v60 = v31; /*0x142b67c53*/\n      *((_QWORD *)&v60 + 1) = v30; /*0x142b67c57*/\n      _InterlockedIncrement((volatile signed __int32 *)(v30 + 12)); /*0x142b67c5e*/\n    }\n    else\n    {\n      v58.m128i_i64[0] = (__int64)off_1503BC390; /*0x142b67c6c*/\n      v58.m128i_i64[1] = v62; /*0x142b67c77*/\n      LOBYTE(v59) = BYTE8(v62); /*0x142b67c82*/\n      v60 = 0; /*0x142b67c88*/\n    }\n    v41 = v55; /*0x142b67c90*/\n    v55 = 0; /*0x142b67c97*/\n    sub_1408D8660((unsigned int)&v56, v28, (unsigned int)&v42, (unsigned int)&v41, v29, (__int64)&v58); /*0x142b67cb3*/\n    v50 = 0; /*0x142b67cb9*/\n    if ( v57 ) /*0x142b67cc4*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v57 + 8)); /*0x142b67cc6*/\n      v32 = v57; /*0x142b67cca*/\n    }\n    else\n    {\n      v32 = 0; /*0x142b67cd0*/\n    }\n    *(_QWORD *)&v50 = v56; /*0x142b67cd6*/\n    *((_QWORD *)&v50 + 1) = v32; /*0x142b67cda*/\n    sub_14110A7C0(v28, &v50); /*0x142b67ce5*/\n    v33 = v57; /*0x142b67cef*/\n    v34 = v56 + 144; /*0x142b67cf3*/\n    if ( !v56 ) /*0x142b67cfd*/\n      v34 = 0; /*0x142b67cfd*/\n    v35 = v64; /*0x142b67d01*/\n    if ( v64 && !_InterlockedDecrement((volatile signed __int32 *)(v64 + 12)) ) /*0x142b67d0d*/\n      (*(void (__fastcall **)(__int64))(*(_QWORD *)v35 + 8LL))(v35); /*0x142b67d1a*/\n    v36 = *((volatile signed __int32 **)&v55 + 1); /*0x142b67d20*/\n    if ( *((_QWORD *)&v55 + 1) ) /*0x142b67d27*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v55 + 1) + 8LL)) ) /*0x142b67d29*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v36)(v36); /*0x142b67d38*/\n        if ( !_InterlockedDecrement(v36 + 3) ) /*0x142b67d3e*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v36 + 8LL))(v36); /*0x142b67d4e*/\n      }\n    }\n    a1[35] = v34; /*0x142b67d54*/\n    v37 = (volatile signed __int32 *)a1[36]; /*0x142b67d5b*/\n    a1[36] = v33; /*0x142b67d62*/\n    if ( v37 ) /*0x142b67d6c*/\n    {\n      if ( !_InterlockedDecrement(v37 + 2) ) /*0x142b67d6e*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v37)(v37); /*0x142b67d7d*/\n        if ( !_InterlockedDecrement(v37 + 3) ) /*0x142b67d83*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v37 + 8LL))(v37); /*0x142b67d93*/\n      }\n    }\n  }\nLABEL_71:\n  v38 = *((_QWORD *)&v63 + 1); /*0x142b67d99*/\n  if ( *((_QWORD *)&v63 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v63 + 1) + 12LL)) ) /*0x142b67da5*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v38 + 8LL))(v38); /*0x142b67db2*/\n  result = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), _QWORD))(*off_1538E3C00)[2])(off_1538E3C00, v65); /*0x142b67dcd*/\n  if ( v52 == 1 ) /*0x142b67dd8*/\n    return sub_148DD25F0(&off_1538FC8B8, v53, v51 + 12); /*0x142b67dec*/\n  return result; /*0x142b67df2*/\n}",
  "refs": [
    {
      "addr": "0x1539d8988",
      "name": "dword_1539D8988"
    },
    {
      "addr": "0x153910ee8",
      "name": "TlsIndex"
    },
    {
      "addr": "0x1539d8850",
      "name": "qword_1539D8850"
    },
    {
      "addr": "0x1448024d0",
      "name": "sub_1448024D0"
    },
    {
      "addr": "0x1538e3c00",
      "name": "off_1538E3C00"
    },
    {
      "addr": "0x1539a8528",
      "name": "qword_1539A8528"
    },
    {
      "addr": "0x1539a8530",
      "name": "qword_1539A8530"
    },
    {
      "addr": "0x1408adbd0",
      "name": "sub_1408ADBD0"
    },
    {
      "addr": "0x1500caa90",
      "name": "?_Throw_Cpp_error@std@@YAXH@Z"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1500caa80",
      "name": "_Mtx_lock"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    },
    {
      "addr": "0x1500caa70",
      "name": "?_Xbad_function_call@std@@YAXXZ"
    },
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x15081f8f1",
      "name": "aNetworkRunEven",
      "string": "Network - run events"
    },
    {
      "addr": "0x1503bc380",
      "name": "off_1503BC380"
    },
    {
      "addr": "0x140b4f110",
      "name": "sub_140B4F110"
    },
    {
      "addr": "0x1503bc178",
      "name": "off_1503BC178"
    },
    {
      "addr": "0x1500bae50",
      "name": "atexit"
    },
    {
      "addr": "0x142b8cf70",
      "name": "sub_142B8CF70"
    },
    {
      "addr": "0x1500be480",
      "name": "_Init_thread_footer"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1500c4e30",
      "name": "__dyn_tls_on_demand_init"
    },
    {
      "addr": "0x142b6c910",
      "name": "sub_142B6C910"
    },
    {
      "addr": "0x150896bb0",
      "name": "aNetworksystemR",
      "string": "NetworkSystem::runEvents task"
    },
    {
      "addr": "0x1503bc390",
      "name": "off_1503BC390"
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
      "addr": "0x148dd25f0",
      "name": "sub_148DD25F0"
    },
    {
      "addr": "0x1538fc8b8",
      "name": "off_1538FC8B8"
    }
  ]
}
```
