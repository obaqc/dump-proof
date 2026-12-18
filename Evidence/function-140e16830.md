# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x140E16830",
  "code": "// Hidden C++ exception states: #wind=33\n__int64 __fastcall sub_140E16830(\n        __int64 a1,\n        _QWORD *a2,\n        _QWORD *a3,\n        const char *a4,\n        const char *a5,\n        __int64 a6,\n        _QWORD *a7,\n        const char *a8,\n        unsigned int a9,\n        unsigned int a10,\n        const char *a11,\n        unsigned __int8 a12,\n        unsigned int a13,\n        char a14,\n        __int64 a15,\n        const char *a16,\n        const char *a17,\n        unsigned __int8 a18,\n        __int64 a19,\n        const char *a20,\n        const char *a21,\n        const char *a22,\n        __int64 a23,\n        unsigned __int8 a24,\n        __int64 a25,\n        __int64 a26)\n{\n  __int64 v29; // rax\n  __int64 v30; // rax\n  __int64 v31; // rax\n  __int64 v32; // rdx\n  __int64 v33; // rax\n  __int64 v34; // rax\n  __int64 v35; // rcx\n  __int64 v36; // rax\n  __int64 v37; // rcx\n  __int64 v38; // rax\n  __int64 v39; // rcx\n  __int64 v40; // rax\n  __int64 v41; // rcx\n  __int64 v42; // rax\n  __int64 v43; // rax\n  __int64 v44; // rax\n  __int64 v45; // rax\n  __int64 v46; // rax\n  __int64 v47; // rax\n  const char *v48; // rdx\n  _QWORD *v49; // rbx\n  __int64 v50; // rax\n  _QWORD *v51; // rdx\n  __int64 v52; // rax\n  __int64 v53; // rdx\n  __int64 v54; // rax\n  __int64 v55; // rdx\n  __int64 v56; // rax\n  __int64 v57; // rax\n  __int64 v58; // rax\n  __int64 v59; // rax\n  __int64 v60; // rax\n  __int64 v61; // rax\n  __int64 v62; // rax\n  __int64 v63; // rax\n  __int64 v64; // rdx\n  __int64 v65; // rax\n  __int64 v66; // rax\n  __int64 v67; // rax\n  __int64 v68; // rax\n  __int64 v69; // rax\n  __int64 v70; // r8\n  __int64 v71; // rax\n  _QWORD *v72; // r14\n  volatile signed __int32 *v73; // rdi\n  volatile signed __int32 *v74; // rdi\n  unsigned __int64 v75; // rax\n  __int64 v76; // rcx\n  unsigned __int64 v77; // rax\n  __int64 v78; // rcx\n  _OWORD v80[2]; // [rsp+30h] [rbp-50h] BYREF\n  _BYTE v81[16]; // [rsp+50h] [rbp-30h] BYREF\n  __int128 v82; // [rsp+60h] [rbp-20h]\n  __int128 v83; // [rsp+70h] [rbp-10h]\n  _BYTE v84[16]; // [rsp+80h] [rbp+0h] BYREF\n  __int128 v85; // [rsp+90h] [rbp+10h]\n  __int128 v86; // [rsp+A0h] [rbp+20h]\n  char v87; // [rsp+B0h] [rbp+30h]\n  __int64 v88; // [rsp+C0h] [rbp+40h]\n  __int128 *v89; // [rsp+C8h] [rbp+48h]\n  char *v90; // [rsp+D0h] [rbp+50h]\n  __int64 v91; // [rsp+D8h] [rbp+58h]\n  _BYTE v92[16]; // [rsp+E0h] [rbp+60h] BYREF\n  __int128 v93; // [rsp+F0h] [rbp+70h] BYREF\n  __int64 v94; // [rsp+100h] [rbp+80h]\n  unsigned __int64 v95; // [rsp+108h] [rbp+88h]\n  __int128 v96; // [rsp+118h] [rbp+98h] BYREF\n  __int128 v97; // [rsp+128h] [rbp+A8h]\n  _QWORD v98[2]; // [rsp+138h] [rbp+B8h] BYREF\n  __int128 v99; // [rsp+148h] [rbp+C8h]\n  __int128 v100; // [rsp+158h] [rbp+D8h]\n  _BYTE v101[16]; // [rsp+168h] [rbp+E8h] BYREF\n  __int128 v102; // [rsp+178h] [rbp+F8h]\n  __int128 v103; // [rsp+188h] [rbp+108h]\n  char v104; // [rsp+198h] [rbp+118h]\n  _QWORD *v105; // [rsp+1A0h] [rbp+120h]\n  _BYTE v106[16]; // [rsp+1A8h] [rbp+128h] BYREF\n  __int64 v107; // [rsp+1B8h] [rbp+138h]\n\n  v107 = -2; /*0x140e16845*/\n  v105 = a2; /*0x140e16856*/\n  sub_140E07990(v92, a3); /*0x140e16867*/\n  sub_140001000(v106, 0); /*0x140e16876*/\n  sub_140001560((__int64)&v96, a4); /*0x140e16886*/\n  v29 = sub_140002820(v106, \"SelfSignedId\"); /*0x140e1689a*/\n  sub_1400019B0(v29, &v96); /*0x140e168b4*/\n  sub_1400010E0(&v96); /*0x140e168bc*/\n  sub_140001560((__int64)&v96, a5); /*0x140e168cc*/\n  v30 = sub_140002820(v106, \"ServerAddress\"); /*0x140e168e0*/\n  sub_1400019B0(v30, &v96); /*0x140e168f3*/\n  sub_1400010E0(&v96); /*0x140e168fb*/\n  sub_1400014C0(&v96, a6); /*0x140e1690b*/\n  v31 = sub_140002820(v106, \"ClientRandomId\"); /*0x140e1691f*/\n  sub_1400019B0(v31, &v96); /*0x140e16932*/\n  sub_1400010E0(&v96); /*0x140e1693a*/\n  sub_140E07AC0((__int64)v106, a7); /*0x140e1694a*/\n  if ( a14 ) /*0x140e16957*/\n  {\n    LOBYTE(v32) = 1; /*0x140e16964*/\n    sub_1400015F0(&v96, v32); /*0x140e16966*/\n    v33 = sub_140002820(v106, \"IsEduMode\"); /*0x140e1697a*/\n    sub_1400019B0(v33, &v96); /*0x140e1698d*/\n    sub_1400010E0(&v96); /*0x140e16995*/\n    if ( *(_BYTE *)(a15 + 128) == 1 ) /*0x140e169a8*/\n    {\n      v34 = *(_QWORD *)(a15 + 16); /*0x140e169aa*/\n      v35 = a15; /*0x140e169b3*/\n      if ( *(_QWORD *)(a15 + 24) >= 0x10u ) /*0x140e169b6*/\n        v35 = *(_QWORD *)a15; /*0x140e169b8*/\n      *(_QWORD *)&v96 = v35; /*0x140e169bb*/\n      *((_QWORD *)&v96 + 1) = v34; /*0x140e169c2*/\n      v36 = *(_QWORD *)(a15 + 64); /*0x140e169c9*/\n      if ( *(_QWORD *)(a15 + 72) < 0x10u ) /*0x140e169d2*/\n        v37 = a15 + 48; /*0x140e169f9*/\n      else\n        v37 = *(_QWORD *)(a15 + 48); /*0x140e169d4*/\n      *(_QWORD *)&v97 = v37; /*0x140e169fd*/\n      *((_QWORD *)&v97 + 1) = v36; /*0x140e16a04*/\n      v38 = *(_QWORD *)(a15 + 112); /*0x140e16a0b*/\n      if ( *(_QWORD *)(a15 + 120) < 0x10u ) /*0x140e16a14*/\n        v39 = a15 + 96; /*0x140e16a1c*/\n      else\n        v39 = *(_QWORD *)(a15 + 96); /*0x140e16a16*/\n      v98[0] = v39; /*0x140e16a20*/\n      v98[1] = v38; /*0x140e16a27*/\n      v88 = 3549; /*0x140e16a2e*/\n      v89 = &v96; /*0x140e16a36*/\n      v90 = \"{}.{}.{}\"; /*0x140e16a41*/\n      v91 = 8; /*0x140e16a45*/\n      sub_140005C70(&v93); /*0x140e16a59*/\n    }\n    else\n    {\n      v93 = 0; /*0x140e169dd*/\n      v94 = 0; /*0x140e169e1*/\n      v95 = 15; /*0x140e169ec*/\n    }\n    sub_140001560((__int64)&v96, (const char *)&v93); /*0x140e16a6a*/\n    v40 = sub_140002820(v106, \"EduTokenChain\"); /*0x140e16a7e*/\n    sub_1400019B0(v40, &v96); /*0x140e16a8a*/\n    sub_1400010E0(&v96); /*0x140e16a92*/\n    if ( v95 >= 0x10 ) /*0x140e16aa2*/\n    {\n      v41 = v93; /*0x140e16aa4*/\n      if ( v95 + 1 >= 0x1000 ) /*0x140e16ab3*/\n      {\n        if ( (unsigned __int64)(v93 - 8 - *(_QWORD *)(v93 - 8)) >= 0x20 ) /*0x140e16ac4*/\n          goto LABEL_68; /*0x140e16ac4*/\n        v41 = *(_QWORD *)(v93 - 8); /*0x140e16ad1*/\n      }\n      sub_1500BAE10(v41); /*0x140e16ad4*/\n    }\n    sub_140001560((__int64)&v96, a16); /*0x140e16ae8*/\n    v42 = sub_140002820(v106, \"EduSessionToken\"); /*0x140e16afc*/\n    sub_1400019B0(v42, &v96); /*0x140e16b08*/\n    sub_1400010E0(&v96); /*0x140e16b10*/\n    sub_140001560((__int64)&v96, a17); /*0x140e16b24*/\n    v43 = sub_140002820(v106, \"EduJoinerToHostNonce\"); /*0x140e16b38*/\n    sub_1400019B0(v43, &v96); /*0x140e16b4b*/\n    sub_1400010E0(&v96); /*0x140e16b53*/\n    sub_1400014B0(&v96, a18); /*0x140e16b63*/\n    v44 = sub_140002820(v106, \"ADRole\"); /*0x140e16b77*/\n    sub_1400019B0(v44, &v96); /*0x140e16b83*/\n    sub_1400010E0(&v96); /*0x140e16b8b*/\n  }\n  sub_1400015F0(&v96, a12); /*0x140e16b9f*/\n  v45 = sub_140002820(v106, \"ClientIsEditorCapable\"); /*0x140e16bb3*/\n  sub_1400019B0(v45, &v96); /*0x140e16bcc*/\n  sub_1400010E0(&v96); /*0x140e16bd4*/\n  sub_1400014B0(&v96, a13); /*0x140e16be3*/\n  v46 = sub_140002820(v106, \"ClientEditorConnectionIntent\"); /*0x140e16bf7*/\n  sub_1400019B0(v46, &v96); /*0x140e16c0a*/\n  sub_1400010E0(&v96); /*0x140e16c12*/\n  if ( dword_1539AC750 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) /*0x140e16c36*/\n                                   + 4LL) )\n  {\n    sub_1500BE3C0(&dword_1539AC750); /*0x140e173da*/\n    if ( dword_1539AC750 == -1 ) /*0x140e173e6*/\n    {\n      sub_140F48890(&qword_1539AC518); /*0x140e173f3*/\n      atexit(sub_140F4A0B0); /*0x140e17400*/\n      Init_thread_footer(&dword_1539AC750); /*0x140e1740c*/\n    }\n  }\n  sub_140001560((__int64)&v96, (const char *)&qword_1539AC518); /*0x140e16c4a*/\n  v47 = sub_140002820(v106, \"GameVersion\"); /*0x140e16c5e*/\n  sub_1400019B0(v47, &v96); /*0x140e16c6a*/\n  sub_1400010E0(&v96); /*0x140e16c72*/\n  v48 = String; /*0x140e16c81*/\n  if ( *v105 && *(_BYTE *)*v105 == 1 ) /*0x140e16c90*/\n  {\n    v49 = (_QWORD *)v105[2]; /*0x140e16c99*/\n    v50 = (*(__int64 (__fastcall **)(_QWORD *, const char *))(*v49 + 2752LL))(v49, String); /*0x140e16caa*/\n    v51 = (_QWORD *)(v50 + 8); /*0x140e16cba*/\n    if ( !v50 ) /*0x140e16cc1*/\n      v51 = (_QWORD *)(v49[4] + 808LL); /*0x140e16cc1*/\n    v48 = (const char *)(*v51 + 8LL); /*0x140e16cc8*/\n  }\n  sub_140001560((__int64)&v96, v48); /*0x140e16cd3*/\n  v52 = sub_140002820(v106, \"DeviceModel\"); /*0x140e16ce7*/\n  sub_1400019B0(v52, &v96); /*0x140e16cfa*/\n  sub_1400010E0(&v96); /*0x140e16d02*/\n  v53 = 0xFFFFFFFFLL; /*0x140e16d11*/\n  if ( *v105 && *(_BYTE *)*v105 == 1 ) /*0x140e16d1e*/\n    v53 = (*(unsigned int (__fastcall **)(_QWORD, __int64))(*(_QWORD *)v105[2] + 160LL))(v105[2], 0xFFFFFFFFLL); /*0x140e16d3c*/\n  sub_1400014B0(&v96, v53); /*0x140e16d45*/\n  v54 = sub_140002820(v106, \"DeviceOS\"); /*0x140e16d59*/\n  sub_1400019B0(v54, &v96); /*0x140e16d65*/\n  sub_1400010E0(&v96); /*0x140e16d6d*/\n  v55 = 0; /*0x140e16d7c*/\n  if ( *v105 && *(_BYTE *)*v105 == 1 ) /*0x140e16d86*/\n    v55 = (*(unsigned int (__fastcall **)(_QWORD, _QWORD))(*(_QWORD *)v105[2] + 2184LL))(v105[2], 0); /*0x140e16da4*/\n  sub_1400014B0(&v96, v55); /*0x140e16dad*/\n  v56 = sub_140002820(v106, \"DefaultInputMode\"); /*0x140e16dc1*/\n  sub_1400019B0(v56, &v96); /*0x140e16dd3*/\n  sub_1400010E0(&v96); /*0x140e16ddb*/\n  sub_1400014B0(&v96, a9); /*0x140e16dea*/\n  v57 = sub_140002820(v106, &xmmword_1508E43B5); /*0x140e16dfe*/\n  sub_1400019B0(v57, &v96); /*0x140e16e10*/\n  sub_1400010E0(&v96); /*0x140e16e18*/\n  sub_1400014B0(&v96, a10); /*0x140e16e27*/\n  v58 = sub_140002820(v106, \"GuiScale\"); /*0x140e16e3b*/\n  sub_1400019B0(v58, &v96); /*0x140e16e4e*/\n  sub_1400010E0(&v96); /*0x140e16e56*/\n  sub_140001560((__int64)&v96, a11); /*0x140e16e66*/\n  v59 = sub_140002820(v106, \"LanguageCode\"); /*0x140e16e7a*/\n  sub_1400019B0(v59, &v96); /*0x140e16e8d*/\n  sub_1400010E0(&v96); /*0x140e16e95*/\n  if ( *(_QWORD *)(a19 + 16) ) /*0x140e16e9a*/\n  {\n    sub_140001560((__int64)&v96, (const char *)a19); /*0x140e16eab*/\n    v60 = sub_140002820(v106, \"PlatformUserId\"); /*0x140e16ebf*/\n    sub_1400019B0(v60, &v96); /*0x140e16ed2*/\n    sub_1400010E0(&v96); /*0x140e16eda*/\n  }\n  sub_140001560((__int64)&v96, a20); /*0x140e16eee*/\n  v61 = sub_140002820(v106, \"ThirdPartyName\"); /*0x140e16f02*/\n  sub_1400019B0(v61, &v96); /*0x140e16f15*/\n  sub_1400010E0(&v96); /*0x140e16f1d*/\n  sub_140001560((__int64)&v96, a21); /*0x140e16f2d*/\n  v62 = sub_140002820(v106, &xmmword_15090B57C); /*0x140e16f41*/\n  sub_1400019B0(v62, &v96); /*0x140e16f54*/\n  sub_1400010E0(&v96); /*0x140e16f5c*/\n  sub_140001560((__int64)&v96, a22); /*0x140e16f6c*/\n  v63 = sub_140002820(v106, &xmmword_15090B58D); /*0x140e16f80*/\n  sub_1400019B0(v63, &v96); /*0x140e16f93*/\n  sub_1400010E0(&v96); /*0x140e16f9b*/\n  v64 = 0; /*0x140e16faa*/\n  if ( *v105 && *(_BYTE *)*v105 == 1 ) /*0x140e16fb4*/\n    v64 = (*(unsigned int (__fastcall **)(_QWORD, _QWORD))(*(_QWORD *)v105[2] + 1760LL))(v105[2], 0); /*0x140e16fd2*/\n  sub_1400014B0(&v96, v64); /*0x140e16fdb*/\n  v65 = sub_140002820(v106, \"PlatformType\"); /*0x140e16fef*/\n  sub_1400019B0(v65, &v96); /*0x140e17002*/\n  sub_1400010E0(&v96); /*0x140e1700a*/\n  sub_140001560((__int64)&v96, a8); /*0x140e1701a*/\n  v66 = sub_140002820(v106, \"DeviceId\"); /*0x140e1702e*/\n  sub_1400019B0(v66, &v96); /*0x140e17041*/\n  sub_1400010E0(&v96); /*0x140e17049*/\n  if ( *(_BYTE *)(a23 + 40) == 1 ) /*0x140e17052*/\n  {\n    sub_140001560((__int64)&v96, (const char *)a23); /*0x140e1705e*/\n    v67 = sub_140002820(v106, \"PartyId\"); /*0x140e17072*/\n    sub_1400019B0(v67, &v96); /*0x140e1707e*/\n    sub_1400010E0(&v96); /*0x140e17086*/\n    sub_1400015F0(&v96, *(unsigned __int8 *)(a23 + 32)); /*0x140e17096*/\n    v68 = sub_140002820(v106, \"IsPartyLeader\"); /*0x140e170aa*/\n    sub_1400019B0(v68, &v96); /*0x140e170bd*/\n    sub_1400010E0(&v96); /*0x140e170c5*/\n  }\n  sub_1400015F0(&v96, a24); /*0x140e170d9*/\n  v69 = sub_140002820(v106, &xmmword_1508848F0); /*0x140e170ed*/\n  sub_1400019B0(v69, &v96); /*0x140e17100*/\n  sub_1400010E0(&v96); /*0x140e17108*/\n  LOBYTE(v70) = 1; /*0x140e17118*/\n  sub_1451E5750(a25, v106, v70); /*0x140e1711b*/\n  if ( *(_BYTE *)(a26 + 32) == 1 ) /*0x140e1712c*/\n  {\n    sub_140001560((__int64)&v96, (const char *)a26); /*0x140e17135*/\n    v71 = sub_140002820(v106, \"Nonce\"); /*0x140e17149*/\n    sub_1400019B0(v71, &v96); /*0x140e1715c*/\n    sub_1400010E0(&v96); /*0x140e17164*/\n  }\n  sub_1463182B0(&v96, v106, *a3); /*0x140e1717a*/\n  v87 = 0; /*0x140e17180*/\n  if ( v104 == 1 ) /*0x140e1718b*/\n  {\n    v80[1] = v97; /*0x140e1719f*/\n    v80[0] = v96; /*0x140e171a3*/\n    *(_QWORD *)&v97 = 0; /*0x140e171a7*/\n    *((_QWORD *)&v97 + 1) = 15; /*0x140e171b2*/\n    LOBYTE(v96) = 0; /*0x140e171bd*/\n    sub_140001920(v81, v98); /*0x140e171cf*/\n    v82 = v99; /*0x140e171e2*/\n    v83 = v100; /*0x140e171e6*/\n    *(_QWORD *)&v100 = 0; /*0x140e171ea*/\n    *((_QWORD *)&v100 + 1) = 15; /*0x140e171f5*/\n    LOBYTE(v99) = 0; /*0x140e17200*/\n    sub_140001920(v84, v101); /*0x140e17212*/\n    v85 = v102; /*0x140e17225*/\n    v86 = v103; /*0x140e17229*/\n    *(_QWORD *)&v103 = 0; /*0x140e1722d*/\n    *((_QWORD *)&v103 + 1) = 15; /*0x140e17238*/\n    LOBYTE(v102) = 0; /*0x140e17243*/\n    v87 = 1; /*0x140e1724a*/\n  }\n  sub_140E17AB0(a1, v80, v92); /*0x140e17259*/\n  if ( v104 == 1 ) /*0x140e17266*/\n    sub_140E48E90(&v96); /*0x140e1726f*/\n  sub_1400010E0(v106); /*0x140e1727b*/\n  sub_1400010E0(v92); /*0x140e17284*/\n  v72 = v105; /*0x140e1728c*/\n  v73 = (volatile signed __int32 *)v105[1]; /*0x140e17293*/\n  *(_OWORD *)v105 = 0; /*0x140e17297*/\n  if ( v73 ) /*0x140e172a5*/\n  {\n    if ( !_InterlockedDecrement(v73 + 2) ) /*0x140e172a7*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v73)(v73); /*0x140e172b6*/\n      if ( !_InterlockedDecrement(v73 + 3) ) /*0x140e172bc*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v73 + 8LL))(v73); /*0x140e172cc*/\n    }\n    v74 = (volatile signed __int32 *)v72[1]; /*0x140e172d2*/\n    v72[2] = 0; /*0x140e172d6*/\n    if ( v74 ) /*0x140e172e1*/\n    {\n      if ( !_InterlockedDecrement(v74 + 2) ) /*0x140e172e3*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v74)(v74); /*0x140e172f2*/\n        if ( !_InterlockedDecrement(v74 + 3) ) /*0x140e172f8*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v74 + 8LL))(v74); /*0x140e17308*/\n      }\n    }\n  }\n  else\n  {\n    v72[2] = 0; /*0x140e17310*/\n  }\n  if ( *(_BYTE *)(a15 + 128) == 1 ) /*0x140e1731f*/\n    sub_140E48E90(a15); /*0x140e17324*/\n  v75 = *((_QWORD *)a16 + 3); /*0x140e17330*/\n  if ( v75 >= 0x10 ) /*0x140e17338*/\n  {\n    v76 = *(_QWORD *)a16; /*0x140e1733a*/\n    if ( v75 + 1 >= 0x1000 ) /*0x140e17348*/\n    {\n      if ( (unsigned __int64)(v76 - 8 - *(_QWORD *)(v76 - 8)) >= 0x20 ) /*0x140e17359*/\n        goto LABEL_68; /*0x140e17359*/\n      v76 = *(_QWORD *)(v76 - 8); /*0x140e17366*/\n    }\n    sub_1500BAE10(v76); /*0x140e17369*/\n  }\n  *((_QWORD *)a16 + 2) = 0; /*0x140e1736e*/\n  *((_QWORD *)a16 + 3) = 15; /*0x140e17376*/\n  *a16 = 0; /*0x140e1737e*/\n  v77 = *((_QWORD *)a17 + 3); /*0x140e17388*/\n  if ( v77 >= 0x10 ) /*0x140e17390*/\n  {\n    v78 = *(_QWORD *)a17; /*0x140e17392*/\n    if ( v77 + 1 < 0x1000 ) /*0x140e173a0*/\n    {\nLABEL_64:\n      sub_1500BAE10(v78); /*0x140e173bd*/\n      return a1; /*0x140e173bd*/\n    }\n    if ( (unsigned __int64)(v78 - 8 - *(_QWORD *)(v78 - 8)) < 0x20 ) /*0x140e173b1*/\n    {\n      v78 = *(_QWORD *)(v78 - 8); /*0x140e173ba*/\n      goto LABEL_64; /*0x140e173ba*/\n    }\nLABEL_68:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x140e17416*/\n  }\n  return a1; /*0x140e173c5*/\n}",
  "refs": [
    {
      "addr": "0x140e07990",
      "name": "sub_140E07990"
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
      "addr": "0x15090b8fe",
      "name": "aSelfsignedid",
      "string": "SelfSignedId"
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
      "addr": "0x15082318f",
      "name": "aExternalserver",
      "string": "externalServerAddress"
    },
    {
      "addr": "0x1400014c0",
      "name": "sub_1400014C0"
    },
    {
      "addr": "0x15090a74d",
      "name": "aClientrandomid",
      "string": "ClientRandomId"
    },
    {
      "addr": "0x140e07ac0",
      "name": "sub_140E07AC0"
    },
    {
      "addr": "0x1400015f0",
      "name": "sub_1400015F0"
    },
    {
      "addr": "0x1508e43ab",
      "name": "aIsedumode",
      "string": "IsEduMode"
    },
    {
      "addr": "0x1507dca3d",
      "name": "asc_1507DCA3D",
      "string": "{}.{}.{}.{}"
    },
    {
      "addr": "0x140005c70",
      "name": "sub_140005C70"
    },
    {
      "addr": "0x1508802cf",
      "name": "aEdutokenchain",
      "string": "EduTokenChain"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x150881db0",
      "name": "aEdusessiontoke",
      "string": "EduSessionToken"
    },
    {
      "addr": "0x1508e638d",
      "name": "aEdujoinertohos",
      "string": "EduJoinerToHostNonce"
    },
    {
      "addr": "0x1400014b0",
      "name": "sub_1400014B0"
    },
    {
      "addr": "0x1508d47eb",
      "name": "aAdrole",
      "string": "ADRole"
    },
    {
      "addr": "0x1508d89e2",
      "name": "aClientiseditor",
      "string": "ClientIsEditorCapable"
    },
    {
      "addr": "0x15080b07a",
      "name": "aClienteditorco",
      "string": "ClientEditorConnectionIntent"
    },
    {
      "addr": "0x1500be3c0",
      "name": "sub_1500BE3C0"
    },
    {
      "addr": "0x1539ac750",
      "name": "dword_1539AC750"
    },
    {
      "addr": "0x140f48890",
      "name": "sub_140F48890"
    },
    {
      "addr": "0x1539ac518",
      "name": "qword_1539AC518"
    },
    {
      "addr": "0x1500bae50",
      "name": "atexit"
    },
    {
      "addr": "0x140f4a0b0",
      "name": "sub_140F4A0B0"
    },
    {
      "addr": "0x1500be480",
      "name": "_Init_thread_footer"
    },
    {
      "addr": "0x153910ee8",
      "name": "TlsIndex"
    },
    {
      "addr": "0x15087cae3",
      "name": "aGameversion",
      "string": "GameVersion"
    },
    {
      "addr": "0x1503087c0",
      "name": "String"
    },
    {
      "addr": "0x150892dea",
      "name": "aDevicemodel",
      "string": "DeviceModel"
    },
    {
      "addr": "0x150b18ce4",
      "name": "aDeviceos",
      "string": "DeviceOS"
    },
    {
      "addr": "0x1508e43c6",
      "name": "aDefaultinputmo",
      "string": "DefaultInputMode"
    },
    {
      "addr": "0x1508e43b5",
      "name": "xmmword_1508E43B5"
    },
    {
      "addr": "0x1508da3d1",
      "name": "aGuiscale",
      "string": "GuiScale"
    },
    {
      "addr": "0x1508e4e29",
      "name": "aLanguagecode",
      "string": "LanguageCode"
    },
    {
      "addr": "0x15090a0ea",
      "name": "aPlatformuserid",
      "string": "PlatformUserId"
    },
    {
      "addr": "0x1508cf658",
      "name": "aThirdpartyname",
      "string": "ThirdPartyName"
    },
    {
      "addr": "0x15090b57c",
      "name": "xmmword_15090B57C"
    },
    {
      "addr": "0x15090b58d",
      "name": "xmmword_15090B58D"
    },
    {
      "addr": "0x1508c5761",
      "name": "aPlatformtype",
      "string": "PlatformType"
    },
    {
      "addr": "0x15090b80d",
      "name": "aDeviceid",
      "string": "DeviceId"
    },
    {
      "addr": "0x15090991f",
      "name": "aPartyid",
      "string": "PartyId"
    },
    {
      "addr": "0x150856088",
      "name": "aIspartyleader",
      "string": "IsPartyLeader"
    },
    {
      "addr": "0x1508848f0",
      "name": "xmmword_1508848F0"
    },
    {
      "addr": "0x1451e5750",
      "name": "sub_1451E5750"
    },
    {
      "addr": "0x1508e6411",
      "name": "aNonce_0",
      "string": "Nonce"
    },
    {
      "addr": "0x1463182b0",
      "name": "sub_1463182B0"
    },
    {
      "addr": "0x140001920",
      "name": "sub_140001920"
    },
    {
      "addr": "0x140e17ab0",
      "name": "sub_140E17AB0"
    },
    {
      "addr": "0x140e48e90",
      "name": "sub_140E48E90"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
