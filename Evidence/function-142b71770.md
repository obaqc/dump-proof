# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Check for truncation markers before relying on body.

```json
{
  "addr": "0x142B71770",
  "code": "_QWORD *__fastcall sub_142B71770(_QWORD *a1)\n{\n  __int64 v2; // rax\n\n  if ( dword_1539D8A48 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142b71798*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539D8A48); /*0x142b71856*/\n    if ( dword_1539D8A48 == -1 ) /*0x142b71862*/\n      Init_thread_footer(&dword_1539D8A48); /*0x142b7186f*/\n  }\n  v2 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 88); /*0x142b717b1*/\n  if ( !v2 ) /*0x142b717ba*/\n  {\n    sub_141320A60(88); /*0x142b71842*/\n    v2 = 0; /*0x142b71847*/\n  }\n  *(_QWORD *)(v2 + 8) = 0x100000001LL; /*0x142b717c6*/\n  *(_QWORD *)v2 = off_15031ADD0; /*0x142b717d1*/\n  *(_QWORD *)(v2 + 24) = 0x100000002LL; /*0x142b717e5*/\n  *(_WORD *)(v2 + 32) = 0; /*0x142b717e9*/\n  *(_OWORD *)(v2 + 40) = 0; /*0x142b717f2*/\n  *(_DWORD *)(v2 + 56) = 0; /*0x142b717f6*/\n  *(_QWORD *)(v2 + 16) = &off_1503BD700; /*0x142b71804*/\n  *(_DWORD *)(v2 + 64) = -1; /*0x142b71808*/\n  *(_QWORD *)(v2 + 72) = 0; /*0x142b7180f*/\n  *(_DWORD *)(v2 + 80) = 1; /*0x142b71817*/\n  *(_QWORD *)(v2 + 48) = off_1538F9DE8; /*0x142b71825*/\n  *a1 = v2 + 16; /*0x142b71829*/\n  a1[1] = v2; /*0x142b7182c*/\n  return a1; /*0x142b71833*/\n}",
  "refs": [
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x1539d8a48",
      "name": "dword_1539D8A48"
    },
    {
      "addr": "0x1500be480",
      "name": "_Init_thread_footer"
    },
    {
      "addr": "0x153910ee8",
      "name": "TlsIndex"
    },
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x15031add0",
      "name": "off_15031ADD0"
    },
    {
      "addr": "0x1503bd700",
      "name": "off_1503BD700"
    },
    {
      "addr": "0x1538f9de8",
      "name": "off_1538F9DE8"
    }
  ]
}
```
