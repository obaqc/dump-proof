# IDA function capture

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x141DCAFE0",
  "code": "int sub_141DCAFE0()\n{\n  char *v0; // rax\n\n  xmmword_1539C0818 = 0; /*0x141dcafe8*/\n  xmmword_1539C0808 = 0; /*0x141dcafef*/\n  v0 = (char *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))( /*0x141dcb009*/\n                 off_1538E3BF8[0],\n                 80);\n  if ( !v0 ) /*0x141dcb012*/\n  {\n    sub_141320A60(80); /*0x141dcb079*/\n    v0 = nullptr; /*0x141dcb07e*/\n  }\n  *(_QWORD *)&xmmword_1539C0808 = v0; /*0x141dcb014*/\n  *(_QWORD *)&xmmword_1539C0818 = 64; /*0x141dcb01b*/\n  *((_QWORD *)&xmmword_1539C0818 + 1) = 79; /*0x141dcb026*/\n  strcpy(v0, \"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/\"); /*0x141dcb059*/\n  return atexit(sub_141DC62D0); /*0x141dcb067*/\n}",
  "refs": [
    {
      "addr": "0x1539c0818",
      "name": "xmmword_1539C0818"
    },
    {
      "addr": "0x1539c0808",
      "name": "xmmword_1539C0808"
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
      "addr": "0x1500bae50",
      "name": "atexit"
    },
    {
      "addr": "0x141dc62d0",
      "name": "sub_141DC62D0"
    }
  ]
}
```
