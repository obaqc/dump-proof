# NetherNet function 0x14298D550

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14298D550",
  "code": "// Hidden C++ exception states: #wind=2\nvoid __fastcall sub_14298D550(__int64 a1, int a2)\n{\n  __int64 v3; // rax\n  __int64 v4; // rdx\n  char *v5; // rax\n  char *v6; // rcx\n  __int64 v7; // rcx\n  signed __int32 v8; // eax\n  signed __int32 v9; // ett\n  __int64 v10; // rdx\n  volatile signed __int32 *v11; // rsi\n  _BYTE v12[56]; // [rsp+30h] [rbp-50h] BYREF\n  _BYTE v13[24]; // [rsp+68h] [rbp-18h] BYREF\n  __int128 v14; // [rsp+80h] [rbp+0h] BYREF\n  __int64 v15; // [rsp+90h] [rbp+10h]\n  _OWORD v16[2]; // [rsp+A0h] [rbp+20h] BYREF\n  char *v17; // [rsp+C0h] [rbp+40h]\n  __int64 v18; // [rsp+C8h] [rbp+48h]\n  __int64 v19; // [rsp+D0h] [rbp+50h]\n  unsigned __int64 v20; // [rsp+D8h] [rbp+58h]\n  char v21; // [rsp+E2h] [rbp+62h]\n  __int64 v22; // [rsp+E4h] [rbp+64h]\n  char v23; // [rsp+F0h] [rbp+70h]\n  __int64 v24; // [rsp+F8h] [rbp+78h]\n\n  v24 = -2; /*0x14298d562*/\n  if ( a2 == 4 ) /*0x14298d570*/\n  {\n    v5 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14298d5dc*/\n                   off_1538E3BF8[0],\n                   32);\n    if ( !v5 ) /*0x14298d5e5*/\n    {\n      sub_141320A60(32); /*0x14298d76a*/\n      v5 = nullptr; /*0x14298d76f*/\n    }\n    strcpy(v5, \"Could not establish connection!\"); /*0x14298d5fd*/\n    v16[1] = xmmword_1503B40D0; /*0x14298d60b*/\n    v16[0] = *(_OWORD *)byte_1503B40C0; /*0x14298d616*/\n    v17 = v5; /*0x14298d61a*/\n    v18 = 0; /*0x14298d61e*/\n    v19 = 31; /*0x14298d626*/\n    v20 = 31; /*0x14298d62e*/\n    v21 = 0; /*0x14298d636*/\n    v22 = 0; /*0x14298d63a*/\n    v23 = 1; /*0x14298d642*/\n    sub_140CE39E0(v13, v16); /*0x14298d651*/\n    v14 = 0; /*0x14298d659*/\n    v15 = 0; /*0x14298d65d*/\n    sub_140C44240(v12, 5, v13, &v14); /*0x14298d674*/\n    if ( v23 == 1 && v20 >= 0x10 ) /*0x14298d687*/\n    {\n      v6 = v17; /*0x14298d689*/\n      if ( v20 + 1 >= 0x1000 ) /*0x14298d698*/\n      {\n        if ( (unsigned __int64)&v17[-*((_QWORD *)v17 - 1) - 8] >= 0x20 ) /*0x14298d6a9*/\n          invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14298d78a*/\n        v6 = *((char **)v17 - 1); /*0x14298d6b6*/\n      }\n      sub_1500BAE10(v6); /*0x14298d6b9*/\n    }\n    sub_14298E870(a1, v12); /*0x14298d6c5*/\n  }\n  else\n  {\n    if ( a2 != 2 ) /*0x14298d575*/\n      return; /*0x14298d575*/\n    v3 = *(_QWORD *)(a1 + 288); /*0x14298d57b*/\n    if ( v3 ) /*0x14298d585*/\n    {\n      v4 = *(_QWORD *)(a1 + 152); /*0x14298d592*/\n      *(_QWORD *)(a1 + 152) = 0; /*0x14298d599*/\n      LOBYTE(v20) = 1; /*0x14298d5a4*/\n      *(_QWORD *)&v16[0] = v4; /*0x14298d5a8*/\n      (*(void (__fastcall **)(__int64, _OWORD *))(v3 + 16))(a1 + 288, v16); /*0x14298d5b4*/\n      sub_1429AADB0(v16); /*0x14298d5bf*/\n    }\n  }\n  v16[0] = 0; /*0x14298d6cd*/\n  v7 = *(_QWORD *)(a1 + 280); /*0x14298d6d1*/\n  if ( v7 ) /*0x14298d6db*/\n  {\n    v8 = *(_DWORD *)(v7 + 8); /*0x14298d6dd*/\n    while ( v8 ) /*0x14298d6e2*/\n    {\n      v9 = v8; /*0x14298d6e7*/\n      v8 = _InterlockedCompareExchange((volatile signed __int32 *)(v7 + 8), v8 + 1, v8); /*0x14298d6e7*/\n      if ( v9 == v8 ) /*0x14298d6ec*/\n      {\n        v16[0] = *(_OWORD *)(a1 + 272); /*0x14298d6fc*/\n        v10 = *(_QWORD *)&v16[0]; /*0x14298d6f5*/\n        if ( !*(_QWORD *)&v16[0] ) /*0x14298d703*/\n          goto LABEL_22; /*0x14298d703*/\n        goto LABEL_21; /*0x14298d703*/\n      }\n    }\n    v10 = *(_QWORD *)&v16[0]; /*0x14298d707*/\n    if ( !*(_QWORD *)&v16[0] ) /*0x14298d70e*/\n      goto LABEL_22; /*0x14298d70e*/\nLABEL_21:\n    (*(void (__fastcall **)(_QWORD))(**(_QWORD **)(v10 + 40) + 8LL))(*(_QWORD *)(v10 + 40)); /*0x14298d710*/\n  }\nLABEL_22:\n  v11 = *((volatile signed __int32 **)&v16[0] + 1); /*0x14298d722*/\n  if ( *((_QWORD *)&v16[0] + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v16[0] + 1) + 8LL)) ) /*0x14298d72b*/\n  {\n    (**(void (__fastcall ***)(volatile signed __int32 *))v11)(v11); /*0x14298d73a*/\n    if ( !_InterlockedDecrement(v11 + 3) ) /*0x14298d740*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v11 + 8LL))(v11); /*0x14298d750*/\n  }\n}",
  "refs": [
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x1503b40d0",
      "name": "xmmword_1503B40D0"
    },
    {
      "addr": "0x1503b40c0",
      "name": "byte_1503B40C0"
    },
    {
      "addr": "0x140ce39e0",
      "name": "sub_140CE39E0"
    },
    {
      "addr": "0x140c44240",
      "name": "sub_140C44240"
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
      "addr": "0x14298e870",
      "name": "sub_14298E870"
    },
    {
      "addr": "0x1429aadb0",
      "name": "sub_1429AADB0"
    }
  ]
}
```
