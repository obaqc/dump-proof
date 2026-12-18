# NetherNet function 0x1429AD230

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429AD230",
  "code": "__int64 __fastcall sub_1429AD230(__int64 a1, int *a2)\n{\n  __int64 v2; // rcx\n  int v3; // esi\n  __int64 v4; // rdi\n  __int64 v5; // rax\n  __int64 v6; // rbx\n  _DWORD v8[7]; // [rsp+2Ch] [rbp-1Ch] BYREF\n\n  v2 = *(_QWORD *)(a1 + 8); /*0x1429ad237*/\n  v3 = *a2; /*0x1429ad23b*/\n  if ( *(_BYTE *)(v2 + 272) == 1 ) /*0x1429ad244*/\n  {\n    v4 = v2 + 240; /*0x1429ad246*/\n    v5 = *(_QWORD *)(v2 + 240); /*0x1429ad24d*/\n    if ( v5 ) /*0x1429ad253*/\n    {\n      if ( (unsigned __int64)(*(_QWORD *)(v2 + 256) - v5) < 0x1000 ) /*0x1429ad266*/\n      {\n        v6 = v2; /*0x1429ad285*/\n      }\n      else\n      {\n        if ( (unsigned __int64)(v5 - 8 - *(_QWORD *)(v5 - 8)) >= 0x20 ) /*0x1429ad277*/\n          invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1429ad2e5*/\n        v6 = v2; /*0x1429ad279*/\n        v5 = *(_QWORD *)(v5 - 8); /*0x1429ad280*/\n      }\n      sub_1500BAE10(v5); /*0x1429ad28b*/\n      *(_OWORD *)v4 = 0; /*0x1429ad293*/\n      *(_QWORD *)(v4 + 16) = 0; /*0x1429ad296*/\n      v2 = v6; /*0x1429ad29e*/\n    }\n    *(_BYTE *)(v2 + 272) = 0; /*0x1429ad2a1*/\n  }\n  v8[0] = v3; /*0x1429ad2a8*/\n  return (*(__int64 (__fastcall **)(__int64, _DWORD *))(*(_QWORD *)(v2 + 176) + 16LL))(v2 + 176, v8); /*0x1429ad2ca*/\n}",
  "refs": [
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    }
  ]
}
```
