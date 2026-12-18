# NetherNet resumed function-14296cc60

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x14296CC60",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_14296CC60(__int64 a1)\n{\n  void (__fastcall ***v2)(_QWORD, __int64); // rcx\n  __int64 v3; // rdi\n  __int64 v4; // rcx\n  __int64 result; // rax\n  __int64 v6; // r8\n  __int64 v7; // rcx\n  __int64 v8; // rcx\n  void (__fastcall ***v9)(_QWORD, __int64); // rdx\n  __int64 v10; // rcx\n  __int64 *p_Src; // rbx\n  __int64 v12; // rcx\n  _QWORD v13[4]; // [rsp+28h] [rbp-58h] BYREF\n  __int128 v14; // [rsp+48h] [rbp-38h] BYREF\n  char v15; // [rsp+58h] [rbp-28h]\n  __int64 Src; // [rsp+60h] [rbp-20h] BYREF\n  __int64 (__fastcall ***v17)(); // [rsp+68h] [rbp-18h]\n  __int64 v18; // [rsp+70h] [rbp-10h]\n  unsigned __int64 v19; // [rsp+78h] [rbp-8h]\n  _QWORD v20[2]; // [rsp+B0h] [rbp+30h] BYREF\n  const char *v21; // [rsp+C0h] [rbp+40h] BYREF\n  __int64 v22; // [rsp+C8h] [rbp+48h]\n  __int128 v23; // [rsp+D0h] [rbp+50h] BYREF\n  char v24; // [rsp+EFh] [rbp+6Fh]\n  __int64 v25; // [rsp+F0h] [rbp+70h]\n\n  v25 = -2; /*0x14296cc73*/\n  v2 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 632); /*0x14296cc7e*/\n  *(_QWORD *)(a1 + 632) = 0; /*0x14296cc85*/\n  if ( v2 ) /*0x14296cc93*/\n    (**v2)(v2, 1); /*0x14296cca0*/\n  v3 = sub_140052520(a1 + 48); /*0x14296ccaf*/\n  sub_14296D020(&v14, v3, *(_QWORD *)(a1 + 736), *(unsigned __int16 *)(a1 + 744)); /*0x14296ccc8*/\n  if ( v15 ) /*0x14296ccd3*/\n  {\n    if ( v15 != 1 ) /*0x14296ccdb*/\n    {\n      v24 = 0; /*0x14296cf54*/\n      sub_1408D2AB0(v4); /*0x14296cf58*/\n    }\n    v23 = v14; /*0x14296cce5*/\n    LODWORD(Src) = 100; /*0x14296cce9*/\n    v17 = &off_1502723F0; /*0x14296ccf7*/\n    if ( !(*(unsigned __int8 (__fastcall **)(_QWORD, _QWORD, __int64 *))(**((_QWORD **)&v14 + 1) + 40LL))( /*0x14296cd0d*/\n            *((_QWORD *)&v14 + 1),\n            (unsigned int)v14,\n            &Src) )\n    {\n      result = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int128 *, _QWORD))(*v17)[4])( /*0x14296cd2a*/\n                 v17,\n                 &v23,\n                 (unsigned int)Src);\n      if ( !(_BYTE)result ) /*0x14296cd32*/\n        return result; /*0x14296cd32*/\n    }\n    LODWORD(v20[0]) = *(unsigned __int16 *)(a1 + 744); /*0x14296cd3f*/\n    Src = 2; /*0x14296cd42*/\n    v17 = (__int64 (__fastcall ***)())v20; /*0x14296cd4e*/\n    v21 = \"[LAN] port {} already occupied, trying ephemeral port\"; /*0x14296cd59*/\n    v22 = 53; /*0x14296cd5d*/\n    v24 = 0; /*0x14296cd73*/\n    _guard_dispatch_icall_fptr(); /*0x14296cd87*/\n    v6 = *(_QWORD *)(a1 + 736); /*0x14296cd8b*/\n    v24 = 0; /*0x14296cd92*/\n    sub_14296D020(&Src, v3, v6, 0); /*0x14296cda0*/\n    result = (unsigned __int8)v18; /*0x14296cda6*/\n    if ( (_BYTE)v18 ) /*0x14296cdac*/\n    {\n      if ( (unsigned __int8)v18 != 1 ) /*0x14296cdb1*/\n      {\n        v24 = 0; /*0x14296cdb7*/\n        sub_1408D2AB0(v7); /*0x14296cdbb*/\n      }\n      return result; /*0x14296cdb1*/\n    }\n    v8 = Src; /*0x14296cdc7*/\n  }\n  else\n  {\n    v8 = v14; /*0x14296cdc1*/\n  }\n  *(_QWORD *)&v14 = 0; /*0x14296cdcb*/\n  v9 = *(void (__fastcall ****)(_QWORD, __int64))(a1 + 632); /*0x14296cdd3*/\n  *(_QWORD *)(a1 + 632) = v8; /*0x14296cdda*/\n  if ( v9 ) /*0x14296cde4*/\n  {\n    (**v9)(v9, 1); /*0x14296cdf4*/\n    v8 = *(_QWORD *)(a1 + 632); /*0x14296cdfa*/\n  }\n  v13[0] = a1; /*0x14296ce01*/\n  v13[3] = sub_1429A6370; /*0x14296ce0c*/\n  v13[2] = sub_1429A61F0; /*0x14296ce17*/\n  v24 = 1; /*0x14296ce1b*/\n  sub_140078170(v8, a1, v13); /*0x14296ce26*/\n  v24 = 1; /*0x14296ce41*/\n  _guard_dispatch_icall_fptr(); /*0x14296ce49*/\n  sub_14006F530((void *)(a1 + 640), &Src); /*0x14296ce5b*/\n  if ( v19 >= 0x10 ) /*0x14296ce69*/\n  {\n    v10 = Src; /*0x14296ce6b*/\n    if ( v19 + 1 >= 0x1000 ) /*0x14296ce7a*/\n    {\n      if ( (unsigned __int64)(Src - 8 - *(_QWORD *)(Src - 8)) >= 0x20 ) /*0x14296ce8b*/\n        goto LABEL_28; /*0x14296ce8b*/\n      v10 = *(_QWORD *)(Src - 8); /*0x14296ce98*/\n    }\n    sub_1500BAE10(v10); /*0x14296ce9b*/\n  }\n  v24 = 1; /*0x14296cea0*/\n  p_Src = &Src; /*0x14296cea4*/\n  sub_14006FCF0((void *)(a1 + 640), &Src); /*0x14296ceae*/\n  if ( v19 >= 0x10 ) /*0x14296cebd*/\n    p_Src = (__int64 *)Src; /*0x14296cebf*/\n  v21 = (const char *)p_Src; /*0x14296cec3*/\n  v22 = v18; /*0x14296cec7*/\n  v20[0] = 13; /*0x14296cecb*/\n  v20[1] = &v21; /*0x14296ced7*/\n  *(_QWORD *)&v23 = \"[LAN] listening on {}\"; /*0x14296cee2*/\n  *((_QWORD *)&v23 + 1) = 21; /*0x14296cee6*/\n  (*(void (__fastcall **)(__int64, __int64, __int128 *, _QWORD *))(*(_QWORD *)a1 + 64LL))(a1, 4, &v23, v20); /*0x14296cf05*/\n  result = v19; /*0x14296cf0c*/\n  if ( v19 >= 0x10 ) /*0x14296cf14*/\n  {\n    v12 = Src; /*0x14296cf16*/\n    if ( v19 + 1 < 0x1000 ) /*0x14296cf25*/\n      return sub_1500BAE10(v12); /*0x14296cf42*/\n    if ( (unsigned __int64)(Src - 8 - *(_QWORD *)(Src - 8)) < 0x20 ) /*0x14296cf36*/\n    {\n      v12 = *(_QWORD *)(Src - 8); /*0x14296cf3f*/\n      return sub_1500BAE10(v12); /*0x14296cf3f*/\n    }\nLABEL_28:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14296cf5e*/\n  }\n  return result; /*0x14296cf48*/\n}",
  "refs": [
    {
      "addr": "0x140052520",
      "name": "sub_140052520"
    },
    {
      "addr": "0x14296d020",
      "name": "sub_14296D020"
    },
    {
      "addr": "0x1408d2ab0",
      "name": "sub_1408D2AB0"
    },
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x1508037e3",
      "name": "aLanPortAlready",
      "string": "[LAN] port {} already occupied, trying ephemeral port"
    },
    {
      "addr": "0x150cc7010",
      "name": "__guard_dispatch_icall_fptr"
    },
    {
      "addr": "0x1429a6370",
      "name": "sub_1429A6370"
    },
    {
      "addr": "0x1429a61f0",
      "name": "sub_1429A61F0"
    },
    {
      "addr": "0x140078170",
      "name": "sub_140078170"
    },
    {
      "addr": "0x14006f530",
      "name": "sub_14006F530"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x14006fcf0",
      "name": "sub_14006FCF0"
    },
    {
      "addr": "0x1507dd752",
      "name": "aLanListeningOn",
      "string": "[LAN] listening on {}"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
