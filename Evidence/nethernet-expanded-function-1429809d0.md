# NetherNet function 0x1429809D0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429809D0",
  "code": "// Hidden C++ exception states: #wind=6\nvoid __fastcall sub_1429809D0(__int64 a1, __int64 a2)\n{\n  _QWORD *v4; // r15\n  int v5; // eax\n  _QWORD *v6; // rbx\n  __int64 (__fastcall **v7)(); // r14\n  __int128 *v8; // rbx\n  __int64 v9; // rcx\n  __int64 v10; // rcx\n  __int128 *v11; // rax\n  __int128 v12; // xmm1\n  __int128 v13; // xmm2\n  __int64 v14; // rcx\n  __int128 *v15; // rdx\n  __int128 *v16; // rcx\n  unsigned __int64 v17; // rax\n  __int64 v18; // rcx\n  _BYTE *v19; // rax\n  __int64 v20; // rax\n  __int64 v21; // rcx\n  __int64 v22; // rcx\n  _OWORD v23[2]; // [rsp+30h] [rbp-50h] BYREF\n  __int128 v24; // [rsp+50h] [rbp-30h] BYREF\n  __int64 v25; // [rsp+60h] [rbp-20h]\n  _QWORD v26[2]; // [rsp+68h] [rbp-18h] BYREF\n  _QWORD v27[3]; // [rsp+78h] [rbp-8h] BYREF\n  unsigned __int64 v28; // [rsp+90h] [rbp+10h]\n  const char *v29; // [rsp+B8h] [rbp+38h] BYREF\n  __int64 v30; // [rsp+C0h] [rbp+40h]\n  __int64 (__fastcall ***v31)(); // [rsp+C8h] [rbp+48h]\n  __int64 (__fastcall **v32)(); // [rsp+D0h] [rbp+50h] BYREF\n  __int128 v33; // [rsp+D8h] [rbp+58h] BYREF\n  __int64 v34; // [rsp+E8h] [rbp+68h]\n  unsigned __int64 v35; // [rsp+F0h] [rbp+70h]\n  __int128 *v36; // [rsp+F8h] [rbp+78h]\n  __int128 v37; // [rsp+100h] [rbp+80h]\n  char v38; // [rsp+110h] [rbp+90h]\n  __int128 *v39; // [rsp+118h] [rbp+98h]\n  __int128 v40; // [rsp+120h] [rbp+A0h] BYREF\n  __int128 v41; // [rsp+130h] [rbp+B0h]\n  __int128 v42; // [rsp+140h] [rbp+C0h] BYREF\n  __int128 v43; // [rsp+150h] [rbp+D0h]\n  __int64 v44; // [rsp+160h] [rbp+E0h]\n\n  v44 = -2; /*0x1429809e7*/\n  if ( *(_QWORD *)(a1 + 16) ) /*0x1429809f2*/\n  {\n    v4 = (_QWORD *)(a1 + 24); /*0x142980a03*/\n    v5 = *(unsigned __int8 *)(a1 + 40); /*0x142980a07*/\n    if ( *(_BYTE *)(a2 + 16) != (_BYTE)v5 ) /*0x142980a0e*/\n      goto LABEL_10; /*0x142980a0e*/\n    if ( *(unsigned __int8 *)(a1 + 40) <= 1u ) /*0x142980a13*/\n    {\n      if ( !*(_BYTE *)(a1 + 40) || *(_QWORD *)a2 == *v4 ) /*0x142980a23*/\n        return; /*0x142980a23*/\nLABEL_10:\n      v6 = v27; /*0x142980a4a*/\n      sub_14296A6A0(a2, v27); /*0x142980a54*/\n      v7 = (__int64 (__fastcall **)())&v42; /*0x142980a5d*/\n      sub_14006FCF0(*(void **)(a2 + 24), &v42); /*0x142980a67*/\n      if ( *((_QWORD *)&v43 + 1) >= 0x10u ) /*0x142980a7c*/\n        v7 = (__int64 (__fastcall **)())v42; /*0x142980a7e*/\n      v32 = v7; /*0x142980a89*/\n      *(_QWORD *)&v33 = v43; /*0x142980a8d*/\n      if ( v28 >= 0x10 ) /*0x142980a9a*/\n        v6 = (_QWORD *)v27[0]; /*0x142980a9c*/\n      *((_QWORD *)&v33 + 1) = v6; /*0x142980aa0*/\n      v34 = v27[2]; /*0x142980aa4*/\n      *(_QWORD *)&v40 = 221; /*0x142980aa8*/\n      *((_QWORD *)&v40 + 1) = &v32; /*0x142980ab7*/\n      v29 = \"Received discovery request from \\\"{}\\\" with network id \\\"{}\\\"\"; /*0x142980ac5*/\n      v30 = 57; /*0x142980ac9*/\n      v8 = &v40; /*0x142980adc*/\n      (*(void (__fastcall **)(__int64, __int64, const char **, __int128 *))(*(_QWORD *)(a1 - 64) + 64LL))( /*0x142980aeb*/\n        a1 - 64,\n        5,\n        &v29,\n        &v40);\n      if ( *((_QWORD *)&v43 + 1) >= 0x10u ) /*0x142980afd*/\n      {\n        v9 = v42; /*0x142980aff*/\n        if ( (unsigned __int64)(*((_QWORD *)&v43 + 1) + 1LL) >= 0x1000 ) /*0x142980b11*/\n        {\n          if ( (unsigned __int64)(v42 - 8 - *(_QWORD *)(v42 - 8)) >= 0x20 ) /*0x142980b22*/\n            goto LABEL_58; /*0x142980b22*/\n          v9 = *(_QWORD *)(v42 - 8); /*0x142980b2f*/\n        }\n        sub_1500BAE10(v9); /*0x142980b32*/\n      }\n      if ( v28 >= 0x10 ) /*0x142980b3f*/\n      {\n        v10 = v27[0]; /*0x142980b41*/\n        if ( v28 + 1 >= 0x1000 ) /*0x142980b50*/\n        {\n          if ( (unsigned __int64)(v27[0] - 8LL - *(_QWORD *)(v27[0] - 8LL)) >= 0x20 ) /*0x142980b61*/\n            goto LABEL_58; /*0x142980b61*/\n          v10 = *(_QWORD *)(v27[0] - 8LL); /*0x142980b6e*/\n        }\n        sub_1500BAE10(v10); /*0x142980b71*/\n      }\n      v33 = 0; /*0x142980b7d*/\n      v34 = 0; /*0x142980b81*/\n      v35 = 15; /*0x142980b89*/\n      v36 = &v33; /*0x142980b91*/\n      v37 = 0; /*0x142980b95*/\n      v38 = 0; /*0x142980b9c*/\n      v32 = &off_15031CD20; /*0x142980baa*/\n      v39 = &v33; /*0x142980bae*/\n      LOWORD(v30) = 0; /*0x142980bb5*/\n      v29 = (const char *)off_1503C2420; /*0x142980bc2*/\n      v31 = &v32; /*0x142980bc6*/\n      (*(void (__fastcall **)(_QWORD, _QWORD *))(**(_QWORD **)(a1 + 16) + 64LL))(*(_QWORD *)(a1 + 16), v27); /*0x142980bd9*/\n      if ( v27[0] ) /*0x142980be7*/\n      {\n        LOBYTE(v42) = -1; /*0x142980bed*/\n        if ( (*(unsigned __int8 (__fastcall **)(_QWORD *, const char **, __int128 *))(v27[0] + 16LL))(v27, &v29, &v42) ) /*0x142980c07*/\n        {\n          v40 = 0; /*0x142980c19*/\n          *(_QWORD *)&v41 = 0; /*0x142980c20*/\n          *((_QWORD *)&v41 + 1) = 15; /*0x142980c2b*/\n          v11 = v39; /*0x142980c36*/\n          if ( &v40 != v39 ) /*0x142980c40*/\n          {\n            v12 = v41; /*0x142980c49*/\n            v43 = v41; /*0x142980c50*/\n            v42 = v40; /*0x142980c57*/\n            v13 = *v39; /*0x142980c5e*/\n            v41 = v39[1]; /*0x142980c65*/\n            v40 = v13; /*0x142980c6c*/\n            *v39 = v42; /*0x142980c73*/\n            v11[1] = v12; /*0x142980c76*/\n            v11 = v39; /*0x142980c7a*/\n          }\n          v14 = *((_QWORD *)v11 + 2); /*0x142980c81*/\n          v15 = v11; /*0x142980c8a*/\n          if ( *((_QWORD *)v11 + 3) >= 0x10u ) /*0x142980c8d*/\n            v15 = *(__int128 **)v11; /*0x142980c8f*/\n          v36 = v15; /*0x142980c92*/\n          *(_QWORD *)&v37 = v14; /*0x142980c96*/\n          *((_QWORD *)v11 + 2) = 0; /*0x142980c9d*/\n          if ( *((_QWORD *)v11 + 3) >= 0x10u ) /*0x142980caa*/\n            v11 = *(__int128 **)v11; /*0x142980cac*/\n          *(_BYTE *)v11 = 0; /*0x142980caf*/\n          v16 = v39; /*0x142980cb2*/\n          v17 = *((_QWORD *)v39 + 2); /*0x142980cb9*/\n          if ( *((_QWORD *)v39 + 3) >= 0x10u ) /*0x142980cc2*/\n            v16 = *(__int128 **)v39; /*0x142980cc4*/\n          v36 = v16; /*0x142980cc7*/\n          v37 = v17; /*0x142980ccb*/\n          if ( *((_QWORD *)&v41 + 1) >= 0x10u ) /*0x142980cec*/\n            v8 = (__int128 *)v40; /*0x142980cee*/\n          v26[0] = v8; /*0x142980cf5*/\n          v26[1] = v41; /*0x142980cf9*/\n          sub_140D14470(&v42, v26); /*0x142980d08*/\n          if ( *((_QWORD *)&v41 + 1) >= 0x10u ) /*0x142980d19*/\n          {\n            v18 = v40; /*0x142980d1b*/\n            if ( (unsigned __int64)(*((_QWORD *)&v41 + 1) + 1LL) >= 0x1000 ) /*0x142980d2d*/\n            {\n              if ( (unsigned __int64)(v40 - 8 - *(_QWORD *)(v40 - 8)) >= 0x20 ) /*0x142980d3e*/\n                goto LABEL_58; /*0x142980d3e*/\n              v18 = *(_QWORD *)(v40 - 8); /*0x142980d4b*/\n            }\n            sub_1500BAE10(v18); /*0x142980d4e*/\n          }\n          v19 = *(_BYTE **)(a1 - 40); /*0x142980d53*/\n          if ( !v19 ) /*0x142980d5a*/\n          {\n            *(_DWORD *)qword_1539D6490 = -559038242; /*0x142980d63*/\n            v19 = *(_BYTE **)(a1 - 40); /*0x142980d69*/\n          }\n          if ( !*v19 ) /*0x142980d6d*/\n            *(_DWORD *)qword_1539D6498 = -559038242; /*0x142980d79*/\n          v20 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 - 24) + 32LL))(*(_QWORD *)(a1 - 24)); /*0x142980d8a*/\n          v23[1] = v43; /*0x142980d9f*/\n          v23[0] = v42; /*0x142980da3*/\n          *(_QWORD *)&v43 = 0; /*0x142980da7*/\n          *((_QWORD *)&v43 + 1) = 15; /*0x142980db2*/\n          LOBYTE(v42) = 0; /*0x142980dbd*/\n          v24 = *(_OWORD *)v4; /*0x142980dc8*/\n          v25 = v4[2]; /*0x142980dd0*/\n          (*(void (__fastcall **)(__int64, _QWORD, __int128 *, _OWORD *))(*(_QWORD *)v20 + 48LL))( /*0x142980ded*/\n            v20,\n            *(_QWORD *)(a2 + 24),\n            &v24,\n            v23);\n          if ( *((_QWORD *)&v43 + 1) >= 0x10u ) /*0x142980dff*/\n          {\n            v21 = v42; /*0x142980e01*/\n            if ( (unsigned __int64)(*((_QWORD *)&v43 + 1) + 1LL) >= 0x1000 ) /*0x142980e13*/\n            {\n              if ( (unsigned __int64)(v42 - 8 - *(_QWORD *)(v42 - 8)) >= 0x20 ) /*0x142980e24*/\n                goto LABEL_58; /*0x142980e24*/\n              v21 = *(_QWORD *)(v42 - 8); /*0x142980e2d*/\n            }\n            sub_1500BAE10(v21); /*0x142980e30*/\n          }\n        }\n        if ( v27[0] ) /*0x142980e3c*/\n          (*(void (__fastcall **)(_QWORD *))(v27[0] + 8LL))(v27); /*0x142980e46*/\n      }\n      v32 = &off_150286938; /*0x142980e53*/\n      if ( v35 < 0x10 ) /*0x142980e5f*/\n        return; /*0x142980e5f*/\n      v22 = v33; /*0x142980e61*/\n      if ( v35 + 1 < 0x1000 ) /*0x142980e70*/\n        goto LABEL_56; /*0x142980e70*/\n      if ( (unsigned __int64)(v33 - 8 - *(_QWORD *)(v33 - 8)) < 0x20 ) /*0x142980e81*/\n      {\n        v22 = *(_QWORD *)(v33 - 8); /*0x142980e8a*/\nLABEL_56:\n        sub_1500BAE10(v22); /*0x142980e8d*/\n        return; /*0x142980e8d*/\n      }\nLABEL_58:\n      invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x142980ea3*/\n    }\n    if ( v5 == 2 && (*(_QWORD *)a2 != *(_QWORD *)(a1 + 24) || *(_QWORD *)(a2 + 8) != *(_QWORD *)(a1 + 32)) ) /*0x142980a44*/\n      goto LABEL_10; /*0x142980a44*/\n  }\n}",
  "refs": [
    {
      "addr": "0x14296a6a0",
      "name": "sub_14296A6A0"
    },
    {
      "addr": "0x14006fcf0",
      "name": "sub_14006FCF0"
    },
    {
      "addr": "0x150ba8c7a",
      "name": "aReceivedDiscov",
      "string": "Received discovery request from \"{}\" with network id \"{}\""
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x15031cd20",
      "name": "off_15031CD20"
    },
    {
      "addr": "0x1503c2420",
      "name": "off_1503C2420"
    },
    {
      "addr": "0x140d14470",
      "name": "sub_140D14470"
    },
    {
      "addr": "0x1539d6490",
      "name": "qword_1539D6490"
    },
    {
      "addr": "0x1539d6498",
      "name": "qword_1539D6498"
    },
    {
      "addr": "0x150286938",
      "name": "off_150286938"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    }
  ]
}
```
