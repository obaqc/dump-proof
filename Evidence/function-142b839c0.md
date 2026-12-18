# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x142B839C0",
  "code": "__int64 __fastcall sub_142B839C0(__int64 a1, __int64 a2, unsigned __int64 a3, char a4)\n{\n  unsigned __int64 v8; // rax\n  unsigned __int64 v10; // [rsp+28h] [rbp-80h] BYREF\n  int v11; // [rsp+30h] [rbp-78h] BYREF\n  __int64 (__fastcall ***v12)(); // [rsp+38h] [rbp-70h]\n  char v13; // [rsp+40h] [rbp-68h]\n  _BYTE v14[96]; // [rsp+48h] [rbp-60h] BYREF\n\n  v10 = a3; /*0x142b839d7*/\n  v8 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 24LL))(a1); /*0x142b839e3*/\n  if ( a4 && a3 > v8 ) /*0x142b839f1*/\n  {\n    v11 = 115; /*0x142b83a20*/\n    v12 = &off_1502723F0; /*0x142b83a2f*/\n    v13 = 1; /*0x142b83a34*/\n    sub_142B83A60(v14, &v11, a1, &v10); /*0x142b83a4e*/\n    sub_1408AF940(a2, v14); /*0x142b83a59*/\n  }\n  else\n  {\n    *(_OWORD *)(a2 + 48) = 0; /*0x142b839f6*/\n    *(_OWORD *)(a2 + 32) = 0; /*0x142b839fa*/\n    *(_OWORD *)(a2 + 16) = 0; /*0x142b839fe*/\n    *(_OWORD *)a2 = 0; /*0x142b83a02*/\n    *(_QWORD *)(a2 + 64) = 0; /*0x142b83a05*/\n    *(_BYTE *)(a2 + 64) = 1; /*0x142b83a0d*/\n  }\n  return a2; /*0x142b83a14*/\n}",
  "refs": [
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x142b83a60",
      "name": "sub_142B83A60"
    },
    {
      "addr": "0x1408af940",
      "name": "sub_1408AF940"
    }
  ]
}
```
