# NetherNet function 0x142981020

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142981020",
  "code": "// Hidden C++ exception states: #wind=2\nvoid __fastcall sub_142981020(__int64 a1, __int64 a2)\n{\n  int v4; // eax\n  _QWORD *v5; // rbx\n  _QWORD *v6; // r14\n  __int64 v7; // rcx\n  __int64 v8; // rcx\n  __int64 v9; // rcx\n  __int64 v10; // r8\n  __int64 v11; // r9\n  __int128 v12; // [rsp+30h] [rbp-50h] BYREF\n  __int64 v13; // [rsp+40h] [rbp-40h]\n  _QWORD v14[4]; // [rsp+48h] [rbp-38h] BYREF\n  _QWORD v15[2]; // [rsp+68h] [rbp-18h] BYREF\n  _QWORD v16[2]; // [rsp+78h] [rbp-8h] BYREF\n  _QWORD v17[3]; // [rsp+88h] [rbp+8h] BYREF\n  unsigned __int64 v18; // [rsp+A0h] [rbp+20h]\n  _QWORD v19[3]; // [rsp+A8h] [rbp+28h] BYREF\n  unsigned __int64 v20; // [rsp+C0h] [rbp+40h]\n  __int64 v21; // [rsp+C8h] [rbp+48h]\n\n  v21 = -2; /*0x142981035*/\n  if ( *(_QWORD *)(a1 + 16) ) /*0x14298103d*/\n  {\n    v4 = *(unsigned __int8 *)(a1 + 40); /*0x14298104e*/\n    if ( *(_BYTE *)(a2 + 16) != (_BYTE)v4 ) /*0x142981055*/\n      goto LABEL_10; /*0x142981055*/\n    if ( *(unsigned __int8 *)(a1 + 40) <= 1u ) /*0x14298105a*/\n    {\n      if ( !*(_BYTE *)(a1 + 40) || *(_QWORD *)a2 == *(_QWORD *)(a1 + 24) ) /*0x14298106b*/\n        return; /*0x14298106b*/\nLABEL_10:\n      v5 = v17; /*0x142981092*/\n      sub_14296A6A0(a2, v17); /*0x14298109c*/\n      v6 = v19; /*0x1429810a5*/\n      sub_14006FCF0(*(void **)(a2 + 24), v19); /*0x1429810ac*/\n      if ( v20 >= 0x10 ) /*0x1429810bb*/\n        v6 = (_QWORD *)v19[0]; /*0x1429810bd*/\n      v14[0] = v6; /*0x1429810c5*/\n      v14[1] = v19[2]; /*0x1429810c9*/\n      if ( v18 >= 0x10 ) /*0x1429810d6*/\n        v5 = (_QWORD *)v17[0]; /*0x1429810d8*/\n      v14[2] = v5; /*0x1429810dc*/\n      v14[3] = v17[2]; /*0x1429810e0*/\n      v15[0] = 221; /*0x1429810e4*/\n      v15[1] = v14; /*0x1429810f0*/\n      v16[0] = \"Received discovery response from \\\"{}\\\" with network id \\\"{}\\\"\"; /*0x1429810fb*/\n      v16[1] = 58; /*0x1429810ff*/\n      (*(void (__fastcall **)(__int64, __int64, _QWORD *, _QWORD *))(*(_QWORD *)(a1 - 64) + 64LL))(a1 - 64, 5, v16, v15); /*0x14298111b*/\n      if ( v20 >= 0x10 ) /*0x14298112a*/\n      {\n        v7 = v19[0]; /*0x14298112c*/\n        if ( v20 + 1 >= 0x1000 ) /*0x14298113b*/\n        {\n          if ( (unsigned __int64)(v19[0] - 8LL - *(_QWORD *)(v19[0] - 8LL)) >= 0x20 ) /*0x14298114c*/\n            goto LABEL_26; /*0x14298114c*/\n          v7 = *(_QWORD *)(v19[0] - 8LL); /*0x142981159*/\n        }\n        sub_1500BAE10(v7); /*0x14298115c*/\n      }\n      if ( v18 < 0x10 ) /*0x142981169*/\n      {\nLABEL_24:\n        v9 = *(_QWORD *)(a1 + 16); /*0x14298119c*/\n        v10 = *(_QWORD *)(a2 + 32); /*0x1429811a4*/\n        v11 = (unsigned int)(*(_DWORD *)(a2 + 40) - v10); /*0x1429811a8*/\n        v13 = *(_QWORD *)(a2 + 16); /*0x1429811af*/\n        v12 = *(_OWORD *)a2; /*0x1429811b6*/\n        (*(void (__fastcall **)(__int64, __int128 *, __int64, __int64))(*(_QWORD *)v9 + 56LL))(v9, &v12, v10, v11); /*0x1429811c5*/\n        return; /*0x1429811c5*/\n      }\n      v8 = v17[0]; /*0x14298116b*/\n      if ( v18 + 1 < 0x1000 ) /*0x14298117a*/\n      {\nLABEL_23:\n        sub_1500BAE10(v8); /*0x142981197*/\n        goto LABEL_24; /*0x142981197*/\n      }\n      if ( (unsigned __int64)(v17[0] - 8LL - *(_QWORD *)(v17[0] - 8LL)) < 0x20 ) /*0x14298118b*/\n      {\n        v8 = *(_QWORD *)(v17[0] - 8LL); /*0x142981194*/\n        goto LABEL_23; /*0x142981194*/\n      }\nLABEL_26:\n      invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1429811da*/\n    }\n    if ( v4 == 2 && (*(_QWORD *)a2 != *(_QWORD *)(a1 + 24) || *(_QWORD *)(a2 + 8) != *(_QWORD *)(a1 + 32)) ) /*0x14298108c*/\n      goto LABEL_10; /*0x14298108c*/\n  }\n}",
  "refs": [
    {
      "addr": "0x14296a6a0",
      "name": "sub_14296A6A0"
    },
    {
      "addr": "0x14006fcf0",
      "name": "sub_14006FCF0"
    },
    {
      "addr": "0x150ba8cb4",
      "name": "aReceivedDiscov_0",
      "string": "Received discovery response from \"{}\" with network id \"{}\""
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
