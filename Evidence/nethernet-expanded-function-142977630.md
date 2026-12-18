# NetherNet function 0x142977630

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; verify significant claims in assembly.

```json
{
  "addr": "0x142977630",
  "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_142977630(__int64 a1, __int128 *a2, __int64 a3, void *a4, unsigned int Size, _DWORD *a6)\n{\n  __int64 v6; // r13\n  __int64 v10; // r14\n  struct _Mtx_internal_imp_t *v11; // r12\n  struct _Mtx_internal_imp_t *v12; // rdi\n  __int64 v13; // rax\n  __int64 *v14; // rcx\n  __int64 *v15; // rax\n  size_t v16; // rdi\n  struct _Mtx_internal_imp_t *v17; // r14\n  int v18; // eax\n  __int64 v19; // r12\n  const void **v20; // r14\n  __int64 v21; // rax\n  __int64 *v22; // rbx\n  __int64 v23; // rcx\n  __int64 v24; // rax\n  __int64 v25; // rcx\n  char *v27; // rbx\n  char *v28; // rcx\n  char *v29; // rax\n  char *v30; // rdx\n  char *v31; // rbx\n  __int128 v33; // [rsp+30h] [rbp-40h] BYREF\n  __int64 v34; // [rsp+40h] [rbp-30h]\n  _Mtx_t v35; // [rsp+50h] [rbp-20h]\n  _Mtx_t v36; // [rsp+58h] [rbp-18h]\n  _Mtx_t v37; // [rsp+60h] [rbp-10h]\n  char v38; // [rsp+6Fh] [rbp-1h] BYREF\n  __int64 v39; // [rsp+70h] [rbp+0h]\n\n  v39 = -2; /*0x142977645*/\n  v10 = a1; /*0x142977656*/\n  v11 = (struct _Mtx_internal_imp_t *)(a1 + 80); /*0x142977659*/\n  if ( Mtx_lock((_Mtx_t)(a1 + 80)) ) /*0x142977660*/\n  {\n    std::_Throw_Cpp_error(5); /*0x1429778e6*/\n    goto LABEL_43; /*0x1429778e6*/\n  }\n  if ( *(_DWORD *)(v10 + 156) == 0x7FFFFFFF ) /*0x142977678*/\n  {\nLABEL_43:\n    *(_DWORD *)(v10 + 156) = 2147483646; /*0x1429778eb*/\n    std::_Throw_Cpp_error(6); /*0x1429778fb*/\n    goto LABEL_44; /*0x1429778fb*/\n  }\n  v10 = *(_QWORD *)(v10 + 64); /*0x14297767e*/\n  v34 = *((_QWORD *)a2 + 2); /*0x142977686*/\n  v33 = *a2; /*0x14297768d*/\n  v12 = (struct _Mtx_internal_imp_t *)(v10 + 48); /*0x142977691*/\n  if ( Mtx_lock((_Mtx_t)(v10 + 48)) ) /*0x142977698*/\n  {\nLABEL_44:\n    v37 = v11; /*0x142977901*/\n    std::_Throw_Cpp_error(5); /*0x14297790a*/\n    goto LABEL_45; /*0x14297790a*/\n  }\n  if ( *(_DWORD *)(v10 + 124) == 0x7FFFFFFF ) /*0x1429776ad*/\n  {\nLABEL_45:\n    v37 = v11; /*0x142977910*/\n    *(_DWORD *)(v10 + 124) = 2147483646; /*0x142977914*/\n    std::_Throw_Cpp_error(6); /*0x142977921*/\nLABEL_46:\n    std::_Throw_Cpp_error(5); /*0x142977927*/\n    goto LABEL_47; /*0x14297792c*/\n  }\n  v13 = sub_1429A8F20(v10 + 128, &v33); /*0x1429776be*/\n  if ( v13 == *(_QWORD *)(v10 + 128) || (v14 = *(__int64 **)(v13 + 56), v15 = *(__int64 **)(v13 + 64), v14 == v15) ) /*0x1429776d7*/\n  {\n    LODWORD(a3) = 0; /*0x142977710*/\n    goto LABEL_40; /*0x142977712*/\n  }\n  v36 = (_Mtx_t)(v10 + 48); /*0x1429776d9*/\n  LODWORD(v16) = Size; /*0x1429776e1*/\n  while ( 1 ) /*0x1429776f0*/\n  {\n    v6 = *v14; /*0x1429776f0*/\n    if ( *(_QWORD *)(*(_QWORD *)(*v14 + 96) + 128LL) == a3 ) /*0x1429776fe*/\n      break; /*0x1429776fe*/\n    if ( ++v14 == v15 ) /*0x142977707*/\n    {\n      LODWORD(a3) = 0; /*0x142977709*/\n      goto LABEL_39; /*0x14297770b*/\n    }\n  }\n  v17 = (struct _Mtx_internal_imp_t *)(v6 + 328); /*0x142977717*/\n  v18 = Mtx_lock((_Mtx_t)(v6 + 328)); /*0x142977721*/\n  v37 = v11; /*0x142977728*/\n  if ( v18 ) /*0x14297772c*/\n    goto LABEL_46; /*0x14297772c*/\n  if ( *(_DWORD *)(v6 + 404) == 0x7FFFFFFF ) /*0x14297773d*/\n  {\nLABEL_47:\n    *(_DWORD *)(v6 + 404) = 2147483646; /*0x142977932*/\n    std::_Throw_Cpp_error(6); /*0x142977942*/\n    goto LABEL_48; /*0x142977942*/\n  }\n  v19 = *(_QWORD *)(v6 + 440); /*0x142977743*/\n  LOBYTE(a3) = v19 != 0; /*0x14297774d*/\n  if ( !v19 ) /*0x142977751*/\n    goto LABEL_34; /*0x142977751*/\n  v35 = (_Mtx_t)(v6 + 328); /*0x142977757*/\n  v20 = *(const void ***)(*(_QWORD *)(v6 + 416) + 8 * (*(_QWORD *)(v6 + 432) & (*(_QWORD *)(v6 + 424) - 1LL))); /*0x142977775*/\n  v16 = (_BYTE *)v20[1] - (_BYTE *)*v20; /*0x142977780*/\n  if ( v16 >= Size ) /*0x142977786*/\n    v16 = Size; /*0x142977786*/\n  memmove(a4, *v20, v16); /*0x142977790*/\n  if ( v16 != (_BYTE *)v20[1] - (_BYTE *)*v20 ) /*0x1429777a5*/\n  {\n    memmove((void *)*v20, (char *)*v20 + v16, (_BYTE *)v20[1] - ((_BYTE *)*v20 + v16)); /*0x142977841*/\n    v27 = (char *)*v20; /*0x142977846*/\n    v28 = (char *)v20[1]; /*0x142977849*/\n    v29 = (char *)(v28 - (_BYTE *)*v20); /*0x142977850*/\n    v30 = &v29[-v16]; /*0x142977856*/\n    if ( &v29[-v16] >= v29 ) /*0x14297785c*/\n    {\n      if ( (unsigned __int64)v29 >= v16 ) /*0x14297786a*/\n        goto LABEL_33; /*0x14297786a*/\n      if ( (unsigned __int64)v30 > (_BYTE *)v20[2] - v27 ) /*0x142977876*/\n      {\n        sub_140BA0200(v20, v30, &v38); /*0x14297787f*/\n        goto LABEL_33; /*0x14297787f*/\n      }\n      v31 = &v28[-v16]; /*0x1429778d5*/\n      memset(v28, 0, -(__int64)v16); /*0x1429778da*/\n    }\n    else\n    {\n      v31 = &v27[(_QWORD)v30]; /*0x14297785e*/\n    }\n    v20[1] = v31; /*0x142977861*/\nLABEL_33:\n    v17 = v35; /*0x142977885*/\n    goto LABEL_34; /*0x142977885*/\n  }\n  v21 = *(_QWORD *)(v6 + 432); /*0x1429777ab*/\n  v22 = *(__int64 **)(*(_QWORD *)(v6 + 416) + 8 * (v21 & (*(_QWORD *)(v6 + 424) - 1LL))); /*0x1429777c6*/\n  v23 = *v22; /*0x1429777ca*/\n  v17 = (struct _Mtx_internal_imp_t *)(v6 + 328); /*0x1429777d0*/\n  if ( *v22 ) /*0x1429777ca*/\n  {\n    if ( (unsigned __int64)(v22[2] - v23) < 0x1000 ) /*0x1429777e7*/\n    {\nLABEL_22:\n      sub_1500BAE10(v23); /*0x142977805*/\n      *(_OWORD *)v22 = 0; /*0x14297780d*/\n      v22[2] = 0; /*0x142977810*/\n      v21 = *(_QWORD *)(v6 + 432); /*0x142977818*/\n      goto LABEL_23; /*0x142977818*/\n    }\n    if ( (unsigned __int64)(v23 - 8 - *(_QWORD *)(v23 - 8)) < 0x20 ) /*0x1429777f8*/\n    {\n      v23 = *(_QWORD *)(v23 - 8); /*0x142977802*/\n      goto LABEL_22; /*0x142977802*/\n    }\nLABEL_48:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142977948*/\n  }\nLABEL_23:\n  v24 = v21 + 1; /*0x14297781f*/\n  v25 = 0; /*0x142977822*/\n  if ( (*(_QWORD *)(v6 + 440))-- != 1 ) /*0x142977824*/\n    v25 = v24; /*0x14297782b*/\n  *(_QWORD *)(v6 + 432) = v25; /*0x14297782f*/\nLABEL_34:\n  Mtx_unlock(v17); /*0x142977889*/\n  if ( a6 ) /*0x142977894*/\n  {\n    if ( !v19 ) /*0x14297789b*/\n      LODWORD(v16) = 0; /*0x14297789b*/\n    *a6 = v16; /*0x14297789e*/\n  }\n  v11 = v37; /*0x1429778a1*/\nLABEL_39:\n  v12 = v36; /*0x1429778a5*/\nLABEL_40:\n  Mtx_unlock(v12); /*0x1429778a9*/\n  Mtx_unlock(v11); /*0x1429778b4*/\n  return (unsigned int)a3; /*0x1429778bb*/\n}",
  "refs": [
    {
      "addr": "0x1500caa90",
      "name": "?_Throw_Cpp_error@std@@YAXH@Z"
    },
    {
      "addr": "0x1500caa80",
      "name": "_Mtx_lock"
    },
    {
      "addr": "0x1429a8f20",
      "name": "sub_1429A8F20"
    },
    {
      "addr": "0x1500cbe70",
      "name": "memmove"
    },
    {
      "addr": "0x140ba0200",
      "name": "sub_140BA0200"
    },
    {
      "addr": "0x1500cbf40",
      "name": "memset"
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
      "addr": "0x1500caaa0",
      "name": "_Mtx_unlock"
    }
  ]
}
```
