# Provider member investigation

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x147971EC0",
  "code": "_QWORD *__fastcall sub_147971EC0(__int64 a1, int a2)\n{\n  __int64 v4; // rcx\n  __int64 v5; // rbx\n  _DWORD *v6; // rax\n  _QWORD *result; // rax\n  __int64 v8; // rdx\n  __int64 v9; // rsi\n  __int64 i; // rdi\n  __int64 v11; // rcx\n  _BYTE v12[64]; // [rsp+28h] [rbp-40h] BYREF\n\n  v4 = *(_QWORD *)(a1 + 704); /*0x147971ece*/\n  if ( v4 ) /*0x147971ed8*/\n  {\n    *(_QWORD *)(a1 + 704) = 0; /*0x147971eda*/\n    sub_1500BAE10(v4); /*0x147971eea*/\n    v5 = *(_QWORD *)(a1 + 704); /*0x147971eef*/\n  }\n  else\n  {\n    v5 = 0; /*0x147971ef8*/\n  }\n  v6 = (_DWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x147971f0d*/\n                   off_1538E3BF8[0],\n                   4);\n  if ( !v6 ) /*0x147971f16*/\n  {\n    sub_141320A60(4); /*0x147971fd1*/\n    v6 = nullptr; /*0x147971fd6*/\n  }\n  *v6 = a2; /*0x147971f1c*/\n  *(_QWORD *)(a1 + 704) = v6; /*0x147971f1e*/\n  if ( v5 ) /*0x147971f28*/\n    sub_1500BAE10(v5); /*0x147971f32*/\n  result = (_QWORD *)sub_1416DE670(v12, a1 + 632); /*0x147971f46*/\n  if ( v12[24] ) /*0x147971f50*/\n  {\n    LOBYTE(v8) = 1; /*0x147971f57*/\n    result = (_QWORD *)sub_14339E570(v12, v8); /*0x147971f59*/\n    if ( result ) /*0x147971f61*/\n    {\n      result = *(_QWORD **)((*(__int64 (__fastcall **)(_QWORD *))(*result + 616LL))(result) + 8); /*0x147971f79*/\n      if ( result ) /*0x147971f80*/\n      {\n        result = (_QWORD *)*result; /*0x147971f82*/\n        if ( result ) /*0x147971f88*/\n        {\n          v9 = result[62]; /*0x147971f8a*/\n          for ( i = result[63]; v9 != i; v9 += 64 ) /*0x147971f9b*/\n          {\n            v11 = *(_QWORD *)(v9 + 56); /*0x147971fa0*/\n            if ( !v11 ) /*0x147971fa7*/\n            {\n              std::_Xbad_function_call(); /*0x147971fde*/\n              JUMPOUT(0x147971FE3LL); /*0x147971fe3*/\n            }\n            result = (_QWORD *)(*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v11 + 16LL))(v11); /*0x147971fb0*/\n          }\n        }\n      }\n    }\n  }\n  return result; /*0x147971fbf*/\n}",
  "refs": [
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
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
      "addr": "0x1416de670",
      "name": "sub_1416DE670"
    },
    {
      "addr": "0x14339e570",
      "name": "sub_14339E570"
    },
    {
      "addr": "0x1500caa70",
      "name": "?_Xbad_function_call@std@@YAXXZ"
    }
  ]
}
```
