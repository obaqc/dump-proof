# NetherNet function 0x14297F160

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14297F160",
  "code": "// Hidden C++ exception states: #wind=5\nint __fastcall sub_14297F160(__int64 a1, size_t **a2)\n{\n  size_t *v2; // r12\n  __int128 v3; // xmm1\n  unsigned __int64 v4; // rax\n  int result; // eax\n  __int64 v6; // rsi\n  __int64 v7; // rdi\n  __int64 v8; // rbx\n  __int64 v9; // r8\n  __int64 v10; // rax\n  __int64 v11; // rsi\n  unsigned __int64 v12; // rax\n  unsigned __int64 v13; // r15\n  unsigned __int64 v14; // rcx\n  unsigned __int64 v15; // r13\n  __int64 v16; // rdx\n  __int64 v17; // r14\n  __int64 v18; // rdi\n  __int64 v19; // rax\n  unsigned __int64 v20; // rdi\n  __int64 v21; // r13\n  __int64 v22; // rsi\n  __int64 v23; // r14\n  __int64 v24; // rax\n  __int64 v25; // rax\n  __int64 v26; // rax\n  const void *v27; // r9\n  void *v28; // rdi\n  size_t v29; // rbx\n  unsigned __int64 v30; // rcx\n  const void *v31; // r9\n  void *v32; // rdi\n  size_t v33; // rbx\n  unsigned __int64 v34; // rcx\n  void *v35; // rdi\n  const void *v36; // r9\n  size_t v37; // rbx\n  unsigned __int64 v38; // rcx\n  size_t *v39; // [rsp+50h] [rbp-30h]\n  __int64 v41; // [rsp+60h] [rbp-20h]\n  __int64 v42; // [rsp+68h] [rbp-18h]\n  unsigned __int64 v43; // [rsp+70h] [rbp-10h]\n  __int64 v44; // [rsp+78h] [rbp-8h]\n  __int64 v45; // [rsp+78h] [rbp-8h]\n  __int64 v46; // [rsp+78h] [rbp-8h]\n  __int128 v47; // [rsp+80h] [rbp+0h] BYREF\n  unsigned __int64 v48; // [rsp+90h] [rbp+10h]\n  __int64 v49; // [rsp+A0h] [rbp+20h]\n\n  v49 = -2; /*0x14297f17b*/\n  v47 = 0; /*0x14297f18a*/\n  v48 = 0; /*0x14297f18e*/\n  v2 = *a2; /*0x14297f196*/\n  v39 = a2[1]; /*0x14297f19d*/\n  if ( *a2 != v39 ) /*0x14297f1a5*/\n  {\n    while ( 1 ) /*0x14297f2ba*/\n    {\n      v8 = *((_QWORD *)&v47 + 1); /*0x14297f2ba*/\n      if ( *((_QWORD *)&v47 + 1) != v48 ) /*0x14297f2c2*/\n      {\n        sub_1400784D0(*((_QWORD *)&v47 + 1)); /*0x14297f2c7*/\n        v10 = *((_QWORD *)&v47 + 1) + 208LL; /*0x14297f2d6*/\n        *((_QWORD *)&v47 + 1) += 208LL; /*0x14297f2d9*/\n        goto LABEL_55; /*0x14297f2dd*/\n      }\n      v11 = *((_QWORD *)&v47 + 1) - v47; /*0x14297f2f3*/\n      v12 = 0x4EC4EC4EC4EC4EC5LL * ((__int64)(*((_QWORD *)&v47 + 1) - v47) >> 4); /*0x14297f308*/\n      v13 = v12 + 1; /*0x14297f30c*/\n      v14 = 0x13B13B13B13B13BLL - (v12 >> 1); /*0x14297f323*/\n      v15 = v12 + (v12 >> 1); /*0x14297f326*/\n      if ( v15 <= v12 + 1 ) /*0x14297f32c*/\n        v15 = v12 + 1; /*0x14297f32c*/\n      if ( v12 > v14 ) /*0x14297f333*/\n        v15 = 0x13B13B13B13B13BLL; /*0x14297f333*/\n      if ( v15 >= 0x13B13B13B13B13CLL ) /*0x14297f344*/\n        sub_1408AA080(v14, 0x13B13B13B13B13BLL); /*0x14297f6cf*/\n      v16 = 208 * v15; /*0x14297f34a*/\n      v42 = 208 * v15; /*0x14297f354*/\n      if ( !v15 ) /*0x14297f358*/\n        goto LABEL_32; /*0x14297f358*/\n      if ( v15 < 0x14 ) /*0x14297f35e*/\n        break; /*0x14297f35e*/\n      if ( v15 == 0x13B13B13B13B13BLL ) /*0x14297f36d*/\n        sub_1408AA080(v14, v16); /*0x14297f6ef*/\n      v17 = v16 + 39; /*0x14297f373*/\n      v18 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14297f38f*/\n              off_1538E3BF8[0],\n              v16 + 39);\n      if ( !v18 ) /*0x14297f395*/\n        sub_141320A60(v17); /*0x14297f6c4*/\n      v19 = v18; /*0x14297f39b*/\n      v20 = (v18 + 39) & 0xFFFFFFFFFFFFFFE0uLL; /*0x14297f3a2*/\n      *(_QWORD *)(v20 - 8) = v19; /*0x14297f3a6*/\nLABEL_33:\n      v43 = v20; /*0x14297f3d5*/\n      v21 = v20 + v11 + 208; /*0x14297f3f7*/\n      sub_1400784D0(v20 + v11); /*0x14297f405*/\n      v22 = *((_QWORD *)&v47 + 1); /*0x14297f413*/\n      v23 = v47; /*0x14297f413*/\n      if ( v8 != *((_QWORD *)&v47 + 1) ) /*0x14297f41a*/\n      {\n        if ( (_QWORD)v47 != v8 ) /*0x14297f427*/\n        {\n          v24 = 0; /*0x14297f429*/\n          do /*0x14297f461*/\n          {\n            v44 = v24; /*0x14297f434*/\n            sub_140078550(v20 + v24, v47 + v24); /*0x14297f43c*/\n            v20 = v43; /*0x14297f45a*/\n            v24 = v44 + 208; /*0x14297f45e*/\n          }\n          while ( (_QWORD)v47 + v44 + 208 != v8 ); /*0x14297f461*/\n          v22 = *((_QWORD *)&v47 + 1); /*0x14297f463*/\n        }\n        if ( v8 != v22 ) /*0x14297f46e*/\n        {\n          v25 = 0; /*0x14297f474*/\n          v41 = v21; /*0x14297f476*/\n          do /*0x14297f4b1*/\n          {\n            v45 = v25; /*0x14297f480*/\n            sub_140078550(v25 + v21, v8 + v25); /*0x14297f48c*/\n            v21 = v41; /*0x14297f4aa*/\n            v25 = v45 + 208; /*0x14297f4ae*/\n          }\n          while ( v8 + v45 + 208 != v22 ); /*0x14297f4b1*/\n        }\n        goto LABEL_45; /*0x14297f4b1*/\n      }\n      if ( (_QWORD)v47 != v8 ) /*0x14297f4bc*/\n      {\n        v26 = 0; /*0x14297f4be*/\n        do /*0x14297f4f1*/\n        {\n          v46 = v26; /*0x14297f4c0*/\n          sub_140078550(v20 + v26, v47 + v26); /*0x14297f4cc*/\n          v20 = v43; /*0x14297f4ea*/\n          v26 = v46 + 208; /*0x14297f4ee*/\n        }\n        while ( (_QWORD)v47 + v46 + 208 != v8 ); /*0x14297f4f1*/\nLABEL_45:\n        v23 = v47; /*0x14297f4f3*/\n      }\n      if ( v23 ) /*0x14297f502*/\n      {\n        if ( v23 != *((_QWORD *)&v47 + 1) ) /*0x14297f50b*/\n        {\n          do /*0x14297f522*/\n          {\n            sub_140078AD0(v23); /*0x14297f513*/\n            v23 += 208; /*0x14297f518*/\n          }\n          while ( v23 != *((_QWORD *)&v47 + 1) ); /*0x14297f522*/\n          v23 = v47; /*0x14297f524*/\n        }\n        if ( v48 - v23 >= 0x1000 ) /*0x14297f536*/\n        {\n          if ( (unsigned __int64)(v23 - 8 - *(_QWORD *)(v23 - 8)) >= 0x20 ) /*0x14297f547*/\n            goto LABEL_80; /*0x14297f547*/\n          v23 = *(_QWORD *)(v23 - 8); /*0x14297f551*/\n        }\n        sub_1500BAE10(v23); /*0x14297f557*/\n      }\n      *(_QWORD *)&v47 = v20; /*0x14297f55c*/\n      v10 = v20 + 208 * v13; /*0x14297f567*/\n      *((_QWORD *)&v47 + 1) = v10; /*0x14297f56a*/\n      v48 = v20 + v42; /*0x14297f575*/\nLABEL_55:\n      v27 = v2 + 4; /*0x14297f579*/\n      v28 = (void *)(v10 - 152); /*0x14297f57e*/\n      if ( (size_t *)(v10 - 152) != v2 + 4 ) /*0x14297f588*/\n      {\n        if ( v2[7] >= 0x10 ) /*0x14297f590*/\n          v27 = (const void *)v2[4]; /*0x14297f592*/\n        v29 = v2[6]; /*0x14297f597*/\n        v30 = *(_QWORD *)(v10 - 128); /*0x14297f59c*/\n        if ( v29 <= v30 ) /*0x14297f5a3*/\n        {\n          if ( v30 >= 0x10 ) /*0x14297f5c4*/\n            v28 = *(void **)(v10 - 152); /*0x14297f5c6*/\n          *(_QWORD *)(v10 - 136) = v29; /*0x14297f5cd*/\n          memmove(v28, v27, v29); /*0x14297f5dd*/\n          *((_BYTE *)v28 + v29) = 0; /*0x14297f5e2*/\n        }\n        else\n        {\n          sub_1408D3000(v10 - 152, v2[6], v9, v27); /*0x14297f5ab*/\n        }\n      }\n      v31 = v2 + 8; /*0x14297f5e6*/\n      v32 = (void *)(*((_QWORD *)&v47 + 1) - 120LL); /*0x14297f5ef*/\n      if ( (size_t *)(*((_QWORD *)&v47 + 1) - 120LL) != v2 + 8 ) /*0x14297f5f6*/\n      {\n        if ( v2[11] >= 0x10 ) /*0x14297f5fe*/\n          v31 = (const void *)v2[8]; /*0x14297f600*/\n        v33 = v2[10]; /*0x14297f605*/\n        v34 = *(_QWORD *)(*((_QWORD *)&v47 + 1) - 96LL); /*0x14297f60a*/\n        if ( v33 <= v34 ) /*0x14297f611*/\n        {\n          if ( v34 >= 0x10 ) /*0x14297f634*/\n            v32 = *(void **)(*((_QWORD *)&v47 + 1) - 120LL); /*0x14297f636*/\n          *(_QWORD *)(*((_QWORD *)&v47 + 1) - 104LL) = v33; /*0x14297f63a*/\n          memmove(v32, v31, v33); /*0x14297f647*/\n          *((_BYTE *)v32 + v33) = 0; /*0x14297f64c*/\n        }\n        else\n        {\n          sub_1408D3000(*((_QWORD *)&v47 + 1) - 120LL, v2[10], v9, v31); /*0x14297f619*/\n        }\n      }\n      v35 = (void *)(*((_QWORD *)&v47 + 1) - 208LL); /*0x14297f654*/\n      if ( (size_t *)(*((_QWORD *)&v47 + 1) - 208LL) == v2 ) /*0x14297f65e*/\n        goto LABEL_16; /*0x14297f65e*/\n      v36 = v2; /*0x14297f66a*/\n      if ( v2[3] >= 0x10 ) /*0x14297f66d*/\n        v36 = (const void *)*v2; /*0x14297f66f*/\n      v37 = v2[2]; /*0x14297f673*/\n      v38 = *(_QWORD *)(*((_QWORD *)&v47 + 1) - 184LL); /*0x14297f678*/\n      if ( v37 > v38 ) /*0x14297f682*/\n      {\n        sub_1408D3000(*((_QWORD *)&v47 + 1) - 208LL, v2[2], v9, v36); /*0x14297f2a6*/\nLABEL_16:\n        v2 += 12; /*0x14297f2ac*/\n        if ( v2 == v39 ) /*0x14297f2b4*/\n          goto LABEL_2; /*0x14297f2b4*/\n      }\n      else\n      {\n        if ( v38 >= 0x10 ) /*0x14297f68c*/\n          v35 = *(void **)(*((_QWORD *)&v47 + 1) - 208LL); /*0x14297f68e*/\n        *(_QWORD *)(*((_QWORD *)&v47 + 1) - 192LL) = v37; /*0x14297f695*/\n        memmove(v35, v36, v37); /*0x14297f6a5*/\n        *((_BYTE *)v35 + v37) = 0; /*0x14297f6aa*/\n        v2 += 12; /*0x14297f6ae*/\n        if ( v2 == v39 ) /*0x14297f6b6*/\n          goto LABEL_2; /*0x14297f6b6*/\n      }\n    }\n    v20 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)()))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0]); /*0x14297f3c1*/\n    if ( v20 ) /*0x14297f3c7*/\n      goto LABEL_33; /*0x14297f3c7*/\n    sub_141320A60(v42); /*0x14297f3cd*/\nLABEL_32:\n    v20 = 0; /*0x14297f3d3*/\n    goto LABEL_33; /*0x14297f3d3*/\n  }\nLABEL_2:\n  if ( Mtx_lock((_Mtx_t)(a1 + 160)) ) /*0x14297f1b9*/\n  {\n    std::_Throw_Cpp_error(5); /*0x14297f6fa*/\n    goto LABEL_83; /*0x14297f6fa*/\n  }\n  if ( *(_DWORD *)(a1 + 236) == 0x7FFFFFFF ) /*0x14297f1d0*/\n  {\nLABEL_83:\n    *(_DWORD *)(a1 + 236) = 2147483646; /*0x14297f700*/\n    std::_Throw_Cpp_error(6); /*0x14297f70f*/\n    __debugbreak(); /*0x14297f715*/\n    JUMPOUT(0x14297F716LL); /*0x14297f716*/\n  }\n  if ( (__int128 *)(a1 + 240) != &v47 ) /*0x14297f1e3*/\n  {\n    v3 = *(_OWORD *)(a1 + 240); /*0x14297f1e9*/\n    *(_OWORD *)(a1 + 240) = v47; /*0x14297f1f0*/\n    v47 = v3; /*0x14297f1f7*/\n    v4 = *(_QWORD *)(a1 + 256); /*0x14297f1fb*/\n    *(_QWORD *)(a1 + 256) = v48; /*0x14297f206*/\n    v48 = v4; /*0x14297f20d*/\n  }\n  result = Mtx_unlock((_Mtx_t)(a1 + 160)); /*0x14297f214*/\n  v6 = v47; /*0x14297f219*/\n  if ( (_QWORD)v47 ) /*0x14297f220*/\n  {\n    v7 = *((_QWORD *)&v47 + 1); /*0x14297f222*/\n    if ( (_QWORD)v47 != *((_QWORD *)&v47 + 1) ) /*0x14297f229*/\n    {\n      do /*0x14297f242*/\n      {\n        sub_140078AD0(v6); /*0x14297f233*/\n        v6 += 208; /*0x14297f238*/\n      }\n      while ( v6 != v7 ); /*0x14297f242*/\n      v6 = v47; /*0x14297f244*/\n    }\n    if ( v48 - v6 >= 0x1000 ) /*0x14297f256*/\n    {\n      if ( (unsigned __int64)(v6 - 8 - *(_QWORD *)(v6 - 8)) >= 0x20 ) /*0x14297f267*/\nLABEL_80:\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14297f6d5*/\n      v6 = *(_QWORD *)(v6 - 8); /*0x14297f271*/\n    }\n    return sub_1500BAE10(v6); /*0x14297f277*/\n  }\n  return result; /*0x14297f27d*/\n}",
  "refs": [
    {
      "addr": "0x1400784d0",
      "name": "sub_1400784D0"
    },
    {
      "addr": "0x1408aa080",
      "name": "sub_1408AA080"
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
      "addr": "0x140078550",
      "name": "sub_140078550"
    },
    {
      "addr": "0x140078ad0",
      "name": "sub_140078AD0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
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
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
