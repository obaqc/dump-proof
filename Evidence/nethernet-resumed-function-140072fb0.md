# NetherNet resumed function-140072fb0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x140072FB0",
  "code": "__int64 __fastcall sub_140072FB0(char *a1, _OWORD *a2, __int64 a3)\n{\n  __int64 result; // rax\n  char v4; // r10\n  char v5; // r10\n\n  result = 0; /*0x140072fb4*/\n  if ( a3 ) /*0x140072fbe*/\n  {\n    if ( a3 == 16 ) /*0x140072fc4*/\n    {\n      return *a2 - *(_OWORD *)a1 != 0; /*0x140072fdd*/\n    }\n    else\n    {\n      do /*0x140073004*/\n      {\n        v4 = *a1++; /*0x140072ff0*/\n        v5 = *(_BYTE *)a2 ^ v4; /*0x140072ff7*/\n        a2 = (_OWORD *)((char *)a2 + 1); /*0x140072ffa*/\n        LOBYTE(result) = v5 | result; /*0x140072ffe*/\n        --a3; /*0x140073001*/\n      }\n      while ( a3 ); /*0x140073004*/\n      return result > 0; /*0x140073009*/\n    }\n  }\n  return result; /*0x140072fe1*/\n}"
}
```
