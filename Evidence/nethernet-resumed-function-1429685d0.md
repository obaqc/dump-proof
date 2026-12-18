# NetherNet function 0x1429685D0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429685D0",
  "code": "__int64 __fastcall sub_1429685D0(__int64 a1, void *a2, size_t a3, __int64 a4, __int64 a5)\n{\n  int v8; // eax\n  __int64 v9; // rcx\n  __int64 result; // rax\n  unsigned int v11; // ebx\n  _QWORD v12[6]; // [rsp+0h] [rbp-78h] BYREF\n  _QWORD v13[2]; // [rsp+30h] [rbp-48h] BYREF\n  void *Src; // [rsp+40h] [rbp-38h] BYREF\n  size_t Size; // [rsp+48h] [rbp-30h]\n  char v16; // [rsp+50h] [rbp-28h]\n  __int64 v17; // [rsp+58h] [rbp-20h]\n\n  v12[4] = a5; /*0x1429685f7*/\n  v8 = sub_140072000(a1); /*0x1429685ff*/\n  if ( v8 < 0 ) /*0x142968606*/\n  {\n    result = 0xFFFFFFFFLL; /*0x14296865b*/\n  }\n  else\n  {\n    v9 = *(_QWORD *)(a1 + 336); /*0x142968608*/\n    if ( v9 ) /*0x142968612*/\n    {\n      v13[0] = a2; /*0x142968614*/\n      v13[1] = (unsigned int)v8; /*0x14296861b*/\n      sub_1429683B0(v9, &Src, v13); /*0x14296862a*/\n      result = 0; /*0x14296862f*/\n      if ( !v16 ) /*0x142968636*/\n      {\n        v11 = Size; /*0x142968638*/\n        result = 0xFFFFFFFFLL; /*0x14296863d*/\n        if ( Size <= a3 ) /*0x142968645*/\n        {\n          memcpy(a2, Src, Size); /*0x142968652*/\n          result = v11; /*0x142968657*/\n        }\n      }\n    }\n    else\n    {\n      result = 0; /*0x142968662*/\n    }\n  }\n  if ( _security_cookie != ((unsigned __int64)v12 ^ v17) ) /*0x142968676*/\n    JUMPOUT(0x14296868DLL); /*0x14296868d*/\n  return result; /*0x142968678*/\n}",
  "refs": [
    {
      "addr": "0x140072000",
      "name": "sub_140072000"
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
