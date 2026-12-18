# NetherNet function 0x142373550

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; verify significant claims in assembly.

```json
{
  "addr": "0x142373550",
  "code": "__int64 __fastcall sub_142373510(__int64 *a1)\n{\n  __int64 *v1; // rsi\n  __int64 result; // rax\n\n  if ( *((_BYTE *)a1 + 36) != 2 ) /*0x142373519*/\n    a1 = (__int64 *)*a1; /*0x14237351b*/\n  if ( a1 ) /*0x142373521*/\n  {\n    v1 = a1; /*0x142373527*/\n    sub_14091E260(a1 + 12); /*0x14237352d*/\n    sub_14091E260(v1); /*0x142373535*/\n    return sub_1500BAE10(v1); /*0x142373547*/\n  }\n  return result; /*0x142373542*/\n}",
  "refs": [
    {
      "addr": "0x14091e260",
      "name": "sub_14091E260"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    }
  ]
}
```
