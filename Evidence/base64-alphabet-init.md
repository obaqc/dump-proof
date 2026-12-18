# Base64 alphabet initialization

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x141DC62D0",
  "code": "void __fastcall sub_141DC62D0()\n{\n  __int64 v0; // rcx\n\n  if ( *((_QWORD *)&xmmword_1539C0818 + 1) >= 0x10u ) /*0x141dc62df*/\n  {\n    v0 = xmmword_1539C0808; /*0x141dc62e1*/\n    if ( (unsigned __int64)(*((_QWORD *)&xmmword_1539C0818 + 1) + 1LL) >= 0x1000 ) /*0x141dc62f3*/\n    {\n      if ( (unsigned __int64)(xmmword_1539C0808 - 8 - *(_QWORD *)(xmmword_1539C0808 - 8)) >= 0x20 ) /*0x141dc6304*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x141dc634a*/\n      v0 = *(_QWORD *)(xmmword_1539C0808 - 8); /*0x141dc630d*/\n    }\n    sub_1500BAE10(v0); /*0x141dc6310*/\n  }\n  *(_QWORD *)&xmmword_1539C0818 = 0; /*0x141dc6315*/\n  *((_QWORD *)&xmmword_1539C0818 + 1) = 15; /*0x141dc6320*/\n  LOBYTE(xmmword_1539C0808) = 0; /*0x141dc632b*/\n}",
  "refs": [
    {
      "addr": "0x1539c0808",
      "name": "xmmword_1539C0808"
    },
    {
      "addr": "0x150cce8d0",
      "name": "_invoke_watson"
    },
    {
      "addr": "0x1539c0818",
      "name": "xmmword_1539C0818"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    }
  ]
}
```
