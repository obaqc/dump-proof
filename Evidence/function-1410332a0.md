# IDA function capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x1410332A0",
  "code": "_OWORD *__fastcall sub_1410332A0(__int64 a1, _OWORD *a2)\n{\n  __int64 v3; // rax\n  __int128 *v4; // rcx\n  __int128 v5; // xmm0\n  __int64 v6; // rcx\n  __int128 v8; // [rsp+30h] [rbp-A8h] BYREF\n  __int64 v9; // [rsp+40h] [rbp-98h]\n  unsigned __int64 v10; // [rsp+48h] [rbp-90h]\n  _QWORD v11[2]; // [rsp+50h] [rbp-88h] BYREF\n  _QWORD v12[3]; // [rsp+60h] [rbp-78h] BYREF\n  int v13; // [rsp+78h] [rbp-60h]\n  _BYTE v14[88]; // [rsp+80h] [rbp-58h] BYREF\n\n  (*(void (__fastcall **)(__int64, _BYTE *))(*(_QWORD *)a1 + 16LL))(a1, v14); /*0x1410332be*/\n  v8 = 0; /*0x1410332c7*/\n  v9 = 0; /*0x1410332cc*/\n  v10 = 15; /*0x1410332d5*/\n  v12[0] = 0xD0DFF44F59F6ADBBuLL; /*0x1410332e8*/\n  v12[1] = \"-\"; /*0x1410332f4*/\n  v12[2] = 1; /*0x1410332f9*/\n  v13 = 13; /*0x141033302*/\n  v11[0] = sub_1408E3B90; /*0x141033311*/\n  v11[1] = sub_140CE7750; /*0x14103331d*/\n  v3 = sub_140CE7680((unsigned int)v14, 2, 45, (unsigned int)v11, (__int64)v12); /*0x14103333f*/\n  v4 = &v8; /*0x141033348*/\n  if ( *(_BYTE *)(v3 + 64) ) /*0x141033344*/\n    v4 = (__int128 *)v3; /*0x14103334d*/\n  v5 = *v4; /*0x141033351*/\n  a2[1] = v4[1]; /*0x141033358*/\n  *a2 = v5; /*0x14103335c*/\n  *((_QWORD *)v4 + 2) = 0; /*0x14103335f*/\n  *((_QWORD *)v4 + 3) = 15; /*0x141033367*/\n  *(_BYTE *)v4 = 0; /*0x14103336f*/\n  if ( v10 >= 0x10 ) /*0x14103337b*/\n  {\n    v6 = v8; /*0x14103337d*/\n    if ( v10 + 1 >= 0x1000 ) /*0x14103338d*/\n    {\n      if ( (unsigned __int64)(v8 - 8 - *(_QWORD *)(v8 - 8)) >= 0x20 ) /*0x14103339e*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1410333dc*/\n      v6 = *(_QWORD *)(v8 - 8); /*0x1410333a7*/\n    }\n    sub_1500BAE10(v6); /*0x1410333aa*/\n  }\n  sub_140CE9260(v14); /*0x1410333b7*/\n  return a2; /*0x1410333bf*/\n}",
  "refs": [
    {
      "addr": "0x150b8482d",
      "name": "asc_150B8482D",
      "string": "----------------"
    },
    {
      "addr": "0x1408e3b90",
      "name": "sub_1408E3B90"
    },
    {
      "addr": "0x140ce7750",
      "name": "sub_140CE7750"
    },
    {
      "addr": "0x140ce7680",
      "name": "sub_140CE7680"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x140ce9260",
      "name": "sub_140CE9260"
    }
  ]
}
```
