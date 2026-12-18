# NetherNet function 0x142968270

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x142968270",
  "code": "__int64 __fastcall sub_142968270(__int64 a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  _QWORD *v5; // rcx\n  __int64 result; // rax\n  __int64 v8; // [rsp+0h] [rbp-68h] BYREF\n  _QWORD v9[2]; // [rsp+28h] [rbp-40h] BYREF\n  _QWORD v10[2]; // [rsp+38h] [rbp-30h] BYREF\n  char v11; // [rsp+48h] [rbp-20h]\n  __int64 v12; // [rsp+50h] [rbp-18h]\n\n  v5 = *(_QWORD **)(a1 + 336); /*0x142968288*/\n  if ( v5 ) /*0x142968292*/\n  {\n    v9[0] = a2; /*0x142968297*/\n    v9[1] = a3; /*0x14296829c*/\n    sub_142968060(v5, (__int64)v10, v9); /*0x1429682ab*/\n    result = 0; /*0x1429682b0*/\n    if ( !v11 ) /*0x1429682b7*/\n      result = sub_140071FC0(a1, v10[0], v10[1], a4); /*0x1429682c9*/\n  }\n  else\n  {\n    result = 0; /*0x1429682d0*/\n  }\n  if ( _security_cookie != ((unsigned __int64)&v8 ^ v12) ) /*0x1429682e4*/\n    JUMPOUT(0x1429682FALL); /*0x1429682fa*/\n  return result; /*0x1429682e6*/\n}",
  "refs": [
    {
      "addr": "0x142968060",
      "name": "sub_142968060"
    },
    {
      "addr": "0x140071fc0",
      "name": "sub_140071FC0"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
