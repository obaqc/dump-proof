# NetherNet resumed function-14005f250

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x14005F250",
  "code": "char **__fastcall sub_14005F250(unsigned int a1)\n{\n  __int64 v1; // rax\n  __int64 v2; // rsi\n  char **v3; // rsi\n  __int64 v4; // rdx\n  __int64 v6; // [rsp+0h] [rbp-68h] BYREF\n  char v7; // [rsp+20h] [rbp-48h] BYREF\n  unsigned int v8; // [rsp+30h] [rbp-38h]\n  int v9; // [rsp+48h] [rbp-20h] BYREF\n  char *v10; // [rsp+50h] [rbp-18h]\n  __int64 v11; // [rsp+58h] [rbp-10h]\n\n  if ( !a1 ) /*0x14005f266*/\n  {\n    v1 = 0; /*0x14005f2ff*/\nLABEL_11:\n    v3 = &off_1500DF590[5 * v1]; /*0x14005f301*/\n    goto LABEL_16; /*0x14005f310*/\n  }\n  if ( a1 <= 0x5CE ) /*0x14005f272*/\n  {\n    v1 = a1; /*0x14005f274*/\n    if ( LODWORD(off_1500DF590[5 * a1 + 2]) ) /*0x14005f281*/\n      goto LABEL_11; /*0x14005f287*/\n  }\n  v9 = 3; /*0x14005f289*/\n  v10 = &v7; /*0x14005f296*/\n  v8 = a1; /*0x14005f29b*/\n  if ( (unsigned int)sub_14011E600(byte_153919318, sub_140060560) /*0x14005f2c6*/\n    && dword_15391931C\n    && (unsigned int)sub_14011E580(qword_153919310) )\n  {\n    if ( qword_153919308 ) /*0x14005f2d9*/\n    {\n      v2 = sub_14019E5D0(qword_153919308, &v9); /*0x14005f2e5*/\n      sub_14011E5C0(qword_153919310); /*0x14005f2ef*/\n      if ( v2 ) /*0x14005f2f7*/\n      {\n        v3 = *(char ***)(v2 + 8); /*0x14005f2f9*/\n        goto LABEL_16; /*0x14005f2fd*/\n      }\n    }\n    else\n    {\n      sub_14011E5C0(qword_153919310); /*0x14005f344*/\n    }\n    sub_14010DEA0(); /*0x14005f349*/\n    sub_14010DFD0(\"crypto\\\\objects\\\\obj_dat.c\"); /*0x14005f361*/\n    v3 = nullptr; /*0x14005f366*/\n    v4 = 101; /*0x14005f36d*/\n  }\n  else\n  {\n    sub_14010DEA0(); /*0x14005f312*/\n    sub_14010DFD0(\"crypto\\\\objects\\\\obj_dat.c\"); /*0x14005f32a*/\n    v3 = nullptr; /*0x14005f32f*/\n    v4 = 786703; /*0x14005f336*/\n  }\n  sub_14010E0E0(8, v4, 0); /*0x14005f375*/\nLABEL_16:\n  if ( _security_cookie != ((unsigned __int64)&v6 ^ v11) ) /*0x14005f38c*/\n    JUMPOUT(0x14005F3A4LL); /*0x14005f3a4*/\n  return v3; /*0x14005f391*/\n}",
  "refs": [
    {
      "addr": "0x1500df590",
      "name": "off_1500DF590"
    },
    {
      "addr": "0x14019e5d0",
      "name": "sub_14019E5D0"
    },
    {
      "addr": "0x153919308",
      "name": "qword_153919308"
    },
    {
      "addr": "0x14011e5c0",
      "name": "sub_14011E5C0"
    },
    {
      "addr": "0x153919310",
      "name": "qword_153919310"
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
      "addr": "0x1509153f7",
      "name": "aCryptoObjectsO",
      "string": "crypto\\objects\\obj_dat.c"
    },
    {
      "addr": "0x14011e600",
      "name": "sub_14011E600"
    },
    {
      "addr": "0x153919318",
      "name": "byte_153919318"
    },
    {
      "addr": "0x140060560",
      "name": "sub_140060560"
    },
    {
      "addr": "0x15391931c",
      "name": "dword_15391931C"
    },
    {
      "addr": "0x14011e580",
      "name": "sub_14011E580"
    },
    {
      "addr": "0x14010e0e0",
      "name": "sub_14010E0E0"
    },
    {
      "addr": "0x1538c5280",
      "name": "__security_cookie"
    }
  ]
}
```
