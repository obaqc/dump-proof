# NetherNet function 0x142369C40

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142369C40",
  "code": "// Hidden C++ exception states: #wind=2\nvoid *__fastcall sub_142369C40(void *a1, __int64 a2, __int64 a3)\n{\n  _BYTE v5[272]; // [rsp+28h] [rbp-58h] BYREF\n  _BYTE v6[272]; // [rsp+138h] [rbp+B8h] BYREF\n  __int64 v7; // [rsp+248h] [rbp+1C8h]\n\n  v7 = -2; /*0x142369c52*/\n  if ( *(_BYTE *)(a3 + 64) == 1 ) /*0x142369c65*/\n  {\n    memset(a1, 0, 0x118u); /*0x142369c72*/\n    *((_BYTE *)a1 + 272) = 1; /*0x142369c77*/\n  }\n  else\n  {\n    sub_142369D40(v5, a3); /*0x142369c8a*/\n    sub_142364250(v6, v5); /*0x142369c9a*/\n    *((_BYTE *)a1 + 272) = 0; /*0x142369ca0*/\n    sub_142342BE0(a1, v6); /*0x142369cb1*/\n    sub_1423419F0(v6); /*0x142369cbe*/\n    sub_1423419F0(v5); /*0x142369cc7*/\n  }\n  return a1; /*0x142369ccf*/\n}",
  "refs": [
    {
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x142369d40",
      "name": "sub_142369D40"
    },
    {
      "addr": "0x142364250",
      "name": "sub_142364250"
    },
    {
      "addr": "0x142342be0",
      "name": "sub_142342BE0"
    },
    {
      "addr": "0x1423419f0",
      "name": "sub_1423419F0"
    }
  ]
}
```
