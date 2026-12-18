# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x142319A80",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_142319A80(__int64 a1, size_t *a2, size_t *a3)\n{\n  size_t v3; // rsi\n  const void *v4; // r9\n  void *v5; // rsi\n  size_t v6; // rdi\n  const void *v7; // r9\n  unsigned __int64 v8; // rax\n  char *v9; // rax\n  unsigned __int64 v10; // rax\n  _QWORD *v11; // rcx\n  unsigned __int64 v12; // rax\n  _QWORD *v13; // rcx\n  void *v16; // [rsp+30h] [rbp-20h]\n\n  *(_QWORD *)(a1 + 16) = 3; /*0x142319a98*/\n  *(_QWORD *)(a1 + 24) = 15; /*0x142319aa0*/\n  *(_OWORD *)a1 = xmmword_150391BC0; /*0x142319aaf*/\n  *(_OWORD *)(a1 + 32) = 0; /*0x142319ab5*/\n  *(_QWORD *)(a1 + 48) = 0; /*0x142319ab9*/\n  *(_QWORD *)(a1 + 56) = 15; /*0x142319ac1*/\n  *(_OWORD *)(a1 + 64) = 0; /*0x142319acd*/\n  *(_QWORD *)(a1 + 80) = 0; /*0x142319ad1*/\n  *(_QWORD *)(a1 + 88) = 15; /*0x142319ad9*/\n  *(_OWORD *)(a1 + 96) = 0; /*0x142319ae1*/\n  *(_QWORD *)(a1 + 112) = 0; /*0x142319ae5*/\n  *(_QWORD *)(a1 + 120) = 15; /*0x142319af1*/\n  v16 = (void *)(a1 + 64); /*0x142319afd*/\n  if ( (size_t *)(a1 + 64) != a2 ) /*0x142319b04*/\n  {\n    v3 = a2[2]; /*0x142319b0a*/\n    v4 = a2; /*0x142319b13*/\n    if ( a2[3] >= 0x10 ) /*0x142319b16*/\n      v4 = (const void *)*a2; /*0x142319b18*/\n    if ( v3 <= 0xF ) /*0x142319b1f*/\n    {\n      *(_QWORD *)(a1 + 80) = v3; /*0x142319b34*/\n      memmove(v16, v4, v3); /*0x142319b42*/\n      *(_BYTE *)(a1 + v3 + 64) = 0; /*0x142319b47*/\n    }\n    else\n    {\n      sub_1408D3000(v16, a2[2], a3, v4); /*0x142319b28*/\n    }\n  }\n  v5 = (void *)(a1 + 96); /*0x142319b50*/\n  if ( (size_t *)(a1 + 96) != a3 ) /*0x142319b58*/\n  {\n    v6 = a3[2]; /*0x142319b5e*/\n    v7 = a3; /*0x142319b67*/\n    if ( a3[3] >= 0x10 ) /*0x142319b6a*/\n      v7 = (const void *)*a3; /*0x142319b6c*/\n    v8 = *(_QWORD *)(a1 + 120); /*0x142319b73*/\n    if ( v6 <= v8 ) /*0x142319b7a*/\n    {\n      if ( v8 >= 0x10 ) /*0x142319b8e*/\n        v5 = *(void **)(a1 + 96); /*0x142319b90*/\n      *(_QWORD *)(a1 + 112) = v6; /*0x142319b94*/\n      memmove(v5, v7, v6); /*0x142319ba1*/\n      *((_BYTE *)v5 + v6) = 0; /*0x142319ba6*/\n    }\n    else\n    {\n      sub_1408D3000(a1 + 96, a3[2], a3, v7); /*0x142319b82*/\n    }\n  }\n  if ( *(_QWORD *)(a1 + 56) >= 0x15u ) /*0x142319bb3*/\n  {\n    v9 = *(char **)(a1 + 32); /*0x142319bcd*/\n    *(_QWORD *)(a1 + 48) = 21; /*0x142319bd1*/\n    strcpy(v9, \"Signaling_WebRtc_v1_0\"); /*0x142319be0*/\n  }\n  else\n  {\n    sub_1408D3000(a1 + 32, 21, a3, \"Signaling_WebRtc_v1_0\"); /*0x142319bc5*/\n  }\n  v10 = a2[3]; /*0x142319bf9*/\n  if ( v10 >= 0x10 ) /*0x142319c05*/\n  {\n    v11 = (_QWORD *)*a2; /*0x142319c07*/\n    if ( v10 + 1 >= 0x1000 ) /*0x142319c15*/\n    {\n      if ( (unsigned __int64)v11 - *(v11 - 1) - 8 >= 0x20 ) /*0x142319c26*/\n        goto LABEL_29; /*0x142319c26*/\n      v11 = (_QWORD *)*(v11 - 1); /*0x142319c2f*/\n    }\n    sub_1500BAE10(v11); /*0x142319c32*/\n  }\n  a2[2] = 0; /*0x142319c37*/\n  a2[3] = 15; /*0x142319c3f*/\n  *(_BYTE *)a2 = 0; /*0x142319c47*/\n  v12 = a3[3]; /*0x142319c4e*/\n  if ( v12 >= 0x10 ) /*0x142319c56*/\n  {\n    v13 = (_QWORD *)*a3; /*0x142319c58*/\n    if ( v12 + 1 < 0x1000 ) /*0x142319c66*/\n    {\nLABEL_27:\n      sub_1500BAE10(v13); /*0x142319c83*/\n      return a1; /*0x142319c83*/\n    }\n    if ( (unsigned __int64)v13 - *(v13 - 1) - 8 < 0x20 ) /*0x142319c77*/\n    {\n      v13 = (_QWORD *)*(v13 - 1); /*0x142319c80*/\n      goto LABEL_27; /*0x142319c80*/\n    }\nLABEL_29:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142319c93*/\n  }\n  return a1; /*0x142319c8b*/\n}",
  "refs": [
    {
      "addr": "0x150391bc0",
      "name": "xmmword_150391BC0"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1408d3000",
      "name": "sub_1408D3000"
    },
    {
      "addr": "0x150b414e9",
      "name": "aSignalingWebrt",
      "string": "Signaling_WebRtc_v1_0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
