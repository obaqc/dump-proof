# NetherNet function 0x142982C80

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142982C80",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_142982C80(__int64 a1)\n{\n  struct _Mtx_internal_imp_t *v2; // rdi\n  __int64 v3; // rbx\n  __int64 perf_frequency; // rdi\n  __int64 perf_counter; // rax\n  __int64 v6; // rax\n  __int64 v7; // rax\n  __int64 v8; // rdx\n  __int64 v9; // rt2\n  __int64 v10; // rcx\n  __int64 v11; // rax\n  __int64 v12; // rax\n  __int64 result; // rax\n  _BYTE *v14; // rax\n  __int64 *v15; // r14\n  volatile signed __int32 *v16; // rbx\n  __int64 v17; // rax\n  volatile signed __int32 *v18; // rdi\n  __int64 v19; // r14\n  __int64 v20; // rcx\n  _BYTE v21[16]; // [rsp+28h] [rbp-58h] BYREF\n  __int128 v22; // [rsp+38h] [rbp-48h]\n  _QWORD v23[4]; // [rsp+48h] [rbp-38h] BYREF\n  volatile signed __int32 *v24; // [rsp+68h] [rbp-18h] BYREF\n  __int128 v25; // [rsp+70h] [rbp-10h]\n  _BYTE v26[16]; // [rsp+80h] [rbp+0h] BYREF\n  __int128 v27; // [rsp+90h] [rbp+10h]\n  char v28; // [rsp+A6h] [rbp+26h] BYREF\n  char v29; // [rsp+A7h] [rbp+27h] BYREF\n  __int64 v30; // [rsp+A8h] [rbp+28h]\n\n  v30 = -2; /*0x142982c95*/\n  v2 = (struct _Mtx_internal_imp_t *)(a1 + 1344); /*0x142982ca0*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 1344)) ) /*0x142982caa*/\n  {\n    std::_Throw_Cpp_error(5); /*0x142982f2a*/\nLABEL_36:\n    *(_DWORD *)(a1 + 1420) = 2147483646; /*0x142982f2f*/\n    std::_Throw_Cpp_error(6); /*0x142982f3e*/\n    __debugbreak(); /*0x142982f43*/\n  }\n  if ( *(_DWORD *)(a1 + 1420) == 0x7FFFFFFF ) /*0x142982cc1*/\n    goto LABEL_36; /*0x142982cc1*/\n  v3 = *(_QWORD *)(a1 + 1424); /*0x142982cc7*/\n  Mtx_unlock(v2); /*0x142982cd1*/\n  perf_frequency = Query_perf_frequency(); /*0x142982cdb*/\n  perf_counter = Query_perf_counter(); /*0x142982cde*/\n  if ( perf_frequency == 24000000 ) /*0x142982cea*/\n  {\n    v6 = 1000000000 * (perf_counter / 24000000) + 1000000000 * (perf_counter % 24000000) / 24000000; /*0x142982d54*/\n  }\n  else if ( perf_frequency == 10000000 ) /*0x142982cf3*/\n  {\n    v6 = 100 * perf_counter; /*0x142982cf5*/\n  }\n  else\n  {\n    if ( (perf_frequency | (unsigned __int64)perf_counter) >> 32 ) /*0x142982d5f*/\n    {\n      v9 = perf_counter % perf_frequency; /*0x142982d67*/\n      v7 = perf_counter / perf_frequency; /*0x142982d67*/\n      v8 = v9; /*0x142982d67*/\n    }\n    else\n    {\n      v8 = (unsigned int)perf_counter % (unsigned int)perf_frequency; /*0x142982d6e*/\n      v7 = (unsigned int)perf_counter / (unsigned int)perf_frequency; /*0x142982d6e*/\n    }\n    v10 = 1000000000 * v7; /*0x142982d70*/\n    v11 = 1000000000 * v8; /*0x142982d77*/\n    if ( (perf_frequency | (unsigned __int64)(1000000000 * v8)) >> 32 ) /*0x142982d84*/\n      v12 = v11 / perf_frequency; /*0x142982d8c*/\n    else\n      v12 = (unsigned int)v11 / (unsigned int)perf_frequency; /*0x142982d93*/\n    v6 = v10 + v12; /*0x142982d95*/\n  }\n  result = v6 - v3; /*0x142982d98*/\n  if ( result >= 2001000000 ) /*0x142982da1*/\n  {\n    result = (unsigned __int8)_InterlockedCompareExchange8((volatile signed __int8 *)(a1 + 57), 1, 0); /*0x142982dab*/\n    if ( !(_BYTE)result ) /*0x142982db0*/\n    {\n      v14 = *(_BYTE **)(a1 + 24); /*0x142982db6*/\n      if ( !v14 ) /*0x142982dbd*/\n      {\n        *(_DWORD *)qword_1539D6490 = -559038242; /*0x142982dc6*/\n        v14 = *(_BYTE **)(a1 + 24); /*0x142982dcc*/\n      }\n      if ( !*v14 ) /*0x142982dd0*/\n        *(_DWORD *)qword_1539D6498 = -559038242; /*0x142982ddc*/\n      v15 = (__int64 *)(*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 40) + 8LL))(*(_QWORD *)(a1 + 40)); /*0x142982df3*/\n      v16 = *(volatile signed __int32 **)(a1 + 1672); /*0x142982df6*/\n      if ( v16 ) /*0x142982e00*/\n        _InterlockedIncrement(v16); /*0x142982e02*/\n      Lock_shared_ptr_spin_lock(); /*0x142982e05*/\n      v25 = 0; /*0x142982e0d*/\n      v17 = v15[1]; /*0x142982e11*/\n      if ( v17 ) /*0x142982e18*/\n      {\n        _InterlockedIncrement((volatile signed __int32 *)(v17 + 8)); /*0x142982e1a*/\n        v18 = (volatile signed __int32 *)v15[1]; /*0x142982e1e*/\n      }\n      else\n      {\n        v18 = nullptr; /*0x142982e24*/\n      }\n      v19 = *v15; /*0x142982e26*/\n      *(_QWORD *)&v25 = v19; /*0x142982e29*/\n      *((_QWORD *)&v25 + 1) = v18; /*0x142982e2d*/\n      result = Unlock_shared_ptr_spin_lock(); /*0x142982e31*/\n      if ( v19 ) /*0x142982e39*/\n      {\n        v23[0] = a1; /*0x142982e3f*/\n        v23[3] = sub_1429AB090; /*0x142982e4a*/\n        v23[2] = sub_1429A61F0; /*0x142982e55*/\n        v24 = v16; /*0x142982e59*/\n        sub_1429A1AA0(v26, &v24, v23); /*0x142982e68*/\n        ((void (__fastcall *)(_QWORD, _BYTE *, _BYTE *))v27)(0, v26, v21); /*0x142982e7e*/\n        v22 = v27; /*0x142982e88*/\n        *(_QWORD *)&v27 = nullsub_1; /*0x142982e93*/\n        *((_QWORD *)&v27 + 1) = 0; /*0x142982e97*/\n        (*(void (__fastcall **)(__int64, _BYTE *, char *, char *))(*(_QWORD *)v19 + 8LL))(v19, v21, &v28, &v29); /*0x142982eb4*/\n        LOBYTE(v20) = 1; /*0x142982ec2*/\n        result = ((__int64 (__fastcall *)(__int64, _BYTE *, _BYTE *))v27)(v20, v26, v26); /*0x142982ec7*/\n        v16 = nullptr; /*0x142982ecd*/\n      }\n      if ( v18 ) /*0x142982ed2*/\n      {\n        if ( !_InterlockedDecrement(v18 + 2) ) /*0x142982ed4*/\n        {\n          result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v18)(v18); /*0x142982ee3*/\n          if ( !_InterlockedDecrement(v18 + 3) ) /*0x142982ee9*/\n            result = (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v18 + 8LL))(v18); /*0x142982ef9*/\n        }\n      }\n      if ( v16 ) /*0x142982f02*/\n      {\n        if ( !_InterlockedDecrement(v16) ) /*0x142982f04*/\n          return sub_1500BAE10(v16); /*0x142982f11*/\n      }\n    }\n  }\n  return result; /*0x142982f17*/\n}",
  "refs": [
    {
      "addr": "0x1500caa90",
      "name": "?_Throw_Cpp_error@std@@YAXH@Z"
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
      "addr": "0x1500ca9b0",
      "name": "_Query_perf_frequency"
    },
    {
      "addr": "0x1500ca9c0",
      "name": "_Query_perf_counter"
    },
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
      "addr": "0x1429ab090",
      "name": "sub_1429AB090"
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
