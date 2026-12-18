# NetherNet function 0x142383320

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142383320",
  "code": "__int64 __fastcall sub_142383320(__int64 a1, _QWORD *a2)\n{\n  __int64 result; // rax\n  __int64 v4; // [rsp+0h] [rbp-48h] BYREF\n  _QWORD v5[5]; // [rsp+20h] [rbp-28h] BYREF\n\n  v5[0] = a2; /*0x142383343*/\n  v5[1] = sub_1423713F0(a2); /*0x142383348*/\n  result = sub_142C8AD40(a1, v5[0], v5); /*0x142383358*/\n  if ( _security_cookie != ((unsigned __int64)&v4 ^ v5[2]) ) /*0x14238336f*/\n    JUMPOUT(0x142383385LL); /*0x142383385*/\n  return result; /*0x142383371*/\n}",
  "refs": [
    {
      "addr": "0x1423713f0",
      "name": "sub_1423713F0"
    },
    {
      "addr": "0x142c8ad40",
      "name": "sub_142C8AD40"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
