# NetherNet function 0x1423714D0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; object bases require verification.

```json
{
  "addr": "0x1423714D0",
  "code": "__int64 __fastcall sub_1423714D0(__int64 a1)\n{\n  __int64 result; // rax\n  int v2; // ecx\n  int v3; // ecx\n  __int64 v4; // rsi\n  __int64 v5; // rsi\n\n  result = a1; /*0x1423714d5*/\n  v2 = dword_1539CB390; /*0x1423714d8*/\n  if ( dword_1539CB390 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x1423714f7*/\n                                   + 4LL) )\n  {\n    v4 = result; /*0x142371593*/\n    sub_1500BE3C0(&dword_1539CB390); /*0x142371596*/\n    result = v4; /*0x14237159b*/\n    v2 = dword_1539CB390; /*0x14237159e*/\n    if ( dword_1539CB390 == -1 ) /*0x1423715a7*/\n    {\n      sub_142371350(); /*0x1423715ad*/\n      Init_thread_footer(&dword_1539CB390); /*0x1423715b9*/\n      result = v4; /*0x1423715be*/\n      v2 = dword_1539CB390; /*0x1423715c1*/\n    }\n  }\n  if ( v2 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) + 4LL) ) /*0x142371516*/\n  {\n    v5 = result; /*0x1423715d3*/\n    sub_1500BE3C0(&dword_1539CB390); /*0x1423715d6*/\n    result = v5; /*0x1423715db*/\n    if ( dword_1539CB390 == -1 ) /*0x1423715e5*/\n    {\n      sub_142371350(); /*0x1423715eb*/\n      Init_thread_footer(&dword_1539CB390); /*0x1423715f7*/\n      result = v5; /*0x1423715fc*/\n    }\n  }\n  v3 = dword_1539CB37C; /*0x14237151c*/\n  *(_QWORD *)result = &dword_1539CB378; /*0x142371529*/\n  *(_DWORD *)(result + 8) = v3; /*0x14237152c*/\n  *(_QWORD *)(result + 16) = 0; /*0x14237152f*/\n  *(_DWORD *)(result + 24) = 128; /*0x142371537*/\n  *(_QWORD *)(result + 32) = 128; /*0x14237153e*/\n  *(_QWORD *)(result + 40) = sub_1423713F0; /*0x14237154d*/\n  *(_QWORD *)(result + 48) = sub_142371680; /*0x142371558*/\n  *(_QWORD *)(result + 56) = 0; /*0x14237155c*/\n  *(_QWORD *)(result + 64) = sub_142371790; /*0x14237156b*/\n  *(_OWORD *)(result + 72) = 0; /*0x142371572*/\n  *(_OWORD *)(result + 84) = 0; /*0x142371576*/\n  *(_OWORD *)(result + 104) = 0; /*0x14237157a*/\n  *(_QWORD *)(result + 120) = 0; /*0x14237157e*/\n  return result; /*0x142371586*/\n}",
  "refs": [
    {
      "addr": "0x1539cb390",
      "name": "dword_1539CB390"
    },
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x142371350",
      "name": "sub_142371350"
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
      "addr": "0x1539cb37c",
      "name": "dword_1539CB37C"
    },
    {
      "addr": "0x1539cb378",
      "name": "dword_1539CB378"
    },
    {
      "addr": "0x1423713f0",
      "name": "sub_1423713F0"
    },
    {
      "addr": "0x142371680",
      "name": "sub_142371680"
    },
    {
      "addr": "0x142371790",
      "name": "sub_142371790"
    }
  ]
}
```
