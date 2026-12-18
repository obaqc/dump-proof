# Login function capture

Database: Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x1452244c0",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_1452244C0(__int64 a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  int v8; // r15d\n  __int64 result; // rax\n  __int64 v10; // rcx\n  _QWORD *v11; // rdi\n  __int64 v12; // rcx\n  _QWORD v13[2]; // [rsp+30h] [rbp-30h] BYREF\n  _QWORD v14[3]; // [rsp+40h] [rbp-20h] BYREF\n  unsigned __int64 v15; // [rsp+58h] [rbp-8h]\n  __int64 v16; // [rsp+60h] [rbp+0h]\n\n  v16 = -2; /*0x1452244d1*/\n  v8 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 96LL))(a1); /*0x1452244f2*/\n  if ( (a4 & 0x100000000LL) != 0 ) /*0x1452244fa*/\n    v8 = a4; /*0x1452244fa*/\n  (*(void (__fastcall **)(__int64))(*(_QWORD *)a1 + 8LL))(a1); /*0x14522450c*/\n  if ( (unsigned int)(v8 - 3) < 2 || v8 == 5 ) /*0x14522451f*/\n    return sub_1453190A0(a3, a1 + 48, a2); /*0x145224536*/\n  (*(void (__fastcall **)(__int64, _QWORD, const char *, _QWORD))(*(_QWORD *)a2 + 64LL))( /*0x145224552*/\n    a2,\n    *(unsigned int *)(a1 + 48),\n    \"Client Network Version\",\n    0);\n  v10 = *(_QWORD *)(a1 + 56); /*0x145224558*/\n  v11 = v14; /*0x14522455c*/\n  sub_140E01A50(v10, v14); /*0x145224563*/\n  if ( v15 >= 0x10 ) /*0x145224571*/\n    v11 = (_QWORD *)v14[0]; /*0x145224573*/\n  v13[0] = v11; /*0x145224577*/\n  v13[1] = v14[2]; /*0x14522457b*/\n  (*(void (__fastcall **)(__int64, _QWORD *, const char *, const char *))(*(_QWORD *)a2 + 160LL))( /*0x14522459e*/\n    a2,\n    v13,\n    \"Connection Request\",\n    \"see @connectionRequest.html#diagram@\");\n  result = v15; /*0x1452245a5*/\n  if ( v15 >= 0x10 ) /*0x1452245ad*/\n  {\n    v12 = v14[0]; /*0x1452245af*/\n    if ( v15 + 1 >= 0x1000 ) /*0x1452245be*/\n    {\n      if ( (unsigned __int64)(v14[0] - 8LL - *(_QWORD *)(v14[0] - 8LL)) >= 0x20 ) /*0x1452245cf*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x145224601*/\n      v12 = *(_QWORD *)(v14[0] - 8LL); /*0x1452245d8*/\n    }\n    return sub_1500BAE10(v12); /*0x1452245db*/\n  }\n  return result; /*0x14522452a*/\n}",
  "refs": [
    {
      "addr": "0x1453190a0",
      "name": "sub_1453190A0"
    },
    {
      "addr": "0x15087cc88",
      "name": "aClientNetworkV",
      "string": "Client Network Version"
    },
    {
      "addr": "0x140e01a50",
      "name": "sub_140E01A50"
    },
    {
      "addr": "0x150801c1f",
      "name": "aConnectionRequ",
      "string": "Connection Request"
    },
    {
      "addr": "0x150b229af",
      "name": "aSeeConnectionr",
      "string": "see @connectionRequest.html#diagram@"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    }
  ]
}
```
