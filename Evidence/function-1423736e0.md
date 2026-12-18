# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x1423736E0",
  "code": "__int64 __fastcall sub_1423736E0(__int64 a1)\n{\n  __int64 result; // rax\n  int v2; // ecx\n  int v3; // ecx\n  __int64 v4; // rsi\n  __int64 v5; // rsi\n\n  result = a1; /*0x1423736e5*/\n  v2 = dword_1539CB440; /*0x1423736e8*/\n  if ( dword_1539CB440 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x142373707*/\n                                   + 4LL) )\n  {\n    v4 = result; /*0x1423737a3*/\n    sub_1500BE3C0(&dword_1539CB440); /*0x1423737a6*/\n    result = v4; /*0x1423737ab*/\n    v2 = dword_1539CB440; /*0x1423737ae*/\n    if ( dword_1539CB440 == -1 ) /*0x1423737b7*/\n    {\n      sub_142373560(); /*0x1423737bd*/\n      Init_thread_footer(&dword_1539CB440); /*0x1423737c9*/\n      result = v4; /*0x1423737ce*/\n      v2 = dword_1539CB440; /*0x1423737d1*/\n    }\n  }\n  if ( v2 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) + 4LL) ) /*0x142373726*/\n  {\n    v5 = result; /*0x1423737e3*/\n    sub_1500BE3C0(&dword_1539CB440); /*0x1423737e6*/\n    result = v5; /*0x1423737eb*/\n    if ( dword_1539CB440 == -1 ) /*0x1423737f5*/\n    {\n      sub_142373560(); /*0x1423737fb*/\n      Init_thread_footer(&dword_1539CB440); /*0x142373807*/\n      result = v5; /*0x14237380c*/\n    }\n  }\n  v3 = dword_1539CB42C; /*0x14237372c*/\n  *(_QWORD *)result = &dword_1539CB428; /*0x142373739*/\n  *(_DWORD *)(result + 8) = v3; /*0x14237373c*/\n  *(_QWORD *)(result + 16) = 0; /*0x14237373f*/\n  *(_DWORD *)(result + 24) = 128; /*0x142373747*/\n  *(_QWORD *)(result + 32) = 192; /*0x14237374e*/\n  *(_QWORD *)(result + 40) = sub_142373600; /*0x14237375d*/\n  *(_QWORD *)(result + 48) = sub_142373890; /*0x142373768*/\n  *(_QWORD *)(result + 56) = 0; /*0x14237376c*/\n  *(_QWORD *)(result + 64) = sub_1423738E0; /*0x14237377b*/\n  *(_OWORD *)(result + 72) = 0; /*0x142373782*/\n  *(_OWORD *)(result + 84) = 0; /*0x142373786*/\n  *(_OWORD *)(result + 104) = 0; /*0x14237378a*/\n  *(_QWORD *)(result + 120) = 0; /*0x14237378e*/\n  return result; /*0x142373796*/\n}",
  "refs": [
    {
      "addr": "0x1539cb440",
      "name": "dword_1539CB440"
    },
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x142373560",
      "name": "sub_142373560"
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
      "addr": "0x1539cb42c",
      "name": "dword_1539CB42C"
    },
    {
      "addr": "0x1539cb428",
      "name": "dword_1539CB428"
    },
    {
      "addr": "0x142373600",
      "name": "sub_142373600"
    },
    {
      "addr": "0x142373890",
      "name": "sub_142373890"
    },
    {
      "addr": "0x1423738e0",
      "name": "sub_1423738E0"
    }
  ]
}
```
