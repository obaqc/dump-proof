# NetherNet function 0x142A857A0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142A857A0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_142A857A0(__int64 a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  int v5; // esi\n  int v6; // edi\n  __int64 v7; // r14\n  unsigned int v8; // ebx\n  _QWORD v10[4]; // [rsp+28h] [rbp-58h] BYREF\n  int v11; // [rsp+48h] [rbp-38h]\n  char v12; // [rsp+4Ch] [rbp-34h]\n  __int64 v13; // [rsp+50h] [rbp-30h]\n  __int64 v14; // [rsp+58h] [rbp-28h]\n  __int64 (__fastcall *v15)(); // [rsp+60h] [rbp-20h]\n  _QWORD v16[2]; // [rsp+68h] [rbp-18h] BYREF\n  _QWORD v17[3]; // [rsp+78h] [rbp-8h] BYREF\n  void (__fastcall *v18)(_QWORD *); // [rsp+90h] [rbp+10h]\n  int v19; // [rsp+98h] [rbp+18h]\n  char v20; // [rsp+9Ch] [rbp+1Ch]\n  __int64 v21; // [rsp+A0h] [rbp+20h]\n  __int64 v22; // [rsp+A8h] [rbp+28h]\n  __int64 (__fastcall *v23)(); // [rsp+B0h] [rbp+30h]\n  __int64 v24; // [rsp+B8h] [rbp+38h]\n\n  v24 = -2; /*0x142a857b5*/\n  v5 = a2; /*0x142a857c0*/\n  v6 = a1; /*0x142a857c3*/\n  v16[1] = 0; /*0x142a857c6*/\n  v16[0] = off_1503B8550; /*0x142a857d5*/\n  v7 = *(_QWORD *)(a1 + 8) + 24LL; /*0x142a857dd*/\n  v17[2] = sub_1409C4680; /*0x142a857e8*/\n  v19 = -1779859874; /*0x142a857ec*/\n  v18 = nullptr; /*0x142a857f3*/\n  v20 = 4; /*0x142a857fb*/\n  v17[0] = a4; /*0x142a857ff*/\n  v21 = v7; /*0x142a85803*/\n  v22 = 0; /*0x142a85807*/\n  v23 = sub_1409C4660; /*0x142a85816*/\n  if ( !qword_153958688 ) /*0x142a85822*/\n    sub_14092AC20(a1, a2, a3); /*0x142a85824*/\n  v10[2] = &sub_142A85B00; /*0x142a85831*/\n  v10[3] = 0; /*0x142a85835*/\n  v11 = 955700876; /*0x142a8583d*/\n  v12 = 3; /*0x142a85844*/\n  v10[0] = a3; /*0x142a85848*/\n  v13 = v7; /*0x142a8584c*/\n  v14 = 0; /*0x142a85850*/\n  v15 = sub_142A85AE0; /*0x142a8585f*/\n  v8 = sub_142C7DBA0(v6, v5, (unsigned int)v10, (unsigned int)v17, (__int64)v16); /*0x142a85880*/\n  if ( v18 ) /*0x142a85889*/\n    v18(v17); /*0x142a8588f*/\n  return v8; /*0x142a85898*/\n}",
  "refs": [
    {
      "addr": "0x1503b8550",
      "name": "off_1503B8550"
    },
    {
      "addr": "0x1409c4680",
      "name": "sub_1409C4680"
    },
    {
      "addr": "0x1409c4660",
      "name": "sub_1409C4660"
    },
    {
      "addr": "0x14092ac20",
      "name": "sub_14092AC20"
    },
    {
      "addr": "0x153958688",
      "name": "qword_153958688"
    },
    {
      "addr": "0x142a85b00",
      "name": "sub_142A85B00"
    },
    {
      "addr": "0x142a85ae0",
      "name": "sub_142A85AE0"
    },
    {
      "addr": "0x142c7dba0",
      "name": "sub_142C7DBA0"
    }
  ]
}
```
