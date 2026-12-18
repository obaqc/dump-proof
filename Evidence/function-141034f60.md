# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x141034F60",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_141034F60(__int64 a1, __int64 a2)\n{\n  unsigned int v4; // eax\n  bool v5; // zf\n  size_t v6; // rbx\n  __int128 *v7; // r14\n  __int64 v8; // r13\n  __int128 *v9; // r15\n  unsigned __int64 v10; // rdx\n  __int64 (__fastcall *v11)(); // rax\n  __int64 v12; // r15\n  __int64 v13; // rax\n  __int128 v14; // xmm2\n  __int128 v15; // xmm3\n  __int64 v16; // rcx\n  __int128 v17; // xmm2\n  __int128 v18; // xmm3\n  __int128 v19; // xmm1\n  __int64 v20; // rbx\n  __int64 v21; // r14\n  __int128 v23; // xmm2\n  __int128 v24; // xmm3\n  __int128 v25; // xmm2\n  __int128 v26; // xmm3\n  __int64 v27; // rbx\n  __int64 v28; // r14\n  __int64 v29; // rcx\n  _BYTE v30[64]; // [rsp+30h] [rbp-50h] BYREF\n  _OWORD v31[4]; // [rsp+70h] [rbp-10h] BYREF\n  _OWORD v32[4]; // [rsp+B0h] [rbp+30h] BYREF\n  __int128 v33; // [rsp+F8h] [rbp+78h] BYREF\n  __int128 v34; // [rsp+108h] [rbp+88h] BYREF\n  __int128 v35; // [rsp+118h] [rbp+98h]\n  __int128 v36; // [rsp+128h] [rbp+A8h]\n  char v37; // [rsp+138h] [rbp+B8h]\n  int v38; // [rsp+140h] [rbp+C0h] BYREF\n  __int64 (__fastcall ***v39)(); // [rsp+148h] [rbp+C8h]\n  __int128 v40; // [rsp+150h] [rbp+D0h] BYREF\n  _OWORD v41[3]; // [rsp+160h] [rbp+E0h] BYREF\n  char v42; // [rsp+190h] [rbp+110h]\n  size_t Size[2]; // [rsp+1A0h] [rbp+120h] BYREF\n  __int128 v44; // [rsp+1B0h] [rbp+130h] BYREF\n  _OWORD v45[2]; // [rsp+1C0h] [rbp+140h] BYREF\n  char v46; // [rsp+1E0h] [rbp+160h]\n  char v47; // [rsp+1F0h] [rbp+170h]\n  __int128 v48; // [rsp+200h] [rbp+180h] BYREF\n  __int128 v49; // [rsp+210h] [rbp+190h]\n  __int64 v50; // [rsp+220h] [rbp+1A0h]\n\n  v50 = -2; /*0x141034f7b*/\n  (*(void (__fastcall **)(__int64, size_t *))(*(_QWORD *)a1 + 56LL))(a1, Size); /*0x141034f9a*/\n  v42 = v46; /*0x141034fa7*/\n  if ( v46 != 1 ) /*0x141034faf*/\n  {\n    v14 = v45[0]; /*0x141035067*/\n    v15 = v45[1]; /*0x14103506e*/\n    v40 = *(_OWORD *)Size; /*0x141035075*/\n    v41[0] = v44; /*0x141035083*/\n    v44 = 0; /*0x14103508d*/\n    memset(v45, 0, sizeof(v45)); /*0x141035094*/\n    v41[1] = v14; /*0x14103509b*/\n    v41[2] = v15; /*0x1410350a9*/\n    sub_1408D8440(&v44); /*0x1410350b0*/\n    if ( (v42 & 1) == 0 ) /*0x1410350bc*/\n    {\n      sub_141035620(&v40); /*0x14103538a*/\n      v23 = v41[1]; /*0x14103539e*/\n      v24 = v41[2]; /*0x1410353a5*/\n      v31[0] = v40; /*0x1410353ac*/\n      v31[1] = v41[0]; /*0x1410353b0*/\n      memset(v41, 0, sizeof(v41)); /*0x1410353b7*/\n      v31[2] = v23; /*0x1410353c5*/\n      v31[3] = v24; /*0x1410353d0*/\n      sub_1408AF940(a2, v31); /*0x1410353db*/\n      goto LABEL_29; /*0x1410353e1*/\n    }\n    v4 = v40; /*0x1410350c2*/\n    v5 = (_DWORD)v40 == 0; /*0x1410350c8*/\n    if ( (int)v40 >= 0 ) /*0x1410350ca*/\n      goto LABEL_3; /*0x1410350ca*/\nLABEL_13:\n    v38 = 104; /*0x1410350d0*/\n    v39 = &off_1502723F0; /*0x1410350e1*/\n    v44 = xmmword_150319478; /*0x1410350ef*/\n    *(_OWORD *)Size = *(_OWORD *)&qword_150319468; /*0x1410350fd*/\n    v47 = 0; /*0x141035104*/\n    sub_140CE39E0(&v33, Size); /*0x141035119*/\n    v48 = 0; /*0x141035121*/\n    *(_QWORD *)&v49 = 0; /*0x141035128*/\n    sub_140CE3BA0(v30, &v38, &v33, &v48); /*0x141035148*/\n    if ( v47 == 1 && *((_QWORD *)&v45[1] + 1) >= 0x10u ) /*0x141035161*/\n    {\n      v16 = *(_QWORD *)&v45[0]; /*0x141035163*/\n      if ( (unsigned __int64)(*((_QWORD *)&v45[1] + 1) + 1LL) >= 0x1000 ) /*0x141035175*/\n      {\n        if ( (unsigned __int64)(*(_QWORD *)&v45[0] - 8LL - *(_QWORD *)(*(_QWORD *)&v45[0] - 8LL)) >= 0x20 ) /*0x141035186*/\n          goto LABEL_56; /*0x141035186*/\n        v16 = *(_QWORD *)(*(_QWORD *)&v45[0] - 8LL); /*0x141035193*/\n      }\n      sub_1500BAE10(v16); /*0x141035196*/\n    }\n    sub_1408AF940(a2, v30); /*0x1410351a3*/\n    goto LABEL_29; /*0x1410351a9*/\n  }\n  v4 = Size[0]; /*0x141034fb5*/\n  LODWORD(v40) = Size[0]; /*0x141034fbb*/\n  v5 = LODWORD(Size[0]) == 0; /*0x141034fc1*/\n  if ( SLODWORD(Size[0]) < 0 ) /*0x141034fc3*/\n    goto LABEL_13; /*0x141034fc3*/\nLABEL_3:\n  if ( v5 ) /*0x141034fc9*/\n  {\n    *(_BYTE *)(a2 + 64) = 1; /*0x1410351ae*/\n    *(_OWORD *)a2 = 0; /*0x1410351b5*/\n    *(_QWORD *)(a2 + 16) = 0; /*0x1410351b8*/\n    *(_QWORD *)(a2 + 24) = 15; /*0x1410351c0*/\n  }\n  else\n  {\n    v6 = v4; /*0x141034fcf*/\n    v49 = 0; /*0x141034fd4*/\n    v48 = 0; /*0x141034fdb*/\n    v7 = &v48; /*0x141034fe2*/\n    v8 = 15; /*0x141034fe9*/\n    v9 = &v48; /*0x141034fef*/\n    if ( v4 >= 0x10 ) /*0x141034ff5*/\n    {\n      v10 = v4 | 0xFLL; /*0x141034ffe*/\n      v8 = 22; /*0x141035006*/\n      if ( v10 >= 0x17 ) /*0x14103500c*/\n        v8 = v4 | 0xFLL; /*0x14103500c*/\n      v11 = (*off_1538E3BF8[0])[1]; /*0x14103501a*/\n      if ( v10 < 0xFFF ) /*0x141035025*/\n      {\n        v9 = (__int128 *)((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v11)(off_1538E3BF8[0], v8 + 1); /*0x1410351db*/\n        if ( !v9 ) /*0x1410351e1*/\n        {\n          sub_141320A60(v8 + 1); /*0x141035537*/\n          v9 = nullptr; /*0x14103553d*/\n        }\n      }\n      else\n      {\n        v12 = ((__int64 (__fastcall *)(__int64 (__fastcall ***)(), __int64))v11)(off_1538E3BF8[0], v8 + 40); /*0x141035039*/\n        if ( !v12 ) /*0x14103503f*/\n          sub_141320A60(v8 + 40); /*0x141035529*/\n        v13 = v12; /*0x141035045*/\n        v9 = (__int128 *)((v12 + 39) & 0xFFFFFFFFFFFFFFE0uLL); /*0x14103504c*/\n        *((_QWORD *)v9 - 1) = v13; /*0x141035050*/\n      }\n      *(_QWORD *)&v48 = v9; /*0x1410351e7*/\n    }\n    *(_QWORD *)&v49 = v6; /*0x1410351ee*/\n    *((_QWORD *)&v49 + 1) = v8; /*0x1410351f5*/\n    memset(v9, 0, v6); /*0x141035204*/\n    *((_BYTE *)v9 + v6) = 0; /*0x141035209*/\n    if ( *((_QWORD *)&v49 + 1) >= 0x10u ) /*0x141035216*/\n      v7 = (__int128 *)v48; /*0x141035218*/\n    (*(void (__fastcall **)(__int64, __int128 *, __int128 *, size_t))(*(_QWORD *)a1 + 72LL))(a1, &v33, v7, v6); /*0x141035233*/\n    v46 = v37; /*0x141035241*/\n    if ( v37 == 1 ) /*0x141035249*/\n      goto LABEL_28; /*0x141035249*/\n    v17 = v35; /*0x141035256*/\n    v18 = v36; /*0x14103525d*/\n    *(_OWORD *)Size = v33; /*0x141035264*/\n    v44 = v34; /*0x141035272*/\n    v34 = 0; /*0x14103527c*/\n    v35 = 0; /*0x141035283*/\n    v45[0] = v17; /*0x14103528a*/\n    v36 = 0; /*0x141035291*/\n    v45[1] = v18; /*0x141035298*/\n    sub_1408D8440(&v34); /*0x14103529f*/\n    if ( (v46 & 1) != 0 ) /*0x1410352ab*/\n    {\nLABEL_28:\n      *(_BYTE *)(a2 + 64) = 1; /*0x1410352b1*/\n      v19 = v49; /*0x1410352bc*/\n      *(_OWORD *)a2 = v48; /*0x1410352c3*/\n      *(_OWORD *)(a2 + 16) = v19; /*0x1410352c6*/\n    }\n    else\n    {\n      sub_141035720(Size); /*0x1410353ed*/\n      v25 = v45[0]; /*0x141035401*/\n      v26 = v45[1]; /*0x141035408*/\n      v32[0] = *(_OWORD *)Size; /*0x14103540f*/\n      v32[1] = v44; /*0x141035413*/\n      v44 = 0; /*0x14103541a*/\n      memset(v45, 0, sizeof(v45)); /*0x141035421*/\n      v32[2] = v25; /*0x141035428*/\n      v32[3] = v26; /*0x141035433*/\n      sub_1408AF940(a2, v32); /*0x14103543e*/\n      if ( (v46 & 1) == 0 ) /*0x14103544b*/\n      {\n        v27 = *((_QWORD *)&v45[0] + 1); /*0x141035451*/\n        if ( *((_QWORD *)&v45[0] + 1) ) /*0x14103545b*/\n        {\n          v28 = *(_QWORD *)&v45[1]; /*0x141035464*/\n          if ( *((_QWORD *)&v45[0] + 1) != *(_QWORD *)&v45[1] ) /*0x14103546e*/\n          {\n            do /*0x141035482*/\n            {\n              sub_1408D8380((char *)v45 + 8, v27); /*0x141035476*/\n              v27 += 64; /*0x14103547b*/\n            }\n            while ( v27 != v28 ); /*0x141035482*/\n            v27 = *((_QWORD *)&v45[0] + 1); /*0x141035484*/\n          }\n          if ( (unsigned __int64)(*((_QWORD *)&v45[1] + 1) - v27) >= 0x1000 ) /*0x14103549c*/\n          {\n            if ( (unsigned __int64)(v27 - 8 - *(_QWORD *)(v27 - 8)) >= 0x20 ) /*0x1410354ad*/\n              goto LABEL_56; /*0x1410354ad*/\n            v27 = *(_QWORD *)(v27 - 8); /*0x1410354b7*/\n          }\n          sub_1500BAE10(v27); /*0x1410354bd*/\n          memset((char *)v45 + 8, 0, 24); /*0x1410354c5*/\n        }\n        sub_1408D8440(&v44); /*0x1410354d7*/\n      }\n      if ( *((_QWORD *)&v49 + 1) >= 0x10u ) /*0x1410354e7*/\n      {\n        v29 = v48; /*0x1410354ed*/\n        if ( (unsigned __int64)(*((_QWORD *)&v49 + 1) + 1LL) >= 0x1000 ) /*0x1410354ff*/\n        {\n          if ( (unsigned __int64)(v48 - 8 - *(_QWORD *)(v48 - 8)) >= 0x20 ) /*0x141035510*/\n            goto LABEL_56; /*0x141035510*/\n          v29 = *(_QWORD *)(v48 - 8); /*0x141035519*/\n        }\n        sub_1500BAE10(v29); /*0x14103551c*/\n      }\n    }\n  }\nLABEL_29:\n  if ( (v42 & 1) == 0 ) /*0x1410352d1*/\n  {\n    v20 = *((_QWORD *)&v41[1] + 1); /*0x1410352d7*/\n    if ( !*((_QWORD *)&v41[1] + 1) ) /*0x1410352e1*/\n    {\nLABEL_38:\n      sub_1408D8440(v41); /*0x141035360*/\n      return a2; /*0x141035367*/\n    }\n    v21 = *(_QWORD *)&v41[2]; /*0x1410352ea*/\n    if ( *((_QWORD *)&v41[1] + 1) != *(_QWORD *)&v41[2] ) /*0x1410352f4*/\n    {\n      do /*0x141035312*/\n      {\n        sub_1408D8380((char *)&v41[1] + 8, v20); /*0x141035306*/\n        v20 += 64; /*0x14103530b*/\n      }\n      while ( v20 != v21 ); /*0x141035312*/\n      v20 = *((_QWORD *)&v41[1] + 1); /*0x141035314*/\n    }\n    if ( (unsigned __int64)(*((_QWORD *)&v41[2] + 1) - v20) < 0x1000 ) /*0x14103532c*/\n    {\nLABEL_37:\n      sub_1500BAE10(v20); /*0x14103534a*/\n      memset((char *)&v41[1] + 8, 0, 24); /*0x141035355*/\n      goto LABEL_38; /*0x141035355*/\n    }\n    if ( (unsigned __int64)(v20 - 8 - *(_QWORD *)(v20 - 8)) < 0x20 ) /*0x14103533d*/\n    {\n      v20 = *(_QWORD *)(v20 - 8); /*0x141035347*/\n      goto LABEL_37; /*0x141035347*/\n    }\nLABEL_56:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x141035545*/\n  }\n  return a2; /*0x14103536f*/\n}",
  "refs": [
    {
      "addr": "0x1408d8440",
      "name": "sub_1408D8440"
    },
    {
      "addr": "0x141035620",
      "name": "sub_141035620"
    },
    {
      "addr": "0x1408af940",
      "name": "sub_1408AF940"
    },
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x150319478",
      "name": "xmmword_150319478"
    },
    {
      "addr": "0x150319468",
      "name": "qword_150319468"
    },
    {
      "addr": "0x140ce39e0",
      "name": "sub_140CE39E0"
    },
    {
      "addr": "0x140ce3ba0",
      "name": "sub_140CE3BA0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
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
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x141035720",
      "name": "sub_141035720"
    },
    {
      "addr": "0x1408d8380",
      "name": "sub_1408D8380"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
