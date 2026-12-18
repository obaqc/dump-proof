# NetherNet function 0x142C7DEA0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; confirm significant operations with assembly.

```json
{
  "addr": "0x142C7DEA0",
  "code": "// Hidden C++ exception states: #wind=6\n__int64 __fastcall sub_142C7DEA0(__int64 a1, __int64 a2, __int64 *a3, __int64 (__fastcall ***a4)())\n{\n  void (__fastcall *v8)(_QWORD, __int64 *, _QWORD); // r9\n  __int64 v9; // rax\n  __int64 v10; // rbx\n  __int64 v11; // rbx\n  bool v12; // zf\n  __int64 *v13; // rax\n  __int64 v14; // rax\n  void (__fastcall *v15)(__int64, __int64 *, _QWORD *); // rax\n  __int64 v16; // rcx\n  __int64 (__fastcall ***v17)(); // rcx\n  void (__fastcall *v18)(__int64, __int64 *, _QWORD *); // rax\n  __int64 v19; // rcx\n  __int64 v20; // rax\n  __int128 v21; // xmm0\n  __int64 v22; // rax\n  unsigned int v23; // eax\n  unsigned int v24; // ebx\n  void (*v25)(void); // rax\n  __int64 v27; // rax\n  __int128 v28; // xmm0\n  __int64 v29; // rax\n  _QWORD v30[2]; // [rsp+178h] [rbp-58h] BYREF\n  __int128 v31; // [rsp+188h] [rbp-48h]\n  int v32; // [rsp+198h] [rbp-38h]\n  unsigned __int8 v33; // [rsp+19Ch] [rbp-34h]\n  __int128 v34; // [rsp+1A0h] [rbp-30h]\n  __int64 v35; // [rsp+1B0h] [rbp-20h]\n  _QWORD v36[2]; // [rsp+1B8h] [rbp-18h] BYREF\n  __int128 v37; // [rsp+1C8h] [rbp-8h]\n  int v38; // [rsp+1D8h] [rbp+8h]\n  unsigned __int8 v39; // [rsp+1DCh] [rbp+Ch]\n  __int128 v40; // [rsp+1E0h] [rbp+10h]\n  __int64 v41; // [rsp+1F0h] [rbp+20h]\n  __int64 *v42; // [rsp+1F8h] [rbp+28h]\n  __int64 v43; // [rsp+200h] [rbp+30h]\n\n  v43 = -2; /*0x142c7deb7*/\n  v8 = (void (__fastcall *)(_QWORD, __int64 *, _QWORD))a3[7]; /*0x142c7decb*/\n  if ( !v8 ) /*0x142c7ded2*/\n  {\n    v10 = qword_153958688; /*0x142c7defe*/\n    if ( !qword_153958688 ) /*0x142c7df08*/\n      v10 = sub_14092AC20(a1, a2, a3); /*0x142c7df10*/\n    goto LABEL_7; /*0x142c7df10*/\n  }\n  v9 = a3[6]; /*0x142c7ded4*/\n  if ( !v9 ) /*0x142c7dedb*/\n  {\n    v10 = a3[5]; /*0x142c7dedd*/\n    v8(0, a3, 0); /*0x142c7deec*/\n    v9 = a3[6]; /*0x142c7def3*/\n    if ( !v9 ) /*0x142c7defa*/\nLABEL_7:\n      v9 = sub_14092B250(v10); /*0x142c7df13*/\n  }\n  v11 = a1 + 16; /*0x142c7df1b*/\n  v12 = *(_DWORD *)(v9 + 96) == -725460880; /*0x142c7df1f*/\n  v42 = a3; /*0x142c7df26*/\n  if ( v12 && (v13 = *(__int64 **)(v9 + 104)) != nullptr ) /*0x142c7df33*/\n  {\n    v14 = *v13; /*0x142c7df35*/\n    *(_QWORD *)(a1 + 712) = v14; /*0x142c7df38*/\n    if ( v14 ) /*0x142c7df42*/\n    {\n      v30[0] = 0; /*0x142c7df44*/\n      v15 = (void (__fastcall *)(__int64, __int64 *, _QWORD *))a3[2]; /*0x142c7df51*/\n      v31 = *((_OWORD *)a3 + 1); /*0x142c7df55*/\n      v32 = *((_DWORD *)a3 + 8); /*0x142c7df5d*/\n      v33 = *((_BYTE *)a3 + 36); /*0x142c7df65*/\n      v16 = v33; /*0x142c7df60*/\n      if ( v33 ) /*0x142c7df6a*/\n      {\n        if ( v33 == 2 ) /*0x142c7df73*/\n        {\n          LOBYTE(v16) = 5; /*0x142c7df7d*/\n          v15(v16, a3, v30); /*0x142c7df82*/\n        }\n        else\n        {\n          v27 = *a3; /*0x142c7e060*/\n          *a3 = 0; /*0x142c7e063*/\n          v30[0] = v27; /*0x142c7e06a*/\n        }\n      }\n      v28 = *(_OWORD *)(a3 + 5); /*0x142c7e075*/\n      a3[6] = 0; /*0x142c7e07a*/\n      v34 = v28; /*0x142c7e082*/\n      v29 = a3[7]; /*0x142c7e086*/\n      a3[7] = 0; /*0x142c7e08a*/\n      v35 = v29; /*0x142c7e092*/\n      v23 = sub_142C7E190(v11, a2, v30, a1 + 720); /*0x142c7e0a3*/\n      goto LABEL_22; /*0x142c7e0a9*/\n    }\n  }\n  else\n  {\n    *(_QWORD *)(a1 + 712) = 0; /*0x142c7df8e*/\n  }\n  v17 = nullptr; /*0x142c7dfa0*/\n  if ( a4 != &off_1503C2A60 ) /*0x142c7dfa5*/\n    v17 = a4; /*0x142c7dfa5*/\n  *(_QWORD *)(a1 + 712) = v17; /*0x142c7dfa9*/\n  v36[0] = 0; /*0x142c7dfb0*/\n  v18 = (void (__fastcall *)(__int64, __int64 *, _QWORD *))a3[2]; /*0x142c7dfbd*/\n  v37 = *((_OWORD *)a3 + 1); /*0x142c7dfc1*/\n  v38 = *((_DWORD *)a3 + 8); /*0x142c7dfc9*/\n  v39 = *((_BYTE *)a3 + 36); /*0x142c7dfd1*/\n  v19 = v39; /*0x142c7dfcc*/\n  if ( v39 ) /*0x142c7dfd6*/\n  {\n    if ( v39 == 2 ) /*0x142c7dfdb*/\n    {\n      LOBYTE(v19) = 5; /*0x142c7dfe1*/\n      v18(v19, a3, v36); /*0x142c7dfe6*/\n    }\n    else\n    {\n      v20 = *a3; /*0x142c7dfef*/\n      *a3 = 0; /*0x142c7dff2*/\n      v36[0] = v20; /*0x142c7dff9*/\n    }\n  }\n  v21 = *(_OWORD *)(a3 + 5); /*0x142c7e004*/\n  a3[6] = 0; /*0x142c7e009*/\n  v40 = v21; /*0x142c7e011*/\n  v22 = a3[7]; /*0x142c7e015*/\n  a3[7] = 0; /*0x142c7e019*/\n  v41 = v22; /*0x142c7e021*/\n  v23 = sub_142C7E190(v11, a2, v36, a1 + 720); /*0x142c7e032*/\nLABEL_22:\n  v24 = v23; /*0x142c7e038*/\n  v25 = (void (*)(void))v42[3]; /*0x142c7e03e*/\n  if ( v25 ) /*0x142c7e045*/\n    v25(); /*0x142c7e047*/\n  return v24; /*0x142c7e050*/\n}",
  "refs": [
    {
      "addr": "0x153958688",
      "name": "qword_153958688"
    },
    {
      "addr": "0x14092ac20",
      "name": "sub_14092AC20"
    },
    {
      "addr": "0x14092b250",
      "name": "sub_14092B250"
    },
    {
      "addr": "0x142c7e190",
      "name": "sub_142C7E190"
    },
    {
      "addr": "0x1503c2a60",
      "name": "off_1503C2A60"
    }
  ]
}
```
