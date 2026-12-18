# NetherNet resumed function-140063520

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x140063520",
  "code": "__int64 __fastcall sub_140063520(__int64 *a1, __int64 a2, int *a3)\n{\n  __int64 v3; // rbx\n  __int64 v4; // rdi\n  __int64 *v6; // rsi\n  __int64 v7; // rax\n  __int64 *v8; // rcx\n  __int64 (__fastcall *v9)(__int64, __int64, _QWORD *, __int64); // r10\n  unsigned int v10; // esi\n  unsigned int v11; // eax\n  __int64 v12; // rdx\n  unsigned __int64 v14; // rdi\n  __int64 v15; // rax\n  __int64 *v17; // rsi\n  __int64 v18; // r15\n  unsigned int v19; // eax\n  int v21; // eax\n  __int64 v22; // [rsp+0h] [rbp-58h] BYREF\n  _QWORD v23[7]; // [rsp+20h] [rbp-38h] BYREF\n\n  if ( !a3 ) /*0x14006353d*/\n  {\n    ((void (*)(void))sub_14010DEA0)(); /*0x1400635eb*/\n    sub_14010DFD0(\"crypto\\\\evp\\\\evp_enc.c\"); /*0x140063603*/\n    v10 = 0; /*0x140063608*/\n    v12 = 786690; /*0x14006360f*/\nLABEL_17:\n    sub_14010E0E0(6, v12, 0); /*0x140063695*/\n    goto LABEL_18; /*0x140063698*/\n  }\n  *a3 = 0; /*0x140063543*/\n  if ( !*((_DWORD *)a1 + 4) ) /*0x14006354e*/\n  {\n    ((void (*)(void))sub_14010DEA0)(); /*0x140063616*/\n    sub_14010DFD0(\"crypto\\\\evp\\\\evp_enc.c\"); /*0x14006362e*/\n    v10 = 0; /*0x140063633*/\n    v12 = 148; /*0x14006363a*/\n    goto LABEL_17; /*0x14006363f*/\n  }\n  v3 = *a1; /*0x140063554*/\n  if ( !*a1 ) /*0x14006355a*/\n  {\n    ((void (*)(void))sub_14010DEA0)(); /*0x140063641*/\n    sub_14010DFD0(\"crypto\\\\evp\\\\evp_enc.c\"); /*0x140063659*/\n    v10 = 0; /*0x14006365e*/\n    v12 = 131; /*0x140063665*/\n    goto LABEL_17; /*0x14006366a*/\n  }\n  if ( *(_QWORD *)(v3 + 112) )\n  {\n    v4 = a2; /*0x14006356b*/\n    v6 = a1; /*0x140063571*/\n    v7 = sub_14005E230(a1); /*0x140063574*/\n    if ( (int)v7 <= 0 /*0x140063591*/\n      || (v8 = v6, (v9 = *(__int64 (__fastcall **)(__int64, __int64, _QWORD *, __int64))(*v6 + 160)) == nullptr) )\n    {\n      sub_14010DEA0(v8); /*0x14006366c*/\n      goto LABEL_16; /*0x14006366c*/\n    }\n    v10 = 0; /*0x140063597*/\n    if ( (_DWORD)v7 == 1 ) /*0x14006359c*/\n      v7 = 0; /*0x14006359c*/\n    v11 = v9(v8[22], v4, v23, v7); /*0x1400635b1*/\n    if ( v11 ) /*0x1400635b6*/\n    {\n      if ( (v23[0] & 0xFFFFFFFF80000000uLL) != 0 ) /*0x1400635c8*/\n      {\n        sub_14010DEA0(v23[0]); /*0x1400635ce*/\nLABEL_16:\n        sub_14010DFD0(\"crypto\\\\evp\\\\evp_enc.c\"); /*0x140063684*/\n        v10 = 0; /*0x140063689*/\n        v12 = 188; /*0x140063690*/\n        goto LABEL_17; /*0x140063690*/\n      }\n      *a3 = v23[0]; /*0x140063759*/\n      v10 = v11; /*0x14006375b*/\n    }\n  }\n  else if ( (*(_BYTE *)(v3 + 18) & 0x10) != 0 )\n  {\n    v10 = 0; /*0x14006373a*/\n    v21 = (*(__int64 (__fastcall **)(__int64 *, __int64, _QWORD, _QWORD))(v3 + 32))(a1, a2, 0, 0); /*0x140063742*/\n    if ( v21 >= 0 ) /*0x140063747*/\n    {\n      *a3 = v21; /*0x14006374d*/\n      v10 = 1; /*0x14006374f*/\n    }\n  }\n  else\n  {\n    v14 = *(unsigned int *)(v3 + 4); /*0x1400636c9*/\n    if ( v14 >= 0x21 )\nLABEL_34:\n      sub_14019C9D0(\"assertion failed: b <= sizeof(ctx->buf)\", \"crypto\\\\evp\\\\evp_enc.c\", 1102);\n    v10 = 1; /*0x1400636d6*/\n    if ( (_DWORD)v14 != 1 ) /*0x1400636de*/\n    {\n      v15 = *((unsigned int *)a1 + 5); /*0x1400636e0*/\n      if ( (*((_BYTE *)a1 + 113) & 1) != 0 ) /*0x1400636e7*/\n      {\n        if ( *((_DWORD *)a1 + 5) ) /*0x1400636e0*/\n        {\n          ((void (*)(void))sub_14010DEA0)(); /*0x14006376b*/\n          sub_14010DFD0(\"crypto\\\\evp\\\\evp_enc.c\"); /*0x140063783*/\n          v10 = 0; /*0x140063788*/\n          v12 = 138; /*0x14006378f*/\n          goto LABEL_17; /*0x140063794*/\n        }\n      }\n      else\n      {\n        if ( (unsigned int)v14 > (unsigned int)v15 ) /*0x1400636ee*/\n        {\n          v17 = a1; /*0x140063705*/\n          v18 = a2; /*0x14006370b*/\n          memset((char *)a1 + v15 + 56, v14 - v15, (unsigned int)(v14 + ~(_DWORD)v15) + 1LL); /*0x140063714*/\n          a1 = v17; /*0x140063719*/\n          a2 = v18; /*0x14006371c*/\n        }\n        v19 = (*(__int64 (__fastcall **)(__int64 *, __int64, __int64 *, unsigned __int64))(v3 + 32))( /*0x140063726*/\n                a1,\n                a2,\n                a1 + 7,\n                v14);\n        if ( v19 ) /*0x14006372b*/\n        {\n          v10 = v19; /*0x14006372d*/\n          *a3 = v14; /*0x14006372f*/\n        }\n        else\n        {\n          v10 = 0; /*0x140063799*/\n        }\n      }\n    }\n  }\nLABEL_18:\n  if ( _security_cookie != ((unsigned __int64)&v22 ^ v23[1]) ) /*0x1400636af*/\n    goto LABEL_34; /*0x1400636af*/\n  return v10; /*0x1400636b7*/\n}",
  "refs": [
    {
      "addr": "0x14010dea0",
      "name": "sub_14010DEA0"
    },
    {
      "addr": "0x14010dfd0",
      "name": "sub_14010DFD0"
    },
    {
      "addr": "0x150917722",
      "name": "aCryptoEvpEvpEn",
      "string": "crypto\\evp\\evp_enc.c"
    },
    {
      "addr": "0x14010e0e0",
      "name": "sub_14010E0E0"
    },
    {
      "addr": "0x14005e230",
      "name": "sub_14005E230"
    },
    {
      "addr": "0x14019c9d0",
      "name": "sub_14019C9D0"
    },
    {
      "addr": "0x150b8e840",
      "name": "aAssertionFaile_3",
      "string": "assertion failed: b <= sizeof(ctx->buf)"
    },
    {
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
