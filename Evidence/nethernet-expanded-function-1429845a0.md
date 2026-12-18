# NetherNet function 0x1429845A0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429845A0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_1429845A0(__int64 a1, _QWORD *a2)\n{\n  _QWORD *v3; // rdi\n  __int64 v4; // rcx\n  bool v5; // di\n  __int64 v6; // rax\n  __int64 result; // rax\n  _QWORD v8[3]; // [rsp+30h] [rbp-30h] BYREF\n  unsigned __int64 v9; // [rsp+48h] [rbp-18h]\n  _QWORD *v10; // [rsp+50h] [rbp-10h]\n  __int64 v11; // [rsp+58h] [rbp-8h]\n\n  v11 = -2; /*0x1429845ac*/\n  v10 = a2; /*0x1429845b7*/\n  v3 = v8; /*0x1429845c5*/\n  (*(void (__fastcall **)(_QWORD, _QWORD *))(*(_QWORD *)*a2 + 40LL))(*a2, v8); /*0x1429845cc*/\n  v4 = v8[0]; /*0x1429845d3*/\n  if ( v8[2] != 19 ) /*0x1429845e0*/\n  {\n    v5 = 0; /*0x14298461d*/\n    if ( v9 < 0x10 ) /*0x142984623*/\n      goto LABEL_11; /*0x142984623*/\n    goto LABEL_7; /*0x142984623*/\n  }\n  if ( v9 >= 0x10 ) /*0x1429845e6*/\n    v3 = (_QWORD *)v8[0]; /*0x1429845e6*/\n  v5 = _mm_movemask_epi8( /*0x142984611*/\n         _mm_and_si128(\n           _mm_cmpeq_epi8(_mm_loadu_si128((const __m128i *)v3), (__m128i)xmmword_1503B2CE0),\n           _mm_cmpeq_epi8(_mm_loadu_si128((const __m128i *)((char *)v3 + 3)), (__m128i)xmmword_1503B2CD0))) == 0xFFFF;\n  if ( v9 >= 0x10 ) /*0x142984619*/\n  {\nLABEL_7:\n    if ( v9 + 1 >= 0x1000 ) /*0x142984630*/\n    {\n      if ( (unsigned __int64)(v8[0] - 8LL - *(_QWORD *)(v8[0] - 8LL)) >= 0x20 ) /*0x142984641*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x1429846cc*/\n      v4 = *(_QWORD *)(v8[0] - 8LL); /*0x14298464a*/\n    }\n    sub_1500BAE10(v4); /*0x14298464d*/\n  }\nLABEL_11:\n  v6 = *v10; /*0x142984652*/\n  *v10 = 0; /*0x142984659*/\n  v8[0] = v6; /*0x14298466c*/\n  if ( v5 ) /*0x142984663*/\n    sub_14298A6D0(a1 + 552, v8); /*0x142984677*/\n  else\n    sub_14298A6D0(a1 + 800, v8); /*0x142984691*/\n  result = (__int64)v10; /*0x142984697*/\n  if ( *v10 ) /*0x14298469b*/\n    return (*(__int64 (__fastcall **)(_QWORD))(*(_QWORD *)*v10 + 8LL))(*v10); /*0x1429846aa*/\n  return result; /*0x1429846b1*/\n}",
  "refs": [
    {
      "addr": "0x1503b2ce0",
      "name": "xmmword_1503B2CE0"
    },
    {
      "addr": "0x1503b2cd0",
      "name": "xmmword_1503B2CD0"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x14298a6d0",
      "name": "sub_14298A6D0"
    }
  ]
}
```
