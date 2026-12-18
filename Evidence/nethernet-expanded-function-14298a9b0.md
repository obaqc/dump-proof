# NetherNet function 0x14298A9B0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; verify significant claims in assembly.

```json
{
  "addr": "0x14298A9B0",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_14298A9B0(__int64 a1, __int64 a2)\n{\n  _BYTE *v3; // rax\n  __int64 *v4; // rbx\n  volatile signed __int32 *v5; // rdi\n  __int64 v6; // rax\n  volatile signed __int32 *v7; // rsi\n  __int64 v8; // rbx\n  _QWORD *v9; // rax\n  _QWORD *v10; // r14\n  __int64 v11; // rcx\n  _BYTE v13[16]; // [rsp+28h] [rbp-58h] BYREF\n  __int128 v14; // [rsp+38h] [rbp-48h]\n  _QWORD v15[4]; // [rsp+48h] [rbp-38h] BYREF\n  __int64 v16; // [rsp+68h] [rbp-18h]\n  _BYTE v17[24]; // [rsp+70h] [rbp-10h] BYREF\n  volatile signed __int32 *v18; // [rsp+88h] [rbp+8h] BYREF\n  __int128 v19; // [rsp+90h] [rbp+10h]\n  _BYTE v20[16]; // [rsp+A0h] [rbp+20h] BYREF\n  __int128 v21; // [rsp+B0h] [rbp+30h]\n  __int64 v22; // [rsp+C0h] [rbp+40h]\n  volatile signed __int32 *v23; // [rsp+C8h] [rbp+48h]\n  char v24; // [rsp+D6h] [rbp+56h] BYREF\n  char v25; // [rsp+D7h] [rbp+57h] BYREF\n  __int64 v26; // [rsp+D8h] [rbp+58h]\n\n  v26 = -2; /*0x14298a9c5*/\n  v22 = a2; /*0x14298a9cd*/\n  v3 = *(_BYTE **)(a1 + 24); /*0x14298a9d4*/\n  if ( v3 ) /*0x14298a9db*/\n  {\n    if ( *v3 ) /*0x14298a9dd*/\n      goto LABEL_4; /*0x14298a9e0*/\n    goto LABEL_3; /*0x14298a9e0*/\n  }\n  *(_DWORD *)qword_1539D6490 = -559038242; /*0x14298aa4d*/\n  if ( !**(_BYTE **)(a1 + 24) ) /*0x14298aa5a*/\nLABEL_3:\n    *(_DWORD *)qword_1539D6498 = -559038242; /*0x14298a9e2*/\nLABEL_4:\n  v4 = (__int64 *)(*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 40) + 16LL))(*(_QWORD *)(a1 + 40)); /*0x14298a9ef*/\n  v16 = a1; /*0x14298aa04*/\n  sub_14007B630(v17, v22); /*0x14298aa13*/\n  v5 = *(volatile signed __int32 **)(a1 + 240); /*0x14298aa18*/\n  if ( v5 ) /*0x14298aa22*/\n    _InterlockedIncrement(v5); /*0x14298aa24*/\n  Lock_shared_ptr_spin_lock(); /*0x14298aa27*/\n  v19 = 0; /*0x14298aa2f*/\n  v6 = v4[1]; /*0x14298aa33*/\n  if ( v6 ) /*0x14298aa3a*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v6 + 8)); /*0x14298aa3c*/\n    v7 = (volatile signed __int32 *)v4[1]; /*0x14298aa40*/\n  }\n  else\n  {\n    v7 = nullptr; /*0x14298aa5e*/\n  }\n  v8 = *v4; /*0x14298aa60*/\n  *(_QWORD *)&v19 = v8; /*0x14298aa63*/\n  *((_QWORD *)&v19 + 1) = v7; /*0x14298aa67*/\n  Unlock_shared_ptr_spin_lock(); /*0x14298aa6b*/\n  if ( v8 ) /*0x14298aa73*/\n  {\n    v23 = v5; /*0x14298aa8e*/\n    v9 = (_QWORD *)_guard_dispatch_icall_fptr(); /*0x14298aa97*/\n    if ( !v9 ) /*0x14298aa9e*/\n    {\n      v23 = v5; /*0x14298abc4*/\n      sub_141320A60(32); /*0x14298abd0*/\n      v9 = nullptr; /*0x14298abd5*/\n    }\n    v10 = v9; /*0x14298aaa4*/\n    *v9 = v16; /*0x14298aaab*/\n    sub_14007B630(v9 + 1, v17); /*0x14298aab9*/\n    v15[0] = v10; /*0x14298aabe*/\n    v15[2] = sub_14026A020; /*0x14298aac9*/\n    v15[3] = sub_1429ADAA0; /*0x14298aad4*/\n    v18 = v5; /*0x14298aad8*/\n    v23 = nullptr; /*0x14298aadc*/\n    sub_1429A1AA0(v20, &v18, v15); /*0x14298aaf0*/\n    ((void (__fastcall *)(_QWORD, _BYTE *, _BYTE *))v21)(0, v20, v13); /*0x14298ab07*/\n    v14 = v21; /*0x14298ab11*/\n    *(_QWORD *)&v21 = nullsub_1; /*0x14298ab1c*/\n    *((_QWORD *)&v21 + 1) = 0; /*0x14298ab20*/\n    (*(void (__fastcall **)(__int64, _BYTE *, char *, char *))(*(_QWORD *)v8 + 8LL))(v8, v13, &v24, &v25); /*0x14298ab3d*/\n    LOBYTE(v11) = 1; /*0x14298ab4c*/\n    ((void (__fastcall *)(__int64, _BYTE *, _BYTE *))v21)(v11, v20, v20); /*0x14298ab51*/\n    v5 = nullptr; /*0x14298ab57*/\n  }\n  if ( v7 ) /*0x14298ab60*/\n  {\n    if ( !_InterlockedDecrement(v7 + 2) ) /*0x14298ab62*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v7)(v7); /*0x14298ab71*/\n      if ( !_InterlockedDecrement(v7 + 3) ) /*0x14298ab77*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v7 + 8LL))(v7); /*0x14298ab87*/\n    }\n  }\n  if ( v5 && !_InterlockedDecrement(v5) ) /*0x14298ab92*/\n    sub_1500BAE10(v5); /*0x14298ab9f*/\n  sub_14007B7D0(v17); /*0x14298aba7*/\n  return sub_14007B7D0(v22); /*0x14298abb6*/\n}",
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
      "addr": "0x14007b630",
      "name": "sub_14007B630"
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
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x14026a020",
      "name": "sub_14026A020"
    },
    {
      "addr": "0x1429adaa0",
      "name": "sub_1429ADAA0"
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
    },
    {
      "addr": "0x14007b7d0",
      "name": "sub_14007B7D0"
    }
  ]
}
```
