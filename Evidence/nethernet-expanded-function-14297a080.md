# NetherNet function 0x14297A080

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14297A080",
  "code": "__int64 __fastcall sub_14297A080(__int64 a1, __int128 *a2)\n{\n  __int64 result; // rax\n  __int128 v4; // xmm0\n  volatile signed __int32 *v5; // rdi\n  __int64 v6; // rsi\n\n  result = *(_QWORD *)(a1 + 64); /*0x14297a089*/\n  v4 = *a2; /*0x14297a08d*/\n  *a2 = 0; /*0x14297a093*/\n  v5 = *(volatile signed __int32 **)(result + 152); /*0x14297a096*/\n  *(_OWORD *)(result + 144) = v4; /*0x14297a09d*/\n  if ( v5 ) /*0x14297a0a7*/\n  {\n    if ( !_InterlockedDecrement(v5 + 2) ) /*0x14297a0a9*/\n    {\n      result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v5)(v5); /*0x14297a0b8*/\n      if ( !_InterlockedDecrement(v5 + 3) ) /*0x14297a0be*/\n        result = (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v5 + 8LL))(v5); /*0x14297a0ce*/\n    }\n  }\n  v6 = *((_QWORD *)a2 + 1); /*0x14297a0d4*/\n  if ( v6 && !_InterlockedDecrement((volatile signed __int32 *)(v6 + 8)) ) /*0x14297a0dd*/\n  {\n    result = (**(__int64 (__fastcall ***)(__int64))v6)(v6); /*0x14297a0ec*/\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(v6 + 12)) ) /*0x14297a0f2*/\n      return _guard_dispatch_icall_fptr(); /*0x14297a10f*/\n  }\n  return result; /*0x14297a109*/\n}",
  "refs": [
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    }
  ]
}
```
