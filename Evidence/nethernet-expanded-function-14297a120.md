# NetherNet function 0x14297A120

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14297A120",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_14297A120(__int64 a1, __int64 a2, __int64 a3)\n{\n  struct _Mtx_internal_imp_t *v6; // r14\n  __int64 v7; // rcx\n  unsigned int v8; // eax\n  unsigned int v9; // ebx\n  __int128 v11; // [rsp+20h] [rbp-30h] BYREF\n  __int64 v12; // [rsp+30h] [rbp-20h]\n  _Mtx_t v13; // [rsp+40h] [rbp-10h]\n  __int64 v14; // [rsp+48h] [rbp-8h]\n\n  v14 = -2; /*0x14297a12f*/\n  v6 = (struct _Mtx_internal_imp_t *)(a1 + 80); /*0x14297a140*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 80)) ) /*0x14297a147*/\n  {\n    std::_Throw_Cpp_error(5); /*0x14297a1a0*/\nLABEL_5:\n    *(_DWORD *)(a1 + 156) = 2147483646; /*0x14297a1a5*/\n    std::_Throw_Cpp_error(6); /*0x14297a1b4*/\n    __debugbreak(); /*0x14297a1b9*/\n  }\n  v13 = v6; /*0x14297a150*/\n  if ( *(_DWORD *)(a1 + 156) == 0x7FFFFFFF ) /*0x14297a15e*/\n    goto LABEL_5; /*0x14297a15e*/\n  v7 = *(_QWORD *)(a1 + 64); /*0x14297a160*/\n  v12 = *(_QWORD *)(a2 + 16); /*0x14297a168*/\n  v11 = *(_OWORD *)a2; /*0x14297a16f*/\n  LOBYTE(v8) = sub_1429894B0(v7, &v11, a3, 0); /*0x14297a17d*/\n  v9 = v8; /*0x14297a183*/\n  Mtx_unlock(v13); /*0x14297a189*/\n  return v9; /*0x14297a190*/\n}",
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
      "addr": "0x1429894b0",
      "name": "sub_1429894B0"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    }
  ]
}
```
