# NetherNet function 0x142981DE0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x142981DE0",
  "code": "unsigned __int64 sub_142981DE0()\n{\n  __int64 v0; // r14\n  __int64 v1; // rdi\n  __int64 v2; // r12\n  __int64 v3; // r13\n  __int64 v4; // rbp\n  __int64 v5; // rbx\n  int v7; // [rsp+2Ch] [rbp-6Ch] BYREF\n  int *v8; // [rsp+30h] [rbp-68h] BYREF\n  __int64 v9; // [rsp+38h] [rbp-60h]\n  __int64 v10; // [rsp+40h] [rbp-58h]\n  _QWORD v11[10]; // [rsp+48h] [rbp-50h] BYREF\n\n  v11[0] = off_150373748; /*0x142981df7*/\n  sub_141DBE940(); /*0x142981dfc*/\n  v11[1] = off_1503737B0; /*0x142981e08*/\n  v7 = 0; /*0x142981e0d*/\n  v8 = &v7; /*0x142981e1a*/\n  v9 = 4; /*0x142981e1f*/\n  sub_141DC95F0(v11, &v8, 0); /*0x142981e38*/\n  v10 = HIBYTE(v7); /*0x142981e42*/\n  v7 = 0; /*0x142981e47*/\n  v8 = &v7; /*0x142981e4f*/\n  v9 = 4; /*0x142981e54*/\n  sub_141DC95F0(v11, &v8, 0); /*0x142981e68*/\n  v0 = HIBYTE(v7) << 8; /*0x142981e73*/\n  v7 = 0; /*0x142981e77*/\n  v8 = &v7; /*0x142981e7f*/\n  v9 = 4; /*0x142981e84*/\n  sub_141DC95F0(v11, &v8, 0); /*0x142981e98*/\n  v1 = HIBYTE(v7) << 16; /*0x142981ea2*/\n  v7 = 0; /*0x142981ea5*/\n  v8 = &v7; /*0x142981ead*/\n  v9 = 4; /*0x142981eb2*/\n  sub_141DC95F0(v11, &v8, 0); /*0x142981ec6*/\n  v2 = HIBYTE(v7) << 24; /*0x142981ed1*/\n  v7 = 0; /*0x142981ed5*/\n  v8 = &v7; /*0x142981edd*/\n  v9 = 4; /*0x142981ee2*/\n  sub_141DC95F0(v11, &v8, 0); /*0x142981ef6*/\n  v3 = HIBYTE(v7); /*0x142981efb*/\n  v7 = 0; /*0x142981f01*/\n  v8 = &v7; /*0x142981f09*/\n  v9 = 4; /*0x142981f0e*/\n  sub_141DC95F0(v11, &v8, 0); /*0x142981f22*/\n  v4 = HIBYTE(v7); /*0x142981f27*/\n  v7 = 0; /*0x142981f2c*/\n  v8 = &v7; /*0x142981f34*/\n  v9 = 4; /*0x142981f39*/\n  sub_141DC95F0(v11, &v8, 0); /*0x142981f4d*/\n  v5 = HIBYTE(v7); /*0x142981f52*/\n  v7 = 0; /*0x142981f57*/\n  v8 = &v7; /*0x142981f5f*/\n  v9 = 4; /*0x142981f64*/\n  sub_141DC95F0(v11, &v8, 0); /*0x142981f78*/\n  return v10 | v0 | v2 | ((unsigned __int64)HIBYTE(v7) << 56) | (v5 << 48) | (v4 << 40) | (v3 << 32) | v1; /*0x142981fac*/\n}",
  "refs": [
    {
      "addr": "0x150373748",
      "name": "off_150373748"
    },
    {
      "addr": "0x141dbe940",
      "name": "sub_141DBE940"
    },
    {
      "addr": "0x1503737b0",
      "name": "off_1503737B0"
    },
    {
      "addr": "0x141dc95f0",
      "name": "sub_141DC95F0"
    }
  ]
}
```
