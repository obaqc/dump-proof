# Sender constructor investigation

Windows Client 26.70.i64; session ab1c78d6; AMD64. Assembly intentionally bounded; pseudocode may be truncated.

```json
{
  "addr": "0x142AF68D0",
  "code": "// Hidden C++ exception states: #wind=307\n__int64 __fastcall sub_142AF68D0(__int64 a1, __int64 a2)\n{\n  __int64 v4; // rax\n  __int64 v5; // r8\n  __int64 v6; // rax\n  __int64 (__fastcall *v7)(); // rax\n  const __m128i *v8; // rcx\n  __int64 (__fastcall **v9)(); // rdx\n  __int64 v10; // rdi\n  __int64 (__fastcall ***v11)(); // rax\n  __int64 (__fastcall ***v12)(); // rbx\n  __int64 (__fastcall **v13)(); // rdi\n  __int64 v14; // rdi\n  __int64 (__fastcall **v15)(); // rdx\n  __int64 v16; // rcx\n  __int64 v17; // rax\n  __int64 v18; // rax\n  __int64 (__fastcall *v19)(); // rax\n  _BYTE *v20; // rax\n  __int64 v21; // rcx\n  bool v22; // zf\n  _QWORD *v23; // rdi\n  __int64 v24; // rax\n  _QWORD *v25; // rcx\n  _QWORD *v26; // rbx\n  __int64 v27; // rcx\n  unsigned __int64 v28; // rdx\n  __int64 v29; // rcx\n  __int64 v30; // rax\n  __int64 v31; // rcx\n  __int64 (__fastcall ***v32)(); // rsi\n  __int64 (__fastcall ***v33)(); // rsi\n  _QWORD *v34; // rdi\n  __int64 v35; // rax\n  RTL_SRWLOCK *v36; // rdi\n  _OWORD ... [371431 chars total]",
  "refs": [
    {
      "addr": "0x150270bf0",
      "name": "off_150270BF0"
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
      "addr": "0x150270c00",
      "name": "off_150270C00"
    },
    {
      "addr": "0x1503b94a0",
      "name": "off_1503B94A0"
    },
    {
      "addr": "0x1503ba180",
      "name": "off_1503BA180"
    },
    {
      "addr": "0x1503ba1d0",
      "name": "off_1503BA1D0"
    },
    {
      "addr": "0x141a63320",
      "name": "sub_141A63320"
    },
    {
      "addr": "0x141bff680",
      "name": "sub_141BFF680"
    },
    {
      "addr": "0x1406e4a40",
      "name": "sub_1406E4A40"
    }
  ]
}
```
