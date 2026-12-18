# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x14236AA40",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_14236AA40(__int64 a1)\n{\n  __int64 v2; // rax\n  void *v3; // rdi\n  __int64 v4; // rax\n  __int64 v5; // rcx\n  __int64 v6; // r8\n  __int64 result; // rax\n  _DWORD v8[24]; // [rsp+20h] [rbp-60h] BYREF\n  __int64 v9; // [rsp+80h] [rbp+0h]\n  _DWORD *v10; // [rsp+88h] [rbp+8h]\n  const char *v11; // [rsp+90h] [rbp+10h]\n  __int64 v12; // [rsp+98h] [rbp+18h]\n  _DWORD v13[2]; // [rsp+A0h] [rbp+20h] BYREF\n  unsigned __int64 v14; // [rsp+A8h] [rbp+28h]\n  __int64 v15; // [rsp+B0h] [rbp+30h]\n  __int64 v16; // [rsp+B8h] [rbp+38h]\n\n  v16 = -2; /*0x14236aa52*/\n  *(_QWORD *)(a1 + 16) = &sub_14236AC30; /*0x14236aa64*/\n  *(_DWORD *)(a1 + 32) = -2035795665; /*0x14236aa68*/\n  *(_QWORD *)(a1 + 24) = sub_14236ADA0; /*0x14236aa76*/\n  *(_BYTE *)(a1 + 36) = 1; /*0x14236aa7a*/\n  v2 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 104); /*0x14236aa91*/\n  if ( !v2 ) /*0x14236aa9a*/\n  {\n    sub_141320A60(104); /*0x14236ab88*/\n    v2 = 0; /*0x14236ab8d*/\n  }\n  *(_QWORD *)(v2 + 16) = 3; /*0x14236aaa0*/\n  *(_QWORD *)(v2 + 24) = 15; /*0x14236aaa8*/\n  *(_OWORD *)v2 = xmmword_150391BC0; /*0x14236aab7*/\n  v15 = v2; /*0x14236aaba*/\n  v3 = (void *)(v2 + 32); /*0x14236aabe*/\n  sub_141DC9CD0(v13, 0); /*0x14236aac8*/\n  v8[0] = v13[1]; /*0x14236aaf2*/\n  v8[4] = HIWORD(v13[0]); /*0x14236aaf5*/\n  v8[8] = LOWORD(v13[0]); /*0x14236aaf9*/\n  v8[12] = HIWORD(v14); /*0x14236aafd*/\n  v8[16] = v14 >> 16; /*0x14236ab00*/\n  v8[20] = (unsigned __int16)v14; /*0x14236ab04*/\n  v9 = 1188114; /*0x14236ab07*/\n  v10 = v8; /*0x14236ab13*/\n  v11 = \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}\"; /*0x14236ab1e*/\n  v12 = 40; /*0x14236ab22*/\n  sub_140005C70(v3); /*0x14236ab34*/\n  v4 = v15; /*0x14236ab3a*/\n  v5 = v15 + 64; /*0x14236ab41*/\n  *(_OWORD *)(v15 + 64) = 0; /*0x14236ab48*/\n  *(_QWORD *)(v4 + 80) = 0; /*0x14236ab4c*/\n  *(_QWORD *)(v4 + 88) = 15; /*0x14236ab54*/\n  sub_1408D3000(v5, 23, v6, \"Signaling_TurnAuth_v1_0\"); /*0x14236ab68*/\n  result = v15; /*0x14236ab6e*/\n  *(_QWORD *)a1 = v15; /*0x14236ab72*/\n  return result; /*0x14236ab75*/\n}",
  "refs": [
    {
      "addr": "0x14236ac30",
      "name": "sub_14236AC30"
    },
    {
      "addr": "0x14236ada0",
      "name": "sub_14236ADA0"
    },
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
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
      "addr": "0x150b41418",
      "name": "aSignalingTurna",
      "string": "Signaling_TurnAuth_v1_0"
    }
  ]
}
```
