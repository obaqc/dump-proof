# NetherNet function 0x14296F580

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14296F580",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 *__fastcall sub_14296F580(__int64 *a1, __int64 a2)\n{\n  __int64 v4; // rax\n  __int64 v6; // [rsp+28h] [rbp-8h]\n\n  v4 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 80); /*0x14296f5ae*/\n  if ( !v4 ) /*0x14296f5b7*/\n  {\n    sub_141320A60(80); /*0x14296f5e4*/\n    v4 = 0; /*0x14296f5e9*/\n  }\n  v6 = v4; /*0x14296f5b9*/\n  sub_14006F440(v4, a2); /*0x14296f5c3*/\n  *a1 = v6; /*0x14296f5cd*/\n  return a1; /*0x14296f5d3*/\n}",
  "refs": [
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x14006f440",
      "name": "sub_14006F440"
    }
  ]
}
```
