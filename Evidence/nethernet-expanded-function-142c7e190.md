# NetherNet function 0x142C7E190

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation; check important operations against assembly.

```json
{
  "addr": "0x142C7E190",
  "code": "// Hidden C++ exception states: #wind=3\nbool __fastcall sub_142C7E190(__int64 a1, __int64 a2, __int64 *a3, __int64 a4)\n{\n  char v5; // al\n  char v6; // di\n  __int64 *v7; // rcx\n  __int64 v8; // r10\n  int v9; // r11d\n  __int64 (__fastcall ***v10)(); // rcx\n  int v11; // esi\n  void (*v12)(void); // rax\n  _QWORD v14[2]; // [rsp+28h] [rbp-58h] BYREF\n  char v15; // [rsp+3Ch] [rbp-44h]\n  _QWORD v16[3]; // [rsp+40h] [rbp-40h] BYREF\n  void (__fastcall *v17)(_QWORD *); // [rsp+58h] [rbp-28h]\n  int v18; // [rsp+60h] [rbp-20h]\n  char v19; // [rsp+64h] [rbp-1Ch]\n  __int128 v20; // [rsp+68h] [rbp-18h]\n  __int64 v21; // [rsp+78h] [rbp-8h]\n  __int64 *v22; // [rsp+80h] [rbp+0h]\n  __int64 v23; // [rsp+88h] [rbp+8h]\n\n  v23 = -2; /*0x142c7e1a2*/\n  v5 = *((_BYTE *)a3 + 36); /*0x142c7e1ad*/\n  v6 = 4; /*0x142c7e1be*/\n  if ( v5 != 4 ) /*0x142c7e1c3*/\n    v6 = 3 * (v5 != 0); /*0x142c7e1c3*/\n  v7 = (__int64 *)*a3; /*0x142c7e1c6*/\n  v8 = a3[2]; /*0x142c7e1c9*/\n  v9 = *((_DWORD *)a3 + 8); /*0x142c7e1cd*/\n  v16[0] = 0; /*0x142c7e1d1*/\n  v16[2] = v8; /*0x142c7e1d9*/\n  v17 = nullptr; /*0x142c7e1dd*/\n  v18 = v9; /*0x142c7e1e5*/\n  v19 = v6; /*0x142c7e1e9*/\n  if ( v5 ) /*0x142c7e1ef*/\n  {\n    if ( v5 == 2 ) /*0x142c7e1f3*/\n      v7 = a3; /*0x142c7e1f3*/\n    v16[0] = v7; /*0x142c7e1f7*/\n  }\n  v20 = *(_OWORD *)(a3 + 5); /*0x142c7e200*/\n  v22 = a3; /*0x142c7e204*/\n  v21 = a3[7]; /*0x142c7e20c*/\n  v10 = &off_1503C2A60; /*0x142c7e21a*/\n  if ( *(_QWORD *)(a1 + 696) ) /*0x142c7e210*/\n    v10 = *(__int64 (__fastcall ****)())(a1 + 696); /*0x142c7e221*/\n  v14[0] = a1; /*0x142c7e225*/\n  v14[1] = a4; /*0x142c7e229*/\n  v15 = 0; /*0x142c7e22d*/\n  ((void (__fastcall *)(__int64 (__fastcall ***)(), __int64, _QWORD *, _QWORD *))(*v10)[8])(v10, a2, v16, v14); /*0x142c7e240*/\n  if ( v17 ) /*0x142c7e24e*/\n    v17(v16); /*0x142c7e254*/\n  v11 = *(_DWORD *)(a1 + 692); /*0x142c7e25b*/\n  v12 = (void (*)(void))v22[3]; /*0x142c7e265*/\n  if ( v12 ) /*0x142c7e26c*/\n    v12(); /*0x142c7e26e*/\n  return v11 == -1; /*0x142c7e27b*/\n}",
  "refs": [
    {
      "addr": "0x1503c2a60",
      "name": "off_1503C2A60"
    }
  ]
}
```
