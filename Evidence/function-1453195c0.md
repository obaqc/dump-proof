# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x1453195C0",
  "code": "void __fastcall sub_1453195C0(int a1, __int64 a2)\n{\n  if ( !a1 ) /*0x1453195c7*/\n    *(_QWORD *)(a2 + 48) = sub_145319940(*(_QWORD *)(a2 + 40)); /*0x1453195d5*/\n}",
  "refs": [
    {
      "addr": "0x145319940",
      "name": "sub_145319940"
    }
  ]
}
```
