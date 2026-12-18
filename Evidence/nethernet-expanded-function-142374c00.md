# NetherNet function 0x142374C00

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; check important operations against assembly.

```json
{
  "addr": "0x142374C00",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 *__fastcall sub_142374C00(__int64 *a1, __int64 a2, int a3, _OWORD *a4, char a5, __int64 a6)\n{\n  __int128 v7; // xmm0\n  __int64 v8; // rcx\n  __int128 v9; // rax\n  __int64 v10; // rcx\n  volatile signed __int32 *v11; // rsi\n  volatile signed __int32 *v12; // rsi\n  __int128 v14; // [rsp+30h] [rbp-50h] BYREF\n  __int128 v15; // [rsp+40h] [rbp-40h] BYREF\n  __int64 v16; // [rsp+50h] [rbp-30h] BYREF\n  _OWORD *v17; // [rsp+58h] [rbp-28h]\n  __int128 v18; // [rsp+60h] [rbp-20h] BYREF\n  __int64 *v19; // [rsp+78h] [rbp-8h]\n  char v20; // [rsp+87h] [rbp+7h] BYREF\n  __int64 v21; // [rsp+88h] [rbp+8h]\n\n  v21 = -2; /*0x142374c15*/\n  v16 = a2; /*0x142374c28*/\n  v20 = a5; /*0x142374c2c*/\n  v7 = *a4; /*0x142374c2f*/\n  v17 = a4; /*0x142374c36*/\n  *a4 = 0; /*0x142374c3a*/\n  v18 = v7; /*0x142374c3e*/\n  sub_142374DE0((_DWORD)a1, (unsigned int)&v16, a3, (unsigned int)&v20, a6, (__int64)&v18); /*0x142374c5b*/\n  v8 = v16; /*0x142374c61*/\n  *(_QWORD *)&v9 = *a1; /*0x142374c65*/\n  v15 = 0; /*0x142374c68*/\n  *((_QWORD *)&v9 + 1) = a1[1]; /*0x142374c6c*/\n  v19 = a1; /*0x142374c73*/\n  if ( *((_QWORD *)&v9 + 1) ) /*0x142374c77*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&v9 + 1) + 8LL)); /*0x142374c79*/\n    *((_QWORD *)&v9 + 1) = a1[1]; /*0x142374c7d*/\n  }\n  else\n  {\n    *((_QWORD *)&v9 + 1) = 0; /*0x142374c83*/\n  }\n  v15 = v9; /*0x142374c85*/\n  (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)v8 + 24LL))(v8, &v15); /*0x142374c98*/\n  if ( (_QWORD)v18 ) /*0x142374ca6*/\n  {\n    v10 = *v19; /*0x142374cac*/\n    v14 = v18; /*0x142374cb3*/\n    v18 = 0; /*0x142374cbe*/\n    sub_142374FF0(v10, &v14); /*0x142374cc6*/\n  }\n  v11 = *((volatile signed __int32 **)&v18 + 1); /*0x142374ccc*/\n  if ( *((_QWORD *)&v18 + 1) ) /*0x142374cd3*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v18 + 1) + 8LL)) ) /*0x142374cd5*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v11)(v11); /*0x142374ce4*/\n      if ( !_InterlockedDecrement(v11 + 3) ) /*0x142374cea*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v11 + 8LL))(v11); /*0x142374cfa*/\n    }\n  }\n  v12 = *((volatile signed __int32 **)v17 + 1); /*0x142374d04*/\n  if ( v12 ) /*0x142374d0b*/\n  {\n    if ( !_InterlockedDecrement(v12 + 2) ) /*0x142374d0d*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v12)(v12); /*0x142374d1c*/\n      if ( !_InterlockedDecrement(v12 + 3) ) /*0x142374d22*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v12 + 8LL))(v12); /*0x142374d32*/\n    }\n  }\n  if ( *(_QWORD *)a6 ) /*0x142374d3c*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)a6 + 8LL))(a6); /*0x142374d48*/\n  return v19; /*0x142374d52*/\n}",
  "refs": [
    {
      "addr": "0x142374de0",
      "name": "sub_142374DE0"
    },
    {
      "addr": "0x142374ff0",
      "name": "sub_142374FF0"
    }
  ]
}
```
