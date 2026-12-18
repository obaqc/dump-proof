# NetherNet resumed function-14299e330

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x14299E330",
  "code": "// Hidden C++ exception states: #wind=1\n_OWORD *__fastcall sub_14299E330(__int64 a1, _OWORD *a2, __int64 **a3, __int64 a4)\n{\n  _DWORD *v6; // r14\n  unsigned int v7; // r12d\n  __int64 *v8; // rcx\n  _BYTE *v9; // rax\n  __int64 *v10; // r9\n  char v11; // r15\n  int v12; // esi\n  int v13; // r13d\n  __int64 v14; // rax\n  __int64 v15; // rdx\n  char v16; // al\n  __int64 v17; // rax\n  __int64 v18; // rdx\n  __int64 v19; // rcx\n  __int64 v20; // rcx\n  int *v21; // rax\n  _DWORD *v22; // rax\n  __int64 v23; // rax\n  __int64 v24; // rcx\n  __int16 v25; // r15\n  __int64 v26; // rcx\n  _BYTE *v27; // rax\n  int v28; // ecx\n\n  *(_DWORD *)(a1 + 48) = 0; /*0x14299e35b*/\n  *(_QWORD *)(a1 + 56) = 0; /*0x14299e362*/\n  sub_1427ED5A0(a1, a3); /*0x14299e371*/\n  v6 = (_DWORD *)(a1 + 48); /*0x14299e37f*/\n  if ( *(_DWORD *)(a1 + 48) ) /*0x14299e382*/\n    goto LABEL_58; /*0x14299e385*/\n  v7 = 2; /*0x14299e38b*/\n  while ( 2 ) /*0x14299e3a0*/\n  {\n    v8 = *a3; /*0x14299e3a0*/\n    v9 = (_BYTE *)**a3; /*0x14299e3a3*/\n    if ( v9 == (_BYTE *)(*a3)[2] || !*v9 ) /*0x14299e3b0*/\n    {\n      if ( !v7 ) /*0x14299e68a*/\n        goto LABEL_58; /*0x14299e68a*/\n      v27 = &v9[-v8[1]]; /*0x14299e690*/\n      switch ( v7 ) /*0x14299e6ac*/\n      {\n        case 2u: /*0x14299e6ac*/\nLABEL_44:\n          v28 = 1; /*0x14299e6ae*/\n          break; /*0x14299e6b3*/\n        case 3u: /*0x14299e6ac*/\n        case 0xCu: /*0x14299e6ac*/\n          goto LABEL_53;\n        case 4u: /*0x14299e6ac*/\nLABEL_55:\n          v28 = 5; /*0x14299e710*/\n          break; /*0x14299e715*/\n        case 5u: /*0x14299e6ac*/\nLABEL_54:\n          v28 = 6; /*0x14299e709*/\n          break; /*0x14299e70e*/\n        case 7u: /*0x14299e6ac*/\n        case 0xBu: /*0x14299e6ac*/\n        case 0xDu: /*0x14299e6ac*/\n          goto LABEL_51;\n        default:\nLABEL_56:\n          v28 = 7; /*0x14299e717*/\n          break; /*0x14299e717*/\n      }\nLABEL_57:\n      *(_DWORD *)(a1 + 48) = v28; /*0x14299e71c*/\n      *(_QWORD *)(a1 + 56) = v27; /*0x14299e723*/\n      goto LABEL_58; /*0x14299e723*/\n    }\n    v10 = qword_15031A060; /*0x14299e3e1*/\n    v11 = *((_BYTE *)qword_15031A060 + 11 * v7 + *((unsigned __int8 *)qword_150319F60 + (unsigned __int8)*v9)); /*0x14299e3eb*/\n    v12 = v11; /*0x14299e3fd*/\n    switch ( v11 ) /*0x14299e40f*/\n    {\n      case 1: /*0x14299e40f*/\n        goto LABEL_48;\n      case 3: /*0x14299e40f*/\n      case 7: /*0x14299e40f*/\n        v13 = 8; /*0x14299e411*/\n        if ( v7 != 7 && v7 != 11 ) /*0x14299e425*/\n        {\n          if ( v7 == 13 ) /*0x14299e42f*/\n            v13 = 5; /*0x14299e435*/\n          else\n            v13 = v7; /*0x14299e578*/\n        }\n        v20 = a1; /*0x14299e57b*/\n        v21 = *(int **)(a1 + 24); /*0x14299e57f*/\n        if ( (__int64)(*(_QWORD *)(a1 + 32) - (_QWORD)v21) <= 3 ) /*0x14299e58e*/\n        {\n          sub_141051E60(a1, 1); /*0x14299e644*/\n          v20 = a1; /*0x14299e64a*/\n          v21 = *(int **)(a1 + 24); /*0x14299e64e*/\n        }\n        *(_QWORD *)(v20 + 24) = v21 + 1; /*0x14299e598*/\n        *v21 = v13; /*0x14299e59c*/\n        v22 = *(_DWORD **)(v20 + 24); /*0x14299e59f*/\n        if ( (__int64)(*(_QWORD *)(v20 + 32) - (_QWORD)v22) <= 3 ) /*0x14299e5ae*/\n        {\n          sub_141051E60(v20, 1); /*0x14299e65c*/\n          v20 = a1; /*0x14299e662*/\n          v22 = *(_DWORD **)(a1 + 24); /*0x14299e666*/\n        }\n        *(_QWORD *)(v20 + 24) = v22 + 1; /*0x14299e5b8*/\n        *v22 = 0; /*0x14299e5bc*/\n        v23 = *(_QWORD *)(a4 + 56); /*0x14299e5c2*/\n        v24 = *(_QWORD *)(a4 + 64) - v23; /*0x14299e5ca*/\n        if ( v11 == 3 ) /*0x14299e5d1*/\n        {\n          v25 = 3; /*0x14299e5d3*/\n          if ( v24 > 15 ) /*0x14299e5dc*/\n            goto LABEL_37; /*0x14299e5dc*/\n        }\n        else\n        {\n          v25 = 4; /*0x14299e5f2*/\n          if ( v24 > 15 ) /*0x14299e5fb*/\n            goto LABEL_37; /*0x14299e5fb*/\n        }\n        sub_140B4D190(a4 + 32, 1); /*0x14299e678*/\n        v23 = *(_QWORD *)(a4 + 56); /*0x14299e67e*/\nLABEL_37:\n        *(_QWORD *)(a4 + 56) = v23 + 16; /*0x14299e5fd*/\n        *(_OWORD *)v23 = 0; /*0x14299e605*/\n        *(_WORD *)(v23 + 14) = v25; /*0x14299e608*/\n        v26 = **a3; /*0x14299e610*/\n        if ( v26 != (*a3)[2] ) /*0x14299e617*/\n          **a3 = v26 + 1; /*0x14299e61c*/\n        goto LABEL_39; /*0x14299e61c*/\n      case 4: /*0x14299e40f*/\n        LOBYTE(v10) = 1; /*0x14299e530*/\n        sub_142017400(a1, a3, a4, v10); /*0x14299e533*/\n        v12 = 4; /*0x14299e539*/\n        goto LABEL_26; /*0x14299e53e*/\n      case 5: /*0x14299e40f*/\n        sub_14299E7A0(a1, a3, a4); /*0x14299e509*/\n        v12 = 5; /*0x14299e50f*/\n        goto LABEL_26; /*0x14299e514*/\n      case 6: /*0x14299e40f*/\n        if ( v7 == 12 ) /*0x14299e496*/\n        {\n          v27 = &v9[-v8[1]]; /*0x14299e6fe*/\nLABEL_53:\n          v28 = 4; /*0x14299e702*/\n          goto LABEL_57; /*0x14299e707*/\n        }\n        v17 = *(_QWORD *)(a1 + 24); /*0x14299e4a0*/\n        *(_QWORD *)(a1 + 24) = v17 - 4; /*0x14299e4a8*/\n        v18 = *(_DWORD *)(v17 - 4) + (unsigned int)(v7 == 5); /*0x14299e4b5*/\n        *(_QWORD *)(a1 + 24) = v17 - 8; /*0x14299e4bc*/\n        v12 = *(_DWORD *)(v17 - 8); /*0x14299e4c0*/\n        v16 = sub_142017880(a4, v18); /*0x14299e4c6*/\nLABEL_15:\n        if ( !v16 ) /*0x14299e4ce*/\n        {\n          v27 = (_BYTE *)(**a3 - (*a3)[1]); /*0x14299e6bb*/\n          v28 = 16; /*0x14299e6bf*/\n          goto LABEL_57; /*0x14299e6c4*/\n        }\n        if ( v12 == 2 ) /*0x14299e4dc*/\n          v12 = 0; /*0x14299e4dc*/\n        v19 = **a3; /*0x14299e4e2*/\n        if ( v19 != (*a3)[2] ) /*0x14299e4e9*/\n          **a3 = v19 + 1; /*0x14299e4ee*/\n        if ( v12 != 1 ) /*0x14299e4f4*/\n        {\nLABEL_39:\n          sub_1427ED5A0(a1, a3); /*0x14299e620*/\n          v7 = v12; /*0x14299e631*/\n          if ( *v6 ) /*0x14299e62d*/\n            goto LABEL_58; /*0x14299e634*/\n          continue; /*0x14299e634*/\n        }\n        if ( !*v6 ) /*0x14299e6c6*/\n        {\n          v8 = *a3; /*0x14299e6cc*/\n          v9 = (_BYTE *)**a3; /*0x14299e6cf*/\nLABEL_48:\n          v27 = &v9[-v8[1]]; /*0x14299e6d2*/\n          switch ( v7 ) /*0x14299e6ea*/\n          {\n            case 0u: /*0x14299e6ea*/\n              v28 = 2; /*0x14299e6ec*/\n              break; /*0x14299e6f1*/\n            case 2u: /*0x14299e6ea*/\n              goto LABEL_44;\n            case 3u: /*0x14299e6ea*/\n            case 0xCu: /*0x14299e6ea*/\n              goto LABEL_53;\n            case 4u: /*0x14299e6ea*/\n              goto LABEL_55;\n            case 5u: /*0x14299e6ea*/\n              goto LABEL_54;\n            case 7u: /*0x14299e6ea*/\n            case 0xBu: /*0x14299e6ea*/\n            case 0xDu: /*0x14299e6ea*/\n              goto LABEL_51;\n            default:\n              goto LABEL_56;\n          }\n          goto LABEL_57; /*0x14299e6f1*/\n        }\nLABEL_58:\n        *a2 = *(_OWORD *)v6; /*0x14299e727*/\n        *(_QWORD *)(a1 + 24) = *(_QWORD *)(a1 + 16); /*0x14299e73a*/\n        return a2;\n      case 8: /*0x14299e40f*/\n        sub_14299E7A0(a1, a3, a4); /*0x14299e54a*/\n        v12 = 8; /*0x14299e550*/\n        goto LABEL_26; /*0x14299e550*/\n      case 9: /*0x14299e40f*/\n        if ( v7 != 11 ) /*0x14299e45a*/\n        {\n          v14 = *(_QWORD *)(a1 + 24); /*0x14299e464*/\n          *(_QWORD *)(a1 + 24) = v14 - 4; /*0x14299e46c*/\n          v15 = *(_DWORD *)(v14 - 4) + (unsigned int)(v7 == 8); /*0x14299e479*/\n          *(_QWORD *)(a1 + 24) = v14 - 8; /*0x14299e480*/\n          v12 = *(_DWORD *)(v14 - 8); /*0x14299e484*/\n          v16 = sub_1420179B0(a4, v15); /*0x14299e48a*/\n          goto LABEL_15; /*0x14299e490*/\n        }\n        v27 = &v9[-v8[1]]; /*0x14299e6f3*/\nLABEL_51:\n        v28 = 3; /*0x14299e6f7*/\n        goto LABEL_57; /*0x14299e6fc*/\n      case 11: /*0x14299e40f*/\n      case 12: /*0x14299e40f*/\n        *v8 = (__int64)(v9 + 1); /*0x14299e443*/\n        ++*(_DWORD *)(*(_QWORD *)(a1 + 24) - 4LL); /*0x14299e44e*/\n        goto LABEL_39; /*0x14299e451*/\n      case 13: /*0x14299e40f*/\n        *v8 = (__int64)(v9 + 1); /*0x14299e519*/\n        v12 = 13; /*0x14299e51c*/\n        goto LABEL_39; /*0x14299e521*/\n      default:\n        sub_14299E7A0(a1, a3, a4); /*0x14299e561*/\n        v12 = 0; /*0x14299e567*/\nLABEL_26:\n        if ( *v6 ) /*0x14299e569*/\n          goto LABEL_58; /*0x14299e56d*/\n        goto LABEL_39; /*0x14299e56d*/\n    }\n  }\n}",
  "refs": [
    {
      "addr": "0x1427ed5a0",
      "name": "sub_1427ED5A0"
    },
    {
      "addr": "0x15031a060",
      "name": "qword_15031A060"
    },
    {
      "addr": "0x150319f60",
      "name": "qword_150319F60"
    },
    {
      "addr": "0x141051e60",
      "name": "sub_141051E60"
    },
    {
      "addr": "0x140b4d190",
      "name": "sub_140B4D190"
    },
    {
      "addr": "0x142017400",
      "name": "sub_142017400"
    },
    {
      "addr": "0x14299e7a0",
      "name": "sub_14299E7A0"
    },
    {
      "addr": "0x142017880",
      "name": "sub_142017880"
    },
    {
      "addr": "0x1420179b0",
      "name": "sub_1420179B0"
    }
  ]
}
```
