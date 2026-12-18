# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x141033C60",
  "code": "unsigned __int64 __fastcall sub_141033C60(__int64 a1, int a2)\n{\n  unsigned __int64 result; // rax\n  _BYTE v3[44]; // [rsp+0h] [rbp-38h] BYREF\n  int v4; // [rsp+2Ch] [rbp-Ch] BYREF\n  __int64 v5; // [rsp+30h] [rbp-8h]\n\n  v4 = a2; /*0x141033c73*/\n  (*(void (__fastcall **)(__int64, int *, __int64))(*(_QWORD *)a1 + 72LL))(a1, &v4, 4); /*0x141033c89*/\n  result = (unsigned __int64)v3 ^ v5; /*0x141033c94*/\n  if ( _security_cookie != ((unsigned __int64)v3 ^ v5) ) /*0x141033ca1*/\n    JUMPOUT(0x141033CB5LL); /*0x141033cb5*/\n  return result; /*0x141033ca3*/\n}",
  "refs": [
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
