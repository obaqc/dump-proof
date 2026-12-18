# NetherNet function 0x142989DC0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; object bases require verification.

```json
{
  "addr": "0x142989DC0",
  "code": "// Hidden C++ exception states: #wind=2\nint __fastcall sub_142989DC0(__int64 a1, __int64 a2, __int64 a3)\n{\n  struct _Mtx_internal_imp_t *v6; // r14\n  __int64 v7; // rax\n  __int64 v8; // rcx\n  __int64 v9; // rax\n  _QWORD *v10; // rdx\n  __int64 v11; // r8\n  unsigned __int64 v12; // rax\n  const void *v13; // r9\n  size_t v14; // r14\n  __int64 v15; // rcx\n  __int128 v17; // [rsp+60h] [rbp-20h] BYREF\n  __int64 v18; // [rsp+70h] [rbp-10h]\n  __int64 v19; // [rsp+78h] [rbp-8h]\n  __int64 v20; // [rsp+88h] [rbp+8h]\n\n  v20 = -2; /*0x142989dd9*/\n  v17 = 0; /*0x142989ded*/\n  v18 = 0; /*0x142989df1*/\n  v19 = 15; /*0x142989df9*/\n  v6 = (struct _Mtx_internal_imp_t *)(a1 + 48); /*0x142989e01*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 48)) ) /*0x142989e08*/\n  {\n    std::_Throw_Cpp_error(5); /*0x142989fa9*/\n    goto LABEL_23; /*0x142989fa9*/\n  }\n  if ( *(_DWORD *)(a1 + 124) == 0x7FFFFFFF ) /*0x142989e1c*/\n  {\nLABEL_23:\n    *(_DWORD *)(a1 + 124) = 2147483646; /*0x142989faf*/\n    std::_Throw_Cpp_error(6); /*0x142989fbb*/\n    goto LABEL_24; /*0x142989fbb*/\n  }\n  v7 = sub_1429A8F20(a1 + 128, a2); /*0x142989e2c*/\n  if ( v7 == *(_QWORD *)(a1 + 128) || (v8 = *(_QWORD *)(v7 + 56), v9 = *(_QWORD *)(v7 + 64), v8 == v9) ) /*0x142989e45*/\n  {\nLABEL_7:\n    LODWORD(v12) = Mtx_unlock(v6); /*0x142989e69*/\n  }\n  else\n  {\n    while ( 1 ) /*0x142989e50*/\n    {\n      v10 = *(_QWORD **)v8; /*0x142989e50*/\n      v11 = *(_QWORD *)(*(_QWORD *)v8 + 96LL); /*0x142989e53*/\n      if ( *(_QWORD *)(v11 + 128) == a3 ) /*0x142989e5e*/\n        break; /*0x142989e5e*/\n      v8 += 8; /*0x142989e60*/\n      if ( v8 == v9 ) /*0x142989e67*/\n        goto LABEL_7; /*0x142989e67*/\n    }\n    if ( v10[207] < 0x10u ) /*0x142989e8e*/\n      v13 = v10 + 204; /*0x142989e99*/\n    else\n      v13 = (const void *)v10[204]; /*0x142989e90*/\n    v14 = v10[206]; /*0x142989eaf*/\n    if ( v14 <= 0xF ) /*0x142989eba*/\n    {\n      v18 = v10[206]; /*0x142989ecb*/\n      memmove(&v17, v13, v14); /*0x142989ed9*/\n      *((_BYTE *)&v17 + v14) = 0; /*0x142989ede*/\n    }\n    else\n    {\n      sub_1408D3000(&v17, v10[206], v11, v13); /*0x142989ec3*/\n    }\n    Mtx_unlock((_Mtx_t)(a1 + 48)); /*0x142989ee8*/\n    v12 = v19; /*0x142989ef4*/\n    if ( *(_QWORD *)(*(_QWORD *)(a1 + 160) + 80LL) ) /*0x142989ef8*/\n    {\n      _guard_dispatch_icall_fptr(); /*0x142989f52*/\n      v12 = v19; /*0x142989f56*/\n    }\n    if ( v12 >= 0x10 ) /*0x142989f5e*/\n    {\n      v15 = v17; /*0x142989f60*/\n      if ( v12 + 1 < 0x1000 ) /*0x142989f6f*/\n      {\nLABEL_20:\n        LODWORD(v12) = sub_1500BAE10(v15); /*0x142989f8c*/\n        return v12; /*0x142989f8c*/\n      }\n      if ( (unsigned __int64)(v17 - 8 - *(_QWORD *)(v17 - 8)) < 0x20 ) /*0x142989f80*/\n      {\n        v15 = *(_QWORD *)(v17 - 8); /*0x142989f89*/\n        goto LABEL_20; /*0x142989f89*/\n      }\nLABEL_24:\n      invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142989fc1*/\n    }\n  }\n  return v12; /*0x142989e6c*/\n}",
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
      "addr": "0x1429a8f20",
      "name": "sub_1429A8F20"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1408d3000",
      "name": "sub_1408D3000"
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
}
```
