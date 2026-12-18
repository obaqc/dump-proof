# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x142366BB0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_142366BB0(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int64 (__fastcall *v4)(); // rax\n  void (__fastcall *v5)(__int64); // rax\n  __int64 v6; // rax\n  __int64 v7; // r8\n  __int64 (__fastcall *v8)(); // rcx\n  __int64 v9; // rcx\n  __int64 v10; // r14\n  __int64 v12; // [rsp+20h] [rbp-10h]\n\n  v4 = *(__int64 (__fastcall **)())(a3 + 56); /*0x142366bd0*/\n  if ( v4 ) /*0x142366bd7*/\n  {\n    if ( *(_QWORD *)(a3 + 48) ) /*0x142366bd9*/\n      return _guard_dispatch_icall_fptr(); /*0x142366be0*/\n    goto LABEL_12; /*0x142366be0*/\n  }\n  v5 = *(void (__fastcall **)(__int64))(a3 + 24); /*0x142366beb*/\n  if ( v5 ) /*0x142366bf2*/\n    v5(a3); /*0x142366bf7*/\n  *(_QWORD *)(a3 + 16) = &sub_142366E10; /*0x142366c04*/\n  *(_DWORD *)(a3 + 32) = -1151297253; /*0x142366c08*/\n  *(_QWORD *)(a3 + 24) = sub_142367030; /*0x142366c16*/\n  *(_BYTE *)(a3 + 36) = 1; /*0x142366c1a*/\n  v6 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 72); /*0x142366c31*/\n  if ( !v6 ) /*0x142366c3a*/\n  {\n    sub_141320A60(72); /*0x142366d14*/\n    v6 = 0; /*0x142366d19*/\n  }\n  v12 = v6; /*0x142366c40*/\n  *(_QWORD *)(v6 + 16) = 3; /*0x142366c44*/\n  *(_QWORD *)(v6 + 24) = 15; /*0x142366c4c*/\n  *(_OWORD *)v6 = xmmword_150391BC0; /*0x142366c5b*/\n  *(_OWORD *)(v6 + 32) = 0; /*0x142366c68*/\n  *(_QWORD *)(v6 + 48) = 0; /*0x142366c6c*/\n  *(_QWORD *)(v6 + 56) = 15; /*0x142366c74*/\n  sub_1408D3000(v6 + 32, 16, v7, \"System_Ping_v1_0\"); /*0x142366c88*/\n  *(_QWORD *)a3 = v12; /*0x142366c92*/\n  v8 = *(__int64 (__fastcall **)())(a3 + 56); /*0x142366c95*/\n  v4 = sub_142366DF0; /*0x142366c99*/\n  *(_QWORD *)(a3 + 56) = sub_142366DF0; /*0x142366ca0*/\n  if ( v8 == sub_142366DF0 ) /*0x142366ca7*/\n    v9 = *(_QWORD *)(a3 + 48); /*0x142366ca9*/\n  else\n    v9 = 0; /*0x142366caf*/\n  *(_QWORD *)(a3 + 48) = v9; /*0x142366cb1*/\n  if ( !v9 ) /*0x142366cb8*/\n  {\nLABEL_12:\n    v10 = *(_QWORD *)(a3 + 40); /*0x142366cba*/\n    ((void (__fastcall *)(_QWORD, __int64, _QWORD))v4)(0, a3, 0); /*0x142366cc6*/\n    if ( !*(_QWORD *)(a3 + 48) ) /*0x142366ccd*/\n      sub_14092B250(v10); /*0x142366cd9*/\n  }\n  return _guard_dispatch_icall_fptr(); /*0x142366cff*/\n}",
  "refs": [
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x142366e10",
      "name": "sub_142366E10"
    },
    {
      "addr": "0x142367030",
      "name": "sub_142367030"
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
      "addr": "0x1408d3000",
      "name": "sub_1408D3000"
    },
    {
      "addr": "0x150b41441",
      "name": "aSystemPingV10",
      "string": "System_Ping_v1_0"
    },
    {
      "addr": "0x142366df0",
      "name": "sub_142366DF0"
    },
    {
      "addr": "0x14092b250",
      "name": "sub_14092B250"
    }
  ]
}
```
