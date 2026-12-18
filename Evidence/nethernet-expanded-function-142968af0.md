# NetherNet function 0x142968AF0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142968AF0",
  "code": "void *__fastcall sub_142968AF0(void **a1, char *a2, __int64 a3)\n{\n  size_t v4; // r8\n  char *v5; // rcx\n  size_t v7; // r14\n  char *v8; // rdi\n  void *result; // rax\n  char *v10; // rdi\n  unsigned __int64 v11; // rdi\n  size_t v12; // rbx\n  char *v14; // r14\n  char *v15; // rdi\n\n  v4 = a3 - (_QWORD)a2; /*0x142968afc*/\n  v5 = (char *)*a1; /*0x142968aff*/\n  if ( v4 <= (_BYTE *)a1[2] - v5 ) /*0x142968b0c*/\n  {\n    v11 = (_BYTE *)a1[1] - v5; /*0x142968b39*/\n    v12 = v4 - v11; /*0x142968b3f*/\n    if ( v4 <= v11 ) /*0x142968b42*/\n    {\n      v10 = &v5[v4]; /*0x142968b69*/\n      result = memmove(v5, a2, v4); /*0x142968b6d*/\n    }\n    else\n    {\n      memmove(v5, a2, (_BYTE *)a1[1] - v5); /*0x142968b4a*/\n      v14 = &a2[v11]; /*0x142968b4f*/\n      v15 = (char *)a1[1]; /*0x142968b52*/\n      result = memmove(v15, v14, v12); /*0x142968b5f*/\n      v10 = &v15[v12]; /*0x142968b64*/\n    }\n  }\n  else\n  {\n    v7 = v4; /*0x142968b17*/\n    sub_1410EEF00(a1, v4); /*0x142968b1a*/\n    v8 = (char *)*a1; /*0x142968b1f*/\n    result = memmove(*a1, a2, v7); /*0x142968b2b*/\n    v10 = &v8[v7]; /*0x142968b30*/\n  }\n  a1[1] = v10; /*0x142968b72*/\n  return result; /*0x142968b76*/\n}",
  "refs": [
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1410eef00",
      "name": "sub_1410EEF00"
    }
  ]
}
```
