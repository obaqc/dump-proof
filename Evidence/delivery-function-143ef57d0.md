# Delivery investigation pseudocode

Windows Client 26.70.i64; session ab1c78d6; AMD64. Recovered types are approximations.

```json
{
  "addr": "0x143EF57D0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_143EF57D0(__int64 a1, __int64 a2, _BYTE *a3)\n{\n  __int64 result; // rax\n  __int64 v6; // rdi\n  _BYTE *v7; // rax\n  __int64 v8; // r14\n  _BYTE *v9; // rax\n  __int64 v10; // rax\n  __int64 v11; // rax\n  __int64 v12; // rdx\n  __int64 v13; // r8\n  _BYTE *v14; // rax\n  __int64 v15; // rcx\n  _BYTE *v16; // rax\n  __int64 v17; // rax\n  __int64 v18; // r14\n  _BYTE *v19; // rax\n  volatile signed __int32 *v20; // rdi\n  volatile signed __int32 *v21; // rdi\n  __int64 v22; // rcx\n  __int128 v23; // [rsp+20h] [rbp-60h] BYREF\n  __int64 v24; // [rsp+30h] [rbp-50h]\n  __int128 v25; // [rsp+40h] [rbp-40h] BYREF\n  __int128 v26; // [rsp+50h] [rbp-30h]\n  __int64 v27; // [rsp+60h] [rbp-20h]\n  __int128 v28; // [rsp+68h] [rbp-18h] BYREF\n  __int64 v29; // [rsp+78h] [rbp-8h]\n\n  v29 = -2; /*0x143ef57e5*/\n  result = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 96) + 104LL))(*(_QWORD *)(a1 + 96)); /*0x143ef57fe*/\n  if ( result ) /*0x143ef5807*/\n  {\n    result = (*(__int64 (__fastcall **)(_BYTE *))(*(_QWORD *)a3 + 88LL))(a3); /*0x143ef5817*/\n    if ( (_BYTE)result ) /*0x143ef581f*/\n    {\n      a3[17] = 1; /*0x143ef5825*/\n      result = *(_QWORD *)(a1 + 728); /*0x143ef5829*/\n      if ( result ) /*0x143ef5833*/\n      {\n        if ( *(_BYTE *)result == 1 ) /*0x143ef583c*/\n        {\n          v6 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 96) + 104LL))(*(_QWORD *)(a1 + 96)); /*0x143ef5853*/\n          (*(void (__fastcall **)(_QWORD, __int128 *))(**(_QWORD **)(a1 + 96) + 2840LL))(*(_QWORD *)(a1 + 96), &v28); /*0x143ef5868*/\n          v7 = *(_BYTE **)(a1 + 728); /*0x143ef586e*/\n          if ( !v7 ) /*0x143ef5878*/\n          {\n            *(_DWORD *)qword_1539A8028 = -559038242; /*0x143ef5881*/\n            v7 = *(_BYTE **)(a1 + 728); /*0x143ef5887*/\n          }\n          if ( !*v7 ) /*0x143ef588e*/\n            *(_DWORD *)qword_1539A8030 = -559038242; /*0x143ef589a*/\n          v8 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 744) + 1392LL))(*(_QWORD *)(a1 + 744)); /*0x143ef58b8*/\n          v9 = *(_BYTE **)(a1 + 728); /*0x143ef58bb*/\n          if ( !v9 ) /*0x143ef58c5*/\n          {\n            *(_DWORD *)qword_1539A8028 = -559038242; /*0x143ef58ce*/\n            v9 = *(_BYTE **)(a1 + 728); /*0x143ef58d4*/\n          }\n          if ( !*v9 ) /*0x143ef58db*/\n            *(_DWORD *)qword_1539A8030 = -559038242; /*0x143ef58e7*/\n          v10 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 744) + 2328LL))(*(_QWORD *)(a1 + 744)); /*0x143ef58fe*/\n          sub_1431BA430(&v28, v10, v8); /*0x143ef590f*/\n          if ( (*(unsigned __int8 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 96) + 1088LL))(*(_QWORD *)(a1 + 96)) ) /*0x143ef5923*/\n          {\n            v11 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(v6 + 512) + 696LL))(*(_QWORD *)(v6 + 512)); /*0x143ef593f*/\n            sub_1431BA0C0(&v28, a3, v11); /*0x143ef5950*/\n          }\n          sub_1431BAC20(&v28, &v23); /*0x143ef595e*/\n          v14 = (_BYTE *)v23; /*0x143ef5967*/\n          v15 = v24; /*0x143ef596b*/\n          v26 = v23; /*0x143ef596f*/\n          v23 = 0; /*0x143ef5976*/\n          v27 = v24; /*0x143ef597a*/\n          v24 = 0; /*0x143ef597e*/\n          if ( !v14 || !*v14 ) /*0x143ef598f*/\n            sub_1408ADBD0(v15, v12, v13); /*0x143ef5b35*/\n          v16 = *(_BYTE **)(a1 + 728); /*0x143ef5998*/\n          if ( !v16 ) /*0x143ef59a2*/\n          {\n            *(_DWORD *)qword_1539A8028 = -559038242; /*0x143ef59ab*/\n            v16 = *(_BYTE **)(a1 + 728); /*0x143ef59b1*/\n          }\n          if ( !*v16 ) /*0x143ef59b8*/\n            *(_DWORD *)qword_1539A8030 = -559038242; /*0x143ef59c4*/\n          v17 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 744) + 2328LL))(*(_QWORD *)(a1 + 744)); /*0x143ef59db*/\n          v18 = v8 + 352; /*0x143ef59e2*/\n          v25 = 0; /*0x143ef59ec*/\n          if ( *((_QWORD *)&v28 + 1) ) /*0x143ef59f7*/\n          {\n            v25 = v28; /*0x143ef59fd*/\n            _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&v28 + 1) + 12LL)); /*0x143ef5a05*/\n          }\n          sub_1432B7D70(&v25, v17, v18); /*0x143ef5a13*/\n          xmmword_1538FAE80 = xmmword_15031E610; /*0x143ef5a20*/\n          xmmword_1538FAE90 = xmmword_15031E610; /*0x143ef5a27*/\n          v19 = (_BYTE *)v26; /*0x143ef5a2e*/\n          if ( !(_QWORD)v26 ) /*0x143ef5a35*/\n          {\n            *(_DWORD *)qword_1539E6EF0 = -559038242; /*0x143ef5a3e*/\n            v19 = (_BYTE *)v26; /*0x143ef5a44*/\n          }\n          if ( !*v19 ) /*0x143ef5a48*/\n            *(_DWORD *)qword_1539E6EF8 = -559038242; /*0x143ef5a54*/\n          sub_14339C2A0(v6, v27); /*0x143ef5a61*/\n          v20 = *((volatile signed __int32 **)&v26 + 1); /*0x143ef5a6a*/\n          v26 = 0; /*0x143ef5a6e*/\n          if ( v20 ) /*0x143ef5a75*/\n          {\n            if ( !_InterlockedDecrement(v20 + 2) ) /*0x143ef5a77*/\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v20)(v20); /*0x143ef5a86*/\n              if ( !_InterlockedDecrement(v20 + 3) ) /*0x143ef5a8c*/\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v20 + 8LL))(v20); /*0x143ef5a9c*/\n            }\n            v21 = *((volatile signed __int32 **)&v26 + 1); /*0x143ef5aa2*/\n            v27 = 0; /*0x143ef5aa6*/\n            if ( *((_QWORD *)&v26 + 1) ) /*0x143ef5ab1*/\n            {\n              if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v26 + 1) + 8LL)) ) /*0x143ef5ab3*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v21)(v21); /*0x143ef5ac2*/\n                if ( !_InterlockedDecrement(v21 + 3) ) /*0x143ef5ac8*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v21 + 8LL))(v21); /*0x143ef5ad8*/\n              }\n            }\n          }\n          v22 = *((_QWORD *)&v28 + 1); /*0x143ef5ade*/\n          if ( *((_QWORD *)&v28 + 1) /*0x143ef5ae7*/\n            && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v28 + 1) + 12LL)) )\n          {\n            (*(void (__fastcall **)(__int64))(*(_QWORD *)v22 + 8LL))(v22); /*0x143ef5af4*/\n          }\n          result = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 96) + 1584LL))(*(_QWORD *)(a1 + 96)); /*0x143ef5b08*/\n          if ( result ) /*0x143ef5b11*/\n            return (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)result + 32LL))(result); /*0x143ef5b20*/\n        }\n      }\n    }\n  }\n  return result; /*0x143ef5b27*/\n}",
  "refs": [
    {
      "addr": "0x1539a8028",
      "name": "qword_1539A8028"
    },
    {
      "addr": "0x1539a8030",
      "name": "qword_1539A8030"
    },
    {
      "addr": "0x1431ba430",
      "name": "sub_1431BA430"
    },
    {
      "addr": "0x1431ba0c0",
      "name": "sub_1431BA0C0"
    },
    {
      "addr": "0x1431bac20",
      "name": "sub_1431BAC20"
    },
    {
      "addr": "0x1408adbd0",
      "name": "sub_1408ADBD0"
    },
    {
      "addr": "0x1432b7d70",
      "name": "sub_1432B7D70"
    },
    {
      "addr": "0x1538fae80",
      "name": "xmmword_1538FAE80"
    },
    {
      "addr": "0x15031e610",
      "name": "xmmword_15031E610"
    },
    {
      "addr": "0x1538fae90",
      "name": "xmmword_1538FAE90"
    },
    {
      "addr": "0x1539e6ef0",
      "name": "qword_1539E6EF0"
    },
    {
      "addr": "0x1539e6ef8",
      "name": "qword_1539E6EF8"
    },
    {
      "addr": "0x14339c2a0",
      "name": "sub_14339C2A0"
    }
  ]
}
```
