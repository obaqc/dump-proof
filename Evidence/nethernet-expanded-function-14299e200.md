# NetherNet function 0x14299E200

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14299E200",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_14299E200(__int64 a1, __int64 a2)\n{\n  __int64 v2; // rdi\n  __int64 v3; // rax\n  void *v4; // rcx\n  __int128 v6; // [rsp+28h] [rbp-58h] BYREF\n  __int64 v7; // [rsp+38h] [rbp-48h] BYREF\n  void *Block[2]; // [rsp+40h] [rbp-40h]\n  __int128 v9; // [rsp+50h] [rbp-30h]\n  __int64 v10; // [rsp+60h] [rbp-20h]\n  int v11; // [rsp+68h] [rbp-18h]\n  __int64 v12; // [rsp+70h] [rbp-10h]\n  int v13; // [rsp+78h] [rbp-8h]\n  __int64 v14; // [rsp+80h] [rbp+0h]\n  __int64 v15; // [rsp+88h] [rbp+8h]\n\n  v15 = -2; /*0x14299e212*/\n  v7 = *(_QWORD *)(a1 + 32); /*0x14299e224*/\n  *(_OWORD *)Block = 0; /*0x14299e22b*/\n  v9 = 0; /*0x14299e22f*/\n  v10 = 256; /*0x14299e233*/\n  v11 = 0; /*0x14299e23b*/\n  v12 = 0; /*0x14299e242*/\n  v13 = 2; /*0x14299e24a*/\n  v14 = a1; /*0x14299e259*/\n  sub_14299E330(&v7, &v6, a2); /*0x14299e25d*/\n  v2 = v14; /*0x14299e267*/\n  *(_OWORD *)(v14 + 80) = v6; /*0x14299e26b*/\n  if ( !*(_DWORD *)(v2 + 80) ) /*0x14299e26f*/\n  {\n    v3 = *(_QWORD *)(v2 + 56); /*0x14299e275*/\n    *(_QWORD *)(v2 + 56) = v3 - 16; /*0x14299e27d*/\n    if ( v2 != v3 - 16 ) /*0x14299e284*/\n    {\n      *(_OWORD *)v2 = *(_OWORD *)(v3 - 16); /*0x14299e289*/\n      *(_WORD *)(v3 - 2) = 0; /*0x14299e28c*/\n    }\n  }\n  v4 = *(void **)(v2 + 48); /*0x14299e292*/\n  *(_QWORD *)(v2 + 56) = v4; /*0x14299e296*/\n  free(v4); /*0x14299e2a1*/\n  *(_OWORD *)(v2 + 48) = 0; /*0x14299e2a6*/\n  *(_QWORD *)(v2 + 64) = 0; /*0x14299e2aa*/\n  free(Block[1]); /*0x14299e2b6*/\n  if ( Block[0] ) /*0x14299e2bf*/\n    sub_1500BAE10(Block[0]); /*0x14299e2c6*/\n  return v2; /*0x14299e2ce*/\n}",
  "refs": [
    {
      "addr": "0x14299e330",
      "name": "sub_14299E330"
    },
    {
      "addr": "0x150cccbe8",
      "name": "__imp_free"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    }
  ]
}
```
