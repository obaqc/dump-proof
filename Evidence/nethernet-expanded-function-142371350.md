# NetherNet function 0x142371350

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142371350",
  "code": "const char *sub_142371350()\n{\n  int v1; // eax\n\n  if ( dword_1539CB398 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142371373*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539CB398); /*0x1423713b0*/\n    if ( dword_1539CB398 == -1 ) /*0x1423713bc*/\n    {\n      v1 = dword_1539594A4++; /*0x1423713be*/\n      dword_1539CB394 = v1; /*0x1423713cd*/\n      Init_thread_footer(&dword_1539CB398); /*0x1423713da*/\n    }\n  }\n  dword_1539CB378 = dword_1539CB394; /*0x14237137b*/\n  dword_1539CB37C = -354619274; /*0x142371381*/\n  qword_1539CB380 = (__int64)\"JsonRpc::NetherNetMessage]\"; /*0x142371392*/\n  qword_1539CB388 = 25; /*0x142371399*/\n  return \"JsonRpc::NetherNetMessage]\"; /*0x1423713a4*/\n}",
  "refs": [
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x1539cb398",
      "name": "dword_1539CB398"
    },
    {
      "addr": "0x1539594a4",
      "name": "dword_1539594A4"
    },
    {
      "addr": "0x1539cb394",
      "name": "dword_1539CB394"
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
      "addr": "0x1539cb378",
      "name": "dword_1539CB378"
    },
    {
      "addr": "0x1539cb37c",
      "name": "dword_1539CB37C"
    },
    {
      "addr": "0x1539cb380",
      "name": "qword_1539CB380"
    },
    {
      "addr": "0x15099a114",
      "name": "aJsonrpcNethern",
      "string": "JsonRpc::NetherNetMessage]"
    },
    {
      "addr": "0x1539cb388",
      "name": "qword_1539CB388"
    }
  ]
}
```
