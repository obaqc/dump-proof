# NetherNet resumed function-140069e40

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x140069E40",
  "code": "__int64 *sub_140069E40()\n{\n  __int64 *result; // rax\n\n  result = qword_1500F2950; /*0x140069e4e*/\n  if ( (qword_153919580 & 0x200000000000000LL) == 0 ) /*0x140069e55*/\n    return qword_1500F2A70; /*0x140069e55*/\n  return result; /*0x140069e59*/\n}",
  "refs": [
    {
      "addr": "0x1500f2950",
      "name": "qword_1500F2950"
    },
    {
      "addr": "0x1500f2a70",
      "name": "qword_1500F2A70"
    },
    {
      "addr": "0x153919580",
      "name": "qword_153919580"
    }
  ]
}
```
