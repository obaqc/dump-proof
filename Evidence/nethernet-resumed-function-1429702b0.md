# NetherNet resumed function-1429702b0

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429702B0",
  "code": "// Hidden C++ exception states: #wind=5\nunsigned __int64 __fastcall sub_1429702B0(__int64 a1, __int64 a2, __int64 *a3, _OWORD *a4)\n{\n  __int64 v7; // r14\n  __int64 v8; // rbx\n  _OWORD *v9; // rax\n  __int128 v10; // xmm0\n  __int64 v11; // r14\n  unsigned int v12; // r13d\n  unsigned __int64 v13; // r15\n  size_t v14; // r8\n  _OWORD *v15; // rax\n  __int128 v16; // xmm0\n  _QWORD *v17; // rsi\n  _OWORD *v18; // rdx\n  __int128 v19; // xmm0\n  __int64 v20; // rcx\n  unsigned __int64 v21; // rax\n  __int64 *v22; // rsi\n  __int64 v23; // rcx\n  __int128 *p_Src; // r12\n  __int128 *v25; // r12\n  char *v26; // r15\n  char *v27; // r14\n  int v28; // eax\n  __int128 *v29; // rcx\n  unsigned __int64 v30; // r8\n  __int128 *v31; // rdx\n  __int128 *v32; // r9\n  __int128 *v33; // r9\n  unsigned __int64 result; // rax\n  __int64 v35; // rcx\n  _QWORD v36[4]; // [rsp+30h] [rbp-50h] BYREF\n  __int128 v37; // [rsp+50h] [rbp-30h] BYREF\n  __int128 v38; // [rsp+60h] [rbp-20h]\n  unsigned __int64 v39; // [rsp+70h] [rbp-10h]\n  __int128 v40; // [rsp+A8h] [rbp+28h]\n  __int64 v41; // [rsp+B8h] [rbp+38h]\n  __int128 v42; // [rsp+C0h] [rbp+40h]\n  __int128 v43; // [rsp+D0h] [rbp+50h]\n  __int64 v44; // [rsp+E0h] [rbp+60h]\n  _QWORD *v45; // [rsp+E8h] [rbp+68h]\n  __int128 Src; // [rsp+F0h] [rbp+70h] BYREF\n  __int128 v47; // [rsp+100h] [rbp+80h]\n  _OWORD *v48; // [rsp+110h] [rbp+90h]\n  char v49; // [rsp+11Eh] [rbp+9Eh] BYREF\n  char v50; // [rsp+11Fh] [rbp+9Fh] BYREF\n  __int64 v51; // [rsp+120h] [rbp+A0h]\n\n  v51 = -2; /*0x1429702cb*/\n  v48 = a4; /*0x1429702d6*/\n  v7 = a1 - 264; /*0x1429702e6*/\n  v8 = a1 - 312; /*0x1429702f6*/\n  if ( (unsigned __int8)sub_1400765A0(a1 - 264) ) /*0x1429702f0*/\n  {\n    v9 = v48; /*0x142970305*/\n    v10 = *v48; /*0x14297030c*/\n    v47 = v48[1]; /*0x142970313*/\n    Src = v10; /*0x14297031a*/\n    *((_QWORD *)v48 + 2) = 0; /*0x14297031e*/\n    *((_QWORD *)v9 + 3) = 15; /*0x142970326*/\n    *(_BYTE *)v9 = 0; /*0x14297032e*/\n    v44 = *a3; /*0x142970334*/\n    LOBYTE(v45) = *((_BYTE *)a3 + 16); /*0x14297033d*/\n    v11 = v47; /*0x142970340*/\n    v12 = v47; /*0x142970347*/\n    v13 = (unsigned int)(v47 + 24); /*0x14297034a*/\n    v14 = v13 - v47; /*0x142970351*/\n    if ( v13 <= (unsigned __int64)v47 ) /*0x142970354*/\n    {\n      *(_QWORD *)&v47 = (unsigned int)(v47 + 24); /*0x142970504*/\n      if ( *((_QWORD *)&v47 + 1) < 0x10u ) /*0x142970513*/\n        p_Src = &Src; /*0x14297052e*/\n      else\n        p_Src = (__int128 *)Src; /*0x142970515*/\n    }\n    else\n    {\n      if ( v14 > *((_QWORD *)&v47 + 1) - (_QWORD)v47 ) /*0x14297036a*/\n      {\n        sub_1409DB600(&Src, 0); /*0x14297037f*/\n        goto LABEL_22; /*0x142970385*/\n      }\n      *(_QWORD *)&v47 = (unsigned int)(v47 + 24); /*0x14297051b*/\n      if ( *((_QWORD *)&v47 + 1) < 0x10u ) /*0x142970526*/\n        p_Src = &Src; /*0x142970534*/\n      else\n        p_Src = (__int128 *)Src; /*0x142970528*/\n      memset((char *)p_Src + v11, 0, v14); /*0x14297053e*/\n    }\n    *((_BYTE *)p_Src + v13) = 0; /*0x142970543*/\nLABEL_22:\n    if ( (_DWORD)v11 && (unsigned int)v11 != (_QWORD)v47 ) /*0x14297055c*/\n    {\n      if ( *((_QWORD *)&v47 + 1) < 0x10u ) /*0x142970566*/\n        v25 = &Src; /*0x14297056e*/\n      else\n        v25 = (__int128 *)Src; /*0x142970568*/\n      v26 = (char *)v25 + v47; /*0x142970572*/\n      v27 = (char *)v25 + (unsigned int)v11; /*0x142970575*/\n      sub_1500BE5D0(v25, v27); /*0x14297057e*/\n      sub_1500BE5D0(v27, v26); /*0x142970589*/\n      sub_1500BE5D0(v25, v26); /*0x142970594*/\n    }\n    v28 = 1148; /*0x1429705a0*/\n    if ( v12 < 0x47C ) /*0x1429705a5*/\n      v28 = v12; /*0x1429705a5*/\n    v29 = (__int128 *)Src; /*0x1429705a9*/\n    v30 = *((_QWORD *)&v47 + 1); /*0x1429705ad*/\n    v31 = &Src; /*0x1429705b8*/\n    v32 = &Src; /*0x1429705bc*/\n    if ( *((_QWORD *)&v47 + 1) >= 0x10u ) /*0x1429705bf*/\n      v32 = (__int128 *)Src; /*0x1429705bf*/\n    *(_WORD *)v32 = v28 + 24; /*0x1429705c7*/\n    *((_WORD *)v32 + 1) = 1; /*0x1429705cb*/\n    if ( (_BYTE)v45 != 1 ) /*0x1429705d6*/\n    {\n      *(_DWORD *)qword_1539D6320 = -559038242; /*0x142970701*/\n      sub_1408D2AB0(v29); /*0x142970707*/\n    }\n    if ( v30 >= 0x10 ) /*0x1429705e0*/\n      v31 = v29; /*0x1429705e0*/\n    *(_QWORD *)((char *)v31 + 4) = v44; /*0x1429705e8*/\n    *(_QWORD *)((char *)v31 + 12) = 1; /*0x1429705ec*/\n    *((_DWORD *)v31 + 5) = v28; /*0x1429705f4*/\n    v38 = v47; /*0x142970602*/\n    v37 = Src; /*0x142970606*/\n    if ( *((_QWORD *)&v47 + 1) < 0x10u ) /*0x142970613*/\n      v33 = &v37; /*0x14297061b*/\n    else\n      v33 = (__int128 *)v37; /*0x142970615*/\n    sub_14296F1C0(v8, (__int64)v36, (__int64 (__fastcall ***)())(a1 + 320), (__int64)v33, v47, a2); /*0x14297063a*/\n    v21 = *((_QWORD *)&v38 + 1); /*0x142970640*/\n    v22 = (__int64 *)v48; /*0x142970648*/\n    if ( *((_QWORD *)&v38 + 1) < 0x10u ) /*0x14297064f*/\n      goto LABEL_44; /*0x14297064f*/\n    v23 = v37; /*0x142970651*/\n    goto LABEL_40; /*0x142970651*/\n  }\n  *(_QWORD *)&v37 = a1 - 312; /*0x14297038a*/\n  sub_14006F440((char *)&v37 + 8, a2); /*0x142970398*/\n  v41 = a3[2]; /*0x1429703a2*/\n  v40 = *(_OWORD *)a3; /*0x1429703aa*/\n  v15 = v48; /*0x1429703ae*/\n  v16 = *v48; /*0x1429703b5*/\n  v43 = v48[1]; /*0x1429703bc*/\n  v42 = v16; /*0x1429703c0*/\n  *((_QWORD *)v48 + 2) = 0; /*0x1429703c4*/\n  *((_QWORD *)v15 + 3) = 15; /*0x1429703cc*/\n  *(_BYTE *)v15 = 0; /*0x1429703d4*/\n  v17 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1429703f1*/\n                    off_1538E3BF8[0],\n                    144);\n  if ( !v17 ) /*0x1429703f7*/\n    sub_141320A60(144); /*0x1429706d6*/\n  *v17 = v37; /*0x142970401*/\n  v45 = v17; /*0x14297040e*/\n  sub_14006F440(v17 + 1, (char *)&v37 + 8); /*0x142970412*/\n  v18 = v45; /*0x142970420*/\n  v45[13] = v41; /*0x142970424*/\n  *(_OWORD *)((char *)v18 + 88) = v40; /*0x14297042b*/\n  v19 = v42; /*0x14297042f*/\n  v18[8] = v43; /*0x142970437*/\n  v18[7] = v19; /*0x14297043e*/\n  *(_QWORD *)&v43 = 0; /*0x142970442*/\n  *((_QWORD *)&v43 + 1) = 15; /*0x14297044a*/\n  LOBYTE(v42) = 0; /*0x142970452*/\n  v36[0] = v18; /*0x142970456*/\n  v36[2] = sub_1429A7E70; /*0x142970461*/\n  v36[3] = sub_1429A7DC0; /*0x14297046c*/\n  (*(void (__fastcall **)(__int64, _QWORD *, char *, char *))(*(_QWORD *)v7 + 8LL))(v7, v36, &v49, &v50); /*0x14297048c*/\n  if ( *((_QWORD *)&v43 + 1) >= 0x10u ) /*0x14297049b*/\n  {\n    v20 = v42; /*0x14297049d*/\n    if ( (unsigned __int64)(*((_QWORD *)&v43 + 1) + 1LL) >= 0x1000 ) /*0x1429704ac*/\n    {\n      if ( (unsigned __int64)(v42 - 8 - *(_QWORD *)(v42 - 8)) >= 0x20 ) /*0x1429704bd*/\n        goto LABEL_50; /*0x1429704bd*/\n      v20 = *(_QWORD *)(v42 - 8); /*0x1429704ca*/\n    }\n    sub_1500BAE10(v20); /*0x1429704cd*/\n  }\n  *(_QWORD *)&v43 = 0; /*0x1429704d2*/\n  *((_QWORD *)&v43 + 1) = 15; /*0x1429704da*/\n  LOBYTE(v42) = 0; /*0x1429704e2*/\n  v21 = v39; /*0x1429704e6*/\n  v22 = (__int64 *)v48; /*0x1429704ee*/\n  if ( v39 < 0x10 ) /*0x1429704f5*/\n    goto LABEL_44; /*0x1429704f5*/\n  v23 = *((_QWORD *)&v37 + 1); /*0x1429704fb*/\nLABEL_40:\n  if ( v21 + 1 >= 0x1000 ) /*0x142970660*/\n  {\n    if ( (unsigned __int64)(v23 - 8 - *(_QWORD *)(v23 - 8)) >= 0x20 ) /*0x142970671*/\n      goto LABEL_50; /*0x142970671*/\n    v23 = *(_QWORD *)(v23 - 8); /*0x14297067a*/\n  }\n  sub_1500BAE10(v23); /*0x14297067d*/\nLABEL_44:\n  result = v22[3]; /*0x142970682*/\n  if ( result < 0x10 ) /*0x14297068a*/\n    return result; /*0x14297068a*/\n  v35 = *v22; /*0x14297068c*/\n  if ( result + 1 >= 0x1000 ) /*0x14297069a*/\n  {\n    if ( (unsigned __int64)(v35 - 8 - *(_QWORD *)(v35 - 8)) < 0x20 ) /*0x1429706ab*/\n    {\n      v35 = *(_QWORD *)(v35 - 8); /*0x1429706b4*/\n      return sub_1500BAE10(v35); /*0x1429706b4*/\n    }\nLABEL_50:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1429706e1*/\n  }\n  return sub_1500BAE10(v35); /*0x1429706bd*/\n}",
  "refs": [
    {
      "addr": "0x1409db600",
      "name": "sub_1409DB600"
    },
    {
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x1500be5d0",
      "name": "sub_1500BE5D0"
    },
    {
      "addr": "0x1539d6320",
      "name": "qword_1539D6320"
    },
    {
      "addr": "0x1408d2ab0",
      "name": "sub_1408D2AB0"
    },
    {
      "addr": "0x14296f1c0",
      "name": "sub_14296F1C0"
    },
    {
      "addr": "0x1400765a0",
      "name": "sub_1400765A0"
    },
    {
      "addr": "0x14006f440",
      "name": "sub_14006F440"
    },
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x1429a7e70",
      "name": "sub_1429A7E70"
    },
    {
      "addr": "0x1429a7dc0",
      "name": "sub_1429A7DC0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
