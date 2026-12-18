# NetherNet resumed function-140062210

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x140062210",
  "code": "__int64 sub_140062210()\n{\n  __int64 result; // rax\n\n  result = sub_1400682D0(0xC0u); /*0x140062226*/\n  if ( result ) /*0x14006222e*/\n    *(_DWORD *)(result + 108) = -1; /*0x140062230*/\n  return result; /*0x140062237*/\n}",
  "refs": [
    {
      "addr": "0x1400682d0",
      "name": "sub_1400682D0"
    }
  ]
}
```
