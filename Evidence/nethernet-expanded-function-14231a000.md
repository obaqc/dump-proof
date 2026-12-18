# NetherNet function 0x14231A000

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm significant operations with assembly.

```json
{
  "addr": "0x14231A000",
  "code": "// Hidden C++ exception states: #wind=8\nvoid (__fastcall **__fastcall sub_14231A000(\n        __int64 *a1,\n        __int64 a2,\n        void (__fastcall ***a3)(_QWORD, _OWORD *),\n        _OWORD *a4))(_QWORD, _OWORD *)\n{\n  void (__fastcall **v8)(_QWORD, _QWORD); // rax\n  __int128 v9; // xmm1\n  __int64 v10; // r15\n  __int64 v11; // r14\n  __int64 v12; // rax\n  __int64 v13; // rbx\n  __int64 v14; // rax\n  __int128 v15; // xmm1\n  _QWORD *v16; // rbx\n  __int64 v17; // r9\n  __int64 v18; // r12\n  __int64 (__fastcall **v19)(); // rax\n  void (__fastcall **v20)(__int128 *); // rax\n  _QWORD *v21; // r13\n  __int64 v22; // rax\n  _QWORD *v23; // r12\n  volatile signed __int32 *v24; // rbx\n  volatile signed __int32 *v25; // r15\n  volatile signed __int32 *v26; // r14\n  __int64 v27; // rax\n  volatile signed __int32 *v28; // rcx\n  volatile signed __int32 *v29; // rbx\n  __int64 v30; // rcx\n  signed __int32 v31; // eax\n  signed __int32 v32; // ett\n  __int64 v33; // rax\n  volatile signed __int32 *v34; // rbx\n  __int64 v35; // r12\n  volatile signed __int32 *v36; // rbx\n  volatile signed __int32 *v37; // rbx\n  volatile signed __int32 *v38; // rdi\n  void (__fastcall **result)(_QWORD, _OWORD *); // rax\n  _OWORD v40[4]; // [rsp+168h] [rbp-60h] BYREF\n  _BYTE v41[40]; // [rsp+1A8h] [rbp-20h]\n  _QWORD v42[4]; // [rsp+1D8h] [rbp+10h] BYREF\n  __int128 v43; // [rsp+1F8h] [rbp+30h]\n  char v44; // [rsp+208h] [rbp+40h]\n  __int64 v45; // [rsp+210h] [rbp+48h]\n  _OWORD v46[4]; // [rsp+218h] [rbp+50h] BYREF\n  __int128 v47; // [rsp+258h] [rbp+90h]\n  __int128 v48; // [rsp+268h] [rbp+A0h]\n  __int64 v49; // [rsp+278h] [rbp+B0h]\n  __int64 (__fastcall **v50)(); // [rsp+288h] [rbp+C0h] BYREF\n  __int64 v51; // [rsp+290h] [rbp+C8h]\n  __int128 v52; // [rsp+2C8h] [rbp+100h]\n  _OWORD v53[4]; // [rsp+2D8h] [rbp+110h] BYREF\n  _QWORD *v54; // [rsp+318h] [rbp+150h]\n  _QWORD *v55; // [rsp+320h] [rbp+158h]\n  __int128 v56; // [rsp+328h] [rbp+160h] BYREF\n  volatile signed __int32 *v57; // [rsp+338h] [rbp+170h]\n  __int128 *v58; // [rsp+360h] [rbp+198h]\n  __int128 v59; // [rsp+368h] [rbp+1A0h]\n  _QWORD *v60; // [rsp+380h] [rbp+1B8h]\n  __int128 v61; // [rsp+388h] [rbp+1C0h]\n  __int128 v62; // [rsp+3A0h] [rbp+1D8h] BYREF\n  _QWORD *v63; // [rsp+3B0h] [rbp+1E8h]\n  __int128 v64; // [rsp+3B8h] [rbp+1F0h]\n  _QWORD *v65; // [rsp+3C8h] [rbp+200h]\n  __int64 v66; // [rsp+3D0h] [rbp+208h]\n\n  v66 = -2; /*0x14231a022*/\n  v40[0] = 0; /*0x14231a03c*/\n  if ( *a3 ) /*0x14231a040*/\n  {\n    (**a3)(a3, v40); /*0x14231a052*/\n    v8 = (void (__fastcall **)(_QWORD, _QWORD))*a3; /*0x14231a058*/\n  }\n  else\n  {\n    v8 = nullptr; /*0x14231a05d*/\n  }\n  *a3 = nullptr; /*0x14231a05f*/\n  *(_QWORD *)&v40[0] = v8; /*0x14231a066*/\n  *(_QWORD *)v41 = 0x2D00000002LL; /*0x14231a078*/\n  v9 = a4[1]; /*0x14231a080*/\n  *(_OWORD *)&v41[8] = *a4; /*0x14231a085*/\n  *(_OWORD *)&v41[24] = v9; /*0x14231a089*/\n  v42[0] = \"void __cdecl Bedrock::Threading::Async<Bedrock::Result<Json::Value, JsonRpc::JsonRpcError>>::logError(TaskGro\" /*0x14231a094*/\n           \"up &&, Bedrock::LogOrAssertLevel, Bedrock::LogArea, brstd::move_only_function<std::string ()>, Bedrock::CallS\"\n           \"tack::Frame) && [TResult = Bedrock::Result<Json::Value, JsonRpc::JsonRpcError>, TaskGroup = TaskGroup &]\";\n  v42[1] = 322; /*0x14231a098*/\n  v42[2] = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\src\\\\base\\\\Core\\\\include\\\\Core/Threading/Async.h\"; /*0x14231a0a7*/\n  v42[3] = 59; /*0x14231a0ab*/\n  v43 = xmmword_150384630; /*0x14231a0ba*/\n  v44 = 0; /*0x14231a0be*/\n  v45 = 0; /*0x14231a0c2*/\n  v10 = *a1; /*0x14231a0ca*/\n  *(_QWORD *)&v59 = *a1; /*0x14231a0cd*/\n  v11 = a1[1]; /*0x14231a0d4*/\n  *((_QWORD *)&v59 + 1) = v11; /*0x14231a0d8*/\n  *(_OWORD *)a1 = 0; /*0x14231a0df*/\n  v46[0] = 0; /*0x14231a0e2*/\n  if ( v8 ) /*0x14231a0e9*/\n  {\n    (*v8)(v40, v46); /*0x14231a0f6*/\n    v12 = *(_QWORD *)&v40[0]; /*0x14231a0fc*/\n  }\n  else\n  {\n    v12 = 0; /*0x14231a102*/\n  }\n  *(_QWORD *)&v40[0] = 0; /*0x14231a104*/\n  *(_QWORD *)&v46[0] = v12; /*0x14231a10c*/\n  v47 = *(_OWORD *)v41; /*0x14231a11b*/\n  v48 = *(_OWORD *)&v41[16]; /*0x14231a122*/\n  v49 = *(_QWORD *)&v41[32]; /*0x14231a12e*/\n  v51 = 0; /*0x14231a135*/\n  v50 = off_150393140; /*0x14231a147*/\n  v13 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 104); /*0x14231a168*/\n  if ( !v13 ) /*0x14231a16e*/\n    sub_141320A60(104); /*0x14231a88f*/\n  *(_OWORD *)v13 = 0; /*0x14231a17b*/\n  if ( *(_QWORD *)&v46[0] ) /*0x14231a185*/\n  {\n    (**(void (__fastcall ***)(_OWORD *, __int64))&v46[0])(v46, v13); /*0x14231a191*/\n    v14 = *(_QWORD *)&v46[0]; /*0x14231a197*/\n  }\n  else\n  {\n    v14 = 0; /*0x14231a19d*/\n  }\n  *(_QWORD *)&v46[0] = 0; /*0x14231a19f*/\n  *(_QWORD *)v13 = v14; /*0x14231a1a7*/\n  v15 = v48; /*0x14231a1af*/\n  *(_OWORD *)(v13 + 64) = v47; /*0x14231a1b5*/\n  *(_OWORD *)(v13 + 80) = v15; /*0x14231a1b9*/\n  *(_QWORD *)(v13 + 96) = v49; /*0x14231a1c2*/\n  v51 = v13; /*0x14231a1c6*/\n  v59 = 0; /*0x14231a1cd*/\n  v52 = 0; /*0x14231a1d4*/\n  *(_QWORD *)&v64 = v10; /*0x14231a1db*/\n  *((_QWORD *)&v64 + 1) = v11; /*0x14231a1e2*/\n  v16 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14231a203*/\n                    off_1538E3BF8[0],\n                    976);\n  if ( !v16 ) /*0x14231a209*/\n    sub_141320A60(976); /*0x14231a89f*/\n  v16[1] = 0x100000001LL; /*0x14231a219*/\n  *v16 = off_150393040; /*0x14231a224*/\n  v61 = 0; /*0x14231a22a*/\n  if ( v11 ) /*0x14231a234*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v11 + 8)); /*0x14231a236*/\n    v18 = *((_QWORD *)&v64 + 1); /*0x14231a242*/\n    v10 = v64; /*0x14231a242*/\n  }\n  else\n  {\n    v18 = 0; /*0x14231a24b*/\n  }\n  *(_QWORD *)&v61 = v10; /*0x14231a24e*/\n  *((_QWORD *)&v61 + 1) = v18; /*0x14231a255*/\n  v53[0] = 0; /*0x14231a25c*/\n  if ( v50 ) /*0x14231a26d*/\n  {\n    ((void (__fastcall *)(__int64 (__fastcall ***)(), _OWORD *))*v50)(&v50, v53); /*0x14231a280*/\n    v19 = v50; /*0x14231a286*/\n  }\n  else\n  {\n    v19 = nullptr; /*0x14231a28f*/\n  }\n  v50 = nullptr; /*0x14231a291*/\n  *(_QWORD *)&v53[0] = v19; /*0x14231a29c*/\n  v65 = v16; /*0x14231a2a3*/\n  v63 = v16 + 2; /*0x14231a2b2*/\n  LOBYTE(v17) = 1; /*0x14231a2bc*/\n  sub_140FF9380(v16 + 2, a2, v42, v17); /*0x14231a2bf*/\n  v56 = 0; /*0x14231a2c5*/\n  if ( *(_QWORD *)&v53[0] ) /*0x14231a2d6*/\n  {\n    (**(void (__fastcall ***)(_OWORD *, __int128 *))&v53[0])(v53, &v56); /*0x14231a2e9*/\n    v20 = *(void (__fastcall ***)(__int128 *))&v53[0]; /*0x14231a2ef*/\n  }\n  else\n  {\n    v20 = nullptr; /*0x14231a2f8*/\n  }\n  v21 = v65; /*0x14231a2fa*/\n  *(_QWORD *)&v53[0] = 0; /*0x14231a301*/\n  *(_QWORD *)&v56 = v20; /*0x14231a30c*/\n  *(_OWORD *)(v65 + 21) = 0; /*0x14231a313*/\n  v21[20] = &off_150272B00; /*0x14231a322*/\n  v21[23] = &off_1503930E0; /*0x14231a330*/\n  *((_OWORD *)v21 + 12) = 0; /*0x14231a33e*/\n  v60 = v21 + 24; /*0x14231a349*/\n  if ( v20 ) /*0x14231a350*/\n  {\n    (*v20)(&v56); /*0x14231a35c*/\n    v22 = v56; /*0x14231a362*/\n  }\n  else\n  {\n    v22 = 0; /*0x14231a36b*/\n  }\n  *(_QWORD *)&v56 = 0; /*0x14231a36d*/\n  v21[24] = v22; /*0x14231a378*/\n  memset(v21 + 32, 0, 0x118u); /*0x14231a391*/\n  *((_BYTE *)v21 + 528) = 1; /*0x14231a396*/\n  sub_140001000(&v62, 0); /*0x14231a3a7*/\n  sub_140001920(v21 + 32, &v62); /*0x14231a3ba*/\n  sub_1400010E0(&v62); /*0x14231a3c2*/\n  *((_BYTE *)v21 + 536) = 1; /*0x14231a3c7*/\n  *((_BYTE *)v21 + 824) = 0; /*0x14231a3cf*/\n  if ( (_QWORD)v56 ) /*0x14231a3e1*/\n    (*(void (__fastcall **)(__int128 *))(v56 + 8))(&v56); /*0x14231a3ee*/\n  v21[2] = off_150393060; /*0x14231a3fb*/\n  v21[20] = off_150393090; /*0x14231a406*/\n  v21[23] = off_1503930B0; /*0x14231a414*/\n  *((_DWORD *)v21 + 208) = 0; /*0x14231a422*/\n  *(_OWORD *)(v21 + 105) = 0; /*0x14231a42d*/\n  *(_OWORD *)(v21 + 107) = 0; /*0x14231a435*/\n  *(_OWORD *)(v21 + 109) = 0; /*0x14231a43d*/\n  *(_OWORD *)(v21 + 111) = 0; /*0x14231a445*/\n  v21[113] = 0; /*0x14231a44d*/\n  Mtx_init_in_situ((_Mtx_t)(v21 + 104), 2); /*0x14231a45d*/\n  *((_DWORD *)v21 + 228) = v10 == 0; /*0x14231a46a*/\n  *(_OWORD *)(v21 + 115) = 0; /*0x14231a471*/\n  *(_OWORD *)((char *)v21 + 929) = 0; /*0x14231a479*/\n  v21[119] = v10; /*0x14231a481*/\n  v21[120] = v18; /*0x14231a488*/\n  v61 = 0; /*0x14231a48f*/\n  v21[121] = 0; /*0x14231a496*/\n  if ( !v21[24] ) /*0x14231a4a1*/\n    *(_DWORD *)qword_1539CB4E0 = -559038242; /*0x14231a4b2*/\n  v23 = v63; /*0x14231a4c2*/\n  if ( *(_QWORD *)&v53[0] ) /*0x14231a4c9*/\n    (*(void (__fastcall **)(_OWORD *))(*(_QWORD *)&v53[0] + 8LL))(v53); /*0x14231a4d6*/\n  v24 = *((volatile signed __int32 **)&v61 + 1); /*0x14231a4dc*/\n  if ( *((_QWORD *)&v61 + 1) ) /*0x14231a4e6*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v61 + 1) + 8LL)) ) /*0x14231a4e8*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v24)(v24); /*0x14231a4f7*/\n      if ( !_InterlockedDecrement(v24 + 3) ) /*0x14231a4fd*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v24 + 8LL))(v24); /*0x14231a50d*/\n    }\n  }\n  v25 = (volatile signed __int32 *)(v21 + 1); /*0x14231a513*/\n  v26 = (volatile signed __int32 *)v21 + 3; /*0x14231a517*/\n  v54 = v23; /*0x14231a51b*/\n  v55 = v21; /*0x14231a522*/\n  v27 = v21[22]; /*0x14231a529*/\n  if ( !v27 || !*(_DWORD *)(v27 + 8) ) /*0x14231a535*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)v21 + 2); /*0x14231a53e*/\n    _InterlockedIncrement((volatile signed __int32 *)v21 + 3); /*0x14231a549*/\n    v21[21] = v21 + 20; /*0x14231a54e*/\n    v28 = (volatile signed __int32 *)v21[22]; /*0x14231a555*/\n    v21[22] = v21; /*0x14231a55c*/\n    if ( v28 && !_InterlockedDecrement(v28 + 3) ) /*0x14231a568*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v28 + 8LL))(v28); /*0x14231a575*/\n    if ( !_InterlockedDecrement(v25) ) /*0x14231a57b*/\n    {\n      (*(void (__fastcall **)(_QWORD *))*v21)(v21); /*0x14231a58b*/\n      if ( !_InterlockedDecrement(v26) ) /*0x14231a591*/\n        (*(void (__fastcall **)(_QWORD *))(*v21 + 8LL))(v21); /*0x14231a5a2*/\n    }\n  }\n  v53[0] = 0; /*0x14231a5ab*/\n  _InterlockedIncrement((volatile signed __int32 *)v21 + 2); /*0x14231a5b2*/\n  *(_QWORD *)&v53[0] = v23; /*0x14231a5b7*/\n  *((_QWORD *)&v53[0] + 1) = v21; /*0x14231a5be*/\n  (*(void (__fastcall **)(__int64, _OWORD *))(*(_QWORD *)a2 + 24LL))(a2, v53); /*0x14231a5d6*/\n  v29 = *((volatile signed __int32 **)&v64 + 1); /*0x14231a5e4*/\n  if ( (_QWORD)v64 ) /*0x14231a5ee*/\n  {\n    v62 = v64; /*0x14231a5f4*/\n    v64 = 0; /*0x14231a605*/\n    v30 = v21[22]; /*0x14231a60c*/\n    if ( !v30 ) /*0x14231a616*/\nLABEL_86:\n      sub_1408DADB0(v30); /*0x14231a8aa*/\n    v31 = *(_DWORD *)(v30 + 8); /*0x14231a61c*/\n    do /*0x14231a630*/\n    {\n      if ( !v31 ) /*0x14231a622*/\n        goto LABEL_86; /*0x14231a622*/\n      v32 = v31; /*0x14231a62b*/\n      v31 = _InterlockedCompareExchange((volatile signed __int32 *)(v30 + 8), v31 + 1, v31); /*0x14231a62b*/\n    }\n    while ( v32 != v31 ); /*0x14231a630*/\n    v33 = v21[21]; /*0x14231a632*/\n    v34 = (volatile signed __int32 *)v21[22]; /*0x14231a639*/\n    v35 = v33 - 144; /*0x14231a640*/\n    if ( !v33 ) /*0x14231a64a*/\n      v35 = 0; /*0x14231a64a*/\n    if ( v34 ) /*0x14231a651*/\n    {\n      _InterlockedIncrement(v34 + 3); /*0x14231a653*/\n      if ( !_InterlockedDecrement(v34 + 2) ) /*0x14231a657*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v34)(v34); /*0x14231a66a*/\n        if ( !_InterlockedDecrement(v34 + 3) ) /*0x14231a670*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v34 + 8LL))(v34); /*0x14231a681*/\n        v21 = v65; /*0x14231a687*/\n      }\n    }\n    else\n    {\n      v35 = 0; /*0x14231a690*/\n    }\n    *(_QWORD *)&v56 = off_150393110; /*0x14231a6a1*/\n    *((_QWORD *)&v56 + 1) = v35; /*0x14231a6a8*/\n    v57 = v34; /*0x14231a6af*/\n    v58 = &v56; /*0x14231a6bd*/\n    (*(void (__fastcall **)(_QWORD))(*(_QWORD *)v62 + 16LL))(v62); /*0x14231a6cb*/\n    v36 = *((volatile signed __int32 **)&v62 + 1); /*0x14231a6d2*/\n    v23 = v63; /*0x14231a6dc*/\n    if ( *((_QWORD *)&v62 + 1) ) /*0x14231a6e3*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v62 + 1) + 8LL)) ) /*0x14231a6e5*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v36)(v36); /*0x14231a6f4*/\n        if ( !_InterlockedDecrement(v36 + 3) ) /*0x14231a6fa*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v36 + 8LL))(v36); /*0x14231a70a*/\n      }\n    }\n    v29 = *((volatile signed __int32 **)&v64 + 1); /*0x14231a710*/\n  }\n  if ( v29 ) /*0x14231a71a*/\n  {\n    if ( !_InterlockedDecrement(v29 + 2) ) /*0x14231a71c*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v29)(v29); /*0x14231a72b*/\n      if ( !_InterlockedDecrement(v29 + 3) ) /*0x14231a731*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v29 + 8LL))(v29); /*0x14231a741*/\n    }\n  }\n  v37 = *((volatile signed __int32 **)&v52 + 1); /*0x14231a747*/\n  if ( *((_QWORD *)&v52 + 1) ) /*0x14231a751*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v52 + 1) + 8LL)) ) /*0x14231a753*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v37)(v37); /*0x14231a762*/\n      if ( !_InterlockedDecrement(v37 + 3) ) /*0x14231a768*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v37 + 8LL))(v37); /*0x14231a778*/\n    }\n  }\n  if ( v50 ) /*0x14231a788*/\n    ((void (__fastcall *)(__int64 (__fastcall ***)()))v50[1])(&v50); /*0x14231a795*/\n  v56 = 0; /*0x14231a79e*/\n  _InterlockedIncrement((volatile signed __int32 *)v21 + 2); /*0x14231a7a5*/\n  *(_QWORD *)&v56 = v23; /*0x14231a7aa*/\n  *((_QWORD *)&v56 + 1) = v21; /*0x14231a7b1*/\n  sub_14110A7C0(a2, &v56); /*0x14231a7c2*/\n  if ( *(_QWORD *)&v46[0] ) /*0x14231a7cf*/\n    (*(void (__fastcall **)(_OWORD *))(*(_QWORD *)&v46[0] + 8LL))(v46); /*0x14231a7d9*/\n  v38 = *((volatile signed __int32 **)&v59 + 1); /*0x14231a7df*/\n  if ( *((_QWORD *)&v59 + 1) ) /*0x14231a7e9*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v59 + 1) + 8LL)) ) /*0x14231a7eb*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v38)(v38); /*0x14231a7fa*/\n      if ( !_InterlockedDecrement(v38 + 3) ) /*0x14231a800*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v38 + 8LL))(v38); /*0x14231a810*/\n    }\n  }\n  if ( !_InterlockedDecrement(v25) ) /*0x14231a816*/\n  {\n    (*(void (__fastcall **)(_QWORD *))*v21)(v21); /*0x14231a826*/\n    if ( !_InterlockedDecrement(v26) ) /*0x14231a82c*/\n      (*(void (__fastcall **)(_QWORD *))(*v21 + 8LL))(v21); /*0x14231a83d*/\n  }\n  if ( *(_QWORD *)&v40[0] ) /*0x14231a84a*/\n    (*(void (__fastcall **)(_OWORD *))(*(_QWORD *)&v40[0] + 8LL))(v40); /*0x14231a854*/\n  result = *a3; /*0x14231a85a*/\n  if ( *a3 ) /*0x14231a85a*/\n    return (void (__fastcall **)(_QWORD, _OWORD *))((__int64 (__fastcall *)(void (__fastcall ***)(_QWORD, _OWORD *)))result[1])(a3); /*0x14231a869*/\n  return result; /*0x14231a86f*/\n}",
  "refs": [
    {
      "addr": "0x150b15489",
      "name": "aVoidCdeclBedro_0",
      "string": "void __cdecl Bedrock::Threading::Async<Bedrock::Result<Json::Value, JsonRpc::JsonRpcError>>::logError(TaskGroup &&, Bedrock::LogOrAssertLevel, Bedrock::LogArea, brstd::move_only_function<std::string ()>, Bedrock::CallStack::Frame) && [TResult = Bedrock::Result<Json::Value, JsonRpc::JsonRpcError>, TaskGroup = TaskGroup &]"
    },
    {
      "addr": "0x1508a44ce",
      "name": "aDAWork1SSrcBas_2",
      "string": "D:\\a\\_work\\1\\s\\src\\base\\Core\\include\\Core/Threading/Async.h"
    },
    {
      "addr": "0x150384630",
      "name": "xmmword_150384630"
    },
    {
      "addr": "0x150393140",
      "name": "off_150393140"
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
      "addr": "0x150393040",
      "name": "off_150393040"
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
      "addr": "0x1503930e0",
      "name": "off_1503930E0"
    },
    {
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x140001000",
      "name": "sub_140001000"
    },
    {
      "addr": "0x140001920",
      "name": "sub_140001920"
    },
    {
      "addr": "0x1400010e0",
      "name": "sub_1400010E0"
    },
    {
      "addr": "0x150393060",
      "name": "off_150393060"
    },
    {
      "addr": "0x150393090",
      "name": "off_150393090"
    },
    {
      "addr": "0x1503930b0",
      "name": "off_1503930B0"
    },
    {
      "addr": "0x1500ca900",
      "name": "_Mtx_init_in_situ"
    },
    {
      "addr": "0x1539cb4e0",
      "name": "qword_1539CB4E0"
    },
    {
      "addr": "0x1408dadb0",
      "name": "sub_1408DADB0"
    },
    {
      "addr": "0x150393110",
      "name": "off_150393110"
    },
    {
      "addr": "0x14110a7c0",
      "name": "sub_14110A7C0"
    }
  ]
}
```
