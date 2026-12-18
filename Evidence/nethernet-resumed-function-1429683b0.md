# NetherNet function 0x1429683B0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x1429683B0",
  "code": "__int64 __fastcall sub_1429683B0(_QWORD *a1, __int64 a2, __int64 a3)\n{\n  __int64 *v6; // rax\n  size_t v7; // rdi\n  __int64 v8; // rdx\n  __int64 v9; // rcx\n  __int64 v10; // r8\n  void *v11; // r14\n  int v12; // eax\n  _QWORD *v13; // r14\n  char *v14; // rdx\n  __int64 v15; // rax\n  char *v16; // rcx\n  char *v17; // r12\n  size_t v18; // r9\n  int v19; // eax\n  __int64 v20; // r12\n  __int64 v21; // rdx\n  __int64 v22; // rcx\n  __int64 v23; // r8\n  __int64 v24; // r13\n  __int64 v25; // r12\n  __int64 v26; // rax\n  int v27; // ebp\n  __int64 v28; // rbx\n  unsigned int v29; // eax\n  __int64 v31; // [rsp+0h] [rbp-108h] BYREF\n  _DWORD v32[16]; // [rsp+40h] [rbp-C8h] BYREF\n  _BYTE v33[64]; // [rsp+80h] [rbp-88h] BYREF\n  __int64 v34; // [rsp+C0h] [rbp-48h]\n\n  v6 = sub_1400574A0(); /*0x1429683de*/\n  v7 = (int)sub_14005E7C0(v6); /*0x1429683eb*/\n  if ( *(_QWORD *)(a3 + 8) < v7 ) /*0x1429683f2*/\n    goto LABEL_14; /*0x1429683f2*/\n  if ( (unsigned int)sub_140062040(a1[1]) != 1 ) /*0x142968404*/\n    goto LABEL_14; /*0x142968404*/\n  v11 = (void *)a1[2]; /*0x14296840a*/\n  v12 = sub_140069E40(v9, v8, v10); /*0x14296840e*/\n  if ( (unsigned int)sub_140063CA0(a1[1], v12, 0, (int)v11, v11) != 1 ) /*0x14296842d*/\n    goto LABEL_14; /*0x14296842d*/\n  memmove(v33, *(const void **)a3, v7); /*0x142968441*/\n  v13 = a1 + 5; /*0x142968446*/\n  v14 = *(char **)(a3 + 8); /*0x14296844a*/\n  v15 = a1[5]; /*0x14296844e*/\n  v16 = (char *)a1[6]; /*0x142968452*/\n  if ( v14 >= &v16[-v15] ) /*0x142968462*/\n  {\n    if ( v14 > &v16[-v15] ) /*0x14296846d*/\n    {\n      if ( (unsigned __int64)v14 <= a1[7] - v15 ) /*0x142968479*/\n      {\n        v17 = &v14[v15]; /*0x14296848a*/\n        memset(v16, 0, v14 - &v16[-v15]); /*0x142968490*/\n        a1[6] = v17; /*0x142968495*/\n      }\n      else\n      {\n        sub_140BA0200(a1 + 5, v14, v32); /*0x142968483*/\n      }\n    }\n  }\n  else\n  {\n    a1[6] = &v14[v15]; /*0x142968467*/\n  }\n  v18 = v7 + *(_QWORD *)a3; /*0x14296849c*/\n  v19 = *(_DWORD *)(a3 + 8); /*0x14296849f*/\n  v32[0] = 0; /*0x1429684a3*/\n  if ( (unsigned int)sub_140063090(a1[1], a1[5], v32, v18, v19 - (int)v7) != 1 ) /*0x1429684c6*/\n    goto LABEL_14; /*0x1429684c6*/\n  v20 = v32[0]; /*0x1429684cc*/\n  v32[0] = 0; /*0x1429684d1*/\n  if ( (unsigned int)sub_1400637D0(a1[1], v20 + a1[5], v32) != 1 ) /*0x1429684f4*/\n    goto LABEL_14; /*0x1429684f4*/\n  v24 = v20 + v32[0]; /*0x1429684fb*/\n  v25 = a1[5]; /*0x1429684fe*/\n  v26 = sub_140069E40(v22, v21, v23); /*0x142968502*/\n  v27 = sub_14005E5C0(v26); /*0x14296850f*/\n  v28 = a1[2]; /*0x142968511*/\n  v29 = (unsigned int)sub_1400574A0(); /*0x142968515*/\n  if ( sub_140072BA0(v29, v28, v27, v25, v24, (__int64)v32, 0) && !(unsigned int)sub_140072FB0(v33, v32, v7) ) /*0x14296855a*/\n  {\n    *(_QWORD *)a2 = *v13; /*0x1429685a3*/\n    *(_QWORD *)(a2 + 8) = v24; /*0x1429685a6*/\n    *(_BYTE *)(a2 + 16) = 0; /*0x1429685aa*/\n  }\n  else\n  {\nLABEL_14:\n    *(_DWORD *)a2 = sub_140068F30(); /*0x142968561*/\n    *(_QWORD *)(a2 + 8) = &off_1538F9C90; /*0x14296856a*/\n    *(_BYTE *)(a2 + 16) = 1; /*0x14296856e*/\n  }\n  if ( _security_cookie != ((unsigned __int64)&v31 ^ v34) ) /*0x142968587*/\n    JUMPOUT(0x1429685C0LL); /*0x1429685c0*/\n  return a2; /*0x14296858c*/\n}",
  "refs": [
    {
      "addr": "0x1400574a0",
      "name": "sub_1400574A0"
    },
    {
      "addr": "0x14005e7c0",
      "name": "sub_14005E7C0"
    },
    {
      "addr": "0x140062040",
      "name": "sub_140062040"
    },
    {
      "addr": "0x140069e40",
      "name": "sub_140069E40"
    },
    {
      "addr": "0x140063ca0",
      "name": "sub_140063CA0"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x140ba0200",
      "name": "sub_140BA0200"
    },
    {
      "addr": "0x140063090",
      "name": "sub_140063090"
    },
    {
      "addr": "0x1400637d0",
      "name": "sub_1400637D0"
    },
    {
      "addr": "0x14005e5c0",
      "name": "sub_14005E5C0"
    },
    {
      "addr": "0x140068f30",
      "name": "sub_140068F30"
    },
    {
      "addr": "0x1538f9c90",
      "name": "off_1538F9C90"
    },
    {
      "addr": "0x140072ba0",
      "name": "sub_140072BA0"
    },
    {
      "addr": "0x140072fb0",
      "name": "sub_140072FB0"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
