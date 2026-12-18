# NetherNet function 0x14298FDB0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14298FDB0",
  "code": "unsigned __int64 __fastcall sub_14298FDB0(_QWORD *a1, int a2)\n{\n  __int64 v3; // rcx\n  unsigned __int64 result; // rax\n  _BYTE v5[32]; // [rsp+0h] [rbp-68h] BYREF\n  _BYTE v6[48]; // [rsp+20h] [rbp-48h] BYREF\n  __int64 v7; // [rsp+50h] [rbp-18h]\n\n  if ( a2 == 2 ) /*0x14298fdc8*/\n  {\n    v3 = a1[19]; /*0x14298fdcd*/\n    if ( v3 ) /*0x14298fdd7*/\n    {\n      if ( (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v3 + 200LL))(v3) ) /*0x14298fde3*/\n      {\n        sub_14007BE20(v6); /*0x14298fdf6*/\n        (*(void (__fastcall **)(_QWORD *, _BYTE *))(*a1 + 120LL))(a1, v6); /*0x14298fe08*/\n      }\n    }\n  }\n  result = (unsigned __int64)v5 ^ v7; /*0x14298fe13*/\n  if ( _security_cookie != ((unsigned __int64)v5 ^ v7) ) /*0x14298fe20*/\n    JUMPOUT(0x14298FE36LL); /*0x14298fe36*/\n  return result; /*0x14298fe22*/\n}",
  "refs": [
    {
      "addr": "0x14007be20",
      "name": "sub_14007BE20"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
