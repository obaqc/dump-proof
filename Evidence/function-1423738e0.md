# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x1423738E0",
  "code": "__int64 __fastcall sub_1423738E0(__int64 a1, __int64 a2, __int64 a3, __int64 a4)\n{\n  __int64 result; // rax\n\n  result = a1; /*0x1423738e0*/\n  if ( a3 == 0 || a4 == 0 ) /*0x1423738ec*/\n  {\n    *(_QWORD *)(a1 + 16) = sub_142373340; /*0x142373922*/\n    *(_DWORD *)(a1 + 32) = 1256482372; /*0x142373926*/\n    *(_QWORD *)(a1 + 24) = 0; /*0x14237392d*/\n    if ( a3 ) /*0x142373938*/\n    {\n      *(_BYTE *)(a1 + 36) = 3; /*0x14237393a*/\n      *(_QWORD *)a1 = a3; /*0x14237393e*/\n    }\n    else\n    {\n      *(_BYTE *)(a1 + 36) = 4; /*0x142373943*/\n      *(_QWORD *)a1 = a4; /*0x142373947*/\n    }\n  }\n  else\n  {\n    *(_QWORD *)(a1 + 16) = sub_142373340; /*0x1423738fc*/\n    *(_DWORD *)(a1 + 32) = 1256482372; /*0x142373900*/\n    *(_QWORD *)(a1 + 24) = sub_142373510; /*0x14237390e*/\n    *(_BYTE *)(a1 + 36) = 1; /*0x142373912*/\n    *(_QWORD *)a1 = a3; /*0x142373916*/\n  }\n  *(_QWORD *)(a1 + 40) = a2; /*0x14237394a*/\n  *(_QWORD *)(a1 + 48) = 0; /*0x14237394e*/\n  *(_QWORD *)(a1 + 56) = sub_142373180; /*0x14237395d*/\n  return result; /*0x142373961*/\n}",
  "refs": [
    {
      "addr": "0x142373340",
      "name": "sub_142373340"
    },
    {
      "addr": "0x142373510",
      "name": "sub_142373510"
    },
    {
      "addr": "0x142373180",
      "name": "sub_142373180"
    }
  ]
}
```
