# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x140E495E0",
  "code": "void *__fastcall sub_140E495E0(__int64 a1, const void *a2, size_t Size)\n{\n  _QWORD *v3; // rsi\n  __int64 v4; // rcx\n  unsigned __int64 v5; // rax\n  void *result; // rax\n  size_t v7; // rdi\n\n  v3 = *(_QWORD **)(a1 + 8); /*0x140e495e9*/\n  v4 = v3[2]; /*0x140e495ed*/\n  v5 = v3[3]; /*0x140e495f1*/\n  if ( Size > v5 - v4 ) /*0x140e495fe*/\n    return (void *)sub_1408D6BE0(v3, Size); /*0x140e4960b*/\n  v7 = v4 + Size; /*0x140e49612*/\n  v3[2] = v4 + Size; /*0x140e49616*/\n  if ( v5 >= 0x10 ) /*0x140e4961e*/\n    v3 = (_QWORD *)*v3; /*0x140e49620*/\n  result = memmove((char *)v3 + v4, a2, Size); /*0x140e49629*/\n  *((_BYTE *)v3 + v7) = 0; /*0x140e4962e*/\n  return result; /*0x140e49632*/\n}",
  "refs": [
    {
      "addr": "0x1408d6be0",
      "name": "sub_1408D6BE0"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    }
  ]
}
```
