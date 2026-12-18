# NetherNet function 0x1429AB090

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429AB090",
  "code": "__int64 __fastcall sub_1429AB090(__int64 *a1)\n{\n  __int64 result; // rax\n\n  result = *a1; /*0x1429ab090*/\n  if ( *(_QWORD *)(*a1 + 104) ) /*0x1429ab093*/\n    return _guard_dispatch_icall_fptr(); /*0x1429ab0b1*/\n  return result; /*0x1429ab0b4*/\n}",
  "refs": [
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    }
  ]
}
```
