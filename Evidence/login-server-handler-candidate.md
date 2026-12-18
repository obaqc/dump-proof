# Login server handler candidate

Windows Client 26.70.i64; AMD64; session ab1c78d6. Full control-flow claims require assembly confirmation.

```json
{
  "pseudocode": {
    "addr": "0x147646520",
    "code": "// Hidden C++ exception states: #wind=19\n__int64 __fastcall sub_147646520(__int64 a1, const void *a2, _QWORD *a3)\n{\n  __int64 v5; // rsi\n  __int64 v6; // r14\n  char v7; // r15\n  _BYTE *v8; // rax\n  __int64 v9; // r12\n  __int64 v10; // rdx\n  char v11; // al\n  _BYTE *v12; // rax\n  __int64 v13; // r12\n  __time64_t v14; // r13\n  __time64_t v15; // r15\n  __time64_t v16; // r12\n  __time64_t v17; // r13\n  void **v18; // rdx\n  _QWORD *v19; // rcx\n  void **v20; // rdx\n  void *v21; // r8\n  _QWORD *v22; // r15\n  __int64 v23; // r8\n  __int64 v24; // r12\n  _QWORD *v25; // r13\n  __int64 v26; // r8\n  __int64 v27; // rcx\n  _QWORD *v28; // rcx\n  __int64 v29; // rax\n  __int64 v30; // rax\n  __int64 result; // rax\n  volatile signed __int32 *v32; // rsi\n  __int64 v33; // rcx\n  __int64 v34; // r15\n  _QWORD *v35; // r9\n  _QWORD *v36; // r12\n  _QWORD *v37; // rcx\n  __int64 v38; // rax\n  __int64 v39; // rax\n  _BYTE *v40; // rax\n  __int64 v41; // rbx\n  __int128 v42; // xmm0\n  __int128 v43; // xmm0\n  __int128 v44; // xmm0\n  __int128 v45; // xmm0\n  __int128 v46; // xmm0\n  __int128 v47; // xmm0\n  __int128 v48; // xmm0\n  __int128 v49; // xmm0\n  __int128 v50; // xmm0\n  __int128 v51; // xmm0\n  __int128 v52; // xmm0\n  __int128 v53; // xmm0\n  __int128 v54; // xmm0\n  __int128 v55; // xmm0\n  __int128 v56; // xmm0\n  __int64 *v57; // rbx\n  __int64 v58; // rcx\n  __int64 v59; // rcx\n  volatile signed __int32 *v60; // rsi\n  _BYTE v61[384]; // [rsp+90h] [rbp-48h] BYREF\n  char v62; // [rsp+210h] [rbp+138h]\n  _BYTE v63[128]; // [rsp+218h] [rbp+140h] BYREF\n  _QWORD v64[3]; // [rsp+298h] [rbp+1C0h] BYREF\n  unsigned __int64 v65; // [rsp+2B0h] [rbp+1D8h]\n  _QWORD v66[3]; // [rsp+2B8h] [rbp+1E0h] BYREF\n  unsigned __int64 v67; // [rsp+2D0h] [rbp+1F8h]\n  char v68; // [rsp+390h] [rbp+2B8h]\n  __int64 (__fastcall **v69)(); // [rsp+398h] [rbp+2C0h]\n  __int64 *v70; // [rsp+3A0h] [rbp+2C8h]\n  void *v71[23]; // [rsp+3D8h] [rbp+300h] BYREF\n  __int64 v72; // [rsp+490h] [rbp+3B8h]\n  _OWORD v73[8]; // [rsp+4C8h] [rbp+3F0h] BYREF\n  char v74; // [rsp+548h] [rbp+470h]\n  _QWORD Src[23]; // [rsp+558h] [rbp+480h] BYREF\n  __int128 v76; // [rsp+610h] [rbp+538h]\n  __int128 v77; // [rsp+620h] [rbp+548h] BYREF\n  __int128 v78; // [rsp+630h] [rbp+558h]\n  __int128 v79; // [rsp+640h] [rbp+568h]\n  __int128 v80; // [rsp+650h] [rbp+578h]\n  __int128 v81; // [rsp+660h] [rbp+588h]\n  __int128 v82; // [rsp+670h] [rbp+598h]\n  __int128 v83; // [rsp+680h] [rbp+5A8h]\n  __int128 v84; // [rsp+690h] [rbp+5B8h]\n  __int128 v85; // [rsp+6A0h] [rbp+5C8h]\n  __int128 v86; // [rsp+6B0h] [rbp+5D8h]\n  __int128 v87; // [rsp+6C0h] [rbp+5E8h]\n  __int128 v88; // [rsp+6D0h] [rbp+5F8h]\n  __int128 v89; // [rsp+6E0h] [rbp+608h]\n  __int128 v90; // [rsp+6F0h] [rbp+618h]\n  __int128 v91; // [rsp+700h] [rbp+628h]\n  __int128 v92; // [rsp+710h] [rbp+638h]\n  __int128 v93; // [rsp+720h] [rbp+648h]\n  __int128 v94; // [rsp+730h] [rbp+658h]\n  __int128 v95; // [rsp+740h] [rbp+668h]\n  __int128 v96; // [rsp+750h] [rbp+678h]\n  __int64 v97; // [rsp+760h] [rbp+688h]\n  __int128 v98; // [rsp+768h] [rbp+690h]\n  __int128 v99; // [rsp+778h] [rbp+6A0h]\n  __int128 v100; // [rsp+788h] [rbp+6B0h]\n  __int16 v101; // [rsp+798h] [rbp+6C0h]\n  __int128 v102; // [rsp+7A0h] [rbp+6C8h] BYREF\n  __int128 v103; // [rsp+7B0h] [rbp+6D8h]\n  __int128 v104; // [rsp+7C0h] [rbp+6E8h]\n  __int128 v105; // [rsp+7D0h] [rbp+6F8h]\n  __int128 v106; // [rsp+7E0h] [rbp+708h]\n  __int128 v107; // [rsp+7F0h] [rbp+718h]\n  __int128 v108; // [rsp+800h] [rbp+728h]\n  __int128 v109; // [rsp+810h] [rbp+738h]\n  char v110; // [rsp+820h] [rbp+748h]\n  __int128 v111; // [rsp+828h] [rbp+750h] BYREF\n  void *v112; // [rsp+838h] [rbp+760h]\n  unsigned __int64 v113; // [rsp+840h] [rbp+768h]\n  _QWORD Buf1[4]; // [rsp+848h] [rbp+770h] BYREF\n  _BYTE v115[64]; // [rsp+868h] [rbp+790h] BYREF\n  char v116; // [rsp+8A8h] [rbp+7D0h]\n  __int128 v117; // [rsp+8B8h] [rbp+7E0h] BYREF\n  _QWORD v118[3]; // [rsp+8C8h] [rbp+7F0h] BYREF\n  unsigned __int64 v119; // [rsp+8E0h] [rbp+808h]\n  __int128 v120; // [rsp+8E8h] [rbp+810h] BYREF\n  __int128 v121; // [rsp+8F8h] [rbp+820h]\n  __int128 v122; // [rsp+908h] [rbp+830h]\n  __int128 v123; // [rsp+918h] [rbp+840h]\n  __int128 v124; // [rsp+928h] [rbp+850h]\n  __int128 v125; // [rsp+938h] [rbp+860h]\n  __int128 v126; // [rsp+948h] [rbp+870h]\n  __int128 v127; // [rsp+958h] [rbp+880h]\n  char v128; // [rsp+968h] [rbp+890h]\n  void *v129; // [rsp+970h] [rbp+898h]\n  _QWORD *v130; // [rsp+978h] [rbp+8A0h]\n  __int64 v131; // [rsp+980h] [rbp+8A8h]\n\n  v131 = -2; /*0x147646542*/\n  v5 = a1 - 16; /*0x147646553*/\n  v130 = a3; /*0x147646557*/\n  (*(void (__fastcall **)(__int64, _BYTE *, const void *, _QWORD))(*(_QWORD *)(a1 - 16) + 24LL))(a1 - 16, v61, a2, *a3); /*0x147646573*/\n  if ( v62 != 1 ) /*0x147646581*/\n    goto LABEL_84; /*0x147646581*/\n  sub_142B85460(v63, v61); /*0x147646592*/\n  v6 = *(_QWORD *)(*v130 + 56LL); /*0x1476465a2*/\n  v74 = 0; /*0x1476465a6*/\n  if ( *(_BYTE *)(*(__int64 (__fastcall **)(_QWORD))(***(_QWORD ***)(a1 + 1336) + 64LL))(**(_QWORD **)(a1 + 1336)) != 1 ) /*0x1476465c8*/\n    goto LABEL_76; /*0x1476465c8*/\n  sub_140E17D70(v6, v118); /*0x1476465d8*/\n  if ( !v118[2] ) /*0x1476465e6*/\n  {\n    v12 = *(_BYTE **)(a1 + 1312); /*0x1476466c1*/\n    if ( !v12 ) /*0x1476466cb*/\n    {\n      *(_DWORD *)qword_1539C05D0 = -559038242; /*0x1476466d4*/\n      v12 = *(_BYTE **)(a1 + 1312); /*0x1476466da*/\n    }\n    if ( !*v12 ) /*0x1476466e1*/\n      *(_DWORD *)qword_1539C05D8 = -559038242; /*0x1476466ed*/\n    v13 = *(_QWORD *)((*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 1328) + 8LL))(*(_QWORD *)(a1 + 1328)) + 24); /*0x147646708*/\n    if ( *(_BYTE *)(v13 + 456) != 1 ) /*0x147646715*/\n      goto LABEL_71; /*0x147646715*/\n    v14 = 0; /*0x14764671b*/\n    v15 = time64(nullptr); /*0x147646726*/\n    if ( (unsigned __int8)sub_141037C60(v13 + 392, Src, 0, 0) ) /*0x147646740*/\n      v14 = Src[0]; /*0x147646749*/\n    if ( v14 < v15 ) /*0x147646753*/\n      goto LABEL_71; /*0x147646753*/\n  }\n  v7 = v68; /*0x1476465ec*/\n  sub_147647C10(v5, v71, v118); /*0x147646607*/\n  if ( !LOBYTE(v71[16]) ) /*0x147646614*/\n  {\n    v128 = 0; /*0x14764675e*/\n    goto LABEL_59; /*0x147646765*/\n  }\n  v8 = *(_BYTE **)(a1 + 1312); /*0x14764661a*/\n  if ( !v8 ) /*0x147646624*/\n  {\n    *(_DWORD *)qword_1539C05D0 = -559038242; /*0x14764662d*/\n    v8 = *(_BYTE **)(a1 + 1312); /*0x147646633*/\n  }\n  if ( !*v8 ) /*0x14764663a*/\n    *(_DWORD *)qword_1539C05D8 = -559038242; /*0x147646646*/\n  v9 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 1328) + 8LL))(*(_QWORD *)(a1 + 1328)); /*0x147646661*/\n  sub_141D97F30(Src, *(_QWORD *)(v9 + 24) + 96LL); /*0x147646673*/\n  v10 = *(_QWORD *)(v9 + 24); /*0x147646680*/\n  BYTE8(v79) = 0; /*0x147646685*/\n  if ( *(_BYTE *)(v10 + 456) == 1 ) /*0x147646693*/\n  {\n    sub_140AC0EE0(&Src[14]); /*0x1476466a0*/\n    BYTE8(v79) = 1; /*0x1476466a6*/\n    v11 = 1; /*0x1476466ad*/\n    if ( LOBYTE(Src[9]) ) /*0x1476466b6*/\n      goto LABEL_25; /*0x1476466b6*/\n  }\n  else\n  {\n    v11 = 0; /*0x14764676a*/\n    if ( LOBYTE(Src[9]) ) /*0x147646773*/\n      goto LABEL_25; /*0x147646773*/\n  }\n  if ( time64(nullptr) >= Src[8] ) /*0x147646784*/\n  {\n    v128 = 0; /*0x14764680c*/\n    goto LABEL_55; /*0x14764681a*/\n  }\n  v11 = BYTE8(v79); /*0x14764678a*/\nLABEL_25:\n  v116 = 0; /*0x147646791*/\n  if ( v11 ) /*0x14764679a*/\n  {\n    v129 = &v111; /*0x1476467a7*/\n    sub_140AC0EE0(&v111); /*0x1476467b5*/\n    v116 = 1; /*0x1476467bb*/\n    v16 = 0; /*0x1476467c2*/\n    v17 = time64(nullptr); /*0x1476467cd*/\n    if ( (unsigned __int8)sub_141037C60(v115, &v120, 0, 0) ) /*0x1476467e4*/\n      v16 = v120; /*0x1476467ed*/\n    if ( v16 < v17 ) /*0x1476467f7*/\n    {\n      v128 = 0; /*0x1476467f9*/\n      goto LABEL_53; /*0x147646807*/\n    }\n    if ( v71[7] < (void *)0x10 ) /*0x14764682e*/\n      v18 = &v71[4]; /*0x147646839*/\n    else\n      v18 = (void **)v71[4]; /*0x147646830*/\n    if ( Buf1[3] < 0x10u ) /*0x147646856*/\n      v19 = Buf1; /*0x147646861*/\n    else\n      v19 = (_QWORD *)Buf1[0]; /*0x147646858*/\n    if ( (void *)Buf1[2] == v71[6] ) /*0x14764686b*/\n    {\n      if ( v71[6] ) /*0x147646874*/\n      {\n        if ( (memcmp(v19, v18, (size_t)v71[6]) == 0) == v7 ) /*0x147646887*/\n        {\nLABEL_40:\n          v20 = v71; /*0x14764688d*/\n          if ( v71[3] >= (void *)0x10 ) /*0x14764689f*/\n            v20 = (void **)v71[0]; /*0x1476468a1*/\n          v21 = v71[2]; /*0x1476468a8*/\n          if ( v113 >= 0x10 ) /*0x1476468be*/\n            v129 = (void *)v111; /*0x1476468c7*/\n          if ( (v112 != v71[2] || v71[2] && memcmp(v129, v20, (size_t)v71[2])) /*0x1476468ff*/\n            && !(*(unsigned __int8 (__fastcall **)(_QWORD, void **, void *))(**(_QWORD **)(a1 + 912) + 8LL))(\n                  *(_QWORD *)(a1 + 912),\n                  v20,\n                  v21) )\n          {\n            v128 = 0; /*0x147647552*/\n            if ( v116 != 1 ) /*0x147647560*/\n              goto LABEL_55; /*0x147647560*/\n            goto LABEL_54; /*0x147647560*/\n          }\n          v128 = 0; /*0x147646905*/\n          if ( v116 == 1 ) /*0x147646913*/\n          {\n            sub_140AC0EE0(&v120); /*0x147646923*/\n            v128 = 1; /*0x147646929*/\n            if ( v116 != 1 ) /*0x147646937*/\n              goto LABEL_55; /*0x147646937*/\n            goto LABEL_54; /*0x147646937*/\n          }\n          goto LABEL_53; /*0x147646913*/\n        }\n      }\n      else if ( v7 ) /*0x147647547*/\n      {\n        goto LABEL_40; /*0x147647547*/\n      }\n    }\n    else if ( !v7 ) /*0x14764693e*/\n    {\n      goto LABEL_40; /*0x14764693e*/\n    }\n  }\n  v128 = 0; /*0x147646944*/\nLABEL_53:\n  if ( v116 == 1 ) /*0x147646959*/\nLABEL_54:\n    sub_140923AA0(&v111); /*0x14764695b*/\nLABEL_55:\n  if ( BYTE8(v79) == 1 ) /*0x14764696e*/\n    sub_140923AA0(&Src[14]); /*0x147646973*/\n  sub_141877C00(Src); /*0x14764697f*/\n  if ( LOBYTE(v71[16]) == 1 ) /*0x14764698b*/\n    sub_140923AA0(v71); /*0x147646994*/\nLABEL_59:\n  if ( v128 == 1 ) /*0x1476469a7*/\n  {\n    if ( !v74 ) /*0x1476469ab*/\n    {\n      v73[1] = v121; /*0x147646bbe*/\n      v73[0] = v120; /*0x147646bc5*/\n      *(_QWORD *)&v121 = 0; /*0x147646bcc*/\n      *((_QWORD *)&v121 + 1) = 15; /*0x147646bd7*/\n      LOBYTE(v120) = 0; /*0x147646be2*/\n      v73[2] = v122; /*0x147646be9*/\n      v73[3] = v123; /*0x147646bf0*/\n      *(_QWORD *)&v123 = 0; /*0x147646bf7*/\n      *((_QWORD *)&v123 + 1) = 15; /*0x147646c02*/\n      LOBYTE(v122) = 0; /*0x147646c0d*/\n      v73[4] = v124; /*0x147646c1b*/\n      v73[5] = v125; /*0x147646c29*/\n      *(_QWORD *)&v125 = 0; /*0x147646c30*/\n      *((_QWORD *)&v125 + 1) = 15; /*0x147646c3b*/\n      LOBYTE(v124) = 0; /*0x147646c46*/\n      v73[7] = v127; /*0x147646c5b*/\n      v73[6] = v126; /*0x147646c62*/\n      *(_QWORD *)&v127 = 0; /*0x147646c69*/\n      *((_QWORD *)&v127 + 1) = 15; /*0x147646c74*/\n      LOBYTE(v126) = 0; /*0x147646c7f*/\n      v74 = 1; /*0x147646c86*/\n      goto LABEL_91; /*0x147646c9a*/\n    }\n    sub_1412418B0(v73, &v120); /*0x1476469bf*/\n    if ( v128 == 1 ) /*0x1476469cb*/\n    {\nLABEL_91:\n      sub_140923AA0(&v120); /*0x147646cbc*/\n      if ( (v74 & 1) == 0 ) /*0x147646ccf*/\n        goto LABEL_92; /*0x147646ccf*/\n      goto LABEL_65; /*0x147646ccf*/\n    }\n  }\n  else if ( v74 ) /*0x1476469d4*/\n  {\n    sub_140923AA0(v73); /*0x147646ca3*/\n    v74 = 0; /*0x147646ca8*/\n    if ( v128 == 1 ) /*0x147646cb6*/\n      goto LABEL_91; /*0x147646cb6*/\n  }\n  if ( (v74 & 1) == 0 ) /*0x1476469ee*/\n  {\nLABEL_92:\n    Src[1] = 0x100000002LL; /*0x147646cd5*/\n    LOWORD(Src[2]) = 0; /*0x147646ce6*/\n    memset(&Src[3], 0, 20); /*0x147646cf2*/\n    Src[0] = &off_150448410; /*0x147646d0a*/\n    Src[6] = 0x100000004LL; /*0x147646d1b*/\n    (*(void (__fastcall **)(_QWORD, const void *, _QWORD *, _QWORD))(**(_QWORD **)(a1 + 224) + 40LL))( /*0x147646d3d*/\n      *(_QWORD *)(a1 + 224),\n      a2,\n      Src,\n      0);\n    LOBYTE(v71[4]) = 0; /*0x147646d44*/\n    v111 = 0; /*0x147646d4b*/\n    v112 = nullptr; /*0x147646d52*/\n    v113 = 15; /*0x147646d5d*/\n    sub_1476353E0(v5, (int)a2, 0, 47, &v111, (__int64)v71); /*0x147646d88*/\n    goto LABEL_93; /*0x147646d88*/\n  }\nLABEL_65:\n  if ( !(*(unsigned __int8 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 912) + 8LL))(*(_QWORD *)(a1 + 912)) ) /*0x147646a0b*/\n  {\nLABEL_71:\n    if ( v119 < 0x10 ) /*0x147646a82*/\n    {\nLABEL_76:\n      v117 = 0; /*0x147646abc*/\n      v28 = v130; /*0x147646ac6*/\n      v29 = v130[1]; /*0x147646acd*/\n      if ( v29 ) /*0x147646ad4*/\n      {\n        _InterlockedIncrement((volatile signed __int32 *)(v29 + 8)); /*0x147646ad6*/\n        v30 = v28[1]; /*0x147646ada*/\n      }\n      else\n      {\n        v30 = 0; /*0x147646ae0*/\n      }\n      *(_QWORD *)&v117 = *v28; /*0x147646ae5*/\n      *((_QWORD *)&v117 + 1) = v30; /*0x147646aec*/\n      sub_147647FB0(v5, a2, (__int64)&v117, (__int64)v63, (__int64)v73); /*0x147646b13*/\n      goto LABEL_80; /*0x147646b13*/\n    }\n    v27 = v118[0]; /*0x147646a84*/\n    if ( v119 + 1 < 0x1000 ) /*0x147646a96*/\n    {\nLABEL_75:\n      sub_1500BAE10(v27); /*0x147646ab7*/\n      goto LABEL_76; /*0x147646ab7*/\n    }\n    if ( (unsigned __int64)(v118[0] - 8LL - *(_QWORD *)(v118[0] - 8LL)) < 0x20 ) /*0x147646aa7*/\n    {\n      v27 = *(_QWORD *)(v118[0] - 8LL); /*0x147646ab4*/\n      goto LABEL_75; /*0x147646ab4*/\n    }\nLABEL_147:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14764758b*/\n  }\n  v22 = Src; /*0x147646a0d*/\n  sub_147647C10(v5, Src, v118); /*0x147646a21*/\n  if ( LOBYTE(Src[16]) == 1 ) /*0x147646a2e*/\n  {\n    v24 = Src[2]; /*0x147646a34*/\n    if ( Src[3] >= 0x10u ) /*0x147646a43*/\n      v22 = (_QWORD *)Src[0]; /*0x147646a45*/\n    v25 = v64; /*0x147646a4c*/\n    if ( Src[2] <= v65 ) /*0x147646a5d*/\n    {\n      if ( v65 >= 0x10 ) /*0x147646de0*/\n        v25 = (_QWORD *)v64[0]; /*0x147646de2*/\n      v64[2] = Src[2]; /*0x147646de9*/\n      memmove(v25, v22, Src[2]); /*0x147646df9*/\n      *((_BYTE *)v25 + v24) = 0; /*0x147646dfe*/\n    }\n    else\n    {\n      sub_1408D3000(v64, Src[2], v23, v22); /*0x147646a6c*/\n    }\n    if ( !LOBYTE(Src[16]) ) /*0x147646e0b*/\n      sub_1409788D0(); /*0x1476475a5*/\n    v34 = Src[6]; /*0x147646e11*/\n    if ( Src[7] < 0x10u ) /*0x147646e20*/\n      v35 = &Src[4]; /*0x147646e2b*/\n    else\n      v35 = (_QWORD *)Src[4]; /*0x147646e22*/\n    v36 = v66; /*0x147646e32*/\n    if ( Src[6] <= v67 ) /*0x147646e43*/\n    {\n      if ( v67 >= 0x10 ) /*0x147646e57*/\n        v36 = (_QWORD *)v66[0]; /*0x147646e59*/\n      v66[2] = Src[6]; /*0x147646e60*/\n      memmove(v36, v35, Src[6]); /*0x147646e70*/\n      *((_BYTE *)v36 + v34) = 0; /*0x147646e75*/\n    }\n    else\n    {\n      sub_1408D3000(v66, Src[6], v26, v35); /*0x147646e4b*/\n    }\n  }\n  if ( LOBYTE(Src[16]) == 1 ) /*0x147646e81*/\n    sub_140923AA0(Src); /*0x147646e8a*/\n  memcpy(v71, a2, 0xB0u); /*0x147646e9f*/\n  Src[0] = v5; /*0x147646ea4*/\n  memcpy(&Src[1], a2, 0xB0u); /*0x147646ebb*/\n  v76 = 0; /*0x147646ec3*/\n  v37 = v130; /*0x147646eca*/\n  v38 = v130[1]; /*0x147646ed1*/\n  if ( v38 ) /*0x147646ed8*/\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v38 + 8)); /*0x147646eda*/\n    v39 = v37[1]; /*0x147646ede*/\n  }\n  else\n  {\n    v39 = 0; /*0x147646ee4*/\n  }\n  *(_QWORD *)&v76 = *v37; /*0x147646ee9*/\n  *((_QWORD *)&v76 + 1) = v39; /*0x147646ef0*/\n  sub_142B85460(&v77, v63); /*0x147646f08*/\n  v110 = 0; /*0x147646f15*/\n  if ( v74 == 1 ) /*0x147646f23*/\n  {\n    sub_140AC0EE0(&v102); /*0x147646f2f*/\n    v110 = 1; /*0x147646f35*/\n  }\n  sub_140E17F10(v6, &v111); /*0x147646f46*/\n  sub_140E180B0(v6, &v120); /*0x147646f56*/\n  v40 = *(_BYTE **)(a1 + 1312); /*0x147646f5c*/\n  if ( !v40 ) /*0x147646f66*/\n  {\n    *(_DWORD *)qword_1539C05D0 = -559038242; /*0x147646f6f*/\n    v40 = *(_BYTE **)(a1 + 1312); /*0x147646f75*/\n  }\n  if ( !*v40 ) /*0x147646f7c*/\n    *(_DWORD *)qword_1539C05D8 = -559038242; /*0x147646f88*/\n  (*(void (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 1328) + 16LL))(*(_QWORD *)(a1 + 1328)); /*0x147646f9c*/\n  v72 = 0; /*0x147646fa6*/\n  v71[22] = off_1505A66B8; /*0x147646fb8*/\n  v41 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 720); /*0x147646fd9*/\n  if ( !v41 ) /*0x147646fdf*/\n    sub_141320A60(720); /*0x147647570*/\n  memcpy((void *)v41, Src, 0xB8u); /*0x147646ff5*/\n  *(_OWORD *)(v41 + 184) = v76; /*0x147647001*/\n  v76 = 0; /*0x147647020*/\n  v42 = v77; /*0x147647023*/\n  *(_OWORD *)(v41 + 216) = v78; /*0x14764702c*/\n  *(_OWORD *)(v41 + 200) = v42; /*0x147647033*/\n  *(_QWORD *)&v78 = 0; /*0x14764703a*/\n  *((_QWORD *)&v78 + 1) = 15; /*0x147647045*/\n  LOBYTE(v77) = 0; /*0x147647050*/\n  v43 = v79; /*0x147647057*/\n  *(_OWORD *)(v41 + 248) = v80; /*0x147647065*/\n  *(_OWORD *)(v41 + 232) = v43; /*0x14764706c*/\n  *(_QWORD *)&v80 = 0; /*0x147647073*/\n  *((_QWORD *)&v80 + 1) = 15; /*0x14764707e*/\n  LOBYTE(v79) = 0; /*0x147647089*/\n  v44 = v81; /*0x147647090*/\n  *(_OWORD *)(v41 + 280) = v82; /*0x14764709e*/\n  *(_OWORD *)(v41 + 264) = v44; /*0x1476470a5*/\n  *(_QWORD *)&v82 = 0; /*0x1476470ac*/\n  *((_QWORD *)&v82 + 1) = 15; /*0x1476470b7*/\n  LOBYTE(v81) = 0; /*0x1476470c2*/\n  v45 = v83; /*0x1476470c9*/\n  *(_OWORD *)(v41 + 312) = v84; /*0x1476470d7*/\n  *(_OWORD *)(v41 + 296) = v45; /*0x1476470de*/\n  *(_QWORD *)&v84 = 0; /*0x1476470e5*/\n  *((_QWORD *)&v84 + 1) = 15; /*0x1476470f0*/\n  LOBYTE(v83) = 0; /*0x1476470fb*/\n  v46 = v85; /*0x147647102*/\n  *(_OWORD *)(v41 + 344) = v86; /*0x147647110*/\n  *(_OWORD *)(v41 + 328) = v46; /*0x147647117*/\n  *(_QWORD *)&v86 = 0; /*0x14764711e*/\n  *((_QWORD *)&v86 + 1) = 15; /*0x147647129*/\n  LOBYTE(v85) = 0; /*0x147647134*/\n  v47 = v87; /*0x14764713b*/\n  *(_OWORD *)(v41 + 376) = v88; /*0x147647149*/\n  *(_OWORD *)(v41 + 360) = v47; /*0x147647150*/\n  *(_QWORD *)&v88 = 0; /*0x147647157*/\n  *((_QWORD *)&v88 + 1) = 15; /*0x147647162*/\n  LOBYTE(v87) = 0; /*0x14764716d*/\n  v48 = v89; /*0x147647174*/\n  *(_OWORD *)(v41 + 408) = v90; /*0x147647182*/\n  *(_OWORD *)(v41 + 392) = v48; /*0x147647189*/\n  *(_QWORD *)&v90 = 0; /*0x147647190*/\n  *((_QWORD *)&v90 + 1) = 15; /*0x14764719b*/\n  LOBYTE(v89) = 0; /*0x1476471a6*/\n  v49 = v91; /*0x1476471ad*/\n  *(_OWORD *)(v41 + 440) = v92; /*0x1476471bb*/\n  *(_OWORD *)(v41 + 424) = v49; /*0x1476471c2*/\n  *(_QWORD *)&v92 = 0; /*0x1476471c9*/\n  *((_QWORD *)&v92 + 1) = 15; /*0x1476471d4*/\n  LOBYTE(v91) = 0; /*0x1476471df*/\n  v50 = v93; /*0x1476471e6*/\n  *(_OWORD *)(v41 + 472) = v94; /*0x1476471f4*/\n  *(_OWORD *)(v41 + 456) = v50; /*0x1476471fb*/\n  *(_QWORD *)&v94 = 0; /*0x147647202*/\n  *((_QWORD *)&v94 + 1) = 15; /*0x14764720d*/\n  LOBYTE(v93) = 0; /*0x147647218*/\n  v51 = v95; /*0x14764721f*/\n  *(_OWORD *)(v41 + 504) = v96; /*0x14764722d*/\n  *(_OWORD *)(v41 + 488) = v51; /*0x147647234*/\n  *(_QWORD *)&v96 = 0; /*0x14764723b*/\n  *((_QWORD *)&v96 + 1) = 15; /*0x147647246*/\n  LOBYTE(v95) = 0; /*0x147647251*/\n  *(_QWORD *)(v41 + 520) = v97; /*0x14764725f*/\n  v52 = v98; /*0x147647266*/\n  *(_OWORD *)(v41 + 544) = v99; /*0x147647274*/\n  *(_OWORD *)(v41 + 528) = v52; /*0x14764727b*/\n  *(_QWORD *)&v99 = 0; /*0x147647282*/\n  *((_QWORD *)&v99 + 1) = 15; /*0x14764728d*/\n  LOBYTE(v98) = 0; /*0x147647298*/\n  *(_WORD *)(v41 + 576) = v101; /*0x1476472a6*/\n  *(_OWORD *)(v41 + 560) = v100; /*0x1476472b4*/\n  *(_BYTE *)(v41 + 712) = 0; /*0x1476472bb*/\n  if ( v110 == 1 ) /*0x1476472c9*/\n  {\n    v53 = v102; /*0x1476472cf*/\n    *(_OWORD *)(v41 + 600) = v103; /*0x1476472da*/\n    *(_OWORD *)(v41 + 584) = v53; /*0x1476472e1*/\n    *(_QWORD *)&v103 = 0; /*0x1476472e8*/\n    *((_QWORD *)&v103 + 1) = 15; /*0x1476472f3*/\n    LOBYTE(v102) = 0; /*0x1476472fe*/\n    v54 = v104; /*0x147647305*/\n    *(_OWORD *)(v41 + 632) = v105; /*0x147647313*/\n    *(_OWORD *)(v41 + 616) = v54; /*0x14764731a*/\n    *(_QWORD *)&v105 = 0; /*0x147647321*/\n    *((_QWORD *)&v105 + 1) = 15; /*0x14764732c*/\n    LOBYTE(v104) = 0; /*0x147647337*/\n    v55 = v106; /*0x14764733e*/\n    *(_OWORD *)(v41 + 664) = v107; /*0x14764734c*/\n    *(_OWORD *)(v41 + 648) = v55; /*0x147647353*/\n    *(_QWORD *)&v107 = 0; /*0x14764735a*/\n    *((_QWORD *)&v107 + 1) = 15; /*0x147647365*/\n    LOBYTE(v106) = 0; /*0x147647370*/\n    v56 = v108; /*0x147647377*/\n    *(_OWORD *)(v41 + 696) = v109; /*0x147647385*/\n    *(_OWORD *)(v41 + 680) = v56; /*0x14764738c*/\n    *(_QWORD *)&v109 = 0; /*0x147647393*/\n    *((_QWORD *)&v109 + 1) = 15; /*0x14764739e*/\n    LOBYTE(v108) = 0; /*0x1476473a9*/\n    *(_BYTE *)(v41 + 712) = 1; /*0x1476473b0*/\n  }\n  v72 = v41; /*0x1476473b7*/\n  v70 = nullptr; /*0x1476473be*/\n  v69 = off_1505A66A0; /*0x1476473d0*/\n  v57 = (__int64 *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x1476473f1*/\n                     off_1538E3BF8[0],\n                     184);\n  if ( !v57 ) /*0x1476473f7*/\n    sub_141320A60(184); /*0x147647580*/\n  *v57 = v5; /*0x147647400*/\n  memcpy(v57 + 1, v71, 0xB0u); /*0x147647417*/\n  v70 = v57; /*0x14764741c*/\n  _guard_dispatch_icall_fptr(); /*0x147647455*/\n  if ( *((_QWORD *)&v121 + 1) >= 0x10u ) /*0x147647464*/\n  {\n    v58 = v120; /*0x147647466*/\n    if ( (unsigned __int64)(*((_QWORD *)&v121 + 1) + 1LL) >= 0x1000 ) /*0x147647478*/\n    {\n      if ( (unsigned __int64)(v120 - 8 - *(_QWORD *)(v120 - 8)) >= 0x20 ) /*0x147647489*/\n        goto LABEL_147; /*0x147647489*/\n      v58 = *(_QWORD *)(v120 - 8); /*0x147647496*/\n    }\n    sub_1500BAE10(v58); /*0x147647499*/\n  }\n  if ( v113 >= 0x10 ) /*0x1476474a9*/\n  {\n    v59 = v111; /*0x1476474ab*/\n    if ( v113 + 1 >= 0x1000 ) /*0x1476474bd*/\n    {\n      if ( (unsigned __int64)(v111 - 8 - *(_QWORD *)(v111 - 8)) >= 0x20 ) /*0x1476474ce*/\n        goto LABEL_147; /*0x1476474ce*/\n      v59 = *(_QWORD *)(v111 - 8); /*0x1476474db*/\n    }\n    sub_1500BAE10(v59); /*0x1476474de*/\n  }\n  if ( v110 == 1 ) /*0x1476474ea*/\n    sub_140923AA0(&v102); /*0x1476474ef*/\n  sub_141360D00(&v77); /*0x1476474f7*/\n  v60 = *((volatile signed __int32 **)&v76 + 1); /*0x1476474fc*/\n  if ( *((_QWORD *)&v76 + 1) ) /*0x147647506*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v76 + 1) + 8LL)) ) /*0x14764750c*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v60)(v60); /*0x14764751f*/\n      if ( !_InterlockedDecrement(v60 + 3) ) /*0x147647525*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v60 + 8LL))(v60); /*0x147647539*/\n    }\n  }\nLABEL_93:\n  if ( v119 >= 0x10 ) /*0x147646d99*/\n  {\n    v33 = v118[0]; /*0x147646d9f*/\n    if ( v119 + 1 >= 0x1000 ) /*0x147646db1*/\n    {\n      if ( (unsigned __int64)(v118[0] - 8LL - *(_QWORD *)(v118[0] - 8LL)) >= 0x20 ) /*0x147646dc2*/\n        goto LABEL_147; /*0x147646dc2*/\n      v33 = *(_QWORD *)(v118[0] - 8LL); /*0x147646dcf*/\n    }\n    sub_1500BAE10(v33); /*0x147646dd2*/\n  }\nLABEL_80:\n  if ( v74 == 1 ) /*0x147646b20*/\n    sub_140923AA0(v73); /*0x147646b29*/\n  sub_141360D00(v63); /*0x147646b35*/\n  if ( v62 == 1 ) /*0x147646b41*/\n    sub_141360D00(v61); /*0x147646b47*/\nLABEL_84:\n  result = (__int64)v130; /*0x147646b4c*/\n  v32 = (volatile signed __int32 *)v130[1]; /*0x147646b53*/\n  if ( v32 && !_InterlockedDecrement(v32 + 2) ) /*0x147646b5c*/\n  {\n    result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v32)(v32); /*0x147646b6b*/\n    if ( !_InterlockedDecrement(v32 + 3) ) /*0x147646b71*/\n      return (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v32 + 8LL))(v32); /*0x147646b81*/\n  }\n  return result; /*0x147646b87*/\n}",
    "refs": [
      {
        "addr": "0x142b85460",
        "name": "sub_142B85460"
      },
      {
        "addr": "0x140e17d70",
        "name": "sub_140E17D70"
      },
      {
        "addr": "0x1539c05d0",
        "name": "qword_1539C05D0"
      },
      {
        "addr": "0x1539c05d8",
        "name": "qword_1539C05D8"
      },
      {
        "addr": "0x150cce998",
        "name": "_time64"
      },
      {
        "addr": "0x141037c60",
        "name": "sub_141037C60"
      },
      {
        "addr": "0x147647c10",
        "name": "sub_147647C10"
      },
      {
        "addr": "0x141d97f30",
        "name": "sub_141D97F30"
      },
      {
        "addr": "0x140ac0ee0",
        "name": "sub_140AC0EE0"
      },
      {
        "addr": "0x1500cbf20",
        "name": "memcmp"
      },
      {
        "addr": "0x140923aa0",
        "name": "sub_140923AA0"
      },
      {
        "addr": "0x141877c00",
        "name": "sub_141877C00"
      },
      {
        "addr": "0x1412418b0",
        "name": "sub_1412418B0"
      },
      {
        "addr": "0x150448410",
        "name": "off_150448410"
      },
      {
        "addr": "0x1476353e0",
        "name": "sub_1476353E0"
      },
      {
        "addr": "0x147647fb0",
        "name": "sub_147647FB0"
      },
      {
        "addr": "0x1500bae10",
        "name": "sub_1500BAE10"
      },
      {
        "addr": "0x150cce8d0",
        "name": "_invoke_watson"
      },
      {
        "addr": "0x1500cbe70",
        "name": "memmove"
      },
      {
        "addr": "0x1408d3000",
        "name": "sub_1408D3000"
      },
      {
        "addr": "0x1409788d0",
        "name": "sub_1409788D0"
      },
      {
        "addr": "0x1500cbf30",
        "name": "memcpy"
      },
      {
        "addr": "0x140e17f10",
        "name": "sub_140E17F10"
      },
      {
        "addr": "0x140e180b0",
        "name": "sub_140E180B0"
      },
      {
        "addr": "0x1505a66b8",
        "name": "off_1505A66B8"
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
        "addr": "0x1505a66a0",
        "name": "off_1505A66A0"
      },
      {
        "addr": "0x150cc7010",
        "name": "__guard_dispatch_icall_fptr"
      },
      {
        "addr": "0x141360d00",
        "name": "sub_141360D00"
      }
    ]
  },
  "xrefs": {
    "result": [
      {
        "target": "0x147646520",
        "resolved_addr": "0x147646520",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1505a62b8",
            "from": "0x1505a62b8",
            "to": "0x147646520",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c3b250",
            "from": "0x150c3b250",
            "to": "0x147646520",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x151f6c7cc",
            "from": "0x151f6c7cc",
            "to": "0x147646520",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x1541d24d4",
            "from": "0x1541d24d4",
            "to": "0x147646520",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 4,
        "error": null
      }
    ]
  }
}
```
