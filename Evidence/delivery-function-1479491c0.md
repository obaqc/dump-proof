# Provider sender initialization candidate

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x1479491C0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_1479491C0(__int64 a1)\n{\n  __int64 v2; // rax\n  __int64 v3; // rcx\n  volatile signed __int32 *v4; // rdi\n  __int64 v5; // rbx\n  char v6; // r15\n  __int16 v7; // r14\n  __int64 result; // rax\n  char v9; // bl\n  _DWORD *v10; // rsi\n  _WORD v11[244]; // [rsp+40h] [rbp-40h] BYREF\n  char v12; // [rsp+228h] [rbp+1A8h]\n  __int128 v13; // [rsp+230h] [rbp+1B0h] BYREF\n  __int64 v14; // [rsp+240h] [rbp+1C0h]\n  __int64 v15; // [rsp+248h] [rbp+1C8h]\n  __int128 v16; // [rsp+250h] [rbp+1D0h] BYREF\n  __int64 v17; // [rsp+260h] [rbp+1E0h]\n  __int64 v18; // [rsp+268h] [rbp+1E8h]\n  _QWORD v19[2]; // [rsp+270h] [rbp+1F0h] BYREF\n  _QWORD v20[2]; // [rsp+280h] [rbp+200h] BYREF\n  _QWORD v21[2]; // [rsp+290h] [rbp+210h] BYREF\n  __int128 v22; // [rsp+2A0h] [rbp+220h] BYREF\n  __int64 v23; // [rsp+2B0h] [rbp+230h]\n  __int64 v24; // [rsp+2B8h] [rbp+238h]\n  __int64 v25; // [rsp+2C0h] [rbp+240h]\n\n  v25 = -2; /*0x1479491d7*/\n  *(_BYTE *)(a1 + 1799) = 1; /*0x1479491e5*/\n  (*(void (__fastcall **)(__int64, _QWORD))(*(_QWORD *)(*(_QWORD *)(a1 + 464) + 64LL) + 32LL))( /*0x147949201*/\n    *(_QWORD *)(a1 + 464) + 64LL,\n    0);\n  v12 = 0; /*0x147949207*/\n  if ( *(_BYTE *)(a1 + 3488) == 1 ) /*0x147949215*/\n  {\n    sub_142114A90(v11, a1 + 3000); /*0x147949222*/\n    v12 = 1; /*0x147949228*/\n  }\n  if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1) /*0x147949258*/\n    && (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 480LL))(a1) )\n  {\n    v2 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 472LL))(a1); /*0x147949274*/\n    v3 = *(_QWORD *)(v2 + 112); /*0x14794927b*/\n    if ( v3 ) /*0x147949282*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v3 + 8)); /*0x147949284*/\n      v4 = *(volatile signed __int32 **)(v2 + 112); /*0x147949288*/\n    }\n    else\n    {\n      v4 = nullptr; /*0x14794928e*/\n    }\n    v5 = *(_QWORD *)(v2 + 104); /*0x147949290*/\n    if ( v5 ) /*0x147949297*/\n    {\n      v6 = v12; /*0x147949299*/\n      v7 = v11[0]; /*0x1479492a1*/\n      if ( *(_BYTE *)(v5 + 760) == 1 ) /*0x1479492ad*/\n      {\n        sub_140A41B10(v5 + 200); /*0x1479492b6*/\n        *(_BYTE *)(v5 + 760) = 0; /*0x1479492bb*/\n      }\n      if ( v6 ) /*0x1479492c5*/\n      {\n        if ( *(_BYTE *)(v5 + 770) ) /*0x1479492c7*/\n        {\n          if ( *(_WORD *)(v5 + 768) == v7 ) /*0x1479492d8*/\n          {\n            *(_BYTE *)(v5 + 770) = 0; /*0x1479492da*/\n            if ( *(_BYTE *)(v5 + 1336) == 1 ) /*0x1479492e8*/\n            {\n              sub_140A41B10(v5 + 776); /*0x1479492f1*/\n              *(_BYTE *)(v5 + 1336) = 0; /*0x1479492f6*/\n            }\n          }\n        }\n      }\n    }\n    if ( v4 ) /*0x147949300*/\n    {\n      if ( !_InterlockedDecrement(v4 + 2) ) /*0x147949302*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v4)(v4); /*0x147949311*/\n        if ( !_InterlockedDecrement(v4 + 3) ) /*0x147949317*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v4 + 8LL))(v4); /*0x147949327*/\n      }\n    }\n  }\n  result = sub_147948F80(a1); /*0x147949331*/\n  if ( *(_BYTE *)(a1 + 2996) == 1 ) /*0x14794933e*/\n  {\n    *(_BYTE *)(a1 + 2996) = 0; /*0x147949340*/\n  }\n  else\n  {\n    v9 = result; /*0x14794934c*/\n    v10 = (_DWORD *)(a1 + 2992); /*0x14794934e*/\n    v19[0] = \"Connecting\"; /*0x14794935c*/\n    v19[1] = 10; /*0x147949363*/\n    v20[0] = \"onConnectingResultCanceled\"; /*0x147949375*/\n    v20[1] = 26; /*0x14794937c*/\n    *(_QWORD *)&v22 = 0x100000002LL; /*0x147949391*/\n    v21[0] = &v22; /*0x14794939f*/\n    v21[1] = (char *)&v22 + 8; /*0x1479493ad*/\n    sub_1420E8900(v10, v21, v20, v19); /*0x1479493cc*/\n    *v10 = 0; /*0x1479493d2*/\n    v22 = 0; /*0x1479493db*/\n    v23 = 0; /*0x1479493e2*/\n    v24 = 15; /*0x1479493ed*/\n    v13 = 0; /*0x1479493f8*/\n    v14 = 0; /*0x1479493ff*/\n    v15 = 15; /*0x14794940a*/\n    v16 = 0; /*0x147949415*/\n    v17 = 0; /*0x14794941c*/\n    v18 = 15; /*0x147949427*/\n    result = sub_1420E6F40((_DWORD)v10, 5, 14, v9, 0, (__int64)&v16, (__int64)&v13, (__int64)&v22); /*0x147949465*/\n  }\n  if ( v12 == 1 ) /*0x147949472*/\n    return sub_140AC1670(v11); /*0x147949478*/\n  return result; /*0x14794947e*/\n}",
  "refs": [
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
      "addr": "0x1508a6a6b",
      "name": "aKconnecting",
      "string": "kConnecting"
    },
    {
      "addr": "0x1508fe0df",
      "name": "aOnconnectingre",
      "string": "onConnectingResultCanceled"
    },
    {
      "addr": "0x1420e8900",
      "name": "sub_1420E8900"
    },
    {
      "addr": "0x1420e6f40",
      "name": "sub_1420E6F40"
    },
    {
      "addr": "0x140ac1670",
      "name": "sub_140AC1670"
    }
  ]
}
```
