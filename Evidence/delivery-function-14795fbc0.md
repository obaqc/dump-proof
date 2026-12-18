# Provider pointer usage investigation

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x14795FBC0",
  "code": "// Hidden C++ exception states: #wind=1\nchar __fastcall sub_14795FBC0(_QWORD **a1)\n{\n  __int64 v2; // rax\n  __int64 v3; // rdi\n  __int64 v4; // rax\n  __int64 v5; // rbx\n  char v6; // al\n  int v7; // eax\n  int v8; // ebx\n  int v9; // eax\n  __int64 v10; // rax\n  PSRWLOCK v11; // rcx\n  PSRWLOCK v12; // rax\n  bool v13; // zf\n  char result; // al\n  _BYTE *v15; // rax\n  volatile signed __int32 *v16; // rsi\n  char v17; // si\n  char v18; // di\n  volatile signed __int32 *v19; // rsi\n  char v20; // di\n  PSRWLOCK SRWLock; // [rsp+28h] [rbp-28h] BYREF\n  char v22; // [rsp+30h] [rbp-20h]\n  __int128 v23; // [rsp+38h] [rbp-18h]\n  __int64 v24; // [rsp+48h] [rbp-8h]\n  __int64 v25; // [rsp+50h] [rbp+0h]\n\n  v25 = -2; /*0x14795fbcd*/\n  v2 = ((__int64 (__fastcall *)(_QWORD **))(*a1)[13])(a1); /*0x14795fbdf*/\n  if ( v2 ) /*0x14795fbe8*/\n  {\n    v3 = v2; /*0x14795fbee*/\n    v4 = ((__int64 (__fastcall *)(_QWORD **))(*a1)[142])(a1); /*0x14795fbfe*/\n    if ( v4 && (v5 = v4, !((unsigned __int8 (__fastcall *)(_QWORD **))(*a1)[33])(a1)) ) /*0x14795fc21*/\n      v6 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v5 + 2760LL))(v5); /*0x14795fc43*/\n    else\n      v6 = (*(__int64 (__fastcall **)(_QWORD *))(*a1[58] + 1792LL))(a1[58]); /*0x14795fc34*/\n    if ( v6 ) /*0x14795fc4b*/\n      return 0; /*0x14795fc4b*/\n    v7 = sub_1433A9570(v3 + 8); /*0x14795fc55*/\n    if ( v7 != -1 ) /*0x14795fc5d*/\n    {\n      v8 = v7; /*0x14795fc5f*/\n      v9 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(v3 + 512) + 1128LL))(*(_QWORD *)(v3 + 512)); /*0x14795fc72*/\n      if ( v8 == 6 || v8 == 5 && v9 == 6 ) /*0x14795fc85*/\n        return 0; /*0x14795fc85*/\n    }\n  }\n  v10 = ((__int64 (__fastcall *)(_QWORD **))(*a1)[148])(a1); /*0x14795fc94*/\n  (*(void (__fastcall **)(__int64, PSRWLOCK *, __int64))(*(_QWORD *)v10 + 8LL))(v10, &SRWLock, 520); /*0x14795fcb1*/\n  v11 = SRWLock; /*0x14795fcb7*/\n  do /*0x14795fcd1*/\n  {\n    v12 = v11; /*0x14795fcc0*/\n    v11 = *((PSRWLOCK *)v11[1].Ptr + 71); /*0x14795fcc7*/\n  }\n  while ( v11 ); /*0x14795fcd1*/\n  v13 = LOBYTE(v12[2].Ptr) == 0; /*0x14795fcd3*/\n  result = 1; /*0x14795fcd7*/\n  if ( v13 ) /*0x14795fcd9*/\n  {\n    if ( ((unsigned __int8 (__fastcall *)(_QWORD **))(*a1)[32])(a1) ) /*0x14795fce8*/\n      return 0; /*0x14795fcf2*/\n    AcquireSRWLockShared(&stru_153959240); /*0x14795fd07*/\n    _InterlockedIncrement64(&qword_1539592A0); /*0x14795fd0c*/\n    ReleaseSRWLockShared(&stru_153959240); /*0x14795fd17*/\n    v15 = (_BYTE *)xmmword_1539592A8; /*0x14795fd1c*/\n    if ( (_QWORD)xmmword_1539592A8 && *(_BYTE *)xmmword_1539592A8 == 1 ) /*0x14795fd2b*/\n    {\n      if ( *((_QWORD *)&xmmword_1539592A8 + 1) ) /*0x14795fd37*/\n      {\n        _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_1539592A8 + 1) + 8LL)); /*0x14795fd39*/\n        v16 = *((volatile signed __int32 **)&xmmword_1539592A8 + 1); /*0x14795fd44*/\n        v15 = (_BYTE *)xmmword_1539592A8; /*0x14795fd44*/\n      }\n      else\n      {\n        v16 = nullptr; /*0x14795fd7f*/\n      }\n      SRWLock = &stru_153959240; /*0x14795fd88*/\n      v22 = 1; /*0x14795fd8c*/\n      *(_QWORD *)&v23 = v15; /*0x14795fd90*/\n      *((_QWORD *)&v23 + 1) = v16; /*0x14795fd94*/\n      v24 = qword_1539592B8; /*0x14795fd98*/\n      if ( v15 && *v15 == 1 ) /*0x14795fda4*/\n        result = (*(__int64 (__fastcall **)(__int64, __int64))(*(_QWORD *)qword_1539592B8 + 408LL))(qword_1539592B8, 23); /*0x14795fdb5*/\n      else\n        result = 0; /*0x14795fdbe*/\n      v23 = 0; /*0x14795fdc7*/\n      if ( v16 ) /*0x14795fdcd*/\n      {\n        if ( !_InterlockedDecrement(v16 + 2) ) /*0x14795fdcf*/\n        {\n          v18 = result; /*0x14795fdde*/\n          (**(void (__fastcall ***)(volatile signed __int32 *))v16)(v16); /*0x14795fde3*/\n          result = v18; /*0x14795fde9*/\n          if ( !_InterlockedDecrement(v16 + 3) ) /*0x14795fdeb*/\n          {\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v16 + 8LL))(v16); /*0x14795fdfb*/\n            result = v18; /*0x14795fe01*/\n          }\n        }\n        v19 = *((volatile signed __int32 **)&v23 + 1); /*0x14795fe03*/\n        v24 = 0; /*0x14795fe07*/\n        if ( *((_QWORD *)&v23 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v23 + 1) + 8LL)) ) /*0x14795fe18*/\n        {\n          v20 = result; /*0x14795fe22*/\n          (**(void (__fastcall ***)(volatile signed __int32 *))v19)(v19); /*0x14795fe2d*/\n          if ( !_InterlockedDecrement(v19 + 3) ) /*0x14795fe33*/\n            (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v19 + 8LL))(v19); /*0x14795fe43*/\n          result = v20; /*0x14795fe49*/\n        }\n      }\n    }\n    else\n    {\n      SRWLock = nullptr; /*0x14795fd4d*/\n      v22 = 0; /*0x14795fd55*/\n      sub_140BA4320(&stru_153959240); /*0x14795fd60*/\n      result = 0; /*0x14795fd65*/\n    }\n    if ( v22 == 1 ) /*0x14795fd6b*/\n    {\n      v17 = result; /*0x14795fd71*/\n      sub_140BA4320(SRWLock); /*0x14795fd73*/\n      return v17; /*0x14795fd78*/\n    }\n  }\n  return result; /*0x14795fcf4*/\n}",
  "refs": [
    {
      "addr": "0x1433a9570",
      "name": "sub_1433A9570"
    },
    {
      "addr": "0x1500c3e08",
      "name": "AcquireSRWLockShared"
    },
    {
      "addr": "0x153959240",
      "name": "stru_153959240"
    },
    {
      "addr": "0x1539592a0",
      "name": "qword_1539592A0"
    },
    {
      "addr": "0x1500c3e2c",
      "name": "ReleaseSRWLockShared"
    },
    {
      "addr": "0x1539592a8",
      "name": "xmmword_1539592A8"
    },
    {
      "addr": "0x1539592b8",
      "name": "qword_1539592B8"
    },
    {
      "addr": "0x140ba4320",
      "name": "sub_140BA4320"
    }
  ]
}
```
