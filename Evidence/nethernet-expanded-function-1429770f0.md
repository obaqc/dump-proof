# NetherNet function 0x1429770F0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm important layout/control flow with assembly.

```json
{
  "addr": "0x1429770F0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_1429770F0(__int64 a1, __int128 *a2, __int64 a3, __int64 *a4, int a5)\n{\n  __int64 v8; // rsi\n  struct _Mtx_internal_imp_t *v9; // r15\n  __int64 *v10; // r12\n  unsigned __int64 v11; // rdi\n  __int64 v12; // rax\n  bool v13; // zf\n  __int64 *v14; // rcx\n  __int64 *v15; // rdx\n  __int64 v16; // rbx\n  unsigned __int64 v17; // r13\n  __int64 v18; // rbx\n  unsigned int v19; // r12d\n  unsigned int v20; // r15d\n  __int64 v21; // rsi\n  unsigned __int64 v22; // r12\n  __int128 v24; // [rsp+30h] [rbp-50h] BYREF\n  __int64 v25; // [rsp+40h] [rbp-40h]\n  _QWORD v26[4]; // [rsp+48h] [rbp-38h] BYREF\n  __int64 *v27; // [rsp+68h] [rbp-18h]\n  _QWORD v28[2]; // [rsp+70h] [rbp-10h] BYREF\n  const char *v29; // [rsp+80h] [rbp+0h] BYREF\n  __int64 v30; // [rsp+88h] [rbp+8h]\n  _Mtx_t v31; // [rsp+90h] [rbp+10h]\n  _Mtx_t v32; // [rsp+98h] [rbp+18h]\n  __int64 v33; // [rsp+A0h] [rbp+20h]\n\n  v33 = -2; /*0x14297710b*/\n  v8 = a1; /*0x14297711c*/\n  v9 = (struct _Mtx_internal_imp_t *)(a1 + 80); /*0x14297711f*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 80)) ) /*0x142977126*/\n  {\n    std::_Throw_Cpp_error(5); /*0x14297735c*/\n    goto LABEL_26; /*0x14297735c*/\n  }\n  if ( *(_DWORD *)(v8 + 156) == 0x7FFFFFFF ) /*0x14297713d*/\n  {\nLABEL_26:\n    *(_DWORD *)(v8 + 156) = 2147483646; /*0x142977361*/\n    std::_Throw_Cpp_error(6); /*0x142977370*/\nLABEL_27:\n    std::_Throw_Cpp_error(5); /*0x142977376*/\n    goto LABEL_28; /*0x14297737b*/\n  }\n  v8 = *(_QWORD *)(v8 + 64); /*0x142977143*/\n  v10 = a4; /*0x14297714c*/\n  if ( (unsigned __int64)a4[3] >= 0x10 ) /*0x14297714f*/\n    v10 = (__int64 *)*a4; /*0x142977151*/\n  v11 = *((unsigned int *)a4 + 4); /*0x142977154*/\n  v25 = *((_QWORD *)a2 + 2); /*0x14297715b*/\n  v24 = *a2; /*0x142977162*/\n  v31 = v9; /*0x142977174*/\n  if ( Mtx_lock((_Mtx_t)(v8 + 48)) ) /*0x14297716d*/\n    goto LABEL_27; /*0x142977178*/\n  if ( *(_DWORD *)(v8 + 124) == 0x7FFFFFFF ) /*0x142977185*/\n  {\nLABEL_28:\n    *(_DWORD *)(v8 + 124) = 2147483646; /*0x142977381*/\n    std::_Throw_Cpp_error(6); /*0x14297738d*/\n    __debugbreak(); /*0x142977393*/\n    JUMPOUT(0x142977394LL); /*0x142977394*/\n  }\n  v12 = sub_1429A8F20(v8 + 128, &v24); /*0x142977196*/\n  v13 = v12 == *(_QWORD *)(v8 + 128); /*0x14297719b*/\n  v32 = (_Mtx_t)(v8 + 48); /*0x1429771a2*/\n  if ( v13 ) /*0x1429771a6*/\n    goto LABEL_23; /*0x1429771a6*/\n  v14 = *(__int64 **)(v12 + 56); /*0x1429771ac*/\n  v15 = *(__int64 **)(v12 + 64); /*0x1429771b0*/\n  if ( v14 == v15 ) /*0x1429771b7*/\n    goto LABEL_23; /*0x1429771b7*/\n  while ( 1 ) /*0x1429771d0*/\n  {\n    v16 = *v14; /*0x1429771d0*/\n    if ( *(_QWORD *)(*(_QWORD *)(*v14 + 96) + 128LL) == a3 ) /*0x1429771de*/\n      break; /*0x1429771de*/\n    if ( ++v14 == v15 ) /*0x1429771e7*/\n      goto LABEL_23; /*0x1429771e7*/\n  }\n  v17 = *(_QWORD *)(v16 + 320); /*0x1429771ee*/\n  v18 = v16 + 272; /*0x1429771f5*/\n  if ( v11 <= v17 ) /*0x1429771ff*/\n  {\n    LOBYTE(a3) = 1; /*0x1429772c9*/\n    sub_14298A870(v18, 0, v10, v11, a5); /*0x1429772db*/\n    goto LABEL_24; /*0x1429772e1*/\n  }\n  if ( v11 > 255 * v17 ) /*0x142977212*/\n  {\nLABEL_23:\n    LODWORD(a3) = 0; /*0x14297732b*/\n    goto LABEL_24; /*0x14297732b*/\n  }\n  if ( a5 != 1 ) /*0x14297721b*/\n  {\n    v26[0] = v11; /*0x1429772e3*/\n    v26[2] = v17; /*0x1429772e7*/\n    v28[0] = 68; /*0x1429772eb*/\n    v28[1] = v26; /*0x1429772f7*/\n    v29 = \"Packet of size {} exceeds fragment limit ({}) on unreliable channel, dropping!\"; /*0x142977302*/\n    v30 = 78; /*0x142977306*/\n    (*(void (__fastcall **)(__int64, __int64, const char **, _QWORD *))(*(_QWORD *)v18 + 64LL))(v18, 2, &v29, v28); /*0x142977324*/\n    goto LABEL_23; /*0x142977324*/\n  }\n  v27 = v10; /*0x142977221*/\n  v19 = ((int)v11 - 1) / (unsigned int)v17; /*0x14297722d*/\n  v20 = (unsigned __int8)(v19 + 1); /*0x142977235*/\n  LODWORD(v28[0]) = v20; /*0x142977239*/\n  v26[0] = 2; /*0x14297723d*/\n  v26[1] = v28; /*0x142977249*/\n  v29 = \"Packet too large! Sending in {} fragments\"; /*0x142977254*/\n  v30 = 41; /*0x142977258*/\n  (*(void (__fastcall **)(__int64, __int64, const char **, _QWORD *))(*(_QWORD *)v18 + 64LL))(v18, 3, &v29, v26); /*0x142977276*/\n  LOBYTE(a3) = 1; /*0x14297727d*/\n  if ( (_BYTE)v19 != 0xFF ) /*0x142977284*/\n  {\n    v21 = 0; /*0x14297728a*/\n    do /*0x1429772c5*/\n    {\n      --v20; /*0x142977290*/\n      v22 = v17; /*0x142977296*/\n      if ( v11 < v17 ) /*0x142977299*/\n        v22 = v11; /*0x142977299*/\n      sub_14298A870(v18, v20, (char *)v27 + v21, v22, 1); /*0x1429772b6*/\n      v21 += v17; /*0x1429772bc*/\n      v11 -= v22; /*0x1429772bf*/\n    }\n    while ( v20 ); /*0x1429772c5*/\n  }\nLABEL_24:\n  Mtx_unlock(v32); /*0x14297732e*/\n  Mtx_unlock(v31); /*0x14297733b*/\n  return (unsigned int)a3; /*0x142977343*/\n}",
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
      "addr": "0x14298a870",
      "name": "sub_14298A870"
    },
    {
      "addr": "0x150baabeb",
      "name": "aPacketOfSizeEx",
      "string": "Packet of size {} exceeds fragment limit ({}) on unreliable channel, dropping!"
    },
    {
      "addr": "0x1508202f6",
      "name": "aPacketTooLarge",
      "string": "Packet too large! Sending in {} fragments"
    },
    {
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    }
  ]
}
```
