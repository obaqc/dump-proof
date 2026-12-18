# NetherNet scoped assembly: network-ctor

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "result": [
    {
      "query": {
        "mnem": null,
        "op0": null,
        "op1": null,
        "op2": null,
        "op_any": null,
        "func": null,
        "segment": null,
        "start": "0x142974627",
        "end": "0x1429747C9",
        "offset": 0,
        "count": 220,
        "max_scan_insns": 240,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x142974627",
          "end": "0x1429747c9"
        }
      ],
      "matches": [
        {
          "addr": "0x142974627",
          "disasm": "mov rdi, [rbp+3A0h+var_78]"
        },
        {
          "addr": "0x14297462e",
          "disasm": "mov [rdi+18h], rax"
        },
        {
          "addr": "0x142974632",
          "disasm": "mov rax, [rcx+20h]"
        },
        {
          "addr": "0x142974636",
          "disasm": "mov [rdi+20h], rax"
        },
        {
          "addr": "0x14297463a",
          "disasm": "mov rax, [rcx+28h]"
        },
        {
          "addr": "0x14297463e",
          "disasm": "mov [rdi+28h], rax"
        },
        {
          "addr": "0x142974642",
          "disasm": "lea rax, off_1503B2FF0"
        },
        {
          "addr": "0x142974649",
          "disasm": "mov [rdi], rax"
        },
        {
          "addr": "0x14297464c",
          "disasm": "lea rax, off_1503B3040"
        },
        {
          "addr": "0x142974653",
          "disasm": "mov [rdi+30h], rax"
        },
        {
          "addr": "0x142974657",
          "disasm": "lea rax, off_1503B30F0"
        },
        {
          "addr": "0x14297465e",
          "disasm": "mov [rdi+38h], rax"
        },
        {
          "addr": "0x142974662",
          "disasm": "lea rax, off_1503B3100"
        },
        {
          "addr": "0x142974669",
          "disasm": "mov [rdi+40h], rax"
        },
        {
          "addr": "0x14297466d",
          "disasm": "mov dword ptr [rdi+48h], 1"
        },
        {
          "addr": "0x142974674",
          "disasm": "mov qword ptr [rdi+50h], 0"
        },
        {
          "addr": "0x14297467c",
          "disasm": "movups xmm0, xmmword ptr [rsi]"
        },
        {
          "addr": "0x14297467f",
          "disasm": "movups xmmword ptr [rdi+58h], xmm0"
        },
        {
          "addr": "0x142974683",
          "disasm": "mov rax, [rsi+10h]"
        },
        {
          "addr": "0x142974687",
          "disasm": "mov [rdi+68h], rax"
        },
        {
          "addr": "0x14297468b",
          "disasm": "lea rcx, [rdi+80h]; _Mtx_t"
        },
        {
          "addr": "0x142974692",
          "disasm": "movups xmmword ptr [rdi+88h], xmm6"
        },
        {
          "addr": "0x142974699",
          "disasm": "movups xmmword ptr [rdi+98h], xmm6"
        },
        {
          "addr": "0x1429746a0",
          "disasm": "movups xmmword ptr [rdi+0A8h], xmm6"
        },
        {
          "addr": "0x1429746a7",
          "disasm": "movups xmmword ptr [rdi+0B8h], xmm6"
        },
        {
          "addr": "0x1429746ae",
          "disasm": "mov qword ptr [rdi+0C8h], 0"
        },
        {
          "addr": "0x1429746b9",
          "disasm": "movups xmmword ptr [rdi+70h], xmm6"
        },
        {
          "addr": "0x1429746bd",
          "disasm": "mov dword ptr [rdi+80h], 0"
        },
        {
          "addr": "0x1429746c7",
          "disasm": "mov edx, 2; int"
        },
        {
          "addr": "0x1429746cc",
          "disasm": "call _Mtx_init_in_situ"
        },
        {
          "addr": "0x1429746d1",
          "disasm": "lea rcx, [rdi+0D0h]; _Mtx_t"
        },
        {
          "addr": "0x1429746d8",
          "disasm": "mov dword ptr [rdi+0D0h], 0"
        },
        {
          "addr": "0x1429746e2",
          "disasm": "movups xmmword ptr [rdi+0D8h], xmm6"
        },
        {
          "addr": "0x1429746e9",
          "disasm": "movups xmmword ptr [rdi+0E8h], xmm6"
        },
        {
          "addr": "0x1429746f0",
          "disasm": "movups xmmword ptr [rdi+0F8h], xmm6"
        },
        {
          "addr": "0x1429746f7",
          "disasm": "movups xmmword ptr [rdi+108h], xmm6"
        },
        {
          "addr": "0x1429746fe",
          "disasm": "mov qword ptr [rdi+118h], 0"
        },
        {
          "addr": "0x142974709",
          "disasm": "mov edx, 2; int"
        },
        {
          "addr": "0x14297470e",
          "disasm": "call _Mtx_init_in_situ"
        },
        {
          "addr": "0x142974713",
          "disasm": "lea rcx, [rdi+120h]"
        },
        {
          "addr": "0x14297471a",
          "disasm": "mov [rbp+3A0h+var_218], rcx"
        },
        {
          "addr": "0x142974721",
          "disasm": "call sub_140078C70"
        },
        {
          "addr": "0x142974726",
          "disasm": "nop"
        },
        {
          "addr": "0x142974727",
          "disasm": "mov rdx, [rbp+3A0h+var_78]"
        },
        {
          "addr": "0x14297472e",
          "disasm": "mov byte ptr [rdx+2C0h], 0"
        },
        {
          "addr": "0x142974735",
          "disasm": "mov rcx, [rbp+3A0h+var_68]"
        },
        {
          "addr": "0x14297473c",
          "disasm": "movzx eax, byte ptr [rcx+0C71h]"
        },
        {
          "addr": "0x142974743",
          "disasm": "mov [rdx+2C1h], al"
        },
        {
          "addr": "0x142974749",
          "disasm": "movups xmm0, xmmword ptr [rcx+0C78h]"
        },
        {
          "addr": "0x142974750",
          "disasm": "movups xmm1, xmmword ptr [rcx+0C88h]"
        },
        {
          "addr": "0x142974757",
          "disasm": "movups xmm2, xmmword ptr [rcx+0C98h]"
        },
        {
          "addr": "0x14297475e",
          "disasm": "movups xmm3, xmmword ptr [rcx+0CA8h]"
        },
        {
          "addr": "0x142974765",
          "disasm": "movups xmmword ptr [rdx+2C8h], xmm0"
        },
        {
          "addr": "0x14297476c",
          "disasm": "movups xmmword ptr [rdx+2D8h], xmm1"
        },
        {
          "addr": "0x142974773",
          "disasm": "movups xmmword ptr [rdx+2E8h], xmm2"
        },
        {
          "addr": "0x14297477a",
          "disasm": "movups xmmword ptr [rdx+2F8h], xmm3"
        },
        {
          "addr": "0x142974781",
          "disasm": "lea rcx, [rdx+338h]"
        },
        {
          "addr": "0x142974788",
          "disasm": "xorps xmm0, xmm0"
        },
        {
          "addr": "0x14297478b",
          "disasm": "movups xmmword ptr [rdx+308h], xmm0"
        },
        {
          "addr": "0x142974792",
          "disasm": "movups xmmword ptr [rdx+318h], xmm0"
        },
        {
          "addr": "0x142974799",
          "disasm": "movups xmmword ptr [rdx+328h], xmm0"
        },
        {
          "addr": "0x1429747a0",
          "disasm": "call sub_14007BD50"
        },
        {
          "addr": "0x1429747a5",
          "disasm": "nop"
        },
        {
          "addr": "0x1429747a6",
          "disasm": "mov rax, [rbp+3A0h+var_68]"
        },
        {
          "addr": "0x1429747ad",
          "disasm": "mov eax, [rax+0C68h]"
        },
        {
          "addr": "0x1429747b3",
          "disasm": "xor ecx, ecx"
        },
        {
          "addr": "0x1429747b5",
          "disasm": "test eax, eax"
        },
        {
          "addr": "0x1429747b7",
          "disasm": "cmovg ecx, eax"
        },
        {
          "addr": "0x1429747ba",
          "disasm": "mov rax, [rbp+3A0h+var_78]"
        },
        {
          "addr": "0x1429747c1",
          "disasm": "mov [rax+340h], rcx"
        },
        {
          "addr": "0x1429747c8",
          "disasm": "lea rcx, [rbp+3A0h+var_3D8]"
        }
      ],
      "count": 71,
      "cursor": {
        "done": true
      },
      "scanned": 71,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
