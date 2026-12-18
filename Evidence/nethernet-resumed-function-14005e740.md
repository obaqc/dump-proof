# NetherNet resumed function-14005e740

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x14005E740",
  "code": "__int64 __fastcall sub_14005E740(unsigned int *a1)\n{\n  __int64 result; // rax\n\n  if ( !a1 ) /*0x14005e743*/\n    return 0; /*0x14005e74f*/\n  result = *((_QWORD *)a1 + 11); /*0x14005e745*/\n  if ( !result ) /*0x14005e74c*/\n    return sub_14005F3B0(*a1); /*0x14005e754*/\n  return result; /*0x14005e74e*/\n}",
  "refs": [
    {
      "addr": "0x14005f3b0",
      "name": "sub_14005F3B0"
    }
  ]
}
```
