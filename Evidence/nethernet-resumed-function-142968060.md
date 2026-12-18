# NetherNet function 0x142968060

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x142968060",
  "code": "__int64 __fastcall sub_142968060(_QWORD *a1, __int64 a2, _QWORD *a3)\n{\n  void *v6; // r14\n  int v7; // eax\n  __int64 *v8; // rax\n  __int64 v9; // r15\n  __int64 *v10; // rax\n  __int64 v11; // r12\n  char *v12; // rdx\n  __int64 v13; // rax\n  char *v14; // rcx\n  size_t v15; // r8\n  char *v16; // r15\n  __int64 v17; // r14\n  __int64 v18; // r15\n  __int64 v19; // rbp\n  __int64 v20; // rax\n  int v21; // r12d\n  __int64 v22; // r13\n  unsigned int v23; // eax\n  __int64 v24; // r15\n  __int64 v25; // rbx\n  __int64 v26; // rax\n  __int64 v28; // [rsp+0h] [rbp-98h] BYREF\n  int v29; // [rsp+3Ch] [rbp-5Ch]\n  _QWORD *v30; // [rsp+40h] [rbp-58h]\n  int v31; // [rsp+4Ch] [rbp-4Ch] BYREF\n  __int64 v32; // [rsp+50h] [rbp-48h]\n\n  if ( (unsigned int)sub_140062040(a1[1]) != 1 ) /*0x142968094*/\n    goto LABEL_13; /*0x142968094*/\n  v6 = (void *)a1[2]; /*0x14296809a*/\n  v7 = ((__int64 (*)(void))sub_140069E40)(); /*0x14296809e*/\n  if ( (unsigned int)sub_140063C30(a1[1], v7, 0, (int)v6, v6) != 1 ) /*0x1429680bd*/\n    goto LABEL_13; /*0x1429680bd*/\n  v8 = sub_1400574A0(); /*0x1429680c3*/\n  v29 = sub_14005E7C0(v8); /*0x1429680d0*/\n  v9 = a3[1]; /*0x1429680d8*/\n  v10 = sub_1400574A0(); /*0x1429680dc*/\n  v11 = v9 + (int)sub_14005E7C0(v10); /*0x1429680ec*/\n  v12 = (char *)(v11 + 2LL * (int)sub_14005E230(a1[1])); /*0x1429680fa*/\n  v13 = a1[5]; /*0x1429680fe*/\n  v14 = (char *)a1[6]; /*0x142968102*/\n  v15 = v12 - &v14[-v13]; /*0x14296810f*/\n  if ( v12 >= &v14[-v13] ) /*0x142968112*/\n  {\n    if ( v12 > &v14[-v13] ) /*0x14296811d*/\n    {\n      if ( (unsigned __int64)v12 <= a1[7] - v13 ) /*0x142968129*/\n      {\n        v16 = &v12[v13]; /*0x14296813a*/\n        memset(v14, 0, v15); /*0x142968140*/\n        a1[6] = v16; /*0x142968145*/\n      }\n      else\n      {\n        sub_140BA0200(a1 + 5, v12, &v31); /*0x142968133*/\n      }\n    }\n  }\n  else\n  {\n    a1[6] = &v12[v13]; /*0x142968117*/\n  }\n  v30 = a1 + 5; /*0x142968149*/\n  v17 = a1[5]; /*0x14296814e*/\n  v18 = *a3; /*0x142968152*/\n  v19 = a3[1]; /*0x142968155*/\n  v20 = sub_140069E40(v14, v12, v15); /*0x142968159*/\n  v21 = sub_14005E5C0(v20); /*0x142968166*/\n  v22 = a1[2]; /*0x142968169*/\n  v23 = (unsigned int)sub_1400574A0(); /*0x14296816d*/\n  if ( !sub_140072BA0(v23, v22, v21, v18, v19, v17, 0) ) /*0x142968191*/\n    goto LABEL_13; /*0x142968191*/\n  v24 = v29; /*0x14296819b*/\n  v31 = 0; /*0x1429681a0*/\n  if ( (unsigned int)sub_140062E70(a1[1], v29 + (unsigned int)a1[5], (unsigned int)&v31, *a3, *((_DWORD *)a3 + 2)) == 1 /*0x1429681f4*/\n    && (v25 = v31, v31 = 0, (unsigned int)sub_140063520(a1[1], v25 + v29 + a1[5], &v31) == 1) )\n  {\n    v26 = v25 + v31; /*0x1429681fb*/\n    *(_QWORD *)a2 = *v30; /*0x142968209*/\n    *(_QWORD *)(a2 + 8) = v24 + v26; /*0x14296820c*/\n    *(_BYTE *)(a2 + 16) = 0; /*0x142968210*/\n  }\n  else\n  {\nLABEL_13:\n    *(_DWORD *)a2 = sub_140068F30(); /*0x14296821b*/\n    *(_QWORD *)(a2 + 8) = &off_1538F9C90; /*0x142968224*/\n    *(_BYTE *)(a2 + 16) = 1; /*0x142968228*/\n  }\n  if ( _security_cookie != ((unsigned __int64)&v28 ^ v32) ) /*0x14296823e*/\n    JUMPOUT(0x142968261LL); /*0x142968261*/\n  return a2; /*0x142968243*/\n}",
  "refs": [
    {
      "addr": "0x140062040",
      "name": "sub_140062040"
    },
    {
      "addr": "0x140069e40",
      "name": "sub_140069E40"
    },
    {
      "addr": "0x140063c30",
      "name": "sub_140063C30"
    },
    {
      "addr": "0x1400574a0",
      "name": "sub_1400574A0"
    },
    {
      "addr": "0x14005e7c0",
      "name": "sub_14005E7C0"
    },
    {
      "addr": "0x14005e230",
      "name": "sub_14005E230"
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
      "addr": "0x14005e5c0",
      "name": "sub_14005E5C0"
    },
    {
      "addr": "0x140072ba0",
      "name": "sub_140072BA0"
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
      "addr": "0x140062e70",
      "name": "sub_140062E70"
    },
    {
      "addr": "0x140063520",
      "name": "sub_140063520"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
