# NetherNet function 0x14298AF20

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; object bases require verification.

```json
{
  "addr": "0x14298AF20",
  "code": "// Hidden C++ exception states: #wind=4\nvoid __fastcall sub_14298AF20(__int64 a1)\n{\n  __int64 v2; // rcx\n  __int64 **v3; // rax\n  _QWORD *v4; // rbx\n  __int64 *v5; // rdi\n  _QWORD *v6; // rax\n  _QWORD *v7; // rax\n  _QWORD *v8; // rcx\n  __int64 v9; // rcx\n  unsigned __int64 v10; // r15\n  __int64 v11; // rax\n  __int64 v12; // rdx\n  __int64 v13; // rax\n  __int64 v14; // r15\n  _QWORD *v15; // rax\n  __int64 **v16; // rcx\n  _QWORD *v17; // rcx\n  _DWORD v18[6]; // [rsp+28h] [rbp-58h] BYREF\n  _QWORD v19[2]; // [rsp+40h] [rbp-40h] BYREF\n  __int64 v20; // [rsp+50h] [rbp-30h] BYREF\n  __m256i v21; // [rsp+58h] [rbp-28h] BYREF\n  _QWORD *v22; // [rsp+78h] [rbp-8h] BYREF\n  __m256i v23; // [rsp+80h] [rbp+0h] BYREF\n  __int64 v24; // [rsp+A0h] [rbp+20h]\n\n  v24 = -2; /*0x14298af3b*/\n  v2 = *(_QWORD *)(a1 + 232); /*0x14298af46*/\n  if ( v2 && (*(unsigned int (__fastcall **)(__int64))(*(_QWORD *)v2 + 112LL))(v2) == 1 ) /*0x14298af66*/\n  {\n    memset(&v21, 0, sizeof(v21)); /*0x14298af73*/\n    v3 = (__int64 **)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14298af8a*/\n                       off_1538E3BF8[0],\n                       16);\n    if ( !v3 ) /*0x14298af93*/\n    {\n      sub_141320A60(16); /*0x14298b268*/\n      v3 = nullptr; /*0x14298b26d*/\n    }\n    v3[1] = nullptr; /*0x14298af99*/\n    v20 = (__int64)v3; /*0x14298afa1*/\n    *v3 = &v20; /*0x14298afa9*/\n    v4 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14298afc6*/\n                     off_1538E3BF8[0],\n                     16);\n    if ( !v4 ) /*0x14298afcc*/\n      sub_141320A60(16); /*0x14298b27a*/\n    v5 = (__int64 *)(a1 + 184); /*0x14298afd2*/\n    v4[1] = 0; /*0x14298afd9*/\n    *v4 = &v22; /*0x14298afe5*/\n    v22 = *(_QWORD **)(a1 + 184); /*0x14298afeb*/\n    v6 = v22; /*0x14298afe8*/\n    *(_QWORD *)(a1 + 184) = v4; /*0x14298afef*/\n    if ( !v6 || (*v6 = &v22, (v4 = (_QWORD *)*v5) != nullptr) ) /*0x14298affa*/\n      *v4 = v5; /*0x14298b002*/\n    v23 = *(__m256i *)(a1 + 192); /*0x14298b00c*/\n    *(_OWORD *)(a1 + 208) = 0; /*0x14298b029*/\n    *(_OWORD *)(a1 + 192) = 0; /*0x14298b030*/\n    if ( v5 != &v20 ) /*0x14298b03a*/\n    {\n      sub_1429AD9A0(a1 + 184); /*0x14298b03f*/\n      v7 = (_QWORD *)*v5; /*0x14298b044*/\n      v8 = (_QWORD *)v20; /*0x14298b047*/\n      *v5 = v20; /*0x14298b04b*/\n      v20 = (__int64)v7; /*0x14298b04e*/\n      if ( v8 ) /*0x14298b055*/\n      {\n        *v8 = v5; /*0x14298b057*/\n        v7 = (_QWORD *)v20; /*0x14298b05a*/\n      }\n      if ( v7 ) /*0x14298b065*/\n        *v7 = &v20; /*0x14298b067*/\n      *(__m256i *)(a1 + 192) = v21; /*0x14298b06e*/\n      memset(&v21, 0, sizeof(v21)); /*0x14298b092*/\n    }\n    sub_1429AD9A0(&v20); /*0x14298b09c*/\n    v9 = v20; /*0x14298b0a1*/\n    v20 = 0; /*0x14298b0a5*/\n    sub_1500BAE10(v9); /*0x14298b0b2*/\n    if ( v23.m256i_i64[3] ) /*0x14298b0c3*/\n    {\n      while ( 1 ) /*0x14298b0d6*/\n      {\n        v10 = sub_14007BE10(); /*0x14298b0d6*/\n        v11 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 232) + 168LL))(*(_QWORD *)(a1 + 232)); /*0x14298b0ea*/\n        v12 = *(_QWORD *)(v23.m256i_i64[0] + 8 * (v23.m256i_i64[2] & (v23.m256i_i64[1] - 1))); /*0x14298b100*/\n        if ( v10 < *(_QWORD *)(v12 + 16) + v11 ) /*0x14298b10e*/\n          break; /*0x14298b10e*/\n        sub_14007B630(v18, v12); /*0x14298b113*/\n        sub_14007B7D0(*(_QWORD *)(v23.m256i_i64[0] + 8 * (v23.m256i_i64[2] & (v23.m256i_i64[1] - 1)))); /*0x14298b12b*/\n        v13 = v23.m256i_i64[2] + 1; /*0x14298b134*/\n        if ( !--v23.m256i_i64[3] ) /*0x14298b13b*/\n          v13 = 0; /*0x14298b13b*/\n        v23.m256i_i64[2] = v13; /*0x14298b13f*/\n        v14 = *(_QWORD *)(a1 + 232); /*0x14298b143*/\n        sub_14007B600(&v20, v18); /*0x14298b150*/\n        v21.m256i_i8[16] = 1; /*0x14298b156*/\n        (*(void (__fastcall **)(__int64, __int64 *))(*(_QWORD *)v14 + 184LL))(v14, &v20); /*0x14298b16a*/\n        sub_14007B7D0(&v20); /*0x14298b174*/\n        sub_14007B7D0(v18); /*0x14298b17c*/\n        if ( !v23.m256i_i64[3] ) /*0x14298b186*/\n          goto LABEL_23; /*0x14298b186*/\n      }\n      v18[0] = *(_QWORD *)(v12 + 16); /*0x14298b18e*/\n      v20 = 1; /*0x14298b191*/\n      v21.m256i_i64[0] = (__int64)v18; /*0x14298b199*/\n      v19[0] = \"Send queue is full, will retry sending packet of size {}\"; /*0x14298b1a4*/\n      v19[1] = 56; /*0x14298b1a8*/\n      (*(void (__fastcall **)(__int64, __int64, _QWORD *, __int64 *))(*(_QWORD *)a1 + 64LL))(a1, 3, v19, &v20); /*0x14298b1c7*/\n    }\nLABEL_23:\n    if ( v5 != (__int64 *)&v22 ) /*0x14298b1d1*/\n    {\n      sub_1429AD9A0(a1 + 184); /*0x14298b1d6*/\n      v15 = (_QWORD *)*v5; /*0x14298b1db*/\n      v16 = (__int64 **)v22; /*0x14298b1de*/\n      *v5 = (__int64)v22; /*0x14298b1e2*/\n      v22 = v15; /*0x14298b1e5*/\n      if ( v16 ) /*0x14298b1ec*/\n      {\n        *v16 = v5; /*0x14298b1ee*/\n        v15 = v22; /*0x14298b1f1*/\n      }\n      if ( v15 ) /*0x14298b1f8*/\n        *v15 = &v22; /*0x14298b1fa*/\n      *(__m256i *)(a1 + 192) = v23; /*0x14298b201*/\n      memset(&v23, 0, sizeof(v23)); /*0x14298b229*/\n    }\n    sub_1429AD9A0(&v22); /*0x14298b230*/\n    v17 = v22; /*0x14298b235*/\n    v22 = nullptr; /*0x14298b239*/\n    sub_1500BAE10(v17); /*0x14298b246*/\n  }\n}",
  "refs": [
    {
      "addr": "0x1538e3bf8",
      "name": "off_1538E3BF8"
    },
    {
      "addr": "0x141320a60",
      "name": "sub_141320A60"
    },
    {
      "addr": "0x1429ad9a0",
      "name": "sub_1429AD9A0"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x14007be10",
      "name": "sub_14007BE10"
    },
    {
      "addr": "0x14007b630",
      "name": "sub_14007B630"
    },
    {
      "addr": "0x14007b7d0",
      "name": "sub_14007B7D0"
    },
    {
      "addr": "0x14007b600",
      "name": "sub_14007B600"
    },
    {
      "addr": "0x1507dddb2",
      "name": "aSendQueueIsFul",
      "string": "Send queue is full, will retry sending packet of size {}"
    }
  ]
}
```
