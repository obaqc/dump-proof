# NetherNet resumed function-140072ba0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x140072BA0",
  "code": "__int64 __fastcall sub_140072BA0(__int64 a1, __int64 a2, int a3, __int64 a4, __int64 a5, __int64 *a6, _DWORD *a7)\n{\n  int v11; // eax\n  __int64 v12; // r12\n  __int64 *v13; // r13\n  int v14; // eax\n  __int64 result; // rax\n  __int64 v16; // [rsp+0h] [rbp-B8h] BYREF\n  _QWORD v17[10]; // [rsp+68h] [rbp-50h] BYREF\n\n  v11 = sub_14005E7C0(a1); /*0x140072bcb*/\n  v17[0] = 0; /*0x140072bd0*/\n  if ( v11 <= 0 ) /*0x140072bdb*/\n  {\n    result = 0; /*0x140072c68*/\n  }\n  else\n  {\n    v12 = (unsigned int)v11; /*0x140072bf9*/\n    v13 = qword_153919540; /*0x140072bff*/\n    if ( a6 ) /*0x140072c06*/\n      v13 = a6; /*0x140072c06*/\n    v14 = sub_14005E740(a1); /*0x140072c10*/\n    result = sub_1401E1F10(0, (unsigned int)\"HMAC\", 0, v14, 0, a2, a3, a4, a5, (__int64)v13, v12, (__int64)v17); /*0x140072c55*/\n    if ( a7 ) /*0x140072c5d*/\n      *a7 = v17[0]; /*0x140072c63*/\n  }\n  if ( _security_cookie != ((unsigned __int64)&v16 ^ v17[1]) ) /*0x140072c7c*/\n    JUMPOUT(0x140072C9CLL); /*0x140072c9c*/\n  return result; /*0x140072c7e*/\n}",
  "refs": [
    {
      "addr": "0x14005e7c0",
      "name": "sub_14005E7C0"
    },
    {
      "addr": "0x153919540",
      "name": "qword_153919540"
    },
    {
      "addr": "0x14005e740",
      "name": "sub_14005E740"
    },
    {
      "addr": "0x1401e1f10",
      "name": "sub_1401E1F10"
    },
    {
      "addr": "0x150b20d6c",
      "name": "aHmac",
      "string": "HMAC"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
