# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x145225F90",
  "code": "// Hidden C++ exception states: #wind=8\n__int64 __fastcall sub_145225F90(__int64 a1, __int64 a2)\n{\n  __int64 v4; // rbx\n  __int64 v5; // rdx\n  __int64 v6; // rcx\n  __int64 v7; // r8\n  __int64 v8; // rcx\n  __int64 v9; // rcx\n  _BYTE *v10; // rdi\n  __int64 v11; // r14\n  __int64 v12; // r15\n  __int64 v13; // rdx\n  _BYTE *v14; // rdi\n  __int64 v15; // r14\n  __int64 v16; // r15\n  __int64 v17; // rdx\n  volatile signed __int32 *v18; // rbx\n  __int64 v19; // rcx\n  _QWORD v21[2]; // [rsp+1F0h] [rbp-50h] BYREF\n  int v22; // [rsp+200h] [rbp-40h]\n  _BYTE *v23; // [rsp+208h] [rbp-38h]\n  __int64 v24; // [rsp+210h] [rbp-30h]\n  _BYTE v25[256]; // [rsp+218h] [rbp-28h] BYREF\n  _BYTE *v26; // [rsp+318h] [rbp+D8h]\n  __int64 v27; // [rsp+320h] [rbp+E0h]\n  _BYTE v28[384]; // [rsp+328h] [rbp+E8h] BYREF\n  __int16 v29; // [rsp+4A8h] [rbp+268h]\n  char v30; // [rsp+4AAh] [rbp+26Ah]\n  unsigned __int64 v31; // [rsp+4B0h] [rbp+270h]\n  __int64 v32; // [rsp+4B8h] [rbp+278h]\n  __int16 v33; // [rsp+4C0h] [rbp+280h]\n  __int64 (__fastcall **v34)(); // [rsp+4C8h] [rbp+288h] BYREF\n  __int16 v35; // [rsp+4D0h] [rbp+290h]\n  __int128 v36; // [rsp+4D8h] [rbp+298h]\n  __int128 v37; // [rsp+4E8h] [rbp+2A8h] BYREF\n  void *v38[2]; // [rsp+4F8h] [rbp+2B8h]\n  __int128 v39; // [rsp+508h] [rbp+2C8h]\n  __int64 v40; // [rsp+518h] [rbp+2D8h]\n  __int128 v41; // [rsp+520h] [rbp+2E0h]\n  char *v42; // [rsp+530h] [rbp+2F0h]\n  __int128 v43; // [rsp+538h] [rbp+2F8h]\n  void *v44[2]; // [rsp+548h] [rbp+308h]\n  __int64 v45; // [rsp+558h] [rbp+318h]\n  __int64 v46; // [rsp+560h] [rbp+320h]\n  int v47; // [rsp+568h] [rbp+328h]\n  char v48; // [rsp+56Ch] [rbp+32Ch]\n  __int64 (__fastcall **v49)(); // [rsp+570h] [rbp+330h] BYREF\n  __int16 v50; // [rsp+578h] [rbp+338h]\n  __int128 v51; // [rsp+580h] [rbp+340h]\n  __int128 v52; // [rsp+590h] [rbp+350h] BYREF\n  void *v53[2]; // [rsp+5A0h] [rbp+360h]\n  __int128 v54; // [rsp+5B0h] [rbp+370h]\n  __int64 v55; // [rsp+5C0h] [rbp+380h]\n  __int128 v56; // [rsp+5C8h] [rbp+388h]\n  char *v57; // [rsp+5D8h] [rbp+398h]\n  __int128 v58; // [rsp+5E0h] [rbp+3A0h]\n  void *Block[2]; // [rsp+5F0h] [rbp+3B0h]\n  __int64 v60; // [rsp+600h] [rbp+3C0h]\n  __int64 v61; // [rsp+608h] [rbp+3C8h]\n  int v62; // [rsp+610h] [rbp+3D0h]\n  char v63; // [rsp+614h] [rbp+3D4h]\n  char v64; // [rsp+618h] [rbp+3D8h]\n  __int64 v65; // [rsp+61Ch] [rbp+3DCh]\n  char v66; // [rsp+628h] [rbp+3E8h]\n  _QWORD v67[4]; // [rsp+630h] [rbp+3F0h] BYREF\n  int v68; // [rsp+650h] [rbp+410h]\n  char v69; // [rsp+654h] [rbp+414h]\n  char *v70; // [rsp+658h] [rbp+418h]\n  __int64 v71; // [rsp+660h] [rbp+420h]\n  __int64 (__fastcall *v72)(); // [rsp+668h] [rbp+428h]\n  _QWORD v73[2]; // [rsp+670h] [rbp+430h] BYREF\n  __int128 v74; // [rsp+680h] [rbp+440h] BYREF\n  __int128 v75; // [rsp+690h] [rbp+450h] BYREF\n  __int128 v76; // [rsp+6A0h] [rbp+460h]\n  _OWORD v77[2]; // [rsp+6B0h] [rbp+470h] BYREF\n  __int128 v78; // [rsp+6D0h] [rbp+490h]\n  __int128 v79; // [rsp+6E0h] [rbp+4A0h] BYREF\n  __int128 v80; // [rsp+6F0h] [rbp+4B0h]\n  __int64 v81; // [rsp+708h] [rbp+4C8h]\n\n  v81 = -2; /*0x145225fb2*/\n  v78 = 0; /*0x145225fcd*/\n  v80 = 0; /*0x145225fd4*/\n  v79 = 0; /*0x145225fdb*/\n  memset(v77, 0, sizeof(v77)); /*0x145225fe9*/\n  v76 = 0; /*0x145225ff0*/\n  v75 = 0; /*0x145225ff7*/\n  v74 = 0; /*0x145225ffe*/\n  DWORD2(v78) = 1063256064; /*0x145226005*/\n  sub_14092ADE0((char *)&v75 + 8, 8); /*0x145226014*/\n  v79 = 0; /*0x14522601a*/\n  *(_QWORD *)&v80 = 0; /*0x145226021*/\n  BYTE9(v80) = 0; /*0x14522602c*/\n  *(_QWORD *)&v74 = &off_150270BF0; /*0x14522603a*/\n  v4 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x14522605b*/\n  if ( !v4 ) /*0x145226061*/\n    sub_141320A60(24); /*0x145226667*/\n  *(_QWORD *)(v4 + 8) = 0x100000001LL; /*0x145226071*/\n  *(_QWORD *)v4 = off_150270C00; /*0x14522607c*/\n  *(_BYTE *)(v4 + 16) = 1; /*0x145226086*/\n  *((_QWORD *)&v74 + 1) = v4 + 16; /*0x14522608a*/\n  *(_QWORD *)&v75 = v4; /*0x145226091*/\n  *(_QWORD *)&v74 = off_1502746F0; /*0x14522609f*/\n  sub_145224D60(&v74); /*0x1452260b0*/\n  v21[1] = &v74; /*0x1452260b6*/\n  v22 = -1; /*0x1452260ba*/\n  v23 = v25; /*0x1452260c5*/\n  v24 = 0x800000000LL; /*0x1452260d3*/\n  v26 = v28; /*0x1452260de*/\n  v27 = 0x800000000LL; /*0x1452260e5*/\n  v29 = -4; /*0x1452260ec*/\n  v30 = 1; /*0x1452260f5*/\n  v31 = 0xFFFFFFFF00000000uLL; /*0x145226106*/\n  v32 = 0; /*0x14522610d*/\n  v33 = 0; /*0x145226118*/\n  v21[0] = off_150280B88; /*0x145226128*/\n  v35 = 0; /*0x14522612c*/\n  v34 = off_150280B90; /*0x14522613c*/\n  v36 = 0; /*0x14522614d*/\n  v37 = 0; /*0x145226154*/\n  *(_OWORD *)v38 = 0; /*0x14522615b*/\n  v39 = 0; /*0x145226162*/\n  v40 = 256; /*0x145226169*/\n  v41 = 0; /*0x145226174*/\n  v42 = (char *)&v37 + 8; /*0x14522617b*/\n  v43 = 0; /*0x145226182*/\n  *(_OWORD *)v44 = 0; /*0x145226189*/\n  v45 = 0; /*0x145226190*/\n  v46 = 512; /*0x14522619b*/\n  v47 = 324; /*0x1452261a6*/\n  v48 = 0; /*0x1452261b0*/\n  v50 = 0; /*0x1452261b7*/\n  v49 = off_150280D60; /*0x1452261c7*/\n  v51 = 0; /*0x1452261d5*/\n  v52 = 0; /*0x1452261dc*/\n  *(_OWORD *)v53 = 0; /*0x1452261e3*/\n  v54 = 0; /*0x1452261ea*/\n  v55 = 256; /*0x1452261f1*/\n  v56 = 0; /*0x1452261fc*/\n  v57 = (char *)&v52 + 8; /*0x145226203*/\n  *(_OWORD *)Block = 0; /*0x14522620a*/\n  v58 = 0; /*0x145226211*/\n  v60 = 0; /*0x145226218*/\n  v61 = 512; /*0x145226223*/\n  v62 = 324; /*0x14522622e*/\n  v63 = 0; /*0x145226238*/\n  v64 = 32; /*0x14522623f*/\n  v65 = 4; /*0x145226246*/\n  v66 = 0; /*0x145226251*/\n  v73[1] = 0; /*0x145226258*/\n  v73[0] = off_1504D1B30; /*0x14522626a*/\n  if ( !qword_153958688 ) /*0x145226279*/\n    sub_14092AC20(v6, v5, v7); /*0x14522627b*/\n  v67[2] = sub_14531A820; /*0x14522628f*/\n  v67[3] = 0; /*0x145226296*/\n  v68 = 1423027338; /*0x1452262a1*/\n  v69 = 4; /*0x1452262ab*/\n  v67[0] = a1; /*0x1452262b2*/\n  v70 = (char *)&v75 + 8; /*0x1452262c0*/\n  v71 = 0; /*0x1452262c7*/\n  v72 = sub_14531A800; /*0x1452262d9*/\n  sub_142C7DEA0(v21, &v34, v67, v73); /*0x1452262f5*/\n  if ( v66 == 1 ) /*0x145226302*/\n    sub_140B4E930(&v49, a2); /*0x14522630e*/\n  else\n    sub_140B4E930(&v34, a2); /*0x14522631c*/\n  v21[0] = off_150280B88; /*0x145226322*/\n  v49 = off_150280D60; /*0x145226326*/\n  free(Block[0]); /*0x145226334*/\n  if ( *((_QWORD *)&v58 + 1) ) /*0x145226344*/\n    sub_1500BAE10(*((_QWORD *)&v58 + 1)); /*0x14522634b*/\n  free(v53[1]); /*0x145226357*/\n  if ( v53[0] ) /*0x145226367*/\n    sub_1500BAE10(v53[0]); /*0x14522636e*/\n  v8 = v51; /*0x145226373*/\n  if ( (_QWORD)v51 ) /*0x14522637d*/\n  {\n    if ( (_QWORD)v52 - (_QWORD)v51 >= 0x1000u ) /*0x145226390*/\n    {\n      if ( (unsigned __int64)(v51 - 8 - *(_QWORD *)(v51 - 8)) >= 0x20 ) /*0x1452263a1*/\n        goto LABEL_58; /*0x1452263a1*/\n      v8 = *(_QWORD *)(v51 - 8); /*0x1452263ab*/\n    }\n    sub_1500BAE10(v8); /*0x1452263b5*/\n    v51 = 0; /*0x1452263bd*/\n    *(_QWORD *)&v52 = 0; /*0x1452263c0*/\n  }\n  v34 = off_150280B90; /*0x1452263c8*/\n  free(v44[0]); /*0x1452263d6*/\n  if ( *((_QWORD *)&v43 + 1) ) /*0x1452263e6*/\n    sub_1500BAE10(*((_QWORD *)&v43 + 1)); /*0x1452263ed*/\n  free(v38[1]); /*0x1452263f9*/\n  if ( v38[0] ) /*0x145226409*/\n    sub_1500BAE10(v38[0]); /*0x145226410*/\n  v9 = v36; /*0x145226415*/\n  if ( (_QWORD)v36 ) /*0x14522641f*/\n  {\n    if ( (_QWORD)v37 - (_QWORD)v36 >= 0x1000u ) /*0x145226432*/\n    {\n      if ( (unsigned __int64)(v36 - 8 - *(_QWORD *)(v36 - 8)) >= 0x20 ) /*0x145226443*/\n        goto LABEL_58; /*0x145226443*/\n      v9 = *(_QWORD *)(v36 - 8); /*0x14522644d*/\n    }\n    sub_1500BAE10(v9); /*0x145226457*/\n    v36 = 0; /*0x14522645f*/\n    *(_QWORD *)&v37 = 0; /*0x145226462*/\n  }\n  v21[0] = off_1502746F8; /*0x145226471*/\n  v10 = v26; /*0x145226475*/\n  if ( (_DWORD)v27 ) /*0x14522648f*/\n  {\n    v11 = 48LL * (unsigned int)v27; /*0x145226495*/\n    v12 = 0; /*0x145226499*/\n    do /*0x1452264b0*/\n    {\n      if ( v10[v12 + 16] == 1 ) /*0x1452264b8*/\n      {\n        v13 = *(_QWORD *)&v10[v12 + 8]; /*0x1452264ba*/\n        if ( (v13 & 0x80000000000000LL) != 0 ) /*0x1452264c4*/\n          (*((void (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 4))( /*0x1452264db*/\n            off_1538E3BF8[0],\n            (v13 & 0xFF00FFFFFFFFFFFFuLL) - 8);\n        *(_QWORD *)&v10[v12 + 8] = 0; /*0x1452264a0*/\n      }\n      v12 += 48; /*0x1452264a9*/\n    }\n    while ( v11 != v12 ); /*0x1452264b0*/\n    v10 = v26; /*0x1452264e4*/\n  }\n  if ( v28 != v10 && v10 ) /*0x1452264fa*/\n    (*((void (__fastcall **)(__int64 (__fastcall ***)(), _BYTE *))*off_1538E3BF8[0] + 2))(off_1538E3BF8[0], v10); /*0x145226506*/\n  v14 = v23; /*0x14522650d*/\n  if ( (_DWORD)v24 ) /*0x145226518*/\n  {\n    v15 = 32LL * (unsigned int)v24; /*0x14522651a*/\n    v16 = 0; /*0x14522651e*/\n    do /*0x145226540*/\n    {\n      if ( v14[v16 + 16] == 1 ) /*0x145226548*/\n      {\n        v17 = *(_QWORD *)&v14[v16 + 8]; /*0x14522654a*/\n        if ( (v17 & 0x80000000000000LL) != 0 ) /*0x145226554*/\n          (*((void (__fastcall **)(__int64 (__fastcall ***)(), unsigned __int64))*off_1538E3BF8[0] + 4))( /*0x14522656b*/\n            off_1538E3BF8[0],\n            (v17 & 0xFF00FFFFFFFFFFFFuLL) - 8);\n        *(_QWORD *)&v14[v16 + 8] = 0; /*0x145226530*/\n      }\n      v16 += 32; /*0x145226539*/\n    }\n    while ( v15 != v16 ); /*0x145226540*/\n    v14 = v23; /*0x145226574*/\n  }\n  if ( v25 != v14 && v14 ) /*0x145226592*/\n    (*((void (__fastcall **)(__int64 (__fastcall ***)(), _BYTE *))*off_1538E3BF8[0] + 2))(off_1538E3BF8[0], v14); /*0x14522659e*/\n  *(_QWORD *)&v74 = &off_150270BF0; /*0x1452265ac*/\n  **((_BYTE **)&v74 + 1) = 0; /*0x1452265ba*/\n  v18 = (volatile signed __int32 *)v75; /*0x1452265bd*/\n  if ( (_QWORD)v75 ) /*0x1452265c7*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(v75 + 8)) ) /*0x1452265c9*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v18)(v18); /*0x1452265d8*/\n      if ( !_InterlockedDecrement(v18 + 3) ) /*0x1452265de*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v18 + 8LL))(v18); /*0x1452265ee*/\n    }\n  }\n  sub_1409D9A90(&v79); /*0x1452265f7*/\n  sub_14092B110((char *)v77 + 8); /*0x145226603*/\n  v19 = *((_QWORD *)&v75 + 1); /*0x145226608*/\n  if ( *((_QWORD *)&v75 + 1) ) /*0x145226612*/\n  {\n    if ( *((_QWORD *)&v76 + 1) - *((_QWORD *)&v75 + 1) < 0x1000u ) /*0x145226625*/\n    {\nLABEL_56:\n      sub_1500BAE10(v19); /*0x14522663f*/\n      return a2; /*0x14522663f*/\n    }\n    if ( (unsigned __int64)(*((_QWORD *)&v75 + 1) - 8LL - *(_QWORD *)(*((_QWORD *)&v75 + 1) - 8LL)) < 0x20 ) /*0x145226636*/\n    {\n      v19 = *(_QWORD *)(*((_QWORD *)&v75 + 1) - 8LL); /*0x14522663c*/\n      goto LABEL_56; /*0x14522663c*/\n    }\nLABEL_58:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x145226672*/\n  }\n  return a2; /*0x145226647*/\n}",
  "refs": [
    {
      "addr": "0x14092ade0",
      "name": "sub_14092ADE0"
    },
    {
      "addr": "0x150270bf0",
      "name": "off_150270BF0"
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
      "addr": "0x150270c00",
      "name": "off_150270C00"
    },
    {
      "addr": "0x1502746f0",
      "name": "off_1502746F0"
    },
    {
      "addr": "0x145224d60",
      "name": "sub_145224D60"
    },
    {
      "addr": "0x150280b88",
      "name": "off_150280B88"
    },
    {
      "addr": "0x150280b90",
      "name": "off_150280B90"
    },
    {
      "addr": "0x150280d60",
      "name": "off_150280D60"
    },
    {
      "addr": "0x1504d1b30",
      "name": "off_1504D1B30"
    },
    {
      "addr": "0x14092ac20",
      "name": "sub_14092AC20"
    },
    {
      "addr": "0x153958688",
      "name": "qword_153958688"
    },
    {
      "addr": "0x14531a820",
      "name": "sub_14531A820"
    },
    {
      "addr": "0x14531a800",
      "name": "sub_14531A800"
    },
    {
      "addr": "0x142c7dea0",
      "name": "sub_142C7DEA0"
    },
    {
      "addr": "0x140b4e930",
      "name": "sub_140B4E930"
    },
    {
      "addr": "0x150cccbe8",
      "name": "__imp_free"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1502746f8",
      "name": "off_1502746F8"
    },
    {
      "addr": "0x1409d9a90",
      "name": "sub_1409D9A90"
    },
    {
      "addr": "0x14092b110",
      "name": "sub_14092B110"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
