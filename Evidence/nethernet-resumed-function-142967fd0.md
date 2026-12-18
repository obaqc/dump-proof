# NetherNet function 0x142967FD0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142967FD0",
  "code": "__int64 __fastcall sub_142967FD0(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int64 v4; // rcx\n  __int64 result; // rax\n  __int64 v6; // [rsp+0h] [rbp-58h] BYREF\n  _QWORD v7[2]; // [rsp+20h] [rbp-38h] BYREF\n  _QWORD v8[2]; // [rsp+30h] [rbp-28h] BYREF\n  char v9; // [rsp+40h] [rbp-18h]\n  __int64 v10; // [rsp+48h] [rbp-10h]\n\n  v4 = *(_QWORD *)(a1 + 336); /*0x142967fe7*/\n  if ( v4 ) /*0x142967ff1*/\n  {\n    v7[0] = a2; /*0x142967ff3*/\n    v7[1] = a3; /*0x142967ff8*/\n    sub_142968060(v4, v8, v7); /*0x142968007*/\n    result = 0; /*0x14296800c*/\n    if ( !v9 ) /*0x142968013*/\n      result = sub_140071FA0(a1, v8[0], v8[1]); /*0x142968022*/\n  }\n  else\n  {\n    result = 0; /*0x142968029*/\n  }\n  if ( _security_cookie != ((unsigned __int64)&v6 ^ v10) ) /*0x14296803d*/\n    JUMPOUT(0x142968052LL); /*0x142968052*/\n  return result; /*0x14296803f*/\n}",
  "refs": [
    {
      "addr": "0x142968060",
      "name": "sub_142968060"
    },
    {
      "addr": "0x140071fa0",
      "name": "sub_140071FA0"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
