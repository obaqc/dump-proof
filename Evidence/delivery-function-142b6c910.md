# Packetization diagnostic caller

Windows Client 26.70.i64; AMD64; session ab1c78d6. Check truncation markers.

```json
{
  "addr": "0x142B6C910",
  "code": "// Absent C++ exception handlers: #catch=1 (pre-9.0 IDB)\n// Hidden C++ exception states: #wind=22 #try_helpers=1\nint __fastcall sub_142B6C910(__int64 *a1, __m128i *a2)\n{\n  __int64 v3; // r15\n  struct _Mtx_internal_imp_t *v4; // rsi\n  __int64 perf_frequency; // rbx\n  __int64 perf_counter; // rax\n  __int64 v7; // rdx\n  __int64 v8; // rax\n  __int64 v9; // rdx\n  __int64 v10; // rt2\n  __int64 v11; // rcx\n  __int64 v12; // rax\n  __int64 v13; // rdx\n  __int64 v14; // rax\n  __m128i *v15; // rbx\n  __int64 v16; // rax\n  char *v17; // rdi\n  __int64 v18; // rax\n  __int64 v19; // rcx\n  unsigned __int64 v20; // r8\n  unsigned __int64 v21; // rdx\n  __int64 v22; // rdi\n  __int64 v23; // rax\n  __int64 v24; // rdx\n  __int64 v25; // kr10_8\n  __int64 v26; // rax\n  __int64 v27; // rdx\n  __int64 v28; // rdx\n  __int64 v29; // rcx\n  __int64 v30; // rax\n  void *v31; // rdi\n  __int64 v32; // rdx\n  __int64 v33; // rcx\n  __int64 v34; // r8\n  __int64 v35; // rax\n  unsigned __int64 v36; // rax\n  volatile signed __in... [74823 chars total]",
  "refs": [
    {
      "addr": "0x1500caa90",
      "name": "?_Throw_Cpp_error@std@@YAXH@Z"
    },
    {
      "addr": "0x1500caa80",
      "name": "_Mtx_lock"
    },
    {
      "addr": "0x1500ca9b0",
      "name": "_Query_perf_frequency"
    },
    {
      "addr": "0x1500ca9c0",
      "name": "_Query_perf_counter"
    },
    {
      "addr": "0x1431b5630",
      "name": "sub_1431B5630"
    },
    {
      "addr": "0x1500cbf30",
      "name": "memcpy"
    },
    {
      "addr": "0x142b8cf80",
      "name": "sub_142B8CF80"
    },
    {
      "addr": "0x1500bae10",
      "name": "sub_1500BAE10"
    },
    {
      "addr": "0x1539af368",
      "name": "xmmword_1539AF368"
    },
    {
      "addr": "0x141e69510",
      "name": "sub_141E69510"
    }
  ]
}
```
