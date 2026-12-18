# Delivery investigation pseudocode

Windows Client 26.70.i64; session ab1c78d6; AMD64. Recovered types are approximations.

```json
{
  "addr": "0x1479F6840",
  "code": "// Hidden C++ exception states: #wind=6\n_BYTE *__fastcall sub_1479F6840(__int64 a1, __int64 a2, __int64 a3)\n{\n  _BYTE *result; // rax\n  __int64 v6; // rdi\n  __int128 v7; // rax\n  __int64 v8; // rax\n  PSRWLOCK v9; // rax\n  volatile signed __int32 *v10; // rdi\n  __int64 v11; // rax\n  volatile signed __int32 *v12; // rdi\n  _BYTE *v13; // rax\n  __int64 v14; // rdi\n  __int64 v15; // rbx\n  char *v16; // rax\n  __int64 v17; // rcx\n  __int64 v18; // rcx\n  PSRWLOCK Ptr; // rcx\n  volatile signed __int32 *v20; // rdi\n  volatile signed __int32 *v21; // rdi\n  __int64 v22; // rcx\n  unsigned int v23; // ebx\n  volatile signed __int32 *v24; // r14\n  __int128 v25; // [rsp+40h] [rbp-40h] BYREF\n  _QWORD v26[3]; // [rsp+50h] [rbp-30h] BYREF\n  unsigned __int64 v27; // [rsp+68h] [rbp-18h]\n  __int128 v28; // [rsp+70h] [rbp-10h] BYREF\n  __int128 v29; // [rsp+80h] [rbp+0h]\n  __int128 v30; // [rsp+90h] [rbp+10h] BYREF\n  __int64 v31; // [rsp+A0h] [rbp+20h]\n  PSRWLOCK SRWLock[2]; // [rsp+A8h] [rbp+28h] BYREF\n  __int128 v33; // [rsp+B8h] [rbp+38h]\n  __int64 v34; // [rsp+C8h] [rbp+48h]\n  char v35; // [rsp+D7h] [rbp+57h]\n  __int64 v36; // [rsp+D8h] [rbp+58h]\n\n  v36 = -2; /*0x1479f6855*/\n  result = *(_BYTE **)(a1 + 184); /*0x1479f685d*/\n  if ( result ) /*0x1479f6867*/\n  {\n    if ( *result == 1 ) /*0x1479f6870*/\n    {\n      result = (_BYTE *)(*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 200) + 2816LL))(*(_QWORD *)(a1 + 200)); /*0x1479f6890*/\n      if ( !(_BYTE)result ) /*0x1479f6898*/\n      {\n        result = *(_BYTE **)(a1 + 184); /*0x1479f68a1*/\n        if ( result && !*result ) /*0x1479f68ad*/\n        {\n          result = (_BYTE *)qword_153AB8BB8; /*0x1479f68b2*/\n          *(_DWORD *)qword_153AB8BB8 = -559038242; /*0x1479f68b9*/\n        }\n        v6 = *(_QWORD *)(a1 + 200); /*0x1479f68bf*/\n        if ( v6 ) /*0x1479f68c9*/\n        {\n          if ( *(_DWORD *)(a3 + 48) < 2u ) /*0x1479f68d3*/\n          {\n            AcquireSRWLockShared(&stru_1539589E8); /*0x1479f68df*/\n            _InterlockedIncrement64(&qword_153958A48); /*0x1479f68e4*/\n            ReleaseSRWLockShared(&stru_1539589E8); /*0x1479f68ef*/\n            *(_QWORD *)&v7 = xmmword_153958A50; /*0x1479f68f4*/\n            if ( !(_QWORD)xmmword_153958A50 || *(_BYTE *)xmmword_153958A50 != 1 ) /*0x1479f6907*/\n            {\n              sub_140BA4320(&stru_1539589E8); /*0x1479f6e19*/\n              __debugbreak(); /*0x1479f6e1e*/\n            }\n            if ( *((_QWORD *)&xmmword_153958A50 + 1) ) /*0x1479f6917*/\n            {\n              _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_153958A50 + 1) + 8LL)); /*0x1479f691d*/\n              v7 = xmmword_153958A50; /*0x1479f6921*/\n            }\n            else\n            {\n              *((_QWORD *)&v7 + 1) = 0; /*0x1479f6cb1*/\n            }\n            v22 = qword_153958A60; /*0x1479f6cb3*/\n            SRWLock[0] = &stru_1539589E8; /*0x1479f6cba*/\n            LOBYTE(SRWLock[1]) = 1; /*0x1479f6cbe*/\n            v33 = v7; /*0x1479f6cc2*/\n            v34 = qword_153958A60; /*0x1479f6cca*/\n            if ( (_QWORD)v7 && !*(_BYTE *)v7 ) /*0x1479f6cd3*/\n            {\n              *(_DWORD *)qword_153958A78 = -559038242; /*0x1479f6cdf*/\n              v22 = v34; /*0x1479f6ce5*/\n            }\n            result = (_BYTE *)(*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v22 + 176LL))(v22); /*0x1479f6cf3*/\n            v23 = (unsigned int)result; /*0x1479f6cfa*/\n            v24 = *((volatile signed __int32 **)&v33 + 1); /*0x1479f6cff*/\n            v33 = 0; /*0x1479f6d03*/\n            if ( v24 ) /*0x1479f6d0a*/\n            {\n              if ( !_InterlockedDecrement(v24 + 2) ) /*0x1479f6d0c*/\n              {\n                result = (_BYTE *)(**(__int64 (__fastcall ***)(volatile signed __int32 *))v24)(v24); /*0x1479f6d1c*/\n                if ( !_InterlockedDecrement(v24 + 3) ) /*0x1479f6d22*/\n                  result = (_BYTE *)(*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v24 + 8LL))(v24); /*0x1479f6d33*/\n              }\n              v34 = 0; /*0x1479f6d3d*/\n              if ( *((_QWORD *)&v33 + 1) ) /*0x1479f6d48*/\n              {\n                if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v33 + 1) + 8LL)) ) /*0x1479f6d4a*/\n                {\n                  result = (_BYTE *)(***((__int64 (__fastcall ****)(_QWORD))&v33 + 1))(*((_QWORD *)&v33 + 1)); /*0x1479f6d5a*/\n                  if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v33 + 1) + 12LL)) ) /*0x1479f6d60*/\n                    result = (_BYTE *)(*(__int64 (__fastcall **)(_QWORD))(**((_QWORD **)&v33 + 1) + 8LL))(*((_QWORD *)&v33 + 1)); /*0x1479f6d71*/\n                }\n              }\n            }\n            if ( LOBYTE(SRWLock[1]) == 1 ) /*0x1479f6d7b*/\n              result = (_BYTE *)sub_140BA4320(SRWLock[0]); /*0x1479f6d81*/\n            if ( (_BYTE)v23 ) /*0x1479f6d88*/\n            {\n              LOBYTE(v23) = *(_DWORD *)(a3 + 48) == 0; /*0x1479f6d8e*/\n              (*(void (__fastcall **)(__int64, _QWORD))(*(_QWORD *)v6 + 1168LL))(v6, v23); /*0x1479f6da0*/\n              (*(void (__fastcall **)(__int64, _QWORD))(*(_QWORD *)v6 + 1152LL))(v6, v23); /*0x1479f6db5*/\n              result = (_BYTE *)(*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v6 + 1456LL))(v6); /*0x1479f6dc8*/\n            }\n            goto LABEL_73; /*0x1479f6dc8*/\n          }\n          if ( *(_DWORD *)(a3 + 48) != 2 /*0x1479f694f*/\n            || (result = (_BYTE *)(*(__int64 (__fastcall **)(_QWORD))(*(_QWORD *)v6 + 2304LL))(*(_QWORD *)(a1 + 200)),\n                !(_BYTE)result) )\n          {\nLABEL_73:\n            *(_BYTE *)(a3 + 17) = 1; /*0x1479f6dce*/\n            return result; /*0x1479f6dce*/\n          }\n          v8 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 96) + 456LL))(*(_QWORD *)(a1 + 96)); /*0x1479f6963*/\n          (*(void (__fastcall **)(__int64, PSRWLOCK *))(*(_QWORD *)(v8 + 24) + 16LL))(v8 + 24, SRWLock); /*0x1479f6979*/\n          v9 = SRWLock[0]; /*0x1479f697f*/\n          if ( !SRWLock[0] ) /*0x1479f6986*/\n          {\n            *(_DWORD *)qword_1539B51F8 = -559038242; /*0x1479f698f*/\n            v9 = SRWLock[0]; /*0x1479f6995*/\n          }\n          if ( !LOBYTE(v9->Ptr) ) /*0x1479f6999*/\n            *(_DWORD *)qword_1539B5200 = -559038242; /*0x1479f69a5*/\n          (*(void (__fastcall **)(__int64))(*(_QWORD *)(*(_QWORD *)(v33 + 64) + 1840LL) + 88LL))(*(_QWORD *)(v33 + 64) + 1840LL); /*0x1479f69c5*/\n          v10 = (volatile signed __int32 *)SRWLock[1]; /*0x1479f69cf*/\n          *(_OWORD *)SRWLock = 0; /*0x1479f69d3*/\n          v11 = a1; /*0x1479f69da*/\n          if ( v10 ) /*0x1479f69dd*/\n          {\n            if ( !_InterlockedDecrement(v10 + 2) ) /*0x1479f69df*/\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v10)(v10); /*0x1479f69ee*/\n              v11 = a1; /*0x1479f69f4*/\n              if ( !_InterlockedDecrement(v10 + 3) ) /*0x1479f69f7*/\n              {\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v10 + 8LL))(v10); /*0x1479f6a07*/\n                v11 = a1; /*0x1479f6a0d*/\n              }\n            }\n            v12 = (volatile signed __int32 *)SRWLock[1]; /*0x1479f6a10*/\n            *(_QWORD *)&v33 = 0; /*0x1479f6a14*/\n            if ( SRWLock[1] ) /*0x1479f6a1f*/\n            {\n              if ( !_InterlockedDecrement((volatile signed __int32 *)&SRWLock[1][1]) ) /*0x1479f6a21*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v12)(v12); /*0x1479f6a30*/\n                v11 = a1; /*0x1479f6a36*/\n                if ( !_InterlockedDecrement(v12 + 3) ) /*0x1479f6a39*/\n                {\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v12 + 8LL))(v12); /*0x1479f6a49*/\n                  v11 = a1; /*0x1479f6a4f*/\n                }\n              }\n            }\n          }\n          (*(void (__fastcall **)(_QWORD, __int128 *))(**(_QWORD **)(v11 + 96) + 1520LL))(*(_QWORD *)(v11 + 96), &v30); /*0x1479f6a64*/\n          v13 = (_BYTE *)v30; /*0x1479f6a6a*/\n          if ( !(_QWORD)v30 ) /*0x1479f6a71*/\n          {\n            *(_DWORD *)qword_153959138 = -559038242; /*0x1479f6a7a*/\n            v13 = (_BYTE *)v30; /*0x1479f6a80*/\n          }\n          if ( !*v13 ) /*0x1479f6a84*/\n            *(_DWORD *)qword_153959140 = -559038242; /*0x1479f6a90*/\n          v14 = v31; /*0x1479f6a96*/\n          LOBYTE(v34) = 0; /*0x1479f6a9a*/\n          v15 = sub_140DEC5A0(); /*0x1479f6aa4*/\n          v25 = 0; /*0x1479f6aaa*/\n          v29 = 0; /*0x1479f6aae*/\n          v28 = 0; /*0x1479f6ab2*/\n          v35 = 1; /*0x1479f6acb*/\n          v16 = (char *)_guard_dispatch_icall_fptr(); /*0x1479f6ad4*/\n          if ( !v16 ) /*0x1479f6adb*/\n          {\n            v35 = 1; /*0x1479f6de0*/\n            sub_141320A60(32); /*0x1479f6dec*/\n            v16 = nullptr; /*0x1479f6df1*/\n          }\n          *(_QWORD *)&v28 = v16; /*0x1479f6ae1*/\n          *(_QWORD *)&v29 = 30; /*0x1479f6ae5*/\n          *((_QWORD *)&v29 + 1) = 31; /*0x1479f6aed*/\n          strcpy(v16, \"multiplayer.joincode.refreshed\"); /*0x1479f6b07*/\n          (*(void (__fastcall **)(__int64, _QWORD *, __int128 *, __int128 *))(*(_QWORD *)v15 + 128LL))( /*0x1479f6b27*/\n            v15,\n            v26,\n            &v28,\n            &v25);\n          sub_141C13980(v14, String, v26, SRWLock, String, String, 0); /*0x1479f6b51*/\n          if ( v27 >= 0x10 ) /*0x1479f6b5f*/\n          {\n            v17 = v26[0]; /*0x1479f6b61*/\n            if ( v27 + 1 >= 0x1000 ) /*0x1479f6b70*/\n            {\n              if ( (unsigned __int64)(v26[0] - 8LL - *(_QWORD *)(v26[0] - 8LL)) >= 0x20 ) /*0x1479f6b81*/\n                goto LABEL_75; /*0x1479f6b81*/\n              v17 = *(_QWORD *)(v26[0] - 8LL); /*0x1479f6b8e*/\n            }\n            sub_1500BAE10(v17); /*0x1479f6b91*/\n          }\n          v26[2] = 0; /*0x1479f6b96*/\n          v27 = 15; /*0x1479f6b9e*/\n          LOBYTE(v26[0]) = 0; /*0x1479f6ba6*/\n          result = *((_BYTE **)&v29 + 1); /*0x1479f6baa*/\n          if ( *((_QWORD *)&v29 + 1) >= 0x10u ) /*0x1479f6bb2*/\n          {\n            v18 = v28; /*0x1479f6bb4*/\n            if ( (unsigned __int64)(*((_QWORD *)&v29 + 1) + 1LL) >= 0x1000 ) /*0x1479f6bc3*/\n            {\n              if ( (unsigned __int64)(v28 - 8 - *(_QWORD *)(v28 - 8)) >= 0x20 ) /*0x1479f6bd4*/\n                goto LABEL_75; /*0x1479f6bd4*/\n              v18 = *(_QWORD *)(v28 - 8); /*0x1479f6be1*/\n            }\n            result = (_BYTE *)sub_1500BAE10(v18); /*0x1479f6be4*/\n          }\n          if ( (_BYTE)v34 != 1 || (result = *((_BYTE **)&v33 + 1), *((_QWORD *)&v33 + 1) < 0x10u) ) /*0x1479f6bf7*/\n          {\nLABEL_49:\n            v20 = *((volatile signed __int32 **)&v30 + 1); /*0x1479f6c2e*/\n            v30 = 0; /*0x1479f6c35*/\n            if ( v20 ) /*0x1479f6c3c*/\n            {\n              if ( !_InterlockedDecrement(v20 + 2) ) /*0x1479f6c42*/\n              {\n                result = (_BYTE *)(**(__int64 (__fastcall ***)(volatile signed __int32 *))v20)(v20); /*0x1479f6c51*/\n                if ( !_InterlockedDecrement(v20 + 3) ) /*0x1479f6c57*/\n                  result = (_BYTE *)(*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v20 + 8LL))(v20); /*0x1479f6c67*/\n              }\n              v21 = *((volatile signed __int32 **)&v30 + 1); /*0x1479f6c6d*/\n              v31 = 0; /*0x1479f6c71*/\n              if ( *((_QWORD *)&v30 + 1) ) /*0x1479f6c7c*/\n              {\n                if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v30 + 1) + 8LL)) ) /*0x1479f6c82*/\n                {\n                  result = (_BYTE *)(**(__int64 (__fastcall ***)(volatile signed __int32 *))v21)(v21); /*0x1479f6c95*/\n                  if ( !_InterlockedDecrement(v21 + 3) ) /*0x1479f6c9b*/\n                    result = (_BYTE *)(*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v21 + 8LL))(v21); /*0x1479f6cac*/\n                }\n              }\n            }\n            goto LABEL_73; /*0x1479f6cac*/\n          }\n          Ptr = SRWLock[0]; /*0x1479f6bf9*/\n          if ( (unsigned __int64)(*((_QWORD *)&v33 + 1) + 1LL) < 0x1000 ) /*0x1479f6c08*/\n          {\nLABEL_48:\n            result = (_BYTE *)sub_1500BAE10(Ptr); /*0x1479f6c29*/\n            goto LABEL_49; /*0x1479f6c29*/\n          }\n          if ( (unsigned __int64)((char *)&SRWLock[0][-1] - (char *)SRWLock[0][-1].Ptr) < 0x20 ) /*0x1479f6c19*/\n          {\n            Ptr = (PSRWLOCK)SRWLock[0][-1].Ptr; /*0x1479f6c26*/\n            goto LABEL_48; /*0x1479f6c26*/\n          }\nLABEL_75:\n          invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1479f6df9*/\n        }\n      }\n    }\n  }\n  return result; /*0x1479f6dd2*/\n}",
  "refs": [
    {
      "addr": "0x153ab8bb8",
      "name": "qword_153AB8BB8"
    },
    {
      "addr": "0x1500c3e08",
      "name": "AcquireSRWLockShared"
    },
    {
      "addr": "0x1539589e8",
      "name": "stru_1539589E8"
    },
    {
      "addr": "0x153958a48",
      "name": "qword_153958A48"
    },
    {
      "addr": "0x1500c3e2c",
      "name": "ReleaseSRWLockShared"
    },
    {
      "addr": "0x153958a50",
      "name": "xmmword_153958A50"
    },
    {
      "addr": "0x140ba4320",
      "name": "sub_140BA4320"
    },
    {
      "addr": "0x153958a60",
      "name": "qword_153958A60"
    },
    {
      "addr": "0x153958a78",
      "name": "qword_153958A78"
    },
    {
      "addr": "0x1539b51f8",
      "name": "qword_1539B51F8"
    },
    {
      "addr": "0x1539b5200",
      "name": "qword_1539B5200"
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
      "addr": "0x140dec5a0",
      "name": "sub_140DEC5A0"
    },
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x141c13980",
      "name": "sub_141C13980"
    },
    {
      "addr": "0x1503087c0",
      "name": "String"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
