# Network packetization callee investigation

Windows Client 26.70.i64; AMD64; session ab1c78d6. Check truncation markers; caller relationship is not handler identification.

```json
{
  "addr": "0x142B71270",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_142B71270(__int64 a1, __int64 a2, __int64 a3)\n{\n  _QWORD *v3; // rcx\n  __int64 v4; // rax\n  _BYTE *v5; // rax\n  unsigned int v6; // ebx\n  __int128 v8; // [rsp+20h] [rbp-20h]\n\n  v3 = *(_QWORD **)(a1 + 256); /*0x142b71285*/\n  if ( !v3\n    || ((v4 = v3[14]) == 0\n      ? (v5 = (_BYTE *)v3[13], v8 = (unsigned __int64)v5)\n      : (_InterlockedIncrement((volatile signed __int32 *)(v4 + 8)), v5 = (_BYTE *)v3[13], v8 = *(_OWORD *)(v3 + 13)),\n        !v5 || !*v5) )\n  {\n    sub_1408ADBD0(v3, a2, a3); /*0x142b713b8*/\n  }\n  v6 = (*(__int64 (__fastcall **)(_QWORD *))(*v3 + 120LL))(v3); /*0x142b71334*/\n  if ( *((_QWORD *)&v8 + 1) ) /*0x142b71344*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v8 + 1) + 8LL)) ) /*0x142b71346*/\n    {\n      (***((void (__fastcall ****)(_QWORD))&v8 + 1))(*((_QWORD *)&v8 + 1)); /*0x142b71355*/\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v8 + 1) + 12LL)) ) /*0x142b7135b*/\n        (*(void (__fastcall **)(_QWORD))(**((_QWORD **)&v8 + 1) + 8LL))(*((_QWORD *)&v8 + 1)); /*0x142b7136b*/\n    }\n  }\n  return v6; /*0x142b713af*/\n}",
  "refs": [
    {
      "addr": "0x1408adbd0",
      "name": "sub_1408ADBD0"
    }
  ]
}
```
