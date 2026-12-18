# NetherNet function 0x14297A1F0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14297A1F0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_14297A1F0(__int64 a1, __int128 *a2, __int64 a3, __int64 a4)\n{\n  __int64 v4; // rbx\n  struct _Mtx_internal_imp_t *v9; // r12\n  int v10; // eax\n  __int64 v11; // rax\n  bool v12; // zf\n  __int64 *v13; // rcx\n  __int64 *v14; // rax\n  __int64 v15; // r14\n  unsigned int v16; // eax\n  int v17; // ecx\n  __int128 v19; // [rsp+20h] [rbp-30h] BYREF\n  __int64 v20; // [rsp+30h] [rbp-20h]\n  _Mtx_t v21; // [rsp+38h] [rbp-18h]\n  _Mtx_t v22; // [rsp+40h] [rbp-10h]\n  __int64 v23; // [rsp+48h] [rbp-8h]\n\n  v23 = -2; /*0x14297a203*/\n  v9 = (struct _Mtx_internal_imp_t *)(a1 + 80); /*0x14297a217*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 80)) ) /*0x14297a21e*/\n  {\n    std::_Throw_Cpp_error(5); /*0x14297a3a4*/\n    goto LABEL_32; /*0x14297a3a4*/\n  }\n  if ( *(_DWORD *)(a1 + 156) == 0x7FFFFFFF ) /*0x14297a236*/\n  {\nLABEL_32:\n    *(_DWORD *)(a1 + 156) = 2147483646; /*0x14297a3a9*/\n    std::_Throw_Cpp_error(6); /*0x14297a3b9*/\nLABEL_33:\n    std::_Throw_Cpp_error(5); /*0x14297a3bf*/\n    goto LABEL_34; /*0x14297a3c4*/\n  }\n  v10 = *(unsigned __int8 *)(a1 + 56); /*0x14297a23c*/\n  if ( *((_BYTE *)a2 + 16) == (_BYTE)v10 ) /*0x14297a245*/\n  {\n    LODWORD(v4) = 0; /*0x14297a247*/\n    if ( *(unsigned __int8 *)(a1 + 56) > 1u ) /*0x14297a24c*/\n    {\n      if ( v10 != 2 ) /*0x14297a264*/\n        goto LABEL_30; /*0x14297a264*/\n      if ( *(_QWORD *)a2 == *(_QWORD *)(a1 + 40) && *((_QWORD *)a2 + 1) == *(_QWORD *)(a1 + 48) ) /*0x14297a27b*/\n        goto LABEL_11; /*0x14297a27b*/\n    }\n    else\n    {\n      if ( !*(_BYTE *)(a1 + 56) ) /*0x14297a250*/\n        goto LABEL_30; /*0x14297a250*/\n      if ( *(_QWORD *)a2 == *(_QWORD *)(a1 + 40) ) /*0x14297a25d*/\n      {\nLABEL_11:\n        LODWORD(v4) = 0; /*0x14297a27d*/\n        goto LABEL_30; /*0x14297a27f*/\n      }\n    }\n  }\n  v4 = *(_QWORD *)(a1 + 64); /*0x14297a284*/\n  v20 = *((_QWORD *)a2 + 2); /*0x14297a28c*/\n  v19 = *a2; /*0x14297a294*/\n  v21 = v9; /*0x14297a2a6*/\n  if ( Mtx_lock((_Mtx_t)(v4 + 48)) ) /*0x14297a29f*/\n    goto LABEL_33; /*0x14297a2aa*/\n  if ( *(_DWORD *)(v4 + 124) == 0x7FFFFFFF ) /*0x14297a2b7*/\n  {\nLABEL_34:\n    *(_DWORD *)(v4 + 124) = 2147483646; /*0x14297a3ca*/\n    std::_Throw_Cpp_error(6); /*0x14297a3d6*/\n    __debugbreak(); /*0x14297a3dc*/\n    JUMPOUT(0x14297A3DDLL); /*0x14297a3dd*/\n  }\n  v11 = sub_1429A8F20(v4 + 128, &v19); /*0x14297a2c8*/\n  v12 = v11 == *(_QWORD *)(v4 + 128); /*0x14297a2cd*/\n  v22 = (_Mtx_t)(v4 + 48); /*0x14297a2d4*/\n  if ( v12 ) /*0x14297a2d8*/\n    goto LABEL_28; /*0x14297a2d8*/\n  v13 = *(__int64 **)(v11 + 56); /*0x14297a2de*/\n  v14 = *(__int64 **)(v11 + 64); /*0x14297a2e2*/\n  if ( v13 == v14 ) /*0x14297a2e9*/\n    goto LABEL_28; /*0x14297a2e9*/\n  while ( 1 ) /*0x14297a2f0*/\n  {\n    v15 = *v13; /*0x14297a2f0*/\n    if ( *(_QWORD *)(*(_QWORD *)(*v13 + 96) + 128LL) == a3 ) /*0x14297a2fe*/\n      break; /*0x14297a2fe*/\n    if ( ++v13 == v14 ) /*0x14297a307*/\n      goto LABEL_28; /*0x14297a307*/\n  }\n  if ( !a4 ) /*0x14297a30e*/\n  {\nLABEL_28:\n    LODWORD(v4) = 0; /*0x14297a377*/\n  }\n  else\n  {\n    *(_OWORD *)(a4 + 48) = 0; /*0x14297a313*/\n    *(_OWORD *)(a4 + 32) = 0; /*0x14297a317*/\n    *(_OWORD *)(a4 + 16) = 0; /*0x14297a31b*/\n    *(_OWORD *)a4 = 0; /*0x14297a31f*/\n    *(_QWORD *)(a4 + 64) = 0; /*0x14297a322*/\n    v16 = *(_DWORD *)(v15 + 112); /*0x14297a32a*/\n    if ( v16 <= 1 ) /*0x14297a331*/\n      *(_BYTE *)(a4 + 1) = 1; /*0x14297a333*/\n    if ( v16 <= 5 ) /*0x14297a33a*/\n    {\n      v17 = 44; /*0x14297a33c*/\n      if ( _bittest(&v17, v16) ) /*0x14297a341*/\n        *(_BYTE *)a4 = 1; /*0x14297a346*/\n    }\n    if ( (v16 & 0xFFFFFFFD) == 4 ) /*0x14297a351*/\n      *(_BYTE *)(a4 + 2) = 1; /*0x14297a353*/\n    *(_DWORD *)(a4 + 64) = v16; /*0x14297a357*/\n    sub_14B65C5E0((_Mtx_t)(v15 + 1048)); /*0x14297a364*/\n    LOBYTE(v4) = 1; /*0x14297a36a*/\n    sub_142982C80(v15); /*0x14297a36f*/\n  }\n  Mtx_unlock(v22); /*0x14297a37d*/\n  v9 = v21; /*0x14297a382*/\nLABEL_30:\n  Mtx_unlock(v9); /*0x14297a386*/\n  return (unsigned int)v4; /*0x14297a390*/\n}",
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
      "addr": "0x14b65c5e0",
      "name": "sub_14B65C5E0"
    },
    {
      "addr": "0x142982c80",
      "name": "sub_142982C80"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    }
  ]
}
```
