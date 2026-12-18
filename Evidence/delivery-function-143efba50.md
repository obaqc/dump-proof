# Delivery investigation pseudocode

Windows Client 26.70.i64; session ab1c78d6; AMD64. Recovered types are approximations.

```json
{
  "addr": "0x143EFBA50",
  "code": "__int64 __fastcall sub_143EFBA50(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int128 v3; // xmm0\n  __int64 result; // rax\n  __int64 (__fastcall **v6)(); // [rsp+28h] [rbp-50h] BYREF\n  __int128 v7; // [rsp+30h] [rbp-48h]\n  __int128 v8; // [rsp+40h] [rbp-38h]\n  int v9; // [rsp+50h] [rbp-28h]\n  __int128 v10; // [rsp+58h] [rbp-20h]\n  int v11; // [rsp+68h] [rbp-10h]\n\n  if ( *(_BYTE *)(a3 + 56) == 1 ) /*0x143efba5a*/\n  {\n    v9 = *(_DWORD *)(a3 + 40); /*0x143efba60*/\n    v3 = *(_OWORD *)(a3 + 8); /*0x143efba64*/\n    v8 = *(_OWORD *)(a3 + 24); /*0x143efba6e*/\n    v7 = v3; /*0x143efba73*/\n    v6 = off_150447F90; /*0x143efba7f*/\n    v10 = *(_OWORD *)(a3 + 48); /*0x143efba89*/\n    v11 = *(_DWORD *)(a3 + 64); /*0x143efba92*/\n    result = (*(__int64 (__fastcall **)(_QWORD, __int64 (__fastcall ***)()))(**(_QWORD **)(a1 + 128) + 32LL))( /*0x143efbaac*/\n               *(_QWORD *)(a1 + 128),\n               &v6);\n    *(_BYTE *)(a3 + 17) = 1; /*0x143efbab2*/\n  }\n  return result; /*0x143efbab6*/\n}",
  "refs": [
    {
      "addr": "0x150447f90",
      "name": "off_150447F90"
    }
  ]
}
```
