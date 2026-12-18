# NetherNet function 0x142977420

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; verify significant claims in assembly.

```json
{
  "addr": "0x142977420",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_142977420(__int64 a1, __int128 *a2, __int64 a3, _DWORD *a4)\n{\n  struct _Mtx_internal_imp_t *v4; // r12\n  struct _Mtx_internal_imp_t *v9; // r15\n  __int64 v10; // r14\n  struct _Mtx_internal_imp_t *v11; // rdi\n  __int64 v12; // rax\n  __int64 *v13; // rcx\n  __int64 *v14; // rax\n  __int64 *v15; // rax\n  __int64 v16; // r14\n  __int64 v17; // rbx\n  __int128 v19; // [rsp+20h] [rbp-30h] BYREF\n  __int64 v20; // [rsp+30h] [rbp-20h]\n  _Mtx_t v21; // [rsp+38h] [rbp-18h]\n  _Mtx_t v22; // [rsp+40h] [rbp-10h]\n  __int64 v23; // [rsp+48h] [rbp-8h]\n\n  v23 = -2; /*0x142977433*/\n  v9 = (struct _Mtx_internal_imp_t *)(a1 + 80); /*0x142977447*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 80)) ) /*0x14297744e*/\n  {\n    std::_Throw_Cpp_error(5); /*0x142977596*/\n    goto LABEL_22; /*0x142977596*/\n  }\n  if ( *(_DWORD *)(a1 + 156) == 0x7FFFFFFF ) /*0x142977466*/\n  {\nLABEL_22:\n    *(_DWORD *)(a1 + 156) = 2147483646; /*0x14297759b*/\n    std::_Throw_Cpp_error(6); /*0x1429775ab*/\n    goto LABEL_23; /*0x1429775ab*/\n  }\n  v10 = *(_QWORD *)(a1 + 64); /*0x14297746c*/\n  v20 = *((_QWORD *)a2 + 2); /*0x142977474*/\n  v19 = *a2; /*0x14297747b*/\n  v4 = (struct _Mtx_internal_imp_t *)(v10 + 48); /*0x14297747f*/\n  if ( !Mtx_trylock((_Mtx_t)(v10 + 48)) ) /*0x14297748d*/\n  {\n    if ( *(_DWORD *)(v10 + 124) == 0x7FFFFFFF ) /*0x14297749e*/\n    {\n      *(_DWORD *)(v10 + 124) = 2147483646; /*0x1429774a0*/\n      LODWORD(v11) = 0; /*0x1429774a8*/\n      goto LABEL_20; /*0x1429774aa*/\n    }\n    v12 = sub_1429A8F20(v10 + 128, &v19); /*0x1429774ba*/\n    if ( v12 == *(_QWORD *)(v10 + 128) ) /*0x1429774c6*/\n      goto LABEL_18; /*0x1429774c6*/\n    v13 = *(__int64 **)(v12 + 56); /*0x1429774cc*/\n    v14 = *(__int64 **)(v12 + 64); /*0x1429774d0*/\n    if ( v13 == v14 ) /*0x1429774d7*/\n      goto LABEL_18; /*0x1429774d7*/\n    while ( 1 ) /*0x1429774e0*/\n    {\n      a2 = (__int128 *)*v13; /*0x1429774e0*/\n      if ( *(_QWORD *)(*(_QWORD *)(*v13 + 96) + 128LL) == a3 ) /*0x1429774ee*/\n        break; /*0x1429774ee*/\n      if ( ++v13 == v14 ) /*0x1429774f7*/\n        goto LABEL_18; /*0x1429774f7*/\n    }\n    v11 = (struct _Mtx_internal_imp_t *)((char *)a2 + 328); /*0x1429774fb*/\n    if ( !Mtx_lock((_Mtx_t)((char *)a2 + 328)) ) /*0x142977505*/\n    {\n      if ( *((_DWORD *)a2 + 101) != 0x7FFFFFFF ) /*0x14297751c*/\n      {\n        if ( *((_QWORD *)a2 + 55) ) /*0x142977522*/\n        {\n          v15 = *(__int64 **)(*((_QWORD *)a2 + 52) + 8 * (a2[27] & (*((_QWORD *)a2 + 53) - 1LL))); /*0x142977544*/\n          v16 = *v15; /*0x142977548*/\n          v17 = v15[1]; /*0x14297754b*/\n          Mtx_unlock(v11); /*0x142977552*/\n          LOBYTE(v11) = 1; /*0x142977557*/\n          if ( a4 ) /*0x14297755d*/\n            *a4 = v17 - v16; /*0x142977562*/\n          goto LABEL_19; /*0x142977564*/\n        }\n        Mtx_unlock((_Mtx_t)((char *)a2 + 328)); /*0x142977569*/\nLABEL_18:\n        LODWORD(v11) = 0; /*0x14297756e*/\nLABEL_19:\n        Mtx_unlock(v4); /*0x142977570*/\n        goto LABEL_20; /*0x142977573*/\n      }\nLABEL_24:\n      v22 = v4; /*0x1429775c4*/\n      v21 = v9; /*0x1429775c8*/\n      *((_DWORD *)a2 + 101) = 2147483646; /*0x1429775cc*/\n      std::_Throw_Cpp_error(6); /*0x1429775db*/\n      __debugbreak(); /*0x1429775e1*/\n      JUMPOUT(0x1429775E2LL); /*0x1429775e2*/\n    }\nLABEL_23:\n    v22 = v4; /*0x1429775b1*/\n    v21 = v9; /*0x1429775b5*/\n    std::_Throw_Cpp_error(5); /*0x1429775be*/\n    goto LABEL_24; /*0x1429775be*/\n  }\n  LODWORD(v11) = 0; /*0x14297748f*/\nLABEL_20:\n  Mtx_unlock(v9); /*0x142977578*/\n  return (unsigned int)v11; /*0x142977582*/\n}",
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
      "addr": "0x1500cac10",
      "name": "_Mtx_trylock"
    }
  ]
}
```
