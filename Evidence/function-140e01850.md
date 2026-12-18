# IDA function capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x140E01850",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_140E01850(_QWORD *a1, __int64 a2)\n{\n  unsigned __int64 v4; // rax\n  __int64 v5; // rcx\n  unsigned __int64 v6; // r8\n  unsigned __int64 v7; // rdx\n  bool v8; // r10\n  char v9; // r11\n  char v10; // r9\n  unsigned int v11; // ebx\n  char v12; // r14\n  char v13; // r14\n  int v14; // r10d\n  _BYTE v16[192]; // [rsp+30h] [rbp-50h] BYREF\n  __int64 v17; // [rsp+F0h] [rbp+70h]\n\n  v17 = -2; /*0x140e01867*/\n  v4 = a1[1]; /*0x140e01875*/\n  if ( v4 ) /*0x140e0187c*/\n  {\n    v5 = *a1; /*0x140e01882*/\n    v6 = 0; /*0x140e01885*/\n    v7 = 0; /*0x140e01888*/\n    v8 = 0; /*0x140e0188a*/\n    v9 = 0; /*0x140e0188d*/\n    v10 = 0; /*0x140e01890*/\n    LOBYTE(v11) = 0; /*0x140e01893*/\n    do /*0x140e018af*/\n    {\n      v12 = *(_BYTE *)(v5 + v6); /*0x140e018af*/\n      if ( (v11 & 1) != 0 ) /*0x140e018bb*/\n      {\n        LOBYTE(v11) = 1; /*0x140e018bd*/\n        if ( (v10 & 1) == 0 ) /*0x140e018c3*/\n        {\n          if ( v12 == 92 ) /*0x140e018c9*/\n          {\n            v10 = 1; /*0x140e01973*/\n            goto LABEL_4; /*0x140e01976*/\n          }\n          LOBYTE(v11) = v12 != 34; /*0x140e018d5*/\n        }\n        v10 = 0; /*0x140e018a0*/\n      }\n      else if ( (v9 & 1) != 0 ) /*0x140e018e4*/\n      {\n        if ( v12 == 13 || v12 == 10 ) /*0x140e018f0*/\n          goto LABEL_18; /*0x140e018f0*/\n        v9 = 1; /*0x140e018f2*/\n        LOBYTE(v11) = 0; /*0x140e018f5*/\n      }\n      else\n      {\n        if ( v8 ) /*0x140e01900*/\n        {\n          v8 = 1; /*0x140e01906*/\n          if ( v12 == 42 && v6 + 1 < v4 ) /*0x140e01916*/\n          {\n            v8 = *(_BYTE *)(v5 + v6 + 1) != 47; /*0x140e0191e*/\n            if ( *(_BYTE *)(v5 + v6 + 1) == 47 ) /*0x140e01922*/\n              ++v6; /*0x140e01922*/\n          }\nLABEL_18:\n          LOBYTE(v11) = 0; /*0x140e01930*/\n          v9 = 0; /*0x140e01932*/\n          goto LABEL_4; /*0x140e01935*/\n        }\n        if ( v12 == 34 ) /*0x140e0193e*/\n        {\n          LOBYTE(v11) = 1; /*0x140e0197b*/\nLABEL_31:\n          v9 = 0; /*0x140e019c1*/\n          v8 = 0; /*0x140e019c4*/\n          goto LABEL_4; /*0x140e019c7*/\n        }\n        if ( v12 == 47 ) /*0x140e01944*/\n        {\n          v13 = 15; /*0x140e0194a*/\n          if ( v6 + 1 >= v4 ) /*0x140e01950*/\n            goto LABEL_30; /*0x140e01950*/\n          v14 = *(unsigned __int8 *)(v5 + v6 + 1); /*0x140e01952*/\n          if ( v14 == 47 ) /*0x140e0195b*/\n          {\n            LOBYTE(v11) = 0; /*0x140e019cc*/\n            v9 = 1; /*0x140e019ce*/\n            v8 = 0; /*0x140e019d1*/\n            ++v6; /*0x140e019d4*/\n            goto LABEL_4; /*0x140e019d7*/\n          }\n          if ( v14 != 42 ) /*0x140e01961*/\n          {\nLABEL_30:\n            v7 -= (v13 == 93) & (unsigned __int8)(v7 != 0); /*0x140e019a6*/\n            LOBYTE(v11) = 0; /*0x140e019bf*/\n            goto LABEL_31; /*0x140e019bf*/\n          }\n          v8 = 1; /*0x140e01963*/\n          LOBYTE(v11) = 0; /*0x140e01966*/\n          v9 = 0; /*0x140e01968*/\n          ++v6; /*0x140e0196b*/\n        }\n        else\n        {\n          v13 = v12 & 0xDF; /*0x140e0197f*/\n          if ( v13 != 91 ) /*0x140e01987*/\n            goto LABEL_30; /*0x140e01987*/\n          ++v7; /*0x140e01989*/\n          v11 = 0; /*0x140e0198c*/\n          v9 = 0; /*0x140e0198e*/\n          v8 = 0; /*0x140e01994*/\n          if ( v7 > 0x40 ) /*0x140e0199e*/\n            return v11; /*0x140e0199e*/\n        }\n      }\nLABEL_4:\n      ++v6; /*0x140e018a3*/\n    }\n    while ( v6 < v4 ); /*0x140e018af*/\n  }\n  sub_14000CD60(v16); /*0x140e019dc*/\n  v11 = sub_14000D2D0(v16, *a1, a1[1], a2, 0); /*0x140e01a00*/\n  sub_14000CF60(v16); /*0x140e01a06*/\n  return v11; /*0x140e01a0d*/\n}",
  "refs": [
    {
      "addr": "0x14000cd60",
      "name": "sub_14000CD60"
    },
    {
      "addr": "0x14000d2d0",
      "name": "sub_14000D2D0"
    },
    {
      "addr": "0x14000cf60",
      "name": "sub_14000CF60"
    }
  ]
}
```
