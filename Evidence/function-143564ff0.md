# IDA function capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x143564FF0",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_143564FF0(__int64 a1, unsigned __int64 a2, __int64 a3, unsigned int a4)\n{\n  unsigned __int64 v6; // rdi\n  __int64 v8; // rax\n  char v9; // r15\n  __int64 v10; // rax\n  unsigned __int64 v11; // rbx\n  __int64 v12; // rcx\n  char *v13; // r14\n  _QWORD *v14; // r15\n  void **v15; // r12\n  _QWORD *v16; // r14\n  unsigned __int64 v17; // r13\n  __int64 v19; // rcx\n  __int64 v20; // rcx\n  void *Buf1[3]; // [rsp+30h] [rbp-50h] BYREF\n  unsigned __int64 v22; // [rsp+48h] [rbp-38h]\n  _QWORD Buf2[2]; // [rsp+50h] [rbp-30h] BYREF\n  size_t Size; // [rsp+60h] [rbp-20h]\n  unsigned __int64 v25; // [rsp+68h] [rbp-18h]\n  __int128 v26; // [rsp+70h] [rbp-10h] BYREF\n  unsigned __int64 v27; // [rsp+80h] [rbp+0h]\n  unsigned __int64 v28; // [rsp+88h] [rbp+8h]\n  __int64 v29; // [rsp+90h] [rbp+10h]\n\n  v29 = -2; /*0x14356500b*/\n  v6 = a2; /*0x143565019*/\n  if ( (unsigned __int8)sub_140001A00(a2) == 2 ) /*0x143565029*/\n  {\n    v8 = sub_140002030(v6, 0); /*0x143565030*/\nLABEL_6:\n    v6 = v8; /*0x14356505f*/\n    v9 = 1; /*0x143565062*/\n    goto LABEL_7; /*0x143565062*/\n  }\n  v9 = 0; /*0x14356503f*/\n  if ( (unsigned __int8)sub_140001A00(v6) == 1 && sub_140002000(v6, 0) >= 0 ) /*0x143565053*/\n  {\n    v8 = sub_140002000(v6, 0); /*0x14356505a*/\n    goto LABEL_6; /*0x14356505a*/\n  }\nLABEL_7:\n  if ( (unsigned __int8)sub_140001A00(a3) == 2 ) /*0x143565071*/\n  {\n    v10 = sub_140002030(a3, 0); /*0x143565078*/\n  }\n  else\n  {\n    if ( (unsigned __int8)sub_140001A00(a3) != 1 || sub_140002000(a3, 0) < 0 ) /*0x14356509c*/\n    {\n      sub_140003690(a1); /*0x143565234*/\n      return 0; /*0x143565234*/\n    }\n    v10 = sub_140002000(a3, 0); /*0x1435650a7*/\n  }\n  v11 = v10; /*0x1435650ac*/\n  if ( ((unsigned __int8)sub_140003690(a1) & (unsigned __int8)v9) != 1 ) /*0x1435650be*/\n    return 0; /*0x143565239*/\n  v26 = 0; /*0x1435650c7*/\n  v27 = 0; /*0x1435650cb*/\n  v28 = 15; /*0x1435650d3*/\n  sub_140001DC0(a1, Buf2, &v26); /*0x1435650e6*/\n  if ( v28 >= 0x10 ) /*0x1435650f4*/\n  {\n    v12 = v26; /*0x1435650f6*/\n    if ( v28 + 1 >= 0x1000 ) /*0x143565105*/\n    {\n      if ( (unsigned __int64)(v26 - 8 - *(_QWORD *)(v26 - 8)) >= 0x20 ) /*0x143565116*/\n        goto LABEL_55; /*0x143565116*/\n      v12 = *(_QWORD *)(v26 - 8); /*0x143565123*/\n    }\n    sub_1500BAE10(v12); /*0x143565126*/\n  }\n  if ( (Size & 3) == 0 && Size < 0xA00001 ) /*0x143565135*/\n  {\n    v13 = (char *)&v26; /*0x143565145*/\n    v14 = Buf2; /*0x143565149*/\n    sub_141DC6820(&v26, Buf2); /*0x143565153*/\n    if ( v27 > 0x4000000 ) /*0x143565164*/\n    {\n      a4 = 0; /*0x143565255*/\n      goto LABEL_43; /*0x143565255*/\n    }\n    if ( v28 >= 0x10 ) /*0x14356516f*/\n      v13 = (char *)v26; /*0x143565171*/\n    v15 = Buf1; /*0x143565175*/\n    sub_141DC6360(Buf1, v13, v27, 1); /*0x143565182*/\n    if ( v25 >= 0x10 ) /*0x143565191*/\n      v14 = (_QWORD *)Buf2[0]; /*0x143565193*/\n    v16 = Buf1[0]; /*0x143565197*/\n    v17 = v22; /*0x14356519b*/\n    if ( v22 >= 0x10 ) /*0x1435651a3*/\n      v15 = (void **)Buf1[0]; /*0x1435651a3*/\n    if ( Buf1[2] != (void *)Size || Size && memcmp(v15, v14, Size) ) /*0x1435651b8*/\n      goto LABEL_32; /*0x1435651bf*/\n    if ( v6 && v11 ) /*0x1435651d1*/\n    {\n      if ( v6 >= 0x1001 || v11 >= 0x1001 ) /*0x1435651e8*/\n      {\nLABEL_32:\n        a4 = 0; /*0x1435651f3*/\n        goto LABEL_33; /*0x1435651f3*/\n      }\n      LOBYTE(a4) = 4 * v11 * v6 == v27; /*0x1435652ee*/\n    }\n    else\n    {\n      LOBYTE(a4) = ((v27 | v6 | v11) == 0) & a4; /*0x1435652db*/\n    }\nLABEL_33:\n    if ( v17 >= 0x10 ) /*0x1435651f9*/\n    {\n      if ( v17 + 1 >= 0x1000 ) /*0x143565206*/\n      {\n        if ( (unsigned __int64)v16 - *(v16 - 1) - 8 >= 0x20 ) /*0x143565217*/\n          goto LABEL_55; /*0x143565217*/\n        v16 = (_QWORD *)*(v16 - 1); /*0x143565224*/\n      }\n      sub_1500BAE10(v16); /*0x14356522a*/\n    }\nLABEL_43:\n    if ( v28 >= 0x10 ) /*0x14356525f*/\n    {\n      v19 = v26; /*0x143565261*/\n      if ( v28 + 1 >= 0x1000 ) /*0x143565270*/\n      {\n        if ( (unsigned __int64)(v26 - 8 - *(_QWORD *)(v26 - 8)) >= 0x20 ) /*0x143565281*/\n          goto LABEL_55; /*0x143565281*/\n        v19 = *(_QWORD *)(v26 - 8); /*0x14356528a*/\n      }\n      sub_1500BAE10(v19); /*0x14356528d*/\n    }\n    goto LABEL_48; /*0x14356528d*/\n  }\n  a4 = 0; /*0x143565251*/\nLABEL_48:\n  if ( v25 >= 0x10 ) /*0x14356529a*/\n  {\n    v20 = Buf2[0]; /*0x14356529c*/\n    if ( v25 + 1 < 0x1000 ) /*0x1435652ab*/\n    {\nLABEL_52:\n      sub_1500BAE10(v20); /*0x1435652c8*/\n      return a4; /*0x1435652cd*/\n    }\n    if ( (unsigned __int64)(Buf2[0] - 8LL - *(_QWORD *)(Buf2[0] - 8LL)) < 0x20 ) /*0x1435652bc*/\n    {\n      v20 = *(_QWORD *)(Buf2[0] - 8LL); /*0x1435652c5*/\n      goto LABEL_52; /*0x1435652c5*/\n    }\nLABEL_55:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1435652f7*/\n  }\n  return a4; /*0x14356523d*/\n}",
  "refs": [
    {
      "addr": "0x140002030",
      "name": "sub_140002030"
    },
    {
      "addr": "0x140001a00",
      "name": "sub_140001A00"
    },
    {
      "addr": "0x140002000",
      "name": "sub_140002000"
    },
    {
      "addr": "0x140003690",
      "name": "sub_140003690"
    },
    {
      "addr": "0x140001dc0",
      "name": "sub_140001DC0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x141dc6820",
      "name": "sub_141DC6820"
    },
    {
      "addr": "0x141dc6360",
      "name": "sub_141DC6360"
    },
    {
      "addr": "0x1500cbf20",
      "name": "memcmp"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
