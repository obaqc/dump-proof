# Provider pointer usage investigation

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x14794BC20",
  "code": "// Hidden C++ exception states: #wind=4\n__int64 __fastcall sub_14794BC20(__int64 a1)\n{\n  __int64 v2; // rax\n  __int64 v3; // rdi\n  __int64 v4; // rax\n  __int64 v5; // rax\n  __int64 v6; // rax\n  __int64 v7; // rdi\n  __int64 v8; // rax\n  volatile signed __int32 *v9; // rcx\n  __int64 v10; // rax\n  volatile signed __int32 *v11; // rdi\n  volatile signed __int32 *v12; // rdi\n  __int64 v13; // rax\n  __int64 v14; // rax\n  __int64 v15; // rdi\n  __int64 v16; // rdx\n  _BYTE *v17; // rax\n  __int64 v18; // rcx\n  __int64 v19; // rax\n  __int64 *v20; // rdi\n  char v21; // al\n  __int64 v22; // rcx\n  __int64 v23; // rdi\n  volatile signed __int32 *v24; // rcx\n  __int64 v25; // rax\n  __int64 v26; // rcx\n  volatile signed __int32 *v27; // rdi\n  __int64 v28; // rbx\n  char v29; // r15\n  __int16 v30; // r14\n  unsigned int v31; // eax\n  __int64 result; // rax\n  __int128 v33; // [rsp+28h] [rbp-58h] BYREF\n  __int64 v34; // [rsp+38h] [rbp-48h]\n  __int128 *v35; // [rsp+60h] [rbp-20h] BYREF\n  char v36; // [rsp+A0h] [rbp+20h]\n  char v37; // [rsp+210h] [rbp+190h]\n  int v38; // [rsp+21Ch] [rbp+19Ch] BYREF\n  __int64 v39; // [rsp+220h] [rbp+1A0h]\n\n  v39 = -2; /*0x14794bc37*/\n  v2 = *(_QWORD *)(*(_QWORD *)(a1 + 480) + 216LL); /*0x14794bc4c*/\n  if ( v2 ) /*0x14794bc56*/\n  {\n    v3 = *(_QWORD *)(v2 + 16); /*0x14794bc58*/\n    v4 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 512LL))(a1); /*0x14794bc69*/\n    sub_1426CD9F0(v3, v4, 0); /*0x14794bc78*/\n  }\n  if ( *(_QWORD *)(a1 + 640) && (*(_DWORD *)(a1 + 648) & 0x3FFFF) != 0x3FFFF ) /*0x14794bc9b*/\n  {\n    if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1) ) /*0x14794bcae*/\n    {\n      (*(void (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 464) + 56LL))(*(_QWORD *)(a1 + 464)); /*0x14794bcc6*/\n      v5 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 512LL))(a1); /*0x14794bcd9*/\n      (*(void (__fastcall **)(__int64))(*(_QWORD *)v5 + 2360LL))(v5); /*0x14794bcef*/\n    }\n    else\n    {\n      v38 = 30; /*0x14794bcf7*/\n      sub_142B96100(&v33, &v38, &Src, qword_1502745A0); /*0x14794bd1d*/\n      (*(void (__fastcall **)(_QWORD, __int128 *))(**(_QWORD **)(a1 + 512) + 16LL))(*(_QWORD *)(a1 + 512), &v33); /*0x14794bd33*/\n      *(_QWORD *)&v33 = off_15047C650; /*0x14794bd41*/\n      sub_1443B0640(v36 + 1LL, &v38, &v35); /*0x14794bd58*/\n    }\n    v6 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1144LL))(a1); /*0x14794bd6a*/\n    if ( v6 ) /*0x14794bd73*/\n    {\n      v7 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v6 + 1392LL))(v6); /*0x14794bd8b*/\n      v8 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 104LL))(a1); /*0x14794bd98*/\n      sub_1475AC030(v8, v7, 0); /*0x14794bda7*/\n    }\n    v9 = *(volatile signed __int32 **)(a1 + 640); /*0x14794bdaf*/\n    *(_OWORD *)(a1 + 632) = 0; /*0x14794bdb6*/\n    if ( v9 && !_InterlockedDecrement(v9 + 3) ) /*0x14794bdc2*/\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v9 + 8LL))(v9); /*0x14794bdcf*/\n    *(_DWORD *)(a1 + 648) = -1; /*0x14794bdd5*/\n    v10 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 2184LL))(a1); /*0x14794bdec*/\n    sub_1413B89C0(v10); /*0x14794bdf5*/\n    (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)a1 + 1520LL))(a1, &v33); /*0x14794be0b*/\n    if ( (_QWORD)v33 ) /*0x14794be18*/\n    {\n      if ( *(_BYTE *)v33 ) /*0x14794be1e*/\n      {\nLABEL_16:\n        sub_141C116D0(v34); /*0x14794be30*/\n        v11 = *((volatile signed __int32 **)&v33 + 1); /*0x14794be3d*/\n        v33 = 0; /*0x14794be41*/\n        if ( v11 ) /*0x14794be48*/\n        {\n          if ( !_InterlockedDecrement(v11 + 2) ) /*0x14794be4a*/\n          {\n            (**(void (__fastcall ***)(volatile signed __int32 *))v11)(v11); /*0x14794be59*/\n            if ( !_InterlockedDecrement(v11 + 3) ) /*0x14794be5f*/\n              (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v11 + 8LL))(v11); /*0x14794be6f*/\n          }\n          v12 = *((volatile signed __int32 **)&v33 + 1); /*0x14794be75*/\n          v34 = 0; /*0x14794be79*/\n          if ( *((_QWORD *)&v33 + 1) ) /*0x14794be84*/\n          {\n            if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v33 + 1) + 8LL)) ) /*0x14794be86*/\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v12)(v12); /*0x14794be95*/\n              if ( !_InterlockedDecrement(v12 + 3) ) /*0x14794be9b*/\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v12 + 8LL))(v12); /*0x14794beab*/\n            }\n          }\n        }\n        v13 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 512LL))(a1); /*0x14794bebe*/\n        (*(void (__fastcall **)(__int64))(*(_QWORD *)v13 + 112LL))(v13); /*0x14794bed1*/\n        goto LABEL_25; /*0x14794bed1*/\n      }\n    }\n    else\n    {\n      *(_DWORD *)qword_153959138 = -559038242; /*0x14794c0e3*/\n      if ( *(_BYTE *)v33 ) /*0x14794c0ed*/\n        goto LABEL_16; /*0x14794c0f0*/\n    }\n    *(_DWORD *)qword_153959140 = -559038242; /*0x14794be2a*/\n    goto LABEL_16; /*0x14794be2a*/\n  }\nLABEL_25:\n  (*(void (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1); /*0x14794bed7*/\n  v14 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1144LL))(a1); /*0x14794bef7*/\n  if ( v14 ) /*0x14794bf00*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v14 + 3152LL))(v14); /*0x14794bf12*/\n  v15 = *(_QWORD *)(a1 + 480); /*0x14794bf1b*/\n  if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1) ) /*0x14794bf2c*/\n    v16 = (*(unsigned int (__fastcall **)(__int64))(*(_QWORD *)(*(_QWORD *)(a1 + 464) + 32LL) + 24LL))(*(_QWORD *)(a1 + 464) + 32LL); /*0x14794bf4f*/\n  else\n    v16 = 0; /*0x14794bf53*/\n  sub_141E2F120(v15, v16); /*0x14794bf58*/\n  v17 = *(_BYTE **)(a1 + 2872); /*0x14794bf5d*/\n  if ( v17 ) /*0x14794bf67*/\n  {\n    if ( *v17 ) /*0x14794bf69*/\n      goto LABEL_33; /*0x14794bf6c*/\n    goto LABEL_32; /*0x14794bf6c*/\n  }\n  *(_DWORD *)qword_153959D90 = -559038242; /*0x14794bfec*/\n  if ( !**(_BYTE **)(a1 + 2872) ) /*0x14794bffc*/\nLABEL_32:\n    *(_DWORD *)qword_153959D98 = -559038242; /*0x14794bf6e*/\nLABEL_33:\n  v18 = *(_QWORD *)(a1 + 2888); /*0x14794bf7b*/\n  *(_QWORD *)&v33 = off_150288930; /*0x14794bf89*/\n  *((_QWORD *)&v33 + 1) = a1; /*0x14794bf8d*/\n  v35 = &v33; /*0x14794bf95*/\n  sub_140CA33F0(v18); /*0x14794bf99*/\n  v19 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 2696LL))(a1); /*0x14794bfab*/\n  if ( v19 ) /*0x14794bfb4*/\n  {\n    v20 = (__int64 *)v19; /*0x14794bfb6*/\n    v21 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1); /*0x14794bfc6*/\n    v22 = *v20; /*0x14794bfcc*/\n    if ( v21 ) /*0x14794bfd1*/\n      (*(void (__fastcall **)(__int64 *, __int64))(v22 + 32))(v20, a1); /*0x14794bfdd*/\n    else\n      (*(void (__fastcall **)(__int64 *))(v22 + 40))(v20); /*0x14794c00e*/\n  }\n  v23 = *(_QWORD *)(a1 + 1776); /*0x14794c014*/\n  if ( v23 ) /*0x14794c01e*/\n  {\n    sub_140D138A0(v23 + 464); /*0x14794c027*/\n    v24 = *(volatile signed __int32 **)(v23 + 456); /*0x14794c02f*/\n    *(_OWORD *)(v23 + 448) = 0; /*0x14794c036*/\n    if ( v24 ) /*0x14794c040*/\n    {\n      if ( !_InterlockedDecrement(v24 + 3) ) /*0x14794c042*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v24 + 8LL))(v24); /*0x14794c04f*/\n    }\n  }\n  v37 = 0; /*0x14794c055*/\n  if ( *(_BYTE *)(a1 + 3488) == 1 ) /*0x14794c063*/\n  {\n    sub_142114A90(&v33, a1 + 3000); /*0x14794c070*/\n    v37 = 1; /*0x14794c076*/\n  }\n  if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1) /*0x14794c0a6*/\n    && (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 480LL))(a1) )\n  {\n    v25 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 472LL))(a1); /*0x14794c0c2*/\n    v26 = *(_QWORD *)(v25 + 112); /*0x14794c0c9*/\n    if ( v26 ) /*0x14794c0d0*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v26 + 8)); /*0x14794c0d2*/\n      v27 = *(volatile signed __int32 **)(v25 + 112); /*0x14794c0d6*/\n    }\n    else\n    {\n      v27 = nullptr; /*0x14794c0fb*/\n    }\n    v28 = *(_QWORD *)(v25 + 104); /*0x14794c0fd*/\n    if ( v28 ) /*0x14794c104*/\n    {\n      v29 = v37; /*0x14794c106*/\n      v30 = v33; /*0x14794c10e*/\n      if ( *(_BYTE *)(v28 + 760) == 1 ) /*0x14794c11a*/\n      {\n        sub_140A41B10(v28 + 200); /*0x14794c123*/\n        *(_BYTE *)(v28 + 760) = 0; /*0x14794c128*/\n      }\n      if ( v29 ) /*0x14794c132*/\n      {\n        if ( *(_BYTE *)(v28 + 770) ) /*0x14794c134*/\n        {\n          if ( *(_WORD *)(v28 + 768) == v30 ) /*0x14794c145*/\n          {\n            *(_BYTE *)(v28 + 770) = 0; /*0x14794c147*/\n            if ( *(_BYTE *)(v28 + 1336) == 1 ) /*0x14794c155*/\n            {\n              sub_140A41B10(v28 + 776); /*0x14794c15e*/\n              *(_BYTE *)(v28 + 1336) = 0; /*0x14794c163*/\n            }\n          }\n        }\n      }\n    }\n    if ( v27 ) /*0x14794c16d*/\n    {\n      if ( !_InterlockedDecrement(v27 + 2) ) /*0x14794c16f*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v27)(v27); /*0x14794c17e*/\n        if ( !_InterlockedDecrement(v27 + 3) ) /*0x14794c184*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v27 + 8LL))(v27); /*0x14794c194*/\n      }\n    }\n  }\n  v31 = sub_147948F80(a1); /*0x14794c19e*/\n  result = sub_1420E98C0(a1 + 2992, v31); /*0x14794c1b0*/\n  if ( v37 == 1 ) /*0x14794c1bd*/\n    return sub_140AC1670(&v33); /*0x14794c1c3*/\n  return result; /*0x14794c1c9*/\n}",
  "refs": [
    {
      "addr": "0x1426cd9f0",
      "name": "sub_1426CD9F0"
    },
    {
      "addr": "0x142b96100",
      "name": "sub_142B96100"
    },
    {
      "addr": "0x150bbc481",
      "name": "Src"
    },
    {
      "addr": "0x1502745a0",
      "name": "qword_1502745A0"
    },
    {
      "addr": "0x15047c650",
      "name": "off_15047C650"
    },
    {
      "addr": "0x1443b0640",
      "name": "sub_1443B0640"
    },
    {
      "addr": "0x1475ac030",
      "name": "sub_1475AC030"
    },
    {
      "addr": "0x1413b89c0",
      "name": "sub_1413B89C0"
    },
    {
      "addr": "0x141c116d0",
      "name": "sub_141C116D0"
    },
    {
      "addr": "0x153959138",
      "name": "qword_153959138"
    },
    {
      "addr": "0x153959140",
      "name": "qword_153959140"
    },
    {
      "addr": "0x141e2f120",
      "name": "sub_141E2F120"
    },
    {
      "addr": "0x153959d90",
      "name": "qword_153959D90"
    },
    {
      "addr": "0x153959d98",
      "name": "qword_153959D98"
    },
    {
      "addr": "0x150288930",
      "name": "off_150288930"
    },
    {
      "addr": "0x140ca33f0",
      "name": "sub_140CA33F0"
    },
    {
      "addr": "0x140d138a0",
      "name": "sub_140D138A0"
    },
    {
      "addr": "0x142114a90",
      "name": "sub_142114A90"
    },
    {
      "addr": "0x140a41b10",
      "name": "sub_140A41B10"
    },
    {
      "addr": "0x147948f80",
      "name": "sub_147948F80"
    },
    {
      "addr": "0x1420e98c0",
      "name": "sub_1420E98C0"
    },
    {
      "addr": "0x140ac1670",
      "name": "sub_140AC1670"
    }
  ]
}
```
