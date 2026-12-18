# IDA function capture

Windows Client 26.70.i64; session ab1c78d6; AMD64.

```json
{
  "addr": "0x140E49430",
  "code": "__int64 __fastcall sub_140E49430(_QWORD *a1, __int64 a2, void *a3, size_t a4)\n{\n  char v9; // [rsp+2Fh] [rbp-79h] BYREF\n  int v10; // [rsp+30h] [rbp-78h] BYREF\n  __int64 (__fastcall ***v11)(); // [rsp+38h] [rbp-70h]\n  char v12; // [rsp+40h] [rbp-68h]\n  _BYTE v13[96]; // [rsp+48h] [rbp-60h] BYREF\n\n  if ( (*(__int64 (__fastcall **)(_QWORD *))(*a1 + 80LL))(a1) < a4 ) /*0x140e49458*/\n  {\n    v10 = 104; /*0x140e4949f*/\n    v11 = &off_1502723F0; /*0x140e494ae*/\n    v12 = 1; /*0x140e494b3*/\n    sub_140E494F0(v13, &v10, &v9); /*0x140e494ca*/\n    sub_1408AF940(a2, v13); /*0x140e494d5*/\n  }\n  else\n  {\n    memcpy(a3, (const void *)(a1[1] + a1[2]), a4); /*0x140e49468*/\n    a1[1] += a4; /*0x140e4946d*/\n    *(_OWORD *)(a2 + 48) = 0; /*0x140e49474*/\n    *(_OWORD *)(a2 + 32) = 0; /*0x140e49478*/\n    *(_OWORD *)(a2 + 16) = 0; /*0x140e4947c*/\n    *(_OWORD *)a2 = 0; /*0x140e49480*/\n    *(_QWORD *)(a2 + 64) = 0; /*0x140e49483*/\n    *(_BYTE *)(a2 + 64) = 1; /*0x140e4948b*/\n  }\n  return a2; /*0x140e49492*/\n}",
  "refs": [
    {
      "addr": "0x1502723f0",
      "name": "off_1502723F0"
    },
    {
      "addr": "0x140e494f0",
      "name": "sub_140E494F0"
    },
    {
      "addr": "0x1408af940",
      "name": "sub_1408AF940"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    }
  ]
}
```
