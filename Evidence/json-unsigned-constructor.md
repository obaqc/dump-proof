# IDA evidence

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x1400014A0",
  "code": "__int64 __fastcall sub_1400014A0(__int64 a1, unsigned int a2)\n{\n  *(_BYTE *)(a1 + 8) = 2; /*0x1400014a3*/\n  *(_QWORD *)a1 = a2; /*0x1400014a9*/\n  return a1; /*0x1400014ac*/\n}"
}
```
