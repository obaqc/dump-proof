# NetherNet function 0x14298ACD0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Recovered pseudocode; verify significant claims in assembly.

```json
{
  "addr": "0x14298ACD0",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_14298ACD0(__int64 a1)\n{\n  __int64 v2; // rcx\n  int v3; // eax\n  __int64 v4; // rdi\n  int v5; // ecx\n  __int64 v6; // rcx\n  unsigned int v7; // r14d\n  int v8; // ebx\n  __int64 v9; // rbx\n  __int64 v10; // rcx\n  __int128 v12; // [rsp+28h] [rbp-58h] BYREF\n  __int128 v13; // [rsp+38h] [rbp-48h] BYREF\n  __int128 v14; // [rsp+48h] [rbp-38h] BYREF\n  __int64 v15; // [rsp+58h] [rbp-28h]\n  __int128 v16; // [rsp+68h] [rbp-18h]\n  unsigned int v17; // [rsp+78h] [rbp-8h]\n  unsigned int v18; // [rsp+88h] [rbp+8h] BYREF\n  __int64 v19; // [rsp+90h] [rbp+10h]\n  unsigned __int64 v20; // [rsp+A8h] [rbp+28h]\n  int v21; // [rsp+B0h] [rbp+30h]\n  unsigned int v22; // [rsp+B4h] [rbp+34h]\n  _QWORD v23[2]; // [rsp+B8h] [rbp+38h] BYREF\n  const char *v24; // [rsp+C8h] [rbp+48h] BYREF\n  __int64 v25; // [rsp+D0h] [rbp+50h]\n  __int64 v26; // [rsp+D8h] [rbp+58h]\n\n  v26 = -2; /*0x14298ace5*/\n  v2 = *(_QWORD *)(a1 + 184); /*0x14298acf0*/\n  if ( v2 ) /*0x14298acfa*/\n    v3 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v2 + 112LL))(v2); /*0x14298ad03*/\n  else\n    v3 = 3; /*0x14298ad0b*/\n  v4 = a1 - 48; /*0x14298ad10*/\n  v5 = *(_DWORD *)(a1 + 176); /*0x14298ad14*/\n  *(_DWORD *)(a1 + 176) = v3; /*0x14298ad1a*/\n  if ( v3 == 3 && v5 != 3 )\n  {\n    v6 = *(_QWORD *)(a1 + 184); /*0x14298ad32*/\n    if ( v6 )\n    {\n      (*(void (__fastcall **)(__int64, unsigned int *))(*(_QWORD *)v6 + 120LL))(v6, &v18); /*0x14298ad49*/\n      if ( v18 )\n      {\n        v7 = v22; /*0x14298ad58*/\n        if ( v21 ^ 4 | v22 & 0x1FFFF ^ 0x1000C )\n        {\n          sub_14007BFB0(&v12); /*0x14298adcf*/\n          v9 = sub_14007BE50(&v18); /*0x14298addf*/\n          sub_14007BF90(&v13, v18); /*0x14298ade9*/\n          v14 = v13; /*0x14298ae02*/\n          v15 = v9; /*0x14298ae06*/\n          v16 = v12; /*0x14298ae0e*/\n          v17 = v7 & (unsigned __int16)((__int16)(v7 >> 1) >> 15); /*0x14298ae12*/\n          v23[0] = 7629; /*0x14298ae15*/\n          v23[1] = &v14; /*0x14298ae21*/\n          v24 = \"DataChannel closed unexpectedly! RTCErrorType: {}, Message: {}, RTCErrorDetailType: {}, SCTP code: {}\";\n          v25 = 101; /*0x14298ae30*/\n          (*(void (__fastcall **)(__int64, __int64, const char **, _QWORD *))(*(_QWORD *)v4 + 64LL))( /*0x14298ae4f*/\n            a1 - 48,\n            2,\n            &v24,\n            v23);\n        }\n        else\n        {\n          *(_QWORD *)&v14 = 0; /*0x14298ad74*/\n          *((_QWORD *)&v14 + 1) = v23; /*0x14298ad80*/\n          v24 = \"DataChannel was closed by remote peer\"; /*0x14298ad8b*/\n          v25 = 37; /*0x14298ad8f*/\n          (*(void (__fastcall **)(__int64, __int64, const char **, __int128 *))(*(_QWORD *)v4 + 64LL))( /*0x14298adae*/\n            a1 - 48,\n            4,\n            &v24,\n            &v14);\n        }\n        v8 = 32; /*0x14298ae56*/\n      }\n      else\n      {\n        v8 = 0; /*0x14298adc4*/\n      }\n      if ( v20 >= 0x10 ) /*0x14298ae63*/\n      {\n        v10 = v19; /*0x14298ae65*/\n        if ( v20 + 1 >= 0x1000 ) /*0x14298ae74*/\n        {\n          if ( (unsigned __int64)(v19 - 8 - *(_QWORD *)(v19 - 8)) >= 0x20 ) /*0x14298ae85*/\n            invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14298aeda*/\n          v10 = *(_QWORD *)(v19 - 8); /*0x14298ae8e*/\n        }\n        sub_1500BAE10(v10); /*0x14298ae91*/\n      }\n    }\n    else\n    {\n      v8 = 32; /*0x14298adba*/\n    }\n    LODWORD(v14) = v8; /*0x14298ae96*/\n    (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)(a1 + 8) + 16LL))(a1 + 8, &v14); /*0x14298aeac*/\n  }\n  return sub_14298AF20(v4); /*0x14298aeb5*/\n}",
  "refs": [
    {
      "addr": "0x14007bfb0",
      "name": "sub_14007BFB0"
    },
    {
      "addr": "0x14007be50",
      "name": "sub_14007BE50"
    },
    {
      "addr": "0x14007bf90",
      "name": "sub_14007BF90"
    },
    {
      "addr": "0x1507e00f0",
      "name": "aDatachannelClo",
      "string": "DataChannel closed unexpectedly! RTCErrorType: {}, Message: {}, RTCErrorDetailType: {}, SCTP code: {}"
    },
    {
      "addr": "0x15085449e",
      "name": "aDatachannelWas",
      "string": "DataChannel was closed by remote peer"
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
      "addr": "0x14298af20",
      "name": "sub_14298AF20"
    }
  ]
}
```
