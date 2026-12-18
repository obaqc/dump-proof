# NetherNet function 0x1429637E0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x1429637E0",
  "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_1429637E0(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int64 v6; // rcx\n  _BYTE v8[16]; // [rsp+28h] [rbp-38h] BYREF\n  __int128 v9; // [rsp+38h] [rbp-28h]\n  __int64 v10; // [rsp+48h] [rbp-18h]\n  char v11; // [rsp+57h] [rbp-9h] BYREF\n  __int64 v12; // [rsp+58h] [rbp-8h]\n\n  v12 = -2; /*0x1429637ef*/\n  (*(void (__fastcall **)(_QWORD, __int64, _BYTE *))(a2 + 16))(0, a2, v8); /*0x14296380d*/\n  v9 = *(_OWORD *)(a2 + 16); /*0x142963818*/\n  *(_QWORD *)(a2 + 16) = nullsub_1; /*0x142963823*/\n  v10 = a2; /*0x142963827*/\n  *(_QWORD *)(a2 + 24) = 0; /*0x14296382b*/\n  (*(void (__fastcall **)(__int64, _BYTE *, char *, __int64))(*(_QWORD *)a1 + 8LL))(a1, v8, &v11, a3); /*0x142963847*/\n  LOBYTE(v6) = 1; /*0x142963856*/\n  return (*(__int64 (__fastcall **)(__int64, __int64, __int64))(v10 + 16))(v6, v10, v10); /*0x142963862*/\n}",
  "refs": [
    {
      "addr": "0x140001290",
      "name": "nullsub_1"
    }
  ]
}
```
