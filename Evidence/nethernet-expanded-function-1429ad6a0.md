# NetherNet function 0x1429AD6A0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429AD6A0",
  "code": "// Hidden C++ exception states: #wind=1\nint __fastcall sub_1429AD6A0(__int64 a1, __int64 *a2, __int64 *a3)\n{\n  __int64 v3; // rsi\n  __int64 v4; // rbx\n  int result; // eax\n  __int64 v6; // rcx\n  __int64 v7; // rdi\n  unsigned __int64 v8; // r15\n  __int64 v9; // rax\n  __int64 v10; // rcx\n  unsigned __int64 v11; // r15\n  unsigned __int64 v12; // r13\n  __int64 v13; // r13\n  unsigned __int64 v14; // r15\n  __int64 v15; // r12\n  __int64 v16; // r14\n  size_t v17; // r14\n  __int64 v18; // rbx\n  __int64 v19; // r15\n  __int64 v20; // rax\n  _QWORD *v21; // r15\n  __int64 v22; // [rsp+28h] [rbp-38h] BYREF\n  _QWORD v23[2]; // [rsp+38h] [rbp-28h] BYREF\n  _QWORD v24[2]; // [rsp+48h] [rbp-18h] BYREF\n  _Mtx_t v25; // [rsp+58h] [rbp-8h]\n  __int64 v26; // [rsp+60h] [rbp+0h]\n\n  v26 = -2; /*0x1429ad6b5*/\n  v3 = *(_QWORD *)(a1 + 8); /*0x1429ad6bd*/\n  v4 = *a3; /*0x1429ad6c1*/\n  if ( (unsigned __int64)*a3 <= 1 ) /*0x1429ad6c8*/\n  {\n    v22 = *a3; /*0x1429ad6ca*/\n    v23[0] = 4; /*0x1429ad6ce*/\n    v23[1] = &v22; /*0x1429ad6da*/\n    v24[0] = \"Received malformed unordered packet with size {}, closing session\"; /*0x1429ad6e5*/\n    v24[1] = 65; /*0x1429ad6e9*/\n    result = (*(__int64 (__fastcall **)(__int64, __int64, _QWORD *, _QWORD *))(*(_QWORD *)v3 + 64LL))(v3, 2, v24, v23); /*0x1429ad708*/\n    v6 = *(_QWORD *)(v3 + 760); /*0x1429ad70e*/\n    if ( v6 ) /*0x1429ad718*/\n      return (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v6 + 176LL))(v6); /*0x1429ad724*/\n    return result; /*0x1429ad724*/\n  }\n  v7 = *a2; /*0x1429ad73c*/\n  if ( Mtx_lock((_Mtx_t)(v3 + 56)) ) /*0x1429ad746*/\n  {\n    std::_Throw_Cpp_error(5); /*0x1429ad901*/\n    goto LABEL_22; /*0x1429ad901*/\n  }\n  v25 = (_Mtx_t)(v3 + 56); /*0x1429ad753*/\n  if ( *(_DWORD *)(v3 + 132) == 0x7FFFFFFF ) /*0x1429ad761*/\n  {\nLABEL_22:\n    *(_DWORD *)(v3 + 132) = 2147483646; /*0x1429ad906*/\n    std::_Throw_Cpp_error(6); /*0x1429ad915*/\n    goto LABEL_23; /*0x1429ad915*/\n  }\n  v8 = *(_QWORD *)(v3 + 152); /*0x1429ad767*/\n  v9 = *(_QWORD *)(v3 + 168); /*0x1429ad76e*/\n  v10 = v9 + 1; /*0x1429ad775*/\n  if ( v8 <= v9 + 1 ) /*0x1429ad77c*/\n  {\n    sub_140C13CE0(v3 + 136); /*0x1429ad785*/\n    v8 = *(_QWORD *)(v3 + 152); /*0x1429ad78b*/\n    v9 = *(_QWORD *)(v3 + 168); /*0x1429ad792*/\n  }\n  v11 = v8 - 1; /*0x1429ad799*/\n  v12 = v11 & *(_QWORD *)(v3 + 160); /*0x1429ad7a3*/\n  *(_QWORD *)(v3 + 160) = v12; /*0x1429ad7a6*/\n  v13 = v9 + v12; /*0x1429ad7ad*/\n  v14 = v13 & v11; /*0x1429ad7b0*/\n  v15 = *(_QWORD *)(*(_QWORD *)(v3 + 144) + 8 * v14); /*0x1429ad7ba*/\n  if ( !v15 ) /*0x1429ad7c1*/\n  {\n    v16 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x1429ad7dd*/\n    if ( !v16 ) /*0x1429ad7e3*/\n      sub_141320A60(24); /*0x1429ad8f1*/\n    *(_QWORD *)(*(_QWORD *)(v3 + 144) + 8 * v14) = v16; /*0x1429ad7f0*/\n    v10 = v13 & (*(_QWORD *)(v3 + 152) - 1LL); /*0x1429ad805*/\n    v15 = *(_QWORD *)(*(_QWORD *)(v3 + 144) + 8 * v10); /*0x1429ad808*/\n  }\n  *(_OWORD *)v15 = 0; /*0x1429ad80f*/\n  *(_QWORD *)(v15 + 16) = 0; /*0x1429ad814*/\n  if ( v4 <= 0 ) /*0x1429ad820*/\nLABEL_23:\n    unknown_libname_1(v10); /*0x1429ad91b*/\n  v17 = v4 - 1; /*0x1429ad826*/\n  if ( (unsigned __int64)v4 < 0x1001 ) /*0x1429ad831*/\n  {\n    v21 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429ad880*/\n                      off_1538E3BF8[0],\n                      v4 - 1);\n    if ( !v21 ) /*0x1429ad886*/\n    {\n      sub_141320A60(v4 - 1); /*0x1429ad8e1*/\n      v21 = nullptr; /*0x1429ad8e7*/\n    }\n  }\n  else\n  {\n    v18 = v4 + 38; /*0x1429ad833*/\n    v19 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429ad84f*/\n            off_1538E3BF8[0],\n            v18);\n    if ( !v19 ) /*0x1429ad855*/\n      sub_141320A60(v18); /*0x1429ad8d3*/\n    v20 = v19; /*0x1429ad857*/\n    v21 = (_QWORD *)((v19 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x1429ad85e*/\n    *(v21 - 1) = v20; /*0x1429ad862*/\n  }\n  *(_QWORD *)v15 = v21; /*0x1429ad88b*/\n  *(_QWORD *)(v15 + 8) = v21; /*0x1429ad88f*/\n  *(_QWORD *)(v15 + 16) = (char *)v21 + v17; /*0x1429ad898*/\n  memmove(v21, (const void *)(v7 + 1), v17); /*0x1429ad8a6*/\n  *(_QWORD *)(v15 + 8) = (char *)v21 + v17; /*0x1429ad8ab*/\n  ++*(_QWORD *)(v3 + 168); /*0x1429ad8b0*/\n  return Mtx_unlock(v25); /*0x1429ad72b*/\n}",
  "refs": [
    {
      "addr": "0x15087b401",
      "name": "aReceivedMalfor_0",
      "string": "Received malformed unordered packet with size {}, closing session"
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
      "addr": "0x140c13ce0",
      "name": "sub_140C13CE0"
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
      "addr": "0x140003a50",
      "name": "unknown_libname_1"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    }
  ]
}
```
