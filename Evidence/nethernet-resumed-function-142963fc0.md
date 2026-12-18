# NetherNet resumed function-142963fc0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x142963FC0",
  "code": "// Hidden C++ exception states: #wind=1\n_OWORD *__fastcall sub_142963FC0(_OWORD *a1, __int64 *a2, __int64 *a3, _QWORD *a4)\n{\n  unsigned __int64 v7; // r14\n  unsigned int v8; // r13d\n  unsigned __int64 v9; // r15\n  size_t v10; // r8\n  unsigned __int64 v11; // rax\n  _QWORD *v12; // r12\n  _QWORD *v13; // r12\n  __int64 v14; // r15\n  char *v15; // r15\n  char *v16; // r14\n  int v17; // eax\n  _QWORD *v18; // rcx\n  __int64 v19; // rdx\n  char v20; // r8\n  __int64 v21; // r9\n  char v22; // r10\n  __int128 v23; // xmm0\n\n  v7 = a4[2]; /*0x142963fe6*/\n  v8 = v7; /*0x142963fea*/\n  v9 = (unsigned int)(v7 + 32); /*0x142963fed*/\n  v10 = v9 - v7; /*0x142963ff4*/\n  if ( v9 <= v7 ) /*0x142963ffb*/\n  {\n    a4[2] = v9; /*0x142964022*/\n    v12 = a4; /*0x14296402b*/\n    if ( a4[3] >= 0x10u ) /*0x14296402e*/\n      v12 = (_QWORD *)*a4; /*0x142964034*/\n    goto LABEL_9; /*0x142964037*/\n  }\n  v11 = a4[3]; /*0x142963ffd*/\n  if ( v10 <= v11 - v7 ) /*0x14296400a*/\n  {\n    a4[2] = v9; /*0x142964039*/\n    v12 = a4; /*0x14296403d*/\n    if ( v11 >= 0x10 ) /*0x142964044*/\n      v12 = (_QWORD *)*a4; /*0x14296404a*/\n    memset((char *)v12 + v7, 0, v10); /*0x142964053*/\nLABEL_9:\n    *((_BYTE *)v12 + v9) = 0; /*0x142964058*/\n    goto LABEL_10; /*0x142964058*/\n  }\n  sub_1409DB600(a4, 0); /*0x14296401a*/\nLABEL_10:\n  v13 = a4; /*0x14296405d*/\n  if ( (_DWORD)v7 ) /*0x142964069*/\n  {\n    v14 = a4[2]; /*0x14296406b*/\n    if ( (unsigned int)v7 != v14 ) /*0x142964073*/\n    {\n      if ( a4[3] >= 0x10u ) /*0x14296407b*/\n        v13 = (_QWORD *)*a4; /*0x142964081*/\n      v15 = (char *)v13 + v14; /*0x142964084*/\n      v16 = (char *)v13 + (unsigned int)v7; /*0x142964087*/\n      sub_1500BE5D0(v13, v16); /*0x142964090*/\n      sub_1500BE5D0(v16, v15); /*0x14296409b*/\n      sub_1500BE5D0(v13, v15); /*0x1429640a6*/\n      v13 = a4; /*0x1429640ab*/\n    }\n  }\n  v17 = 1140; /*0x1429640b6*/\n  if ( v8 < 0x474 ) /*0x1429640bb*/\n    v17 = v8; /*0x1429640bb*/\n  v18 = v13; /*0x1429640c5*/\n  if ( v13[3] >= 0x10u ) /*0x1429640c8*/\n    v18 = (_QWORD *)*v13; /*0x1429640ca*/\n  v19 = *a3; /*0x1429640ce*/\n  v20 = *((_BYTE *)a3 + 16); /*0x1429640d1*/\n  v21 = *a2; /*0x1429640d6*/\n  v22 = *((_BYTE *)a2 + 16); /*0x1429640d9*/\n  *(_WORD *)v18 = v17 + 32; /*0x1429640e2*/\n  *((_WORD *)v18 + 1) = 2; /*0x1429640e6*/\n  if ( v22 != 1 ) /*0x1429640f0*/\n  {\n    *(_DWORD *)qword_1539D6320 = -559038242; /*0x142964138*/\n    sub_1408D2AB0(v18); /*0x14296413e*/\n  }\n  *(_QWORD *)((char *)v18 + 4) = v21; /*0x1429640f2*/\n  *(_QWORD *)((char *)v18 + 12) = 1; /*0x1429640f6*/\n  if ( v20 != 1 ) /*0x142964102*/\n  {\n    *(_DWORD *)qword_1539D6320 = -559038242; /*0x14296414b*/\n    sub_1408D2AB0(v18); /*0x142964151*/\n  }\n  *(_QWORD *)((char *)v18 + 20) = v19; /*0x142964104*/\n  *((_DWORD *)v18 + 7) = v17; /*0x142964108*/\n  v23 = *(_OWORD *)v13; /*0x14296410b*/\n  a1[1] = *((_OWORD *)v13 + 1); /*0x142964116*/\n  *a1 = v23; /*0x14296411a*/\n  return a1; /*0x142964120*/\n}",
  "refs": [
    {
      "addr": "0x1500cbf40",
      "name": "memset"
    },
    {
      "addr": "0x1409db600",
      "name": "sub_1409DB600"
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
    }
  ]
}
```
