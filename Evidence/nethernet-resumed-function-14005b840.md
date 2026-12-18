# NetherNet resumed function-14005b840

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x14005B840",
  "code": "__int64 __fastcall sub_14005B840(__int64 a1, __int64 a2, __int64 a3)\n{\n  int v3; // eax\n  int *v4; // r10\n  int v5; // r9d\n  __int64 v7; // r9\n  __int64 (__fastcall *v8)(_QWORD); // rax\n  __int64 (*v9)(void); // rax\n\n  if ( !a3 ) /*0x14005b848*/\n    return 1; /*0x14005b8a0*/\n  v3 = *(_DWORD *)(a1 + 24); /*0x14005b84a*/\n  if ( (v3 & 0x800) != 0 ) /*0x14005b852*/\n    goto LABEL_10; /*0x14005b852*/\n  v4 = *(int **)(a1 + 40); /*0x14005b854*/\n  if ( v4 && (v5 = *v4, (*v4 & 0xC1F0) != 0) && *((_QWORD *)v4 + 6) ) /*0x14005b869*/\n  {\n    if ( v5 != 256 ) /*0x14005b877*/\n    {\n      if ( v5 == 128 ) /*0x14005b884*/\n        return sub_140130970(); /*0x14005b88f*/\n      goto LABEL_10; /*0x14005b884*/\n    }\n    return sub_140130B20(); /*0x14005b946*/\n  }\n  else\n  {\n    v7 = *(_QWORD *)(a1 + 8); /*0x14005b8da*/\n    if ( v7 && (v3 & 0x100) == 0 && *(_QWORD *)(v7 + 104) ) /*0x14005b8ea*/\n    {\n      v8 = *(__int64 (__fastcall **)(_QWORD))(v7 + 136); /*0x14005b8f1*/\n      if ( !v8 ) /*0x14005b8fb*/\n      {\nLABEL_10:\n        sub_14010DEA0(); /*0x14005b8a1*/\n        sub_14010DFD0(\"crypto\\\\evp\\\\digest.c\"); /*0x14005b8b9*/\n        sub_14010E0E0(6, 189, 0); /*0x14005b8cd*/\n        return 0; /*0x14005b8d9*/\n      }\n      return v8(*(_QWORD *)(a1 + 56)); /*0x14005b906*/\n    }\n    else\n    {\n      v9 = *(__int64 (**)(void))(a1 + 48); /*0x14005b909*/\n      if ( v9 ) /*0x14005b910*/\n        return v9(); /*0x14005b917*/\n      else\n        return 0; /*0x14005b91c*/\n    }\n  }\n}",
  "refs": [
    {
      "addr": "0x140130970",
      "name": "sub_140130970"
    },
    {
      "addr": "0x140130b20",
      "name": "sub_140130B20"
    },
    {
      "addr": "0x14010dea0",
      "name": "sub_14010DEA0"
    },
    {
      "addr": "0x14010dfd0",
      "name": "sub_14010DFD0"
    },
    {
      "addr": "0x150914ec2",
      "name": "aCryptoEvpDiges",
      "string": "crypto\\evp\\digest.c"
    },
    {
      "addr": "0x14010e0e0",
      "name": "sub_14010E0E0"
    }
  ]
}
```
