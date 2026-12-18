# NetherNet function 0x142965480

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142965480",
  "code": "// Hidden C++ exception states: #wind=9\n__int64 __fastcall sub_142965480(__int64 a1, __int64 a2)\n{\n  __int64 v2; // r14\n  __int64 v3; // r12\n  size_t i; // rdi\n  const char *v5; // rbx\n  __int64 v6; // rdx\n  __int64 v7; // rdx\n  __int64 v8; // rax\n  __int64 v9; // rax\n  __int64 v10; // rax\n  __int64 result; // rax\n  __int64 v12; // rsi\n  _BYTE *v13; // rbx\n  char *v14; // rax\n  unsigned __int64 v15; // rbx\n  char v16; // dl\n  char v17; // cl\n  char v18; // dl\n  char v19; // cl\n  char v20; // dl\n  char v21; // cl\n  char v22; // dl\n  char v23; // cl\n  char v24; // dl\n  char v25; // cl\n  char v26; // dl\n  char v27; // cl\n  char v28; // dl\n  char v29; // cl\n  char v30; // dl\n  char v31; // cl\n  char v32; // dl\n  char v33; // cl\n  char v34; // dl\n  char v35; // cl\n  char v36; // dl\n  char v37; // cl\n  char v38; // dl\n  char v39; // cl\n  char v40; // dl\n  int v41; // ecx\n  __int64 v42; // r8\n  char v43; // dl\n  char *v44; // rbx\n  char *v45; // rax\n  char *v46; // rcx\n  size_t v47; // rbx\n  size_t v48; // rdx\n  size_t v49; // rax\n  size_t v50; // r8\n  __int64 v51; // rax\n  __int128 *v52; // rdi\n  __int64 v53; // rcx\n  __int64 v54; // rax\n  char *v55; // rdx\n  size_t v56; // rbx\n  __int64 v57; // rdx\n  __int64 v58; // rcx\n  size_t v59; // rax\n  size_t v60; // rbx\n  __int128 *v61; // rdi\n  __int64 v62; // rax\n  size_t v63; // rbx\n  _OWORD *v64; // rdi\n  __int128 v65; // xmm0\n  __int128 v66; // xmm1\n  unsigned __int64 v67; // rcx\n  unsigned __int64 v68; // rdi\n  unsigned __int64 v69; // rdx\n  unsigned __int64 v70; // rax\n  __int64 v71; // rax\n  __int128 v72; // xmm0\n  size_t v73; // rax\n  size_t v74; // rcx\n  __int128 v75; // xmm1\n  __int64 v76; // rax\n  void *v77; // rdx\n  size_t v78; // r8\n  __int128 v79; // xmm0\n  __int128 v80; // xmm1\n  __int64 v81; // rcx\n  _BYTE *v82; // rax\n  __int64 v84; // [rsp+38h] [rbp-48h] BYREF\n  __int64 v85; // [rsp+40h] [rbp-40h]\n  __int128 v86; // [rsp+50h] [rbp-30h] BYREF\n  __int128 v87; // [rsp+60h] [rbp-20h]\n  __int128 v88; // [rsp+70h] [rbp-10h] BYREF\n  __int128 v89; // [rsp+80h] [rbp+0h]\n  __int128 v90; // [rsp+90h] [rbp+10h]\n  size_t v91; // [rsp+A0h] [rbp+20h]\n  unsigned __int64 v92; // [rsp+A8h] [rbp+28h]\n  size_t v93; // [rsp+B0h] [rbp+30h]\n  void *Src; // [rsp+B8h] [rbp+38h]\n  size_t Size; // [rsp+C0h] [rbp+40h]\n  __int64 v96; // [rsp+C8h] [rbp+48h]\n\n  v96 = -2; /*0x14296549f*/\n  v90 = 0; /*0x1429654ae*/\n  v91 = 0; /*0x1429654b2*/\n  sub_140D17270(&v84, a2, &sub_140D15F50); /*0x1429654c5*/\n  v2 = v84; /*0x1429654cb*/\n  v3 = v85; /*0x1429654cf*/\n  for ( i = 0; v2 != v3; v2 += 32 ) /*0x1429654ea*/\n  {\n    while ( 1 ) /*0x1429656c2*/\n    {\n      v14 = (char *)v2; /*0x1429656c2*/\n      if ( *(_QWORD *)(v2 + 24) >= 0x10u ) /*0x1429656c5*/\n        v14 = *(char **)v2; /*0x1429656c7*/\n      v15 = *(_QWORD *)(v2 + 16); /*0x1429656ca*/\n      if ( v15 < 0xE ) /*0x1429656d2*/\n        goto LABEL_13; /*0x1429656d2*/\n      v16 = *v14 + 32; /*0x1429656e1*/\n      if ( (unsigned __int8)(*v14 - 65) >= 0x1Au ) /*0x1429656e5*/\n        v16 = *v14; /*0x1429656e5*/\n      if ( v16 != 97 ) /*0x1429656eb*/\n        goto LABEL_13; /*0x1429656eb*/\n      v17 = v14[1]; /*0x1429656ed*/\n      v18 = v17 + 32; /*0x1429656fb*/\n      if ( (unsigned __int8)(v17 - 65) >= 0x1Au ) /*0x1429656ff*/\n        v18 = v14[1]; /*0x1429656ff*/\n      if ( v18 != 61 ) /*0x142965705*/\n        goto LABEL_13; /*0x142965705*/\n      v19 = v14[2]; /*0x142965707*/\n      v20 = v19 + 32; /*0x142965715*/\n      if ( (unsigned __int8)(v19 - 65) >= 0x1Au ) /*0x142965719*/\n        v20 = v14[2]; /*0x142965719*/\n      if ( v20 != 102 ) /*0x14296571f*/\n        goto LABEL_13; /*0x14296571f*/\n      v21 = v14[3]; /*0x142965721*/\n      v22 = v21 + 32; /*0x14296572f*/\n      if ( (unsigned __int8)(v21 - 65) >= 0x1Au ) /*0x142965733*/\n        v22 = v14[3]; /*0x142965733*/\n      if ( v22 != 105 ) /*0x142965739*/\n        goto LABEL_13; /*0x142965739*/\n      v23 = v14[4]; /*0x14296573f*/\n      v24 = v23 + 32; /*0x14296574d*/\n      if ( (unsigned __int8)(v23 - 65) >= 0x1Au ) /*0x142965751*/\n        v24 = v14[4]; /*0x142965751*/\n      if ( v24 != 110 ) /*0x142965757*/\n        goto LABEL_13; /*0x142965757*/\n      v25 = v14[5]; /*0x14296575d*/\n      v26 = v25 + 32; /*0x14296576b*/\n      if ( (unsigned __int8)(v25 - 65) >= 0x1Au ) /*0x14296576f*/\n        v26 = v14[5]; /*0x14296576f*/\n      if ( v26 != 103 ) /*0x142965775*/\n        goto LABEL_13; /*0x142965775*/\n      v27 = v14[6]; /*0x14296577b*/\n      v28 = v27 + 32; /*0x142965789*/\n      if ( (unsigned __int8)(v27 - 65) >= 0x1Au ) /*0x14296578d*/\n        v28 = v14[6]; /*0x14296578d*/\n      if ( v28 != 101 ) /*0x142965793*/\n        goto LABEL_13; /*0x142965793*/\n      v29 = v14[7]; /*0x142965799*/\n      v30 = v29 + 32; /*0x1429657a7*/\n      if ( (unsigned __int8)(v29 - 65) >= 0x1Au ) /*0x1429657ab*/\n        v30 = v14[7]; /*0x1429657ab*/\n      if ( v30 != 114 ) /*0x1429657b1*/\n        goto LABEL_13; /*0x1429657b1*/\n      v31 = v14[8]; /*0x1429657b7*/\n      v32 = v31 + 32; /*0x1429657c5*/\n      if ( (unsigned __int8)(v31 - 65) >= 0x1Au ) /*0x1429657c9*/\n        v32 = v14[8]; /*0x1429657c9*/\n      if ( v32 != 112 ) /*0x1429657cf*/\n        goto LABEL_13; /*0x1429657cf*/\n      v33 = v14[9]; /*0x1429657d5*/\n      v34 = v33 + 32; /*0x1429657e3*/\n      if ( (unsigned __int8)(v33 - 65) >= 0x1Au ) /*0x1429657e7*/\n        v34 = v14[9]; /*0x1429657e7*/\n      if ( v34 != 114 ) /*0x1429657ed*/\n        goto LABEL_13; /*0x1429657ed*/\n      v35 = v14[10]; /*0x1429657f3*/\n      v36 = v35 + 32; /*0x142965801*/\n      if ( (unsigned __int8)(v35 - 65) >= 0x1Au ) /*0x142965805*/\n        v36 = v14[10]; /*0x142965805*/\n      if ( v36 != 105 ) /*0x14296580b*/\n        goto LABEL_13; /*0x14296580b*/\n      v37 = v14[11]; /*0x142965811*/\n      v38 = v37 + 32; /*0x14296581f*/\n      if ( (unsigned __int8)(v37 - 65) >= 0x1Au ) /*0x142965823*/\n        v38 = v14[11]; /*0x142965823*/\n      if ( v38 != 110 ) /*0x142965829*/\n        goto LABEL_13; /*0x142965829*/\n      v39 = v14[12]; /*0x14296582f*/\n      v40 = v39 + 32; /*0x14296583d*/\n      if ( (unsigned __int8)(v39 - 65) >= 0x1Au ) /*0x142965841*/\n        v40 = v14[12]; /*0x142965841*/\n      if ( v40 != 116 ) /*0x142965847*/\n        goto LABEL_13; /*0x142965847*/\n      v41 = (unsigned __int8)v14[13]; /*0x14296584d*/\n      v42 = (unsigned int)(v41 + 32); /*0x142965854*/\n      v43 = v41 + 32; /*0x14296585b*/\n      if ( (unsigned __int8)(v41 - 65) >= 0x1Au ) /*0x14296585f*/\n        v43 = v14[13]; /*0x14296585f*/\n      if ( v43 != 58 ) /*0x142965865*/\n        goto LABEL_13; /*0x142965865*/\n      if ( v15 == 14 ) /*0x142965872*/\n        goto LABEL_13; /*0x142965872*/\n      Size = v15 - 14; /*0x142965878*/\n      v44 = &v14[v15]; /*0x142965880*/\n      Src = v14 + 14; /*0x142965883*/\n      LOBYTE(v42) = 32; /*0x14296588a*/\n      v45 = (char *)sub_1500C13B0(v14 + 14, v44, v42); /*0x14296588d*/\n      if ( v45 == v44 ) /*0x142965895*/\n        goto LABEL_13; /*0x142965895*/\n      v46 = (char *)Src; /*0x14296589e*/\n      v47 = v45 - (_BYTE *)Src; /*0x1429658a2*/\n      if ( v45 - (_BYTE *)Src == -1 ) /*0x1429658a9*/\n        goto LABEL_13; /*0x1429658a9*/\n      v48 = v45 - (_BYTE *)Src; /*0x1429658b6*/\n      if ( Size < v47 ) /*0x1429658b9*/\n        v48 = Size; /*0x1429658b9*/\n      if ( Size <= v47 ) /*0x1429658bd*/\n        unknown_libname_8(Src, v48); /*0x142965c08*/\n      if ( v45 == Src ) /*0x1429658c6*/\n        goto LABEL_13; /*0x1429658c6*/\n      v49 = v47 + 1; /*0x1429658cc*/\n      if ( Size == v47 + 1 ) /*0x1429658d3*/\n        goto LABEL_13; /*0x1429658d3*/\n      v50 = Size - v49; /*0x1429658d9*/\n      v87 = 0; /*0x1429658dc*/\n      v86 = 0; /*0x1429658e0*/\n      if ( (__int64)(Size - v49) < 0 ) /*0x1429658e4*/\n        unknown_libname_5(Src, v48); /*0x142965c0e*/\n      v93 = v48; /*0x1429658ea*/\n      v51 = 15; /*0x1429658ee*/\n      v52 = &v86; /*0x1429658f3*/\n      if ( v50 >= 0x10 ) /*0x1429658fa*/\n      {\n        Size = v50; /*0x1429658fc*/\n        v53 = 22; /*0x14296590b*/\n        if ( (v50 | 0xF) >= 0x17 ) /*0x142965910*/\n          v53 = v50 | 0xF; /*0x142965910*/\n        v92 = v53; /*0x14296591a*/\n        if ( (v50 | 0xF) < 0xFFF ) /*0x14296591e*/\n        {\n          v52 = (__int128 *)sub_140B9FB50(v53 + 1); /*0x142965944*/\n        }\n        else\n        {\n          v54 = sub_140B9FB50(v53 + 40); /*0x142965924*/\n          v52 = (__int128 *)((v54 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x142965931*/\n          *((_QWORD *)v52 - 1) = v54; /*0x142965935*/\n        }\n        *(_QWORD *)&v86 = v52; /*0x142965947*/\n        v46 = (char *)Src; /*0x14296594b*/\n        v50 = Size; /*0x14296594f*/\n        v51 = v92; /*0x142965953*/\n      }\n      v55 = &v46[v47 + 1]; /*0x14296595b*/\n      *(_QWORD *)&v87 = v50; /*0x14296595e*/\n      *((_QWORD *)&v87 + 1) = v51; /*0x142965962*/\n      v56 = v50; /*0x142965969*/\n      memcpy(v52, v55, v50); /*0x14296596c*/\n      *((_BYTE *)v52 + v56) = 0; /*0x142965971*/\n      v88 = 0; /*0x142965975*/\n      v59 = v93; /*0x142965979*/\n      if ( (v93 & 0x8000000000000000uLL) != 0LL ) /*0x142965980*/\n        unknown_libname_5(v58, v57); /*0x142965c14*/\n      v60 = 15; /*0x142965986*/\n      v61 = &v88; /*0x14296598b*/\n      if ( v93 >= 0x10 ) /*0x142965992*/\n      {\n        v60 = 22; /*0x14296599c*/\n        if ( (v93 | 0xF) >= 0x17 ) /*0x1429659a1*/\n          v60 = v93 | 0xF; /*0x1429659a1*/\n        if ( (v93 | 0xF) < 0xFFF ) /*0x1429659ab*/\n        {\n          v61 = (__int128 *)sub_140B9FB50(v60 + 1); /*0x1429659d2*/\n        }\n        else\n        {\n          v62 = sub_140B9FB50(v60 + 40); /*0x1429659b1*/\n          v61 = (__int128 *)((v62 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x1429659be*/\n          *((_QWORD *)v61 - 1) = v62; /*0x1429659c2*/\n        }\n        *(_QWORD *)&v88 = v61; /*0x1429659d5*/\n        v59 = v93; /*0x1429659d9*/\n      }\n      *(_QWORD *)&v89 = v59; /*0x1429659dd*/\n      *((_QWORD *)&v89 + 1) = v60; /*0x1429659e1*/\n      v63 = v59; /*0x1429659ec*/\n      memcpy(v61, Src, v59); /*0x1429659f2*/\n      *((_BYTE *)v61 + v63) = 0; /*0x1429659f7*/\n      v64 = *((_OWORD **)&v90 + 1); /*0x1429659fb*/\n      if ( *((_QWORD *)&v90 + 1) == v91 ) /*0x142965a03*/\n        break; /*0x142965a03*/\n      v65 = v88; /*0x142965a05*/\n      *(_OWORD *)(*((_QWORD *)&v90 + 1) + 16LL) = v89; /*0x142965a0d*/\n      *v64 = v65; /*0x142965a11*/\n      v66 = v87; /*0x142965a18*/\n      v64[2] = v86; /*0x142965a1c*/\n      v64[3] = v66; /*0x142965a20*/\n      i = (size_t)(v64 + 4); /*0x142965a24*/\n      *((_QWORD *)&v90 + 1) = i; /*0x142965a28*/\n      v2 += 32; /*0x142965a2c*/\n      if ( v2 == v3 ) /*0x142965a33*/\n        goto LABEL_2; /*0x142965a33*/\n    }\n    Src = *((void **)&v90 + 1); /*0x142965a42*/\n    v13 = (_BYTE *)v90; /*0x142965a42*/\n    v93 = *((_QWORD *)&v90 + 1) - v90; /*0x142965a49*/\n    v67 = (__int64)(*((_QWORD *)&v90 + 1) - v90) >> 6; /*0x142965a50*/\n    v68 = v67 + 1; /*0x142965a54*/\n    v69 = 0x3FFFFFFFFFFFFFFLL - (v67 >> 1); /*0x142965a61*/\n    v70 = v67 + (v67 >> 1); /*0x142965a64*/\n    if ( v70 <= v67 + 1 ) /*0x142965a6a*/\n      v70 = v67 + 1; /*0x142965a6a*/\n    if ( v67 > v69 ) /*0x142965a71*/\n      v70 = 0x3FFFFFFFFFFFFFFLL; /*0x142965a71*/\n    if ( v70 >> 58 ) /*0x142965a78*/\n      sub_1408AA080(v70 >> 58, v69); /*0x142965c1a*/\n    v92 = v70 << 6; /*0x142965a89*/\n    if ( v70 ) /*0x142965a90*/\n    {\n      if ( v70 < 0x40 ) /*0x142965a96*/\n      {\n        Size = sub_140B9FB50(v92); /*0x142965ace*/\n      }\n      else\n      {\n        v71 = sub_140B9FB50(v92 | 0x27); /*0x142965aa0*/\n        Size = (v71 + 39) & 0xFFFFFFFFFFFFFFE0uLL; /*0x142965ab1*/\n        *(_QWORD *)(Size - 8) = v71; /*0x142965ab5*/\n      }\n    }\n    else\n    {\n      Size = 0; /*0x142965abb*/\n    }\n    v72 = v88; /*0x142965ad2*/\n    v73 = v93; /*0x142965ada*/\n    v74 = Size; /*0x142965ade*/\n    *(_OWORD *)(Size + v93 + 16) = v89; /*0x142965ae2*/\n    *(_OWORD *)(v74 + v73) = v72; /*0x142965ae7*/\n    v75 = v87; /*0x142965aef*/\n    *(_OWORD *)(v74 + v73 + 32) = v86; /*0x142965af3*/\n    *(_OWORD *)(v74 + v73 + 48) = v75; /*0x142965af8*/\n    if ( v13 == Src ) /*0x142965b01*/\n    {\n      if ( !Src ) /*0x142965bcf*/\n        goto LABEL_12; /*0x142965bcf*/\n      sub_141E1EE70(v13, Src); /*0x142965bdc*/\n      v93 = 0; /*0x142965be1*/\n    }\n    else\n    {\n      v76 = 0; /*0x142965b07*/\n      v77 = Src; /*0x142965b09*/\n      v78 = Size; /*0x142965b0d*/\n      do /*0x142965b8e*/\n      {\n        *(_OWORD *)(v78 + v76 + 16) = 0; /*0x142965b11*/\n        *(_OWORD *)(v78 + v76) = 0; /*0x142965b17*/\n        v79 = *(_OWORD *)&v13[v76]; /*0x142965b1c*/\n        *(_OWORD *)(v78 + v76 + 16) = *(_OWORD *)&v13[v76 + 16]; /*0x142965b25*/\n        *(_OWORD *)(v78 + v76) = v79; /*0x142965b2b*/\n        *(_QWORD *)&v13[v76 + 16] = 0; /*0x142965b30*/\n        *(_QWORD *)&v13[v76 + 24] = 15; /*0x142965b39*/\n        v13[v76] = 0; /*0x142965b42*/\n        *(_OWORD *)(v78 + v76 + 48) = 0; /*0x142965b46*/\n        *(_OWORD *)(v78 + v76 + 32) = 0; /*0x142965b4c*/\n        v80 = *(_OWORD *)&v13[v76 + 48]; /*0x142965b57*/\n        *(_OWORD *)(v78 + v76 + 32) = *(_OWORD *)&v13[v76 + 32]; /*0x142965b5c*/\n        *(_OWORD *)(v78 + v76 + 48) = v80; /*0x142965b62*/\n        *(_QWORD *)&v13[v76 + 48] = 0; /*0x142965b68*/\n        *(_QWORD *)&v13[v76 + 56] = 15; /*0x142965b71*/\n        v13[v76 + 32] = 0; /*0x142965b7a*/\n        v81 = (__int64)&v13[v76 + 64]; /*0x142965b83*/\n        v76 += 64; /*0x142965b87*/\n      }\n      while ( (void *)v81 != v77 ); /*0x142965b8e*/\n      if ( !v13 ) /*0x142965b93*/\n        goto LABEL_12; /*0x142965b93*/\n      sub_141E1EE70(v13, Src); /*0x142965ba0*/\n      if ( v93 >= 0x1000 ) /*0x142965bad*/\n      {\n        v82 = *((_BYTE **)v13 - 1); /*0x142965bb3*/\n        if ( (unsigned __int64)(v13 - 8 - v82) >= 0x20 ) /*0x142965bc2*/\n          goto LABEL_105; /*0x142965bc2*/\n        v93 |= 0x27uLL; /*0x14296567a*/\n        v13 = v82; /*0x14296567f*/\n      }\n    }\n    sub_1500BAE10(v13); /*0x142965689*/\nLABEL_12:\n    *(_QWORD *)&v90 = Size; /*0x14296568e*/\n    i = Size + (v68 << 6); /*0x14296569a*/\n    *((_QWORD *)&v90 + 1) = i; /*0x14296569d*/\n    v91 = Size + v92; /*0x1429656a8*/\nLABEL_13:\n    ; /*0x1429656b0*/\n  }\nLABEL_2:\n  sub_1408AA4F0(&v84); /*0x1429654f0*/\n  v5 = (const char *)v90; /*0x1429654f9*/\n  sub_14299A0F0(v90, i, (__int64)(i - v90) >> 6); /*0x14296550d*/\n  LOBYTE(v6) = 6; /*0x142965517*/\n  sub_140001000(&v86, v6); /*0x142965519*/\n  for ( ; v5 != (const char *)i; v5 += 64 ) /*0x14296553c*/\n  {\n    LOBYTE(v7) = 7; /*0x142965553*/\n    sub_140001000(&v88, v7); /*0x142965555*/\n    sub_140001560((__int64)&v84, v5); /*0x142965561*/\n    v8 = sub_140002820(&v88, \"algorithm\"); /*0x14296556d*/\n    sub_1400019B0(v8, &v84); /*0x142965579*/\n    sub_1400010E0(&v84); /*0x142965581*/\n    sub_140001560((__int64)&v84, v5 + 32); /*0x14296558d*/\n    v9 = sub_140002820(&v88, \"digest\"); /*0x142965599*/\n    sub_1400019B0(v9, &v84); /*0x1429655a5*/\n    sub_1400010E0(&v84); /*0x1429655ad*/\n    sub_140002DE0(&v86, &v88); /*0x1429655b9*/\n    sub_1400010E0(&v88); /*0x1429655c2*/\n  }\n  LOBYTE(v7) = 7; /*0x1429655d4*/\n  sub_140001000(&v88, v7); /*0x1429655d6*/\n  v10 = sub_140002820(&v88, \"fingerprint\"); /*0x1429655e7*/\n  sub_1400019B0(v10, &v86); /*0x1429655f4*/\n  sub_142967BE0(a1, &v88); /*0x142965602*/\n  sub_1400010E0(&v88); /*0x14296560c*/\n  result = sub_1400010E0(&v86); /*0x142965615*/\n  v12 = v90; /*0x14296561a*/\n  if ( (_QWORD)v90 ) /*0x142965621*/\n  {\n    sub_141E1EE70(v90, i); /*0x142965629*/\n    if ( v91 - v12 >= 0x1000 ) /*0x14296563c*/\n    {\n      if ( (unsigned __int64)(v12 - 8 - *(_QWORD *)(v12 - 8)) >= 0x20 ) /*0x14296564d*/\nLABEL_105:\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142965bee*/\n      v12 = *(_QWORD *)(v12 - 8); /*0x142965657*/\n    }\n    return sub_1500BAE10(v12); /*0x14296565d*/\n  }\n  return result; /*0x142965662*/\n}",
  "refs": [
    {
      "addr": "0x140d17270",
      "name": "sub_140D17270"
    },
    {
      "addr": "0x140d15f50",
      "name": "sub_140D15F50"
    },
    {
      "addr": "0x1500c13b0",
      "name": "sub_1500C13B0"
    },
    {
      "addr": "0x1408de4a0",
      "name": "unknown_libname_8"
    },
    {
      "addr": "0x1408aa060",
      "name": "unknown_libname_5"
    },
    {
      "addr": "0x140b9fb50",
      "name": "sub_140B9FB50"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x1408aa080",
      "name": "sub_1408AA080"
    },
    {
      "addr": "0x141e1ee70",
      "name": "sub_141E1EE70"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1408aa4f0",
      "name": "sub_1408AA4F0"
    },
    {
      "addr": "0x14299a0f0",
      "name": "sub_14299A0F0"
    },
    {
      "addr": "0x140001000",
      "name": "sub_140001000"
    },
    {
      "addr": "0x140001560",
      "name": "sub_140001560"
    },
    {
      "addr": "0x140002820",
      "name": "sub_140002820"
    },
    {
      "addr": "0x150888a7d",
      "name": "aAlgorithm",
      "string": "algorithm"
    },
    {
      "addr": "0x1400019b0",
      "name": "sub_1400019B0"
    },
    {
      "addr": "0x1400010e0",
      "name": "sub_1400010E0"
    },
    {
      "addr": "0x1508027ee",
      "name": "aDigest",
      "string": "digest"
    },
    {
      "addr": "0x140002de0",
      "name": "sub_140002DE0"
    },
    {
      "addr": "0x15080837a",
      "name": "aFingerprint",
      "string": "fingerprint"
    },
    {
      "addr": "0x142967be0",
      "name": "sub_142967BE0"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
