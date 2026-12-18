# NetherNet function 0x14298B390

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14298B390",
  "code": "unsigned __int64 __fastcall sub_14298B390(__int64 a1, _QWORD *a2)\n{\n  __int64 v2; // r8\n  unsigned __int64 result; // rax\n  _BYTE v4[32]; // [rsp+0h] [rbp-38h] BYREF\n  __int64 v5; // [rsp+20h] [rbp-18h] BYREF\n  __int64 v6; // [rsp+28h] [rbp-10h] BYREF\n  __int64 v7; // [rsp+30h] [rbp-8h]\n\n  if ( *a2 ) /*0x14298b3a3*/\n    v2 = a2[1] + *(_QWORD *)(*a2 + 16LL); /*0x14298b3b3*/\n  else\n    v2 = 0; /*0x14298b3b9*/\n  v6 = a2[2]; /*0x14298b3bc*/\n  v5 = v2; /*0x14298b3c1*/\n  (*(void (__fastcall **)(__int64, __int64 *, __int64 *))(*(_QWORD *)(a1 + 72) + 16LL))(a1 + 72, &v5, &v6); /*0x14298b3dc*/\n  result = (unsigned __int64)v4 ^ v7; /*0x14298b3e7*/\n  if ( _security_cookie != ((unsigned __int64)v4 ^ v7) ) /*0x14298b3f4*/\n    JUMPOUT(0x14298B408LL); /*0x14298b408*/\n  return result; /*0x14298b3f6*/\n}",
  "refs": [
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
