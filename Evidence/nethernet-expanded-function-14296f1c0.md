# NetherNet function 0x14296F1C0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14296F1C0",
  "code": "// Hidden C++ exception states: #wind=4\n__int64 __fastcall sub_14296F1C0(\n        __int64 a1,\n        __int64 a2,\n        __int64 (__fastcall ***a3)(),\n        __int64 a4,\n        __int64 a5,\n        __int64 a6)\n{\n  __int64 v9; // r13\n  __int64 v10; // r12\n  int v11; // eax\n  __int64 v12; // rax\n  unsigned __int16 v13; // ax\n  int v14; // r14d\n  __int64 v15; // rcx\n  __int64 (__fastcall ***v16)(); // rcx\n  __int64 v17; // rdx\n  int v18; // eax\n  unsigned int v19; // ebx\n  unsigned int v20; // eax\n  _QWORD v22[3]; // [rsp+30h] [rbp-50h] BYREF\n  unsigned __int64 v23; // [rsp+48h] [rbp-38h]\n  _QWORD v24[4]; // [rsp+80h] [rbp+0h] BYREF\n  __int64 v25; // [rsp+A0h] [rbp+20h] BYREF\n  __int64 (__fastcall ***v26)(); // [rsp+A8h] [rbp+28h]\n  __int64 *v27; // [rsp+B0h] [rbp+30h]\n  __int64 *v28; // [rsp+B8h] [rbp+38h]\n  __int64 v29; // [rsp+C0h] [rbp+40h]\n  __int64 v30; // [rsp+110h] [rbp+90h] BYREF\n  char v31; // [rsp+11Fh] [rbp+9Fh] BYREF\n  __int64 v32; // [rsp+120h] [rbp+A0h]\n\n  v32 = -2; /*0x14296f1db*/\n  v9 = a6; /*0x14296f1f2*/\n  v30 = a4; /*0x14296f200*/\n  v10 = a1 + 48; /*0x14296f207*/\n  if ( !(unsigned __int8)sub_1400765A0(a1 + 48) ) /*0x14296f215*/\n  {\n    v25 = a1; /*0x14296f24e*/\n    v26 = a3; /*0x14296f252*/\n    v27 = &v30; /*0x14296f25d*/\n    v28 = &a5; /*0x14296f268*/\n    v29 = v9; /*0x14296f26c*/\n    *(_DWORD *)a2 = 0; /*0x14296f270*/\n    *(_QWORD *)(a2 + 8) = &off_150272280; /*0x14296f27d*/\n    v24[0] = a2; /*0x14296f281*/\n    v24[1] = &v25; /*0x14296f289*/\n    v22[0] = v24; /*0x14296f290*/\n    v22[1] = sub_1429A8EA0; /*0x14296f29b*/\n    (*(void (__fastcall **)(__int64, _QWORD *, char *))(*(_QWORD *)(a1 + 48) + 88LL))(v10, v22, &v31); /*0x14296f2b5*/\n    return a2; /*0x14296f2bb*/\n  }\n  if ( !*a3 ) /*0x14296f21d*/\n  {\n    *(_DWORD *)a2 = 128; /*0x14296f2c0*/\n    goto LABEL_9; /*0x14296f2c0*/\n  }\n  v11 = *(_DWORD *)(a1 + 680); /*0x14296f223*/\n  if ( v11 == 23 ) /*0x14296f22c*/\n  {\n    if ( *(_DWORD *)(v9 + 40) == 2 ) /*0x14296f2db*/\n    {\n      sub_140077C60(&v25); /*0x14296f2e5*/\n      v12 = sub_14006F620(v9); /*0x14296f2ee*/\n      sub_1400738D0(v12, v24); /*0x14296f2fa*/\n      v13 = sub_14006F630(v9); /*0x14296f303*/\n      sub_14006F3F0(v22, v24, v13); /*0x14296f314*/\n      v14 = _guard_dispatch_icall_fptr(); /*0x14296f343*/\n      if ( v23 >= 0x10 ) /*0x14296f34e*/\n      {\n        v15 = v22[0]; /*0x14296f350*/\n        if ( v23 + 1 >= 0x1000 ) /*0x14296f35f*/\n        {\n          if ( (unsigned __int64)(v22[0] - 8LL - *(_QWORD *)(v22[0] - 8LL)) >= 0x20 ) /*0x14296f370*/\n            invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14296f488*/\n          v15 = *(_QWORD *)(v22[0] - 8LL); /*0x14296f37d*/\n        }\n        sub_1500BAE10(v15); /*0x14296f380*/\n      }\n      goto LABEL_17; /*0x14296f385*/\n    }\n  }\n  else if ( v11 == 2 && *(_DWORD *)(v9 + 40) == 23 ) /*0x14296f240*/\n  {\n    *(_DWORD *)a2 = 102; /*0x14296f246*/\nLABEL_9:\n    *(_QWORD *)(a2 + 8) = &off_1502723F0; /*0x14296f2c6*/\n    return a2; /*0x14296f2d1*/\n  }\n  sub_140077C60(&v25); /*0x14296f38b*/\n  v14 = _guard_dispatch_icall_fptr(); /*0x14296f3b8*/\nLABEL_17:\n  sub_140077F10(&v25); /*0x14296f3bb*/\n  *(_DWORD *)a2 = 0; /*0x14296f3c4*/\n  v16 = &off_150272280; /*0x14296f3ca*/\n  *(_QWORD *)(a2 + 8) = &off_150272280; /*0x14296f3d1*/\n  v17 = 0; /*0x14296f3d5*/\n  if ( v14 == -1 ) /*0x14296f3db*/\n  {\n    v18 = (*((__int64 (__fastcall **)(__int64 (__fastcall **)(), _QWORD))**a3 + 9))(*a3, 0); /*0x14296f3e7*/\n    if ( v18 ) /*0x14296f3ef*/\n    {\n      v19 = v18; /*0x14296f3f1*/\n      v20 = std::_Winerror_map(v18); /*0x14296f3f5*/\n      v17 = v19; /*0x14296f3fd*/\n      if ( v20 ) /*0x14296f3ff*/\n        v17 = v20; /*0x14296f3ff*/\n    }\n    else\n    {\n      v17 = 0; /*0x14296f404*/\n    }\n    *(_DWORD *)a2 = v17; /*0x14296f406*/\n    v16 = &off_1502723F0; /*0x14296f408*/\n    *(_QWORD *)(a2 + 8) = &off_1502723F0; /*0x14296f40f*/\n  }\n  LODWORD(v25) = 32; /*0x14296f413*/\n  v26 = &off_1502723F0; /*0x14296f421*/\n  if ( ((unsigned __int8 (__fastcall *)(__int64 (__fastcall ***)(), __int64, __int64 *))(*v16)[5])(v16, v17, &v25) /*0x14296f44c*/\n    || ((unsigned __int8 (__fastcall *)(__int64 (__fastcall ***)(), __int64, _QWORD))(*v26)[4])(\n         v26,\n         a2,\n         (unsigned int)v25) )\n  {\n    sub_14296CC60(a1); /*0x14296f459*/\n  }\n  return a2; /*0x14296f461*/\n}",
  "refs": [
    {
      "addr": "0x150272280",
      "name": "off_150272280"
    },
    {
      "addr": "0x1429a8ea0",
      "name": "sub_1429A8EA0"
    },
    {
      "addr": "0x1400765a0",
      "name": "sub_1400765A0"
    },
    {
      "addr": "0x140077c60",
      "name": "sub_140077C60"
    },
    {
      "addr": "0x14006f620",
      "name": "sub_14006F620"
    },
    {
      "addr": "0x1400738d0",
      "name": "sub_1400738D0"
    },
    {
      "addr": "0x14006f630",
      "name": "sub_14006F630"
    },
    {
      "addr": "0x14006f3f0",
      "name": "sub_14006F3F0"
    },
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x140077f10",
      "name": "sub_140077F10"
    },
    {
      "addr": "0x1500caac0",
      "name": "?_Winerror_map@std@@YAHH@Z"
    },
    {
      "addr": "0x14296cc60",
      "name": "sub_14296CC60"
    }
  ]
}
```
