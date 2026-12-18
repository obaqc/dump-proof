# IDA function capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x140E076A0",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 *__fastcall sub_140E076A0(__int64 a1, __int64 a2)\n{\n  __int64 v4; // rdi\n\n  if ( dword_1539A81D8 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x140e076d9*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539A81D8); /*0x140e0771f*/\n    if ( dword_1539A81D8 == -1 ) /*0x140e0772b*/\n    {\n      sub_1400014F0(qword_1539A81C8, &Src); /*0x140e0773b*/\n      atexit(sub_140E07790); /*0x140e07748*/\n      Init_thread_footer(&dword_1539A81D8); /*0x140e07754*/\n    }\n  }\n  if ( *(_BYTE *)(a1 + 136) == 1 && (v4 = a1 + 88, (unsigned __int8)sub_1400032A0(v4, a2)) ) /*0x140e076ee*/\n    return (__int64 *)sub_140002C40(v4, a2); /*0x140e07704*/\n  else\n    return qword_1539A81C8; /*0x140e07709*/\n}",
  "refs": [
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x1539a81d8",
      "name": "dword_1539A81D8"
    },
    {
      "addr": "0x1400014f0",
      "name": "sub_1400014F0"
    },
    {
      "addr": "0x1539a81c8",
      "name": "qword_1539A81C8"
    },
    {
      "addr": "0x150bbc481",
      "name": "Src"
    },
    {
      "addr": "0x1500bae50",
      "name": "atexit"
    },
    {
      "addr": "0x140e07790",
      "name": "sub_140E07790"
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
      "addr": "0x140002c40",
      "name": "sub_140002C40"
    },
    {
      "addr": "0x1400032a0",
      "name": "sub_1400032A0"
    }
  ]
}
```
