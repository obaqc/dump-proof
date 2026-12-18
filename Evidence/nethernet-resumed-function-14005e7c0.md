# NetherNet resumed function-14005e7c0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x14005E7C0",
  "code": "__int64 __fastcall sub_14005E7C0(__int64 a1)\n{\n  if ( a1 ) /*0x14005e7c7*/\n    return *(unsigned int *)(a1 + 8); /*0x14005e7c9*/\n  sub_14010DEA0(); /*0x14005e7d1*/\n  sub_14010DFD0(\"crypto\\\\evp\\\\evp_lib.c\"); /*0x14005e7e9*/\n  sub_14010E0E0(6, 159, 0); /*0x14005e7fb*/\n  return 0xFFFFFFFFLL; /*0x14005e7cc*/\n}",
  "refs": [
    {
      "addr": "0x14010dea0",
      "name": "sub_14010DEA0"
    },
    {
      "addr": "0x14010dfd0",
      "name": "sub_14010DFD0"
    },
    {
      "addr": "0x150917967",
      "name": "aCryptoEvpEvpLi",
      "string": "crypto\\evp\\evp_lib.c"
    },
    {
      "addr": "0x14010e0e0",
      "name": "sub_14010E0E0"
    }
  ]
}
```
