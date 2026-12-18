# NetherNet function 0x14299FC80

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14299FC80",
  "code": "void __fastcall sub_14299FC80(__int64 a1, _QWORD *a2)\n{\n  unsigned __int64 v3; // rax\n  __int64 v4; // rcx\n  unsigned __int64 v5; // rax\n  __int64 v6; // rcx\n  __int64 *v7; // rsi\n  unsigned __int64 v8; // rax\n  __int64 v9; // rcx\n  __int64 v10; // rcx\n  unsigned __int64 v11; // rax\n  __int64 v12; // rcx\n\n  switch ( a1 ) /*0x14299fc97*/\n  {\n    case 0LL: /*0x14299fc97*/\n      return;\n    case 1LL: /*0x14299fc97*/\n      v3 = a2[12]; /*0x14299fc99*/\n      if ( v3 < 0x10 ) /*0x14299fca1*/\n        goto LABEL_7; /*0x14299fca1*/\n      v4 = a2[9]; /*0x14299fca3*/\n      if ( v3 + 1 < 0x1000 ) /*0x14299fcb2*/\n        goto LABEL_6; /*0x14299fcb2*/\n      if ( (unsigned __int64)(v4 - 8 - *(_QWORD *)(v4 - 8)) >= 0x20 ) /*0x14299fcc3*/\n        goto LABEL_33; /*0x14299fcc3*/\n      v4 = *(_QWORD *)(v4 - 8); /*0x14299fcd0*/\nLABEL_6:\n      sub_1500BAE10(v4); /*0x14299fcd3*/\nLABEL_7:\n      a2[11] = 0; /*0x14299fcd8*/\n      a2[12] = 15; /*0x14299fce0*/\n      *((_BYTE *)a2 + 72) = 0; /*0x14299fce8*/\n      v5 = a2[8]; /*0x14299fcec*/\n      if ( v5 < 0x10 ) /*0x14299fcf4*/\n        goto LABEL_12; /*0x14299fcf4*/\n      v6 = a2[5]; /*0x14299fcf6*/\n      if ( v5 + 1 < 0x1000 ) /*0x14299fd05*/\n        goto LABEL_11; /*0x14299fd05*/\n      if ( (unsigned __int64)(v6 - 8 - *(_QWORD *)(v6 - 8)) >= 0x20 ) /*0x14299fd16*/\n        goto LABEL_33; /*0x14299fd16*/\n      v6 = *(_QWORD *)(v6 - 8); /*0x14299fd23*/\nLABEL_11:\n      sub_1500BAE10(v6); /*0x14299fd26*/\nLABEL_12:\n      a2[7] = 0; /*0x14299fd2b*/\n      a2[8] = 15; /*0x14299fd33*/\n      *((_BYTE *)a2 + 40) = 0; /*0x14299fd3b*/\n      break; /*0x14299fd3f*/\n    case 2LL: /*0x14299fc97*/\n      v10 = a2[10]; /*0x14299fda2*/\n      if ( !v10 ) /*0x14299fda9*/\n        goto LABEL_25; /*0x14299fda9*/\n      if ( (unsigned __int64)(a2[12] - v10) < 0x1000 ) /*0x14299fdb9*/\n        goto LABEL_24; /*0x14299fdb9*/\n      if ( (unsigned __int64)(v10 - 8 - *(_QWORD *)(v10 - 8)) >= 0x20 ) /*0x14299fdca*/\n        goto LABEL_33; /*0x14299fdca*/\n      v10 = *(_QWORD *)(v10 - 8); /*0x14299fdd4*/\nLABEL_24:\n      sub_1500BAE10(v10); /*0x14299fdd7*/\n      *((_OWORD *)a2 + 5) = 0; /*0x14299fde3*/\n      a2[12] = 0; /*0x14299fde6*/\nLABEL_25:\n      v11 = a2[9]; /*0x14299fdee*/\n      if ( v11 < 0x10 ) /*0x14299fdf6*/\n        goto LABEL_30; /*0x14299fdf6*/\n      v12 = a2[6]; /*0x14299fdf8*/\n      if ( v11 + 1 < 0x1000 ) /*0x14299fe07*/\n        goto LABEL_29; /*0x14299fe07*/\n      if ( (unsigned __int64)(v12 - 8 - *(_QWORD *)(v12 - 8)) >= 0x20 ) /*0x14299fe18*/\nLABEL_33:\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14299fe52*/\n      v12 = *(_QWORD *)(v12 - 8); /*0x14299fe21*/\nLABEL_29:\n      sub_1500BAE10(v12); /*0x14299fe24*/\nLABEL_30:\n      a2[8] = 0; /*0x14299fe29*/\n      a2[9] = 15; /*0x14299fe31*/\n      *((_BYTE *)a2 + 48) = 0; /*0x14299fe39*/\n      break; /*0x14299fe39*/\n    case 3LL: /*0x14299fc97*/\n      goto LABEL_25;\n    case 4LL: /*0x14299fc97*/\n      v7 = (__int64 *)a2[3]; /*0x14299fd44*/\n      if ( !v7 ) /*0x14299fd4b*/\n        return; /*0x14299fd4b*/\n      v8 = v7[3]; /*0x14299fd51*/\n      if ( v8 < 0x10 ) /*0x14299fd59*/\n        goto LABEL_19; /*0x14299fd59*/\n      v9 = *v7; /*0x14299fd5b*/\n      if ( v8 + 1 < 0x1000 ) /*0x14299fd69*/\n        goto LABEL_18; /*0x14299fd69*/\n      if ( (unsigned __int64)(v9 - 8 - *(_QWORD *)(v9 - 8)) >= 0x20 ) /*0x14299fd7a*/\n        goto LABEL_33; /*0x14299fd7a*/\n      v9 = *(_QWORD *)(v9 - 8); /*0x14299fd87*/\nLABEL_18:\n      sub_1500BAE10(v9); /*0x14299fd8a*/\nLABEL_19:\n      sub_1500BAE10(v7); /*0x14299fd8f*/\n      return; /*0x14299fd9d*/\n    case 5LL: /*0x14299fc97*/\n      sub_14296F7B0(a2); /*0x14299fe4d*/\n      return; /*0x14299fe4d*/\n  }\n}",
  "refs": [
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x14296f7b0",
      "name": "sub_14296F7B0"
    }
  ]
}
```
