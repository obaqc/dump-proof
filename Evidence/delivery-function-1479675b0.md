# Provider member investigation

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x1479675B0",
  "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_1479675B0(__int64 a1)\n{\n  __int64 result; // rax\n  _QWORD *v3; // r10\n  __int64 v4; // r8\n  __int64 v5; // r9\n  __int64 v6; // r8\n  _QWORD *v7; // rdx\n  unsigned __int64 v8; // r9\n  __int64 v9; // r10\n  __int64 v10; // r9\n  unsigned int v11; // r8d\n  __int64 v12; // rcx\n  unsigned int v13; // ebx\n  _BYTE *v14; // rax\n  __int64 v15; // rsi\n  __int64 v16; // rdi\n  __int64 v17; // rax\n  _QWORD *v18; // rsi\n  volatile signed __int32 *v19; // rdi\n  volatile signed __int32 *v20; // rdi\n  volatile signed __int32 *v21; // rdi\n  volatile signed __int32 *v22; // rsi\n  volatile signed __int32 *v23; // rsi\n  __int128 v24; // [rsp+28h] [rbp-28h] BYREF\n  __int64 v25; // [rsp+38h] [rbp-18h]\n  char v26; // [rsp+40h] [rbp-10h]\n  __int64 v27; // [rsp+48h] [rbp-8h]\n\n  v27 = -2; /*0x1479675bf*/\n  result = *(_QWORD *)(a1 + 504); /*0x1479675c7*/\n  if ( !result ) /*0x1479675d1*/\n  {\n    sub_1416DE670(&v24, a1 + 632); /*0x1479675e5*/\n    if ( v26 ) /*0x1479675ee*/\n    {\n      v3 = (_QWORD *)(*(_QWORD *)(*((_QWORD *)&v24 + 1) + 72LL) /*0x14796760f*/\n                    + 8LL\n                    * ((((*(_DWORD *)(*((_QWORD *)&v24 + 1) + 80LL)\n                        - (unsigned int)*(_QWORD *)(*((_QWORD *)&v24 + 1) + 72LL)) >> 3)\n                      - 1)\n                     & 0xB845379));\n      v4 = *(_QWORD *)(*((_QWORD *)&v24 + 1) + 104LL); /*0x147967613*/\n      while ( *v3 != -1 ) /*0x147967627*/\n      {\n        v5 = 32LL * *v3; /*0x14796762d*/\n        v3 = (_QWORD *)(v4 + v5); /*0x147967631*/\n        if ( *(_DWORD *)(v4 + v5 + 8) == 193221497 ) /*0x14796763e*/\n        {\n          v6 = v5 + v4; /*0x147967640*/\n          if ( *(_QWORD *)(*((_QWORD *)&v24 + 1) + 112LL) == v6 ) /*0x147967647*/\n            return 0; /*0x147967647*/\n          v7 = *(_QWORD **)(v6 + 16); /*0x14796764d*/\n          if ( !v7 ) /*0x147967654*/\n            return 0; /*0x147967654*/\n          v8 = ((unsigned int)v25 & 0x3FFFF) >> 11; /*0x147967667*/\n          v9 = v7[1]; /*0x14796766b*/\n          if ( v8 >= (v7[2] - v9) >> 3 ) /*0x14796767d*/\n            return 0; /*0x14796767d*/\n          v10 = *(_QWORD *)(v9 + 8 * v8); /*0x147967683*/\n          if ( !v10 ) /*0x14796768a*/\n            return 0; /*0x14796768a*/\n          v11 = *(_DWORD *)(v10 + 4 * (v25 & 0x7FF)); /*0x14796769d*/\n          if ( (unsigned __int64)(v11 ^ v25 & 0xFFFC0000) >= 0x3FFFF ) /*0x1479676aa*/\n            return 0; /*0x1479676aa*/\n          v12 = *(_QWORD *)(v7[10] + ((v11 >> 4) & 0x3FF8)); /*0x1479676c0*/\n          if ( !v12 ) /*0x1479676c7*/\n            return 0; /*0x1479676c7*/\n          v13 = *(unsigned __int8 *)(v12 + 592LL * (v11 & 0x7F) + 176); /*0x1479676df*/\n          (*(void (__fastcall **)(_QWORD, __int128 *))(**(_QWORD **)(a1 + 464) + 672LL))(*(_QWORD *)(a1 + 464), &v24); /*0x1479676fc*/\n          v14 = (_BYTE *)v24; /*0x147967702*/\n          if ( !(_QWORD)v24 ) /*0x147967709*/\n          {\n            *(_DWORD *)qword_153959108 = -559038242; /*0x147967712*/\n            v14 = (_BYTE *)v24; /*0x147967718*/\n          }\n          if ( !*v14 ) /*0x14796771c*/\n            *(_DWORD *)qword_153959110 = -559038242; /*0x147967728*/\n          v15 = v25; /*0x14796772e*/\n          v16 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x14796774c*/\n                  off_1538E3BF8[0],\n                  128);\n          if ( !v16 ) /*0x147967752*/\n            sub_141320A60(128); /*0x1479678d7*/\n          sub_1461DF480(v16, v15 + 104, v13); /*0x147967769*/\n          v17 = a1; /*0x14796776f*/\n          v18 = *(_QWORD **)(a1 + 504); /*0x147967772*/\n          *(_QWORD *)(a1 + 504) = v16; /*0x14796777d*/\n          if ( v18 ) /*0x147967787*/\n          {\n            v19 = (volatile signed __int32 *)v18[15]; /*0x14796778d*/\n            if ( v19 ) /*0x147967794*/\n            {\n              if ( !_InterlockedDecrement(v19 + 2) ) /*0x147967796*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v19)(v19); /*0x1479677a5*/\n                if ( !_InterlockedDecrement(v19 + 3) ) /*0x1479677ab*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v19 + 8LL))(v19); /*0x1479677bb*/\n              }\n            }\n            v20 = (volatile signed __int32 *)v18[4]; /*0x1479677c1*/\n            if ( v20 ) /*0x1479677c8*/\n            {\n              if ( !_InterlockedDecrement(v20 + 2) ) /*0x1479677ca*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v20)(v20); /*0x1479677d9*/\n                if ( !_InterlockedDecrement(v20 + 3) ) /*0x1479677df*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v20 + 8LL))(v20); /*0x1479677ef*/\n              }\n            }\n            v21 = (volatile signed __int32 *)v18[1]; /*0x1479677f5*/\n            if ( v21 ) /*0x1479677fc*/\n            {\n              if ( !_InterlockedDecrement(v21 + 2) ) /*0x1479677fe*/\n              {\n                (**(void (__fastcall ***)(volatile signed __int32 *))v21)(v21); /*0x14796780d*/\n                if ( !_InterlockedDecrement(v21 + 3) ) /*0x147967813*/\n                  (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v21 + 8LL))(v21); /*0x147967823*/\n              }\n            }\n            sub_1500BAE10(v18); /*0x147967831*/\n            v17 = a1; /*0x147967836*/\n          }\n          v22 = *((volatile signed __int32 **)&v24 + 1); /*0x14796783c*/\n          v24 = 0; /*0x147967840*/\n          if ( v22 ) /*0x147967847*/\n          {\n            if ( !_InterlockedDecrement(v22 + 2) ) /*0x147967849*/\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v22)(v22); /*0x147967858*/\n              v17 = a1; /*0x14796785e*/\n              if ( !_InterlockedDecrement(v22 + 3) ) /*0x147967861*/\n              {\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v22 + 8LL))(v22); /*0x147967871*/\n                v17 = a1; /*0x147967877*/\n              }\n            }\n            v23 = *((volatile signed __int32 **)&v24 + 1); /*0x14796787a*/\n            v25 = 0; /*0x14796787e*/\n            if ( *((_QWORD *)&v24 + 1) /*0x14796788b*/\n              && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v24 + 1) + 8LL)) )\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v23)(v23); /*0x14796789a*/\n              v17 = a1; /*0x1479678a0*/\n              if ( !_InterlockedDecrement(v23 + 3) ) /*0x1479678a3*/\n              {\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v23 + 8LL))(v23); /*0x1479678b3*/\n                v17 = a1; /*0x1479678b9*/\n              }\n            }\n          }\n          return *(_QWORD *)(v17 + 504); /*0x1479678c3*/\n        }\n      }\n    }\n    return 0; /*0x1479678c5*/\n  }\n  return result; /*0x1479678c7*/\n}",
  "refs": [
    {
      "addr": "0x1416de670",
      "name": "sub_1416DE670"
    },
    {
      "addr": "0x153959108",
      "name": "qword_153959108"
    },
    {
      "addr": "0x153959110",
      "name": "qword_153959110"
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
      "addr": "0x1461df480",
      "name": "sub_1461DF480"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    }
  ]
}
```
