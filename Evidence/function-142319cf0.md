# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x142319CF0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_142319CF0(__int64 a1, _QWORD *a2, _QWORD *a3)\n{\n  void *v5; // rsi\n  __int64 v6; // r8\n  __int64 v7; // rdx\n  void *v8; // rcx\n  size_t v9; // r14\n  __int64 v10; // r15\n  size_t v11; // rbx\n  unsigned __int64 v12; // rax\n  void *v13; // r14\n  size_t v14; // rdi\n  void *v15; // rbx\n  unsigned __int64 v16; // rax\n  __int64 v17; // r8\n  char *v18; // rax\n  _DWORD v20[24]; // [rsp+20h] [rbp-60h] BYREF\n  __int64 v21; // [rsp+80h] [rbp+0h]\n  _DWORD *v22; // [rsp+88h] [rbp+8h]\n  const char *v23; // [rsp+90h] [rbp+10h]\n  __int64 v24; // [rsp+98h] [rbp+18h]\n  _DWORD v25[2]; // [rsp+A0h] [rbp+20h] BYREF\n  unsigned __int64 v26; // [rsp+A8h] [rbp+28h]\n  void *v27; // [rsp+B0h] [rbp+30h]\n  __int64 v28; // [rsp+B8h] [rbp+38h]\n  __int64 v29; // [rsp+C0h] [rbp+40h]\n\n  v29 = -2; /*0x142319d07*/\n  *(_QWORD *)(a1 + 16) = 3; /*0x142319d15*/\n  *(_QWORD *)(a1 + 24) = 15; /*0x142319d1d*/\n  *(_OWORD *)a1 = xmmword_150391BC0; /*0x142319d2c*/\n  v28 = a1; /*0x142319d2f*/\n  v5 = (void *)(a1 + 32); /*0x142319d33*/\n  sub_141DC9CD0(v25, 0); /*0x142319d3d*/\n  v20[0] = v25[1]; /*0x142319d67*/\n  v20[4] = HIWORD(v25[0]); /*0x142319d6a*/\n  v20[8] = LOWORD(v25[0]); /*0x142319d6e*/\n  v20[12] = HIWORD(v26); /*0x142319d72*/\n  v20[16] = v26 >> 16; /*0x142319d75*/\n  v20[20] = (unsigned __int16)v26; /*0x142319d79*/\n  v21 = 1188114; /*0x142319d7c*/\n  v22 = v20; /*0x142319d88*/\n  v23 = \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}\"; /*0x142319d93*/\n  v24 = 40; /*0x142319d97*/\n  sub_140005C70(v5); /*0x142319da9*/\n  v7 = v28; /*0x142319db2*/\n  *(_OWORD *)(v28 + 64) = 0; /*0x142319db6*/\n  *(_QWORD *)(v7 + 80) = 0; /*0x142319dba*/\n  *(_QWORD *)(v7 + 88) = 15; /*0x142319dc2*/\n  v27 = (void *)(v7 + 96); /*0x142319dce*/\n  *(_OWORD *)(v7 + 96) = 0; /*0x142319dd2*/\n  *(_QWORD *)(v7 + 112) = 0; /*0x142319dd6*/\n  *(_QWORD *)(v7 + 120) = 15; /*0x142319dde*/\n  v8 = (void *)(v7 + 128); /*0x142319de6*/\n  *(_OWORD *)(v7 + 128) = 0; /*0x142319ded*/\n  *(_QWORD *)(v7 + 144) = 0; /*0x142319df4*/\n  *(_QWORD *)(v7 + 152) = 15; /*0x142319dff*/\n  *(_OWORD *)(v7 + 160) = 0; /*0x142319e0a*/\n  *(_QWORD *)(v7 + 176) = 0; /*0x142319e11*/\n  *(_QWORD *)(v7 + 184) = 15; /*0x142319e1c*/\n  if ( (_QWORD *)(v7 + 128) == a2 ) /*0x142319e2a*/\n  {\nLABEL_6:\n    if ( v27 == a3 ) /*0x142319e54*/\n      goto LABEL_16; /*0x142319e54*/\n    goto LABEL_9; /*0x142319e54*/\n  }\n  v9 = a2[2]; /*0x142319e2c*/\n  if ( a2[3] >= 0x10u ) /*0x142319e35*/\n    a2 = (_QWORD *)*a2; /*0x142319e37*/\n  v10 = v28; /*0x142319e3a*/\n  if ( v9 > 0xF ) /*0x142319e42*/\n  {\n    sub_1408D3000(v8, v9, v6, a2); /*0x142319e4a*/\n    goto LABEL_6; /*0x142319e4a*/\n  }\n  *(_QWORD *)(v28 + 144) = v9; /*0x142319e58*/\n  memmove(v8, a2, v9); /*0x142319e65*/\n  *(_BYTE *)(v10 + v9 + 128) = 0; /*0x142319e6a*/\n  if ( v27 == a3 ) /*0x142319e77*/\n    goto LABEL_16; /*0x142319e77*/\nLABEL_9:\n  v11 = a3[2]; /*0x142319e79*/\n  if ( a3[3] >= 0x10u ) /*0x142319e82*/\n    a3 = (_QWORD *)*a3; /*0x142319e84*/\n  v12 = *(_QWORD *)(v28 + 120); /*0x142319e8b*/\n  if ( v11 <= v12 ) /*0x142319e92*/\n  {\n    v13 = v27; /*0x142319ea6*/\n    if ( v12 >= 0x10 ) /*0x142319eae*/\n      v13 = *(void **)(v28 + 96); /*0x142319eb0*/\n    *(_QWORD *)(v28 + 112) = v11; /*0x142319eb4*/\n    memmove(v13, a3, v11); /*0x142319ec1*/\n    *((_BYTE *)v13 + v11) = 0; /*0x142319ec6*/\n  }\n  else\n  {\n    sub_1408D3000(v27, v11, v6, a3); /*0x142319e9e*/\n  }\nLABEL_16:\n  v14 = *(_QWORD *)(v28 + 48); /*0x142319ecb*/\n  if ( *(_QWORD *)(v28 + 56) >= 0x10u ) /*0x142319ed8*/\n    v5 = *(void **)(v28 + 32); /*0x142319eda*/\n  v15 = (void *)(v28 + 160); /*0x142319ede*/\n  v16 = *(_QWORD *)(v28 + 184); /*0x142319ee5*/\n  if ( v14 <= v16 ) /*0x142319eef*/\n  {\n    if ( v16 >= 0x10 ) /*0x142319f06*/\n      v15 = *(void **)(v28 + 160); /*0x142319f08*/\n    *(_QWORD *)(v28 + 176) = v14; /*0x142319f0f*/\n    memmove(v15, v5, v14); /*0x142319f1f*/\n    *((_BYTE *)v15 + v14) = 0; /*0x142319f24*/\n  }\n  else\n  {\n    sub_1408D3000(v28 + 160, *(_QWORD *)(v28 + 48), v6, v5); /*0x142319efa*/\n  }\n  if ( *(_QWORD *)(v28 + 88) >= 0x20u ) /*0x142319f31*/\n  {\n    v18 = *(char **)(v28 + 64); /*0x142319f4b*/\n    *(_QWORD *)(v28 + 80) = 32; /*0x142319f4f*/\n    strcpy(v18, \"Signaling_SendClientMessage_v1_0\"); /*0x142319f69*/\n  }\n  else\n  {\n    sub_1408D3000(v28 + 64, 32, v17, \"Signaling_SendClientMessage_v1_0\"); /*0x142319f43*/\n  }\n  return v28; /*0x142319f74*/\n}",
  "refs": [
    {
      "addr": "0x150391bc0",
      "name": "xmmword_150391BC0"
    },
    {
      "addr": "0x141dc9cd0",
      "name": "sub_141DC9CD0"
    },
    {
      "addr": "0x1507e11d0",
      "name": "a08x04x04x04x08",
      "string": "{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}"
    },
    {
      "addr": "0x140005c70",
      "name": "sub_140005C70"
    },
    {
      "addr": "0x1408d3000",
      "name": "sub_1408D3000"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x150b414aa",
      "name": "aSignalingSendc",
      "string": "Signaling_SendClientMessage_v1_0"
    }
  ]
}
```
