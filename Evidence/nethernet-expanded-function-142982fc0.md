# NetherNet function 0x142982FC0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142982FC0",
  "code": "// Hidden C++ exception states: #wind=4\nint __fastcall sub_142982FC0(__int64 a1, int a2)\n{\n  char v2; // r15\n  _BYTE *v5; // rax\n  __int64 *v6; // r14\n  __int64 v7; // rax\n  volatile signed __int32 *v8; // rbx\n  __int64 v9; // r14\n  __int64 v10; // r14\n  int result; // eax\n  __int64 v12; // rcx\n  __int64 v13; // rcx\n  _BYTE *v14; // rax\n  __int64 *v15; // r15\n  volatile signed __int32 *v16; // r14\n  __int64 v17; // rax\n  volatile signed __int32 *v18; // rbx\n  __int64 v19; // r15\n  __int64 v20; // rcx\n  __int64 v21; // [rsp+20h] [rbp-60h] BYREF\n  int v22; // [rsp+28h] [rbp-58h]\n  __int64 (__fastcall *v23)(); // [rsp+30h] [rbp-50h]\n  __int64 (__fastcall *v24)(); // [rsp+38h] [rbp-48h]\n  __int128 v25; // [rsp+40h] [rbp-40h] BYREF\n  __int128 v26; // [rsp+50h] [rbp-30h]\n  __int128 v27; // [rsp+60h] [rbp-20h] BYREF\n  __int64 v28; // [rsp+70h] [rbp-10h] BYREF\n  int v29; // [rsp+78h] [rbp-8h]\n  __int128 v30; // [rsp+80h] [rbp+0h]\n  BOOL fPending[3]; // [rsp+90h] [rbp+10h] BYREF\n  char v32; // [rsp+9Eh] [rbp+1Eh] BYREF\n  char v33; // [rsp+9Fh] [rbp+1Fh] BYREF\n  __int64 v34; // [rsp+A0h] [rbp+20h]\n\n  v34 = -2; /*0x142982fd7*/\n  v5 = *(_BYTE **)(a1 + 24); /*0x142982fe4*/\n  if ( v5 ) /*0x142982feb*/\n  {\n    if ( *v5 ) /*0x142982fed*/\n      goto LABEL_4; /*0x142982ff0*/\n    goto LABEL_3; /*0x142982ff0*/\n  }\n  *(_DWORD *)qword_1539D6490 = -559038242; /*0x142983039*/\n  if ( !**(_BYTE **)(a1 + 24) ) /*0x142983046*/\nLABEL_3:\n    *(_DWORD *)qword_1539D6498 = -559038242; /*0x142982ff2*/\nLABEL_4:\n  v6 = (__int64 *)(*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 40) + 8LL))(*(_QWORD *)(a1 + 40)); /*0x142982fff*/\n  Lock_shared_ptr_spin_lock(); /*0x142983013*/\n  v25 = 0; /*0x14298301b*/\n  v7 = v6[1]; /*0x14298301f*/\n  if ( v7 ) /*0x142983026*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v7 + 8)); /*0x142983028*/\n    v8 = (volatile signed __int32 *)v6[1]; /*0x14298302c*/\n  }\n  else\n  {\n    v8 = nullptr; /*0x14298304a*/\n  }\n  v9 = *v6; /*0x14298304c*/\n  *(_QWORD *)&v25 = v9; /*0x14298304f*/\n  *((_QWORD *)&v25 + 1) = v8; /*0x142983053*/\n  Unlock_shared_ptr_spin_lock(); /*0x142983057*/\n  if ( v9 ) /*0x14298305f*/\n  {\n    v2 = sub_1400765A0(v9); /*0x14298306a*/\n    if ( !v8 ) /*0x142983070*/\n      goto LABEL_16; /*0x142983070*/\n  }\n  else if ( !v8 ) /*0x142983077*/\n  {\n    goto LABEL_16; /*0x142983077*/\n  }\n  if ( !_InterlockedDecrement(v8 + 2) ) /*0x142983079*/\n  {\n    (**(void (__fastcall ***)(volatile signed __int32 *))v8)(v8); /*0x142983088*/\n    if ( !_InterlockedDecrement(v8 + 3) ) /*0x14298308e*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v8 + 8LL))(v8); /*0x14298309e*/\n  }\nLABEL_16:\n  if ( v9 != 0 && (v2 & 1) != 0 ) /*0x1429830b0*/\n  {\n    v10 = *(_QWORD *)(*(_QWORD *)(a1 + 96) + 128LL); /*0x1429830be*/\n    result = InitOnceBeginInitialize((LPINIT_ONCE)(a1 + 264), 0, fPending, nullptr); /*0x1429830d8*/\n    if ( !result ) /*0x1429830df*/\n      abort(); /*0x1429832d9*/\n    if ( fPending[0] ) /*0x1429830e9*/\n    {\n      v28 = a1 + 264; /*0x1429830f3*/\n      v29 = 4; /*0x1429830f7*/\n      *(_QWORD *)&v26 = *(_QWORD *)(a1 + 80); /*0x142983102*/\n      v25 = *(_OWORD *)(a1 + 64); /*0x142983109*/\n      LODWORD(v27) = a2; /*0x14298310d*/\n      v21 = v10; /*0x142983110*/\n      v12 = *(_QWORD *)(a1 + 256); /*0x142983114*/\n      if ( !v12 ) /*0x14298311e*/\n      {\n        std::_Xbad_function_call(); /*0x1429832e0*/\n        __debugbreak(); /*0x1429832e6*/\n        JUMPOUT(0x1429832E7LL); /*0x1429832e7*/\n      }\n      (*(void (__fastcall **)(__int64, __int128 *, __int64 *, __int128 *))(*(_QWORD *)v12 + 16LL))( /*0x142983137*/\n        v12,\n        &v25,\n        &v21,\n        &v27);\n      result = InitOnceComplete((LPINIT_ONCE)(a1 + 264), 0, nullptr); /*0x142983146*/\n      if ( !result ) /*0x14298314d*/\n        sub_1500C4F50(v13); /*0x142983153*/\n    }\n    return result; /*0x14298314d*/\n  }\n  v14 = *(_BYTE **)(a1 + 24); /*0x142983158*/\n  if ( !v14 ) /*0x14298315f*/\n  {\n    *(_DWORD *)qword_1539D6490 = -559038242; /*0x1429831bd*/\n    if ( **(_BYTE **)(a1 + 24) ) /*0x1429831c7*/\n      goto LABEL_25; /*0x1429831ca*/\n    goto LABEL_24; /*0x1429831ca*/\n  }\n  if ( !*v14 ) /*0x142983161*/\nLABEL_24:\n    *(_DWORD *)qword_1539D6498 = -559038242; /*0x142983166*/\nLABEL_25:\n  v15 = (__int64 *)(*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 40) + 8LL))(*(_QWORD *)(a1 + 40)); /*0x142983173*/\n  v16 = *(volatile signed __int32 **)(a1 + 1672); /*0x142983187*/\n  if ( v16 ) /*0x142983191*/\n    _InterlockedIncrement(v16); /*0x142983193*/\n  Lock_shared_ptr_spin_lock(); /*0x142983197*/\n  v27 = 0; /*0x14298319f*/\n  v17 = v15[1]; /*0x1429831a3*/\n  if ( v17 ) /*0x1429831aa*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v17 + 8)); /*0x1429831ac*/\n    v18 = (volatile signed __int32 *)v15[1]; /*0x1429831b0*/\n  }\n  else\n  {\n    v18 = nullptr; /*0x1429831ce*/\n  }\n  v19 = *v15; /*0x1429831d0*/\n  *(_QWORD *)&v27 = v19; /*0x1429831d3*/\n  *((_QWORD *)&v27 + 1) = v18; /*0x1429831d7*/\n  result = Unlock_shared_ptr_spin_lock(); /*0x1429831db*/\n  if ( v19 ) /*0x1429831e3*/\n  {\n    v21 = a1; /*0x1429831e9*/\n    v22 = a2; /*0x1429831ed*/\n    v24 = sub_1429AB0C0; /*0x1429831f7*/\n    v23 = sub_1429A61F0; /*0x142983202*/\n    *(_QWORD *)fPending = v16; /*0x142983206*/\n    sub_1429A1AA0(&v28, fPending, &v21); /*0x142983216*/\n    ((void (__fastcall *)(_QWORD, __int64 *, __int128 *))v30)(0, &v28, &v25); /*0x14298322d*/\n    v26 = v30; /*0x142983237*/\n    *(_QWORD *)&v30 = nullsub_1; /*0x142983242*/\n    *((_QWORD *)&v30 + 1) = 0; /*0x142983246*/\n    (*(void (__fastcall **)(__int64, __int128 *, char *, char *, __int64, int, __int64 (__fastcall *)(), __int64 (__fastcall *)()))(*(_QWORD *)v19 + 8LL))( /*0x142983263*/\n      v19,\n      &v25,\n      &v32,\n      &v33,\n      v21,\n      v22,\n      v23,\n      v24);\n    LOBYTE(v20) = 1; /*0x142983272*/\n    result = ((__int64 (__fastcall *)(__int64, __int64 *, __int64 *))v30)(v20, &v28, &v28); /*0x142983277*/\n    v16 = nullptr; /*0x14298327d*/\n  }\n  if ( v18 ) /*0x142983283*/\n  {\n    if ( !_InterlockedDecrement(v18 + 2) ) /*0x142983285*/\n    {\n      result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v18)(v18); /*0x142983294*/\n      if ( !_InterlockedDecrement(v18 + 3) ) /*0x14298329a*/\n        result = (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v18 + 8LL))(v18); /*0x1429832aa*/\n    }\n  }\n  if ( v16 && !_InterlockedDecrement(v16) ) /*0x1429832b5*/\n    return sub_1500BAE10(v16); /*0x1429832c3*/\n  return result; /*0x1429832c9*/\n}",
  "refs": [
    {
      "addr": "0x1539d6490",
      "name": "qword_1539D6490"
    },
    {
      "addr": "0x1539d6498",
      "name": "qword_1539D6498"
    },
    {
      "addr": "0x1500cad30",
      "name": "_Lock_shared_ptr_spin_lock"
    },
    {
      "addr": "0x1500cad40",
      "name": "_Unlock_shared_ptr_spin_lock"
    },
    {
      "addr": "0x1400765a0",
      "name": "sub_1400765A0"
    },
    {
      "addr": "0x1500c4f40",
      "name": "InitOnceBeginInitialize"
    },
    {
      "addr": "0x150cce908",
      "name": "abort"
    },
    {
      "addr": "0x1500caa70",
      "name": "?_Xbad_function_call@std@@YAXXZ"
    },
    {
      "addr": "0x1500c4f48",
      "name": "InitOnceComplete"
    },
    {
      "addr": "0x1500c4f50",
      "name": "sub_1500C4F50"
    },
    {
      "addr": "0x1429ab0c0",
      "name": "sub_1429AB0C0"
    },
    {
      "addr": "0x1429a61f0",
      "name": "sub_1429A61F0"
    },
    {
      "addr": "0x1429a1aa0",
      "name": "sub_1429A1AA0"
    },
    {
      "addr": "0x140001290",
      "name": "nullsub_1"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    }
  ]
}
```
