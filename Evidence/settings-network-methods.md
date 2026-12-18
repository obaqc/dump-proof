# Network interface method navigation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Follow-up candidates from constructor-installed table; do not infer runtime registration.

```json
{
  "functions": [
    {
      "addr": "0x142B6FDE0",
      "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_142B6FDE0(__int64 a1, __int64 a2, unsigned int a3, __int64 a4, __int64 a5, char a6, __int64 a7)\n{\n  __int64 v9; // rcx\n  volatile signed __int32 *v10; // r15\n  struct _Mtx_internal_imp_t *v11; // r12\n  _QWORD *v12; // rdi\n  _QWORD *v13; // r14\n  char v14; // r13\n  int v15; // r12d\n  __int64 v16; // r15\n  __int64 j; // r14\n  __int64 **v18; // rax\n  __int64 *v19; // rcx\n  __int64 v20; // rax\n  __int64 result; // rax\n  __int64 v22; // rcx\n  __int128 *i; // r13\n  __int128 *v24; // r15\n  __int64 v25; // rcx\n  signed __int32 v26; // eax\n  signed __int32 v27; // ett\n  __int64 v28; // rcx\n  volatile signed __int32 *v29; // r12\n  __int128 v30; // [rsp+98h] [rbp-40h] BYREF\n  __int128 v31; // [rsp+A8h] [rbp-30h]\n  _BYTE v32[512]; // [rsp+B8h] [rbp-20h] BYREF\n  char v33; // [rsp+2B8h] [rbp+1E0h]\n  __int128 v34; // [rsp+2C8h] [rbp+1F0h] BYREF\n  __int64 v35; // [rsp+2E0h] [rbp+208h]\n  unsigned int v36; // [rsp+2ECh] [rbp+214h]\n  __int64 v37; // [rsp+2F0h] [rbp+218h]\n\n  v37 = -2; /*0x142b6fe02*/\n  v36 = a3; /*0x142b6fe10*/\n  v35 = a2; /*0x142b6fe17*/\n  if ( !(unsigned __int8)sub_140002410(a7) ) /*0x142b6fe2b*/\n  {\n    v9 = *(_QWORD *)(a1 + 248); /*0x142b6fe38*/\n    v33 = 0; /*0x142b6fe3f*/\n    v30 = 0; /*0x142b6fe49*/\n    v31 = 0; /*0x142b6fe4d*/\n    if ( (unsigned __int8)sub_14104A370(v9, &v30) ) /*0x142b6fe55*/\n    {\n      if ( (_QWORD)v30 ) /*0x142b6fe66*/\n      {\n        (*(void (__fastcall **)(__int64, __int64))(*(_QWORD *)(v30 + 64) + 16LL))(v30 + 64, a7); /*0x142b6fe7b*/\n      }\n      else\n      {\n        v24 = *((__int128 **)&v31 + 1); /*0x142b70078*/\n        for ( i = (__int128 *)v31; i != v24; ++i ) /*0x142b7007f*/\n        {\n          v34 = 0; /*0x142b7009d*/\n          v25 = *((_QWORD *)i + 1); /*0x142b700a4*/\n          if ( v25 ) /*0x142b700ab*/\n          {\n            v26 = *(_DWORD *)(v25 + 8); /*0x142b700ad*/\n            while ( v26 ) /*0x142b700b2*/\n            {\n              v27 = v26; /*0x142b700b7*/\n              v26 = _InterlockedCompareExchange((volatile signed __int32 *)(v25 + 8), v26 + 1, v26); /*0x142b700b7*/\n              if ( v27 == v26 ) /*0x142b700bc*/\n              {\n                v34 = *i; /*0x142b700c7*/\n                v28 = v34; /*0x142b700c3*/\n                if ( !(_QWORD)v34 ) /*0x142b700d1*/\n                  goto LABEL_43; /*0x142b700d1*/\n                goto LABEL_42; /*0x142b700d1*/\n              }\n            }\n            v28 = v34; /*0x142b700e0*/\n            if ( !(_QWORD)v34 ) /*0x142b700ea*/\n              goto LABEL_43; /*0x142b700ea*/\nLABEL_42:\n            (*(void (__fastcall **)(__int64, __int64))(*(_QWORD *)(v28 + 64) + 16LL))(v28 + 64, a7); /*0x142b700ec*/\nLABEL_43:\n            v29 = *((volatile signed __int32 **)&v34 + 1); /*0x142b70102*/\n            if ( *((_QWORD *)&v34 + 1) ) /*0x142b7010c*/\n            {\n              if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v34 + 1) + 8LL)) ) /*0x142b7010e*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v29)(v29); /*0x142b70124*/\n                if ( !_InterlockedDecrement(v29 + 3) ) /*0x142b7012a*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v29 + 8LL))(v29); /*0x142b70141*/\n              }\n            }\n          }\n        }\n      }\n    }\n    sub_1408EAB90(v33 + 1LL, &v34, v32); /*0x142b6fe98*/\n    v10 = *((volatile signed __int32 **)&v30 + 1); /*0x142b6fe9d*/\n    if ( *((_QWORD *)&v30 + 1) ) /*0x142b6fea4*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v30 + 1) + 8LL)) ) /*0x142b6fea6*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v10)(v10); /*0x142b6feb6*/\n        if ( !_InterlockedDecrement(v10 + 3) ) /*0x142b6febc*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v10 + 8LL))(v10); /*0x142b6fecd*/\n      }\n    }\n  }\n  sub_142B649C0(v35, &v30); /*0x142b6fede*/\n  v11 = (struct _Mtx_internal_imp_t *)(a1 + 112); /*0x142b6fee3*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 112)) ) /*0x142b6feea*/\n  {\n    std::_Throw_Cpp_error(5); /*0x142b70151*/\n    goto LABEL_48; /*0x142b70151*/\n  }\n  if ( *(_DWORD *)(a1 + 188) == 0x7FFFFFFF ) /*0x142b6ff01*/\n  {\nLABEL_48:\n    *(_DWORD *)(a1 + 188) = 2147483646; /*0x142b70157*/\n    std::_Throw_Cpp_error(6); /*0x142b70166*/\n    goto LABEL_49; /*0x142b70166*/\n  }\n  v12 = *(_QWORD **)(a1 + 192); /*0x142b6ff07*/\n  v13 = *(_QWORD **)(a1 + 200); /*0x142b6ff0e*/\n  v14 = 1; /*0x142b6ff15*/\n  if ( v12 != v13 ) /*0x142b6ff1b*/\n  {\n    v15 = *(_DWORD *)(v35 + 168); /*0x142b6ff24*/\n    while ( 1 ) /*0x142b6ff39*/\n    {\n      v16 = *v12; /*0x142b6ff39*/\n      if ( *(_DWORD *)(*v12 + 168LL) == v15 ) /*0x142b6ff43*/\n      {\n        if ( (unsigned __int8)sub_142B644A0(*v12, v35) ) /*0x142b6ff4f*/\n          break; /*0x142b6ff4f*/\n      }\n      if ( ++v12 == v13 ) /*0x142b6ff37*/\n      {\n        v11 = (struct _Mtx_internal_imp_t *)(a1 + 112); /*0x142b6ff6e*/\n        goto LABEL_19; /*0x142b6ff6e*/\n      }\n    }\n    v11 = (struct _Mtx_internal_imp_t *)(a1 + 112); /*0x142b6ff5b*/\n    if ( v12 != v13 ) /*0x142b6ff5f*/\n    {\n      *(_BYTE *)(v16 + 408) = 1; /*0x142b6ff61*/\n      v14 = 0; /*0x142b6ff69*/\n    }\n  }\nLABEL_19:\n  Mtx_unlock(v11); /*0x142b6ff72*/\n  for ( j = 480; j != 512; j += 8 ) /*0x142b6ffa2*/\n  {\n    v18 = *(__int64 ***)(a1 + j); /*0x142b6ffd4*/\n    if ( v18 ) /*0x142b6ffdb*/\n    {\n      v19 = *v18; /*0x142b6ffdd*/\n      v20 = **v18; /*0x142b6ffe0*/\n      if ( v14 ) /*0x142b6ffe6*/\n        (*(void (__fastcall **)(__int64 *, _QWORD, __int64, __int64))(v20 + 24))(v19, v36, a4, a5); /*0x142b6ffc0*/\n      else\n        _guard_dispatch_icall_fptr(); /*0x142b70014*/\n    }\n  }\n  result = *((_QWORD *)&v31 + 1); /*0x142b7001a*/\n  if ( *((_QWORD *)&v31 + 1) >= 0x10u ) /*0x142b70022*/\n  {\n    v22 = v30; /*0x142b70024*/\n    if ( (unsigned __int64)(*((_QWORD *)&v31 + 1) + 1LL) < 0x1000 ) /*0x142b70033*/\n      return sub_1500BAE10(v22); /*0x142b70054*/\n    if ( (unsigned __int64)(v30 - 8 - *(_QWORD *)(v30 - 8)) < 0x20 ) /*0x142b70044*/\n    {\n      v22 = *(_QWORD *)(v30 - 8); /*0x142b70051*/\n      return sub_1500BAE10(v22); /*0x142b70051*/\n    }\nLABEL_49:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142b7016c*/\n  }\n  return result; /*0x142b70059*/\n}",
      "refs": [
        {
          "addr": "0x14104a370",
          "name": "sub_14104A370"
        },
        {
          "addr": "0x1408eab90",
          "name": "sub_1408EAB90"
        },
        {
          "addr": "0x140002410",
          "name": "sub_140002410"
        },
        {
          "addr": "0x142b649c0",
          "name": "sub_142B649C0"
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
          "addr": "0x142b644a0",
          "name": "sub_142B644A0"
        },
        {
          "addr": "0x1500caaa0",
          "name": "_Mtx_unlock"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x1500bae10",
          "name": "sub_1500BAE10"
        },
        {
          "addr": "0x150cce8d0",
          "name": "_invoke_watson"
        }
      ]
    },
    {
      "addr": "0x142B70260",
      "code": "// Hidden C++ exception states: #wind=6\nchar __fastcall sub_142B70260(__int64 a1, __int64 a2, __int128 *a3, __int64 a4)\n{\n  __int64 v6; // r15\n  __int64 v7; // r12\n  int v8; // r13d\n  __int64 v9; // r12\n  __int64 v10; // rbx\n  __int64 v11; // r14\n  __int64 v12; // rdi\n  __int64 v13; // rcx\n  __int64 v14; // rcx\n  char result; // al\n  __int128 *v16; // rbx\n  int v17; // r14d\n  __int64 v18; // rax\n  __int64 v19; // rcx\n  __int64 v20; // r15\n  __int64 v21; // r12\n  __int64 v22; // rcx\n  __int128 v23; // xmm0\n  __int64 v24; // rcx\n  __int64 v25; // rcx\n  __int128 **v26; // rdx\n  __int128 *v27; // rsi\n  volatile signed __int32 *v28; // rsi\n  unsigned __int64 v29; // r8\n  __int64 v30; // rcx\n  char v31; // si\n  __int128 v32; // [rsp+50h] [rbp-30h] BYREF\n  __int128 v33; // [rsp+60h] [rbp-20h] BYREF\n  _BYTE v34[24]; // [rsp+70h] [rbp-10h] BYREF\n  __int128 v35; // [rsp+88h] [rbp+8h]\n  char v36; // [rsp+98h] [rbp+18h]\n  __int128 v37; // [rsp+A0h] [rbp+20h] BYREF\n  __int128 v38; // [rsp+B0h] [rbp+30h] BYREF\n  __int64 v39; // [rsp+C0h] [rbp+40h]\n  unsigned __int64 v40; // [rsp+C8h] [rbp+48h]\n  __int128 *v41; // [rsp+D8h] [rbp+58h] BYREF\n  __int64 v42; // [rsp+E0h] [rbp+60h]\n  __int128 *v43; // [rsp+E8h] [rbp+68h]\n  __int64 v44; // [rsp+F0h] [rbp+70h]\n\n  v44 = -2; /*0x142b7027b*/\n  v42 = a4; /*0x142b70283*/\n  v43 = a3; /*0x142b70287*/\n  v6 = *(_QWORD *)(a1 + 192); /*0x142b70291*/\n  v7 = *(_QWORD *)(a1 + 200) - v6; /*0x142b7029f*/\n  if ( v7 ) /*0x142b702a2*/\n  {\n    v8 = *(_DWORD *)(a2 + 168); /*0x142b702a8*/\n    v9 = v7 >> 3; /*0x142b702af*/\n    v10 = 0; /*0x142b702b3*/\n    while ( 1 ) /*0x142b702cc*/\n    {\n      v11 = *(_QWORD *)(v6 + 8 * v10); /*0x142b702cc*/\n      if ( *(_DWORD *)(v11 + 168) == v8 ) /*0x142b702d7*/\n      {\n        if ( (unsigned __int8)sub_142B644A0(*(_QWORD *)(v6 + 8 * v10), a2) ) /*0x142b702df*/\n          break; /*0x142b702df*/\n      }\n      if ( v9 == ++v10 ) /*0x142b702c6*/\n        goto LABEL_20; /*0x142b702c6*/\n    }\n    if ( !*(_BYTE *)(v11 + 409) && *(_QWORD *)(v11 + 280) ) /*0x142b702f6*/\n    {\n      sub_140001000(&v33, 0); /*0x142b7030d*/\n      memset(v34, 0, sizeof(v34)); /*0x142b70316*/\n      *(_QWORD *)&v35 = 15; /*0x142b70322*/\n      v38 = 0; /*0x142b7032a*/\n      v39 = 0; /*0x142b7032e*/\n      v40 = 15; /*0x142b70336*/\n      _guard_dispatch_icall_fptr(); /*0x142b7036f*/\n      v12 = v42; /*0x142b7037b*/\n      if ( v40 >= 0x10 ) /*0x142b7037f*/\n      {\n        v13 = v38; /*0x142b70381*/\n        if ( v40 + 1 >= 0x1000 ) /*0x142b70390*/\n        {\n          if ( (unsigned __int64)(v38 - 8 - *(_QWORD *)(v38 - 8)) >= 0x20 ) /*0x142b703a1*/\n            goto LABEL_55; /*0x142b703a1*/\n          v13 = *(_QWORD *)(v38 - 8); /*0x142b703ae*/\n        }\n        sub_1500BAE10(v13); /*0x142b703b1*/\n      }\n      if ( (unsigned __int64)v35 >= 0x10 ) /*0x142b703be*/\n      {\n        v14 = *(_QWORD *)v34; /*0x142b703c0*/\n        if ( (unsigned __int64)(v35 + 1) >= 0x1000 ) /*0x142b703cf*/\n        {\n          if ( (unsigned __int64)(*(_QWORD *)v34 - 8LL - *(_QWORD *)(*(_QWORD *)v34 - 8LL)) >= 0x20 ) /*0x142b703e0*/\n            goto LABEL_55; /*0x142b703e0*/\n          v14 = *(_QWORD *)(*(_QWORD *)v34 - 8LL); /*0x142b703ed*/\n        }\n        sub_1500BAE10(v14); /*0x142b703f0*/\n      }\n      sub_1400010E0(&v33); /*0x142b703f9*/\n      result = 0; /*0x142b703fe*/\n      if ( *(_BYTE *)(v12 + 40) != 1 ) /*0x142b70404*/\n        return result; /*0x142b70404*/\nLABEL_44:\n      v29 = *(_QWORD *)(v12 + 32); /*0x142b7069b*/\n      if ( v29 < 0x10 ) /*0x142b706a3*/\n        return result; /*0x142b706a3*/\n      v30 = *(_QWORD *)(v12 + 8); /*0x142b706a5*/\n      if ( v29 + 1 < 0x1000 ) /*0x142b706b4*/\n      {\n        v31 = result; /*0x142b706d9*/\n        goto LABEL_49; /*0x142b706d9*/\n      }\n      if ( (unsigned __int64)(v30 - 8 - *(_QWORD *)(v30 - 8)) < 0x20 ) /*0x142b706c5*/\n      {\n        v31 = result; /*0x142b706cb*/\n        v30 = *(_QWORD *)(v30 - 8); /*0x142b706d4*/\nLABEL_49:\n        sub_1500BAE10(v30); /*0x142b706db*/\n        return v31; /*0x142b706e0*/\n      }\nLABEL_55:\n      invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142b707ca*/\n    }\n  }\nLABEL_20:\n  (*(void (__fastcall **)(_QWORD, __int64))(***(_QWORD ***)(a1 + 480) + 16LL))(**(_QWORD **)(a1 + 480), a2); /*0x142b7040f*/\n  v16 = v43; /*0x142b7042a*/\n  v17 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)v43 + 40LL))(*(_QWORD *)v43); /*0x142b7043f*/\n  if ( *(_QWORD *)(a1 + 232) ) /*0x142b70442*/\n  {\n    if ( dword_1539D7E60 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b7046b*/\n                                     + 4LL) )\n    {\n      sub_1500BE3C0(&dword_1539D7E60); /*0x142b7070d*/\n      if ( dword_1539D7E60 == -1 ) /*0x142b70719*/\n      {\n        qword_1539D7E50 = (__int64)sub_142AC9F70; /*0x142b70726*/\n        qword_1539D7E58 = (__int64 (__fastcall *)(_QWORD, _QWORD, _QWORD, _QWORD))sub_142ACA0F0; /*0x142b70734*/\n        qword_1539D7E40 = (__int64)sub_142AC9CB0; /*0x142b70742*/\n        qword_1539D7E48 = (__int64)sub_142AC9DA0; /*0x142b70750*/\n        Init_thread_footer(&dword_1539D7E60); /*0x142b7075e*/\n      }\n    }\n    v38 = 0; /*0x142b70474*/\n    v18 = *(_QWORD *)(a1 + 240); /*0x142b70478*/\n    if ( v18 ) /*0x142b70482*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v18 + 8)); /*0x142b70484*/\n      v19 = *(_QWORD *)(a1 + 240); /*0x142b70488*/\n    }\n    else\n    {\n      v19 = 0; /*0x142b704cf*/\n    }\n    *(_QWORD *)v34 = *(_QWORD *)(a1 + 232); /*0x142b704df*/\n    *(_QWORD *)&v34[8] = v19; /*0x142b704e3*/\n    v38 = 0; /*0x142b704e7*/\n    qword_1539D7E58(&v37, 0, a2, v34); /*0x142b704f8*/\n  }\n  else\n  {\n    if ( dword_1539D7E60 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b704b0*/\n                                     + 4LL) )\n    {\n      sub_1500BE3C0(&dword_1539D7E60); /*0x142b7076f*/\n      if ( dword_1539D7E60 == -1 ) /*0x142b7077b*/\n      {\n        qword_1539D7E50 = (__int64)sub_142AC9F70; /*0x142b70788*/\n        qword_1539D7E58 = (__int64 (__fastcall *)(_QWORD, _QWORD, _QWORD, _QWORD))sub_142ACA0F0; /*0x142b70796*/\n        qword_1539D7E40 = (__int64)sub_142AC9CB0; /*0x142b707a4*/\n        qword_1539D7E48 = (__int64)sub_142AC9DA0; /*0x142b707b2*/\n        Init_thread_footer(&dword_1539D7E60); /*0x142b707c0*/\n      }\n    }\n    ((void (__fastcall *)(__int128 *, _QWORD, __int64))qword_1539D7E48)(&v37, 0, a2); /*0x142b704c6*/\n  }\n  v20 = *(_QWORD *)(a1 + 328); /*0x142b704ff*/\n  v21 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 480); /*0x142b70520*/\n  if ( !v21 ) /*0x142b70526*/\n    sub_141320A60(480); /*0x142b706fb*/\n  v36 = 0; /*0x142b7052c*/\n  v22 = v42; /*0x142b70530*/\n  if ( *(_BYTE *)(v42 + 40) == 1 ) /*0x142b70538*/\n  {\n    *(_DWORD *)v34 = *(_DWORD *)v42; /*0x142b7053c*/\n    v23 = *(_OWORD *)(v42 + 8); /*0x142b7053f*/\n    v35 = *(_OWORD *)(v42 + 24); /*0x142b70547*/\n    *(_OWORD *)&v34[8] = v23; /*0x142b7054b*/\n    *(_QWORD *)(v42 + 24) = 0; /*0x142b7054f*/\n    *(_QWORD *)(v22 + 32) = 15; /*0x142b70557*/\n    *(_BYTE *)(v22 + 8) = 0; /*0x142b7055f*/\n    v36 = 1; /*0x142b70563*/\n  }\n  v33 = v37; /*0x142b70572*/\n  v37 = 0; /*0x142b70579*/\n  v38 = 0; /*0x142b7057d*/\n  v24 = *(_QWORD *)(a1 + 312); /*0x142b70581*/\n  if ( v24 ) /*0x142b7058b*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v24 + 8)); /*0x142b7058d*/\n    v25 = *(_QWORD *)(a1 + 312); /*0x142b70591*/\n  }\n  else\n  {\n    v25 = 0; /*0x142b7059a*/\n  }\n  *(_QWORD *)&v38 = *(_QWORD *)(a1 + 304); /*0x142b705a3*/\n  *((_QWORD *)&v38 + 1) = v25; /*0x142b705a7*/\n  v39 = *(_QWORD *)(a1 + 320); /*0x142b705b2*/\n  v32 = *v16; /*0x142b705b9*/\n  *v16 = 0; /*0x142b705bd*/\n  v43 = (__int128 *)v21; /*0x142b705f2*/\n  sub_142B617C0(v21, a2, (unsigned int)&v32, v17, (__int64)&v38, v20, a1 + 532, (__int64)&v33, (__int64)v34); /*0x142b705f6*/\n  v41 = v43; /*0x142b70600*/\n  v26 = *(__int128 ***)(a1 + 200); /*0x142b70604*/\n  if ( v26 == *(__int128 ***)(a1 + 208) ) /*0x142b70612*/\n  {\n    sub_142B8D4F0(a1 + 192, v26, &v41); /*0x142b70637*/\n    v27 = v41; /*0x142b7063d*/\n    if ( v41 ) /*0x142b70644*/\n    {\n      sub_142B8CF80(v41); /*0x142b70649*/\n      sub_1500BAE10(v27); /*0x142b70656*/\n    }\n  }\n  else\n  {\n    v41 = nullptr; /*0x142b70614*/\n    *v26 = v43; /*0x142b7061c*/\n    *(_QWORD *)(a1 + 200) += 8LL; /*0x142b7061f*/\n  }\n  v28 = *((volatile signed __int32 **)&v37 + 1); /*0x142b7065b*/\n  v12 = v42; /*0x142b70662*/\n  if ( *((_QWORD *)&v37 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v37 + 1) + 8LL)) ) /*0x142b70668*/\n  {\n    (**(void (__fastcall ***)(volatile signed __int32 *))v28)(v28); /*0x142b70677*/\n    if ( !_InterlockedDecrement(v28 + 3) ) /*0x142b7067d*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v28 + 8LL))(v28); /*0x142b7068d*/\n  }\n  result = 1; /*0x142b70693*/\n  if ( *(_BYTE *)(v12 + 40) == 1 ) /*0x142b70699*/\n    goto LABEL_44; /*0x142b70699*/\n  return result; /*0x142b706e2*/\n}",
      "refs": [
        {
          "addr": "0x142b644a0",
          "name": "sub_142B644A0"
        },
        {
          "addr": "0x140001000",
          "name": "sub_140001000"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x1500bae10",
          "name": "sub_1500BAE10"
        },
        {
          "addr": "0x1400010e0",
          "name": "sub_1400010E0"
        },
        {
          "addr": "0x150cce8d0",
          "name": "_invoke_watson"
        },
        {
          "addr": "0x1500be3c0",
          "name": "sub_1500BE3C0"
        },
        {
          "addr": "0x1539d7e60",
          "name": "dword_1539D7E60"
        },
        {
          "addr": "0x1539d7e50",
          "name": "qword_1539D7E50"
        },
        {
          "addr": "0x142ac9f70",
          "name": "sub_142AC9F70"
        },
        {
          "addr": "0x1539d7e58",
          "name": "qword_1539D7E58"
        },
        {
          "addr": "0x142aca0f0",
          "name": "sub_142ACA0F0"
        },
        {
          "addr": "0x1539d7e40",
          "name": "qword_1539D7E40"
        },
        {
          "addr": "0x142ac9cb0",
          "name": "sub_142AC9CB0"
        },
        {
          "addr": "0x1539d7e48",
          "name": "qword_1539D7E48"
        },
        {
          "addr": "0x142ac9da0",
          "name": "sub_142AC9DA0"
        },
        {
          "addr": "0x1500be480",
          "name": "_Init_thread_footer"
        },
        {
          "addr": "0x153910ee8",
          "name": "TlsIndex"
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
          "addr": "0x142b617c0",
          "name": "sub_142B617C0"
        },
        {
          "addr": "0x142b8d4f0",
          "name": "sub_142B8D4F0"
        },
        {
          "addr": "0x142b8cf80",
          "name": "sub_142B8CF80"
        }
      ]
    },
    {
      "addr": "0x142B70A40",
      "code": "// Hidden C++ exception states: #wind=5\n__int64 __fastcall sub_142B70A40(_QWORD *a1, __int64 a2, _QWORD *a3)\n{\n  _QWORD *v4; // rdi\n  __int64 v5; // r15\n  __int64 v6; // r12\n  int v7; // r13d\n  __int64 v8; // r12\n  __int64 v9; // rbx\n  __int64 v10; // r14\n  __int64 v11; // rcx\n  int v12; // r14d\n  __int64 v13; // rax\n  __int64 v14; // rcx\n  __int64 v15; // r15\n  __int64 v16; // rbx\n  __int64 v17; // rcx\n  __int64 v18; // rcx\n  __int64 *v19; // rdx\n  __int64 v20; // rbx\n  volatile signed __int32 *v21; // rbx\n  __int64 v22; // rcx\n  __int64 v23; // rdx\n  signed __int32 v24; // eax\n  signed __int32 v25; // ett\n  __int64 v26; // rax\n  volatile signed __int32 *v27; // rbx\n  _QWORD *v28; // rax\n  _QWORD *v29; // rax\n  _QWORD *v30; // rax\n  _QWORD *v31; // rax\n  __int128 v33; // [rsp+50h] [rbp-30h] BYREF\n  __int128 v34; // [rsp+60h] [rbp-20h] BYREF\n  __int64 v35; // [rsp+70h] [rbp-10h]\n  __int64 v36; // [rsp+78h] [rbp-8h]\n  char v37; // [rsp+88h] [rbp+8h]\n  __int128 v38; // [rsp+90h] [rbp+10h] BYREF\n  __int64 v39; // [rsp+A8h] [rbp+28h]\n  __int128 v40; // [rsp+B0h] [rbp+30h] BYREF\n  __int128 v41; // [rsp+C0h] [rbp+40h] BYREF\n  __int64 v42; // [rsp+D0h] [rbp+50h]\n  unsigned __int64 v43; // [rsp+D8h] [rbp+58h]\n  __int64 v44; // [rsp+E0h] [rbp+60h] BYREF\n  __int64 v45; // [rsp+E8h] [rbp+68h]\n  __int64 v46; // [rsp+F0h] [rbp+70h]\n\n  v46 = -2; /*0x142b70a5b*/\n  v45 = a2; /*0x142b70a66*/\n  v4 = a1; /*0x142b70a6a*/\n  v5 = a1[24]; /*0x142b70a6d*/\n  v6 = a1[25] - v5; /*0x142b70a7b*/\n  if ( !v6 ) /*0x142b70a7e*/\n    goto LABEL_14; /*0x142b70a7e*/\n  v7 = *(_DWORD *)(v45 + 168); /*0x142b70a88*/\n  v8 = v6 >> 3; /*0x142b70a8f*/\n  v9 = 0; /*0x142b70a93*/\n  while ( 1 ) /*0x142b70aac*/\n  {\n    v10 = *(_QWORD *)(v5 + 8 * v9); /*0x142b70aac*/\n    if ( *(_DWORD *)(v10 + 168) == v7 ) /*0x142b70ab7*/\n    {\n      if ( (unsigned __int8)sub_142B644A0(*(_QWORD *)(v5 + 8 * v9), v45) ) /*0x142b70ac0*/\n        break; /*0x142b70ac0*/\n    }\n    if ( v8 == ++v9 ) /*0x142b70aa6*/\n      goto LABEL_14; /*0x142b70aa6*/\n  }\n  if ( !*(_BYTE *)(v10 + 409) && *(_QWORD *)(v10 + 280) ) /*0x142b70ad7*/\n  {\n    sub_140001000(&v38, 0); /*0x142b70aee*/\n    v34 = 0; /*0x142b70af6*/\n    v35 = 0; /*0x142b70afa*/\n    v36 = 15; /*0x142b70b02*/\n    v41 = 0; /*0x142b70b0a*/\n    v42 = 0; /*0x142b70b0e*/\n    v43 = 15; /*0x142b70b16*/\n    _guard_dispatch_icall_fptr(); /*0x142b70b50*/\n    if ( v43 >= 0x10 ) /*0x142b70b5c*/\n    {\n      v11 = v41; /*0x142b70b5e*/\n      if ( v43 + 1 >= 0x1000 ) /*0x142b70b6d*/\n      {\n        if ( (unsigned __int64)(v41 - 8 - *(_QWORD *)(v41 - 8)) >= 0x20 ) /*0x142b70b7e*/\n          invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142b7100b*/\n        v11 = *(_QWORD *)(v41 - 8); /*0x142b70b8b*/\n      }\n      sub_1500BAE10(v11); /*0x142b70b8e*/\n    }\n    sub_1400010E0(&v38); /*0x142b70bd6*/\n    LODWORD(v4) = 0; /*0x142b70bdb*/\n  }\n  else\n  {\nLABEL_14:\n    v12 = (*(__int64 (__fastcall **)(_QWORD))(*(_QWORD *)*a3 + 40LL))(*a3); /*0x142b70be2*/\n    if ( v4[29] ) /*0x142b70bf5*/\n    {\n      if ( dword_1539D7E60 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b70c1e*/\n                                       + 4LL) )\n      {\n        sub_1500BE3C0(&dword_1539D7E60); /*0x142b70f3b*/\n        if ( dword_1539D7E60 == -1 ) /*0x142b70f47*/\n        {\n          qword_1539D7E50 = (__int64)sub_142AC9F70; /*0x142b70f54*/\n          qword_1539D7E58 = (__int64 (__fastcall *)(_QWORD, _QWORD, _QWORD, _QWORD))sub_142ACA0F0; /*0x142b70f62*/\n          qword_1539D7E40 = (__int64)sub_142AC9CB0; /*0x142b70f70*/\n          qword_1539D7E48 = (__int64)sub_142AC9DA0; /*0x142b70f7e*/\n          Init_thread_footer(&dword_1539D7E60); /*0x142b70f8c*/\n        }\n      }\n      v41 = 0; /*0x142b70c27*/\n      v13 = v4[30]; /*0x142b70c2b*/\n      if ( v13 ) /*0x142b70c35*/\n      {\n        _InterlockedIncrement((volatile signed __int32 *)(v13 + 8)); /*0x142b70c37*/\n        v14 = v4[30]; /*0x142b70c3b*/\n      }\n      else\n      {\n        v14 = 0; /*0x142b70c82*/\n      }\n      *(_QWORD *)&v34 = v4[29]; /*0x142b70c92*/\n      *((_QWORD *)&v34 + 1) = v14; /*0x142b70c96*/\n      v41 = 0; /*0x142b70c9a*/\n      qword_1539D7E58(&v40, 0, v45, &v34); /*0x142b70cac*/\n    }\n    else\n    {\n      if ( dword_1539D7E60 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b70c63*/\n                                       + 4LL) )\n      {\n        sub_1500BE3C0(&dword_1539D7E60); /*0x142b70f9d*/\n        if ( dword_1539D7E60 == -1 ) /*0x142b70fa9*/\n        {\n          qword_1539D7E50 = (__int64)sub_142AC9F70; /*0x142b70fb6*/\n          qword_1539D7E58 = (__int64 (__fastcall *)(_QWORD, _QWORD, _QWORD, _QWORD))sub_142ACA0F0; /*0x142b70fc4*/\n          qword_1539D7E40 = (__int64)sub_142AC9CB0; /*0x142b70fd2*/\n          qword_1539D7E48 = (__int64)sub_142AC9DA0; /*0x142b70fe0*/\n          Init_thread_footer(&dword_1539D7E60); /*0x142b70fee*/\n        }\n      }\n      ((void (__fastcall *)(__int128 *, _QWORD, __int64))qword_1539D7E48)(&v40, 0, v45); /*0x142b70c7a*/\n    }\n    v15 = v4[41]; /*0x142b70cb3*/\n    v16 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x142b70cd4*/\n            off_1538E3BF8[0],\n            480);\n    if ( !v16 ) /*0x142b70cda*/\n      sub_141320A60(480); /*0x142b70f29*/\n    v37 = 0; /*0x142b70ce7*/\n    v38 = v40; /*0x142b70cef*/\n    v40 = 0; /*0x142b70cf6*/\n    v41 = 0; /*0x142b70cfa*/\n    v17 = v4[39]; /*0x142b70cfe*/\n    if ( v17 ) /*0x142b70d08*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v17 + 8)); /*0x142b70d0a*/\n      v18 = v4[39]; /*0x142b70d0e*/\n    }\n    else\n    {\n      v18 = 0; /*0x142b70d17*/\n    }\n    *(_QWORD *)&v41 = v4[38]; /*0x142b70d20*/\n    *((_QWORD *)&v41 + 1) = v18; /*0x142b70d24*/\n    v42 = v4[40]; /*0x142b70d2f*/\n    v33 = *(_OWORD *)a3; /*0x142b70d36*/\n    *(_OWORD *)a3 = 0; /*0x142b70d3a*/\n    v39 = v16; /*0x142b70d70*/\n    sub_142B617C0( /*0x142b70d74*/\n      v16,\n      v45,\n      (unsigned int)&v33,\n      v12,\n      (__int64)&v41,\n      v15,\n      (__int64)v4 + 532,\n      (__int64)&v38,\n      (__int64)&v34);\n    v44 = v39; /*0x142b70d7e*/\n    v19 = (__int64 *)v4[25]; /*0x142b70d82*/\n    if ( v19 == (__int64 *)v4[26] ) /*0x142b70d90*/\n    {\n      sub_142B8D4F0(v4 + 24, v19, &v44); /*0x142b70db2*/\n      v20 = v44; /*0x142b70db8*/\n      if ( v44 ) /*0x142b70dbf*/\n      {\n        sub_142B8CF80(v44); /*0x142b70dc4*/\n        sub_1500BAE10(v20); /*0x142b70dd1*/\n      }\n    }\n    else\n    {\n      v44 = 0; /*0x142b70d92*/\n      *v19 = v39; /*0x142b70d9a*/\n      v4[25] += 8LL; /*0x142b70d9d*/\n    }\n    v21 = *((volatile signed __int32 **)&v40 + 1); /*0x142b70dd6*/\n    if ( *((_QWORD *)&v40 + 1) ) /*0x142b70ddd*/\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v40 + 1) + 8LL)) ) /*0x142b70ddf*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v21)(v21); /*0x142b70dee*/\n        if ( !_InterlockedDecrement(v21 + 3) ) /*0x142b70df4*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v21 + 8LL))(v21); /*0x142b70e04*/\n      }\n    }\n    v22 = *(_QWORD *)(v4[25] - 8LL); /*0x142b70e11*/\n    v23 = *(_QWORD *)(v22 + 240); /*0x142b70e15*/\n    if ( v23 ) /*0x142b70e1f*/\n    {\n      v24 = *(_DWORD *)(v23 + 8); /*0x142b70e21*/\n      while ( v24 ) /*0x142b70e32*/\n      {\n        v25 = v24; /*0x142b70e38*/\n        v24 = _InterlockedCompareExchange((volatile signed __int32 *)(v23 + 8), v24 + 1, v24); /*0x142b70e38*/\n        if ( v25 == v24 ) /*0x142b70e3e*/\n        {\n          v26 = *(_QWORD *)(v22 + 232); /*0x142b70e40*/\n          v27 = *(volatile signed __int32 **)(v22 + 240); /*0x142b70e47*/\n          if ( v26 ) /*0x142b70e51*/\n            *(_QWORD *)(v26 + 112) = 10485760; /*0x142b70e53*/\n          if ( v27 ) /*0x142b70e5e*/\n          {\n            if ( !_InterlockedDecrement(v27 + 2) ) /*0x142b70e60*/\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v27)(v27); /*0x142b70e6f*/\n              if ( !_InterlockedDecrement(v27 + 3) ) /*0x142b70e75*/\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v27 + 8LL))(v27); /*0x142b70e85*/\n            }\n          }\n          break; /*0x142b70e85*/\n        }\n      }\n    }\n    v28 = (_QWORD *)v4[60]; /*0x142b70e8b*/\n    if ( v28 ) /*0x142b70e95*/\n      (*(void (__fastcall **)(_QWORD, __int64))(*(_QWORD *)*v28 + 16LL))(*v28, v45); /*0x142b70ea5*/\n    v29 = (_QWORD *)v4[61]; /*0x142b70eab*/\n    if ( v29 ) /*0x142b70eb5*/\n      (*(void (__fastcall **)(_QWORD, __int64))(*(_QWORD *)*v29 + 16LL))(*v29, v45); /*0x142b70ec5*/\n    v30 = (_QWORD *)v4[62]; /*0x142b70ecb*/\n    if ( v30 ) /*0x142b70ed5*/\n      (*(void (__fastcall **)(_QWORD, __int64))(*(_QWORD *)*v30 + 16LL))(*v30, v45); /*0x142b70ee5*/\n    v31 = (_QWORD *)v4[63]; /*0x142b70eeb*/\n    LOBYTE(v4) = 1; /*0x142b70ef2*/\n    if ( v31 ) /*0x142b70ef8*/\n      (*(void (__fastcall **)(_QWORD, __int64))(*(_QWORD *)*v31 + 16LL))(*v31, v45); /*0x142b70f08*/\n  }\n  return (unsigned int)v4; /*0x142b70f10*/\n}",
      "refs": [
        {
          "addr": "0x142b644a0",
          "name": "sub_142B644A0"
        },
        {
          "addr": "0x140001000",
          "name": "sub_140001000"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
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
          "addr": "0x1400010e0",
          "name": "sub_1400010E0"
        },
        {
          "addr": "0x1500be3c0",
          "name": "sub_1500BE3C0"
        },
        {
          "addr": "0x1539d7e60",
          "name": "dword_1539D7E60"
        },
        {
          "addr": "0x1539d7e50",
          "name": "qword_1539D7E50"
        },
        {
          "addr": "0x142ac9f70",
          "name": "sub_142AC9F70"
        },
        {
          "addr": "0x1539d7e58",
          "name": "qword_1539D7E58"
        },
        {
          "addr": "0x142aca0f0",
          "name": "sub_142ACA0F0"
        },
        {
          "addr": "0x1539d7e40",
          "name": "qword_1539D7E40"
        },
        {
          "addr": "0x142ac9cb0",
          "name": "sub_142AC9CB0"
        },
        {
          "addr": "0x1539d7e48",
          "name": "qword_1539D7E48"
        },
        {
          "addr": "0x142ac9da0",
          "name": "sub_142AC9DA0"
        },
        {
          "addr": "0x1500be480",
          "name": "_Init_thread_footer"
        },
        {
          "addr": "0x153910ee8",
          "name": "TlsIndex"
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
          "addr": "0x142b617c0",
          "name": "sub_142B617C0"
        },
        {
          "addr": "0x142b8d4f0",
          "name": "sub_142B8D4F0"
        },
        {
          "addr": "0x142b8cf80",
          "name": "sub_142B8CF80"
        }
      ]
    },
    {
      "addr": "0x142B6C550",
      "code": "// Hidden C++ exception states: #wind=1\nvoid __fastcall sub_142B6C550(__int64 a1)\n{\n  _DWORD *v1; // rsi\n  __int64 v3; // rdx\n  __int64 v4; // rcx\n  __int64 v5; // r8\n  __int64 v6; // rdi\n  __int64 v7; // rax\n  _BYTE *v8; // rax\n  __int128 v9; // [rsp+20h] [rbp-20h]\n\n  if ( !*(_DWORD *)(a1 + 8) )\n  {\n    v1 = *(_DWORD **)(a1 + 256); /*0x142b6c572*/\n    (*(void (__fastcall **)(_DWORD *))(*(_QWORD *)v1 + 8LL))(v1); /*0x142b6c586*/\n    v1[2] = 1; /*0x142b6c58c*/\n    v6 = *(_QWORD *)(a1 + 248); /*0x142b6c593*/\n    if ( !v6\n      || ((v7 = *(_QWORD *)(v6 + 112)) == 0\n        ? (v8 = *(_BYTE **)(v6 + 104), v9 = (unsigned __int64)v8)\n        : (_InterlockedIncrement((volatile signed __int32 *)(v7 + 8)),\n           v8 = *(_BYTE **)(v6 + 104),\n           v9 = *(_OWORD *)(v6 + 104)),\n          !v8 || !*v8) )\n    {\n      sub_1408ADBD0(v4, v3, v5); /*0x142b6c6d1*/\n    }\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v6 + 16) + 8LL))(v6 + 16); /*0x142b6c637*/\n    *(_DWORD *)(v6 + 24) = 1; /*0x142b6c63e*/\n    if ( *((_QWORD *)&v9 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v9 + 1) + 8LL)) ) /*0x142b6c659*/\n    {\n      (***((void (__fastcall ****)(_QWORD))&v9 + 1))(*((_QWORD *)&v9 + 1)); /*0x142b6c668*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v9 + 1) + 12LL)) ) /*0x142b6c66e*/\n        (*(void (__fastcall **)(_QWORD))(**((_QWORD **)&v9 + 1) + 8LL))(*((_QWORD *)&v9 + 1)); /*0x142b6c67e*/\n    }\n  }\n}",
      "refs": [
        {
          "addr": "0x1408adbd0",
          "name": "sub_1408ADBD0"
        }
      ]
    }
  ]
}
```
