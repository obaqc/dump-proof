# Output slot adapter candidates

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Failed lookups retained.

```json
{
  "functions": [
    {
      "addr": "0x141035A60",
      "code": "__int64 sub_141035A60()\n{\n  return _guard_dispatch_icall_fptr();\n}",
      "refs": [
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        }
      ]
    },
    {
      "addr": "0x141035930",
      "code": "unsigned __int64 __fastcall sub_141035930(__int64 a1, __int128 *a2)\n{\n  __int64 v2; // rcx\n  unsigned __int64 result; // rax\n  _BYTE v4[32]; // [rsp+0h] [rbp-38h] BYREF\n  __int128 v5; // [rsp+20h] [rbp-18h] BYREF\n  __int64 v6; // [rsp+30h] [rbp-8h]\n\n  v2 = *(_QWORD *)(a1 + 8); /*0x141035943*/\n  v5 = *a2; /*0x14103594a*/\n  (*(void (__fastcall **)(__int64, __int128 *, const char *, _QWORD))(*(_QWORD *)v2 + 160LL))(v2, &v5, \"Long String\", 0); /*0x141035968*/\n  result = (unsigned __int64)v4 ^ v6; /*0x141035973*/\n  if ( _security_cookie != ((unsigned __int64)v4 ^ v6) ) /*0x141035980*/\n    JUMPOUT(0x141035994LL); /*0x141035994*/\n  return result; /*0x141035982*/\n}",
      "refs": [
        {
          "addr": "0x1508a7b54",
          "name": "aLongString",
          "string": "Long String"
        },
        {
          "addr": "0x1538c5280",
          "name": "__security_cookie"
        }
      ]
    },
    {
      "addr": "0x142B6C3B0",
      "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_142B6BE50(__int64 a1)\n{\n  void (__fastcall ***v2)(_QWORD, __int64); // rcx\n  void (__fastcall ***v3)(_QWORD, __int64); // rcx\n  volatile signed __int32 *v4; // rdi\n  void (__fastcall ***v5)(_QWORD, __int64); // rcx\n  __int64 v6; // rcx\n  __int64 v7; // rcx\n  __int64 v8; // rcx\n  __int64 v9; // rcx\n  void (__fastcall ***v10)(_QWORD, __int64); // rcx\n  void (__fastcall ***v11)(_QWORD, __int64); // rcx\n  void (__fastcall ***v12)(_QWORD, __int64); // rcx\n  void (__fastcall ***v13)(_QWORD, __int64); // rcx\n  __int64 v14; // rcx\n  __int64 v15; // rcx\n  __int64 v16; // rcx\n  __int64 v17; // rcx\n  unsigned __int64 v18; // rax\n  __int64 v19; // rcx\n  unsigned __int64 v20; // rax\n  __int64 v21; // rcx\n  unsigned __int64 v22; // rax\n  __int64 v23; // rcx\n  volatile signed __int32 *v24; // rdi\n  volatile signed __int32 *v25; // rdi\n  void (__fastcall ***v26)(_QWORD, __int64); // rcx\n  volatile signed __int32 *v27; // rdi\n  void (__fastcall ***v28)(_QWORD, __int64); // rcx\n  void (__fastcall ***v29)(_QWORD, __int64); // rcx\n  void (__fastcall ***v30)(_QWORD, __int64); // rcx\n  volatile signed __int32 *v31; // rdi\n  volatile signed __int32 *v32; // rdi\n  volatile signed __int32 *v33; // rdi\n  volatile signed __int32 *v34; // rdi\n  __int64 result; // rax\n  _QWORD v36[11]; // [rsp+28h] [rbp-48h] BYREF\n\n  v36[8] = -2; /*0x142b6be5c*/\n  *(_QWORD *)a1 = off_1503BC140; /*0x142b6be6e*/\n  *(_QWORD *)(a1 + 8) = off_1503BC160; /*0x142b6be78*/\n  v2 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 520); /*0x142b6be7c*/\n  *(_QWORD *)(a1 + 520) = 0; /*0x142b6be83*/\n  if ( v2 ) /*0x142b6be91*/\n    (**v2)(v2, 1); /*0x142b6be9e*/\n  v3 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 264); /*0x142b6bea4*/\n  *(_QWORD *)(a1 + 264) = 0; /*0x142b6beab*/\n  if ( v3 ) /*0x142b6beb9*/\n    (**v3)(v3, 1); /*0x142b6bec6*/\n  v4 = *(volatile signed __int32 **)(a1 + 224); /*0x142b6becf*/\n  *(_OWORD *)(a1 + 216) = 0; /*0x142b6bed6*/\n  if ( v4 ) /*0x142b6bee0*/\n  {\n    if ( !_InterlockedDecrement(v4 + 2) ) /*0x142b6bee2*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v4)(v4); /*0x142b6bef1*/\n      if ( !_InterlockedDecrement(v4 + 3) ) /*0x142b6bef7*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v4 + 8LL))(v4); /*0x142b6bf07*/\n    }\n  }\n  v5 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 256); /*0x142b6bf0d*/\n  *(_QWORD *)(a1 + 256) = 0; /*0x142b6bf14*/\n  if ( v5 ) /*0x142b6bf22*/\n    (**v5)(v5, 1); /*0x142b6bf2f*/\n  v6 = *(_QWORD *)(a1 + 480); /*0x142b6bf35*/\n  *(_QWORD *)(a1 + 480) = 0; /*0x142b6bf3c*/\n  if ( v6 ) /*0x142b6bf4a*/\n    sub_1500BAE10(v6); /*0x142b6bf51*/\n  v7 = *(_QWORD *)(a1 + 488); /*0x142b6bf56*/\n  *(_QWORD *)(a1 + 488) = 0; /*0x142b6bf5d*/\n  if ( v7 ) /*0x142b6bf6b*/\n    sub_1500BAE10(v7); /*0x142b6bf72*/\n  v8 = *(_QWORD *)(a1 + 496); /*0x142b6bf77*/\n  *(_QWORD *)(a1 + 496) = 0; /*0x142b6bf7e*/\n  if ( v8 ) /*0x142b6bf8c*/\n    sub_1500BAE10(v8); /*0x142b6bf93*/\n  v9 = *(_QWORD *)(a1 + 504); /*0x142b6bf98*/\n  *(_QWORD *)(a1 + 504) = 0; /*0x142b6bf9f*/\n  if ( v9 ) /*0x142b6bfad*/\n    sub_1500BAE10(v9); /*0x142b6bfb4*/\n  if ( *(_QWORD *)(a1 + 296) ) /*0x142b6bfb9*/\n  {\n    v36[0] = off_150270DC0; /*0x142b6bfcc*/\n    v36[1] = j__Thrd_yield; /*0x142b6bfd7*/\n    v36[7] = v36; /*0x142b6bfdf*/\n    sub_141107C80(); /*0x142b6bfe3*/\n    v10 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 296); /*0x142b6bfe9*/\n    *(_QWORD *)(a1 + 296) = 0; /*0x142b6bff0*/\n    if ( v10 ) /*0x142b6bffe*/\n      (**v10)(v10, 1); /*0x142b6c00b*/\n  }\n  v11 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 568); /*0x142b6c011*/\n  if ( v11 ) /*0x142b6c01b*/\n    (**v11)(v11, 1); /*0x142b6c028*/\n  v12 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 560); /*0x142b6c02e*/\n  if ( v12 ) /*0x142b6c038*/\n    (**v12)(v12, 1); /*0x142b6c045*/\n  v13 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 520); /*0x142b6c04b*/\n  if ( v13 ) /*0x142b6c055*/\n    (**v13)(v13, 1); /*0x142b6c062*/\n  v14 = *(_QWORD *)(a1 + 504); /*0x142b6c068*/\n  if ( v14 ) /*0x142b6c072*/\n    sub_1500BAE10(v14); /*0x142b6c079*/\n  v15 = *(_QWORD *)(a1 + 496); /*0x142b6c07e*/\n  if ( v15 ) /*0x142b6c088*/\n    sub_1500BAE10(v15); /*0x142b6c08f*/\n  v16 = *(_QWORD *)(a1 + 488); /*0x142b6c094*/\n  if ( v16 ) /*0x142b6c09e*/\n    sub_1500BAE10(v16); /*0x142b6c0a5*/\n  v17 = *(_QWORD *)(a1 + 480); /*0x142b6c0aa*/\n  if ( v17 ) /*0x142b6c0b4*/\n    sub_1500BAE10(v17); /*0x142b6c0bb*/\n  *(_QWORD *)(a1 + 400) = &off_150286938; /*0x142b6c0c7*/\n  v18 = *(_QWORD *)(a1 + 432); /*0x142b6c0ce*/\n  if ( v18 >= 0x10 ) /*0x142b6c0d9*/\n  {\n    v19 = *(_QWORD *)(a1 + 408); /*0x142b6c0db*/\n    if ( v18 + 1 >= 0x1000 ) /*0x142b6c0ed*/\n    {\n      if ( (unsigned __int64)(v19 - 8 - *(_QWORD *)(v19 - 8)) >= 0x20 ) /*0x142b6c0fe*/\n        goto LABEL_92; /*0x142b6c0fe*/\n      v19 = *(_QWORD *)(v19 - 8); /*0x142b6c10b*/\n    }\n    sub_1500BAE10(v19); /*0x142b6c10e*/\n  }\n  *(_QWORD *)(a1 + 424) = 0; /*0x142b6c113*/\n  *(_QWORD *)(a1 + 432) = 15; /*0x142b6c11e*/\n  *(_BYTE *)(a1 + 408) = 0; /*0x142b6c129*/\n  v20 = *(_QWORD *)(a1 + 392); /*0x142b6c130*/\n  if ( v20 >= 0x10 ) /*0x142b6c13b*/\n  {\n    v21 = *(_QWORD *)(a1 + 368); /*0x142b6c13d*/\n    if ( v20 + 1 >= 0x1000 ) /*0x142b6c14f*/\n    {\n      if ( (unsigned __int64)(v21 - 8 - *(_QWORD *)(v21 - 8)) >= 0x20 ) /*0x142b6c160*/\n        goto LABEL_92; /*0x142b6c160*/\n      v21 = *(_QWORD *)(v21 - 8); /*0x142b6c16d*/\n    }\n    sub_1500BAE10(v21); /*0x142b6c170*/\n  }\n  *(_QWORD *)(a1 + 384) = 0; /*0x142b6c175*/\n  *(_QWORD *)(a1 + 392) = 15; /*0x142b6c180*/\n  *(_BYTE *)(a1 + 368) = 0; /*0x142b6c18b*/\n  v22 = *(_QWORD *)(a1 + 360); /*0x142b6c192*/\n  if ( v22 < 0x10 ) /*0x142b6c19d*/\n    goto LABEL_51; /*0x142b6c19d*/\n  v23 = *(_QWORD *)(a1 + 336); /*0x142b6c19f*/\n  if ( v22 + 1 >= 0x1000 ) /*0x142b6c1b1*/\n  {\n    if ( (unsigned __int64)(v23 - 8 - *(_QWORD *)(v23 - 8)) < 0x20 ) /*0x142b6c1c2*/\n    {\n      v23 = *(_QWORD *)(v23 - 8); /*0x142b6c1cf*/\n      goto LABEL_50; /*0x142b6c1cf*/\n    }\nLABEL_92:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142b6c458*/\n  }\nLABEL_50:\n  sub_1500BAE10(v23); /*0x142b6c1d2*/\nLABEL_51:\n  *(_QWORD *)(a1 + 352) = 0; /*0x142b6c1d7*/\n  *(_QWORD *)(a1 + 360) = 15; /*0x142b6c1e2*/\n  *(_BYTE *)(a1 + 336) = 0; /*0x142b6c1ed*/\n  v24 = *(volatile signed __int32 **)(a1 + 312); /*0x142b6c1f7*/\n  *(_OWORD *)(a1 + 304) = 0; /*0x142b6c1fe*/\n  if ( v24 ) /*0x142b6c208*/\n  {\n    if ( !_InterlockedDecrement(v24 + 2) ) /*0x142b6c20a*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v24)(v24); /*0x142b6c219*/\n      if ( !_InterlockedDecrement(v24 + 3) ) /*0x142b6c21f*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v24 + 8LL))(v24); /*0x142b6c22f*/\n    }\n    v25 = *(volatile signed __int32 **)(a1 + 312); /*0x142b6c235*/\n    *(_QWORD *)(a1 + 320) = 0; /*0x142b6c23c*/\n    if ( v25 ) /*0x142b6c24a*/\n    {\n      if ( !_InterlockedDecrement(v25 + 2) ) /*0x142b6c24c*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v25)(v25); /*0x142b6c25b*/\n        if ( !_InterlockedDecrement(v25 + 3) ) /*0x142b6c261*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v25 + 8LL))(v25); /*0x142b6c271*/\n      }\n    }\n  }\n  else\n  {\n    *(_QWORD *)(a1 + 320) = 0; /*0x142b6c279*/\n  }\n  v26 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 296); /*0x142b6c284*/\n  if ( v26 ) /*0x142b6c28e*/\n    (**v26)(v26, 1); /*0x142b6c29b*/\n  v27 = *(volatile signed __int32 **)(a1 + 288); /*0x142b6c2a1*/\n  if ( v27 ) /*0x142b6c2ab*/\n  {\n    if ( !_InterlockedDecrement(v27 + 2) ) /*0x142b6c2ad*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v27)(v27); /*0x142b6c2bc*/\n      if ( !_InterlockedDecrement(v27 + 3) ) /*0x142b6c2c2*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v27 + 8LL))(v27); /*0x142b6c2d2*/\n    }\n  }\n  v28 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 264); /*0x142b6c2d8*/\n  if ( v28 ) /*0x142b6c2e2*/\n    (**v28)(v28, 1); /*0x142b6c2ef*/\n  v29 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 256); /*0x142b6c2f5*/\n  if ( v29 ) /*0x142b6c2ff*/\n    (**v29)(v29, 1); /*0x142b6c30c*/\n  v30 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 248); /*0x142b6c312*/\n  if ( v30 ) /*0x142b6c31c*/\n    (**v30)(v30, 1); /*0x142b6c329*/\n  v31 = *(volatile signed __int32 **)(a1 + 240); /*0x142b6c32f*/\n  if ( v31 ) /*0x142b6c339*/\n  {\n    if ( !_InterlockedDecrement(v31 + 2) ) /*0x142b6c33b*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v31)(v31); /*0x142b6c34a*/\n      if ( !_InterlockedDecrement(v31 + 3) ) /*0x142b6c350*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v31 + 8LL))(v31); /*0x142b6c360*/\n    }\n  }\n  v32 = *(volatile signed __int32 **)(a1 + 224); /*0x142b6c366*/\n  if ( v32 ) /*0x142b6c370*/\n  {\n    if ( !_InterlockedDecrement(v32 + 2) ) /*0x142b6c372*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v32)(v32); /*0x142b6c381*/\n      if ( !_InterlockedDecrement(v32 + 3) ) /*0x142b6c387*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v32 + 8LL))(v32); /*0x142b6c397*/\n    }\n  }\n  sub_142B8CEC0(a1 + 192); /*0x142b6c3a4*/\n  v33 = *(volatile signed __int32 **)(a1 + 96); /*0x142b6c3ac*/\n  *(_OWORD *)(a1 + 88) = 0; /*0x142b6c3b0*/\n  if ( v33 ) /*0x142b6c3b7*/\n  {\n    if ( !_InterlockedDecrement(v33 + 2) ) /*0x142b6c3b9*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v33)(v33); /*0x142b6c3c8*/\n      if ( !_InterlockedDecrement(v33 + 3) ) /*0x142b6c3ce*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v33 + 8LL))(v33); /*0x142b6c3de*/\n    }\n    v34 = *(volatile signed __int32 **)(a1 + 96); /*0x142b6c3e4*/\n    *(_QWORD *)(a1 + 104) = 0; /*0x142b6c3e8*/\n    if ( v34 ) /*0x142b6c3f3*/\n    {\n      if ( !_InterlockedDecrement(v34 + 2) ) /*0x142b6c3f5*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v34)(v34); /*0x142b6c404*/\n        if ( !_InterlockedDecrement(v34 + 3) ) /*0x142b6c40a*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v34 + 8LL))(v34); /*0x142b6c41a*/\n      }\n    }\n  }\n  else\n  {\n    *(_QWORD *)(a1 + 104) = 0; /*0x142b6c422*/\n  }\n  *(_QWORD *)(a1 + 8) = &off_150281AD0; /*0x142b6c431*/\n  result = *(_QWORD *)(a1 + 24); /*0x142b6c435*/\n  if ( result ) /*0x142b6c43c*/\n    return (*(__int64 (__fastcall **)(__int64))(result + 8))(a1 + 24); /*0x142b6c449*/\n  return result; /*0x142b6c450*/\n}",
      "refs": [
        {
          "addr": "0x1503bc140",
          "name": "off_1503BC140"
        },
        {
          "addr": "0x1503bc160",
          "name": "off_1503BC160"
        },
        {
          "addr": "0x1500bae10",
          "name": "sub_1500BAE10"
        },
        {
          "addr": "0x150270dc0",
          "name": "off_150270DC0"
        },
        {
          "addr": "0x1408bbf70",
          "name": "j__Thrd_yield"
        },
        {
          "addr": "0x141107c80",
          "name": "sub_141107C80"
        },
        {
          "addr": "0x150286938",
          "name": "off_150286938"
        },
        {
          "addr": "0x150cce8d0",
          "name": "_invoke_watson"
        },
        {
          "addr": "0x142b8cec0",
          "name": "sub_142B8CEC0"
        },
        {
          "addr": "0x150281ad0",
          "name": "off_150281AD0"
        }
      ]
    }
  ]
}
```
