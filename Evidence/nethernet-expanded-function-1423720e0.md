# NetherNet function 0x1423720E0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm significant operations with assembly.

```json
{
  "addr": "0x1423720E0",
  "code": "// Hidden C++ exception states: #wind=12\n_OWORD *__fastcall sub_1423720E0(__int64 a1, _OWORD *a2, _QWORD *a3, __int128 *a4)\n{\n  __int64 v6; // rdi\n  _QWORD *v7; // r13\n  volatile signed __int32 *v8; // rsi\n  __int64 v9; // rdi\n  volatile signed __int32 *v10; // r14\n  volatile signed __int32 *v11; // rcx\n  signed __int32 v12; // eax\n  volatile signed __int32 *v13; // r12\n  signed __int32 v14; // ett\n  __int64 v15; // r14\n  __int64 perf_frequency; // rsi\n  __int64 perf_counter; // rax\n  unsigned __int64 v18; // rcx\n  __int64 v19; // rdx\n  __int64 v20; // rax\n  __int64 v21; // rdx\n  __int64 v22; // rt2\n  __int64 v23; // rax\n  __int64 v24; // rdx\n  __int64 v25; // rdx\n  __int64 v26; // r12\n  _QWORD *v27; // rsi\n  __int64 v28; // r13\n  _OWORD *v29; // r14\n  __int64 v30; // r15\n  __int64 v31; // rax\n  __int64 v32; // rcx\n  _QWORD *v33; // rax\n  char v34; // al\n  __int128 v35; // xmm1\n  __int64 v36; // rax\n  __int64 v37; // rdi\n  __int64 v38; // r15\n  __int64 (__fastcall **v39)(); // r12\n  __int64 v40; // rcx\n  volatile signed __int32 *v41; // r14\n  __int64 v42; // rcx\n  volatile signed __int32 *v43; // rsi\n  volatile signed __int32 *v44; // rsi\n  __int64 v45; // rsi\n  __int128 v46; // xmm0\n  __int64 v47; // rax\n  __int64 v48; // rdx\n  volatile signed __int32 *v49; // rsi\n  __int128 v50; // xmm0\n  __int64 v51; // rsi\n  __int128 v52; // kr00_16\n  _OWORD *v53; // rdi\n  __int64 v54; // rax\n  __int64 v55; // rax\n  unsigned __int64 v56; // rcx\n  unsigned __int64 v57; // rdx\n  __int128 v58; // xmm6\n  volatile signed __int32 *v59; // rsi\n  volatile signed __int32 *v60; // rsi\n  volatile signed __int32 *v61; // rsi\n  volatile signed __int32 *v62; // rsi\n  __int64 (__fastcall **v64)(); // [rsp+B8h] [rbp-30h] BYREF\n  _OWORD v65[3]; // [rsp+C0h] [rbp-28h]\n  __int128 *v66; // [rsp+F8h] [rbp+10h]\n  _OWORD *v67; // [rsp+100h] [rbp+18h]\n  _Mtx_t v68; // [rsp+108h] [rbp+20h]\n  __int64 v69; // [rsp+110h] [rbp+28h]\n  unsigned __int128 v70; // [rsp+118h] [rbp+30h] BYREF\n  __int128 v71; // [rsp+128h] [rbp+40h] BYREF\n  const char *v72; // [rsp+138h] [rbp+50h] BYREF\n  __int64 v73; // [rsp+140h] [rbp+58h]\n  const char *v74; // [rsp+148h] [rbp+60h]\n  __int64 v75; // [rsp+150h] [rbp+68h]\n  __int128 v76; // [rsp+158h] [rbp+70h]\n  char v77; // [rsp+168h] [rbp+80h]\n  __int64 v78; // [rsp+170h] [rbp+88h]\n  _BYTE v79[24]; // [rsp+178h] [rbp+90h] BYREF\n  __int64 v80; // [rsp+190h] [rbp+A8h]\n  unsigned __int64 v81; // [rsp+198h] [rbp+B0h]\n  __int128 v82; // [rsp+1A8h] [rbp+C0h] BYREF\n  __int128 v83; // [rsp+1B8h] [rbp+D0h] BYREF\n  _BYTE v84[24]; // [rsp+1C8h] [rbp+E0h] BYREF\n  __int128 v85; // [rsp+1E0h] [rbp+F8h]\n  __int128 v86; // [rsp+1F8h] [rbp+110h] BYREF\n  _QWORD *v87; // [rsp+210h] [rbp+128h]\n  __int64 (__fastcall **v88)(); // [rsp+218h] [rbp+130h]\n  __int64 (__fastcall **v89)(); // [rsp+220h] [rbp+138h]\n  __int128 v90; // [rsp+228h] [rbp+140h] BYREF\n  __int64 v91; // [rsp+240h] [rbp+158h]\n\n  v91 = -2; /*0x142372109*/\n  v66 = a4; /*0x142372114*/\n  v67 = a2; /*0x14237211b*/\n  sub_142373DB0(&v71); /*0x142372126*/\n  v6 = v71; /*0x14237212b*/\n  v7 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142372149*/\n                   off_1538E3BF8[0],\n                   72);\n  if ( !v7 ) /*0x14237214f*/\n    sub_141320A60(72); /*0x142372b27*/\n  v8 = *(volatile signed __int32 **)(v6 + 16); /*0x142372155*/\n  if ( !v8 ) /*0x14237215c*/\n  {\n    v9 = 0; /*0x1423721c6*/\n    v13 = nullptr; /*0x1423721c8*/\n    goto LABEL_15; /*0x1423721cb*/\n  }\n  v9 = *(_QWORD *)(v6 + 8); /*0x14237215e*/\n  _InterlockedIncrement(v8 + 3); /*0x142372162*/\n  v10 = v8 + 3; /*0x142372166*/\n  v11 = v8 + 2; /*0x14237216a*/\n  v12 = *((_DWORD *)v8 + 2); /*0x14237216e*/\n  v13 = nullptr; /*0x142372171*/\n  do /*0x14237218b*/\n  {\n    if ( !v12 ) /*0x142372182*/\n    {\n      v9 = 0; /*0x1423721cd*/\n      if ( _InterlockedDecrement(v10) ) /*0x1423721cf*/\n        goto LABEL_15; /*0x1423721d3*/\n      goto LABEL_14; /*0x1423721d3*/\n    }\n    v14 = v12; /*0x142372187*/\n    v12 = _InterlockedCompareExchange(v11, v12 + 1, v12); /*0x142372187*/\n  }\n  while ( v14 != v12 ); /*0x14237218b*/\n  _InterlockedIncrement(v10); /*0x14237218d*/\n  if ( !_InterlockedDecrement(v11) ) /*0x142372191*/\n  {\n    (**(void (__fastcall ***)(volatile signed __int32 *))v8)(v8); /*0x14237219f*/\n    if ( !_InterlockedDecrement(v10) ) /*0x1423721a5*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v8 + 8LL))(v8); /*0x1423721b5*/\n  }\n  v13 = v8; /*0x1423721bb*/\n  if ( !_InterlockedDecrement(v10) ) /*0x1423721c2*/\nLABEL_14:\n    (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v8 + 8LL))(v8); /*0x1423721d5*/\nLABEL_15:\n  *v7 = off_1503928A0; /*0x1423721e5*/\n  v7[1] = off_150392F10; /*0x1423721fe*/\n  v7[2] = v9; /*0x142372202*/\n  v7[3] = v13; /*0x142372206*/\n  v7[8] = v7 + 1; /*0x14237220a*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 152)) ) /*0x142372218*/\n  {\n    v87 = v7; /*0x142372b75*/\n    std::_Throw_Cpp_error(5); /*0x142372b81*/\n    goto LABEL_103; /*0x142372b81*/\n  }\n  if ( *(_DWORD *)(a1 + 228) == 0x7FFFFFFF ) /*0x14237222f*/\n  {\nLABEL_103:\n    *(_DWORD *)(a1 + 228) = 2147483646; /*0x142372b87*/\n    v87 = v7; /*0x142372b91*/\n    std::_Throw_Cpp_error(6); /*0x142372b9d*/\n    goto LABEL_104; /*0x142372b9d*/\n  }\n  v72 = \"JsonRpc::ResultAsync<ResultType> __cdecl JsonRpc::JsonRpcProvider::_registerAsyncResponseHandler(const Message &\" /*0x14237223c*/\n        \", JsonRpc::AsyncSendResult &&) [Message = JsonRpc::JsonWebRtcMessage, ResultType = Json::Value]\";\n  v73 = 207; /*0x142372240*/\n  v74 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\src\\\\engine\\\\JsonRpc\\\\include\\\\JsonRpc/JsonRpcProvider.h\"; /*0x14237224f*/\n  v75 = 67; /*0x142372253*/\n  v76 = xmmword_150390D10; /*0x142372262*/\n  v77 = 0; /*0x142372266*/\n  v78 = 0; /*0x14237226d*/\n  v15 = *(_QWORD *)(a1 + 456); /*0x142372278*/\n  perf_frequency = Query_perf_frequency(); /*0x142372284*/\n  perf_counter = Query_perf_counter(); /*0x142372287*/\n  v89 = (__int64 (__fastcall **)())v7; /*0x142372293*/\n  v68 = (_Mtx_t)(a1 + 152); /*0x14237229a*/\n  if ( perf_frequency == 24000000 ) /*0x14237229e*/\n  {\n    v18 = (unsigned __int64)(1000000000 * (perf_counter % 24000000) /*0x1423722fa*/\n                           + ((unsigned __int128)((__int64)0xB2F4FC0794908CF3uLL\n                                                * (__int128)(1000000000 * (perf_counter % 24000000))) >> 64)) >> 63;\n    v19 = 1000000000 * (perf_counter / 24000000) + 1000000000 * (perf_counter % 24000000) / 24000000; /*0x142372305*/\n  }\n  else if ( perf_frequency == 10000000 ) /*0x1423722a7*/\n  {\n    v19 = 100 * perf_counter; /*0x1423722a9*/\n  }\n  else\n  {\n    if ( (perf_frequency | (unsigned __int64)perf_counter) >> 32 ) /*0x142372310*/\n    {\n      v22 = perf_counter % perf_frequency; /*0x142372318*/\n      v20 = perf_counter / perf_frequency; /*0x142372318*/\n      v21 = v22; /*0x142372318*/\n    }\n    else\n    {\n      v21 = (unsigned int)perf_counter % (unsigned int)perf_frequency; /*0x14237231f*/\n      v20 = (unsigned int)perf_counter / (unsigned int)perf_frequency; /*0x14237231f*/\n    }\n    v18 = 1000000000 * v20; /*0x142372321*/\n    v23 = 1000000000 * v21; /*0x142372328*/\n    if ( (perf_frequency | (unsigned __int64)(1000000000 * v21)) >> 32 ) /*0x142372335*/\n      v24 = v23 / perf_frequency; /*0x142372340*/\n    else\n      v24 = (unsigned int)v23 / (unsigned int)perf_frequency; /*0x142372349*/\n    v19 = v18 + v24; /*0x14237234b*/\n  }\n  v25 = v15 + v19; /*0x14237234e*/\n  v78 = v25; /*0x142372351*/\n  v26 = *(_QWORD *)(a1 + 424); /*0x142372358*/\n  *(_QWORD *)v84 = a1; /*0x14237235f*/\n  v27 = a3 + 4; /*0x142372366*/\n  *(_OWORD *)&v84[8] = 0; /*0x14237236d*/\n  v85 = 0; /*0x142372374*/\n  v28 = a3[6]; /*0x14237237b*/\n  v29 = a3 + 4; /*0x142372384*/\n  if ( a3[7] >= 0x10u ) /*0x142372387*/\n    v29 = (_OWORD *)a3[4]; /*0x142372389*/\n  if ( v28 < 0 ) /*0x142372390*/\n  {\nLABEL_104:\n    v88 = v89; /*0x142372ba3*/\n    unknown_libname_5(v18, v25); /*0x142372bb1*/\n  }\n  if ( (unsigned __int64)v28 > 0xF ) /*0x1423723a1*/\n  {\n    v30 = 22; /*0x1423723cc*/\n    if ( (v28 | 0xFuLL) >= 0x17 ) /*0x1423723d2*/\n      v30 = v28 | 0xF; /*0x1423723d2*/\n    if ( (v28 | 0xFuLL) < 0xFFF ) /*0x1423723eb*/\n    {\n      v88 = v89; /*0x142372439*/\n      v33 = (_QWORD *)_guard_dispatch_icall_fptr(); /*0x142372443*/\n      if ( !v33 ) /*0x14237244a*/\n      {\n        v88 = v89; /*0x142372b5d*/\n        sub_141320A60(v30 + 1); /*0x142372b68*/\n        v33 = nullptr; /*0x142372b6e*/\n      }\n    }\n    else\n    {\n      v88 = v89; /*0x1423723ff*/\n      v31 = _guard_dispatch_icall_fptr(); /*0x142372409*/\n      if ( !v31 ) /*0x142372410*/\n      {\n        v88 = v89; /*0x142372b39*/\n        v69 = 0; /*0x142372b44*/\n        sub_141320A60(v30 + 40); /*0x142372b48*/\n        v31 = 0; /*0x142372b4d*/\n      }\n      v32 = v31; /*0x142372416*/\n      v33 = (_QWORD *)((v31 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x14237241d*/\n      *(v33 - 1) = v32; /*0x142372421*/\n    }\n    *(_QWORD *)&v84[8] = v33; /*0x142372450*/\n    *(_QWORD *)&v85 = v28; /*0x142372457*/\n    *((_QWORD *)&v85 + 1) = v30; /*0x14237245e*/\n    memcpy(v33, v29, v28 + 1); /*0x142372471*/\n  }\n  else\n  {\n    *(_QWORD *)&v85 = a3[6]; /*0x1423723a3*/\n    *((_QWORD *)&v85 + 1) = 15; /*0x1423723aa*/\n    *(_OWORD *)&v84[8] = *v29; /*0x1423723b9*/\n  }\n  v83 = 0; /*0x142372479*/\n  v34 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v26 + 72LL))(v26); /*0x14237248b*/\n  *(_QWORD *)v79 = a1; /*0x142372492*/\n  v35 = v85; /*0x14237249c*/\n  *(_OWORD *)&v79[8] = *(_OWORD *)&v84[8]; /*0x1423724a0*/\n  *(_QWORD *)&v85 = 0; /*0x1423724ae*/\n  *((_QWORD *)&v85 + 1) = 15; /*0x1423724b9*/\n  v84[8] = 0; /*0x1423724c4*/\n  v64 = off_150392F40; /*0x1423724d2*/\n  *(_QWORD *)&v65[0] = a1; /*0x1423724d6*/\n  *(_OWORD *)((char *)v65 + 8) = *(_OWORD *)&v79[8]; /*0x1423724da*/\n  *(_OWORD *)((char *)&v65[1] + 8) = v35; /*0x1423724de*/\n  v80 = 0; /*0x1423724e2*/\n  v81 = 15; /*0x1423724ed*/\n  v79[8] = 0; /*0x1423724f8*/\n  v82 = v83; /*0x142372506*/\n  v83 = 0; /*0x14237250d*/\n  sub_140A3B000((unsigned int)&v90, v26, (unsigned int)&v72, (unsigned int)&v82, v34, (__int64)&v64); /*0x142372536*/\n  v86 = 0; /*0x14237253f*/\n  if ( *((_QWORD *)&v90 + 1) ) /*0x142372550*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&v90 + 1) + 8LL)); /*0x142372552*/\n    v36 = *((_QWORD *)&v90 + 1); /*0x142372556*/\n  }\n  else\n  {\n    v36 = 0; /*0x14237255f*/\n  }\n  *(_QWORD *)&v86 = v90; /*0x142372568*/\n  *((_QWORD *)&v86 + 1) = v36; /*0x14237256f*/\n  sub_14110A7C0(v26, &v86); /*0x142372580*/\n  v37 = *((_QWORD *)&v90 + 1); /*0x14237258d*/\n  v38 = v90 + 144; /*0x142372594*/\n  if ( !(_QWORD)v90 ) /*0x14237259e*/\n    v38 = 0; /*0x14237259e*/\n  v39 = v89; /*0x1423725ad*/\n  if ( v81 < 0x10 ) /*0x1423725b4*/\n    goto LABEL_52; /*0x1423725b4*/\n  v40 = *(_QWORD *)&v79[8]; /*0x1423725b6*/\n  if ( v81 + 1 < 0x1000 ) /*0x1423725c8*/\n    goto LABEL_51; /*0x1423725c8*/\n  if ( (unsigned __int64)(*(_QWORD *)&v79[8] - 8LL - *(_QWORD *)(*(_QWORD *)&v79[8] - 8LL)) >= 0x20 ) /*0x1423725d9*/\n    goto LABEL_105; /*0x1423725d9*/\n  v40 = *(_QWORD *)(*(_QWORD *)&v79[8] - 8LL); /*0x1423725e6*/\nLABEL_51:\n  sub_1500BAE10(v40); /*0x1423725e9*/\nLABEL_52:\n  v41 = *((volatile signed __int32 **)&v83 + 1); /*0x1423725ee*/\n  if ( *((_QWORD *)&v83 + 1) ) /*0x1423725f8*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v83 + 1) + 8LL)) ) /*0x1423725fa*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v41)(v41); /*0x14237260a*/\n      if ( !_InterlockedDecrement(v41 + 3) ) /*0x142372610*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v41 + 8LL))(v41); /*0x142372621*/\n    }\n  }\n  if ( *((_QWORD *)&v85 + 1) < 0x10u ) /*0x142372632*/\n    goto LABEL_61; /*0x142372632*/\n  v42 = *(_QWORD *)&v84[8]; /*0x142372634*/\n  if ( (unsigned __int64)(*((_QWORD *)&v85 + 1) + 1LL) < 0x1000 ) /*0x142372646*/\n    goto LABEL_60; /*0x142372646*/\n  if ( (unsigned __int64)(*(_QWORD *)&v84[8] - 8LL - *(_QWORD *)(*(_QWORD *)&v84[8] - 8LL)) >= 0x20 ) /*0x142372657*/\nLABEL_105:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142372bca*/\n  v42 = *(_QWORD *)(*(_QWORD *)&v84[8] - 8LL); /*0x142372664*/\nLABEL_60:\n  sub_1500BAE10(v42); /*0x142372667*/\nLABEL_61:\n  v64 = v39; /*0x14237266c*/\n  *(_QWORD *)&v65[0] = v38; /*0x142372677*/\n  *((_QWORD *)&v65[0] + 1) = v37; /*0x14237267b*/\n  v70 = 0; /*0x142372682*/\n  sub_14236B7B0(a1 + 232, v79, v27, &v64); /*0x142372697*/\n  v43 = *((volatile signed __int32 **)&v65[0] + 1); /*0x14237269d*/\n  if ( *((_QWORD *)&v65[0] + 1) ) /*0x1423726ab*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v65[0] + 1) + 8LL)) ) /*0x1423726ad*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v43)(v43); /*0x1423726bc*/\n      if ( !_InterlockedDecrement(v43 + 3) ) /*0x1423726c2*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v43 + 8LL))(v43); /*0x1423726d2*/\n    }\n  }\n  if ( v64 ) /*0x1423726e6*/\n    (*(void (__fastcall **)(__int64 (__fastcall **)(), __int64))*v64)(v64, 1); /*0x1423726f3*/\n  v44 = *((volatile signed __int32 **)&v70 + 1); /*0x1423726f9*/\n  if ( *((_QWORD *)&v70 + 1) ) /*0x142372700*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v70 + 1) + 8LL)) ) /*0x142372702*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v44)(v44); /*0x142372711*/\n      if ( !_InterlockedDecrement(v44 + 3) ) /*0x142372717*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v44 + 8LL))(v44); /*0x142372727*/\n    }\n  }\n  Mtx_unlock((_Mtx_t)(a1 + 152)); /*0x142372730*/\n  v45 = *(_QWORD *)(a1 + 424); /*0x142372735*/\n  v72 = \"JsonRpc::ResultAsync<ResultType> __cdecl JsonRpc::JsonRpcProvider::_registerAsyncResponseHandler(const Message &\" /*0x14237273c*/\n        \", JsonRpc::AsyncSendResult &&) [Message = JsonRpc::JsonWebRtcMessage, ResultType = Json::Value]\";\n  v73 = 207; /*0x142372740*/\n  v74 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\src\\\\engine\\\\JsonRpc\\\\include\\\\JsonRpc/JsonRpcProvider.h\"; /*0x14237274f*/\n  v75 = 67; /*0x142372753*/\n  v76 = xmmword_150390D20; /*0x142372762*/\n  v77 = 0; /*0x142372766*/\n  v78 = 0; /*0x14237276d*/\n  v46 = *v66; /*0x14237277c*/\n  *v66 = 0; /*0x14237277f*/\n  *(_QWORD *)&v65[0] = 0; /*0x142372782*/\n  v64 = off_150392F58; /*0x142372791*/\n  v90 = v46; /*0x142372795*/\n  v86 = 0; /*0x14237279c*/\n  sub_142367BB0((unsigned int)v84, v45, (unsigned int)&v72, (unsigned int)&v90, 1, (__int64)&v64); /*0x1423727c2*/\n  v82 = 0; /*0x1423727c8*/\n  if ( *(_QWORD *)&v84[8] ) /*0x1423727d9*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*(_QWORD *)&v84[8] + 8LL)); /*0x1423727db*/\n    v47 = *(_QWORD *)&v84[8]; /*0x1423727df*/\n  }\n  else\n  {\n    v47 = 0; /*0x1423727e8*/\n  }\n  *(_QWORD *)&v82 = *(_QWORD *)v84; /*0x1423727f1*/\n  *((_QWORD *)&v82 + 1) = v47; /*0x1423727f8*/\n  sub_14110A7C0(v45, &v82); /*0x142372809*/\n  v48 = *(_QWORD *)v84 + 144LL; /*0x14237281d*/\n  if ( !*(_QWORD *)v84 ) /*0x142372827*/\n    v48 = 0; /*0x142372827*/\n  *(_OWORD *)v79 = __PAIR128__(*(unsigned __int64 *)&v84[8], v48); /*0x14237282b*/\n  *(_QWORD *)&v79[16] = v45; /*0x142372839*/\n  v49 = *((volatile signed __int32 **)&v86 + 1); /*0x142372840*/\n  if ( *((_QWORD *)&v86 + 1) ) /*0x14237284a*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v86 + 1) + 8LL)) ) /*0x14237284c*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v49)(v49); /*0x14237285b*/\n      if ( !_InterlockedDecrement(v49 + 3) ) /*0x142372861*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v49 + 8LL))(v49); /*0x142372871*/\n    }\n  }\n  v50 = v71; /*0x142372877*/\n  v71 = 0; /*0x14237287b*/\n  v72 = \"JsonRpc::ResultAsync<ResultType> __cdecl JsonRpc::JsonRpcProvider::_registerAsyncResponseHandler(const Message &\" /*0x14237287f*/\n        \", JsonRpc::AsyncSendResult &&) [Message = JsonRpc::JsonWebRtcMessage, ResultType = Json::Value]\";\n  v73 = 207; /*0x142372883*/\n  v74 = \"D:\\\\a\\\\_work\\\\1\\\\s\\\\src\\\\engine\\\\JsonRpc\\\\include\\\\JsonRpc/JsonRpcProvider.h\"; /*0x14237288b*/\n  v75 = 67; /*0x14237288f*/\n  v76 = xmmword_150390D30; /*0x14237289e*/\n  v77 = 0; /*0x1423728a2*/\n  v78 = 0; /*0x1423728a9*/\n  v51 = *(_QWORD *)&v79[16]; /*0x1423728b4*/\n  v52 = *(_OWORD *)v79; /*0x1423728c2*/\n  *(_OWORD *)v79 = 0; /*0x1423728c9*/\n  v64 = off_150393020; /*0x1423728db*/\n  v65[0] = v50; /*0x1423728df*/\n  *(_OWORD *)v84 = 0; /*0x1423728e3*/\n  v82 = v52; /*0x1423728ea*/\n  sub_142374C00((unsigned int)&v90, *(_DWORD *)&v79[16], (unsigned int)&v72, (unsigned int)&v82, 1, (__int64)&v64); /*0x14237291b*/\n  v86 = 0; /*0x142372921*/\n  v53 = v67; /*0x142372932*/\n  if ( *((_QWORD *)&v90 + 1) ) /*0x142372936*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&v90 + 1) + 8LL)); /*0x142372938*/\n    v54 = *((_QWORD *)&v90 + 1); /*0x14237293c*/\n  }\n  else\n  {\n    v54 = 0; /*0x142372945*/\n  }\n  *(_QWORD *)&v86 = v90; /*0x14237294e*/\n  *((_QWORD *)&v86 + 1) = v54; /*0x142372955*/\n  sub_14110A7C0(v51, &v86); /*0x142372966*/\n  v56 = *((_QWORD *)&v90 + 1); /*0x142372973*/\n  v55 = v90; /*0x142372973*/\n  v90 = 0; /*0x14237297d*/\n  v57 = v55 + 144; /*0x142372984*/\n  if ( !v55 ) /*0x14237298e*/\n    v57 = 0; /*0x14237298e*/\n  v70 = __PAIR128__(v56, v57); /*0x142372992*/\n  sub_140996AF0(&v83, &v70); /*0x1423729a5*/\n  v58 = v83; /*0x1423729ab*/\n  v83 = 0; /*0x1423729b2*/\n  v59 = *((volatile signed __int32 **)&v90 + 1); /*0x1423729b9*/\n  if ( *((_QWORD *)&v90 + 1) ) /*0x1423729c3*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v90 + 1) + 8LL)) ) /*0x1423729c5*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v59)(v59); /*0x1423729d4*/\n      if ( !_InterlockedDecrement(v59 + 3) ) /*0x1423729da*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v59 + 8LL))(v59); /*0x1423729ea*/\n    }\n  }\n  v60 = *(volatile signed __int32 **)&v84[8]; /*0x1423729f0*/\n  if ( *(_QWORD *)&v84[8] ) /*0x1423729fa*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*(_QWORD *)&v84[8] + 8LL)) ) /*0x1423729fc*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v60)(v60); /*0x142372a0b*/\n      if ( !_InterlockedDecrement(v60 + 3) ) /*0x142372a11*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v60 + 8LL))(v60); /*0x142372a21*/\n    }\n  }\n  *v53 = v58; /*0x142372a5b*/\n  v61 = *(volatile signed __int32 **)&v79[8]; /*0x142372a92*/\n  if ( *(_QWORD *)&v79[8] ) /*0x142372a9c*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*(_QWORD *)&v79[8] + 8LL)) ) /*0x142372a9e*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v61)(v61); /*0x142372aad*/\n      if ( !_InterlockedDecrement(v61 + 3) ) /*0x142372ab3*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v61 + 8LL))(v61); /*0x142372ac3*/\n    }\n  }\n  v62 = *((volatile signed __int32 **)&v71 + 1); /*0x142372ac9*/\n  if ( *((_QWORD *)&v71 + 1) ) /*0x142372ad0*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v71 + 1) + 8LL)) ) /*0x142372ad2*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v62)(v62); /*0x142372ae1*/\n      if ( !_InterlockedDecrement(v62 + 3) ) /*0x142372ae7*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v62 + 8LL))(v62); /*0x142372af7*/\n    }\n  }\n  return v53; /*0x142372b00*/\n}",
  "refs": [
    {
      "addr": "0x142373db0",
      "name": "sub_142373DB0"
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
      "addr": "0x1503928a0",
      "name": "off_1503928A0"
    },
    {
      "addr": "0x150392f10",
      "name": "off_150392F10"
    },
    {
      "addr": "0x1500caa90",
      "name": "?_Throw_Cpp_error@std@@YAXH@Z"
    },
    {
      "addr": "0x1500caa80",
      "name": "_Mtx_lock"
    },
    {
      "addr": "0x15098df64",
      "name": "aJsonrpcResulta_1",
      "string": "JsonRpc::ResultAsync<ResultType> __cdecl JsonRpc::JsonRpcProvider::_registerAsyncResponseHandler(const Message &, JsonRpc::AsyncSendResult &&) [Message = JsonRpc::JsonWebRtcMessage, ResultType = Json::Value]"
    },
    {
      "addr": "0x1508a3ccb",
      "name": "aDAWork1SSrcEng_0",
      "string": "D:\\a\\_work\\1\\s\\src\\engine\\JsonRpc\\include\\JsonRpc/JsonRpcProvider.h"
    },
    {
      "addr": "0x150390d10",
      "name": "xmmword_150390D10"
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
      "addr": "0x1408aa060",
      "name": "unknown_libname_5"
    },
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x150392f40",
      "name": "off_150392F40"
    },
    {
      "addr": "0x140a3b000",
      "name": "sub_140A3B000"
    },
    {
      "addr": "0x14110a7c0",
      "name": "sub_14110A7C0"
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
      "addr": "0x14236b7b0",
      "name": "sub_14236B7B0"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    },
    {
      "addr": "0x150390d20",
      "name": "xmmword_150390D20"
    },
    {
      "addr": "0x150392f58",
      "name": "off_150392F58"
    },
    {
      "addr": "0x142367bb0",
      "name": "sub_142367BB0"
    },
    {
      "addr": "0x150390d30",
      "name": "xmmword_150390D30"
    },
    {
      "addr": "0x150393020",
      "name": "off_150393020"
    },
    {
      "addr": "0x142374c00",
      "name": "sub_142374C00"
    },
    {
      "addr": "0x140996af0",
      "name": "sub_140996AF0"
    }
  ]
}
```
