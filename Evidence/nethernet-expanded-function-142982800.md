# NetherNet function 0x142982800

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142982800",
  "code": "// Hidden C++ exception states: #wind=5\nint __fastcall sub_142982800(__int64 a1, int a2)\n{\n  __int64 v4; // r12\n  double *v5; // rdi\n  _QWORD *v6; // r14\n  __int64 v7; // rax\n  _QWORD *v8; // r15\n  __int64 v9; // rcx\n  int result; // eax\n  _QWORD *v11; // rcx\n  __int64 v12; // rcx\n  double v13; // xmm6_8\n  char v14; // bl\n  __int64 v15; // r14\n  __int64 v16; // rcx\n  _QWORD v17[2]; // [rsp+30h] [rbp-50h] BYREF\n  _QWORD v18[2]; // [rsp+40h] [rbp-40h] BYREF\n  BOOL fPending[4]; // [rsp+50h] [rbp-30h] BYREF\n  __int64 v20; // [rsp+60h] [rbp-20h]\n  __int128 v21; // [rsp+70h] [rbp-10h] BYREF\n  double v22; // [rsp+80h] [rbp+0h]\n  char v23; // [rsp+88h] [rbp+8h]\n  _QWORD *v24; // [rsp+90h] [rbp+10h]\n  __int64 v25; // [rsp+98h] [rbp+18h]\n  __int64 v26; // [rsp+A0h] [rbp+20h]\n  _QWORD v27[3]; // [rsp+B8h] [rbp+38h] BYREF\n  unsigned __int64 v28; // [rsp+D0h] [rbp+50h]\n  _QWORD *v29; // [rsp+D8h] [rbp+58h] BYREF\n  int v30; // [rsp+E0h] [rbp+60h]\n  __int64 v31; // [rsp+E8h] [rbp+68h]\n  unsigned __int64 v32; // [rsp+F0h] [rbp+70h]\n  __int64 v33; // [rsp+F8h] [rbp+78h]\n\n  v33 = -2; /*0x142982821*/\n  *(_DWORD *)(a1 + 112) = a2; /*0x14298282e*/\n  v4 = *(_QWORD *)(*(_QWORD *)(a1 + 96) + 128LL); /*0x142982835*/\n  v5 = (double *)(a1 + 64); /*0x14298283c*/\n  v6 = &v29; /*0x142982840*/\n  sub_14296A6A0(a1 + 64, &v29); /*0x14298284a*/\n  v7 = *(_QWORD *)(*(_QWORD *)(a1 + 120) + 160LL); /*0x142982853*/\n  v20 = *(_QWORD *)(v7 + 104); /*0x14298285e*/\n  *(_OWORD *)fPending = *(_OWORD *)(v7 + 88); /*0x142982867*/\n  v8 = v27; /*0x142982870*/\n  sub_14296A6A0((__int64)fPending, v27); /*0x142982877*/\n  if ( v28 >= 0x10 ) /*0x142982886*/\n    v8 = (_QWORD *)v27[0]; /*0x142982888*/\n  *(_QWORD *)&v21 = v8; /*0x14298288c*/\n  *((_QWORD *)&v21 + 1) = v27[2]; /*0x142982890*/\n  LODWORD(v22) = a2; /*0x142982894*/\n  if ( v32 >= 0x10 ) /*0x1429828a0*/\n    v6 = v29; /*0x1429828a2*/\n  v24 = v6; /*0x1429828a6*/\n  v25 = v31; /*0x1429828aa*/\n  v26 = v4; /*0x1429828ae*/\n  v17[0] = 19741; /*0x1429828b2*/\n  v17[1] = &v21; /*0x1429828be*/\n  v18[0] = \"[{}] Ice Connection State Change: [State: {}] [RemoteID: {}] [ConnectionId: {}]\";\n  v18[1] = 79; /*0x1429828cd*/\n  (*(void (__fastcall **)(__int64, __int64, _QWORD *, _QWORD *))(*(_QWORD *)a1 + 64LL))(a1, 4, v18, v17); /*0x1429828ec*/\n  if ( v28 >= 0x10 ) /*0x1429828fb*/\n  {\n    v9 = v27[0]; /*0x1429828fd*/\n    if ( v28 + 1 >= 0x1000 ) /*0x14298290c*/\n    {\n      if ( (unsigned __int64)(v27[0] - 8LL - *(_QWORD *)(v27[0] - 8LL)) >= 0x20 ) /*0x14298291d*/\n        goto LABEL_33; /*0x14298291d*/\n      v9 = *(_QWORD *)(v27[0] - 8LL); /*0x14298292a*/\n    }\n    sub_1500BAE10(v9); /*0x14298292d*/\n  }\n  result = v32; /*0x142982932*/\n  if ( v32 < 0x10 ) /*0x14298293a*/\n    goto LABEL_15; /*0x14298293a*/\n  v11 = v29; /*0x14298293c*/\n  if ( v32 + 1 >= 0x1000 ) /*0x14298294b*/\n  {\n    if ( (unsigned __int64)v29 - *(v29 - 1) - 8 < 0x20 ) /*0x14298295c*/\n    {\n      v11 = (_QWORD *)*(v29 - 1); /*0x142982969*/\n      goto LABEL_14; /*0x142982969*/\n    }\nLABEL_33:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142982b05*/\n  }\nLABEL_14:\n  result = sub_1500BAE10(v11); /*0x14298296c*/\nLABEL_15:\n  switch ( a2 ) /*0x142982974*/\n  {\n    case 1: /*0x142982974*/\n      return sub_142982C80(a1); /*0x142982a3a*/\n    case 2: /*0x142982974*/\n      sub_142982C80(a1); /*0x14298299d*/\n      v12 = *(_QWORD *)(a1 + 104); /*0x1429829a2*/\n      if ( v12 ) /*0x1429829a9*/\n      {\n        (*(void (__fastcall **)(__int64, _QWORD **))(*(_QWORD *)v12 + 416LL))(v12, &v29); /*0x1429829bd*/\n        if ( v29 ) /*0x1429829ca*/\n        {\n          (*(void (__fastcall **)(_QWORD *, __int128 *))(*v29 + 32LL))(v29, &v21); /*0x1429829db*/\n          v13 = v22; /*0x1429829e2*/\n          v14 = v23; /*0x1429829e7*/\n          sub_14007B590(&v21); /*0x1429829ef*/\n          if ( v14 == 1 ) /*0x1429829f7*/\n          {\n            if ( v13 <= 1.0 ) /*0x142982a05*/\n              sub_142982FC0(a1, 34); /*0x142982a47*/\n            else\n              *(_QWORD *)(a1 + 320) = (unsigned int)(int)v13 - 1LL; /*0x142982a29*/\n          }\n          if ( v29 ) /*0x142982a54*/\n            (*(void (__fastcall **)(_QWORD *))(*v29 + 8LL))(v29); /*0x142982a5d*/\n        }\n      }\n      *(_BYTE *)(a1 + 58) = 1; /*0x142982a64*/\n      v15 = *(_QWORD *)(*(_QWORD *)(a1 + 96) + 128LL); /*0x142982a6c*/\n      result = InitOnceBeginInitialize((LPINIT_ONCE)(a1 + 192), 0, fPending, nullptr); /*0x142982a86*/\n      if ( !result ) /*0x142982a8d*/\n        abort(); /*0x142982b1e*/\n      if ( fPending[0] ) /*0x142982a97*/\n      {\n        v29 = (_QWORD *)(a1 + 192); /*0x142982a99*/\n        v30 = 4; /*0x142982a9d*/\n        v22 = v5[2]; /*0x142982aa8*/\n        v21 = *(_OWORD *)v5; /*0x142982ab0*/\n        v27[0] = v15; /*0x142982ab5*/\n        v16 = *(_QWORD *)(a1 + 184); /*0x142982ab9*/\n        if ( v16 ) /*0x142982ac3*/\n        {\n          (*(void (__fastcall **)(__int64, __int128 *, _QWORD *))(*(_QWORD *)v16 + 16LL))(v16, &v21, v27); /*0x142982ad4*/\n          result = InitOnceComplete((LPINIT_ONCE)(a1 + 192), 0, nullptr); /*0x142982ae3*/\n          if ( result ) /*0x142982aea*/\n            return result; /*0x142982aea*/\n        }\n        else\n        {\n          std::_Xbad_function_call(); /*0x142982b25*/\n        }\n        sub_1500C4F50(); /*0x142982b2b*/\n      }\n      break;\n    case 4: /*0x142982974*/\n      return sub_142982FC0(a1, 5); /*0x142982990*/\n  }\n  return result; /*0x142982af3*/\n}",
  "refs": [
    {
      "addr": "0x14296a6a0",
      "name": "sub_14296A6A0"
    },
    {
      "addr": "0x150922714",
      "name": "aIceConnectionS",
      "string": "[{}] Ice Connection State Change: [State: {}] [RemoteID: {}] [ConnectionId: {}]"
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
      "addr": "0x142982c80",
      "name": "sub_142982C80"
    },
    {
      "addr": "0x14007b590",
      "name": "sub_14007B590"
    },
    {
      "addr": "0x142982fc0",
      "name": "sub_142982FC0"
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
      "addr": "0x1500c4f48",
      "name": "InitOnceComplete"
    },
    {
      "addr": "0x1500caa70",
      "name": "?_Xbad_function_call@std@@YAXXZ"
    },
    {
      "addr": "0x1500c4f50",
      "name": "sub_1500C4F50"
    }
  ]
}
```
