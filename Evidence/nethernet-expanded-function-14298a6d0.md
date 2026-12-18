# NetherNet function 0x14298A6D0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Pseudocode navigation.

```json
{
  "addr": "0x14298A6D0",
  "code": "// Hidden C++ exception states: #wind=5\n__int64 __fastcall sub_14298A6D0(__int64 a1, _QWORD *a2)\n{\n  __int64 v3; // rdi\n  __int64 v4; // rax\n  __int64 v5; // rcx\n  __int64 v6; // rcx\n  __int64 result; // rax\n\n  v3 = *(_QWORD *)(a1 + 232); /*0x14298a6e7*/\n  *(_QWORD *)(a1 + 232) = 0; /*0x14298a6ee*/\n  v4 = *a2; /*0x14298a6f9*/\n  *a2 = 0; /*0x14298a700*/\n  v5 = *(_QWORD *)(a1 + 232); /*0x14298a707*/\n  *(_QWORD *)(a1 + 232) = v4; /*0x14298a70e*/\n  if ( v5 ) /*0x14298a718*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v5 + 8LL))(v5); /*0x14298a721*/\n  if ( v3 ) /*0x14298a72b*/\n  {\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v3 + 32LL))(v3); /*0x14298a73b*/\n    (*(void (__fastcall **)(__int64))(*(_QWORD *)v3 + 8LL))(v3); /*0x14298a74d*/\n  }\n  v6 = *(_QWORD *)(a1 + 232); /*0x14298a754*/\n  if ( v6 ) /*0x14298a75e*/\n    (*(void (__fastcall **)(__int64, __int64))(*(_QWORD *)v6 + 24LL))(v6, a1 + 48); /*0x14298a76e*/\n  result = (__int64)a2; /*0x14298a775*/\n  if ( *a2 ) /*0x14298a779*/\n    return (*(__int64 (__fastcall **)(_QWORD))(*(_QWORD *)*a2 + 8LL))(*a2); /*0x14298a788*/\n  return result; /*0x14298a78f*/\n}"
}
```
