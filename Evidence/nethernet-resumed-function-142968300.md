# NetherNet function 0x142968300

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142968300",
  "code": "__int64 __fastcall sub_142968300(__int64 a1, void *a2, size_t a3)\n{\n  int v6; // eax\n  __int64 v7; // rcx\n  __int64 result; // rax\n  unsigned int v9; // ebx\n  __int64 v10; // [rsp+0h] [rbp-68h] BYREF\n  _QWORD v11[2]; // [rsp+20h] [rbp-48h] BYREF\n  void *Src; // [rsp+30h] [rbp-38h] BYREF\n  size_t Size; // [rsp+38h] [rbp-30h]\n  char v14; // [rsp+40h] [rbp-28h]\n  __int64 v15; // [rsp+48h] [rbp-20h]\n\n  v6 = sub_140071FE0(); /*0x14296831f*/\n  if ( v6 < 0 ) /*0x142968326*/\n  {\n    result = 0xFFFFFFFFLL; /*0x14296837b*/\n  }\n  else\n  {\n    v7 = *(_QWORD *)(a1 + 336); /*0x142968328*/\n    if ( v7 ) /*0x142968332*/\n    {\n      v11[0] = a2; /*0x142968334*/\n      v11[1] = (unsigned int)v6; /*0x14296833b*/\n      sub_1429683B0(v7, &Src, v11); /*0x14296834a*/\n      result = 0; /*0x14296834f*/\n      if ( !v14 ) /*0x142968356*/\n      {\n        v9 = Size; /*0x142968358*/\n        result = 0xFFFFFFFFLL; /*0x14296835d*/\n        if ( Size <= a3 ) /*0x142968365*/\n        {\n          memcpy(a2, Src, Size); /*0x142968372*/\n          result = v9; /*0x142968377*/\n        }\n      }\n    }\n    else\n    {\n      result = 0; /*0x142968382*/\n    }\n  }\n  if ( _security_cookie != ((unsigned __int64)&v10 ^ v15) ) /*0x142968396*/\n    JUMPOUT(0x1429683ADLL); /*0x1429683ad*/\n  return result; /*0x142968398*/\n}",
  "refs": [
    {
      "addr": "0x140071fe0",
      "name": "sub_140071FE0"
    },
    {
      "addr": "0x1429683b0",
      "name": "sub_1429683B0"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
