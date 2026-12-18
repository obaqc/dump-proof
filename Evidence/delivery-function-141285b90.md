# Login context allocation caller pseudocode

Windows Client 26.70.i64; session ab1c78d6; AMD64. Check truncation markers before use.

```json
{
  "addr": "0x141285B90",
  "code": "// Hidden C++ exception states: #wind=40\n__int64 *__fastcall sub_141285B90(__int64 *a1, __int64 a2, _QWORD *a3)\n{\n  _QWORD *v4; // rsi\n  _QWORD *v5; // rax\n  __int64 v6; // rcx\n  __int64 v7; // rcx\n  volatile signed __int32 *v8; // r14\n  __int64 v9; // rbx\n  volatile signed __int32 *v10; // r14\n  __int64 v11; // r14\n  __int64 v12; // rax\n  volatile signed __int32 *v13; // r14\n  __int64 v14; // rax\n  volatile signed __int32 *v15; // rbx\n  _BYTE *v16; // rax\n  volatile signed __int32 *v17; // rbx\n  __int64 v18; // rax\n  _BYTE *v19; // rax\n  _BYTE *v20; // rax\n  volatile signed __int32 *v21; // rdx\n  volatile signed __int32 *v22; // rcx\n  __int128 *v23; // r8\n  __int64 v24; // r14\n  __int64 v25; // rax\n  volatile signed __int32 *v26; // rbx\n  _BYTE *v27; // rax\n  __int64 v28; // rbx\n  char v29; // r14\n  char v30; // r15\n  __int64 v31; // rcx\n  signed __int32 v32; // eax\n  signed __int32 v33; // ett\n  volatile signed __int32 *v34; // r14\n  __int64 v35; // r8\n  __int64 v36; // r8\n  __int64 ... [71733 chars total]",
  "refs": [
    {
      "addr": "0x1539b4c90",
      "name": "qword_1539B4C90"
    },
    {
      "addr": "0x1539a8a98",
      "name": "qword_1539A8A98"
    },
    {
      "addr": "0x1539a8aa0",
      "name": "qword_1539A8AA0"
    },
    {
      "addr": "0x153959168",
      "name": "qword_153959168"
    },
    {
      "addr": "0x153959170",
      "name": "qword_153959170"
    },
    {
      "addr": "0x1479c4620",
      "name": "sub_1479C4620"
    },
    {
      "addr": "0x153a78b28",
      "name": "dword_153A78B28"
    },
    {
      "addr": "0x153958a68",
      "name": "qword_153958A68"
    },
    {
      "addr": "0x153958a70",
      "name": "qword_153958A70"
    },
    {
      "addr": "0x141207ab0",
      "name": "sub_141207AB0"
    }
  ]
}
```
