# NetherNet function 0x1429AD2F0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429AD2F0",
  "code": "// Hidden C++ exception states: #wind=1\nint __fastcall sub_1429AD2F0(__int64 a1, unsigned __int8 **a2, __int64 *a3)\n{\n  __int64 v3; // rsi\n  __int64 v4; // r9\n  int result; // eax\n  __int64 *v6; // rdi\n  __int64 v7; // rcx\n  __int64 v8; // rcx\n  unsigned __int8 *v9; // r8\n  unsigned __int8 v10; // bl\n  int v11; // eax\n  __int64 v12; // rdx\n  struct _Mtx_internal_imp_t *v13; // rbx\n  unsigned __int64 v14; // r14\n  __int64 v15; // rax\n  unsigned __int64 v16; // r14\n  unsigned __int64 v17; // r15\n  __int64 v18; // r15\n  unsigned __int64 v19; // r14\n  __int64 v20; // rax\n  __int64 v21; // rbx\n  __int64 v22; // rcx\n  __int128 v23; // xmm0\n  __int64 v24; // rcx\n  _QWORD v25[2]; // [rsp+28h] [rbp-48h] BYREF\n  int v26; // [rsp+38h] [rbp-38h]\n  _QWORD v27[2]; // [rsp+48h] [rbp-28h] BYREF\n  char *v28; // [rsp+58h] [rbp-18h] BYREF\n  __int64 v29; // [rsp+60h] [rbp-10h]\n  _Mtx_t v30; // [rsp+68h] [rbp-8h]\n  __int64 v31; // [rsp+70h] [rbp+0h]\n\n  v31 = -2; /*0x1429ad301*/\n  v3 = *(_QWORD *)(a1 + 8); /*0x1429ad309*/\n  v4 = *a3; /*0x1429ad30d*/\n  if ( (unsigned __int64)*a3 <= 1 ) /*0x1429ad314*/\n  {\n    v27[0] = *a3; /*0x1429ad31a*/\n    v25[0] = 4; /*0x1429ad31e*/\n    v25[1] = v27; /*0x1429ad32a*/\n    v28 = \"Received malformed ordered packet with size {}, closing session\"; /*0x1429ad335*/\n    v29 = 63; /*0x1429ad339*/\n    result = (*(__int64 (__fastcall **)(__int64, __int64, char **, _QWORD *))(*(_QWORD *)v3 + 64LL))(v3, 2, &v28, v25); /*0x1429ad358*/\n    if ( *(_BYTE *)(v3 + 272) != 1 ) /*0x1429ad365*/\n      goto LABEL_10; /*0x1429ad365*/\n    v6 = (__int64 *)(v3 + 240); /*0x1429ad367*/\nLABEL_4:\n    v7 = *v6; /*0x1429ad36e*/\n    if ( !*v6 ) /*0x1429ad374*/\n    {\nLABEL_9:\n      *(_BYTE *)(v3 + 272) = 0; /*0x1429ad3b8*/\n      goto LABEL_10; /*0x1429ad3b8*/\n    }\n    if ( (unsigned __int64)(*(_QWORD *)(v3 + 256) - v7) < 0x1000 ) /*0x1429ad387*/\n    {\nLABEL_8:\n      result = sub_1500BAE10(v7); /*0x1429ad3a5*/\n      *(_OWORD *)v6 = 0; /*0x1429ad3ad*/\n      v6[2] = 0; /*0x1429ad3b0*/\n      goto LABEL_9; /*0x1429ad3b0*/\n    }\n    if ( (unsigned __int64)(v7 - 8 - *(_QWORD *)(v7 - 8)) < 0x20 ) /*0x1429ad398*/\n    {\n      v7 = *(_QWORD *)(v7 - 8); /*0x1429ad3a2*/\n      goto LABEL_8; /*0x1429ad3a2*/\n    }\nLABEL_38:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1429ad64b*/\n  }\n  v9 = *a2; /*0x1429ad3e4*/\n  v10 = **a2; /*0x1429ad3e7*/\n  v6 = (__int64 *)(v3 + 240); /*0x1429ad3eb*/\n  if ( *(_BYTE *)(v3 + 272) == 1 ) /*0x1429ad3f9*/\n  {\n    v11 = *(unsigned __int8 *)(v3 + 264); /*0x1429ad3fb*/\n    if ( v10 != (_BYTE)v11 ) /*0x1429ad404*/\n    {\n      LODWORD(v25[0]) = v10; /*0x1429ad5c5*/\n      v26 = v11; /*0x1429ad5c8*/\n      v27[0] = 17; /*0x1429ad5cb*/\n      v27[1] = v25; /*0x1429ad5d7*/\n      v28 = byte_15087B483; /*0x1429ad5e2*/\n      v29 = 62; /*0x1429ad5e6*/\n      result = (*(__int64 (__fastcall **)(__int64, __int64, char **, _QWORD *))(*(_QWORD *)v3 + 64LL))(v3, 2, &v28, v27); /*0x1429ad605*/\n      if ( *(_BYTE *)(v3 + 272) != 1 ) /*0x1429ad612*/\n      {\nLABEL_10:\n        v8 = *(_QWORD *)(v3 + 512); /*0x1429ad3bf*/\n        if ( v8 ) /*0x1429ad3c9*/\n          return (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v8 + 176LL))(v8); /*0x1429ad3d9*/\n        return result; /*0x1429ad3df*/\n      }\n      goto LABEL_4; /*0x1429ad612*/\n    }\n    v12 = *(_QWORD *)(v3 + 248); /*0x1429ad40a*/\n  }\n  else\n  {\n    *(_OWORD *)(v3 + 256) = 0; /*0x1429ad416*/\n    *(_OWORD *)v6 = 0; /*0x1429ad41a*/\n    *(_BYTE *)(v3 + 272) = 1; /*0x1429ad41d*/\n    *(_BYTE *)(v3 + 264) = v10; /*0x1429ad424*/\n    v12 = 0; /*0x1429ad42a*/\n  }\n  result = sub_1429A1E00(v3 + 240, v12, v9 + 1, v4 - 1); /*0x1429ad435*/\n  if ( v10 ) /*0x1429ad43c*/\n  {\n    --*(_BYTE *)(v3 + 264); /*0x1429ad43e*/\n    return result; /*0x1429ad444*/\n  }\n  v13 = (struct _Mtx_internal_imp_t *)(v3 + 56); /*0x1429ad449*/\n  if ( Mtx_lock((_Mtx_t)(v3 + 56)) ) /*0x1429ad450*/\n  {\n    std::_Throw_Cpp_error(5); /*0x1429ad632*/\n    goto LABEL_37; /*0x1429ad632*/\n  }\n  if ( *(_DWORD *)(v3 + 132) == 0x7FFFFFFF ) /*0x1429ad467*/\n  {\nLABEL_37:\n    *(_DWORD *)(v3 + 132) = 2147483646; /*0x1429ad637*/\n    std::_Throw_Cpp_error(6); /*0x1429ad646*/\n    goto LABEL_38; /*0x1429ad646*/\n  }\n  v14 = *(_QWORD *)(v3 + 152); /*0x1429ad46d*/\n  v15 = *(_QWORD *)(v3 + 168); /*0x1429ad474*/\n  if ( v14 <= v15 + 1 ) /*0x1429ad482*/\n  {\n    v30 = (_Mtx_t)(v3 + 56); /*0x1429ad484*/\n    sub_140C13CE0(v3 + 136); /*0x1429ad48f*/\n    v14 = *(_QWORD *)(v3 + 152); /*0x1429ad495*/\n    v15 = *(_QWORD *)(v3 + 168); /*0x1429ad49c*/\n    v13 = (struct _Mtx_internal_imp_t *)(v3 + 56); /*0x1429ad4a3*/\n  }\n  v16 = v14 - 1; /*0x1429ad4a7*/\n  v17 = v16 & *(_QWORD *)(v3 + 160); /*0x1429ad4b1*/\n  *(_QWORD *)(v3 + 160) = v17; /*0x1429ad4b4*/\n  v18 = v15 + v17; /*0x1429ad4bb*/\n  v19 = v18 & v16; /*0x1429ad4be*/\n  v20 = *(_QWORD *)(*(_QWORD *)(v3 + 144) + 8 * v19); /*0x1429ad4c8*/\n  if ( !v20 ) /*0x1429ad4cf*/\n  {\n    v30 = v13; /*0x1429ad4d1*/\n    v21 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x1429ad4ef*/\n    if ( !v21 ) /*0x1429ad4f5*/\n      sub_141320A60(24); /*0x1429ad622*/\n    *(_QWORD *)(*(_QWORD *)(v3 + 144) + 8 * v19) = v21; /*0x1429ad502*/\n    v20 = *(_QWORD *)(*(_QWORD *)(v3 + 144) + 8 * (v18 & (*(_QWORD *)(v3 + 152) - 1LL))); /*0x1429ad51a*/\n    v13 = (struct _Mtx_internal_imp_t *)(v3 + 56); /*0x1429ad51e*/\n  }\n  v22 = *(_QWORD *)(v3 + 256); /*0x1429ad522*/\n  *(_QWORD *)(v3 + 256) = 0; /*0x1429ad529*/\n  v23 = *(_OWORD *)(v3 + 240); /*0x1429ad534*/\n  *(_OWORD *)(v3 + 240) = 0; /*0x1429ad53e*/\n  *(_OWORD *)v20 = v23; /*0x1429ad545*/\n  *(_QWORD *)(v20 + 16) = v22; /*0x1429ad548*/\n  ++*(_QWORD *)(v3 + 168); /*0x1429ad54c*/\n  result = Mtx_unlock(v13); /*0x1429ad556*/\n  if ( *(_BYTE *)(v3 + 272) == 1 ) /*0x1429ad562*/\n  {\n    v24 = *v6; /*0x1429ad564*/\n    if ( *v6 ) /*0x1429ad564*/\n    {\n      if ( (unsigned __int64)(*(_QWORD *)(v3 + 256) - v24) >= 0x1000 ) /*0x1429ad57d*/\n      {\n        if ( (unsigned __int64)(v24 - 8 - *(_QWORD *)(v24 - 8)) >= 0x20 ) /*0x1429ad58e*/\n          goto LABEL_38; /*0x1429ad58e*/\n        v24 = *(_QWORD *)(v24 - 8); /*0x1429ad598*/\n      }\n      result = sub_1500BAE10(v24); /*0x1429ad59b*/\n      *(_OWORD *)v6 = 0; /*0x1429ad5a3*/\n      *(_QWORD *)(v3 + 256) = 0; /*0x1429ad5a6*/\n    }\n    *(_BYTE *)(v3 + 272) = 0; /*0x1429ad5ae*/\n  }\n  return result; /*0x1429ad5b5*/\n}",
  "refs": [
    {
      "addr": "0x15087b443",
      "name": "aReceivedMalfor",
      "string": "Received malformed ordered packet with size {}, closing session"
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
      "addr": "0x15087b483",
      "name": "byte_15087B483"
    },
    {
      "addr": "0x1429a1e00",
      "name": "sub_1429A1E00"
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
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    }
  ]
}
```
