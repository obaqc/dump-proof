# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x1453195E0",
  "code": "// Hidden C++ exception states: #wind=2\nint *__fastcall sub_1453195E0(char a1, __int64 *a2, __int64 a3)\n{\n  int *v3; // rsi\n  __int64 *v4; // rdi\n  __int64 v5; // rdi\n  __int64 v6; // rax\n  __int64 v7; // rbx\n  __int64 v8; // rax\n  void (__fastcall ***v9)(_QWORD, __int64); // rcx\n  __int64 v10; // rax\n  __int64 v11; // rax\n  _QWORD *v13; // [rsp+20h] [rbp-10h]\n  _QWORD *v14; // [rsp+20h] [rbp-10h]\n\n  v3 = (int *)a3; /*0x1453195f7*/\n  v4 = a2; /*0x1453195fa*/\n  if ( *((_BYTE *)a2 + 36) != 2 ) /*0x145319601*/\n    v4 = (__int64 *)*a2; /*0x145319603*/\n  switch ( a1 ) /*0x145319620*/\n  {\n    case 0: /*0x145319620*/\n      v3 = &dword_153A4BDC8; /*0x14531963b*/\n      if ( dword_153A4BDE0 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x145319648*/\n                                       + 4LL) )\n      {\n        sub_1500BE3C0(&dword_153A4BDE0); /*0x145319655*/\n        if ( dword_153A4BDE0 == -1 ) /*0x145319661*/\n        {\n          sub_1453198A0(); /*0x145319667*/\n          Init_thread_footer(&dword_153A4BDE0); /*0x145319673*/\n        }\n      }\n      break; /*0x145319678*/\n    case 1: /*0x145319620*/\n      *(_DWORD *)v4 = *(_DWORD *)a3; /*0x145319755*/\n      v10 = *(_QWORD *)(a3 + 8); /*0x145319757*/\n      *(_QWORD *)(a3 + 8) = 0; /*0x14531975b*/\n      v9 = (void (__fastcall ***)(_QWORD, __int64))v4[1]; /*0x145319763*/\n      v4[1] = v10; /*0x145319767*/\n      if ( v9 ) /*0x14531976e*/\n        goto LABEL_19; /*0x14531976e*/\n      break; /*0x14531976e*/\n    case 2: /*0x145319620*/\n      *(_DWORD *)v4 = *(_DWORD *)a3; /*0x1453196f3*/\n      v7 = *(_QWORD *)(a3 + 8); /*0x1453196f5*/\n      v8 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14531970c*/\n             off_1538E3BF8[0],\n             184);\n      if ( !v8 ) /*0x145319715*/\n      {\n        sub_141320A60(184); /*0x1453197c2*/\n        v8 = 0; /*0x1453197c7*/\n      }\n      v14 = (_QWORD *)v8; /*0x14531971b*/\n      sub_140E01200(v8, v7); /*0x145319725*/\n      *v14 = off_15030D4A8; /*0x145319736*/\n      v9 = (void (__fastcall ***)(_QWORD, __int64))v4[1]; /*0x145319739*/\n      v4[1] = (__int64)v14; /*0x14531973d*/\n      if ( v9 ) /*0x145319744*/\nLABEL_19:\n        (**v9)(v9, 1); /*0x145319770*/\n      break; /*0x145319781*/\n    case 3: /*0x145319620*/\n      if ( v4 != (__int64 *)a3 ) /*0x14531974d*/\n        v3 = nullptr; /*0x14531974d*/\n      break; /*0x14531974d*/\n    case 4: /*0x145319620*/\n      *(_QWORD *)(a3 + 16) = sub_1453195E0; /*0x145319684*/\n      *(_DWORD *)(a3 + 32) = 119407312; /*0x145319688*/\n      *(_QWORD *)(a3 + 24) = sub_145319830; /*0x145319696*/\n      *(_BYTE *)(a3 + 36) = 2; /*0x14531969a*/\n      *(_DWORD *)a3 = *(_DWORD *)v4; /*0x1453196a0*/\n      v5 = v4[1]; /*0x1453196a2*/\n      v6 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1453196b9*/\n             off_1538E3BF8[0],\n             184);\n      if ( !v6 ) /*0x1453196c2*/\n      {\n        sub_141320A60(184); /*0x1453197ad*/\n        v6 = 0; /*0x1453197b2*/\n      }\n      v13 = (_QWORD *)v6; /*0x1453196c8*/\n      sub_140E01200(v6, v5); /*0x1453196d2*/\n      *v13 = off_15030D4A8; /*0x1453196e3*/\n      *((_QWORD *)v3 + 1) = v13; /*0x1453196e6*/\n      goto LABEL_10; /*0x1453196e6*/\n    case 5: /*0x145319620*/\n      *(_DWORD *)a3 = *(_DWORD *)v4; /*0x145319785*/\n      v11 = v4[1]; /*0x145319787*/\n      v4[1] = 0; /*0x14531978b*/\n      *(_QWORD *)(a3 + 8) = v11; /*0x145319793*/\n      break; /*0x145319793*/\n    default:\nLABEL_10:\n      v3 = nullptr; /*0x1453196ea*/\n      break; /*0x1453196ec*/\n  }\n  return v3; /*0x14531979a*/\n}",
  "refs": [
    {
      "addr": "0x153a4bdc8",
      "name": "dword_153A4BDC8"
    },
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x153a4bde0",
      "name": "dword_153A4BDE0"
    },
    {
      "addr": "0x1453198a0",
      "name": "sub_1453198A0"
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
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x140e01200",
      "name": "sub_140E01200"
    },
    {
      "addr": "0x15030d4a8",
      "name": "off_15030D4A8"
    },
    {
      "addr": "0x1453195e0",
      "name": "sub_1453195E0"
    },
    {
      "addr": "0x145319830",
      "name": "sub_145319830"
    }
  ]
}
```
