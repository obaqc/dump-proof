# Concrete application output caller and remaining packet assembly

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Output caller offset 0; reader offset 600; handler offset 300.

```json
{
  "serializationCaller": {
    "addr": "0x142B6B240",
    "code": "// Hidden C++ exception states: #wind=10\n__int64 __fastcall sub_142B6B240(__int64 a1, _QWORD *a2, __int64 a3)\n{\n  _QWORD *v3; // rsi\n  void (__fastcall ***v5)(_OWORD *, __int64); // rdi\n  void (__fastcall **v6)(_QWORD, _OWORD *); // rax\n  void (__fastcall **v7)(_OWORD *, __int64); // rax\n  __int64 v8; // rax\n  __int64 v9; // rax\n  __int64 v10; // rax\n  _BYTE *v11; // rcx\n  __int64 v12; // rdi\n  __int64 v13; // rax\n  __int64 v14; // rax\n  __int64 v15; // rdi\n  __int64 v16; // rcx\n  __int64 v17; // rdi\n  __int64 v18; // rcx\n  __int64 v19; // rax\n  __int64 v20; // rax\n  __int64 v21; // rsi\n  __int64 v22; // rdi\n  __int64 v23; // rbx\n  void (__fastcall ***v24)(_QWORD, __int64); // rcx\n  char v25; // al\n  __int64 v26; // r12\n  __int64 *v27; // rdi\n  __int64 *v28; // rbx\n  __int64 v29; // r14\n  __int64 v30; // rcx\n  __int64 v31; // rdx\n  signed __int32 v32; // eax\n  signed __int32 v33; // ett\n  __int64 v34; // rax\n  volatile signed __int32 *v35; // rsi\n  __int64 v36; // rcx\n  _OWORD v38[4]; // [rsp+68h] [rbp-60h] BYREF\n  char v39[16]; // [rsp+A8h] [rbp-20h] BYREF\n  __int64 v40; // [rsp+B8h] [rbp-10h]\n  __int64 v41; // [rsp+C0h] [rbp-8h]\n  __int64 v42; // [rsp+C8h] [rbp+0h]\n  __int64 v43; // [rsp+D0h] [rbp+8h]\n  __int64 v44; // [rsp+D8h] [rbp+10h]\n  __int64 v45; // [rsp+E0h] [rbp+18h]\n  __int64 v46; // [rsp+E8h] [rbp+20h]\n  __int64 v47; // [rsp+F0h] [rbp+28h]\n  __int64 v48; // [rsp+F8h] [rbp+30h]\n  __int64 v49; // [rsp+100h] [rbp+38h]\n  __int64 v50; // [rsp+108h] [rbp+40h]\n  __int64 v51; // [rsp+110h] [rbp+48h]\n  __int64 v52; // [rsp+118h] [rbp+50h]\n  __int64 v53; // [rsp+120h] [rbp+58h]\n  __int64 v54; // [rsp+128h] [rbp+60h]\n  __int64 v55; // [rsp+130h] [rbp+68h]\n  __int64 v56; // [rsp+138h] [rbp+70h]\n  __int64 v57; // [rsp+140h] [rbp+78h]\n\n  v57 = -2; /*0x142b6b260*/\n  v3 = a2; /*0x142b6b268*/\n  *(_QWORD *)a1 = &off_150277120; /*0x142b6b275*/\n  v5 = (void (__fastcall ***)(_OWORD *, __int64))(a2 + 3); /*0x142b6b278*/\n  v38[0] = 0; /*0x142b6b27f*/\n  v6 = (void (__fastcall **)(_QWORD, _OWORD *))a2[3]; /*0x142b6b283*/\n  if ( v6 ) /*0x142b6b28a*/\n  {\n    (*v6)(v5, v38); /*0x142b6b296*/\n    v7 = *v5; /*0x142b6b29c*/\n  }\n  else\n  {\n    v7 = nullptr; /*0x142b6b2a1*/\n  }\n  *v5 = nullptr; /*0x142b6b2a3*/\n  *(_QWORD *)&v38[0] = v7; /*0x142b6b2aa*/\n  *(_QWORD *)(a1 + 8) = &off_150281AD0; /*0x142b6b2b5*/\n  *(_DWORD *)(a1 + 16) = 0; /*0x142b6b2b9*/\n  *(_OWORD *)(a1 + 24) = 0; /*0x142b6b2c5*/\n  if ( v7 ) /*0x142b6b2cd*/\n  {\n    (*v7)(v38, a1 + 24); /*0x142b6b2d9*/\n    v8 = *(_QWORD *)&v38[0]; /*0x142b6b2df*/\n  }\n  else\n  {\n    v8 = 0; /*0x142b6b2e5*/\n  }\n  *(_QWORD *)&v38[0] = 0; /*0x142b6b2e7*/\n  *(_QWORD *)(a1 + 24) = v8; /*0x142b6b2ef*/\n  *(_QWORD *)a1 = off_1503BC140; /*0x142b6b2fa*/\n  *(_QWORD *)(a1 + 8) = off_1503BC160; /*0x142b6b304*/\n  *(_OWORD *)(a1 + 88) = 0; /*0x142b6b30b*/\n  v9 = v3[12]; /*0x142b6b310*/\n  if ( v9 ) /*0x142b6b317*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v9 + 8)); /*0x142b6b319*/\n    v10 = v3[12]; /*0x142b6b31d*/\n  }\n  else\n  {\n    v10 = 0; /*0x142b6b323*/\n  }\n  v11 = (_BYTE *)v3[11]; /*0x142b6b325*/\n  *(_QWORD *)(a1 + 88) = v11; /*0x142b6b329*/\n  *(_QWORD *)(a1 + 96) = v10; /*0x142b6b32d*/\n  *(_QWORD *)(a1 + 104) = v3[13]; /*0x142b6b335*/\n  if ( !v11 || !*v11 ) /*0x142b6b342*/\n    goto LABEL_46; /*0x142b6b342*/\n  v53 = a1 + 24; /*0x142b6b34b*/\n  v52 = a1 + 8; /*0x142b6b353*/\n  v42 = a1 + 88; /*0x142b6b35b*/\n  *(_DWORD *)(a1 + 112) = 0; /*0x142b6b363*/\n  *(_OWORD *)(a1 + 120) = 0; /*0x142b6b36b*/\n  *(_OWORD *)(a1 + 136) = 0; /*0x142b6b370*/\n  *(_OWORD *)(a1 + 152) = 0; /*0x142b6b378*/\n  *(_OWORD *)(a1 + 168) = 0; /*0x142b6b380*/\n  *(_QWORD *)(a1 + 184) = 0; /*0x142b6b388*/\n  Mtx_init_in_situ((_Mtx_t)(a1 + 112), 258); /*0x142b6b398*/\n  v43 = a1 + 192; /*0x142b6b3a4*/\n  v44 = a1 + 216; /*0x142b6b3af*/\n  v45 = a1 + 232; /*0x142b6b3ba*/\n  *(_OWORD *)(a1 + 224) = 0; /*0x142b6b3be*/\n  *(_OWORD *)(a1 + 208) = 0; /*0x142b6b3c6*/\n  *(_OWORD *)(a1 + 192) = 0; /*0x142b6b3ce*/\n  *(_QWORD *)(a1 + 240) = 0; /*0x142b6b3d6*/\n  v12 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 128); /*0x142b6b3fb*/\n  if ( !v12 ) /*0x142b6b401*/\n    sub_141320A60(128); /*0x142b6b94a*/\n  *(_OWORD *)(v12 + 16) = 0; /*0x142b6b40a*/\n  *(_OWORD *)(v12 + 48) = 0; /*0x142b6b40e*/\n  *(_OWORD *)(v12 + 32) = 0; /*0x142b6b412*/\n  *(_OWORD *)(v12 + 64) = 0; /*0x142b6b416*/\n  *(_OWORD *)(v12 + 80) = 0; /*0x142b6b41a*/\n  *(_OWORD *)(v12 + 96) = 0; /*0x142b6b41e*/\n  *(_OWORD *)(v12 + 112) = 0; /*0x142b6b422*/\n  *(_QWORD *)(v12 + 8) = v12 + 8; /*0x142b6b42a*/\n  *(_QWORD *)(v12 + 16) = v12 + 8; /*0x142b6b42e*/\n  *(_QWORD *)v12 = &off_1502867F0; /*0x142b6b439*/\n  *(_OWORD *)(v12 + 40) = 0; /*0x142b6b440*/\n  *(_OWORD *)(v12 + 56) = 0; /*0x142b6b444*/\n  *(_OWORD *)(v12 + 72) = 0; /*0x142b6b448*/\n  *(_OWORD *)(v12 + 88) = 0; /*0x142b6b44c*/\n  *(_QWORD *)(v12 + 104) = 0; /*0x142b6b450*/\n  Mtx_init_in_situ((_Mtx_t)(v12 + 32), 2); /*0x142b6b460*/\n  *(_QWORD *)(v12 + 112) = 0; /*0x142b6b465*/\n  *(_QWORD *)v12 = off_15026EF60; /*0x142b6b474*/\n  *(_QWORD *)(v12 + 120) = &off_15026EF70; /*0x142b6b47e*/\n  *(_QWORD *)(a1 + 248) = v12; /*0x142b6b482*/\n  v13 = v3[1]; /*0x142b6b489*/\n  v3[1] = 0; /*0x142b6b48d*/\n  *(_QWORD *)(a1 + 256) = v13; /*0x142b6b495*/\n  v14 = v3[2]; /*0x142b6b49c*/\n  v3[2] = 0; /*0x142b6b4a0*/\n  *(_QWORD *)(a1 + 264) = v14; /*0x142b6b4a8*/\n  v46 = a1 + 280; /*0x142b6b4b6*/\n  v47 = a1 + 304; /*0x142b6b4c1*/\n  *(_OWORD *)(a1 + 272) = 0; /*0x142b6b4c5*/\n  *(_OWORD *)(a1 + 288) = 0; /*0x142b6b4cd*/\n  *(_OWORD *)(a1 + 304) = 0; /*0x142b6b4d5*/\n  *(_QWORD *)(a1 + 320) = 0; /*0x142b6b4dd*/\n  *(_QWORD *)(a1 + 328) = *v3; /*0x142b6b4eb*/\n  v48 = a1 + 336; /*0x142b6b4f9*/\n  *(_OWORD *)(a1 + 336) = 0; /*0x142b6b4fd*/\n  *(_QWORD *)(a1 + 352) = 0; /*0x142b6b505*/\n  *(_QWORD *)(a1 + 360) = 15; /*0x142b6b510*/\n  *(_OWORD *)(a1 + 368) = 0; /*0x142b6b522*/\n  *(_QWORD *)(a1 + 384) = 0; /*0x142b6b52a*/\n  *(_QWORD *)(a1 + 392) = 15; /*0x142b6b535*/\n  v50 = a1 + 400; /*0x142b6b547*/\n  *(_OWORD *)(a1 + 408) = 0; /*0x142b6b54b*/\n  *(_QWORD *)(a1 + 424) = 0; /*0x142b6b553*/\n  *(_QWORD *)(a1 + 432) = 15; /*0x142b6b55e*/\n  *(_QWORD *)(a1 + 440) = a1 + 368; /*0x142b6b569*/\n  *(_OWORD *)(a1 + 448) = 0; /*0x142b6b570*/\n  *(_BYTE *)(a1 + 464) = 0; /*0x142b6b578*/\n  *(_QWORD *)(a1 + 400) = &off_15031CD20; /*0x142b6b587*/\n  v49 = a1 + 368; /*0x142b6b58e*/\n  *(_QWORD *)(a1 + 472) = a1 + 368; /*0x142b6b592*/\n  v51 = a1 + 480; /*0x142b6b5a0*/\n  *(_OWORD *)(a1 + 480) = 0; /*0x142b6b5a4*/\n  *(_OWORD *)(a1 + 496) = 0; /*0x142b6b5ac*/\n  *(_BYTE *)(a1 + 512) = 1; /*0x142b6b5b4*/\n  *(_QWORD *)(a1 + 520) = 0; /*0x142b6b5bc*/\n  *(_BYTE *)(a1 + 528) = 1; /*0x142b6b5c7*/\n  *(_DWORD *)(a1 + 548) = *((_DWORD *)v3 + 32); /*0x142b6b5d5*/\n  *(_OWORD *)(a1 + 532) = *((_OWORD *)v3 + 7); /*0x142b6b5e0*/\n  v56 = a1; /*0x142b6b5e8*/\n  *(_BYTE *)(a1 + 552) = 0; /*0x142b6b5ec*/\n  v15 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 128); /*0x142b6b60e*/\n  if ( !v15 ) /*0x142b6b614*/\n    sub_141320A60(128); /*0x142b6b95a*/\n  *(_OWORD *)(v15 + 80) = 0; /*0x142b6b61e*/\n  *(_OWORD *)(v15 + 112) = 0; /*0x142b6b622*/\n  *(_OWORD *)(v15 + 96) = 0; /*0x142b6b626*/\n  *(_OWORD *)(v15 + 64) = 0; /*0x142b6b62a*/\n  *(_OWORD *)(v15 + 48) = 0; /*0x142b6b62e*/\n  *(_OWORD *)(v15 + 32) = 0; /*0x142b6b632*/\n  *(_OWORD *)(v15 + 16) = 0; /*0x142b6b636*/\n  *(_OWORD *)v15 = 0; /*0x142b6b63a*/\n  *(_DWORD *)(v15 + 88) = 1063256064; /*0x142b6b63d*/\n  v54 = v15 + 24; /*0x142b6b649*/\n  v55 = v15; /*0x142b6b64d*/\n  sub_14092ADE0(v15 + 24, 8); /*0x142b6b651*/\n  v16 = v55; /*0x142b6b657*/\n  *(_OWORD *)(v55 + 96) = 0; /*0x142b6b65b*/\n  *(_QWORD *)(v16 + 112) = 0; /*0x142b6b65f*/\n  *(_BYTE *)(v16 + 121) = 0; /*0x142b6b667*/\n  *(_QWORD *)v16 = &off_150270BF0; /*0x142b6b672*/\n  v17 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x142b6b68f*/\n  if ( !v17 ) /*0x142b6b695*/\n    sub_141320A60(24); /*0x142b6b96a*/\n  *(_QWORD *)(v17 + 8) = 0x100000001LL; /*0x142b6b6a5*/\n  *(_QWORD *)v17 = off_150270C00; /*0x142b6b6b0*/\n  *(_BYTE *)(v17 + 16) = 1; /*0x142b6b6ba*/\n  a2 = (_QWORD *)v55; /*0x142b6b6be*/\n  *(_QWORD *)(v55 + 8) = v17 + 16; /*0x142b6b6c2*/\n  a2[2] = v17; /*0x142b6b6c6*/\n  *a2 = off_1502746F0; /*0x142b6b6d1*/\n  v18 = v56; /*0x142b6b6d4*/\n  *(_QWORD *)(v56 + 560) = a2; /*0x142b6b6d8*/\n  v19 = v3[17]; /*0x142b6b6df*/\n  if ( v19 ) /*0x142b6b6e9*/\n  {\n    v3[17] = 0; /*0x142b6b6eb*/\n    *(_QWORD *)(v18 + 568) = v19; /*0x142b6b6f6*/\n    goto LABEL_22; /*0x142b6b6fd*/\n  }\n  if ( dword_153A07C88 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b6b71e*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_153A07C88); /*0x142b6b98c*/\n    if ( dword_153A07C88 == -1 ) /*0x142b6b998*/\n    {\n      qword_153A07C78 = (__int64)sub_143F09020; /*0x142b6b9a5*/\n      qword_153A07C80 = (__int64)sub_143F09090; /*0x142b6b9b3*/\n      qword_153A07C68 = (__int64 (__fastcall *)(_QWORD))sub_143F08B70; /*0x142b6b9c1*/\n      qword_153A07C70 = (__int64)sub_143F08D50; /*0x142b6b9cf*/\n      Init_thread_footer(&dword_153A07C88); /*0x142b6b9dd*/\n    }\n  }\n  v20 = qword_153A07C68(0); /*0x142b6b72d*/\n  v11 = (_BYTE *)v56; /*0x142b6b734*/\n  *(_QWORD *)(v56 + 568) = v20; /*0x142b6b738*/\n  if ( !v20 ) /*0x142b6b742*/\nLABEL_46:\n    sub_1408ADBD0(v11, a2, a3); /*0x142b6b93f*/\nLABEL_22:\n  LOBYTE(a2) = 44; /*0x142b6b748*/\n  LOBYTE(v55) = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), _QWORD *))(*off_1538E3C00)[2])(off_1538E3C00, a2); /*0x142b6b75e*/\n  sub_14A0C2730(*(_QWORD *)(v56 + 560)); /*0x142b6b76c*/\n  v21 = *v3; /*0x142b6b772*/\n  v22 = *(_QWORD *)(v21 + 88); /*0x142b6b775*/\n  v23 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 336); /*0x142b6b793*/\n  if ( !v23 ) /*0x142b6b799*/\n    sub_141320A60(336); /*0x142b6b97a*/\n  v40 = 15; /*0x142b6b79f*/\n  v41 = 15; /*0x142b6b7a7*/\n  strcpy(v39, \"Packet Receiver\"); /*0x142b6b7b9*/\n  v54 = v23; /*0x142b6b7dc*/\n  sub_141109CE0(v23, v22, v21, v39); /*0x142b6b7e0*/\n  v24 = *(void (__fastcall ****)(_QWORD, __int64))(v56 + 296); /*0x142b6b7ea*/\n  *(_QWORD *)(v56 + 296) = v54; /*0x142b6b7f5*/\n  if ( v24 ) /*0x142b6b7ff*/\n    (**v24)(v24, 1); /*0x142b6b80c*/\n  if ( !*(_QWORD *)v53 || (v25 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v53 + 16LL))(v53), v26 = v56, !v25) ) /*0x142b6b82f*/\n  {\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v52 + 8LL))(v52); /*0x142b6b83c*/\n    v26 = v56; /*0x142b6b843*/\n    *(_DWORD *)(v56 + 16) = 2; /*0x142b6b847*/\n  }\n  v27 = *(__int64 **)(v26 + 192); /*0x142b6b850*/\n  v28 = *(__int64 **)(v26 + 200); /*0x142b6b858*/\n  if ( v27 != v28 ) /*0x142b6b863*/\n  {\n    v29 = (unsigned int)(*(_DWORD *)(v26 + 548) - 2); /*0x142b6b871*/\n    do /*0x142b6b887*/\n    {\n      v30 = *v27; /*0x142b6b88d*/\n      v31 = *(_QWORD *)(*v27 + 256); /*0x142b6b890*/\n      if ( v31 ) /*0x142b6b89a*/\n      {\n        v32 = *(_DWORD *)(v31 + 8); /*0x142b6b89c*/\n        while ( v32 ) /*0x142b6b8a2*/\n        {\n          v33 = v32; /*0x142b6b8a8*/\n          v32 = _InterlockedCompareExchange((volatile signed __int32 *)(v31 + 8), v32 + 1, v32); /*0x142b6b8a8*/\n          if ( v33 == v32 ) /*0x142b6b8ae*/\n          {\n            v34 = *(_QWORD *)(v30 + 248); /*0x142b6b8b0*/\n            v35 = *(volatile signed __int32 **)(v30 + 256); /*0x142b6b8b7*/\n            if ( v34 ) /*0x142b6b8c1*/\n            {\n              if ( (unsigned int)v29 > 3 ) /*0x142b6b8c7*/\n                v36 = 0; /*0x142b6b8cf*/\n              else\n                v36 = qword_1503105A8[v29]; /*0x142b6b8c9*/\n              *(_QWORD *)(v34 + 24) = v36; /*0x142b6b8d1*/\n            }\n            if ( v35 ) /*0x142b6b8d8*/\n            {\n              if ( !_InterlockedDecrement(v35 + 2) ) /*0x142b6b8da*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v35)(v35); /*0x142b6b8e9*/\n                if ( !_InterlockedDecrement(v35 + 3) ) /*0x142b6b8ef*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v35 + 8LL))(v35); /*0x142b6b8ff*/\n              }\n            }\n            break; /*0x142b6b905*/\n          }\n        }\n      }\n      ++v27; /*0x142b6b880*/\n    }\n    while ( v27 != v28 ); /*0x142b6b887*/\n  }\n  ((void (__fastcall *)(__int64 (__fastcall ***)(), _QWORD))(*off_1538E3C00)[2])(off_1538E3C00, (unsigned __int8)v55); /*0x142b6b91c*/\n  return v26; /*0x142b6b926*/\n}",
    "refs": [
      {
        "addr": "0x150277120",
        "name": "off_150277120"
      },
      {
        "addr": "0x150281ad0",
        "name": "off_150281AD0"
      },
      {
        "addr": "0x1503bc140",
        "name": "off_1503BC140"
      },
      {
        "addr": "0x1503bc160",
        "name": "off_1503BC160"
      },
      {
        "addr": "0x1500ca900",
        "name": "_Mtx_init_in_situ"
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
        "addr": "0x1502867f0",
        "name": "off_1502867F0"
      },
      {
        "addr": "0x15026ef60",
        "name": "off_15026EF60"
      },
      {
        "addr": "0x15026ef70",
        "name": "off_15026EF70"
      },
      {
        "addr": "0x15031cd20",
        "name": "off_15031CD20"
      },
      {
        "addr": "0x14092ade0",
        "name": "sub_14092ADE0"
      },
      {
        "addr": "0x150270bf0",
        "name": "off_150270BF0"
      },
      {
        "addr": "0x150270c00",
        "name": "off_150270C00"
      },
      {
        "addr": "0x1502746f0",
        "name": "off_1502746F0"
      },
      {
        "addr": "0x1500be3c0",
        "name": "sub_1500BE3C0"
      },
      {
        "addr": "0x153a07c88",
        "name": "dword_153A07C88"
      },
      {
        "addr": "0x153a07c78",
        "name": "qword_153A07C78"
      },
      {
        "addr": "0x143f09020",
        "name": "sub_143F09020"
      },
      {
        "addr": "0x153a07c80",
        "name": "qword_153A07C80"
      },
      {
        "addr": "0x143f09090",
        "name": "sub_143F09090"
      },
      {
        "addr": "0x153a07c68",
        "name": "qword_153A07C68"
      },
      {
        "addr": "0x143f08b70",
        "name": "sub_143F08B70"
      },
      {
        "addr": "0x153a07c70",
        "name": "qword_153A07C70"
      },
      {
        "addr": "0x143f08d50",
        "name": "sub_143F08D50"
      },
      {
        "addr": "0x1500be480",
        "name": "_Init_thread_footer"
      },
      {
        "addr": "0x153910ee8",
        "name": "TlsIndex"
      },
      {
        "addr": "0x1408adbd0",
        "name": "sub_1408ADBD0"
      },
      {
        "addr": "0x1538e3c00",
        "name": "off_1538E3C00"
      },
      {
        "addr": "0x14a0c2730",
        "name": "sub_14A0C2730"
      },
      {
        "addr": "0x141109ce0",
        "name": "sub_141109CE0"
      },
      {
        "addr": "0x1503105a8",
        "name": "qword_1503105A8"
      }
    ]
  },
  "callerAssembly": {
    "addr": "0x142B6B240",
    "asm": {
      "name": "sub_142B6B240",
      "start_ea": "0x142b6b240",
      "segment": ".text",
      "lines": [
        {
          "addr": "142b6b240",
          "instruction": "push rbp",
          "label": "sub_142B6B240"
        },
        {
          "addr": "142b6b241",
          "instruction": "push r15"
        },
        {
          "addr": "142b6b243",
          "instruction": "push r14"
        },
        {
          "addr": "142b6b245",
          "instruction": "push r12"
        },
        {
          "addr": "142b6b247",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6b248",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6b249",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6b24a",
          "instruction": "sub rsp, 110h"
        },
        {
          "addr": "142b6b251",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "142b6b259",
          "instruction": "movaps [rbp+0C0h+var_40], xmm6"
        },
        {
          "addr": "142b6b260",
          "instruction": "mov [rbp+0C0h+var_48], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "142b6b268",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "142b6b26b",
          "instruction": "mov r14, rcx"
        },
        {
          "addr": "142b6b26e",
          "instruction": "lea rax, off_150277120",
          "refs": [
            {
              "addr": "0x150277120",
              "name": "off_150277120"
            }
          ]
        },
        {
          "addr": "142b6b275",
          "instruction": "mov [rcx], rax"
        },
        {
          "addr": "142b6b278",
          "instruction": "lea rdi, [rdx+18h]"
        },
        {
          "addr": "142b6b27c",
          "instruction": "xorps xmm6, xmm6"
        },
        {
          "addr": "142b6b27f",
          "instruction": "movaps [rbp+0C0h+var_120], xmm6"
        },
        {
          "addr": "142b6b283",
          "instruction": "mov rax, [rdx+18h]"
        },
        {
          "addr": "142b6b287",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b28a",
          "instruction": "jz short loc_142B6B2A1",
          "refs": [
            {
              "addr": "0x142b6b2a1",
              "name": "loc_142B6B2A1"
            }
          ]
        },
        {
          "addr": "142b6b28c",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6b28f",
          "instruction": "lea rdx, [rbp+0C0h+var_120]"
        },
        {
          "addr": "142b6b293",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "142b6b296",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b29c",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "142b6b29f",
          "instruction": "jmp short loc_142B6B2A3",
          "refs": [
            {
              "addr": "0x142b6b2a3",
              "name": "loc_142B6B2A3"
            }
          ]
        },
        {
          "addr": "142b6b2a1",
          "instruction": "xor eax, eax",
          "label": "loc_142B6B2A1"
        },
        {
          "addr": "142b6b2a3",
          "instruction": "mov qword ptr [rdi], 0",
          "label": "loc_142B6B2A3"
        },
        {
          "addr": "142b6b2aa",
          "instruction": "mov qword ptr [rbp+0C0h+var_120], rax"
        },
        {
          "addr": "142b6b2ae",
          "instruction": "lea rcx, off_150281AD0",
          "refs": [
            {
              "addr": "0x150281ad0",
              "name": "off_150281AD0"
            }
          ]
        },
        {
          "addr": "142b6b2b5",
          "instruction": "mov [r14+8], rcx"
        },
        {
          "addr": "142b6b2b9",
          "instruction": "mov dword ptr [r14+10h], 0"
        },
        {
          "addr": "142b6b2c1",
          "instruction": "lea rdi, [r14+18h]"
        },
        {
          "addr": "142b6b2c5",
          "instruction": "movups xmmword ptr [r14+18h], xmm6"
        },
        {
          "addr": "142b6b2ca",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b2cd",
          "instruction": "jz short loc_142B6B2E5",
          "refs": [
            {
              "addr": "0x142b6b2e5",
              "name": "loc_142B6B2E5"
            }
          ]
        },
        {
          "addr": "142b6b2cf",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6b2d2",
          "instruction": "lea rcx, [rbp+0C0h+var_120]"
        },
        {
          "addr": "142b6b2d6",
          "instruction": "mov rdx, rdi"
        },
        {
          "addr": "142b6b2d9",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b2df",
          "instruction": "mov rax, qword ptr [rbp+0C0h+var_120]"
        },
        {
          "addr": "142b6b2e3",
          "instruction": "jmp short loc_142B6B2E7",
          "refs": [
            {
              "addr": "0x142b6b2e7",
              "name": "loc_142B6B2E7"
            }
          ]
        },
        {
          "addr": "142b6b2e5",
          "instruction": "xor eax, eax",
          "label": "loc_142B6B2E5"
        },
        {
          "addr": "142b6b2e7",
          "instruction": "mov qword ptr [rbp+0C0h+var_120], 0",
          "label": "loc_142B6B2E7"
        },
        {
          "addr": "142b6b2ef",
          "instruction": "mov [r14+18h], rax"
        },
        {
          "addr": "142b6b2f3",
          "instruction": "lea rax, off_1503BC140",
          "refs": [
            {
              "addr": "0x1503bc140",
              "name": "off_1503BC140"
            }
          ]
        },
        {
          "addr": "142b6b2fa",
          "instruction": "mov [r14], rax"
        },
        {
          "addr": "142b6b2fd",
          "instruction": "lea rax, off_1503BC160",
          "refs": [
            {
              "addr": "0x1503bc160",
              "name": "off_1503BC160"
            }
          ]
        },
        {
          "addr": "142b6b304",
          "instruction": "mov [r14+8], rax"
        },
        {
          "addr": "142b6b308",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "142b6b30b",
          "instruction": "movups xmmword ptr [r14+58h], xmm0"
        },
        {
          "addr": "142b6b310",
          "instruction": "mov rax, [rsi+60h]"
        },
        {
          "addr": "142b6b314",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b317",
          "instruction": "jz short loc_142B6B323",
          "refs": [
            {
              "addr": "0x142b6b323",
              "name": "loc_142B6B323"
            }
          ]
        },
        {
          "addr": "142b6b319",
          "instruction": "lock inc dword ptr [rax+8]"
        },
        {
          "addr": "142b6b31d",
          "instruction": "mov rax, [rsi+60h]"
        },
        {
          "addr": "142b6b321",
          "instruction": "jmp short loc_142B6B325",
          "refs": [
            {
              "addr": "0x142b6b325",
              "name": "loc_142B6B325"
            }
          ]
        },
        {
          "addr": "142b6b323",
          "instruction": "xor eax, eax",
          "label": "loc_142B6B323"
        },
        {
          "addr": "142b6b325",
          "instruction": "mov rcx, [rsi+58h]",
          "label": "loc_142B6B325"
        },
        {
          "addr": "142b6b329",
          "instruction": "mov [r14+58h], rcx"
        },
        {
          "addr": "142b6b32d",
          "instruction": "mov [r14+60h], rax"
        },
        {
          "addr": "142b6b331",
          "instruction": "mov rax, [rsi+68h]"
        },
        {
          "addr": "142b6b335",
          "instruction": "mov [r14+68h], rax"
        },
        {
          "addr": "142b6b339",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6b33c",
          "instruction": "jz loc_142B6B93F",
          "refs": [
            {
              "addr": "0x142b6b93f",
              "name": "loc_142B6B93F"
            }
          ]
        },
        {
          "addr": "142b6b342",
          "instruction": "cmp byte ptr [rcx], 0"
        },
        {
          "addr": "142b6b345",
          "instruction": "jz loc_142B6B93F",
          "refs": [
            {
              "addr": "0x142b6b93f",
              "name": "loc_142B6B93F"
            }
          ]
        },
        {
          "addr": "142b6b34b",
          "instruction": "mov [rbp+0C0h+var_68], rdi"
        },
        {
          "addr": "142b6b34f",
          "instruction": "lea rax, [r14+8]"
        },
        {
          "addr": "142b6b353",
          "instruction": "mov [rbp+0C0h+var_70], rax"
        },
        {
          "addr": "142b6b357",
          "instruction": "lea rax, [r14+58h]"
        },
        {
          "addr": "142b6b35b",
          "instruction": "mov [rbp+0C0h+var_C0], rax"
        },
        {
          "addr": "142b6b35f",
          "instruction": "lea rcx, [r14+70h]; _Mtx_t",
          "comments": [
            "_Mtx_t"
          ]
        },
        {
          "addr": "142b6b363",
          "instruction": "mov dword ptr [r14+70h], 0"
        },
        {
          "addr": "142b6b36b",
          "instruction": "movups xmmword ptr [r14+78h], xmm6"
        },
        {
          "addr": "142b6b370",
          "instruction": "movups xmmword ptr [r14+88h], xmm6"
        },
        {
          "addr": "142b6b378",
          "instruction": "movups xmmword ptr [r14+98h], xmm6"
        },
        {
          "addr": "142b6b380",
          "instruction": "movups xmmword ptr [r14+0A8h], xmm6"
        },
        {
          "addr": "142b6b388",
          "instruction": "mov qword ptr [r14+0B8h], 0"
        },
        {
          "addr": "142b6b393",
          "instruction": "mov edx, 102h; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "142b6b398",
          "instruction": "call _Mtx_init_in_situ",
          "refs": [
            {
              "addr": "0x1500ca900",
              "name": "_Mtx_init_in_situ"
            }
          ]
        },
        {
          "addr": "142b6b39d",
          "instruction": "lea rax, [r14+0C0h]"
        },
        {
          "addr": "142b6b3a4",
          "instruction": "mov [rbp+0C0h+var_B8], rax"
        },
        {
          "addr": "142b6b3a8",
          "instruction": "lea rax, [r14+0D8h]"
        },
        {
          "addr": "142b6b3af",
          "instruction": "mov [rbp+0C0h+var_B0], rax"
        },
        {
          "addr": "142b6b3b3",
          "instruction": "lea rax, [r14+0E8h]"
        },
        {
          "addr": "142b6b3ba",
          "instruction": "mov [rbp+0C0h+var_A8], rax"
        },
        {
          "addr": "142b6b3be",
          "instruction": "movups xmmword ptr [r14+0E0h], xmm6"
        },
        {
          "addr": "142b6b3c6",
          "instruction": "movups xmmword ptr [r14+0D0h], xmm6"
        },
        {
          "addr": "142b6b3ce",
          "instruction": "movups xmmword ptr [r14+0C0h], xmm6"
        },
        {
          "addr": "142b6b3d6",
          "instruction": "mov qword ptr [r14+0F0h], 0"
        },
        {
          "addr": "142b6b3e1",
          "instruction": "mov rcx, cs:off_1538E3BF8",
          "refs": [
            {
              "addr": "0x1538e3bf8",
              "name": "off_1538E3BF8"
            }
          ]
        },
        {
          "addr": "142b6b3e8",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b3eb",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6b3ef",
          "instruction": "mov edx, 80h",
          "label": "loc_142B6B3EF"
        },
        {
          "addr": "142b6b3f4",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b3fa",
          "instruction": "nop"
        },
        {
          "addr": "142b6b3fb",
          "instruction": "mov rdi, rax"
        },
        {
          "addr": "142b6b3fe",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b401",
          "instruction": "jz loc_142B6B945",
          "refs": [
            {
              "addr": "0x142b6b945",
              "name": "loc_142B6B945"
            }
          ]
        },
        {
          "addr": "142b6b407",
          "instruction": "mov rbx, rdi",
          "label": "loc_142B6B407"
        },
        {
          "addr": "142b6b40a",
          "instruction": "movaps xmmword ptr [rdi+10h], xmm6"
        },
        {
          "addr": "142b6b40e",
          "instruction": "movaps xmmword ptr [rdi+30h], xmm6"
        },
        {
          "addr": "142b6b412",
          "instruction": "movaps xmmword ptr [rdi+20h], xmm6"
        },
        {
          "addr": "142b6b416",
          "instruction": "movaps xmmword ptr [rdi+40h], xmm6"
        },
        {
          "addr": "142b6b41a",
          "instruction": "movaps xmmword ptr [rdi+50h], xmm6"
        },
        {
          "addr": "142b6b41e",
          "instruction": "movaps xmmword ptr [rdi+60h], xmm6"
        },
        {
          "addr": "142b6b422",
          "instruction": "movaps xmmword ptr [rdi+70h], xmm6"
        },
        {
          "addr": "142b6b426",
          "instruction": "lea rax, [rdi+8]"
        },
        {
          "addr": "142b6b42a",
          "instruction": "mov [rdi+8], rax"
        },
        {
          "addr": "142b6b42e",
          "instruction": "mov [rdi+10h], rax"
        },
        {
          "addr": "142b6b432",
          "instruction": "lea rax, off_1502867F0",
          "refs": [
            {
              "addr": "0x1502867f0",
              "name": "off_1502867F0"
            }
          ]
        },
        {
          "addr": "142b6b439",
          "instruction": "mov [rdi], rax"
        },
        {
          "addr": "142b6b43c",
          "instruction": "add rdi, 20h ; ' '"
        },
        {
          "addr": "142b6b440",
          "instruction": "movups xmmword ptr [rbx+28h], xmm6"
        },
        {
          "addr": "142b6b444",
          "instruction": "movups xmmword ptr [rbx+38h], xmm6"
        },
        {
          "addr": "142b6b448",
          "instruction": "movups xmmword ptr [rbx+48h], xmm6"
        },
        {
          "addr": "142b6b44c",
          "instruction": "movups xmmword ptr [rbx+58h], xmm6"
        },
        {
          "addr": "142b6b450",
          "instruction": "mov qword ptr [rbx+68h], 0"
        },
        {
          "addr": "142b6b458",
          "instruction": "mov rcx, rdi; _Mtx_t",
          "comments": [
            "_Mtx_t"
          ]
        },
        {
          "addr": "142b6b45b",
          "instruction": "mov edx, 2; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "142b6b460",
          "instruction": "call _Mtx_init_in_situ",
          "refs": [
            {
              "addr": "0x1500ca900",
              "name": "_Mtx_init_in_situ"
            }
          ]
        },
        {
          "addr": "142b6b465",
          "instruction": "mov qword ptr [rbx+70h], 0"
        },
        {
          "addr": "142b6b46d",
          "instruction": "lea rax, off_15026EF60",
          "refs": [
            {
              "addr": "0x15026ef60",
              "name": "off_15026EF60"
            }
          ]
        },
        {
          "addr": "142b6b474",
          "instruction": "mov [rbx], rax"
        },
        {
          "addr": "142b6b477",
          "instruction": "lea rax, off_15026EF70",
          "refs": [
            {
              "addr": "0x15026ef70",
              "name": "off_15026EF70"
            }
          ]
        },
        {
          "addr": "142b6b47e",
          "instruction": "mov [rbx+78h], rax"
        },
        {
          "addr": "142b6b482",
          "instruction": "mov [r14+0F8h], rbx"
        },
        {
          "addr": "142b6b489",
          "instruction": "mov rax, [rsi+8]"
        },
        {
          "addr": "142b6b48d",
          "instruction": "mov qword ptr [rsi+8], 0"
        },
        {
          "addr": "142b6b495",
          "instruction": "mov [r14+100h], rax"
        },
        {
          "addr": "142b6b49c",
          "instruction": "mov rax, [rsi+10h]"
        },
        {
          "addr": "142b6b4a0",
          "instruction": "mov qword ptr [rsi+10h], 0"
        },
        {
          "addr": "142b6b4a8",
          "instruction": "mov [r14+108h], rax"
        },
        {
          "addr": "142b6b4af",
          "instruction": "lea rax, [r14+118h]"
        },
        {
          "addr": "142b6b4b6",
          "instruction": "mov [rbp+0C0h+var_A0], rax"
        },
        {
          "addr": "142b6b4ba",
          "instruction": "lea rax, [r14+130h]"
        },
        {
          "addr": "142b6b4c1",
          "instruction": "mov [rbp+0C0h+var_98], rax"
        },
        {
          "addr": "142b6b4c5",
          "instruction": "movups xmmword ptr [r14+110h], xmm6"
        },
        {
          "addr": "142b6b4cd",
          "instruction": "movups xmmword ptr [r14+120h], xmm6"
        },
        {
          "addr": "142b6b4d5",
          "instruction": "movups xmmword ptr [r14+130h], xmm6"
        },
        {
          "addr": "142b6b4dd",
          "instruction": "mov qword ptr [r14+140h], 0"
        },
        {
          "addr": "142b6b4e8",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "142b6b4eb",
          "instruction": "mov [r14+148h], rax"
        },
        {
          "addr": "142b6b4f2",
          "instruction": "lea rax, [r14+150h]"
        },
        {
          "addr": "142b6b4f9",
          "instruction": "mov [rbp+0C0h+var_90], rax"
        },
        {
          "addr": "142b6b4fd",
          "instruction": "movups xmmword ptr [r14+150h], xmm6"
        },
        {
          "addr": "142b6b505",
          "instruction": "mov qword ptr [r14+160h], 0"
        },
        {
          "addr": "142b6b510",
          "instruction": "mov qword ptr [r14+168h], 0Fh"
        },
        {
          "addr": "142b6b51b",
          "instruction": "lea rcx, [r14+170h]"
        },
        {
          "addr": "142b6b522",
          "instruction": "movups xmmword ptr [r14+170h], xmm6"
        },
        {
          "addr": "142b6b52a",
          "instruction": "mov qword ptr [r14+180h], 0"
        },
        {
          "addr": "142b6b535",
          "instruction": "mov qword ptr [r14+188h], 0Fh"
        },
        {
          "addr": "142b6b540",
          "instruction": "lea rax, [r14+190h]"
        },
        {
          "addr": "142b6b547",
          "instruction": "mov [rbp+0C0h+var_80], rax"
        },
        {
          "addr": "142b6b54b",
          "instruction": "movups xmmword ptr [r14+198h], xmm6"
        },
        {
          "addr": "142b6b553",
          "instruction": "mov qword ptr [r14+1A8h], 0"
        },
        {
          "addr": "142b6b55e",
          "instruction": "mov qword ptr [r14+1B0h], 0Fh"
        },
        {
          "addr": "142b6b569",
          "instruction": "mov [r14+1B8h], rcx"
        },
        {
          "addr": "142b6b570",
          "instruction": "movups xmmword ptr [r14+1C0h], xmm6"
        },
        {
          "addr": "142b6b578",
          "instruction": "mov byte ptr [r14+1D0h], 0"
        },
        {
          "addr": "142b6b580",
          "instruction": "lea rax, off_15031CD20",
          "refs": [
            {
              "addr": "0x15031cd20",
              "name": "off_15031CD20"
            }
          ]
        },
        {
          "addr": "142b6b587",
          "instruction": "mov [r14+190h], rax"
        },
        {
          "addr": "142b6b58e",
          "instruction": "mov [rbp+0C0h+var_88], rcx"
        },
        {
          "addr": "142b6b592",
          "instruction": "mov [r14+1D8h], rcx"
        },
        {
          "addr": "142b6b599",
          "instruction": "lea rax, [r14+1E0h]"
        },
        {
          "addr": "142b6b5a0",
          "instruction": "mov [rbp+0C0h+var_78], rax"
        },
        {
          "addr": "142b6b5a4",
          "instruction": "movups xmmword ptr [r14+1E0h], xmm6"
        },
        {
          "addr": "142b6b5ac",
          "instruction": "movups xmmword ptr [r14+1F0h], xmm6"
        },
        {
          "addr": "142b6b5b4",
          "instruction": "mov byte ptr [r14+200h], 1"
        },
        {
          "addr": "142b6b5bc",
          "instruction": "mov qword ptr [r14+208h], 0"
        },
        {
          "addr": "142b6b5c7",
          "instruction": "mov byte ptr [r14+210h], 1"
        },
        {
          "addr": "142b6b5cf",
          "instruction": "mov eax, [rsi+80h]"
        },
        {
          "addr": "142b6b5d5",
          "instruction": "mov [r14+224h], eax"
        },
        {
          "addr": "142b6b5dc",
          "instruction": "movups xmm0, xmmword ptr [rsi+70h]"
        },
        {
          "addr": "142b6b5e0",
          "instruction": "movups xmmword ptr [r14+214h], xmm0"
        },
        {
          "addr": "142b6b5e8",
          "instruction": "mov [rbp+0C0h+var_50], r14"
        },
        {
          "addr": "142b6b5ec",
          "instruction": "mov byte ptr [r14+228h], 0"
        },
        {
          "addr": "142b6b5f4",
          "instruction": "mov rcx, cs:off_1538E3BF8",
          "refs": [
            {
              "addr": "0x1538e3bf8",
              "name": "off_1538E3BF8"
            }
          ]
        },
        {
          "addr": "142b6b5fb",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b5fe",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6b602",
          "instruction": "mov edx, 80h",
          "label": "loc_142B6B602"
        },
        {
          "addr": "142b6b607",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b60d",
          "instruction": "nop"
        },
        {
          "addr": "142b6b60e",
          "instruction": "mov rdi, rax"
        },
        {
          "addr": "142b6b611",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b614",
          "instruction": "jz loc_142B6B955",
          "refs": [
            {
              "addr": "0x142b6b955",
              "name": "loc_142B6B955"
            }
          ]
        },
        {
          "addr": "142b6b61a",
          "instruction": "lea rcx, [rdi+18h]",
          "label": "loc_142B6B61A"
        },
        {
          "addr": "142b6b61e",
          "instruction": "movaps xmmword ptr [rdi+50h], xmm6"
        },
        {
          "addr": "142b6b622",
          "instruction": "movaps xmmword ptr [rdi+70h], xmm6"
        },
        {
          "addr": "142b6b626",
          "instruction": "movaps xmmword ptr [rdi+60h], xmm6"
        },
        {
          "addr": "142b6b62a",
          "instruction": "movaps xmmword ptr [rdi+40h], xmm6"
        },
        {
          "addr": "142b6b62e",
          "instruction": "movaps xmmword ptr [rdi+30h], xmm6"
        },
        {
          "addr": "142b6b632",
          "instruction": "movaps xmmword ptr [rdi+20h], xmm6"
        },
        {
          "addr": "142b6b636",
          "instruction": "movaps xmmword ptr [rdi+10h], xmm6"
        },
        {
          "addr": "142b6b63a",
          "instruction": "movaps xmmword ptr [rdi], xmm6"
        },
        {
          "addr": "142b6b63d",
          "instruction": "mov dword ptr [rdi+58h], 3F600000h"
        },
        {
          "addr": "142b6b644",
          "instruction": "mov edx, 8",
          "label": "loc_142B6B644"
        },
        {
          "addr": "142b6b649",
          "instruction": "mov [rbp+0C0h+var_60], rcx"
        },
        {
          "addr": "142b6b64d",
          "instruction": "mov [rbp+0C0h+var_58], rdi"
        },
        {
          "addr": "142b6b651",
          "instruction": "call sub_14092ADE0",
          "refs": [
            {
              "addr": "0x14092ade0",
              "name": "sub_14092ADE0"
            }
          ]
        },
        {
          "addr": "142b6b656",
          "instruction": "nop"
        },
        {
          "addr": "142b6b657",
          "instruction": "mov rcx, [rbp+0C0h+var_58]"
        },
        {
          "addr": "142b6b65b",
          "instruction": "movups xmmword ptr [rcx+60h], xmm6"
        },
        {
          "addr": "142b6b65f",
          "instruction": "mov qword ptr [rcx+70h], 0"
        },
        {
          "addr": "142b6b667",
          "instruction": "mov byte ptr [rcx+79h], 0"
        },
        {
          "addr": "142b6b66b",
          "instruction": "lea rax, off_150270BF0",
          "refs": [
            {
              "addr": "0x150270bf0",
              "name": "off_150270BF0"
            }
          ]
        },
        {
          "addr": "142b6b672",
          "instruction": "mov [rcx], rax"
        },
        {
          "addr": "142b6b675",
          "instruction": "mov rcx, cs:off_1538E3BF8",
          "refs": [
            {
              "addr": "0x1538e3bf8",
              "name": "off_1538E3BF8"
            }
          ]
        },
        {
          "addr": "142b6b67c",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b67f",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6b683",
          "instruction": "mov edx, 18h",
          "label": "loc_142B6B683"
        },
        {
          "addr": "142b6b688",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b68e",
          "instruction": "nop"
        },
        {
          "addr": "142b6b68f",
          "instruction": "mov rdi, rax"
        },
        {
          "addr": "142b6b692",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b695",
          "instruction": "jz loc_142B6B965",
          "refs": [
            {
              "addr": "0x142b6b965",
              "name": "loc_142B6B965"
            }
          ]
        },
        {
          "addr": "142b6b69b",
          "instruction": "mov rax, 100000001h",
          "label": "loc_142B6B69B"
        },
        {
          "addr": "142b6b6a5",
          "instruction": "mov [rdi+8], rax"
        },
        {
          "addr": "142b6b6a9",
          "instruction": "lea rax, off_150270C00",
          "refs": [
            {
              "addr": "0x150270c00",
              "name": "off_150270C00"
            }
          ]
        },
        {
          "addr": "142b6b6b0",
          "instruction": "mov [rdi], rax"
        },
        {
          "addr": "142b6b6b3",
          "instruction": "mov rax, rdi"
        },
        {
          "addr": "142b6b6b6",
          "instruction": "add rax, 10h"
        },
        {
          "addr": "142b6b6ba",
          "instruction": "mov byte ptr [rdi+10h], 1"
        },
        {
          "addr": "142b6b6be",
          "instruction": "mov rdx, [rbp+0C0h+var_58]"
        },
        {
          "addr": "142b6b6c2",
          "instruction": "mov [rdx+8], rax"
        },
        {
          "addr": "142b6b6c6",
          "instruction": "mov [rdx+10h], rdi"
        },
        {
          "addr": "142b6b6ca",
          "instruction": "lea rax, off_1502746F0",
          "refs": [
            {
              "addr": "0x1502746f0",
              "name": "off_1502746F0"
            }
          ]
        },
        {
          "addr": "142b6b6d1",
          "instruction": "mov [rdx], rax"
        },
        {
          "addr": "142b6b6d4",
          "instruction": "mov rcx, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6b6d8",
          "instruction": "mov [rcx+230h], rdx"
        },
        {
          "addr": "142b6b6df",
          "instruction": "mov rax, [rsi+88h]"
        },
        {
          "addr": "142b6b6e6",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b6e9",
          "instruction": "jz short loc_142B6B6FF",
          "refs": [
            {
              "addr": "0x142b6b6ff",
              "name": "loc_142B6B6FF"
            }
          ]
        },
        {
          "addr": "142b6b6eb",
          "instruction": "mov qword ptr [rsi+88h], 0"
        },
        {
          "addr": "142b6b6f6",
          "instruction": "mov [rcx+238h], rax"
        },
        {
          "addr": "142b6b6fd",
          "instruction": "jmp short loc_142B6B748",
          "refs": [
            {
              "addr": "0x142b6b748",
              "name": "loc_142B6B748"
            }
          ]
        },
        {
          "addr": "142b6b6ff",
          "instruction": "mov eax, cs:dword_153A07C88",
          "label": "loc_142B6B6FF",
          "refs": [
            {
              "addr": "0x153a07c88",
              "name": "dword_153A07C88"
            }
          ]
        },
        {
          "addr": "142b6b705",
          "instruction": "mov ecx, cs:TlsIndex",
          "refs": [
            {
              "addr": "0x153910ee8",
              "name": "TlsIndex"
            }
          ]
        },
        {
          "addr": "142b6b70b",
          "instruction": "mov rdx, gs:58h"
        },
        {
          "addr": "142b6b714",
          "instruction": "mov rcx, [rdx+rcx*8]"
        },
        {
          "addr": "142b6b718",
          "instruction": "cmp eax, [rcx+4]"
        },
        {
          "addr": "142b6b71e",
          "instruction": "jg loc_142B6B985",
          "refs": [
            {
              "addr": "0x142b6b985",
              "name": "loc_142B6B985"
            }
          ]
        },
        {
          "addr": "142b6b724",
          "instruction": "mov rax, cs:qword_153A07C68",
          "label": "loc_142B6B724",
          "refs": [
            {
              "addr": "0x153a07c68",
              "name": "qword_153A07C68"
            }
          ]
        },
        {
          "addr": "142b6b72b",
          "instruction": "xor ecx, ecx",
          "label": "loc_142B6B72B"
        },
        {
          "addr": "142b6b72d",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b733",
          "instruction": "nop"
        },
        {
          "addr": "142b6b734",
          "instruction": "mov rcx, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6b738",
          "instruction": "mov [rcx+238h], rax"
        },
        {
          "addr": "142b6b73f",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b742",
          "instruction": "jz loc_142B6B93F",
          "refs": [
            {
              "addr": "0x142b6b93f",
              "name": "loc_142B6B93F"
            }
          ]
        },
        {
          "addr": "142b6b748",
          "instruction": "mov rcx, cs:off_1538E3C00",
          "label": "loc_142B6B748",
          "refs": [
            {
              "addr": "0x1538e3c00",
              "name": "off_1538E3C00"
            }
          ]
        },
        {
          "addr": "142b6b74f",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b752",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "142b6b756",
          "instruction": "mov dl, 2Ch ; ','",
          "label": "loc_142B6B756"
        },
        {
          "addr": "142b6b758",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b75e",
          "instruction": "mov byte ptr [rbp+0C0h+var_58], al"
        },
        {
          "addr": "142b6b761",
          "instruction": "mov rax, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6b765",
          "instruction": "mov rcx, [rax+230h]"
        },
        {
          "addr": "142b6b76c",
          "instruction": "call sub_14A0C2730",
          "label": "loc_142B6B76C",
          "refs": [
            {
              "addr": "0x14a0c2730",
              "name": "sub_14A0C2730"
            }
          ]
        },
        {
          "addr": "142b6b771",
          "instruction": "nop"
        },
        {
          "addr": "142b6b772",
          "instruction": "mov rsi, [rsi]"
        },
        {
          "addr": "142b6b775",
          "instruction": "mov rdi, [rsi+58h]"
        },
        {
          "addr": "142b6b779",
          "instruction": "mov rcx, cs:off_1538E3BF8",
          "refs": [
            {
              "addr": "0x1538e3bf8",
              "name": "off_1538E3BF8"
            }
          ]
        },
        {
          "addr": "142b6b780",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b783",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6b787",
          "instruction": "mov edx, 150h"
        },
        {
          "addr": "142b6b78c",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b792",
          "instruction": "nop"
        },
        {
          "addr": "142b6b793",
          "instruction": "mov rbx, rax"
        },
        {
          "addr": "142b6b796",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b799",
          "instruction": "jz loc_142B6B975",
          "refs": [
            {
              "addr": "0x142b6b975",
              "name": "loc_142B6B975"
            }
          ]
        },
        {
          "addr": "142b6b79f",
          "instruction": "mov [rbp+0C0h+var_D0], 0Fh",
          "label": "loc_142B6B79F"
        },
        {
          "addr": "142b6b7a7",
          "instruction": "mov [rbp+0C0h+var_C8], 0Fh"
        },
        {
          "addr": "142b6b7af",
          "instruction": "mov rax, 522074656B636150h"
        },
        {
          "addr": "142b6b7b9",
          "instruction": "mov qword ptr [rbp+0C0h+var_E0], rax"
        },
        {
          "addr": "142b6b7bd",
          "instruction": "mov rax, 7265766965636552h"
        },
        {
          "addr": "142b6b7c7",
          "instruction": "mov qword ptr [rbp+0C0h+var_E0+7], rax"
        },
        {
          "addr": "142b6b7cb",
          "instruction": "mov [rbp+0C0h+var_E0+0Fh], 0"
        },
        {
          "addr": "142b6b7cf",
          "instruction": "lea r9, [rbp+0C0h+var_E0]",
          "label": "loc_142B6B7CF"
        },
        {
          "addr": "142b6b7d3",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "142b6b7d6",
          "instruction": "mov rdx, rdi"
        },
        {
          "addr": "142b6b7d9",
          "instruction": "mov r8, rsi"
        },
        {
          "addr": "142b6b7dc",
          "instruction": "mov [rbp+0C0h+var_60], rbx"
        },
        {
          "addr": "142b6b7e0",
          "instruction": "call sub_141109CE0",
          "refs": [
            {
              "addr": "0x141109ce0",
              "name": "sub_141109CE0"
            }
          ]
        },
        {
          "addr": "142b6b7e5",
          "instruction": "nop"
        },
        {
          "addr": "142b6b7e6",
          "instruction": "mov rax, [rbp+0C0h+var_50]",
          "label": "loc_142B6B7E6"
        },
        {
          "addr": "142b6b7ea",
          "instruction": "mov rcx, [rax+128h]"
        },
        {
          "addr": "142b6b7f1",
          "instruction": "mov rdx, [rbp+0C0h+var_60]"
        },
        {
          "addr": "142b6b7f5",
          "instruction": "mov [rax+128h], rdx"
        },
        {
          "addr": "142b6b7fc",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6b7ff",
          "instruction": "jz short loc_142B6B812",
          "refs": [
            {
              "addr": "0x142b6b812",
              "name": "loc_142B6B812"
            }
          ]
        },
        {
          "addr": "142b6b801",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b804",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6b807",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "142b6b80c",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x1500ca380",
              "name": "_guard_dispatch_icall_nop"
            },
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "142b6b812",
          "instruction": "mov rcx, [rbp+0C0h+var_68]",
          "label": "loc_142B6B812"
        },
        {
          "addr": "142b6b816",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b819",
          "instruction": "test rax, rax"
        }
      ],
      "stack_frame": [
        {
          "name": "var_120",
          "offset": "0x68",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_E0",
          "offset": "0xa8",
          "size": "0x10",
          "type": "_BYTE[16]"
        },
        {
          "name": "var_D0",
          "offset": "0xb8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_C8",
          "offset": "0xc0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_C0",
          "offset": "0xc8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B8",
          "offset": "0xd0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B0",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A8",
          "offset": "0xe0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A0",
          "offset": "0xe8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_98",
          "offset": "0xf0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_90",
          "offset": "0xf8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_88",
          "offset": "0x100",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_80",
          "offset": "0x108",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_78",
          "offset": "0x110",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_70",
          "offset": "0x118",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0x120",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0x128",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_58",
          "offset": "0x130",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x138",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_48",
          "offset": "0x140",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_40",
          "offset": "0x148",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x188",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x190",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x1a0",
          "size": "0x8",
          "type": "_QWORD"
        }
      ],
      "return_type": "__int64",
      "arguments": [
        {
          "name": "arg0",
          "type": "__int64"
        },
        {
          "name": "arg1",
          "type": "_QWORD *"
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 300,
    "total_instructions": null,
    "cursor": {
      "next": 300
    }
  },
  "readerTail": {
    "addr": "0x146C7D720",
    "asm": {
      "name": "sub_146C7D720",
      "start_ea": "0x146c7d720",
      "segment": ".text",
      "lines": [
        {
          "addr": "146c7e1f2",
          "instruction": "add rsp, 70h"
        },
        {
          "addr": "146c7e1f6",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7e1f7",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7e1f8",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7e1f9",
          "instruction": "pop r12"
        },
        {
          "addr": "146c7e1fb",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7e1fd",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7e1ff",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7e200",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "Reserved",
          "offset": "0xa8",
          "size": "0x8",
          "type": "uintptr_t"
        },
        {
          "name": "var_250",
          "offset": "0xb8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_240",
          "offset": "0xc8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_230",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_228",
          "offset": "0xe0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_218",
          "offset": "0xf0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_210",
          "offset": "0xf8",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_200",
          "offset": "0x108",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1F0",
          "offset": "0x118",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1E0",
          "offset": "0x128",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1D0",
          "offset": "0x138",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1C0",
          "offset": "0x148",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1B0",
          "offset": "0x158",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1A0",
          "offset": "0x168",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_190",
          "offset": "0x178",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_180",
          "offset": "0x188",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_170",
          "offset": "0x198",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_160",
          "offset": "0x1a8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_150",
          "offset": "0x1b8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_140",
          "offset": "0x1c8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_130",
          "offset": "0x1d8",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_120",
          "offset": "0x1e8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_110",
          "offset": "0x1f8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_100",
          "offset": "0x208",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_F0",
          "offset": "0x218",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_E0",
          "offset": "0x228",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_D0",
          "offset": "0x238",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_C0",
          "offset": "0x248",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_B0",
          "offset": "0x258",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_A0",
          "offset": "0x268",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_90",
          "offset": "0x278",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_80",
          "offset": "0x288",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_78",
          "offset": "0x290",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_70",
          "offset": "0x298",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_60",
          "offset": "0x2a8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_50",
          "offset": "0x2b8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_40",
          "offset": "0x2c8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x308",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x310",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x320",
          "size": "0x8",
          "type": "_QWORD"
        }
      ],
      "return_type": "__int64",
      "arguments": [
        {
          "name": "arg0",
          "type": "_DWORD *"
        },
        {
          "name": "arg1",
          "type": "__int64"
        },
        {
          "name": "arg2",
          "type": "__int64"
        },
        {
          "name": "arg3",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 9,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "handlerTail": {
    "addr": "0x147653380",
    "asm": {
      "name": "sub_147653380",
      "start_ea": "0x147653380",
      "segment": ".text",
      "lines": [
        {
          "addr": "147653845",
          "instruction": "push rbp"
        },
        {
          "addr": "147653846",
          "instruction": "push r15"
        },
        {
          "addr": "147653848",
          "instruction": "push r14"
        },
        {
          "addr": "14765384a",
          "instruction": "push r13"
        },
        {
          "addr": "14765384c",
          "instruction": "push r12"
        },
        {
          "addr": "14765384e",
          "instruction": "push rsi"
        },
        {
          "addr": "14765384f",
          "instruction": "push rdi"
        },
        {
          "addr": "147653850",
          "instruction": "push rbx"
        },
        {
          "addr": "147653851",
          "instruction": "sub rsp, 48h"
        },
        {
          "addr": "147653855",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "14765385c",
          "instruction": "movaps [rsp+80h+var_50], xmm6"
        },
        {
          "addr": "147653861",
          "instruction": "lea rcx, [rbp+0D0h+var_90]"
        },
        {
          "addr": "147653865",
          "instruction": "call sub_14002AF30",
          "refs": [
            {
              "addr": "0x14002af30",
              "name": "sub_14002AF30"
            }
          ]
        },
        {
          "addr": "14765386a",
          "instruction": "movaps xmm6, [rsp+80h+var_50]"
        },
        {
          "addr": "14765386f",
          "instruction": "add rsp, 48h"
        },
        {
          "addr": "147653873",
          "instruction": "pop rbx"
        },
        {
          "addr": "147653874",
          "instruction": "pop rdi"
        },
        {
          "addr": "147653875",
          "instruction": "pop rsi"
        },
        {
          "addr": "147653876",
          "instruction": "pop r12"
        },
        {
          "addr": "147653878",
          "instruction": "pop r13"
        },
        {
          "addr": "14765387a",
          "instruction": "pop r14"
        },
        {
          "addr": "14765387c",
          "instruction": "pop r15"
        },
        {
          "addr": "14765387e",
          "instruction": "pop rbp"
        },
        {
          "addr": "14765387f",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "Src",
          "offset": "0x20",
          "size": "0x8",
          "type": "void *"
        },
        {
          "name": "var_128",
          "offset": "0x28",
          "size": "0x8",
          "type": "__int64"
        },
        {
          "name": "var_118",
          "offset": "0x38",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_110",
          "offset": "0x40",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_108",
          "offset": "0x48",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_100",
          "offset": "0x50",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_F0",
          "offset": "0x60",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_E8",
          "offset": "0x68",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_E4",
          "offset": "0x6c",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_E0",
          "offset": "0x70",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_DC",
          "offset": "0x74",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_D8",
          "offset": "0x78",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_D0",
          "offset": "0x80",
          "size": "0x8",
          "type": "__int64"
        },
        {
          "name": "var_C8",
          "offset": "0x88",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_C0",
          "offset": "0x90",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B8",
          "offset": "0x98",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_B6",
          "offset": "0x9a",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_B4",
          "offset": "0x9c",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_B3",
          "offset": "0x9d",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_B2",
          "offset": "0x9e",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_B0",
          "offset": "0xa0",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_AC",
          "offset": "0xa4",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_AA",
          "offset": "0xa6",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_A9",
          "offset": "0xa7",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_A5",
          "offset": "0xab",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_98",
          "offset": "0xb8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_90",
          "offset": "0xc0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_80",
          "offset": "0xd0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_78",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0xe8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0xf0",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_5E",
          "offset": "0xf2",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_5C",
          "offset": "0xf4",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_58",
          "offset": "0xf8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x100",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x150",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x158",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x168",
          "size": "0x8",
          "type": "_QWORD"
        }
      ],
      "return_type": "__int64",
      "arguments": [
        {
          "name": "arg0",
          "type": "__int64"
        },
        {
          "name": "arg1",
          "type": "__int64"
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 24,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  }
}
```
