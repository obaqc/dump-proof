# Complete paginated delivery-path assembly

Windows Client 26.70.i64; session ab1c78d6; AMD64. Each returned line-array length checked against instruction_count; advancing cursors and final done checked.

```json
{
  "addr": "0x141285B90",
  "pages": [
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "141285b90",
            "instruction": "push rbp",
            "label": "sub_141285B90"
          },
          {
            "addr": "141285b91",
            "instruction": "push r15"
          },
          {
            "addr": "141285b93",
            "instruction": "push r14"
          },
          {
            "addr": "141285b95",
            "instruction": "push r13"
          },
          {
            "addr": "141285b97",
            "instruction": "push r12"
          },
          {
            "addr": "141285b99",
            "instruction": "push rsi"
          },
          {
            "addr": "141285b9a",
            "instruction": "push rdi"
          },
          {
            "addr": "141285b9b",
            "instruction": "push rbx"
          },
          {
            "addr": "141285b9c",
            "instruction": "sub rsp, 6A8h"
          },
          {
            "addr": "141285ba3",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "141285bab",
            "instruction": "movaps [rbp+660h+var_50], xmm6"
          },
          {
            "addr": "141285bb2",
            "instruction": "mov [rbp+660h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "141285bbd",
            "instruction": "mov rdi, r8"
          },
          {
            "addr": "141285bc0",
            "instruction": "mov [rbp+660h+var_2E8], rcx"
          },
          {
            "addr": "141285bc7",
            "instruction": "mov rsi, [rdx+8]"
          },
          {
            "addr": "141285bcb",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285bce",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285bd1",
            "instruction": "jz short loc_141285BE5",
            "refs": [
              {
                "addr": "0x141285be5",
                "name": "loc_141285BE5"
              }
            ]
          },
          {
            "addr": "141285bd3",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285bd6",
            "instruction": "jnz short loc_141285BE5",
            "refs": [
              {
                "addr": "0x141285be5",
                "name": "loc_141285BE5"
              }
            ]
          },
          {
            "addr": "141285bd8",
            "instruction": "mov rax, cs:qword_1539B4C90",
            "refs": [
              {
                "addr": "0x1539b4c90",
                "name": "qword_1539B4C90"
              }
            ]
          },
          {
            "addr": "141285bdf",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285be5",
            "instruction": "mov rax, [rsi+10h]",
            "label": "loc_141285BE5"
          },
          {
            "addr": "141285be9",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141285bec",
            "instruction": "movaps [rbp+660h+var_A0], xmm0"
          },
          {
            "addr": "141285bf3",
            "instruction": "mov rcx, [rax+180h]"
          },
          {
            "addr": "141285bfa",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141285bfd",
            "instruction": "jz short loc_141285C0C",
            "refs": [
              {
                "addr": "0x141285c0c",
                "name": "loc_141285C0C"
              }
            ]
          },
          {
            "addr": "141285bff",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "141285c03",
            "instruction": "mov rcx, [rax+180h]"
          },
          {
            "addr": "141285c0a",
            "instruction": "jmp short loc_141285C0E",
            "refs": [
              {
                "addr": "0x141285c0e",
                "name": "loc_141285C0E"
              }
            ]
          },
          {
            "addr": "141285c0c",
            "instruction": "xor ecx, ecx",
            "label": "loc_141285C0C"
          },
          {
            "addr": "141285c0e",
            "instruction": "mov rdx, [rax+178h]",
            "label": "loc_141285C0E"
          },
          {
            "addr": "141285c15",
            "instruction": "mov qword ptr [rbp+660h+var_A0], rdx"
          },
          {
            "addr": "141285c1c",
            "instruction": "mov qword ptr [rbp+660h+var_A0+8], rcx"
          },
          {
            "addr": "141285c23",
            "instruction": "mov rax, [rax+188h]"
          },
          {
            "addr": "141285c2a",
            "instruction": "mov [rbp+660h+var_90], rax"
          },
          {
            "addr": "141285c31",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285c34",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285c37",
            "instruction": "jz loc_141285F0A",
            "refs": [
              {
                "addr": "0x141285f0a",
                "name": "loc_141285F0A"
              }
            ]
          },
          {
            "addr": "141285c3d",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285c40",
            "instruction": "jnz short loc_141285C4F",
            "refs": [
              {
                "addr": "0x141285c4f",
                "name": "loc_141285C4F"
              }
            ]
          },
          {
            "addr": "141285c42",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141285C42",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141285c49",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285c4f",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141285C4F"
          },
          {
            "addr": "141285c53",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141285c56",
            "instruction": "mov rax, [rax+410h]"
          },
          {
            "addr": "141285c5d",
            "instruction": "lea rdx, [rbp+660h+var_5F0]",
            "label": "loc_141285C5D"
          },
          {
            "addr": "141285c61",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285c67",
            "instruction": "nop"
          },
          {
            "addr": "141285c68",
            "instruction": "mov rax, qword ptr [rbp+660h+var_5F0]",
            "label": "loc_141285C68"
          },
          {
            "addr": "141285c6c",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285c6f",
            "instruction": "jz loc_141285F28",
            "refs": [
              {
                "addr": "0x141285f28",
                "name": "loc_141285F28"
              }
            ]
          },
          {
            "addr": "141285c75",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285c78",
            "instruction": "jnz short loc_141285C87",
            "refs": [
              {
                "addr": "0x141285c87",
                "name": "loc_141285C87"
              }
            ]
          },
          {
            "addr": "141285c7a",
            "instruction": "mov rax, cs:qword_153959170",
            "label": "loc_141285C7A",
            "refs": [
              {
                "addr": "0x153959170",
                "name": "qword_153959170"
              }
            ]
          },
          {
            "addr": "141285c81",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285c87",
            "instruction": "mov r14, qword ptr [rbp+660h+var_5F0+8]",
            "label": "loc_141285C87"
          },
          {
            "addr": "141285c8b",
            "instruction": "mov rax, [rbp+660h+var_5E0]"
          },
          {
            "addr": "141285c92",
            "instruction": "mov rbx, [rax+1C0h]"
          },
          {
            "addr": "141285c99",
            "instruction": "mov qword ptr [rbp+660h+var_5F0], 0"
          },
          {
            "addr": "141285ca1",
            "instruction": "mov qword ptr [rbp+660h+var_5F0+8], 0"
          },
          {
            "addr": "141285ca9",
            "instruction": "test r14, r14"
          },
          {
            "addr": "141285cac",
            "instruction": "jz short loc_141285D1C",
            "refs": [
              {
                "addr": "0x141285d1c",
                "name": "loc_141285D1C"
              }
            ]
          },
          {
            "addr": "141285cae",
            "instruction": "lock dec dword ptr [r14+8]"
          },
          {
            "addr": "141285cb3",
            "instruction": "jnz short loc_141285CDB",
            "refs": [
              {
                "addr": "0x141285cdb",
                "name": "loc_141285CDB"
              }
            ]
          },
          {
            "addr": "141285cb5",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "141285cb8",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141285cbb",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "141285cbe",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285cc4",
            "instruction": "lock dec dword ptr [r14+0Ch]"
          },
          {
            "addr": "141285cc9",
            "instruction": "jnz short loc_141285CDB",
            "refs": [
              {
                "addr": "0x141285cdb",
                "name": "loc_141285CDB"
              }
            ]
          },
          {
            "addr": "141285ccb",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "141285cce",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141285cd2",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "141285cd5",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285cdb",
            "instruction": "mov r14, qword ptr [rbp+660h+var_5F0+8]",
            "label": "loc_141285CDB"
          },
          {
            "addr": "141285cdf",
            "instruction": "mov [rbp+660h+var_5E0], 0"
          },
          {
            "addr": "141285cea",
            "instruction": "test r14, r14"
          },
          {
            "addr": "141285ced",
            "instruction": "jz short loc_141285D1C",
            "refs": [
              {
                "addr": "0x141285d1c",
                "name": "loc_141285D1C"
              }
            ]
          },
          {
            "addr": "141285cef",
            "instruction": "lock dec dword ptr [r14+8]"
          },
          {
            "addr": "141285cf4",
            "instruction": "jnz short loc_141285D1C",
            "refs": [
              {
                "addr": "0x141285d1c",
                "name": "loc_141285D1C"
              }
            ]
          },
          {
            "addr": "141285cf6",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "141285cf9",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141285cfc",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "141285cff",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285d05",
            "instruction": "lock dec dword ptr [r14+0Ch]"
          },
          {
            "addr": "141285d0a",
            "instruction": "jnz short loc_141285D1C",
            "refs": [
              {
                "addr": "0x141285d1c",
                "name": "loc_141285D1C"
              }
            ]
          },
          {
            "addr": "141285d0c",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "141285d0f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141285d13",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "141285d16",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285d1c",
            "instruction": "mov rax, [rsi]",
            "label": "loc_141285D1C"
          },
          {
            "addr": "141285d1f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285d22",
            "instruction": "jz loc_141285F47",
            "refs": [
              {
                "addr": "0x141285f47",
                "name": "loc_141285F47"
              }
            ]
          },
          {
            "addr": "141285d28",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285d2b",
            "instruction": "jnz short loc_141285D3A",
            "refs": [
              {
                "addr": "0x141285d3a",
                "name": "loc_141285D3A"
              }
            ]
          },
          {
            "addr": "141285d2d",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141285D2D",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141285d34",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285d3a",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141285D3A"
          },
          {
            "addr": "141285d3e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141285d41",
            "instruction": "mov rax, [rax+588h]"
          },
          {
            "addr": "141285d48",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_141285D48",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285d4e",
            "instruction": "nop"
          },
          {
            "addr": "141285d4f",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "141285d52",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285d55",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285d58",
            "instruction": "jz loc_141285F65",
            "refs": [
              {
                "addr": "0x141285f65",
                "name": "loc_141285F65"
              }
            ]
          },
          {
            "addr": "141285d5e",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285d61",
            "instruction": "jnz short loc_141285D70",
            "refs": [
              {
                "addr": "0x141285d70",
                "name": "loc_141285D70"
              }
            ]
          },
          {
            "addr": "141285d63",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141285D63",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141285d6a",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285d70",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141285D70"
          },
          {
            "addr": "141285d74",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141285d77",
            "instruction": "mov rax, [rax+640h]"
          },
          {
            "addr": "141285d7e",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285d84",
            "instruction": "nop"
          },
          {
            "addr": "141285d85",
            "instruction": "lea rcx, [rbp+660h+var_260]"
          },
          {
            "addr": "141285d8c",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "141285d8f",
            "instruction": "mov r8, r14"
          },
          {
            "addr": "141285d92",
            "instruction": "call sub_1479C4620",
            "refs": [
              {
                "addr": "0x1479c4620",
                "name": "sub_1479C4620"
              }
            ]
          },
          {
            "addr": "141285d97",
            "instruction": "nop"
          },
          {
            "addr": "141285d98",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141285d9b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141285d9f",
            "instruction": "mov rcx, rbx",
            "label": "loc_141285D9F"
          },
          {
            "addr": "141285da2",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285da8",
            "instruction": "nop"
          },
          {
            "addr": "141285da9",
            "instruction": "cdqe"
          },
          {
            "addr": "141285dab",
            "instruction": "mov qword ptr [rbp+660h+var_300], rax"
          },
          {
            "addr": "141285db2",
            "instruction": "mov qword ptr [rbp+660h+var_300+8], 4Bh ; 'K'"
          },
          {
            "addr": "141285dbd",
            "instruction": "mov [rbp+660h+var_2F0], 0C00h"
          },
          {
            "addr": "141285dc8",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141285dcb",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "141285dcf",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141285dd2",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285dd8",
            "instruction": "nop"
          },
          {
            "addr": "141285dd9",
            "instruction": "mov cs:dword_153A78B28, eax",
            "label": "loc_141285DD9",
            "refs": [
              {
                "addr": "0x153a78b28",
                "name": "dword_153A78B28"
              }
            ]
          },
          {
            "addr": "141285ddf",
            "instruction": "mov r14, [rdi]"
          },
          {
            "addr": "141285de2",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141285de5",
            "instruction": "movaps [rbp+660h+var_C0], xmm0"
          },
          {
            "addr": "141285dec",
            "instruction": "mov [rbp+660h+var_B0], 0"
          },
          {
            "addr": "141285df7",
            "instruction": "mov rax, [r14+10h]"
          },
          {
            "addr": "141285dfb",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285dfe",
            "instruction": "jz loc_141285F83",
            "refs": [
              {
                "addr": "0x141285f83",
                "name": "loc_141285F83"
              }
            ]
          },
          {
            "addr": "141285e04",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141285e08",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_C0+8]"
          },
          {
            "addr": "141285e0f",
            "instruction": "movups xmm0, xmmword ptr [r14+8]"
          },
          {
            "addr": "141285e14",
            "instruction": "mov rax, [r14+8]"
          },
          {
            "addr": "141285e18",
            "instruction": "movaps [rbp+660h+var_C0], xmm0"
          },
          {
            "addr": "141285e1f",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141285e22",
            "instruction": "jz short loc_141285E56",
            "refs": [
              {
                "addr": "0x141285e56",
                "name": "loc_141285E56"
              }
            ]
          },
          {
            "addr": "141285e24",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141285e28",
            "instruction": "jnz short loc_141285E4F",
            "refs": [
              {
                "addr": "0x141285e4f",
                "name": "loc_141285E4F"
              }
            ]
          },
          {
            "addr": "141285e2a",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141285e2d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141285e30",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141285e33",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285e39",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141285e3d",
            "instruction": "jnz short loc_141285E4F",
            "refs": [
              {
                "addr": "0x141285e4f",
                "name": "loc_141285E4F"
              }
            ]
          },
          {
            "addr": "141285e3f",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141285e42",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141285e46",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141285e49",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141285e4f",
            "instruction": "mov rax, qword ptr [rbp+660h+var_C0]",
            "label": "loc_141285E4F"
          },
          {
            "addr": "141285e56",
            "instruction": "test rax, rax",
            "label": "loc_141285E56"
          },
          {
            "addr": "141285e59",
            "instruction": "jz loc_141285FA2",
            "refs": [
              {
                "addr": "0x141285fa2",
                "name": "loc_141285FA2"
              }
            ]
          },
          {
            "addr": "141285e5f",
            "instruction": "mov [rbp+660h+var_B0], r14",
            "label": "loc_141285E5F"
          },
          {
            "addr": "141285e66",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285e69",
            "instruction": "jnz short loc_141285E78",
            "refs": [
              {
                "addr": "0x141285e78",
                "name": "loc_141285E78"
              }
            ]
          },
          {
            "addr": "141285e6b",
            "instruction": "mov rax, cs:qword_153958A70",
            "label": "loc_141285E6B",
            "refs": [
              {
                "addr": "0x153958a70",
                "name": "qword_153958A70"
              }
            ]
          },
          {
            "addr": "141285e72",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285e78",
            "instruction": "mov rbx, [rbp+660h+var_B0]",
            "label": "loc_141285E78"
          },
          {
            "addr": "141285e7f",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285e82",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285e85",
            "instruction": "jz loc_141285FC4",
            "refs": [
              {
                "addr": "0x141285fc4",
                "name": "loc_141285FC4"
              }
            ]
          },
          {
            "addr": "141285e8b",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285e8e",
            "instruction": "jnz short loc_141285E9D",
            "refs": [
              {
                "addr": "0x141285e9d",
                "name": "loc_141285E9D"
              }
            ]
          },
          {
            "addr": "141285e90",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141285E90",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141285e97",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285e9d",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141285E9D"
          },
          {
            "addr": "141285ea1",
            "instruction": "lea rdx, [rbp+660h+var_698]",
            "label": "loc_141285EA1"
          },
          {
            "addr": "141285ea5",
            "instruction": "call sub_141207AB0",
            "refs": [
              {
                "addr": "0x141207ab0",
                "name": "sub_141207AB0"
              }
            ]
          },
          {
            "addr": "141285eaa",
            "instruction": "nop"
          },
          {
            "addr": "141285eab",
            "instruction": "lea rdx, [rbp+660h+var_698]"
          },
          {
            "addr": "141285eaf",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141285eb2",
            "instruction": "call sub_147977800",
            "refs": [
              {
                "addr": "0x147977800",
                "name": "sub_147977800"
              }
            ]
          },
          {
            "addr": "141285eb7",
            "instruction": "nop"
          },
          {
            "addr": "141285eb8",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141285ebb",
            "instruction": "movaps [rbp+660h+var_5F0], xmm0"
          },
          {
            "addr": "141285ebf",
            "instruction": "mov rax, [rdi+28h]"
          },
          {
            "addr": "141285ec3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285ec6",
            "instruction": "jz short loc_141285ED8",
            "refs": [
              {
                "addr": "0x141285ed8",
                "name": "loc_141285ED8"
              }
            ]
          },
          {
            "addr": "141285ec8",
            "instruction": "mov rcx, [rdi+20h]"
          },
          {
            "addr": "141285ecc",
            "instruction": "mov qword ptr [rbp+660h+var_5F0], rcx"
          },
          {
            "addr": "141285ed0",
            "instruction": "mov qword ptr [rbp+660h+var_5F0+8], rax"
          },
          {
            "addr": "141285ed4",
            "instruction": "lock inc dword ptr [rax+0Ch]"
          },
          {
            "addr": "141285ed8",
            "instruction": "mov rax, [rsi]",
            "label": "loc_141285ED8"
          },
          {
            "addr": "141285edb",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285ede",
            "instruction": "jz loc_141285FE2",
            "refs": [
              {
                "addr": "0x141285fe2",
                "name": "loc_141285FE2"
              }
            ]
          },
          {
            "addr": "141285ee4",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "141285ee7",
            "instruction": "jnz loc_141285FFB",
            "refs": [
              {
                "addr": "0x141285ffb",
                "name": "loc_141285FFB"
              }
            ]
          },
          {
            "addr": "141285eed",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141285EED"
          },
          {
            "addr": "141285ef1",
            "instruction": "add rcx, 20h ; ' '"
          },
          {
            "addr": "141285ef5",
            "instruction": "mov [rbp+660h+var_5E0], rcx"
          },
          {
            "addr": "141285efc",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285eff",
            "instruction": "jz loc_141286028",
            "refs": [
              {
                "addr": "0x141286028",
                "name": "loc_141286028"
              }
            ]
          },
          {
            "addr": "141285f05",
            "instruction": "jmp loc_141286035",
            "refs": [
              {
                "addr": "0x141286035",
                "name": "loc_141286035"
              }
            ]
          },
          {
            "addr": "141285f0a",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141285F0A",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141285f11",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285f17",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285f1a",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285f1d",
            "instruction": "jz loc_141285C42",
            "refs": [
              {
                "addr": "0x141285c42",
                "name": "loc_141285C42"
              }
            ]
          },
          {
            "addr": "141285f23",
            "instruction": "jmp loc_141285C4F",
            "refs": [
              {
                "addr": "0x141285c4f",
                "name": "loc_141285C4F"
              }
            ]
          },
          {
            "addr": "141285f28",
            "instruction": "mov rax, cs:qword_153959168",
            "label": "loc_141285F28",
            "refs": [
              {
                "addr": "0x153959168",
                "name": "qword_153959168"
              }
            ]
          },
          {
            "addr": "141285f2f",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285f35",
            "instruction": "mov rax, qword ptr [rbp+660h+var_5F0]"
          },
          {
            "addr": "141285f39",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285f3c",
            "instruction": "jz loc_141285C7A",
            "refs": [
              {
                "addr": "0x141285c7a",
                "name": "loc_141285C7A"
              }
            ]
          },
          {
            "addr": "141285f42",
            "instruction": "jmp loc_141285C87",
            "refs": [
              {
                "addr": "0x141285c87",
                "name": "loc_141285C87"
              }
            ]
          },
          {
            "addr": "141285f47",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141285F47",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141285f4e",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285f54",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285f57",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285f5a",
            "instruction": "jz loc_141285D2D",
            "refs": [
              {
                "addr": "0x141285d2d",
                "name": "loc_141285D2D"
              }
            ]
          },
          {
            "addr": "141285f60",
            "instruction": "jmp loc_141285D3A",
            "refs": [
              {
                "addr": "0x141285d3a",
                "name": "loc_141285D3A"
              }
            ]
          },
          {
            "addr": "141285f65",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141285F65",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141285f6c",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285f72",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285f75",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285f78",
            "instruction": "jz loc_141285D63",
            "refs": [
              {
                "addr": "0x141285d63",
                "name": "loc_141285D63"
              }
            ]
          },
          {
            "addr": "141285f7e",
            "instruction": "jmp loc_141285D70",
            "refs": [
              {
                "addr": "0x141285d70",
                "name": "loc_141285D70"
              }
            ]
          },
          {
            "addr": "141285f83",
            "instruction": "mov rax, [r14+8]",
            "label": "loc_141285F83"
          },
          {
            "addr": "141285f87",
            "instruction": "mov qword ptr [rbp+660h+var_C0], rax"
          },
          {
            "addr": "141285f8e",
            "instruction": "mov qword ptr [rbp+660h+var_C0+8], 0"
          },
          {
            "addr": "141285f99",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141285f9c",
            "instruction": "jnz loc_141285E5F",
            "refs": [
              {
                "addr": "0x141285e5f",
                "name": "loc_141285E5F"
              }
            ]
          },
          {
            "addr": "141285fa2",
            "instruction": "mov rax, cs:qword_153958A68",
            "label": "loc_141285FA2",
            "refs": [
              {
                "addr": "0x153958a68",
                "name": "qword_153958A68"
              }
            ]
          },
          {
            "addr": "141285fa9",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285faf",
            "instruction": "mov rax, qword ptr [rbp+660h+var_C0]"
          },
          {
            "addr": "141285fb6",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285fb9",
            "instruction": "jz loc_141285E6B",
            "refs": [
              {
                "addr": "0x141285e6b",
                "name": "loc_141285E6B"
              }
            ]
          },
          {
            "addr": "141285fbf",
            "instruction": "jmp loc_141285E78",
            "refs": [
              {
                "addr": "0x141285e78",
                "name": "loc_141285E78"
              }
            ]
          },
          {
            "addr": "141285fc4",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141285FC4",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141285fcb",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285fd1",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285fd4",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141285fd7",
            "instruction": "jz loc_141285E90",
            "refs": [
              {
                "addr": "0x141285e90",
                "name": "loc_141285E90"
              }
            ]
          },
          {
            "addr": "141285fdd",
            "instruction": "jmp loc_141285E9D",
            "refs": [
              {
                "addr": "0x141285e9d",
                "name": "loc_141285E9D"
              }
            ]
          },
          {
            "addr": "141285fe2",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141285FE2",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141285fe9",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141285fef",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141285ff2",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "141285ff5",
            "instruction": "jz loc_141285EED",
            "refs": [
              {
                "addr": "0x141285eed",
                "name": "loc_141285EED"
              }
            ]
          },
          {
            "addr": "141285ffb",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141285FFB",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141286002",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286008",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14128600b",
            "instruction": "mov rcx, [rsi+10h]"
          },
          {
            "addr": "14128600f",
            "instruction": "add rcx, 20h ; ' '"
          },
          {
            "addr": "141286013",
            "instruction": "mov [rbp+660h+var_5E0], rcx"
          },
          {
            "addr": "14128601a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128601d",
            "instruction": "jz loc_14128632E",
            "refs": [
              {
                "addr": "0x14128632e",
                "name": "loc_14128632E"
              }
            ]
          },
          {
            "addr": "141286023",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286026",
            "instruction": "jnz short loc_141286035",
            "refs": [
              {
                "addr": "0x141286035",
                "name": "loc_141286035"
              }
            ]
          },
          {
            "addr": "141286028",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141286028",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "14128602f",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286035",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141286035"
          },
          {
            "addr": "141286039",
            "instruction": "mov rax, [rcx+30h]"
          },
          {
            "addr": "14128603d",
            "instruction": "add rcx, 30h ; '0'"
          },
          {
            "addr": "141286041",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "141286045",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128604c",
            "instruction": "mov [rbp+660h+var_63], 1"
          },
          {
            "addr": "141286053",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "label": "loc_141286053",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141286055",
            "instruction": "nop"
          },
          {
            "addr": "141286056",
            "instruction": "mov [rbp+660h+var_5D8], rax"
          },
          {
            "addr": "14128605d",
            "instruction": "mov rcx, [rdi]"
          },
          {
            "addr": "141286060",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286063",
            "instruction": "mov rax, [rax+840h]"
          },
          {
            "addr": "14128606a",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286071",
            "instruction": "mov [rbp+660h+var_63], 1"
          },
          {
            "addr": "141286078",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "14128607a",
            "instruction": "nop"
          },
          {
            "addr": "14128607b",
            "instruction": "mov [rbp+660h+var_5D0], rax"
          },
          {
            "addr": "141286082",
            "instruction": "mov rcx, [rdi]"
          },
          {
            "addr": "141286085",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286088",
            "instruction": "mov rax, [rax+3A8h]"
          },
          {
            "addr": "14128608f",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286096",
            "instruction": "mov [rbp+660h+var_63], 1"
          },
          {
            "addr": "14128609d",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "14128609f",
            "instruction": "nop"
          },
          {
            "addr": "1412860a0",
            "instruction": "add rax, 10h",
            "label": "loc_1412860A0"
          },
          {
            "addr": "1412860a4",
            "instruction": "mov [rbp+660h+var_5C8], rax"
          },
          {
            "addr": "1412860ab",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412860ae",
            "instruction": "mov [rbp+660h+var_5C0], rax"
          },
          {
            "addr": "1412860b5",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412860b8",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412860bb",
            "instruction": "jz short loc_1412860CF",
            "refs": [
              {
                "addr": "0x1412860cf",
                "name": "loc_1412860CF"
              }
            ]
          },
          {
            "addr": "1412860bd",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412860c0",
            "instruction": "jnz short loc_1412860CF",
            "refs": [
              {
                "addr": "0x1412860cf",
                "name": "loc_1412860CF"
              }
            ]
          },
          {
            "addr": "1412860c2",
            "instruction": "mov rax, cs:qword_1539B4C90",
            "refs": [
              {
                "addr": "0x1539b4c90",
                "name": "qword_1539B4C90"
              }
            ]
          },
          {
            "addr": "1412860c9",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412860cf",
            "instruction": "mov rax, [rsi+10h]",
            "label": "loc_1412860CF"
          },
          {
            "addr": "1412860d3",
            "instruction": "mov r14, [rax+850h]"
          },
          {
            "addr": "1412860da",
            "instruction": "test r14, r14"
          },
          {
            "addr": "1412860dd",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412860e3",
            "instruction": "lea rax, [rbp+660h+var_5B8]"
          },
          {
            "addr": "1412860ea",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1412860ed",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "1412860f0",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "1412860f8",
            "instruction": "mov rax, [r14+10h]"
          },
          {
            "addr": "1412860fc",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412860ff",
            "instruction": "jz short loc_141286155",
            "refs": [
              {
                "addr": "0x141286155",
                "name": "loc_141286155"
              }
            ]
          },
          {
            "addr": "141286101",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141286105",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_5B8+8]"
          },
          {
            "addr": "14128610c",
            "instruction": "movups xmm0, xmmword ptr [r14+8]"
          },
          {
            "addr": "141286111",
            "instruction": "mov rax, [r14+8]"
          },
          {
            "addr": "141286115",
            "instruction": "movups [rbp+660h+var_5B8], xmm0"
          },
          {
            "addr": "14128611c",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "14128611f",
            "instruction": "jz short loc_14128616B",
            "refs": [
              {
                "addr": "0x14128616b",
                "name": "loc_14128616B"
              }
            ]
          },
          {
            "addr": "141286121",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141286125",
            "instruction": "jnz short loc_14128614C",
            "refs": [
              {
                "addr": "0x14128614c",
                "name": "loc_14128614C"
              }
            ]
          },
          {
            "addr": "141286127",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "14128612a",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14128612d",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286130",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286136",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "14128613a",
            "instruction": "jnz short loc_14128614C",
            "refs": [
              {
                "addr": "0x14128614c",
                "name": "loc_14128614C"
              }
            ]
          },
          {
            "addr": "14128613c",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "14128613f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286143",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286146",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128614c",
            "instruction": "mov rax, qword ptr [rbp+660h+var_5B8]",
            "label": "loc_14128614C"
          },
          {
            "addr": "141286153",
            "instruction": "jmp short loc_14128616B",
            "refs": [
              {
                "addr": "0x14128616b",
                "name": "loc_14128616B"
              }
            ]
          },
          {
            "addr": "141286155",
            "instruction": "mov rax, [r14+8]",
            "label": "loc_141286155"
          },
          {
            "addr": "141286159",
            "instruction": "mov qword ptr [rbp+660h+var_5B8], rax"
          },
          {
            "addr": "141286160",
            "instruction": "mov qword ptr [rbp+660h+var_5B8+8], 0"
          },
          {
            "addr": "14128616b",
            "instruction": "test rax, rax",
            "label": "loc_14128616B"
          },
          {
            "addr": "14128616e",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286174",
            "instruction": "mov [rbp+660h+var_5A8], r14"
          },
          {
            "addr": "14128617b",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14128617e",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286184",
            "instruction": "mov rcx, [rdi]"
          },
          {
            "addr": "141286187",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128618a",
            "instruction": "mov rax, [rax+468h]"
          },
          {
            "addr": "141286191",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286198",
            "instruction": "mov [rbp+660h+var_73], 1"
          },
          {
            "addr": "14128619f",
            "instruction": "lea rdx, [rbp+660h+var_2C8]",
            "label": "loc_14128619F"
          },
          {
            "addr": "1412861a6",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "1412861a9",
            "instruction": "nop"
          },
          {
            "addr": "1412861aa",
            "instruction": "mov rax, qword ptr [rbp+660h+var_2C8]"
          },
          {
            "addr": "1412861b1",
            "instruction": "test rax, rax"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 350
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "1412861b4",
            "instruction": "jz loc_141286266",
            "refs": [
              {
                "addr": "0x141286266",
                "name": "loc_141286266"
              }
            ]
          },
          {
            "addr": "1412861ba",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412861bd",
            "instruction": "jnz short loc_1412861CC",
            "refs": [
              {
                "addr": "0x1412861cc",
                "name": "loc_1412861CC"
              }
            ]
          },
          {
            "addr": "1412861bf",
            "instruction": "mov rax, cs:qword_153959370",
            "label": "loc_1412861BF",
            "refs": [
              {
                "addr": "0x153959370",
                "name": "qword_153959370"
              }
            ]
          },
          {
            "addr": "1412861c6",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412861cc",
            "instruction": "mov rax, [rbp+660h+var_2B8]",
            "label": "loc_1412861CC"
          },
          {
            "addr": "1412861d3",
            "instruction": "mov rax, [rax+0D8h]"
          },
          {
            "addr": "1412861da",
            "instruction": "mov [rbp+660h+var_5A0], rax"
          },
          {
            "addr": "1412861e1",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412861e4",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412861e7",
            "instruction": "jz loc_141286288",
            "refs": [
              {
                "addr": "0x141286288",
                "name": "loc_141286288"
              }
            ]
          },
          {
            "addr": "1412861ed",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412861f0",
            "instruction": "jnz short loc_1412861FF",
            "refs": [
              {
                "addr": "0x1412861ff",
                "name": "loc_1412861FF"
              }
            ]
          },
          {
            "addr": "1412861f2",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_1412861F2",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "1412861f9",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412861ff",
            "instruction": "mov rbx, [rsi+10h]",
            "label": "loc_1412861FF"
          },
          {
            "addr": "141286203",
            "instruction": "lea rcx, [rbx+18h]"
          },
          {
            "addr": "141286207",
            "instruction": "mov rax, [rbx+18h]"
          },
          {
            "addr": "14128620b",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "14128620f",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286216",
            "instruction": "mov [rbp+660h+var_65], 1"
          },
          {
            "addr": "14128621d",
            "instruction": "lea rdx, [rbp+660h+var_640]",
            "label": "loc_14128621D"
          },
          {
            "addr": "141286221",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141286224",
            "instruction": "nop"
          },
          {
            "addr": "141286225",
            "instruction": "lea r13, [rbp+660h+var_598]"
          },
          {
            "addr": "14128622c",
            "instruction": "cmp [rbp+660h+var_640], 0"
          },
          {
            "addr": "141286231",
            "instruction": "jz short loc_1412862A6",
            "refs": [
              {
                "addr": "0x1412862a6",
                "name": "loc_1412862A6"
              }
            ]
          },
          {
            "addr": "141286233",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141286236",
            "instruction": "mov rax, [rax+490h]"
          },
          {
            "addr": "14128623d",
            "instruction": "mov rcx, rbx",
            "label": "loc_14128623D"
          },
          {
            "addr": "141286240",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286246",
            "instruction": "nop"
          },
          {
            "addr": "141286247",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128624a",
            "instruction": "jz short loc_1412862AE",
            "refs": [
              {
                "addr": "0x1412862ae",
                "name": "loc_1412862AE"
              }
            ]
          },
          {
            "addr": "14128624c",
            "instruction": "mov rcx, [rbp+660h+var_640]"
          },
          {
            "addr": "141286250",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286253",
            "instruction": "mov rax, [rax+638h]"
          },
          {
            "addr": "14128625a",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286260",
            "instruction": "nop"
          },
          {
            "addr": "141286261",
            "instruction": "mov r14d, eax"
          },
          {
            "addr": "141286264",
            "instruction": "jmp short loc_1412862B1",
            "refs": [
              {
                "addr": "0x1412862b1",
                "name": "loc_1412862B1"
              }
            ]
          },
          {
            "addr": "141286266",
            "instruction": "mov rax, cs:qword_153959368",
            "label": "loc_141286266",
            "refs": [
              {
                "addr": "0x153959368",
                "name": "qword_153959368"
              }
            ]
          },
          {
            "addr": "14128626d",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286273",
            "instruction": "mov rax, qword ptr [rbp+660h+var_2C8]"
          },
          {
            "addr": "14128627a",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14128627d",
            "instruction": "jz loc_1412861BF",
            "refs": [
              {
                "addr": "0x1412861bf",
                "name": "loc_1412861BF"
              }
            ]
          },
          {
            "addr": "141286283",
            "instruction": "jmp loc_1412861CC",
            "refs": [
              {
                "addr": "0x1412861cc",
                "name": "loc_1412861CC"
              }
            ]
          },
          {
            "addr": "141286288",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141286288",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "14128628f",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286295",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141286298",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14128629b",
            "instruction": "jz loc_1412861F2",
            "refs": [
              {
                "addr": "0x1412861f2",
                "name": "loc_1412861F2"
              }
            ]
          },
          {
            "addr": "1412862a1",
            "instruction": "jmp loc_1412861FF",
            "refs": [
              {
                "addr": "0x1412861ff",
                "name": "loc_1412861FF"
              }
            ]
          },
          {
            "addr": "1412862a6",
            "instruction": "mov r15b, 1",
            "label": "loc_1412862A6"
          },
          {
            "addr": "1412862a9",
            "instruction": "jmp loc_141286517",
            "refs": [
              {
                "addr": "0x141286517",
                "name": "loc_141286517"
              }
            ]
          },
          {
            "addr": "1412862ae",
            "instruction": "mov r14b, 1",
            "label": "loc_1412862AE"
          },
          {
            "addr": "1412862b1",
            "instruction": "mov rcx, [rbp+660h+var_640]",
            "label": "loc_1412862B1"
          },
          {
            "addr": "1412862b5",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412862b8",
            "instruction": "mov rax, [rax+630h]"
          },
          {
            "addr": "1412862bf",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412862c5",
            "instruction": "nop"
          },
          {
            "addr": "1412862c6",
            "instruction": "xor al, 1",
            "label": "loc_1412862C6"
          },
          {
            "addr": "1412862c8",
            "instruction": "and r14b, al"
          },
          {
            "addr": "1412862cb",
            "instruction": "mov r15b, 1"
          },
          {
            "addr": "1412862ce",
            "instruction": "cmp r14b, 1"
          },
          {
            "addr": "1412862d2",
            "instruction": "jnz loc_141286517",
            "refs": [
              {
                "addr": "0x141286517",
                "name": "loc_141286517"
              }
            ]
          },
          {
            "addr": "1412862d8",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1412862db",
            "instruction": "movups xmmword ptr [r13+0], xmm0"
          },
          {
            "addr": "1412862e0",
            "instruction": "mov rcx, [rbx+618h]"
          },
          {
            "addr": "1412862e7",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1412862ea",
            "instruction": "jz loc_141286395",
            "refs": [
              {
                "addr": "0x141286395",
                "name": "loc_141286395"
              }
            ]
          },
          {
            "addr": "1412862f0",
            "instruction": "mov eax, [rcx+8]"
          },
          {
            "addr": "1412862f3",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "141286300",
            "instruction": "test eax, eax",
            "label": "loc_141286300"
          },
          {
            "addr": "141286302",
            "instruction": "jz short loc_14128634C",
            "refs": [
              {
                "addr": "0x14128634c",
                "name": "loc_14128634C"
              }
            ]
          },
          {
            "addr": "141286304",
            "instruction": "lea edx, [rax+1]"
          },
          {
            "addr": "141286307",
            "instruction": "lock cmpxchg [rcx+8], edx"
          },
          {
            "addr": "14128630c",
            "instruction": "jnz short loc_141286300",
            "refs": [
              {
                "addr": "0x141286300",
                "name": "loc_141286300"
              }
            ]
          },
          {
            "addr": "14128630e",
            "instruction": "movups xmm0, xmmword ptr [rbx+610h]"
          },
          {
            "addr": "141286315",
            "instruction": "mov rax, [rbx+610h]"
          },
          {
            "addr": "14128631c",
            "instruction": "movups [rbp+660h+var_598], xmm0"
          },
          {
            "addr": "141286323",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286326",
            "instruction": "jnz loc_141286514",
            "refs": [
              {
                "addr": "0x141286514",
                "name": "loc_141286514"
              }
            ]
          },
          {
            "addr": "14128632c",
            "instruction": "jmp short loc_14128635C",
            "refs": [
              {
                "addr": "0x14128635c",
                "name": "loc_14128635C"
              }
            ]
          },
          {
            "addr": "14128632e",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_14128632E",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141286335",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "14128633b",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14128633e",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286341",
            "instruction": "jz loc_141286028",
            "refs": [
              {
                "addr": "0x141286028",
                "name": "loc_141286028"
              }
            ]
          },
          {
            "addr": "141286347",
            "instruction": "jmp loc_141286035",
            "refs": [
              {
                "addr": "0x141286035",
                "name": "loc_141286035"
              }
            ]
          },
          {
            "addr": "14128634c",
            "instruction": "mov rax, qword ptr [rbp+660h+var_598]",
            "label": "loc_14128634C"
          },
          {
            "addr": "141286353",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286356",
            "instruction": "jnz loc_141286514",
            "refs": [
              {
                "addr": "0x141286514",
                "name": "loc_141286514"
              }
            ]
          },
          {
            "addr": "14128635c",
            "instruction": "mov r14, qword ptr [rbp+660h+var_598+8]",
            "label": "loc_14128635C"
          },
          {
            "addr": "141286363",
            "instruction": "test r14, r14"
          },
          {
            "addr": "141286366",
            "instruction": "jz short loc_141286395",
            "refs": [
              {
                "addr": "0x141286395",
                "name": "loc_141286395"
              }
            ]
          },
          {
            "addr": "141286368",
            "instruction": "lock dec dword ptr [r14+8]"
          },
          {
            "addr": "14128636d",
            "instruction": "jnz short loc_141286395",
            "refs": [
              {
                "addr": "0x141286395",
                "name": "loc_141286395"
              }
            ]
          },
          {
            "addr": "14128636f",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "141286372",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141286375",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "141286378",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128637e",
            "instruction": "lock dec dword ptr [r14+0Ch]"
          },
          {
            "addr": "141286383",
            "instruction": "jnz short loc_141286395",
            "refs": [
              {
                "addr": "0x141286395",
                "name": "loc_141286395"
              }
            ]
          },
          {
            "addr": "141286385",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "141286388",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128638c",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "14128638f",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286395",
            "instruction": "mov rax, [rbx]",
            "label": "loc_141286395"
          },
          {
            "addr": "141286398",
            "instruction": "mov rax, [rax+6F0h]"
          },
          {
            "addr": "14128639f",
            "instruction": "lea rdx, [rbp+660h+var_1D0]",
            "label": "loc_14128639F"
          },
          {
            "addr": "1412863a6",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1412863a9",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412863af",
            "instruction": "nop"
          },
          {
            "addr": "1412863b0",
            "instruction": "mov r8, cs:qword_1539AF3E0",
            "refs": [
              {
                "addr": "0x1539af3e0",
                "name": "qword_1539AF3E0"
              }
            ]
          },
          {
            "addr": "1412863b7",
            "instruction": "test r8, r8"
          },
          {
            "addr": "1412863ba",
            "instruction": "jnz loc_14128644D",
            "refs": [
              {
                "addr": "0x14128644d",
                "name": "loc_14128644D"
              }
            ]
          },
          {
            "addr": "1412863c0",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1412863c7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412863ca",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412863ce",
            "instruction": "mov edx, 70h ; 'p'",
            "label": "loc_1412863CE"
          },
          {
            "addr": "1412863d3",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412863d9",
            "instruction": "nop"
          },
          {
            "addr": "1412863da",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "1412863dd",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412863e0",
            "instruction": "jz loc_141288495",
            "refs": [
              {
                "addr": "0x141288495",
                "name": "loc_141288495"
              }
            ]
          },
          {
            "addr": "1412863e6",
            "instruction": "lea rax, aMainThread; \"Main Thread\"",
            "label": "loc_1412863E6",
            "refs": [
              {
                "addr": "0x1509091ca",
                "name": "aMainThread",
                "string": "Main Thread"
              }
            ]
          },
          {
            "addr": "1412863ed",
            "instruction": "mov qword ptr [rbp+660h+var_160], rax"
          },
          {
            "addr": "1412863f4",
            "instruction": "mov qword ptr [rbp+660h+var_160+8], 0Bh"
          },
          {
            "addr": "1412863ff",
            "instruction": "lea rdx, [rbp+660h+var_160]",
            "label": "loc_1412863FF"
          },
          {
            "addr": "141286406",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "141286409",
            "instruction": "mov r8w, 3Ch ; '<'"
          },
          {
            "addr": "14128640e",
            "instruction": "mov [rbp+660h+var_80], r14"
          },
          {
            "addr": "141286415",
            "instruction": "call sub_141108090",
            "refs": [
              {
                "addr": "0x141108090",
                "name": "sub_141108090"
              }
            ]
          },
          {
            "addr": "14128641a",
            "instruction": "nop"
          },
          {
            "addr": "14128641b",
            "instruction": "mov rcx, cs:qword_1539AF3E0",
            "label": "loc_14128641B",
            "refs": [
              {
                "addr": "0x1539af3e0",
                "name": "qword_1539AF3E0"
              }
            ]
          },
          {
            "addr": "141286422",
            "instruction": "mov r8, [rbp+660h+var_80]"
          },
          {
            "addr": "141286429",
            "instruction": "mov cs:qword_1539AF3E0, r8",
            "refs": [
              {
                "addr": "0x1539af3e0",
                "name": "qword_1539AF3E0"
              }
            ]
          },
          {
            "addr": "141286430",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141286433",
            "instruction": "jz short loc_14128644D",
            "refs": [
              {
                "addr": "0x14128644d",
                "name": "loc_14128644D"
              }
            ]
          },
          {
            "addr": "141286435",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286438",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14128643b",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141286440",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286446",
            "instruction": "mov r8, cs:qword_1539AF3E0",
            "refs": [
              {
                "addr": "0x1539af3e0",
                "name": "qword_1539AF3E0"
              }
            ]
          },
          {
            "addr": "14128644d",
            "instruction": "mov rax, qword ptr cs:xmmword_1539AF410",
            "label": "loc_14128644D",
            "refs": [
              {
                "addr": "0x1539af410",
                "name": "xmmword_1539AF410"
              }
            ]
          },
          {
            "addr": "141286454",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286457",
            "instruction": "jnz short loc_14128646D",
            "refs": [
              {
                "addr": "0x14128646d",
                "name": "loc_14128646D"
              }
            ]
          },
          {
            "addr": "141286459",
            "instruction": "mov rax, cs:qword_153958D20",
            "refs": [
              {
                "addr": "0x153958d20",
                "name": "qword_153958D20"
              }
            ]
          },
          {
            "addr": "141286460",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286466",
            "instruction": "mov rax, qword ptr cs:xmmword_1539AF410",
            "refs": [
              {
                "addr": "0x1539af410",
                "name": "xmmword_1539AF410"
              }
            ]
          },
          {
            "addr": "14128646d",
            "instruction": "cmp byte ptr [rax], 0",
            "label": "loc_14128646D"
          },
          {
            "addr": "141286470",
            "instruction": "jnz short loc_14128647F",
            "refs": [
              {
                "addr": "0x14128647f",
                "name": "loc_14128647F"
              }
            ]
          },
          {
            "addr": "141286472",
            "instruction": "mov rax, cs:qword_153958D28",
            "refs": [
              {
                "addr": "0x153958d28",
                "name": "qword_153958D28"
              }
            ]
          },
          {
            "addr": "141286479",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "14128647f",
            "instruction": "mov rdx, cs:qword_1539AF420",
            "label": "loc_14128647F",
            "refs": [
              {
                "addr": "0x1539af420",
                "name": "qword_1539AF420"
              }
            ]
          },
          {
            "addr": "141286486",
            "instruction": "lea r9, [rbp+660h+var_1D0]",
            "label": "loc_141286486"
          },
          {
            "addr": "14128648d",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "141286490",
            "instruction": "call sub_1423A3F90",
            "refs": [
              {
                "addr": "0x1423a3f90",
                "name": "sub_1423A3F90"
              }
            ]
          },
          {
            "addr": "141286495",
            "instruction": "nop"
          },
          {
            "addr": "141286496",
            "instruction": "mov rax, qword ptr [rbp+660h+var_598]",
            "label": "loc_141286496"
          },
          {
            "addr": "14128649d",
            "instruction": "mov r14, qword ptr [rbp+660h+var_598+8]"
          },
          {
            "addr": "1412864a4",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412864a7",
            "instruction": "setz r12b"
          },
          {
            "addr": "1412864ab",
            "instruction": "jz short loc_1412864B9",
            "refs": [
              {
                "addr": "0x1412864b9",
                "name": "loc_1412864B9"
              }
            ]
          },
          {
            "addr": "1412864ad",
            "instruction": "test r14, r14"
          },
          {
            "addr": "1412864b0",
            "instruction": "jz short loc_1412864E0",
            "refs": [
              {
                "addr": "0x1412864e0",
                "name": "loc_1412864E0"
              }
            ]
          },
          {
            "addr": "1412864b2",
            "instruction": "lock inc dword ptr [r14+0Ch]"
          },
          {
            "addr": "1412864b7",
            "instruction": "jmp short loc_1412864E2",
            "refs": [
              {
                "addr": "0x1412864e2",
                "name": "loc_1412864E2"
              }
            ]
          },
          {
            "addr": "1412864b9",
            "instruction": "test r14, r14",
            "label": "loc_1412864B9"
          },
          {
            "addr": "1412864bc",
            "instruction": "jz short loc_141286517",
            "refs": [
              {
                "addr": "0x141286517",
                "name": "loc_141286517"
              }
            ]
          },
          {
            "addr": "1412864be",
            "instruction": "lock dec dword ptr [r14+8]"
          },
          {
            "addr": "1412864c3",
            "instruction": "jnz short loc_141286517",
            "refs": [
              {
                "addr": "0x141286517",
                "name": "loc_141286517"
              }
            ]
          },
          {
            "addr": "1412864c5",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "1412864c8",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1412864cb",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "1412864ce",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412864d4",
            "instruction": "lock dec dword ptr [r14+0Ch]"
          },
          {
            "addr": "1412864d9",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "1412864dc",
            "instruction": "jz short loc_141286502",
            "refs": [
              {
                "addr": "0x141286502",
                "name": "loc_141286502"
              }
            ]
          },
          {
            "addr": "1412864de",
            "instruction": "jmp short loc_141286517",
            "refs": [
              {
                "addr": "0x141286517",
                "name": "loc_141286517"
              }
            ]
          },
          {
            "addr": "1412864e0",
            "instruction": "xor eax, eax",
            "label": "loc_1412864E0"
          },
          {
            "addr": "1412864e2",
            "instruction": "mov [rbx+610h], rax",
            "label": "loc_1412864E2"
          },
          {
            "addr": "1412864e9",
            "instruction": "mov rcx, [rbx+618h]"
          },
          {
            "addr": "1412864f0",
            "instruction": "mov [rbx+618h], r14"
          },
          {
            "addr": "1412864f7",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1412864fa",
            "instruction": "jz short loc_141286514",
            "refs": [
              {
                "addr": "0x141286514",
                "name": "loc_141286514"
              }
            ]
          },
          {
            "addr": "1412864fc",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "141286500",
            "instruction": "jnz short loc_141286514",
            "refs": [
              {
                "addr": "0x141286514",
                "name": "loc_141286514"
              }
            ]
          },
          {
            "addr": "141286502",
            "instruction": "mov rax, [rcx]",
            "label": "loc_141286502"
          },
          {
            "addr": "141286505",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286509",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128650f",
            "instruction": "mov r15d, r12d"
          },
          {
            "addr": "141286512",
            "instruction": "jmp short loc_141286517",
            "refs": [
              {
                "addr": "0x141286517",
                "name": "loc_141286517"
              }
            ]
          },
          {
            "addr": "141286514",
            "instruction": "xor r15d, r15d",
            "label": "loc_141286514"
          },
          {
            "addr": "141286517",
            "instruction": "mov rbx, [rbp+660h+var_638]",
            "label": "loc_141286517"
          },
          {
            "addr": "14128651b",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "14128651e",
            "instruction": "jz short loc_14128654B",
            "refs": [
              {
                "addr": "0x14128654b",
                "name": "loc_14128654B"
              }
            ]
          },
          {
            "addr": "141286520",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141286524",
            "instruction": "jnz short loc_14128654B",
            "refs": [
              {
                "addr": "0x14128654b",
                "name": "loc_14128654B"
              }
            ]
          },
          {
            "addr": "141286526",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141286529",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14128652c",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "14128652f",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286535",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141286539",
            "instruction": "jnz short loc_14128654B",
            "refs": [
              {
                "addr": "0x14128654b",
                "name": "loc_14128654B"
              }
            ]
          },
          {
            "addr": "14128653b",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "14128653e",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286542",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286545",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128654b",
            "instruction": "test r15b, r15b",
            "label": "loc_14128654B"
          },
          {
            "addr": "14128654e",
            "instruction": "jz short loc_141286558",
            "refs": [
              {
                "addr": "0x141286558",
                "name": "loc_141286558"
              }
            ]
          },
          {
            "addr": "141286550",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286553",
            "instruction": "movups xmmword ptr [r13+0], xmm0"
          },
          {
            "addr": "141286558",
            "instruction": "lea rcx, [rbp+660h+var_588]",
            "label": "loc_141286558"
          },
          {
            "addr": "14128655f",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141286562",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286565",
            "instruction": "jz short loc_141286579",
            "refs": [
              {
                "addr": "0x141286579",
                "name": "loc_141286579"
              }
            ]
          },
          {
            "addr": "141286567",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14128656a",
            "instruction": "jnz short loc_141286579",
            "refs": [
              {
                "addr": "0x141286579",
                "name": "loc_141286579"
              }
            ]
          },
          {
            "addr": "14128656c",
            "instruction": "mov rax, cs:qword_1539B4C90",
            "refs": [
              {
                "addr": "0x1539b4c90",
                "name": "qword_1539B4C90"
              }
            ]
          },
          {
            "addr": "141286573",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286579",
            "instruction": "mov r14, [rsi+10h]",
            "label": "loc_141286579"
          },
          {
            "addr": "14128657d",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286580",
            "instruction": "movups xmmword ptr [rcx], xmm0"
          },
          {
            "addr": "141286583",
            "instruction": "mov qword ptr [rcx+10h], 0"
          },
          {
            "addr": "14128658b",
            "instruction": "mov rax, [r14+930h]"
          },
          {
            "addr": "141286592",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286595",
            "instruction": "jz loc_14128677A",
            "refs": [
              {
                "addr": "0x14128677a",
                "name": "loc_14128677A"
              }
            ]
          },
          {
            "addr": "14128659b",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14128659f",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_588+8]"
          },
          {
            "addr": "1412865a6",
            "instruction": "movups xmm0, xmmword ptr [r14+928h]"
          },
          {
            "addr": "1412865ae",
            "instruction": "mov rax, [r14+928h]"
          },
          {
            "addr": "1412865b5",
            "instruction": "movups [rbp+660h+var_588], xmm0"
          },
          {
            "addr": "1412865bc",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "1412865bf",
            "instruction": "jz short loc_1412865F3",
            "refs": [
              {
                "addr": "0x1412865f3",
                "name": "loc_1412865F3"
              }
            ]
          },
          {
            "addr": "1412865c1",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "1412865c5",
            "instruction": "jnz short loc_1412865EC",
            "refs": [
              {
                "addr": "0x1412865ec",
                "name": "loc_1412865EC"
              }
            ]
          },
          {
            "addr": "1412865c7",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "1412865ca",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1412865cd",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1412865d0",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412865d6",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "1412865da",
            "instruction": "jnz short loc_1412865EC",
            "refs": [
              {
                "addr": "0x1412865ec",
                "name": "loc_1412865EC"
              }
            ]
          },
          {
            "addr": "1412865dc",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "1412865df",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412865e3",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1412865e6",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412865ec",
            "instruction": "mov rax, qword ptr [rbp+660h+var_588]",
            "label": "loc_1412865EC"
          },
          {
            "addr": "1412865f3",
            "instruction": "test rax, rax",
            "label": "loc_1412865F3"
          },
          {
            "addr": "1412865f6",
            "instruction": "jz short loc_141286606",
            "refs": [
              {
                "addr": "0x141286606",
                "name": "loc_141286606"
              }
            ]
          },
          {
            "addr": "1412865f8",
            "instruction": "add r14, 920h",
            "label": "loc_1412865F8"
          },
          {
            "addr": "1412865ff",
            "instruction": "mov [rbp+660h+var_578], r14"
          },
          {
            "addr": "141286606",
            "instruction": "mov rax, [rsi]",
            "label": "loc_141286606"
          },
          {
            "addr": "141286609",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128660c",
            "instruction": "jz loc_1412867A1",
            "refs": [
              {
                "addr": "0x1412867a1",
                "name": "loc_1412867A1"
              }
            ]
          },
          {
            "addr": "141286612",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286615",
            "instruction": "jnz short loc_141286624",
            "refs": [
              {
                "addr": "0x141286624",
                "name": "loc_141286624"
              }
            ]
          },
          {
            "addr": "141286617",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141286617",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "14128661e",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286624",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141286624"
          },
          {
            "addr": "141286628",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128662b",
            "instruction": "mov rax, [rax+640h]"
          },
          {
            "addr": "141286632",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286639",
            "instruction": "mov [rbp+660h+var_5B], 1"
          },
          {
            "addr": "141286640",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "label": "loc_141286640",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141286642",
            "instruction": "nop"
          },
          {
            "addr": "141286643",
            "instruction": "mov [rbp+660h+var_570], rax"
          },
          {
            "addr": "14128664a",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14128664d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286650",
            "instruction": "jz loc_1412867BF",
            "refs": [
              {
                "addr": "0x1412867bf",
                "name": "loc_1412867BF"
              }
            ]
          },
          {
            "addr": "141286656",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286659",
            "instruction": "jnz short loc_141286668",
            "refs": [
              {
                "addr": "0x141286668",
                "name": "loc_141286668"
              }
            ]
          },
          {
            "addr": "14128665b",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_14128665B",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141286662",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286668",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141286668"
          },
          {
            "addr": "14128666c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128666f",
            "instruction": "mov rax, [rax+5F8h]"
          },
          {
            "addr": "141286676",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128667d",
            "instruction": "mov [rbp+660h+var_5B], 1"
          },
          {
            "addr": "141286684",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141286686",
            "instruction": "nop"
          },
          {
            "addr": "141286687",
            "instruction": "mov [rbp+660h+var_568], rax"
          },
          {
            "addr": "14128668e",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141286691",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286694",
            "instruction": "jz loc_1412867DD",
            "refs": [
              {
                "addr": "0x1412867dd",
                "name": "loc_1412867DD"
              }
            ]
          },
          {
            "addr": "14128669a",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14128669d",
            "instruction": "jnz short loc_1412866AC",
            "refs": [
              {
                "addr": "0x1412866ac",
                "name": "loc_1412866AC"
              }
            ]
          },
          {
            "addr": "14128669f",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_14128669F",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "1412866a6",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412866ac",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_1412866AC"
          },
          {
            "addr": "1412866b0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412866b3",
            "instruction": "mov rax, [rax+270h]"
          },
          {
            "addr": "1412866ba",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412866c1",
            "instruction": "mov [rbp+660h+var_5B], 1"
          },
          {
            "addr": "1412866c8",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "1412866ca",
            "instruction": "nop"
          },
          {
            "addr": "1412866cb",
            "instruction": "mov [rbp+660h+var_560], rax"
          },
          {
            "addr": "1412866d2",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412866d5",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412866d8",
            "instruction": "jnz short loc_1412866EA",
            "refs": [
              {
                "addr": "0x1412866ea",
                "name": "loc_1412866EA"
              }
            ]
          },
          {
            "addr": "1412866da",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "1412866e1",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412866e7",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412866ea",
            "instruction": "lea rdx, [rbp+660h+var_558]",
            "label": "loc_1412866EA"
          },
          {
            "addr": "1412866f1",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412866f4",
            "instruction": "jnz short loc_141286703",
            "refs": [
              {
                "addr": "0x141286703",
                "name": "loc_141286703"
              }
            ]
          },
          {
            "addr": "1412866f6",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "1412866fd",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286703",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141286703"
          },
          {
            "addr": "141286707",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128670a",
            "instruction": "mov rax, [rax+258h]"
          },
          {
            "addr": "141286711",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286718",
            "instruction": "mov [rbp+660h+var_5B], 1"
          },
          {
            "addr": "14128671f",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141286722",
            "instruction": "nop"
          },
          {
            "addr": "141286723",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141286726",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286729",
            "instruction": "jz loc_1412867FB",
            "refs": [
              {
                "addr": "0x1412867fb",
                "name": "loc_1412867FB"
              }
            ]
          },
          {
            "addr": "14128672f",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286732",
            "instruction": "jnz short loc_141286741",
            "refs": [
              {
                "addr": "0x141286741",
                "name": "loc_141286741"
              }
            ]
          },
          {
            "addr": "141286734",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141286734",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "14128673b",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286741",
            "instruction": "mov rax, [rsi+10h]",
            "label": "loc_141286741"
          },
          {
            "addr": "141286745",
            "instruction": "add rax, 60h ; '`'"
          },
          {
            "addr": "141286749",
            "instruction": "mov [rbp+660h+var_540], rax"
          },
          {
            "addr": "141286750",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286753",
            "instruction": "movaps [rbp+660h+var_220], xmm0"
          },
          {
            "addr": "14128675a",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "141286761",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286764",
            "instruction": "jz loc_141286819",
            "refs": [
              {
                "addr": "0x141286819",
                "name": "loc_141286819"
              }
            ]
          },
          {
            "addr": "14128676a",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14128676e",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "141286775",
            "instruction": "jmp loc_14128681B",
            "refs": [
              {
                "addr": "0x14128681b",
                "name": "loc_14128681B"
              }
            ]
          },
          {
            "addr": "14128677a",
            "instruction": "mov rax, [r14+928h]",
            "label": "loc_14128677A"
          },
          {
            "addr": "141286781",
            "instruction": "mov qword ptr [rbp+660h+var_588], rax"
          },
          {
            "addr": "141286788",
            "instruction": "mov qword ptr [rbp+660h+var_588+8], 0"
          },
          {
            "addr": "141286793",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286796",
            "instruction": "jnz loc_1412865F8",
            "refs": [
              {
                "addr": "0x1412865f8",
                "name": "loc_1412865F8"
              }
            ]
          },
          {
            "addr": "14128679c",
            "instruction": "jmp loc_141286606",
            "refs": [
              {
                "addr": "0x141286606",
                "name": "loc_141286606"
              }
            ]
          },
          {
            "addr": "1412867a1",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_1412867A1",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "1412867a8",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412867ae",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412867b1",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412867b4",
            "instruction": "jz loc_141286617",
            "refs": [
              {
                "addr": "0x141286617",
                "name": "loc_141286617"
              }
            ]
          },
          {
            "addr": "1412867ba",
            "instruction": "jmp loc_141286624",
            "refs": [
              {
                "addr": "0x141286624",
                "name": "loc_141286624"
              }
            ]
          },
          {
            "addr": "1412867bf",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_1412867BF",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "1412867c6",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412867cc",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412867cf",
            "instruction": "cmp byte ptr [rax], 0"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 700
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "1412867d2",
            "instruction": "jz loc_14128665B",
            "refs": [
              {
                "addr": "0x14128665b",
                "name": "loc_14128665B"
              }
            ]
          },
          {
            "addr": "1412867d8",
            "instruction": "jmp loc_141286668",
            "refs": [
              {
                "addr": "0x141286668",
                "name": "loc_141286668"
              }
            ]
          },
          {
            "addr": "1412867dd",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_1412867DD",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "1412867e4",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412867ea",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412867ed",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412867f0",
            "instruction": "jz loc_14128669F",
            "refs": [
              {
                "addr": "0x14128669f",
                "name": "loc_14128669F"
              }
            ]
          },
          {
            "addr": "1412867f6",
            "instruction": "jmp loc_1412866AC",
            "refs": [
              {
                "addr": "0x1412866ac",
                "name": "loc_1412866AC"
              }
            ]
          },
          {
            "addr": "1412867fb",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_1412867FB",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141286802",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286808",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14128680b",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14128680e",
            "instruction": "jz loc_141286734",
            "refs": [
              {
                "addr": "0x141286734",
                "name": "loc_141286734"
              }
            ]
          },
          {
            "addr": "141286814",
            "instruction": "jmp loc_141286741",
            "refs": [
              {
                "addr": "0x141286741",
                "name": "loc_141286741"
              }
            ]
          },
          {
            "addr": "141286819",
            "instruction": "xor eax, eax",
            "label": "loc_141286819"
          },
          {
            "addr": "14128681b",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_A0]",
            "label": "loc_14128681B"
          },
          {
            "addr": "141286822",
            "instruction": "mov rdx, [rbp+660h+var_90]"
          },
          {
            "addr": "141286829",
            "instruction": "mov qword ptr [rbp+660h+var_220], rcx"
          },
          {
            "addr": "141286830",
            "instruction": "mov qword ptr [rbp+660h+var_220+8], rax"
          },
          {
            "addr": "141286837",
            "instruction": "mov [rbp+660h+var_210], rdx"
          },
          {
            "addr": "14128683e",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141286841",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286844",
            "instruction": "jz short loc_141286897",
            "refs": [
              {
                "addr": "0x141286897",
                "name": "loc_141286897"
              }
            ]
          },
          {
            "addr": "141286846",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286849",
            "instruction": "jnz short loc_141286858",
            "refs": [
              {
                "addr": "0x141286858",
                "name": "loc_141286858"
              }
            ]
          },
          {
            "addr": "14128684b",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_14128684B",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141286852",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286858",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141286858"
          },
          {
            "addr": "14128685c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128685f",
            "instruction": "mov rax, [rax+250h]"
          },
          {
            "addr": "141286866",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_141286866",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128686c",
            "instruction": "nop"
          },
          {
            "addr": "14128686d",
            "instruction": "mov [rbp+660h+var_208], rax"
          },
          {
            "addr": "141286874",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286877",
            "instruction": "movaps [rbp+660h+var_200], xmm0"
          },
          {
            "addr": "14128687e",
            "instruction": "mov rax, qword ptr [rbp+660h+var_260+8]"
          },
          {
            "addr": "141286885",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286888",
            "instruction": "jz short loc_1412868AE",
            "refs": [
              {
                "addr": "0x1412868ae",
                "name": "loc_1412868AE"
              }
            ]
          },
          {
            "addr": "14128688a",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14128688e",
            "instruction": "mov r14, qword ptr [rbp+660h+var_260+8]"
          },
          {
            "addr": "141286895",
            "instruction": "jmp short loc_1412868B1",
            "refs": [
              {
                "addr": "0x1412868b1",
                "name": "loc_1412868B1"
              }
            ]
          },
          {
            "addr": "141286897",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141286897",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "14128689e",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412868a4",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412868a7",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412868aa",
            "instruction": "jz short loc_14128684B",
            "refs": [
              {
                "addr": "0x14128684b",
                "name": "loc_14128684B"
              }
            ]
          },
          {
            "addr": "1412868ac",
            "instruction": "jmp short loc_141286858",
            "refs": [
              {
                "addr": "0x141286858",
                "name": "loc_141286858"
              }
            ]
          },
          {
            "addr": "1412868ae",
            "instruction": "xor r14d, r14d",
            "label": "loc_1412868AE"
          },
          {
            "addr": "1412868b1",
            "instruction": "mov r15, qword ptr [rbp+660h+var_260]",
            "label": "loc_1412868B1"
          },
          {
            "addr": "1412868b8",
            "instruction": "mov qword ptr [rbp+660h+var_200], r15"
          },
          {
            "addr": "1412868bf",
            "instruction": "mov qword ptr [rbp+660h+var_200+8], r14"
          },
          {
            "addr": "1412868c6",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1412868cd",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412868d0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412868d4",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412868db",
            "instruction": "mov [rbp+660h+var_61], 1"
          },
          {
            "addr": "1412868e2",
            "instruction": "mov [rbp+660h+var_62], 1"
          },
          {
            "addr": "1412868e9",
            "instruction": "mov edx, 208h",
            "label": "loc_1412868E9"
          },
          {
            "addr": "1412868ee",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "1412868f1",
            "instruction": "nop"
          },
          {
            "addr": "1412868f2",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412868f5",
            "instruction": "jz loc_141288396",
            "refs": [
              {
                "addr": "0x141288396",
                "name": "loc_141288396"
              }
            ]
          },
          {
            "addr": "1412868fb",
            "instruction": "mov [rbp+660h+var_80], rax",
            "label": "loc_1412868FB"
          },
          {
            "addr": "141286902",
            "instruction": "mov qword ptr [rbp+660h+var_1A0+8], 0"
          },
          {
            "addr": "14128690d",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141286914",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286917",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128691b",
            "instruction": "mov edx, 38h ; '8'",
            "label": "loc_14128691B"
          },
          {
            "addr": "141286920",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286926",
            "instruction": "nop"
          },
          {
            "addr": "141286927",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14128692a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128692d",
            "instruction": "jz loc_1412883B9",
            "refs": [
              {
                "addr": "0x1412883b9",
                "name": "loc_1412883B9"
              }
            ]
          },
          {
            "addr": "141286933",
            "instruction": "lea rax, [rbp+660h+var_200]",
            "label": "loc_141286933"
          },
          {
            "addr": "14128693a",
            "instruction": "lea rcx, off_1503232E0",
            "refs": [
              {
                "addr": "0x1503232e0",
                "name": "off_1503232E0"
              }
            ]
          },
          {
            "addr": "141286941",
            "instruction": "mov [rbx], rcx"
          },
          {
            "addr": "141286944",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_220]"
          },
          {
            "addr": "14128694b",
            "instruction": "mov [rbx+8], rcx"
          },
          {
            "addr": "14128694f",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_220+8]"
          },
          {
            "addr": "141286956",
            "instruction": "mov [rbx+10h], rcx"
          },
          {
            "addr": "14128695a",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14128695d",
            "instruction": "movaps [rbp+660h+var_220], xmm0"
          },
          {
            "addr": "141286964",
            "instruction": "mov rcx, [rbp+660h+var_210]"
          },
          {
            "addr": "14128696b",
            "instruction": "mov [rbx+18h], rcx"
          },
          {
            "addr": "14128696f",
            "instruction": "mov [rbp+660h+var_210], 0"
          },
          {
            "addr": "14128697a",
            "instruction": "mov rcx, [rbp+660h+var_208]"
          },
          {
            "addr": "141286981",
            "instruction": "mov [rbx+20h], rcx"
          },
          {
            "addr": "141286985",
            "instruction": "mov [rbx+28h], r15"
          },
          {
            "addr": "141286989",
            "instruction": "mov [rbx+30h], r14"
          },
          {
            "addr": "14128698d",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "141286990",
            "instruction": "mov qword ptr [rbp+660h+var_1A0+8], rbx"
          },
          {
            "addr": "141286997",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "14128699e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412869a1",
            "instruction": "jz short loc_1412869B0",
            "refs": [
              {
                "addr": "0x1412869b0",
                "name": "loc_1412869B0"
              }
            ]
          },
          {
            "addr": "1412869a3",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1412869a7",
            "instruction": "mov r12, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "1412869ae",
            "instruction": "jmp short loc_1412869B3",
            "refs": [
              {
                "addr": "0x1412869b3",
                "name": "loc_1412869B3"
              }
            ]
          },
          {
            "addr": "1412869b0",
            "instruction": "xor r12d, r12d",
            "label": "loc_1412869B0"
          },
          {
            "addr": "1412869b3",
            "instruction": "mov r15, qword ptr [rbp+660h+var_A0]",
            "label": "loc_1412869B3"
          },
          {
            "addr": "1412869ba",
            "instruction": "mov r13, [rbp+660h+var_90]"
          },
          {
            "addr": "1412869c1",
            "instruction": "mov qword ptr [rbp+660h+var_160], r15"
          },
          {
            "addr": "1412869c8",
            "instruction": "mov qword ptr [rbp+660h+var_160+8], r12"
          },
          {
            "addr": "1412869cf",
            "instruction": "mov qword ptr [rbp+660h+var_150], r13"
          },
          {
            "addr": "1412869d6",
            "instruction": "test r15, r15"
          },
          {
            "addr": "1412869d9",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412869df",
            "instruction": "cmp byte ptr [r15], 0"
          },
          {
            "addr": "1412869e3",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412869e9",
            "instruction": "lea rdx, [rbp+660h+var_160]"
          },
          {
            "addr": "1412869f0",
            "instruction": "lea r8, [rbp+660h+var_1D0]"
          },
          {
            "addr": "1412869f7",
            "instruction": "mov rcx, [rbp+660h+var_80]"
          },
          {
            "addr": "1412869fe",
            "instruction": "call sub_141060D30",
            "refs": [
              {
                "addr": "0x141060d30",
                "name": "sub_141060D30"
              }
            ]
          },
          {
            "addr": "141286a03",
            "instruction": "nop"
          },
          {
            "addr": "141286a04",
            "instruction": "mov rax, [rbp+660h+var_80]"
          },
          {
            "addr": "141286a0b",
            "instruction": "mov [rbp+660h+var_168], rax"
          },
          {
            "addr": "141286a12",
            "instruction": "mov rcx, [rdi]"
          },
          {
            "addr": "141286a15",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286a18",
            "instruction": "mov rax, [rax+840h]"
          },
          {
            "addr": "141286a1f",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286a26",
            "instruction": "mov [rbp+660h+var_5F], 1"
          },
          {
            "addr": "141286a2d",
            "instruction": "mov [rbp+660h+var_60], 1"
          },
          {
            "addr": "141286a34",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "label": "loc_141286A34",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141286a36",
            "instruction": "nop"
          },
          {
            "addr": "141286a37",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "141286a3a",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141286a41",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286a44",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286a48",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286a4f",
            "instruction": "mov [rbp+660h+var_5F], 1"
          },
          {
            "addr": "141286a56",
            "instruction": "mov [rbp+660h+var_60], 1"
          },
          {
            "addr": "141286a5d",
            "instruction": "mov edx, 8"
          },
          {
            "addr": "141286a62",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141286a65",
            "instruction": "nop"
          },
          {
            "addr": "141286a66",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "141286a69",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286a6c",
            "instruction": "jz loc_1412883C9",
            "refs": [
              {
                "addr": "0x1412883c9",
                "name": "loc_1412883C9"
              }
            ]
          },
          {
            "addr": "141286a72",
            "instruction": "lea rax, off_1503269E0",
            "label": "loc_141286A72",
            "refs": [
              {
                "addr": "0x1503269e0",
                "name": "off_1503269E0"
              }
            ]
          },
          {
            "addr": "141286a79",
            "instruction": "mov [r14], rax"
          },
          {
            "addr": "141286a7c",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141286a83",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286a86",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286a8a",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286a91",
            "instruction": "mov [rbp+660h+var_108], r14"
          },
          {
            "addr": "141286a98",
            "instruction": "mov [rbp+660h+var_5D], 1"
          },
          {
            "addr": "141286a9f",
            "instruction": "mov [rbp+660h+var_5E], 1"
          },
          {
            "addr": "141286aa6",
            "instruction": "mov edx, 78h ; 'x'",
            "label": "loc_141286AA6"
          },
          {
            "addr": "141286aab",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141286aae",
            "instruction": "nop"
          },
          {
            "addr": "141286aaf",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286ab2",
            "instruction": "mov [rbp+660h+var_80], rax"
          },
          {
            "addr": "141286ab9",
            "instruction": "jz loc_1412883E7",
            "refs": [
              {
                "addr": "0x1412883e7",
                "name": "loc_1412883E7"
              }
            ]
          },
          {
            "addr": "141286abf",
            "instruction": "mov qword ptr [rbp+660h+var_160], r14",
            "label": "loc_141286ABF"
          },
          {
            "addr": "141286ac6",
            "instruction": "test r12, r12"
          },
          {
            "addr": "141286ac9",
            "instruction": "jz short loc_141286B08",
            "refs": [
              {
                "addr": "0x141286b08",
                "name": "loc_141286B08"
              }
            ]
          },
          {
            "addr": "141286acb",
            "instruction": "lock inc dword ptr [r12+8]"
          },
          {
            "addr": "141286ad1",
            "instruction": "mov r15, qword ptr [rbp+660h+var_A0]"
          },
          {
            "addr": "141286ad8",
            "instruction": "mov rcx, [rbp+660h+var_90]"
          },
          {
            "addr": "141286adf",
            "instruction": "movaps xmm0, [rbp+660h+var_A0]"
          },
          {
            "addr": "141286ae6",
            "instruction": "movaps [rbp+660h+var_1D0], xmm0"
          },
          {
            "addr": "141286aed",
            "instruction": "mov qword ptr [rbp+660h+var_1C0], rcx"
          },
          {
            "addr": "141286af4",
            "instruction": "test r15, r15"
          },
          {
            "addr": "141286af7",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286afd",
            "instruction": "cmp byte ptr [r15], 0"
          },
          {
            "addr": "141286b01",
            "instruction": "jnz short loc_141286B2B",
            "refs": [
              {
                "addr": "0x141286b2b",
                "name": "loc_141286B2B"
              }
            ]
          },
          {
            "addr": "141286b03",
            "instruction": "jmp loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286b08",
            "instruction": "mov qword ptr [rbp+660h+var_1D0], r15",
            "label": "loc_141286B08"
          },
          {
            "addr": "141286b0f",
            "instruction": "mov qword ptr [rbp+660h+var_1D0+8], 0"
          },
          {
            "addr": "141286b1a",
            "instruction": "mov qword ptr [rbp+660h+var_1C0], r13"
          },
          {
            "addr": "141286b21",
            "instruction": "cmp byte ptr [r15], 0"
          },
          {
            "addr": "141286b25",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286b2b",
            "instruction": "lea rcx, [rbp+660h+var_168]",
            "label": "loc_141286B2B"
          },
          {
            "addr": "141286b32",
            "instruction": "mov [rsp+6E0h+var_6C0], rcx"
          },
          {
            "addr": "141286b37",
            "instruction": "lea rdx, [rbp+660h+var_1D0]"
          },
          {
            "addr": "141286b3e",
            "instruction": "lea r8, [rbp+660h+var_160]"
          },
          {
            "addr": "141286b45",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "141286b48",
            "instruction": "mov r9, rbx"
          },
          {
            "addr": "141286b4b",
            "instruction": "call sub_143149210",
            "refs": [
              {
                "addr": "0x143149210",
                "name": "sub_143149210"
              }
            ]
          },
          {
            "addr": "141286b50",
            "instruction": "nop"
          },
          {
            "addr": "141286b51",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_160]",
            "label": "loc_141286B51"
          },
          {
            "addr": "141286b58",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141286b5b",
            "instruction": "jz short loc_141286B6E",
            "refs": [
              {
                "addr": "0x141286b6e",
                "name": "loc_141286B6E"
              }
            ]
          },
          {
            "addr": "141286b5d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286b60",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141286b63",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141286b68",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286b6e",
            "instruction": "mov rax, [rbp+660h+var_80]",
            "label": "loc_141286B6E"
          },
          {
            "addr": "141286b75",
            "instruction": "mov [rbp+660h+var_538], rax"
          },
          {
            "addr": "141286b7c",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286b7f",
            "instruction": "movaps [rbp+660h+var_280], xmm0"
          },
          {
            "addr": "141286b86",
            "instruction": "mov rax, [rsi+8]"
          },
          {
            "addr": "141286b8a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286b8d",
            "instruction": "jz short loc_141286B99",
            "refs": [
              {
                "addr": "0x141286b99",
                "name": "loc_141286B99"
              }
            ]
          },
          {
            "addr": "141286b8f",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141286b93",
            "instruction": "mov r14, [rsi+8]"
          },
          {
            "addr": "141286b97",
            "instruction": "jmp short loc_141286B9C",
            "refs": [
              {
                "addr": "0x141286b9c",
                "name": "loc_141286B9C"
              }
            ]
          },
          {
            "addr": "141286b99",
            "instruction": "xor r14d, r14d",
            "label": "loc_141286B99"
          },
          {
            "addr": "141286b9c",
            "instruction": "mov r12, [rsi]",
            "label": "loc_141286B9C"
          },
          {
            "addr": "141286b9f",
            "instruction": "mov qword ptr [rbp+660h+var_280+8], r14"
          },
          {
            "addr": "141286ba6",
            "instruction": "mov r15, [rsi+10h]"
          },
          {
            "addr": "141286baa",
            "instruction": "mov [rbp+660h+var_270], r15"
          },
          {
            "addr": "141286bb1",
            "instruction": "mov [rbp+660h+var_528], 0"
          },
          {
            "addr": "141286bbc",
            "instruction": "lea rax, off_150323310",
            "refs": [
              {
                "addr": "0x150323310",
                "name": "off_150323310"
              }
            ]
          },
          {
            "addr": "141286bc3",
            "instruction": "mov [rbp+660h+var_530], rax"
          },
          {
            "addr": "141286bca",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141286bd1",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286bd4",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286bd8",
            "instruction": "mov edx, 18h",
            "label": "loc_141286BD8"
          },
          {
            "addr": "141286bdd",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286be3",
            "instruction": "nop"
          },
          {
            "addr": "141286be4",
            "instruction": "mov rbx, rax",
            "label": "loc_141286BE4"
          },
          {
            "addr": "141286be7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286bea",
            "instruction": "jz loc_141288412",
            "refs": [
              {
                "addr": "0x141288412",
                "name": "loc_141288412"
              }
            ]
          },
          {
            "addr": "141286bf0",
            "instruction": "mov [rbx], r12",
            "label": "loc_141286BF0"
          },
          {
            "addr": "141286bf3",
            "instruction": "mov [rbx+8], r14"
          },
          {
            "addr": "141286bf7",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286bfa",
            "instruction": "movaps [rbp+660h+var_280], xmm0"
          },
          {
            "addr": "141286c01",
            "instruction": "mov [rbx+10h], r15"
          },
          {
            "addr": "141286c05",
            "instruction": "mov [rbp+660h+var_270], 0"
          },
          {
            "addr": "141286c10",
            "instruction": "mov [rbp+660h+var_528], rbx"
          },
          {
            "addr": "141286c17",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141286c1a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286c1d",
            "instruction": "jz short loc_141286C31",
            "refs": [
              {
                "addr": "0x141286c31",
                "name": "loc_141286C31"
              }
            ]
          },
          {
            "addr": "141286c1f",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286c22",
            "instruction": "jnz short loc_141286C31",
            "refs": [
              {
                "addr": "0x141286c31",
                "name": "loc_141286C31"
              }
            ]
          },
          {
            "addr": "141286c24",
            "instruction": "mov rax, cs:qword_1539B4C90",
            "refs": [
              {
                "addr": "0x1539b4c90",
                "name": "qword_1539B4C90"
              }
            ]
          },
          {
            "addr": "141286c2b",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286c31",
            "instruction": "mov r14, [rsi+10h]",
            "label": "loc_141286C31"
          },
          {
            "addr": "141286c35",
            "instruction": "movaps [rbp+660h+var_160], xmm0"
          },
          {
            "addr": "141286c3c",
            "instruction": "mov qword ptr [rbp+660h+var_150], 0"
          },
          {
            "addr": "141286c47",
            "instruction": "mov rax, [r14+828h]"
          },
          {
            "addr": "141286c4e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286c51",
            "instruction": "jz short loc_141286CC4",
            "refs": [
              {
                "addr": "0x141286cc4",
                "name": "loc_141286CC4"
              }
            ]
          },
          {
            "addr": "141286c53",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "141286c57",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141286c5a",
            "instruction": "jz loc_14128836D",
            "refs": [
              {
                "addr": "0x14128836d",
                "name": "loc_14128836D"
              }
            ]
          },
          {
            "addr": "141286c60",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "141286c64",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_160+8]"
          },
          {
            "addr": "141286c6b",
            "instruction": "movups xmm0, xmmword ptr [rax+8]"
          },
          {
            "addr": "141286c6f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286c73",
            "instruction": "movaps [rbp+660h+var_160], xmm0"
          },
          {
            "addr": "141286c7a",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141286c7d",
            "instruction": "jz short loc_141286CB1",
            "refs": [
              {
                "addr": "0x141286cb1",
                "name": "loc_141286CB1"
              }
            ]
          },
          {
            "addr": "141286c7f",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141286c83",
            "instruction": "jnz short loc_141286CAA",
            "refs": [
              {
                "addr": "0x141286caa",
                "name": "loc_141286CAA"
              }
            ]
          },
          {
            "addr": "141286c85",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141286c88",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141286c8b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286c8e",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286c94",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141286c98",
            "instruction": "jnz short loc_141286CAA",
            "refs": [
              {
                "addr": "0x141286caa",
                "name": "loc_141286CAA"
              }
            ]
          },
          {
            "addr": "141286c9a",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141286c9d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286ca1",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286ca4",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286caa",
            "instruction": "mov rax, qword ptr [rbp+660h+var_160]",
            "label": "loc_141286CAA"
          },
          {
            "addr": "141286cb1",
            "instruction": "test rax, rax",
            "label": "loc_141286CB1"
          },
          {
            "addr": "141286cb4",
            "instruction": "jz short loc_141286CC4",
            "refs": [
              {
                "addr": "0x141286cc4",
                "name": "loc_141286CC4"
              }
            ]
          },
          {
            "addr": "141286cb6",
            "instruction": "mov rax, [r14+830h]",
            "label": "loc_141286CB6"
          },
          {
            "addr": "141286cbd",
            "instruction": "mov qword ptr [rbp+660h+var_150], rax"
          },
          {
            "addr": "141286cc4",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_141286CC4"
          },
          {
            "addr": "141286cc7",
            "instruction": "movups [rbp+660h+var_150+8], xmm0"
          },
          {
            "addr": "141286cce",
            "instruction": "mov rax, [rsi+8]"
          },
          {
            "addr": "141286cd2",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286cd5",
            "instruction": "jz short loc_141286CE1",
            "refs": [
              {
                "addr": "0x141286ce1",
                "name": "loc_141286CE1"
              }
            ]
          },
          {
            "addr": "141286cd7",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141286cdb",
            "instruction": "mov rax, [rsi+8]"
          },
          {
            "addr": "141286cdf",
            "instruction": "jmp short loc_141286CE3",
            "refs": [
              {
                "addr": "0x141286ce3",
                "name": "loc_141286CE3"
              }
            ]
          },
          {
            "addr": "141286ce1",
            "instruction": "xor eax, eax",
            "label": "loc_141286CE1"
          },
          {
            "addr": "141286ce3",
            "instruction": "mov rcx, [rsi]",
            "label": "loc_141286CE3"
          },
          {
            "addr": "141286ce6",
            "instruction": "mov qword ptr [rbp+660h+var_150+8], rcx"
          },
          {
            "addr": "141286ced",
            "instruction": "mov [rbp+660h+var_140], rax"
          },
          {
            "addr": "141286cf4",
            "instruction": "mov rax, [rsi+10h]"
          },
          {
            "addr": "141286cf8",
            "instruction": "mov qword ptr [rbp+660h+var_138], rax"
          },
          {
            "addr": "141286cff",
            "instruction": "mov rax, [rsi+30h]"
          },
          {
            "addr": "141286d03",
            "instruction": "mov qword ptr [rbp+660h+var_138+8], rax"
          },
          {
            "addr": "141286d0a",
            "instruction": "mov rcx, [rdi]"
          },
          {
            "addr": "141286d0d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286d10",
            "instruction": "mov rax, [rax+248h]"
          },
          {
            "addr": "141286d17",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_141286D17",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286d1d",
            "instruction": "nop"
          },
          {
            "addr": "141286d1e",
            "instruction": "lea rcx, [rbp+660h+var_128]",
            "label": "loc_141286D1E"
          },
          {
            "addr": "141286d25",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286d28",
            "instruction": "movups xmmword ptr [rcx], xmm0"
          },
          {
            "addr": "141286d2b",
            "instruction": "mov qword ptr [rcx+10h], 0"
          },
          {
            "addr": "141286d33",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "141286d37",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141286d3a",
            "instruction": "jz short loc_141286D9B",
            "refs": [
              {
                "addr": "0x141286d9b",
                "name": "loc_141286D9B"
              }
            ]
          },
          {
            "addr": "141286d3c",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "141286d40",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_128+8]"
          },
          {
            "addr": "141286d47",
            "instruction": "movups xmm0, xmmword ptr [rax+8]"
          },
          {
            "addr": "141286d4b",
            "instruction": "mov rcx, [rax+8]"
          },
          {
            "addr": "141286d4f",
            "instruction": "movups [rbp+660h+var_128], xmm0"
          },
          {
            "addr": "141286d56",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141286d59",
            "instruction": "jz short loc_141286DB1",
            "refs": [
              {
                "addr": "0x141286db1",
                "name": "loc_141286DB1"
              }
            ]
          },
          {
            "addr": "141286d5b",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141286d5f",
            "instruction": "jnz short loc_141286D92",
            "refs": [
              {
                "addr": "0x141286d92",
                "name": "loc_141286D92"
              }
            ]
          },
          {
            "addr": "141286d61",
            "instruction": "mov rcx, [rbx]"
          },
          {
            "addr": "141286d64",
            "instruction": "mov rdx, [rcx]"
          },
          {
            "addr": "141286d67",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286d6a",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "141286d6d",
            "instruction": "mov rax, rdx"
          },
          {
            "addr": "141286d70",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286d76",
            "instruction": "mov rax, r14"
          },
          {
            "addr": "141286d79",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141286d7d",
            "instruction": "jnz short loc_141286D92",
            "refs": [
              {
                "addr": "0x141286d92",
                "name": "loc_141286D92"
              }
            ]
          },
          {
            "addr": "141286d7f",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141286d82",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286d86",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286d89",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286d8f",
            "instruction": "mov rax, r14"
          },
          {
            "addr": "141286d92",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_128]",
            "label": "loc_141286D92"
          },
          {
            "addr": "141286d99",
            "instruction": "jmp short loc_141286DB1",
            "refs": [
              {
                "addr": "0x141286db1",
                "name": "loc_141286DB1"
              }
            ]
          },
          {
            "addr": "141286d9b",
            "instruction": "mov rcx, [rax+8]",
            "label": "loc_141286D9B"
          },
          {
            "addr": "141286d9f",
            "instruction": "mov qword ptr [rbp+660h+var_128], rcx"
          },
          {
            "addr": "141286da6",
            "instruction": "mov qword ptr [rbp+660h+var_128+8], 0"
          },
          {
            "addr": "141286db1",
            "instruction": "test rcx, rcx",
            "label": "loc_141286DB1"
          },
          {
            "addr": "141286db4",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286dba",
            "instruction": "mov [rbp+660h+var_118], rax"
          },
          {
            "addr": "141286dc1",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "141286dc4",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286dca",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141286dcd",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286dd0",
            "instruction": "jz short loc_141286DE4",
            "refs": [
              {
                "addr": "0x141286de4",
                "name": "loc_141286DE4"
              }
            ]
          },
          {
            "addr": "141286dd2",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286dd5",
            "instruction": "jnz short loc_141286DE4",
            "refs": [
              {
                "addr": "0x141286de4",
                "name": "loc_141286DE4"
              }
            ]
          },
          {
            "addr": "141286dd7",
            "instruction": "mov rax, cs:qword_1539B4C90",
            "refs": [
              {
                "addr": "0x1539b4c90",
                "name": "qword_1539B4C90"
              }
            ]
          },
          {
            "addr": "141286dde",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286de4",
            "instruction": "mov rax, [rsi+10h]",
            "label": "loc_141286DE4"
          },
          {
            "addr": "141286de8",
            "instruction": "mov rcx, [rax+1E08h]"
          },
          {
            "addr": "141286def",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141286df2",
            "instruction": "jz loc_141286EC9",
            "refs": [
              {
                "addr": "0x141286ec9",
                "name": "loc_141286EC9"
              }
            ]
          },
          {
            "addr": "141286df8",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "141286dfb",
            "instruction": "jnz short loc_141286E0A",
            "refs": [
              {
                "addr": "0x141286e0a",
                "name": "loc_141286E0A"
              }
            ]
          },
          {
            "addr": "141286dfd",
            "instruction": "mov rcx, cs:qword_1539A4770",
            "label": "loc_141286DFD",
            "refs": [
              {
                "addr": "0x1539a4770",
                "name": "qword_1539A4770"
              }
            ]
          },
          {
            "addr": "141286e04",
            "instruction": "mov dword ptr [rcx], 0DEADC0DEh"
          },
          {
            "addr": "141286e0a",
            "instruction": "mov rax, [rax+1E18h]",
            "label": "loc_141286E0A"
          },
          {
            "addr": "141286e11",
            "instruction": "mov [rbp+660h+var_110], rax"
          },
          {
            "addr": "141286e18",
            "instruction": "mov [rbp+660h+var_4E8], 0"
          },
          {
            "addr": "141286e23",
            "instruction": "lea rax, off_150323328",
            "refs": [
              {
                "addr": "0x150323328",
                "name": "off_150323328"
              }
            ]
          },
          {
            "addr": "141286e2a",
            "instruction": "mov [rbp+660h+var_4F0], rax"
          },
          {
            "addr": "141286e31",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141286e38",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141286e3b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286e3f",
            "instruction": "mov edx, 58h ; 'X'",
            "label": "loc_141286E3F"
          },
          {
            "addr": "141286e44",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286e4a",
            "instruction": "nop"
          },
          {
            "addr": "141286e4b",
            "instruction": "mov rbx, rax",
            "label": "loc_141286E4B"
          },
          {
            "addr": "141286e4e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286e51",
            "instruction": "jz loc_141288422",
            "refs": [
              {
                "addr": "0x141288422",
                "name": "loc_141288422"
              }
            ]
          },
          {
            "addr": "141286e57",
            "instruction": "movaps xmm0, [rbp+660h+var_160]",
            "label": "loc_141286E57"
          },
          {
            "addr": "141286e5e",
            "instruction": "movups xmmword ptr [rbx], xmm0"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 1050
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "141286e61",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286e64",
            "instruction": "movaps [rbp+660h+var_160], xmm0"
          },
          {
            "addr": "141286e6b",
            "instruction": "movaps xmm1, [rbp+660h+var_150]"
          },
          {
            "addr": "141286e72",
            "instruction": "mov qword ptr [rbp+660h+var_150], 0"
          },
          {
            "addr": "141286e7d",
            "instruction": "movups xmmword ptr [rbx+10h], xmm1"
          },
          {
            "addr": "141286e81",
            "instruction": "mov rax, [rbp+660h+var_140]"
          },
          {
            "addr": "141286e88",
            "instruction": "mov [rbx+20h], rax"
          },
          {
            "addr": "141286e8c",
            "instruction": "lea rax, [rbp+660h+var_150+8]"
          },
          {
            "addr": "141286e93",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "141286e96",
            "instruction": "movups xmm1, [rbp+660h+var_138]"
          },
          {
            "addr": "141286e9d",
            "instruction": "mov qword ptr [rbp+660h+var_138], 0"
          },
          {
            "addr": "141286ea8",
            "instruction": "movups xmmword ptr [rbx+28h], xmm1"
          },
          {
            "addr": "141286eac",
            "instruction": "movups xmmword ptr [rbx+38h], xmm0"
          },
          {
            "addr": "141286eb0",
            "instruction": "mov rax, qword ptr [rbp+660h+var_128+8]"
          },
          {
            "addr": "141286eb7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286eba",
            "instruction": "jz short loc_141286EEB",
            "refs": [
              {
                "addr": "0x141286eeb",
                "name": "loc_141286EEB"
              }
            ]
          },
          {
            "addr": "141286ebc",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141286ec0",
            "instruction": "mov rax, qword ptr [rbp+660h+var_128+8]"
          },
          {
            "addr": "141286ec7",
            "instruction": "jmp short loc_141286EED",
            "refs": [
              {
                "addr": "0x141286eed",
                "name": "loc_141286EED"
              }
            ]
          },
          {
            "addr": "141286ec9",
            "instruction": "mov rcx, cs:qword_1539A4768",
            "label": "loc_141286EC9",
            "refs": [
              {
                "addr": "0x1539a4768",
                "name": "qword_1539A4768"
              }
            ]
          },
          {
            "addr": "141286ed0",
            "instruction": "mov dword ptr [rcx], 0DEADC0DEh"
          },
          {
            "addr": "141286ed6",
            "instruction": "mov rcx, [rax+1E08h]"
          },
          {
            "addr": "141286edd",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "141286ee0",
            "instruction": "jz loc_141286DFD",
            "refs": [
              {
                "addr": "0x141286dfd",
                "name": "loc_141286DFD"
              }
            ]
          },
          {
            "addr": "141286ee6",
            "instruction": "jmp loc_141286E0A",
            "refs": [
              {
                "addr": "0x141286e0a",
                "name": "loc_141286E0A"
              }
            ]
          },
          {
            "addr": "141286eeb",
            "instruction": "xor eax, eax",
            "label": "loc_141286EEB"
          },
          {
            "addr": "141286eed",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_128]",
            "label": "loc_141286EED"
          },
          {
            "addr": "141286ef4",
            "instruction": "mov [rbx+38h], rcx"
          },
          {
            "addr": "141286ef8",
            "instruction": "mov [rbx+40h], rax"
          },
          {
            "addr": "141286efc",
            "instruction": "mov rax, [rbp+660h+var_118]"
          },
          {
            "addr": "141286f03",
            "instruction": "mov [rbx+48h], rax"
          },
          {
            "addr": "141286f07",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141286f0a",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286f10",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "141286f13",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286f19",
            "instruction": "mov rax, [rbp+660h+var_110]"
          },
          {
            "addr": "141286f20",
            "instruction": "mov [rbx+50h], rax"
          },
          {
            "addr": "141286f24",
            "instruction": "mov [rbp+660h+var_4E8], rbx"
          },
          {
            "addr": "141286f2b",
            "instruction": "movaps xmm0, [rbp+660h+var_260]"
          },
          {
            "addr": "141286f32",
            "instruction": "movaps xmm1, [rbp+660h+var_250]"
          },
          {
            "addr": "141286f39",
            "instruction": "movaps [rbp+660h+var_4B0], xmm0"
          },
          {
            "addr": "141286f40",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141286f43",
            "instruction": "movaps [rbp+660h+var_260], xmm0"
          },
          {
            "addr": "141286f4a",
            "instruction": "movaps [rbp+660h+var_4A0], xmm1"
          },
          {
            "addr": "141286f51",
            "instruction": "movaps [rbp+660h+var_250], xmm0"
          },
          {
            "addr": "141286f58",
            "instruction": "lea rcx, [rbp+660h+var_490]"
          },
          {
            "addr": "141286f5f",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141286f62",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286f65",
            "instruction": "jz short loc_141286F79",
            "refs": [
              {
                "addr": "0x141286f79",
                "name": "loc_141286F79"
              }
            ]
          },
          {
            "addr": "141286f67",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141286f6a",
            "instruction": "jnz short loc_141286F79",
            "refs": [
              {
                "addr": "0x141286f79",
                "name": "loc_141286F79"
              }
            ]
          },
          {
            "addr": "141286f6c",
            "instruction": "mov rax, cs:qword_1539B4C90",
            "refs": [
              {
                "addr": "0x1539b4c90",
                "name": "qword_1539B4C90"
              }
            ]
          },
          {
            "addr": "141286f73",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141286f79",
            "instruction": "mov r14, [rsi+10h]",
            "label": "loc_141286F79"
          },
          {
            "addr": "141286f7d",
            "instruction": "movups xmmword ptr [rcx], xmm0"
          },
          {
            "addr": "141286f80",
            "instruction": "mov qword ptr [rcx+10h], 0"
          },
          {
            "addr": "141286f88",
            "instruction": "mov rax, [r14+960h]"
          },
          {
            "addr": "141286f8f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141286f92",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141286f98",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "141286f9c",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141286f9f",
            "instruction": "jz short loc_141286FF4",
            "refs": [
              {
                "addr": "0x141286ff4",
                "name": "loc_141286FF4"
              }
            ]
          },
          {
            "addr": "141286fa1",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "141286fa5",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_490+8]"
          },
          {
            "addr": "141286fac",
            "instruction": "movups xmm0, xmmword ptr [rax+8]"
          },
          {
            "addr": "141286fb0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286fb4",
            "instruction": "movaps [rbp+660h+var_490], xmm0"
          },
          {
            "addr": "141286fbb",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141286fbe",
            "instruction": "jz short loc_14128700A",
            "refs": [
              {
                "addr": "0x14128700a",
                "name": "loc_14128700A"
              }
            ]
          },
          {
            "addr": "141286fc0",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141286fc4",
            "instruction": "jnz short loc_141286FEB",
            "refs": [
              {
                "addr": "0x141286feb",
                "name": "loc_141286FEB"
              }
            ]
          },
          {
            "addr": "141286fc6",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141286fc9",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141286fcc",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286fcf",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286fd5",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141286fd9",
            "instruction": "jnz short loc_141286FEB",
            "refs": [
              {
                "addr": "0x141286feb",
                "name": "loc_141286FEB"
              }
            ]
          },
          {
            "addr": "141286fdb",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141286fde",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141286fe2",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141286fe5",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141286feb",
            "instruction": "mov rax, qword ptr [rbp+660h+var_490]",
            "label": "loc_141286FEB"
          },
          {
            "addr": "141286ff2",
            "instruction": "jmp short loc_14128700A",
            "refs": [
              {
                "addr": "0x14128700a",
                "name": "loc_14128700A"
              }
            ]
          },
          {
            "addr": "141286ff4",
            "instruction": "mov rax, [rax+8]",
            "label": "loc_141286FF4"
          },
          {
            "addr": "141286ff8",
            "instruction": "mov qword ptr [rbp+660h+var_490], rax"
          },
          {
            "addr": "141286fff",
            "instruction": "mov qword ptr [rbp+660h+var_490+8], 0"
          },
          {
            "addr": "14128700a",
            "instruction": "test rax, rax",
            "label": "loc_14128700A"
          },
          {
            "addr": "14128700d",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287013",
            "instruction": "mov rcx, [r14+968h]"
          },
          {
            "addr": "14128701a",
            "instruction": "mov [rbp+660h+var_480], rcx"
          },
          {
            "addr": "141287021",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287024",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "14128702a",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14128702d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287030",
            "instruction": "jz short loc_141287044",
            "refs": [
              {
                "addr": "0x141287044",
                "name": "loc_141287044"
              }
            ]
          },
          {
            "addr": "141287032",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287035",
            "instruction": "jnz short loc_141287044",
            "refs": [
              {
                "addr": "0x141287044",
                "name": "loc_141287044"
              }
            ]
          },
          {
            "addr": "141287037",
            "instruction": "mov rax, cs:qword_1539B4C90",
            "refs": [
              {
                "addr": "0x1539b4c90",
                "name": "qword_1539B4C90"
              }
            ]
          },
          {
            "addr": "14128703e",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141287044",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141287044"
          },
          {
            "addr": "141287048",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128704b",
            "instruction": "mov rax, [rax+4F0h]"
          },
          {
            "addr": "141287052",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287059",
            "instruction": "mov [rbp+660h+var_6A], 1"
          },
          {
            "addr": "141287060",
            "instruction": "lea rdx, [rbp+660h+var_298]",
            "label": "loc_141287060"
          },
          {
            "addr": "141287067",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "14128706a",
            "instruction": "nop"
          },
          {
            "addr": "14128706b",
            "instruction": "mov [rbp+660h+var_678], 0"
          },
          {
            "addr": "141287073",
            "instruction": "lea rax, off_150323340",
            "refs": [
              {
                "addr": "0x150323340",
                "name": "off_150323340"
              }
            ]
          },
          {
            "addr": "14128707a",
            "instruction": "mov [rbp+660h+var_680], rax"
          },
          {
            "addr": "14128707e",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141287085",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141287088",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128708c",
            "instruction": "mov edx, 18h",
            "label": "loc_14128708C"
          },
          {
            "addr": "141287091",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287097",
            "instruction": "nop"
          },
          {
            "addr": "141287098",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14128709b",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128709e",
            "instruction": "jz loc_141288432",
            "refs": [
              {
                "addr": "0x141288432",
                "name": "loc_141288432"
              }
            ]
          },
          {
            "addr": "1412870a4",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1412870A4"
          },
          {
            "addr": "1412870a7",
            "instruction": "movups xmmword ptr [rbx], xmm0"
          },
          {
            "addr": "1412870aa",
            "instruction": "mov rax, qword ptr [rbp+660h+var_298+8]"
          },
          {
            "addr": "1412870b1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412870b4",
            "instruction": "jz short loc_1412870C3",
            "refs": [
              {
                "addr": "0x1412870c3",
                "name": "loc_1412870C3"
              }
            ]
          },
          {
            "addr": "1412870b6",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1412870ba",
            "instruction": "mov rax, qword ptr [rbp+660h+var_298+8]"
          },
          {
            "addr": "1412870c1",
            "instruction": "jmp short loc_1412870C5",
            "refs": [
              {
                "addr": "0x1412870c5",
                "name": "loc_1412870C5"
              }
            ]
          },
          {
            "addr": "1412870c3",
            "instruction": "xor eax, eax",
            "label": "loc_1412870C3"
          },
          {
            "addr": "1412870c5",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_298]",
            "label": "loc_1412870C5"
          },
          {
            "addr": "1412870cc",
            "instruction": "mov [rbx], rcx"
          },
          {
            "addr": "1412870cf",
            "instruction": "mov [rbx+8], rax"
          },
          {
            "addr": "1412870d3",
            "instruction": "mov rax, [rbp+660h+var_288]"
          },
          {
            "addr": "1412870da",
            "instruction": "mov [rbx+10h], rax"
          },
          {
            "addr": "1412870de",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1412870e1",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412870e7",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "1412870ea",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412870f0",
            "instruction": "lea rcx, [rbp+660h+var_478]"
          },
          {
            "addr": "1412870f7",
            "instruction": "mov [rbp+660h+var_678], rbx"
          },
          {
            "addr": "1412870fb",
            "instruction": "movaps [rbp+660h+var_320], xmm0"
          },
          {
            "addr": "141287102",
            "instruction": "mov rax, [rsi+20h]"
          },
          {
            "addr": "141287106",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287109",
            "instruction": "jz short loc_141287115",
            "refs": [
              {
                "addr": "0x141287115",
                "name": "loc_141287115"
              }
            ]
          },
          {
            "addr": "14128710b",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14128710f",
            "instruction": "mov rax, [rsi+20h]"
          },
          {
            "addr": "141287113",
            "instruction": "jmp short loc_141287117",
            "refs": [
              {
                "addr": "0x141287117",
                "name": "loc_141287117"
              }
            ]
          },
          {
            "addr": "141287115",
            "instruction": "xor eax, eax",
            "label": "loc_141287115"
          },
          {
            "addr": "141287117",
            "instruction": "mov rdx, [rsi+18h]",
            "label": "loc_141287117"
          },
          {
            "addr": "14128711b",
            "instruction": "mov qword ptr [rbp+660h+var_320], rdx"
          },
          {
            "addr": "141287122",
            "instruction": "mov qword ptr [rbp+660h+var_320+8], rax"
          },
          {
            "addr": "141287129",
            "instruction": "mov rax, [rsi+28h]"
          },
          {
            "addr": "14128712d",
            "instruction": "mov [rbp+660h+var_310], rax"
          },
          {
            "addr": "141287134",
            "instruction": "mov [rbp+660h+var_64], 1"
          },
          {
            "addr": "14128713b",
            "instruction": "lea rdx, [rbp+660h+var_320]",
            "label": "loc_14128713B"
          },
          {
            "addr": "141287142",
            "instruction": "lea r8, [rbp+660h+var_680]"
          },
          {
            "addr": "141287146",
            "instruction": "call sub_145C81320",
            "refs": [
              {
                "addr": "0x145c81320",
                "name": "sub_145C81320"
              }
            ]
          },
          {
            "addr": "14128714b",
            "instruction": "nop"
          },
          {
            "addr": "14128714c",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14128714f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287152",
            "instruction": "jnz short loc_141287164",
            "refs": [
              {
                "addr": "0x141287164",
                "name": "loc_141287164"
              }
            ]
          },
          {
            "addr": "141287154",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "14128715b",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141287161",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141287164",
            "instruction": "lea rdx, [rbp+660h+var_470]",
            "label": "loc_141287164"
          },
          {
            "addr": "14128716b",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14128716e",
            "instruction": "jnz short loc_14128717D",
            "refs": [
              {
                "addr": "0x14128717d",
                "name": "loc_14128717D"
              }
            ]
          },
          {
            "addr": "141287170",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141287177",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "14128717d",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_14128717D"
          },
          {
            "addr": "141287181",
            "instruction": "mov [rbp+660h+var_69], 1"
          },
          {
            "addr": "141287188",
            "instruction": "call sub_141207AB0",
            "label": "loc_141287188",
            "refs": [
              {
                "addr": "0x141207ab0",
                "name": "sub_141207AB0"
              }
            ]
          },
          {
            "addr": "14128718d",
            "instruction": "nop"
          },
          {
            "addr": "14128718e",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "141287195",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287198",
            "instruction": "jz short loc_1412871A7",
            "refs": [
              {
                "addr": "0x1412871a7",
                "name": "loc_1412871A7"
              }
            ]
          },
          {
            "addr": "14128719a",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14128719e",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "1412871a5",
            "instruction": "jmp short loc_1412871A9",
            "refs": [
              {
                "addr": "0x1412871a9",
                "name": "loc_1412871A9"
              }
            ]
          },
          {
            "addr": "1412871a7",
            "instruction": "xor ecx, ecx",
            "label": "loc_1412871A7"
          },
          {
            "addr": "1412871a9",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0]",
            "label": "loc_1412871A9"
          },
          {
            "addr": "1412871b0",
            "instruction": "mov rdx, [rbp+660h+var_90]"
          },
          {
            "addr": "1412871b7",
            "instruction": "mov qword ptr [rbp+660h+var_1F0], rax"
          },
          {
            "addr": "1412871be",
            "instruction": "mov qword ptr [rbp+660h+var_1F0+8], rcx"
          },
          {
            "addr": "1412871c5",
            "instruction": "mov [rbp+660h+var_1E0], rdx"
          },
          {
            "addr": "1412871cc",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412871cf",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412871d5",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412871d8",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412871de",
            "instruction": "lea r8, [rbp+660h+var_458]"
          },
          {
            "addr": "1412871e5",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1412871e8",
            "instruction": "movups xmmword ptr [r8], xmm0"
          },
          {
            "addr": "1412871ec",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1412871ef",
            "instruction": "jz short loc_14128722B",
            "refs": [
              {
                "addr": "0x14128722b",
                "name": "loc_14128722B"
              }
            ]
          },
          {
            "addr": "1412871f1",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "1412871f5",
            "instruction": "mov rax, qword ptr [rbp+660h+var_1F0]"
          },
          {
            "addr": "1412871fc",
            "instruction": "mov rcx, [rbp+660h+var_1E0]"
          },
          {
            "addr": "141287203",
            "instruction": "movaps xmm0, [rbp+660h+var_1F0]"
          },
          {
            "addr": "14128720a",
            "instruction": "movups [rbp+660h+var_458], xmm0"
          },
          {
            "addr": "141287211",
            "instruction": "mov [rbp+660h+var_448], rcx"
          },
          {
            "addr": "141287218",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128721b",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287221",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287224",
            "instruction": "jnz short loc_14128724D",
            "refs": [
              {
                "addr": "0x14128724d",
                "name": "loc_14128724D"
              }
            ]
          },
          {
            "addr": "141287226",
            "instruction": "jmp loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "14128722b",
            "instruction": "mov qword ptr [rbp+660h+var_458], rax",
            "label": "loc_14128722B"
          },
          {
            "addr": "141287232",
            "instruction": "mov qword ptr [rbp+660h+var_458+8], 0"
          },
          {
            "addr": "14128723d",
            "instruction": "mov [rbp+660h+var_448], rdx"
          },
          {
            "addr": "141287244",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287247",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "14128724d",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_14128724D"
          },
          {
            "addr": "141287250",
            "instruction": "movaps [rbp+660h+var_1D0], xmm0"
          },
          {
            "addr": "141287257",
            "instruction": "mov rax, [rsi+8]"
          },
          {
            "addr": "14128725b",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128725e",
            "instruction": "jz short loc_14128726A",
            "refs": [
              {
                "addr": "0x14128726a",
                "name": "loc_14128726A"
              }
            ]
          },
          {
            "addr": "141287260",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141287264",
            "instruction": "mov rax, [rsi+8]"
          },
          {
            "addr": "141287268",
            "instruction": "jmp short loc_14128726C",
            "refs": [
              {
                "addr": "0x14128726c",
                "name": "loc_14128726C"
              }
            ]
          },
          {
            "addr": "14128726a",
            "instruction": "xor eax, eax",
            "label": "loc_14128726A"
          },
          {
            "addr": "14128726c",
            "instruction": "mov rcx, [rsi]",
            "label": "loc_14128726C"
          },
          {
            "addr": "14128726f",
            "instruction": "mov qword ptr [rbp+660h+var_1D0], rcx"
          },
          {
            "addr": "141287276",
            "instruction": "mov qword ptr [rbp+660h+var_1D0+8], rax"
          },
          {
            "addr": "14128727d",
            "instruction": "mov rax, [rsi+10h]"
          },
          {
            "addr": "141287281",
            "instruction": "mov qword ptr [rbp+660h+var_1C0], rax"
          },
          {
            "addr": "141287288",
            "instruction": "movups [rbp+660h+var_1C0+8], xmm0"
          },
          {
            "addr": "14128728f",
            "instruction": "mov rax, qword ptr [rbp+660h+var_C0+8]"
          },
          {
            "addr": "141287296",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287299",
            "instruction": "jz short loc_1412872A8",
            "refs": [
              {
                "addr": "0x1412872a8",
                "name": "loc_1412872A8"
              }
            ]
          },
          {
            "addr": "14128729b",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14128729f",
            "instruction": "mov rax, qword ptr [rbp+660h+var_C0+8]"
          },
          {
            "addr": "1412872a6",
            "instruction": "jmp short loc_1412872AA",
            "refs": [
              {
                "addr": "0x1412872aa",
                "name": "loc_1412872AA"
              }
            ]
          },
          {
            "addr": "1412872a8",
            "instruction": "xor eax, eax",
            "label": "loc_1412872A8"
          },
          {
            "addr": "1412872aa",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_C0]",
            "label": "loc_1412872AA"
          },
          {
            "addr": "1412872b1",
            "instruction": "mov rdx, [rbp+660h+var_B0]"
          },
          {
            "addr": "1412872b8",
            "instruction": "mov qword ptr [rbp+660h+var_1C0+8], rcx"
          },
          {
            "addr": "1412872bf",
            "instruction": "mov [rbp+660h+var_1B0], rax"
          },
          {
            "addr": "1412872c6",
            "instruction": "mov [rbp+660h+var_1A8], rdx"
          },
          {
            "addr": "1412872cd",
            "instruction": "movaps [rbp+660h+var_1A0], xmm0"
          },
          {
            "addr": "1412872d4",
            "instruction": "mov rax, [rsi+20h]"
          },
          {
            "addr": "1412872d8",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412872db",
            "instruction": "jz short loc_1412872E7",
            "refs": [
              {
                "addr": "0x1412872e7",
                "name": "loc_1412872E7"
              }
            ]
          },
          {
            "addr": "1412872dd",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1412872e1",
            "instruction": "mov rax, [rsi+20h]"
          },
          {
            "addr": "1412872e5",
            "instruction": "jmp short loc_1412872E9",
            "refs": [
              {
                "addr": "0x1412872e9",
                "name": "loc_1412872E9"
              }
            ]
          },
          {
            "addr": "1412872e7",
            "instruction": "xor eax, eax",
            "label": "loc_1412872E7"
          },
          {
            "addr": "1412872e9",
            "instruction": "mov rcx, [rsi+18h]",
            "label": "loc_1412872E9"
          },
          {
            "addr": "1412872ed",
            "instruction": "mov qword ptr [rbp+660h+var_1A0], rcx"
          },
          {
            "addr": "1412872f4",
            "instruction": "mov qword ptr [rbp+660h+var_1A0+8], rax"
          },
          {
            "addr": "1412872fb",
            "instruction": "mov rax, [rsi+28h]"
          },
          {
            "addr": "1412872ff",
            "instruction": "mov [rbp+660h+var_190], rax"
          },
          {
            "addr": "141287306",
            "instruction": "movups [rbp+660h+var_188], xmm0"
          },
          {
            "addr": "14128730d",
            "instruction": "mov rax, [rsi+40h]"
          },
          {
            "addr": "141287311",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287314",
            "instruction": "jz short loc_141287320",
            "refs": [
              {
                "addr": "0x141287320",
                "name": "loc_141287320"
              }
            ]
          },
          {
            "addr": "141287316",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14128731a",
            "instruction": "mov rax, [rsi+40h]"
          },
          {
            "addr": "14128731e",
            "instruction": "jmp short loc_141287322",
            "refs": [
              {
                "addr": "0x141287322",
                "name": "loc_141287322"
              }
            ]
          },
          {
            "addr": "141287320",
            "instruction": "xor eax, eax",
            "label": "loc_141287320"
          },
          {
            "addr": "141287322",
            "instruction": "mov rcx, [rsi+38h]",
            "label": "loc_141287322"
          },
          {
            "addr": "141287326",
            "instruction": "mov qword ptr [rbp+660h+var_188], rcx"
          },
          {
            "addr": "14128732d",
            "instruction": "mov qword ptr [rbp+660h+var_188+8], rax"
          },
          {
            "addr": "141287334",
            "instruction": "mov rax, [rsi+48h]"
          },
          {
            "addr": "141287338",
            "instruction": "mov [rbp+660h+var_178], rax"
          },
          {
            "addr": "14128733f",
            "instruction": "mov [rbp+660h+var_438], 0"
          },
          {
            "addr": "14128734a",
            "instruction": "lea rax, off_150323358",
            "refs": [
              {
                "addr": "0x150323358",
                "name": "off_150323358"
              }
            ]
          },
          {
            "addr": "141287351",
            "instruction": "mov [rbp+660h+var_440], rax"
          },
          {
            "addr": "141287358",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14128735f",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141287362",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287366",
            "instruction": "mov edx, 60h ; '`'",
            "label": "loc_141287366"
          },
          {
            "addr": "14128736b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287371",
            "instruction": "nop"
          },
          {
            "addr": "141287372",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "141287375",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287378",
            "instruction": "jz loc_141288442",
            "refs": [
              {
                "addr": "0x141288442",
                "name": "loc_141288442"
              }
            ]
          },
          {
            "addr": "14128737e",
            "instruction": "lea rax, [rbp+660h+var_1C0+8]",
            "label": "loc_14128737E"
          },
          {
            "addr": "141287385",
            "instruction": "movaps xmm0, [rbp+660h+var_1D0]"
          },
          {
            "addr": "14128738c",
            "instruction": "movups xmmword ptr [rbx], xmm0"
          },
          {
            "addr": "14128738f",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141287392",
            "instruction": "movaps [rbp+660h+var_1D0], xmm0"
          },
          {
            "addr": "141287399",
            "instruction": "movaps xmm1, [rbp+660h+var_1C0]"
          },
          {
            "addr": "1412873a0",
            "instruction": "mov qword ptr [rbp+660h+var_1C0], 0"
          },
          {
            "addr": "1412873ab",
            "instruction": "movups xmmword ptr [rbx+10h], xmm1"
          },
          {
            "addr": "1412873af",
            "instruction": "mov rcx, [rbp+660h+var_1B0]"
          },
          {
            "addr": "1412873b6",
            "instruction": "mov [rbx+20h], rcx"
          },
          {
            "addr": "1412873ba",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "1412873bd",
            "instruction": "mov rax, [rbp+660h+var_1A8]"
          },
          {
            "addr": "1412873c4",
            "instruction": "mov [rbx+28h], rax"
          },
          {
            "addr": "1412873c8",
            "instruction": "mov [rbp+660h+var_1A8], 0"
          },
          {
            "addr": "1412873d3",
            "instruction": "movups xmmword ptr [rbx+30h], xmm0"
          },
          {
            "addr": "1412873d7",
            "instruction": "mov rax, qword ptr [rbp+660h+var_1A0+8]"
          },
          {
            "addr": "1412873de",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412873e1",
            "instruction": "jz short loc_1412873F0",
            "refs": [
              {
                "addr": "0x1412873f0",
                "name": "loc_1412873F0"
              }
            ]
          },
          {
            "addr": "1412873e3",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1412873e7",
            "instruction": "mov rax, qword ptr [rbp+660h+var_1A0+8]"
          },
          {
            "addr": "1412873ee",
            "instruction": "jmp short loc_1412873F2",
            "refs": [
              {
                "addr": "0x1412873f2",
                "name": "loc_1412873F2"
              }
            ]
          },
          {
            "addr": "1412873f0",
            "instruction": "xor eax, eax",
            "label": "loc_1412873F0"
          },
          {
            "addr": "1412873f2",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_1A0]",
            "label": "loc_1412873F2"
          },
          {
            "addr": "1412873f9",
            "instruction": "mov [rbx+30h], rcx"
          },
          {
            "addr": "1412873fd",
            "instruction": "mov [rbx+38h], rax"
          },
          {
            "addr": "141287401",
            "instruction": "mov rax, [rbp+660h+var_190]"
          },
          {
            "addr": "141287408",
            "instruction": "mov [rbx+40h], rax"
          },
          {
            "addr": "14128740c",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14128740f",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287415",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "141287418",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "14128741e",
            "instruction": "movups xmmword ptr [rbx+48h], xmm0"
          },
          {
            "addr": "141287422",
            "instruction": "mov rax, qword ptr [rbp+660h+var_188+8]"
          },
          {
            "addr": "141287429",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128742c",
            "instruction": "jz short loc_14128743B",
            "refs": [
              {
                "addr": "0x14128743b",
                "name": "loc_14128743B"
              }
            ]
          },
          {
            "addr": "14128742e",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141287432",
            "instruction": "mov rax, qword ptr [rbp+660h+var_188+8]"
          },
          {
            "addr": "141287439",
            "instruction": "jmp short loc_14128743D",
            "refs": [
              {
                "addr": "0x14128743d",
                "name": "loc_14128743D"
              }
            ]
          },
          {
            "addr": "14128743b",
            "instruction": "xor eax, eax",
            "label": "loc_14128743B"
          },
          {
            "addr": "14128743d",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_188]",
            "label": "loc_14128743D"
          },
          {
            "addr": "141287444",
            "instruction": "mov [rbx+48h], rcx"
          },
          {
            "addr": "141287448",
            "instruction": "mov [rbx+50h], rax"
          },
          {
            "addr": "14128744c",
            "instruction": "mov rax, [rbp+660h+var_178]"
          },
          {
            "addr": "141287453",
            "instruction": "mov [rbx+58h], rax"
          },
          {
            "addr": "141287457",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14128745a",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287460",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "141287463",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287469",
            "instruction": "mov [rbp+660h+var_438], rbx"
          },
          {
            "addr": "141287470",
            "instruction": "mov rcx, [rdi]"
          },
          {
            "addr": "141287473",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141287476",
            "instruction": "mov rax, [rax+8A0h]"
          },
          {
            "addr": "14128747d",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287484",
            "instruction": "mov [rbp+660h+var_5C], 1"
          },
          {
            "addr": "14128748b",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "label": "loc_14128748B",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "14128748d",
            "instruction": "nop"
          },
          {
            "addr": "14128748e",
            "instruction": "mov ebx, eax"
          },
          {
            "addr": "141287490",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141287493",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287496",
            "instruction": "jz loc_1412875B3",
            "refs": [
              {
                "addr": "0x1412875b3",
                "name": "loc_1412875B3"
              }
            ]
          },
          {
            "addr": "14128749c",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14128749f",
            "instruction": "jnz short loc_1412874AE",
            "refs": [
              {
                "addr": "0x1412874ae",
                "name": "loc_1412874AE"
              }
            ]
          },
          {
            "addr": "1412874a1",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_1412874A1",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "1412874a8",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412874ae",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_1412874AE"
          },
          {
            "addr": "1412874b2",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412874b5",
            "instruction": "mov rax, [rax+210h]"
          },
          {
            "addr": "1412874bc",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412874c3",
            "instruction": "mov [rbp+660h+var_5C], 1"
          },
          {
            "addr": "1412874ca",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "1412874cc",
            "instruction": "nop"
          },
          {
            "addr": "1412874cd",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "1412874d0",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412874d3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412874d6",
            "instruction": "jz loc_1412875D1",
            "refs": [
              {
                "addr": "0x1412875d1",
                "name": "loc_1412875D1"
              }
            ]
          },
          {
            "addr": "1412874dc",
            "instruction": "cmp byte ptr [rax], 0"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 1400
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "1412874df",
            "instruction": "jnz short loc_1412874EE",
            "refs": [
              {
                "addr": "0x1412874ee",
                "name": "loc_1412874EE"
              }
            ]
          },
          {
            "addr": "1412874e1",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_1412874E1",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "1412874e8",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412874ee",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_1412874EE"
          },
          {
            "addr": "1412874f2",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412874f5",
            "instruction": "mov rax, [rax+288h]"
          },
          {
            "addr": "1412874fc",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287503",
            "instruction": "mov [rbp+660h+var_5C], 1"
          },
          {
            "addr": "14128750a",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "14128750c",
            "instruction": "nop"
          },
          {
            "addr": "14128750d",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_14128750D"
          },
          {
            "addr": "141287510",
            "instruction": "movaps [rbp+660h+var_100], xmm0"
          },
          {
            "addr": "141287517",
            "instruction": "mov [rbp+660h+var_F0], 0"
          },
          {
            "addr": "141287522",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "141287526",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141287529",
            "instruction": "jz loc_1412875EF",
            "refs": [
              {
                "addr": "0x1412875ef",
                "name": "loc_1412875EF"
              }
            ]
          },
          {
            "addr": "14128752f",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "141287533",
            "instruction": "mov r15, qword ptr [rbp+660h+var_100+8]"
          },
          {
            "addr": "14128753a",
            "instruction": "movups xmm0, xmmword ptr [rax+8]"
          },
          {
            "addr": "14128753e",
            "instruction": "mov rcx, [rax+8]"
          },
          {
            "addr": "141287542",
            "instruction": "movaps [rbp+660h+var_100], xmm0"
          },
          {
            "addr": "141287549",
            "instruction": "test r15, r15"
          },
          {
            "addr": "14128754c",
            "instruction": "jz short loc_14128758E",
            "refs": [
              {
                "addr": "0x14128758e",
                "name": "loc_14128758E"
              }
            ]
          },
          {
            "addr": "14128754e",
            "instruction": "lock dec dword ptr [r15+8]"
          },
          {
            "addr": "141287553",
            "instruction": "jnz short loc_141287587",
            "refs": [
              {
                "addr": "0x141287587",
                "name": "loc_141287587"
              }
            ]
          },
          {
            "addr": "141287555",
            "instruction": "mov rcx, [r15]"
          },
          {
            "addr": "141287558",
            "instruction": "mov rdx, [rcx]"
          },
          {
            "addr": "14128755b",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "14128755e",
            "instruction": "mov r12, rax"
          },
          {
            "addr": "141287561",
            "instruction": "mov rax, rdx"
          },
          {
            "addr": "141287564",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128756a",
            "instruction": "mov rax, r12"
          },
          {
            "addr": "14128756d",
            "instruction": "lock dec dword ptr [r15+0Ch]"
          },
          {
            "addr": "141287572",
            "instruction": "jnz short loc_141287587",
            "refs": [
              {
                "addr": "0x141287587",
                "name": "loc_141287587"
              }
            ]
          },
          {
            "addr": "141287574",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "141287577",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128757b",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "14128757e",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287584",
            "instruction": "mov rax, r12"
          },
          {
            "addr": "141287587",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_100]",
            "label": "loc_141287587"
          },
          {
            "addr": "14128758e",
            "instruction": "test rcx, rcx",
            "label": "loc_14128758E"
          },
          {
            "addr": "141287591",
            "instruction": "jz short loc_14128759A",
            "refs": [
              {
                "addr": "0x14128759a",
                "name": "loc_14128759A"
              }
            ]
          },
          {
            "addr": "141287593",
            "instruction": "mov [rbp+660h+var_F0], rax",
            "label": "loc_141287593"
          },
          {
            "addr": "14128759a",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0+8]",
            "label": "loc_14128759A"
          },
          {
            "addr": "1412875a1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412875a4",
            "instruction": "jz short loc_14128760C",
            "refs": [
              {
                "addr": "0x14128760c",
                "name": "loc_14128760C"
              }
            ]
          },
          {
            "addr": "1412875a6",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1412875aa",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "1412875b1",
            "instruction": "jmp short loc_14128760E",
            "refs": [
              {
                "addr": "0x14128760e",
                "name": "loc_14128760E"
              }
            ]
          },
          {
            "addr": "1412875b3",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_1412875B3",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "1412875ba",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412875c0",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412875c3",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412875c6",
            "instruction": "jz loc_1412874A1",
            "refs": [
              {
                "addr": "0x1412874a1",
                "name": "loc_1412874A1"
              }
            ]
          },
          {
            "addr": "1412875cc",
            "instruction": "jmp loc_1412874AE",
            "refs": [
              {
                "addr": "0x1412874ae",
                "name": "loc_1412874AE"
              }
            ]
          },
          {
            "addr": "1412875d1",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_1412875D1",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "1412875d8",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412875de",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412875e1",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412875e4",
            "instruction": "jz loc_1412874E1",
            "refs": [
              {
                "addr": "0x1412874e1",
                "name": "loc_1412874E1"
              }
            ]
          },
          {
            "addr": "1412875ea",
            "instruction": "jmp loc_1412874EE",
            "refs": [
              {
                "addr": "0x1412874ee",
                "name": "loc_1412874EE"
              }
            ]
          },
          {
            "addr": "1412875ef",
            "instruction": "mov rcx, [rax+8]",
            "label": "loc_1412875EF"
          },
          {
            "addr": "1412875f3",
            "instruction": "mov qword ptr [rbp+660h+var_100], rcx"
          },
          {
            "addr": "1412875fa",
            "instruction": "mov qword ptr [rbp+660h+var_100+8], 0"
          },
          {
            "addr": "141287605",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141287608",
            "instruction": "jnz short loc_141287593",
            "refs": [
              {
                "addr": "0x141287593",
                "name": "loc_141287593"
              }
            ]
          },
          {
            "addr": "14128760a",
            "instruction": "jmp short loc_14128759A",
            "refs": [
              {
                "addr": "0x14128759a",
                "name": "loc_14128759A"
              }
            ]
          },
          {
            "addr": "14128760c",
            "instruction": "xor eax, eax",
            "label": "loc_14128760C"
          },
          {
            "addr": "14128760e",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_A0]",
            "label": "loc_14128760E"
          },
          {
            "addr": "141287615",
            "instruction": "mov rdx, [rbp+660h+var_90]"
          },
          {
            "addr": "14128761c",
            "instruction": "mov qword ptr [rbp+660h+var_2B0], rcx"
          },
          {
            "addr": "141287623",
            "instruction": "mov qword ptr [rbp+660h+var_2B0+8], rax"
          },
          {
            "addr": "14128762a",
            "instruction": "mov [rbp+660h+var_2A0], rdx"
          },
          {
            "addr": "141287631",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141287634",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "14128763a",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "14128763d",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287643",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141287646",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287649",
            "instruction": "jz loc_141287792",
            "refs": [
              {
                "addr": "0x141287792",
                "name": "loc_141287792"
              }
            ]
          },
          {
            "addr": "14128764f",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287652",
            "instruction": "jnz short loc_141287661",
            "refs": [
              {
                "addr": "0x141287661",
                "name": "loc_141287661"
              }
            ]
          },
          {
            "addr": "141287654",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141287654",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "14128765b",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141287661",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141287661"
          },
          {
            "addr": "141287665",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141287668",
            "instruction": "mov rax, [rax+3F8h]"
          },
          {
            "addr": "14128766f",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287676",
            "instruction": "mov [rbp+660h+var_67], 1"
          },
          {
            "addr": "14128767d",
            "instruction": "lea rdx, [rbp+660h+var_2E0]",
            "label": "loc_14128767D"
          },
          {
            "addr": "141287684",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "141287687",
            "instruction": "nop"
          },
          {
            "addr": "141287688",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14128768b",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128768e",
            "instruction": "jz loc_1412877B0",
            "refs": [
              {
                "addr": "0x1412877b0",
                "name": "loc_1412877B0"
              }
            ]
          },
          {
            "addr": "141287694",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287697",
            "instruction": "jnz short loc_1412876A6",
            "refs": [
              {
                "addr": "0x1412876a6",
                "name": "loc_1412876A6"
              }
            ]
          },
          {
            "addr": "141287699",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141287699",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "1412876a0",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412876a6",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_1412876A6"
          },
          {
            "addr": "1412876aa",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412876ad",
            "instruction": "mov rax, [rax+288h]"
          },
          {
            "addr": "1412876b4",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412876bb",
            "instruction": "mov [rbp+660h+var_5A], 1"
          },
          {
            "addr": "1412876c2",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "label": "loc_1412876C2",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "1412876c4",
            "instruction": "nop"
          },
          {
            "addr": "1412876c5",
            "instruction": "mov r15, rax"
          },
          {
            "addr": "1412876c8",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1412876cf",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412876d2",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412876d6",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412876dd",
            "instruction": "mov [rbp+660h+var_5A], 1"
          },
          {
            "addr": "1412876e4",
            "instruction": "mov edx, 40h ; '@'"
          },
          {
            "addr": "1412876e9",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "1412876ec",
            "instruction": "nop"
          },
          {
            "addr": "1412876ed",
            "instruction": "mov r13, rax",
            "label": "loc_1412876ED"
          },
          {
            "addr": "1412876f0",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412876f3",
            "instruction": "jz loc_141288452",
            "refs": [
              {
                "addr": "0x141288452",
                "name": "loc_141288452"
              }
            ]
          },
          {
            "addr": "1412876f9",
            "instruction": "mov rax, 100000001h",
            "label": "loc_1412876F9"
          },
          {
            "addr": "141287703",
            "instruction": "mov [r13+8], rax"
          },
          {
            "addr": "141287707",
            "instruction": "lea rax, off_150323390",
            "refs": [
              {
                "addr": "0x150323390",
                "name": "off_150323390"
              }
            ]
          },
          {
            "addr": "14128770e",
            "instruction": "mov [r13+0], rax"
          },
          {
            "addr": "141287712",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141287715",
            "instruction": "movaps [rbp+660h+var_E0], xmm0"
          },
          {
            "addr": "14128771c",
            "instruction": "mov [rbp+660h+var_D0], 0"
          },
          {
            "addr": "141287727",
            "instruction": "mov rax, [r15+10h]"
          },
          {
            "addr": "14128772b",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128772e",
            "instruction": "jz loc_1412877CE",
            "refs": [
              {
                "addr": "0x1412877ce",
                "name": "loc_1412877CE"
              }
            ]
          },
          {
            "addr": "141287734",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141287738",
            "instruction": "mov r12, qword ptr [rbp+660h+var_E0+8]"
          },
          {
            "addr": "14128773f",
            "instruction": "movups xmm0, xmmword ptr [r15+8]"
          },
          {
            "addr": "141287744",
            "instruction": "mov rax, [r15+8]"
          },
          {
            "addr": "141287748",
            "instruction": "movaps [rbp+660h+var_E0], xmm0"
          },
          {
            "addr": "14128774f",
            "instruction": "test r12, r12"
          },
          {
            "addr": "141287752",
            "instruction": "jz loc_1412877E4",
            "refs": [
              {
                "addr": "0x1412877e4",
                "name": "loc_1412877E4"
              }
            ]
          },
          {
            "addr": "141287758",
            "instruction": "lock dec dword ptr [r12+8]"
          },
          {
            "addr": "14128775e",
            "instruction": "jnz short loc_141287789",
            "refs": [
              {
                "addr": "0x141287789",
                "name": "loc_141287789"
              }
            ]
          },
          {
            "addr": "141287760",
            "instruction": "mov rax, [r12]"
          },
          {
            "addr": "141287764",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287767",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "14128776a",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287770",
            "instruction": "lock dec dword ptr [r12+0Ch]"
          },
          {
            "addr": "141287776",
            "instruction": "jnz short loc_141287789",
            "refs": [
              {
                "addr": "0x141287789",
                "name": "loc_141287789"
              }
            ]
          },
          {
            "addr": "141287778",
            "instruction": "mov rax, [r12]"
          },
          {
            "addr": "14128777c",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287780",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "141287783",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287789",
            "instruction": "mov rax, qword ptr [rbp+660h+var_E0]",
            "label": "loc_141287789"
          },
          {
            "addr": "141287790",
            "instruction": "jmp short loc_1412877E4",
            "refs": [
              {
                "addr": "0x1412877e4",
                "name": "loc_1412877E4"
              }
            ]
          },
          {
            "addr": "141287792",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141287792",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141287799",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "14128779f",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412877a2",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412877a5",
            "instruction": "jz loc_141287654",
            "refs": [
              {
                "addr": "0x141287654",
                "name": "loc_141287654"
              }
            ]
          },
          {
            "addr": "1412877ab",
            "instruction": "jmp loc_141287661",
            "refs": [
              {
                "addr": "0x141287661",
                "name": "loc_141287661"
              }
            ]
          },
          {
            "addr": "1412877b0",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_1412877B0",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "1412877b7",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1412877bd",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1412877c0",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412877c3",
            "instruction": "jz loc_141287699",
            "refs": [
              {
                "addr": "0x141287699",
                "name": "loc_141287699"
              }
            ]
          },
          {
            "addr": "1412877c9",
            "instruction": "jmp loc_1412876A6",
            "refs": [
              {
                "addr": "0x1412876a6",
                "name": "loc_1412876A6"
              }
            ]
          },
          {
            "addr": "1412877ce",
            "instruction": "mov rax, [r15+8]",
            "label": "loc_1412877CE"
          },
          {
            "addr": "1412877d2",
            "instruction": "mov qword ptr [rbp+660h+var_E0], rax"
          },
          {
            "addr": "1412877d9",
            "instruction": "mov qword ptr [rbp+660h+var_E0+8], 0"
          },
          {
            "addr": "1412877e4",
            "instruction": "test rax, rax",
            "label": "loc_1412877E4"
          },
          {
            "addr": "1412877e7",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412877ed",
            "instruction": "mov [rbp+660h+var_D0], r15"
          },
          {
            "addr": "1412877f4",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412877f7",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412877fd",
            "instruction": "mov rax, qword ptr [rbp+660h+var_C0+8]"
          },
          {
            "addr": "141287804",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287807",
            "instruction": "jz short loc_141287816",
            "refs": [
              {
                "addr": "0x141287816",
                "name": "loc_141287816"
              }
            ]
          },
          {
            "addr": "141287809",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14128780d",
            "instruction": "mov rax, qword ptr [rbp+660h+var_C0+8]"
          },
          {
            "addr": "141287814",
            "instruction": "jmp short loc_141287818",
            "refs": [
              {
                "addr": "0x141287818",
                "name": "loc_141287818"
              }
            ]
          },
          {
            "addr": "141287816",
            "instruction": "xor eax, eax",
            "label": "loc_141287816"
          },
          {
            "addr": "141287818",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_C0]",
            "label": "loc_141287818"
          },
          {
            "addr": "14128781f",
            "instruction": "mov rdx, [rbp+660h+var_B0]"
          },
          {
            "addr": "141287826",
            "instruction": "mov qword ptr [rbp+660h+var_240], rcx"
          },
          {
            "addr": "14128782d",
            "instruction": "mov qword ptr [rbp+660h+var_240+8], rax"
          },
          {
            "addr": "141287834",
            "instruction": "mov [rbp+660h+var_230], rdx"
          },
          {
            "addr": "14128783b",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14128783e",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287844",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "141287847",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "14128784d",
            "instruction": "mov [rbp+660h+var_80], r13",
            "label": "loc_14128784D"
          },
          {
            "addr": "141287854",
            "instruction": "add r13, 10h"
          },
          {
            "addr": "141287858",
            "instruction": "lea r15, [rbp+660h+var_240]"
          },
          {
            "addr": "14128785f",
            "instruction": "lea r12, [rbp+660h+var_E0]"
          },
          {
            "addr": "141287866",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "141287869",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "14128786c",
            "instruction": "mov r8, r12"
          },
          {
            "addr": "14128786f",
            "instruction": "call sub_1435A1C30",
            "refs": [
              {
                "addr": "0x1435a1c30",
                "name": "sub_1435A1C30"
              }
            ]
          },
          {
            "addr": "141287874",
            "instruction": "nop"
          },
          {
            "addr": "141287875",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141287878",
            "instruction": "movaps [rbp+660h+var_330], xmm0"
          },
          {
            "addr": "14128787f",
            "instruction": "mov [rbp+660h+var_340], r13"
          },
          {
            "addr": "141287886",
            "instruction": "mov rax, [rbp+660h+var_80]"
          },
          {
            "addr": "14128788d",
            "instruction": "mov [rbp+660h+var_338], rax"
          },
          {
            "addr": "141287894",
            "instruction": "mov [rbp+660h+var_66], 1"
          },
          {
            "addr": "14128789b",
            "instruction": "lea rcx, [rbp+660h+var_640]",
            "label": "loc_14128789B"
          },
          {
            "addr": "14128789f",
            "instruction": "lea rdx, [rbp+660h+var_340]"
          },
          {
            "addr": "1412878a6",
            "instruction": "call sub_1435A1970",
            "refs": [
              {
                "addr": "0x1435a1970",
                "name": "sub_1435A1970"
              }
            ]
          },
          {
            "addr": "1412878ab",
            "instruction": "nop"
          },
          {
            "addr": "1412878ac",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1412878b3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412878b6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412878ba",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412878c1",
            "instruction": "mov [rbp+660h+var_59], 1"
          },
          {
            "addr": "1412878c8",
            "instruction": "mov edx, 160h",
            "label": "loc_1412878C8"
          },
          {
            "addr": "1412878cd",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "1412878d0",
            "instruction": "nop"
          },
          {
            "addr": "1412878d1",
            "instruction": "test rax, rax",
            "label": "loc_1412878D1"
          },
          {
            "addr": "1412878d4",
            "instruction": "jz loc_141288469",
            "refs": [
              {
                "addr": "0x141288469",
                "name": "loc_141288469"
              }
            ]
          },
          {
            "addr": "1412878da",
            "instruction": "mov [rbp+660h+var_80], rax",
            "label": "loc_1412878DA"
          },
          {
            "addr": "1412878e1",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1412878e4",
            "instruction": "movaps [rbp+660h+var_E0], xmm0"
          },
          {
            "addr": "1412878eb",
            "instruction": "mov [rbp+660h+var_D0], 0"
          },
          {
            "addr": "1412878f6",
            "instruction": "mov rax, [r14+10h]"
          },
          {
            "addr": "1412878fa",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412878fd",
            "instruction": "jz short loc_141287957",
            "refs": [
              {
                "addr": "0x141287957",
                "name": "loc_141287957"
              }
            ]
          },
          {
            "addr": "1412878ff",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141287903",
            "instruction": "mov r13, qword ptr [rbp+660h+var_E0+8]"
          },
          {
            "addr": "14128790a",
            "instruction": "movups xmm0, xmmword ptr [r14+8]"
          },
          {
            "addr": "14128790f",
            "instruction": "mov rax, [r14+8]"
          },
          {
            "addr": "141287913",
            "instruction": "movaps [rbp+660h+var_E0], xmm0"
          },
          {
            "addr": "14128791a",
            "instruction": "test r13, r13"
          },
          {
            "addr": "14128791d",
            "instruction": "jz short loc_14128796D",
            "refs": [
              {
                "addr": "0x14128796d",
                "name": "loc_14128796D"
              }
            ]
          },
          {
            "addr": "14128791f",
            "instruction": "lock dec dword ptr [r13+8]"
          },
          {
            "addr": "141287924",
            "instruction": "jnz short loc_14128794E",
            "refs": [
              {
                "addr": "0x14128794e",
                "name": "loc_14128794E"
              }
            ]
          },
          {
            "addr": "141287926",
            "instruction": "mov rax, [r13+0]"
          },
          {
            "addr": "14128792a",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14128792d",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "141287930",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287936",
            "instruction": "lock dec dword ptr [r13+0Ch]"
          },
          {
            "addr": "14128793b",
            "instruction": "jnz short loc_14128794E",
            "refs": [
              {
                "addr": "0x14128794e",
                "name": "loc_14128794E"
              }
            ]
          },
          {
            "addr": "14128793d",
            "instruction": "mov rax, [r13+0]"
          },
          {
            "addr": "141287941",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287945",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "141287948",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128794e",
            "instruction": "mov rax, qword ptr [rbp+660h+var_E0]",
            "label": "loc_14128794E"
          },
          {
            "addr": "141287955",
            "instruction": "jmp short loc_14128796D",
            "refs": [
              {
                "addr": "0x14128796d",
                "name": "loc_14128796D"
              }
            ]
          },
          {
            "addr": "141287957",
            "instruction": "mov rax, [r14+8]",
            "label": "loc_141287957"
          },
          {
            "addr": "14128795b",
            "instruction": "mov qword ptr [rbp+660h+var_E0], rax"
          },
          {
            "addr": "141287962",
            "instruction": "mov qword ptr [rbp+660h+var_E0+8], 0"
          },
          {
            "addr": "14128796d",
            "instruction": "test rax, rax",
            "label": "loc_14128796D"
          },
          {
            "addr": "141287970",
            "instruction": "mov rcx, [rbp+660h+var_80]"
          },
          {
            "addr": "141287977",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "14128797d",
            "instruction": "mov [rbp+660h+var_D0], r14"
          },
          {
            "addr": "141287984",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287987",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "14128798d",
            "instruction": "movaps xmm0, [rbp+660h+var_100]"
          },
          {
            "addr": "141287994",
            "instruction": "mov rax, qword ptr [rbp+660h+var_100]"
          },
          {
            "addr": "14128799b",
            "instruction": "mov rdx, [rbp+660h+var_F0]"
          },
          {
            "addr": "1412879a2",
            "instruction": "xorps xmm1, xmm1"
          },
          {
            "addr": "1412879a5",
            "instruction": "movaps [rbp+660h+var_100], xmm1"
          },
          {
            "addr": "1412879ac",
            "instruction": "mov [rbp+660h+var_F0], 0"
          },
          {
            "addr": "1412879b7",
            "instruction": "movaps [rbp+660h+var_240], xmm0"
          },
          {
            "addr": "1412879be",
            "instruction": "mov [rbp+660h+var_230], rdx"
          },
          {
            "addr": "1412879c5",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412879c8",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412879ce",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1412879d1",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "1412879d7",
            "instruction": "mov [rsp+6E0h+var_6A8], bl",
            "label": "loc_1412879D7"
          },
          {
            "addr": "1412879db",
            "instruction": "lea rax, [rbp+660h+var_300]"
          },
          {
            "addr": "1412879e2",
            "instruction": "mov [rsp+6E0h+var_6B0], rax"
          },
          {
            "addr": "1412879e7",
            "instruction": "mov [rsp+6E0h+var_6B8], r12"
          },
          {
            "addr": "1412879ec",
            "instruction": "mov [rsp+6E0h+var_6C0], r15"
          },
          {
            "addr": "1412879f1",
            "instruction": "lea rdx, [rbp+660h+var_640]"
          },
          {
            "addr": "1412879f5",
            "instruction": "lea r8, [rbp+660h+var_2E0]"
          },
          {
            "addr": "1412879fc",
            "instruction": "lea r9, [rbp+660h+var_2B0]"
          },
          {
            "addr": "141287a03",
            "instruction": "call sub_143599110",
            "refs": [
              {
                "addr": "0x143599110",
                "name": "sub_143599110"
              }
            ]
          },
          {
            "addr": "141287a08",
            "instruction": "nop"
          },
          {
            "addr": "141287a09",
            "instruction": "xorps xmm6, xmm6",
            "label": "loc_141287A09"
          },
          {
            "addr": "141287a0c",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_240+8]"
          },
          {
            "addr": "141287a13",
            "instruction": "movaps [rbp+660h+var_240], xmm6"
          },
          {
            "addr": "141287a1a",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141287a1d",
            "instruction": "mov r14, [rbp+660h+var_80]"
          },
          {
            "addr": "141287a24",
            "instruction": "jz short loc_141287A93",
            "refs": [
              {
                "addr": "0x141287a93",
                "name": "loc_141287A93"
              }
            ]
          },
          {
            "addr": "141287a26",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141287a2a",
            "instruction": "jnz short loc_141287A51",
            "refs": [
              {
                "addr": "0x141287a51",
                "name": "loc_141287A51"
              }
            ]
          },
          {
            "addr": "141287a2c",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141287a2f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287a32",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141287a35",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287a3b",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141287a3f",
            "instruction": "jnz short loc_141287A51",
            "refs": [
              {
                "addr": "0x141287a51",
                "name": "loc_141287A51"
              }
            ]
          },
          {
            "addr": "141287a41",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141287a44",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287a48",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141287a4b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287a51",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_240+8]",
            "label": "loc_141287A51"
          },
          {
            "addr": "141287a58",
            "instruction": "mov [rbp+660h+var_230], 0"
          },
          {
            "addr": "141287a63",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141287a66",
            "instruction": "jz short loc_141287A93",
            "refs": [
              {
                "addr": "0x141287a93",
                "name": "loc_141287A93"
              }
            ]
          },
          {
            "addr": "141287a68",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141287a6c",
            "instruction": "jnz short loc_141287A93",
            "refs": [
              {
                "addr": "0x141287a93",
                "name": "loc_141287A93"
              }
            ]
          },
          {
            "addr": "141287a6e",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141287a71",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287a74",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141287a77",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287a7d",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141287a81",
            "instruction": "jnz short loc_141287A93",
            "refs": [
              {
                "addr": "0x141287a93",
                "name": "loc_141287A93"
              }
            ]
          },
          {
            "addr": "141287a83",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141287a86",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287a8a",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141287a8d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287a93",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_E0+8]",
            "label": "loc_141287A93"
          },
          {
            "addr": "141287a9a",
            "instruction": "movaps [rbp+660h+var_E0], xmm6"
          },
          {
            "addr": "141287aa1",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141287aa4",
            "instruction": "jz short loc_141287B13",
            "refs": [
              {
                "addr": "0x141287b13",
                "name": "loc_141287B13"
              }
            ]
          },
          {
            "addr": "141287aa6",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141287aaa",
            "instruction": "jnz short loc_141287AD1",
            "refs": [
              {
                "addr": "0x141287ad1",
                "name": "loc_141287AD1"
              }
            ]
          },
          {
            "addr": "141287aac",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141287aaf",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287ab2",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141287ab5",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287abb",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141287abf",
            "instruction": "jnz short loc_141287AD1",
            "refs": [
              {
                "addr": "0x141287ad1",
                "name": "loc_141287AD1"
              }
            ]
          },
          {
            "addr": "141287ac1",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141287ac4",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287ac8",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141287acb",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287ad1",
            "instruction": "mov rbx, qword ptr [rbp+660h+var_E0+8]",
            "label": "loc_141287AD1"
          },
          {
            "addr": "141287ad8",
            "instruction": "mov [rbp+660h+var_D0], 0"
          },
          {
            "addr": "141287ae3",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141287ae6",
            "instruction": "jz short loc_141287B13",
            "refs": [
              {
                "addr": "0x141287b13",
                "name": "loc_141287B13"
              }
            ]
          },
          {
            "addr": "141287ae8",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "141287aec",
            "instruction": "jnz short loc_141287B13",
            "refs": [
              {
                "addr": "0x141287b13",
                "name": "loc_141287B13"
              }
            ]
          },
          {
            "addr": "141287aee",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141287af1",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287af4",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141287af7",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287afd",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "141287b01",
            "instruction": "jnz short loc_141287B13",
            "refs": [
              {
                "addr": "0x141287b13",
                "name": "loc_141287B13"
              }
            ]
          },
          {
            "addr": "141287b03",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "141287b06",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287b0a",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "141287b0d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287b13",
            "instruction": "mov [rbp+660h+var_400], r14",
            "label": "loc_141287B13"
          },
          {
            "addr": "141287b1a",
            "instruction": "movups xmm0, [rbp+660h+var_300]"
          },
          {
            "addr": "141287b21",
            "instruction": "movups [rbp+660h+var_3F8], xmm0"
          },
          {
            "addr": "141287b28",
            "instruction": "mov rax, [rbp+660h+var_2F0]"
          },
          {
            "addr": "141287b2f",
            "instruction": "mov [rbp+660h+var_3E8], rax"
          },
          {
            "addr": "141287b36",
            "instruction": "mov eax, [rdi+8]"
          },
          {
            "addr": "141287b39",
            "instruction": "mov [rbp+660h+var_3E0], eax"
          },
          {
            "addr": "141287b3f",
            "instruction": "mov rax, [rdi+10h]"
          },
          {
            "addr": "141287b43",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141287b46",
            "instruction": "movups [rbp+660h+var_3C8], xmm0"
          },
          {
            "addr": "141287b4d",
            "instruction": "movups [rbp+660h+var_3D8], xmm0"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 1750
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "141287b54",
            "instruction": "movups xmm0, xmmword ptr [rax]"
          },
          {
            "addr": "141287b57",
            "instruction": "movups xmm1, xmmword ptr [rax+10h]"
          },
          {
            "addr": "141287b5b",
            "instruction": "movups [rbp+660h+var_3C8], xmm1"
          },
          {
            "addr": "141287b62",
            "instruction": "movups [rbp+660h+var_3D8], xmm0"
          },
          {
            "addr": "141287b69",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "141287b71",
            "instruction": "mov qword ptr [rax+18h], 0Fh"
          },
          {
            "addr": "141287b79",
            "instruction": "mov byte ptr [rax], 0"
          },
          {
            "addr": "141287b7c",
            "instruction": "mov rax, [rdi+18h]"
          },
          {
            "addr": "141287b80",
            "instruction": "mov [rbp+660h+var_3B8], rax"
          },
          {
            "addr": "141287b87",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "141287b8e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287b91",
            "instruction": "jz short loc_141287BA0",
            "refs": [
              {
                "addr": "0x141287ba0",
                "name": "loc_141287BA0"
              }
            ]
          },
          {
            "addr": "141287b93",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "141287b97",
            "instruction": "mov rax, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "141287b9e",
            "instruction": "jmp short loc_141287BA2",
            "refs": [
              {
                "addr": "0x141287ba2",
                "name": "loc_141287BA2"
              }
            ]
          },
          {
            "addr": "141287ba0",
            "instruction": "xor eax, eax",
            "label": "loc_141287BA0"
          },
          {
            "addr": "141287ba2",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_A0]",
            "label": "loc_141287BA2"
          },
          {
            "addr": "141287ba9",
            "instruction": "mov rdx, [rbp+660h+var_90]"
          },
          {
            "addr": "141287bb0",
            "instruction": "mov [rbp+660h+var_3B0], rcx"
          },
          {
            "addr": "141287bb7",
            "instruction": "mov [rbp+660h+var_3A8], rax"
          },
          {
            "addr": "141287bbe",
            "instruction": "mov [rbp+660h+var_3A0], rdx"
          },
          {
            "addr": "141287bc5",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141287bc8",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287bce",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "141287bd1",
            "instruction": "jz loc_141288391",
            "refs": [
              {
                "addr": "0x141288391",
                "name": "loc_141288391"
              }
            ]
          },
          {
            "addr": "141287bd7",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141287bda",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287bdd",
            "instruction": "jz short loc_141287C43",
            "refs": [
              {
                "addr": "0x141287c43",
                "name": "loc_141287C43"
              }
            ]
          },
          {
            "addr": "141287bdf",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287be2",
            "instruction": "jnz short loc_141287BF1",
            "refs": [
              {
                "addr": "0x141287bf1",
                "name": "loc_141287BF1"
              }
            ]
          },
          {
            "addr": "141287be4",
            "instruction": "mov rax, cs:qword_1539A8AA0",
            "label": "loc_141287BE4",
            "refs": [
              {
                "addr": "0x1539a8aa0",
                "name": "qword_1539A8AA0"
              }
            ]
          },
          {
            "addr": "141287beb",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141287bf1",
            "instruction": "mov rcx, [rsi+10h]",
            "label": "loc_141287BF1"
          },
          {
            "addr": "141287bf5",
            "instruction": "lea rdx, [rbp+660h+var_398]"
          },
          {
            "addr": "141287bfc",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141287bff",
            "instruction": "mov rax, [rax+4D8h]"
          },
          {
            "addr": "141287c06",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_141287C06",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287c0c",
            "instruction": "nop"
          },
          {
            "addr": "141287c0d",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_141287C0D"
          },
          {
            "addr": "141287c10",
            "instruction": "movaps [rbp+660h+var_380], xmm0"
          },
          {
            "addr": "141287c17",
            "instruction": "mov rax, [rdi+30h]"
          },
          {
            "addr": "141287c1b",
            "instruction": "add rdi, 30h ; '0'"
          },
          {
            "addr": "141287c1f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287c22",
            "instruction": "mov rsi, [rbp+660h+var_2E8]"
          },
          {
            "addr": "141287c29",
            "instruction": "jz short loc_141287C5A",
            "refs": [
              {
                "addr": "0x141287c5a",
                "name": "loc_141287C5A"
              }
            ]
          },
          {
            "addr": "141287c2b",
            "instruction": "lea rdx, [rbp+660h+var_380]"
          },
          {
            "addr": "141287c32",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287c35",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287c38",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287c3e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287c41",
            "instruction": "jmp short loc_141287C5C",
            "refs": [
              {
                "addr": "0x141287c5c",
                "name": "loc_141287C5C"
              }
            ]
          },
          {
            "addr": "141287c43",
            "instruction": "mov rax, cs:qword_1539A8A98",
            "label": "loc_141287C43",
            "refs": [
              {
                "addr": "0x1539a8a98",
                "name": "qword_1539A8A98"
              }
            ]
          },
          {
            "addr": "141287c4a",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "141287c50",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "141287c53",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "141287c56",
            "instruction": "jz short loc_141287BE4",
            "refs": [
              {
                "addr": "0x141287be4",
                "name": "loc_141287BE4"
              }
            ]
          },
          {
            "addr": "141287c58",
            "instruction": "jmp short loc_141287BF1",
            "refs": [
              {
                "addr": "0x141287bf1",
                "name": "loc_141287BF1"
              }
            ]
          },
          {
            "addr": "141287c5a",
            "instruction": "xor eax, eax",
            "label": "loc_141287C5A"
          },
          {
            "addr": "141287c5c",
            "instruction": "mov qword ptr [rdi], 0",
            "label": "loc_141287C5C"
          },
          {
            "addr": "141287c63",
            "instruction": "mov qword ptr [rbp+660h+var_380], rax"
          },
          {
            "addr": "141287c6a",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141287c71",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141287c74",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287c78",
            "instruction": "mov edx, 508h",
            "label": "loc_141287C78"
          },
          {
            "addr": "141287c7d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287c83",
            "instruction": "nop"
          },
          {
            "addr": "141287c84",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "141287c87",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141287c8a",
            "instruction": "jz loc_141288485",
            "refs": [
              {
                "addr": "0x141288485",
                "name": "loc_141288485"
              }
            ]
          },
          {
            "addr": "141287c90",
            "instruction": "lea rdx, [rbp+660h+var_5F0]",
            "label": "loc_141287C90"
          },
          {
            "addr": "141287c94",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287c97",
            "instruction": "mov [rbp+660h+var_80], rdi"
          },
          {
            "addr": "141287c9e",
            "instruction": "call sub_143EE01A0",
            "refs": [
              {
                "addr": "0x143ee01a0",
                "name": "sub_143EE01A0"
              }
            ]
          },
          {
            "addr": "141287ca3",
            "instruction": "nop"
          },
          {
            "addr": "141287ca4",
            "instruction": "mov rax, [rbp+660h+var_80]",
            "label": "loc_141287CA4"
          },
          {
            "addr": "141287cab",
            "instruction": "mov [rsi], rax"
          },
          {
            "addr": "141287cae",
            "instruction": "lea rcx, [rbp+660h+var_5F0]"
          },
          {
            "addr": "141287cb2",
            "instruction": "call sub_141289400",
            "refs": [
              {
                "addr": "0x141289400",
                "name": "sub_141289400"
              }
            ]
          },
          {
            "addr": "141287cb7",
            "instruction": "lea rcx, [rbp+660h+var_640]"
          },
          {
            "addr": "141287cbb",
            "instruction": "call sub_1435A1A50",
            "refs": [
              {
                "addr": "0x1435a1a50",
                "name": "sub_1435A1A50"
              }
            ]
          },
          {
            "addr": "141287cc0",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_330+8]"
          },
          {
            "addr": "141287cc7",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287cca",
            "instruction": "jz short loc_141287CF7",
            "refs": [
              {
                "addr": "0x141287cf7",
                "name": "loc_141287CF7"
              }
            ]
          },
          {
            "addr": "141287ccc",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287cd0",
            "instruction": "jnz short loc_141287CF7",
            "refs": [
              {
                "addr": "0x141287cf7",
                "name": "loc_141287CF7"
              }
            ]
          },
          {
            "addr": "141287cd2",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287cd5",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287cd8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287cdb",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287ce1",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287ce5",
            "instruction": "jnz short loc_141287CF7",
            "refs": [
              {
                "addr": "0x141287cf7",
                "name": "loc_141287CF7"
              }
            ]
          },
          {
            "addr": "141287ce7",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287cea",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287cee",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287cf1",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287cf7",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_2E0+8]",
            "label": "loc_141287CF7"
          },
          {
            "addr": "141287cfe",
            "instruction": "movups [rbp+660h+var_2E0], xmm6"
          },
          {
            "addr": "141287d05",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287d08",
            "instruction": "jz short loc_141287D77",
            "refs": [
              {
                "addr": "0x141287d77",
                "name": "loc_141287D77"
              }
            ]
          },
          {
            "addr": "141287d0a",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287d0e",
            "instruction": "jnz short loc_141287D35",
            "refs": [
              {
                "addr": "0x141287d35",
                "name": "loc_141287D35"
              }
            ]
          },
          {
            "addr": "141287d10",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287d13",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287d16",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287d19",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287d1f",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287d23",
            "instruction": "jnz short loc_141287D35",
            "refs": [
              {
                "addr": "0x141287d35",
                "name": "loc_141287D35"
              }
            ]
          },
          {
            "addr": "141287d25",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287d28",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287d2c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287d2f",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287d35",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_2E0+8]",
            "label": "loc_141287D35"
          },
          {
            "addr": "141287d3c",
            "instruction": "mov [rbp+660h+var_2D0], 0"
          },
          {
            "addr": "141287d47",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287d4a",
            "instruction": "jz short loc_141287D77",
            "refs": [
              {
                "addr": "0x141287d77",
                "name": "loc_141287D77"
              }
            ]
          },
          {
            "addr": "141287d4c",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287d50",
            "instruction": "jnz short loc_141287D77",
            "refs": [
              {
                "addr": "0x141287d77",
                "name": "loc_141287D77"
              }
            ]
          },
          {
            "addr": "141287d52",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287d55",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287d58",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287d5b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287d61",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287d65",
            "instruction": "jnz short loc_141287D77",
            "refs": [
              {
                "addr": "0x141287d77",
                "name": "loc_141287D77"
              }
            ]
          },
          {
            "addr": "141287d67",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287d6a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287d6e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287d71",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287d77",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_2B0+8]",
            "label": "loc_141287D77"
          },
          {
            "addr": "141287d7e",
            "instruction": "movups [rbp+660h+var_2B0], xmm6"
          },
          {
            "addr": "141287d85",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287d88",
            "instruction": "jz short loc_141287DF7",
            "refs": [
              {
                "addr": "0x141287df7",
                "name": "loc_141287DF7"
              }
            ]
          },
          {
            "addr": "141287d8a",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287d8e",
            "instruction": "jnz short loc_141287DB5",
            "refs": [
              {
                "addr": "0x141287db5",
                "name": "loc_141287DB5"
              }
            ]
          },
          {
            "addr": "141287d90",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287d93",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287d96",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287d99",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287d9f",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287da3",
            "instruction": "jnz short loc_141287DB5",
            "refs": [
              {
                "addr": "0x141287db5",
                "name": "loc_141287DB5"
              }
            ]
          },
          {
            "addr": "141287da5",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287da8",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287dac",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287daf",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287db5",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_2B0+8]",
            "label": "loc_141287DB5"
          },
          {
            "addr": "141287dbc",
            "instruction": "mov [rbp+660h+var_2A0], 0"
          },
          {
            "addr": "141287dc7",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287dca",
            "instruction": "jz short loc_141287DF7",
            "refs": [
              {
                "addr": "0x141287df7",
                "name": "loc_141287DF7"
              }
            ]
          },
          {
            "addr": "141287dcc",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287dd0",
            "instruction": "jnz short loc_141287DF7",
            "refs": [
              {
                "addr": "0x141287df7",
                "name": "loc_141287DF7"
              }
            ]
          },
          {
            "addr": "141287dd2",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287dd5",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287dd8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287ddb",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287de1",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287de5",
            "instruction": "jnz short loc_141287DF7",
            "refs": [
              {
                "addr": "0x141287df7",
                "name": "loc_141287DF7"
              }
            ]
          },
          {
            "addr": "141287de7",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287dea",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287dee",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287df1",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287df7",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_100+8]",
            "label": "loc_141287DF7"
          },
          {
            "addr": "141287dfe",
            "instruction": "movaps [rbp+660h+var_100], xmm6"
          },
          {
            "addr": "141287e05",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287e08",
            "instruction": "jz short loc_141287E77",
            "refs": [
              {
                "addr": "0x141287e77",
                "name": "loc_141287E77"
              }
            ]
          },
          {
            "addr": "141287e0a",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287e0e",
            "instruction": "jnz short loc_141287E35",
            "refs": [
              {
                "addr": "0x141287e35",
                "name": "loc_141287E35"
              }
            ]
          },
          {
            "addr": "141287e10",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287e13",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287e16",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287e19",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287e1f",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287e23",
            "instruction": "jnz short loc_141287E35",
            "refs": [
              {
                "addr": "0x141287e35",
                "name": "loc_141287E35"
              }
            ]
          },
          {
            "addr": "141287e25",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287e28",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287e2c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287e2f",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287e35",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_100+8]",
            "label": "loc_141287E35"
          },
          {
            "addr": "141287e3c",
            "instruction": "mov [rbp+660h+var_F0], 0"
          },
          {
            "addr": "141287e47",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287e4a",
            "instruction": "jz short loc_141287E77",
            "refs": [
              {
                "addr": "0x141287e77",
                "name": "loc_141287E77"
              }
            ]
          },
          {
            "addr": "141287e4c",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287e50",
            "instruction": "jnz short loc_141287E77",
            "refs": [
              {
                "addr": "0x141287e77",
                "name": "loc_141287E77"
              }
            ]
          },
          {
            "addr": "141287e52",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287e55",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287e58",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287e5b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287e61",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287e65",
            "instruction": "jnz short loc_141287E77",
            "refs": [
              {
                "addr": "0x141287e77",
                "name": "loc_141287E77"
              }
            ]
          },
          {
            "addr": "141287e67",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287e6a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287e6e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287e71",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287e77",
            "instruction": "lea rcx, [rbp+660h+var_1D0]",
            "label": "loc_141287E77"
          },
          {
            "addr": "141287e7e",
            "instruction": "call sub_141289610",
            "refs": [
              {
                "addr": "0x141289610",
                "name": "sub_141289610"
              }
            ]
          },
          {
            "addr": "141287e83",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_1F0+8]"
          },
          {
            "addr": "141287e8a",
            "instruction": "movaps [rbp+660h+var_1F0], xmm6"
          },
          {
            "addr": "141287e91",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287e94",
            "instruction": "jz short loc_141287F03",
            "refs": [
              {
                "addr": "0x141287f03",
                "name": "loc_141287F03"
              }
            ]
          },
          {
            "addr": "141287e96",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287e9a",
            "instruction": "jnz short loc_141287EC1",
            "refs": [
              {
                "addr": "0x141287ec1",
                "name": "loc_141287EC1"
              }
            ]
          },
          {
            "addr": "141287e9c",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287e9f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287ea2",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287ea5",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287eab",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287eaf",
            "instruction": "jnz short loc_141287EC1",
            "refs": [
              {
                "addr": "0x141287ec1",
                "name": "loc_141287EC1"
              }
            ]
          },
          {
            "addr": "141287eb1",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287eb4",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287eb8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287ebb",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287ec1",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_1F0+8]",
            "label": "loc_141287EC1"
          },
          {
            "addr": "141287ec8",
            "instruction": "mov [rbp+660h+var_1E0], 0"
          },
          {
            "addr": "141287ed3",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287ed6",
            "instruction": "jz short loc_141287F03",
            "refs": [
              {
                "addr": "0x141287f03",
                "name": "loc_141287F03"
              }
            ]
          },
          {
            "addr": "141287ed8",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287edc",
            "instruction": "jnz short loc_141287F03",
            "refs": [
              {
                "addr": "0x141287f03",
                "name": "loc_141287F03"
              }
            ]
          },
          {
            "addr": "141287ede",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287ee1",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287ee4",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287ee7",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287eed",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287ef1",
            "instruction": "jnz short loc_141287F03",
            "refs": [
              {
                "addr": "0x141287f03",
                "name": "loc_141287F03"
              }
            ]
          },
          {
            "addr": "141287ef3",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287ef6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287efa",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287efd",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287f03",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_298+8]",
            "label": "loc_141287F03"
          },
          {
            "addr": "141287f0a",
            "instruction": "movups [rbp+660h+var_298], xmm6"
          },
          {
            "addr": "141287f11",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287f14",
            "instruction": "jz short loc_141287F83",
            "refs": [
              {
                "addr": "0x141287f83",
                "name": "loc_141287F83"
              }
            ]
          },
          {
            "addr": "141287f16",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287f1a",
            "instruction": "jnz short loc_141287F41",
            "refs": [
              {
                "addr": "0x141287f41",
                "name": "loc_141287F41"
              }
            ]
          },
          {
            "addr": "141287f1c",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287f1f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287f22",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287f25",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287f2b",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287f2f",
            "instruction": "jnz short loc_141287F41",
            "refs": [
              {
                "addr": "0x141287f41",
                "name": "loc_141287F41"
              }
            ]
          },
          {
            "addr": "141287f31",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287f34",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287f38",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287f3b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287f41",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_298+8]",
            "label": "loc_141287F41"
          },
          {
            "addr": "141287f48",
            "instruction": "mov [rbp+660h+var_288], 0"
          },
          {
            "addr": "141287f53",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287f56",
            "instruction": "jz short loc_141287F83",
            "refs": [
              {
                "addr": "0x141287f83",
                "name": "loc_141287F83"
              }
            ]
          },
          {
            "addr": "141287f58",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287f5c",
            "instruction": "jnz short loc_141287F83",
            "refs": [
              {
                "addr": "0x141287f83",
                "name": "loc_141287F83"
              }
            ]
          },
          {
            "addr": "141287f5e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287f61",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287f64",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287f67",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287f6d",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287f71",
            "instruction": "jnz short loc_141287F83",
            "refs": [
              {
                "addr": "0x141287f83",
                "name": "loc_141287F83"
              }
            ]
          },
          {
            "addr": "141287f73",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287f76",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287f7a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287f7d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287f83",
            "instruction": "lea rcx, [rbp+660h+var_160]",
            "label": "loc_141287F83"
          },
          {
            "addr": "141287f8a",
            "instruction": "call sub_1411C30B0",
            "refs": [
              {
                "addr": "0x1411c30b0",
                "name": "sub_1411C30B0"
              }
            ]
          },
          {
            "addr": "141287f8f",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_280+8]"
          },
          {
            "addr": "141287f96",
            "instruction": "movaps [rbp+660h+var_280], xmm6"
          },
          {
            "addr": "141287f9d",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287fa0",
            "instruction": "jz short loc_14128800F",
            "refs": [
              {
                "addr": "0x14128800f",
                "name": "loc_14128800F"
              }
            ]
          },
          {
            "addr": "141287fa2",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287fa6",
            "instruction": "jnz short loc_141287FCD",
            "refs": [
              {
                "addr": "0x141287fcd",
                "name": "loc_141287FCD"
              }
            ]
          },
          {
            "addr": "141287fa8",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287fab",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287fae",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287fb1",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287fb7",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287fbb",
            "instruction": "jnz short loc_141287FCD",
            "refs": [
              {
                "addr": "0x141287fcd",
                "name": "loc_141287FCD"
              }
            ]
          },
          {
            "addr": "141287fbd",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287fc0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141287fc4",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287fc7",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287fcd",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_280+8]",
            "label": "loc_141287FCD"
          },
          {
            "addr": "141287fd4",
            "instruction": "mov [rbp+660h+var_270], 0"
          },
          {
            "addr": "141287fdf",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141287fe2",
            "instruction": "jz short loc_14128800F",
            "refs": [
              {
                "addr": "0x14128800f",
                "name": "loc_14128800F"
              }
            ]
          },
          {
            "addr": "141287fe4",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141287fe8",
            "instruction": "jnz short loc_14128800F",
            "refs": [
              {
                "addr": "0x14128800f",
                "name": "loc_14128800F"
              }
            ]
          },
          {
            "addr": "141287fea",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141287fed",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141287ff0",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141287ff3",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141287ff9",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141287ffd",
            "instruction": "jnz short loc_14128800F",
            "refs": [
              {
                "addr": "0x14128800f",
                "name": "loc_14128800F"
              }
            ]
          },
          {
            "addr": "141287fff",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288002",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288006",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288009",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128800f",
            "instruction": "mov rcx, [rbp+660h+var_168]",
            "label": "loc_14128800F"
          },
          {
            "addr": "141288016",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141288019",
            "instruction": "jz short loc_14128802C",
            "refs": [
              {
                "addr": "0x14128802c",
                "name": "loc_14128802C"
              }
            ]
          },
          {
            "addr": "14128801b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128801e",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288021",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141288026",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128802c",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_200+8]",
            "label": "loc_14128802C"
          },
          {
            "addr": "141288033",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141288036",
            "instruction": "jz short loc_141288063",
            "refs": [
              {
                "addr": "0x141288063",
                "name": "loc_141288063"
              }
            ]
          },
          {
            "addr": "141288038",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14128803c",
            "instruction": "jnz short loc_141288063",
            "refs": [
              {
                "addr": "0x141288063",
                "name": "loc_141288063"
              }
            ]
          },
          {
            "addr": "14128803e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288041",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288044",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288047",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128804d",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141288051",
            "instruction": "jnz short loc_141288063",
            "refs": [
              {
                "addr": "0x141288063",
                "name": "loc_141288063"
              }
            ]
          },
          {
            "addr": "141288053",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288056",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128805a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14128805d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288063",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_220+8]",
            "label": "loc_141288063"
          },
          {
            "addr": "14128806a",
            "instruction": "movaps [rbp+660h+var_220], xmm6"
          },
          {
            "addr": "141288071",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141288074",
            "instruction": "jz short loc_1412880E3",
            "refs": [
              {
                "addr": "0x1412880e3",
                "name": "loc_1412880E3"
              }
            ]
          },
          {
            "addr": "141288076",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14128807a",
            "instruction": "jnz short loc_1412880A1",
            "refs": [
              {
                "addr": "0x1412880a1",
                "name": "loc_1412880A1"
              }
            ]
          },
          {
            "addr": "14128807c",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14128807f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288082",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288085",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128808b",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14128808f",
            "instruction": "jnz short loc_1412880A1",
            "refs": [
              {
                "addr": "0x1412880a1",
                "name": "loc_1412880A1"
              }
            ]
          },
          {
            "addr": "141288091",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288094",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288098",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14128809b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412880a1",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_220+8]",
            "label": "loc_1412880A1"
          },
          {
            "addr": "1412880a8",
            "instruction": "mov [rbp+660h+var_210], 0"
          },
          {
            "addr": "1412880b3",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1412880b6",
            "instruction": "jz short loc_1412880E3",
            "refs": [
              {
                "addr": "0x1412880e3",
                "name": "loc_1412880E3"
              }
            ]
          },
          {
            "addr": "1412880b8",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1412880bc",
            "instruction": "jnz short loc_1412880E3",
            "refs": [
              {
                "addr": "0x1412880e3",
                "name": "loc_1412880E3"
              }
            ]
          },
          {
            "addr": "1412880be",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412880c1",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1412880c4",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1412880c7",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412880cd",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1412880d1",
            "instruction": "jnz short loc_1412880E3",
            "refs": [
              {
                "addr": "0x1412880e3",
                "name": "loc_1412880E3"
              }
            ]
          },
          {
            "addr": "1412880d3",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412880d6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412880da",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1412880dd",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412880e3",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_2C8+8]",
            "label": "loc_1412880E3"
          },
          {
            "addr": "1412880ea",
            "instruction": "movups [rbp+660h+var_2C8], xmm6"
          },
          {
            "addr": "1412880f1",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1412880f4",
            "instruction": "jz short loc_141288163",
            "refs": [
              {
                "addr": "0x141288163",
                "name": "loc_141288163"
              }
            ]
          },
          {
            "addr": "1412880f6",
            "instruction": "lock dec dword ptr [rdi+8]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 2100
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "1412880fa",
            "instruction": "jnz short loc_141288121",
            "refs": [
              {
                "addr": "0x141288121",
                "name": "loc_141288121"
              }
            ]
          },
          {
            "addr": "1412880fc",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412880ff",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288102",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288105",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128810b",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14128810f",
            "instruction": "jnz short loc_141288121",
            "refs": [
              {
                "addr": "0x141288121",
                "name": "loc_141288121"
              }
            ]
          },
          {
            "addr": "141288111",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288114",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288118",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14128811b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288121",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_2C8+8]",
            "label": "loc_141288121"
          },
          {
            "addr": "141288128",
            "instruction": "mov [rbp+660h+var_2B8], 0"
          },
          {
            "addr": "141288133",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141288136",
            "instruction": "jz short loc_141288163",
            "refs": [
              {
                "addr": "0x141288163",
                "name": "loc_141288163"
              }
            ]
          },
          {
            "addr": "141288138",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14128813c",
            "instruction": "jnz short loc_141288163",
            "refs": [
              {
                "addr": "0x141288163",
                "name": "loc_141288163"
              }
            ]
          },
          {
            "addr": "14128813e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288141",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288144",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288147",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128814d",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141288151",
            "instruction": "jnz short loc_141288163",
            "refs": [
              {
                "addr": "0x141288163",
                "name": "loc_141288163"
              }
            ]
          },
          {
            "addr": "141288153",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288156",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128815a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14128815d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288163",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_C0+8]",
            "label": "loc_141288163"
          },
          {
            "addr": "14128816a",
            "instruction": "movaps [rbp+660h+var_C0], xmm6"
          },
          {
            "addr": "141288171",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141288174",
            "instruction": "jz short loc_1412881E3",
            "refs": [
              {
                "addr": "0x1412881e3",
                "name": "loc_1412881E3"
              }
            ]
          },
          {
            "addr": "141288176",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14128817a",
            "instruction": "jnz short loc_1412881A1",
            "refs": [
              {
                "addr": "0x1412881a1",
                "name": "loc_1412881A1"
              }
            ]
          },
          {
            "addr": "14128817c",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14128817f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288182",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288185",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128818b",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14128818f",
            "instruction": "jnz short loc_1412881A1",
            "refs": [
              {
                "addr": "0x1412881a1",
                "name": "loc_1412881A1"
              }
            ]
          },
          {
            "addr": "141288191",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288194",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288198",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14128819b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412881a1",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_C0+8]",
            "label": "loc_1412881A1"
          },
          {
            "addr": "1412881a8",
            "instruction": "mov [rbp+660h+var_B0], 0"
          },
          {
            "addr": "1412881b3",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1412881b6",
            "instruction": "jz short loc_1412881E3",
            "refs": [
              {
                "addr": "0x1412881e3",
                "name": "loc_1412881E3"
              }
            ]
          },
          {
            "addr": "1412881b8",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1412881bc",
            "instruction": "jnz short loc_1412881E3",
            "refs": [
              {
                "addr": "0x1412881e3",
                "name": "loc_1412881E3"
              }
            ]
          },
          {
            "addr": "1412881be",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412881c1",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1412881c4",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1412881c7",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412881cd",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1412881d1",
            "instruction": "jnz short loc_1412881E3",
            "refs": [
              {
                "addr": "0x1412881e3",
                "name": "loc_1412881E3"
              }
            ]
          },
          {
            "addr": "1412881d3",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412881d6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412881da",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1412881dd",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412881e3",
            "instruction": "movaps [rbp+660h+var_5F0], xmm6",
            "label": "loc_1412881E3"
          },
          {
            "addr": "1412881e7",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_250+8]"
          },
          {
            "addr": "1412881ee",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1412881f1",
            "instruction": "jz short loc_141288242",
            "refs": [
              {
                "addr": "0x141288242",
                "name": "loc_141288242"
              }
            ]
          },
          {
            "addr": "1412881f3",
            "instruction": "mov eax, [rcx+8]"
          },
          {
            "addr": "1412881f6",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "141288200",
            "instruction": "test eax, eax",
            "label": "loc_141288200"
          },
          {
            "addr": "141288202",
            "instruction": "jz short loc_141288227",
            "refs": [
              {
                "addr": "0x141288227",
                "name": "loc_141288227"
              }
            ]
          },
          {
            "addr": "141288204",
            "instruction": "lea edx, [rax+1]"
          },
          {
            "addr": "141288207",
            "instruction": "lock cmpxchg [rcx+8], edx"
          },
          {
            "addr": "14128820c",
            "instruction": "jnz short loc_141288200",
            "refs": [
              {
                "addr": "0x141288200",
                "name": "loc_141288200"
              }
            ]
          },
          {
            "addr": "14128820e",
            "instruction": "movaps xmm0, [rbp+660h+var_250]"
          },
          {
            "addr": "141288215",
            "instruction": "mov rdx, qword ptr [rbp+660h+var_250]"
          },
          {
            "addr": "14128821c",
            "instruction": "movaps [rbp+660h+var_5F0], xmm0"
          },
          {
            "addr": "141288220",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "141288223",
            "instruction": "jnz short loc_141288230",
            "refs": [
              {
                "addr": "0x141288230",
                "name": "loc_141288230"
              }
            ]
          },
          {
            "addr": "141288225",
            "instruction": "jmp short loc_141288242",
            "refs": [
              {
                "addr": "0x141288242",
                "name": "loc_141288242"
              }
            ]
          },
          {
            "addr": "141288227",
            "instruction": "mov rdx, qword ptr [rbp+660h+var_5F0]",
            "label": "loc_141288227"
          },
          {
            "addr": "14128822b",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "14128822e",
            "instruction": "jz short loc_141288242",
            "refs": [
              {
                "addr": "0x141288242",
                "name": "loc_141288242"
              }
            ]
          },
          {
            "addr": "141288230",
            "instruction": "mov rcx, [rdx+28h]",
            "label": "loc_141288230"
          },
          {
            "addr": "141288234",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141288237",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128823b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_14128823B",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288241",
            "instruction": "nop"
          },
          {
            "addr": "141288242",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_5F0+8]",
            "label": "loc_141288242"
          },
          {
            "addr": "141288246",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141288249",
            "instruction": "jz short loc_141288276",
            "refs": [
              {
                "addr": "0x141288276",
                "name": "loc_141288276"
              }
            ]
          },
          {
            "addr": "14128824b",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14128824f",
            "instruction": "jnz short loc_141288276",
            "refs": [
              {
                "addr": "0x141288276",
                "name": "loc_141288276"
              }
            ]
          },
          {
            "addr": "141288251",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288254",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288257",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14128825a",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288260",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "141288264",
            "instruction": "jnz short loc_141288276",
            "refs": [
              {
                "addr": "0x141288276",
                "name": "loc_141288276"
              }
            ]
          },
          {
            "addr": "141288266",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288269",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128826d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288270",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288276",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_250+8]",
            "label": "loc_141288276"
          },
          {
            "addr": "14128827d",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141288280",
            "instruction": "jz short loc_141288295",
            "refs": [
              {
                "addr": "0x141288295",
                "name": "loc_141288295"
              }
            ]
          },
          {
            "addr": "141288282",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "141288286",
            "instruction": "jnz short loc_141288295",
            "refs": [
              {
                "addr": "0x141288295",
                "name": "loc_141288295"
              }
            ]
          },
          {
            "addr": "141288288",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128828b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128828f",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288295",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_260+8]",
            "label": "loc_141288295"
          },
          {
            "addr": "14128829c",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14128829f",
            "instruction": "jz short loc_1412882CC",
            "refs": [
              {
                "addr": "0x1412882cc",
                "name": "loc_1412882CC"
              }
            ]
          },
          {
            "addr": "1412882a1",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1412882a5",
            "instruction": "jnz short loc_1412882CC",
            "refs": [
              {
                "addr": "0x1412882cc",
                "name": "loc_1412882CC"
              }
            ]
          },
          {
            "addr": "1412882a7",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412882aa",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1412882ad",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1412882b0",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412882b6",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1412882ba",
            "instruction": "jnz short loc_1412882CC",
            "refs": [
              {
                "addr": "0x1412882cc",
                "name": "loc_1412882CC"
              }
            ]
          },
          {
            "addr": "1412882bc",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412882bf",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412882c3",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1412882c6",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412882cc",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1412882CC"
          },
          {
            "addr": "1412882cf",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_A0+8]"
          },
          {
            "addr": "1412882d6",
            "instruction": "movaps [rbp+660h+var_A0], xmm0"
          },
          {
            "addr": "1412882dd",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1412882e0",
            "instruction": "jz short loc_14128834F",
            "refs": [
              {
                "addr": "0x14128834f",
                "name": "loc_14128834F"
              }
            ]
          },
          {
            "addr": "1412882e2",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1412882e6",
            "instruction": "jnz short loc_14128830D",
            "refs": [
              {
                "addr": "0x14128830d",
                "name": "loc_14128830D"
              }
            ]
          },
          {
            "addr": "1412882e8",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1412882eb",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1412882ee",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1412882f1",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412882f7",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1412882fb",
            "instruction": "jnz short loc_14128830D",
            "refs": [
              {
                "addr": "0x14128830d",
                "name": "loc_14128830D"
              }
            ]
          },
          {
            "addr": "1412882fd",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288300",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288304",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288307",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128830d",
            "instruction": "mov rdi, qword ptr [rbp+660h+var_A0+8]",
            "label": "loc_14128830D"
          },
          {
            "addr": "141288314",
            "instruction": "mov [rbp+660h+var_90], 0"
          },
          {
            "addr": "14128831f",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "141288322",
            "instruction": "jz short loc_14128834F",
            "refs": [
              {
                "addr": "0x14128834f",
                "name": "loc_14128834F"
              }
            ]
          },
          {
            "addr": "141288324",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "141288328",
            "instruction": "jnz short loc_14128834F",
            "refs": [
              {
                "addr": "0x14128834f",
                "name": "loc_14128834F"
              }
            ]
          },
          {
            "addr": "14128832a",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14128832d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288330",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288333",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288339",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14128833d",
            "instruction": "jnz short loc_14128834F",
            "refs": [
              {
                "addr": "0x14128834f",
                "name": "loc_14128834F"
              }
            ]
          },
          {
            "addr": "14128833f",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "141288342",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288346",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141288349",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128834f",
            "instruction": "mov rax, rsi",
            "label": "loc_14128834F"
          },
          {
            "addr": "141288352",
            "instruction": "movaps xmm6, [rbp+660h+var_50]"
          },
          {
            "addr": "141288359",
            "instruction": "add rsp, 6A8h"
          },
          {
            "addr": "141288360",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288361",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288362",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288363",
            "instruction": "pop r12"
          },
          {
            "addr": "141288365",
            "instruction": "pop r13"
          },
          {
            "addr": "141288367",
            "instruction": "pop r14"
          },
          {
            "addr": "141288369",
            "instruction": "pop r15"
          },
          {
            "addr": "14128836b",
            "instruction": "pop rbp"
          },
          {
            "addr": "14128836c",
            "instruction": "retn"
          },
          {
            "addr": "14128836d",
            "instruction": "mov rax, [rax+8]",
            "label": "loc_14128836D"
          },
          {
            "addr": "141288371",
            "instruction": "mov qword ptr [rbp+660h+var_160], rax"
          },
          {
            "addr": "141288378",
            "instruction": "mov qword ptr [rbp+660h+var_160+8], 0"
          },
          {
            "addr": "141288383",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141288386",
            "instruction": "jnz loc_141286CB6",
            "refs": [
              {
                "addr": "0x141286cb6",
                "name": "loc_141286CB6"
              }
            ]
          },
          {
            "addr": "14128838c",
            "instruction": "jmp loc_141286CC4",
            "refs": [
              {
                "addr": "0x141286cc4",
                "name": "loc_141286CC4"
              }
            ]
          },
          {
            "addr": "141288391",
            "instruction": "call sub_1408ADBD0",
            "label": "loc_141288391",
            "refs": [
              {
                "addr": "0x1408adbd0",
                "name": "sub_1408ADBD0"
              }
            ]
          },
          {
            "addr": "141288396",
            "instruction": "mov [rbp+660h+var_61], 1",
            "label": "loc_141288396"
          },
          {
            "addr": "14128839d",
            "instruction": "mov [rbp+660h+var_62], 1"
          },
          {
            "addr": "1412883a4",
            "instruction": "mov ecx, 208h",
            "label": "loc_1412883A4"
          },
          {
            "addr": "1412883a9",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "1412883ac",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1412883b1",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "1412883b4",
            "instruction": "jmp loc_1412868FB",
            "refs": [
              {
                "addr": "0x1412868fb",
                "name": "loc_1412868FB"
              }
            ]
          },
          {
            "addr": "1412883b9",
            "instruction": "mov ecx, 38h ; '8'",
            "label": "loc_1412883B9"
          },
          {
            "addr": "1412883be",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1412883c3",
            "instruction": "nop"
          },
          {
            "addr": "1412883c4",
            "instruction": "jmp loc_141286933",
            "refs": [
              {
                "addr": "0x141286933",
                "name": "loc_141286933"
              }
            ]
          },
          {
            "addr": "1412883c9",
            "instruction": "mov [rbp+660h+var_5F], 1",
            "label": "loc_1412883C9"
          },
          {
            "addr": "1412883d0",
            "instruction": "mov [rbp+660h+var_60], 1"
          },
          {
            "addr": "1412883d7",
            "instruction": "mov ecx, 8",
            "label": "loc_1412883D7"
          },
          {
            "addr": "1412883dc",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1412883e1",
            "instruction": "nop"
          },
          {
            "addr": "1412883e2",
            "instruction": "jmp loc_141286A72",
            "refs": [
              {
                "addr": "0x141286a72",
                "name": "loc_141286A72"
              }
            ]
          },
          {
            "addr": "1412883e7",
            "instruction": "mov [rbp+660h+var_108], r14",
            "label": "loc_1412883E7"
          },
          {
            "addr": "1412883ee",
            "instruction": "mov [rbp+660h+var_5D], 1"
          },
          {
            "addr": "1412883f5",
            "instruction": "mov [rbp+660h+var_5E], 1"
          },
          {
            "addr": "1412883fc",
            "instruction": "mov ecx, 78h ; 'x'",
            "label": "loc_1412883FC"
          },
          {
            "addr": "141288401",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "141288406",
            "instruction": "mov rax, [rbp+660h+var_80]"
          },
          {
            "addr": "14128840d",
            "instruction": "jmp loc_141286ABF",
            "refs": [
              {
                "addr": "0x141286abf",
                "name": "loc_141286ABF"
              }
            ]
          },
          {
            "addr": "141288412",
            "instruction": "mov ecx, 18h",
            "label": "loc_141288412"
          },
          {
            "addr": "141288417",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14128841c",
            "instruction": "nop"
          },
          {
            "addr": "14128841d",
            "instruction": "jmp loc_141286BF0",
            "refs": [
              {
                "addr": "0x141286bf0",
                "name": "loc_141286BF0"
              }
            ]
          },
          {
            "addr": "141288422",
            "instruction": "mov ecx, 58h ; 'X'",
            "label": "loc_141288422"
          },
          {
            "addr": "141288427",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14128842c",
            "instruction": "nop"
          },
          {
            "addr": "14128842d",
            "instruction": "jmp loc_141286E57",
            "refs": [
              {
                "addr": "0x141286e57",
                "name": "loc_141286E57"
              }
            ]
          },
          {
            "addr": "141288432",
            "instruction": "mov ecx, 18h",
            "label": "loc_141288432"
          },
          {
            "addr": "141288437",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14128843c",
            "instruction": "nop"
          },
          {
            "addr": "14128843d",
            "instruction": "jmp loc_1412870A4",
            "refs": [
              {
                "addr": "0x1412870a4",
                "name": "loc_1412870A4"
              }
            ]
          },
          {
            "addr": "141288442",
            "instruction": "mov ecx, 60h ; '`'",
            "label": "loc_141288442"
          },
          {
            "addr": "141288447",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14128844c",
            "instruction": "nop"
          },
          {
            "addr": "14128844d",
            "instruction": "jmp loc_14128737E",
            "refs": [
              {
                "addr": "0x14128737e",
                "name": "loc_14128737E"
              }
            ]
          },
          {
            "addr": "141288452",
            "instruction": "mov [rbp+660h+var_5A], 1",
            "label": "loc_141288452"
          },
          {
            "addr": "141288459",
            "instruction": "mov ecx, 40h ; '@'",
            "label": "loc_141288459"
          },
          {
            "addr": "14128845e",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "141288463",
            "instruction": "nop"
          },
          {
            "addr": "141288464",
            "instruction": "jmp loc_1412876F9",
            "refs": [
              {
                "addr": "0x1412876f9",
                "name": "loc_1412876F9"
              }
            ]
          },
          {
            "addr": "141288469",
            "instruction": "mov [rbp+660h+var_59], 1",
            "label": "loc_141288469"
          },
          {
            "addr": "141288470",
            "instruction": "mov ecx, 160h",
            "label": "loc_141288470"
          },
          {
            "addr": "141288475",
            "instruction": "mov r13, rax"
          },
          {
            "addr": "141288478",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14128847d",
            "instruction": "mov rax, r13"
          },
          {
            "addr": "141288480",
            "instruction": "jmp loc_1412878DA",
            "refs": [
              {
                "addr": "0x1412878da",
                "name": "loc_1412878DA"
              }
            ]
          },
          {
            "addr": "141288485",
            "instruction": "mov ecx, 508h",
            "label": "loc_141288485"
          },
          {
            "addr": "14128848a",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14128848f",
            "instruction": "nop"
          },
          {
            "addr": "141288490",
            "instruction": "jmp loc_141287C90",
            "refs": [
              {
                "addr": "0x141287c90",
                "name": "loc_141287C90"
              }
            ]
          },
          {
            "addr": "141288495",
            "instruction": "mov ecx, 70h ; 'p'",
            "label": "loc_141288495"
          },
          {
            "addr": "14128849a",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14128849f",
            "instruction": "nop"
          },
          {
            "addr": "1412884a0",
            "instruction": "jmp loc_1412863E6",
            "label": "loc_1412884A0",
            "refs": [
              {
                "addr": "0x1412863e6",
                "name": "loc_1412863E6"
              }
            ]
          },
          {
            "addr": "1412884b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412884B0"
          },
          {
            "addr": "1412884b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412884b6",
            "instruction": "push r15"
          },
          {
            "addr": "1412884b8",
            "instruction": "push r14"
          },
          {
            "addr": "1412884ba",
            "instruction": "push r13"
          },
          {
            "addr": "1412884bc",
            "instruction": "push r12"
          },
          {
            "addr": "1412884be",
            "instruction": "push rsi"
          },
          {
            "addr": "1412884bf",
            "instruction": "push rdi"
          },
          {
            "addr": "1412884c0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412884c1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412884c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412884cc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412884d1",
            "instruction": "mov edx, 70h ; 'p'"
          },
          {
            "addr": "1412884d6",
            "instruction": "mov rcx, [rbp+660h+var_80]"
          },
          {
            "addr": "1412884dd",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1412884e2",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412884e7",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412884eb",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412884ec",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412884ed",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412884ee",
            "instruction": "pop r12"
          },
          {
            "addr": "1412884f0",
            "instruction": "pop r13"
          },
          {
            "addr": "1412884f2",
            "instruction": "pop r14"
          },
          {
            "addr": "1412884f4",
            "instruction": "pop r15"
          },
          {
            "addr": "1412884f6",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412884f7",
            "instruction": "retn"
          },
          {
            "addr": "141288500",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288500"
          },
          {
            "addr": "141288505",
            "instruction": "push rbp"
          },
          {
            "addr": "141288506",
            "instruction": "push r15"
          },
          {
            "addr": "141288508",
            "instruction": "push r14"
          },
          {
            "addr": "14128850a",
            "instruction": "push r13"
          },
          {
            "addr": "14128850c",
            "instruction": "push r12"
          },
          {
            "addr": "14128850e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128850f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288510",
            "instruction": "push rbx"
          },
          {
            "addr": "141288511",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288515",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128851c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288521",
            "instruction": "lea rcx, [rbp+660h+var_1D0]"
          },
          {
            "addr": "141288528",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "14128852d",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288532",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288536",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288537",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288538",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288539",
            "instruction": "pop r12"
          },
          {
            "addr": "14128853b",
            "instruction": "pop r13"
          },
          {
            "addr": "14128853d",
            "instruction": "pop r14"
          },
          {
            "addr": "14128853f",
            "instruction": "pop r15"
          },
          {
            "addr": "141288541",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288542",
            "instruction": "retn"
          },
          {
            "addr": "141288550",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288550"
          },
          {
            "addr": "141288555",
            "instruction": "push rbp"
          },
          {
            "addr": "141288556",
            "instruction": "push r15"
          },
          {
            "addr": "141288558",
            "instruction": "push r14"
          },
          {
            "addr": "14128855a",
            "instruction": "push r13"
          },
          {
            "addr": "14128855c",
            "instruction": "push r12"
          },
          {
            "addr": "14128855e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128855f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288560",
            "instruction": "push rbx"
          },
          {
            "addr": "141288561",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288565",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128856c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288571",
            "instruction": "lea rcx, [rbp+660h+var_5F0]"
          },
          {
            "addr": "141288575",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14128857a",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14128857f",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "141288580",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288580"
          },
          {
            "addr": "141288585",
            "instruction": "push rbp"
          },
          {
            "addr": "141288586",
            "instruction": "push r15"
          },
          {
            "addr": "141288588",
            "instruction": "push r14"
          },
          {
            "addr": "14128858a",
            "instruction": "push r13"
          },
          {
            "addr": "14128858c",
            "instruction": "push r12"
          },
          {
            "addr": "14128858e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128858f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288590",
            "instruction": "push rbx"
          },
          {
            "addr": "141288591",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288595",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128859c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412885a1",
            "instruction": "mov edx, 508h"
          },
          {
            "addr": "1412885a6",
            "instruction": "mov rcx, [rbp+660h+var_80]"
          },
          {
            "addr": "1412885ad",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1412885b2",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412885b7",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412885bb",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412885bc",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412885bd",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412885be",
            "instruction": "pop r12"
          },
          {
            "addr": "1412885c0",
            "instruction": "pop r13"
          },
          {
            "addr": "1412885c2",
            "instruction": "pop r14"
          },
          {
            "addr": "1412885c4",
            "instruction": "pop r15"
          },
          {
            "addr": "1412885c6",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412885c7",
            "instruction": "retn"
          },
          {
            "addr": "1412885d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412885D0"
          },
          {
            "addr": "1412885d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412885d6",
            "instruction": "push r15"
          },
          {
            "addr": "1412885d8",
            "instruction": "push r14"
          },
          {
            "addr": "1412885da",
            "instruction": "push r13"
          },
          {
            "addr": "1412885dc",
            "instruction": "push r12"
          },
          {
            "addr": "1412885de",
            "instruction": "push rsi"
          },
          {
            "addr": "1412885df",
            "instruction": "push rdi"
          },
          {
            "addr": "1412885e0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412885e1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412885e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412885ec",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412885f1",
            "instruction": "lea rcx, [rbp+660h+var_3B0]"
          },
          {
            "addr": "1412885f8",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1412885fd",
            "instruction": "lea rcx, [rbp+660h+var_3D8]"
          },
          {
            "addr": "141288604",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "141288609",
            "instruction": "mov rcx, [rbp+660h+var_400]"
          },
          {
            "addr": "141288610",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141288613",
            "instruction": "jz short loc_141288626",
            "refs": [
              {
                "addr": "0x141288626",
                "name": "loc_141288626"
              }
            ]
          },
          {
            "addr": "141288615",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141288618",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14128861b",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141288620",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288626",
            "instruction": "mov [rbp+660h+var_59], 1",
            "label": "loc_141288626"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 2450
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "14128862d",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288632",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288636",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288637",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288638",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288639",
            "instruction": "pop r12"
          },
          {
            "addr": "14128863b",
            "instruction": "pop r13"
          },
          {
            "addr": "14128863d",
            "instruction": "pop r14"
          },
          {
            "addr": "14128863f",
            "instruction": "pop r15"
          },
          {
            "addr": "141288641",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288642",
            "instruction": "retn"
          },
          {
            "addr": "141288650",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288650"
          },
          {
            "addr": "141288655",
            "instruction": "push rbp"
          },
          {
            "addr": "141288656",
            "instruction": "push r15"
          },
          {
            "addr": "141288658",
            "instruction": "push r14"
          },
          {
            "addr": "14128865a",
            "instruction": "push r13"
          },
          {
            "addr": "14128865c",
            "instruction": "push r12"
          },
          {
            "addr": "14128865e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128865f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288660",
            "instruction": "push rbx"
          },
          {
            "addr": "141288661",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288665",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128866c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288671",
            "instruction": "lea rcx, [rbp+660h+var_240]"
          },
          {
            "addr": "141288678",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "14128867d",
            "instruction": "lea rcx, [rbp+660h+var_E0]"
          },
          {
            "addr": "141288684",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288689",
            "instruction": "mov edx, 160h"
          },
          {
            "addr": "14128868e",
            "instruction": "mov rcx, [rbp+660h+var_80]"
          },
          {
            "addr": "141288695",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14128869a",
            "instruction": "mov [rbp+660h+var_59], 1"
          },
          {
            "addr": "1412886a1",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412886a6",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412886aa",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412886ab",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412886ac",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412886ad",
            "instruction": "pop r12"
          },
          {
            "addr": "1412886af",
            "instruction": "pop r13"
          },
          {
            "addr": "1412886b1",
            "instruction": "pop r14"
          },
          {
            "addr": "1412886b3",
            "instruction": "pop r15"
          },
          {
            "addr": "1412886b5",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412886b6",
            "instruction": "retn"
          },
          {
            "addr": "1412886c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412886C0"
          },
          {
            "addr": "1412886c5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412886c6",
            "instruction": "push r15"
          },
          {
            "addr": "1412886c8",
            "instruction": "push r14"
          },
          {
            "addr": "1412886ca",
            "instruction": "push r13"
          },
          {
            "addr": "1412886cc",
            "instruction": "push r12"
          },
          {
            "addr": "1412886ce",
            "instruction": "push rsi"
          },
          {
            "addr": "1412886cf",
            "instruction": "push rdi"
          },
          {
            "addr": "1412886d0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412886d1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412886d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412886dc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412886e1",
            "instruction": "mov edx, 40h ; '@'"
          },
          {
            "addr": "1412886e6",
            "instruction": "mov rcx, [rbp+660h+var_80]"
          },
          {
            "addr": "1412886ed",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1412886f2",
            "instruction": "mov [rbp+660h+var_5A], 1"
          },
          {
            "addr": "1412886f9",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412886fe",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288702",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288703",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288704",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288705",
            "instruction": "pop r12"
          },
          {
            "addr": "141288707",
            "instruction": "pop r13"
          },
          {
            "addr": "141288709",
            "instruction": "pop r14"
          },
          {
            "addr": "14128870b",
            "instruction": "pop r15"
          },
          {
            "addr": "14128870d",
            "instruction": "pop rbp"
          },
          {
            "addr": "14128870e",
            "instruction": "retn"
          },
          {
            "addr": "141288710",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288710"
          },
          {
            "addr": "141288715",
            "instruction": "push rbp"
          },
          {
            "addr": "141288716",
            "instruction": "push r15"
          },
          {
            "addr": "141288718",
            "instruction": "push r14"
          },
          {
            "addr": "14128871a",
            "instruction": "push r13"
          },
          {
            "addr": "14128871c",
            "instruction": "push r12"
          },
          {
            "addr": "14128871e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128871f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288720",
            "instruction": "push rbx"
          },
          {
            "addr": "141288721",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288725",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128872c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288731",
            "instruction": "mov rax, [rbp+660h+var_440]"
          },
          {
            "addr": "141288738",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128873b",
            "instruction": "jz short loc_14128874E",
            "refs": [
              {
                "addr": "0x14128874e",
                "name": "loc_14128874E"
              }
            ]
          },
          {
            "addr": "14128873d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288741",
            "instruction": "lea rcx, [rbp+660h+var_440]"
          },
          {
            "addr": "141288748",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128874e",
            "instruction": "mov [rbp+660h+var_68], 1",
            "label": "loc_14128874E"
          },
          {
            "addr": "141288755",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "14128875a",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "14128875e",
            "instruction": "pop rbx"
          },
          {
            "addr": "14128875f",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288760",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288761",
            "instruction": "pop r12"
          },
          {
            "addr": "141288763",
            "instruction": "pop r13"
          },
          {
            "addr": "141288765",
            "instruction": "pop r14"
          },
          {
            "addr": "141288767",
            "instruction": "pop r15"
          },
          {
            "addr": "141288769",
            "instruction": "pop rbp"
          },
          {
            "addr": "14128876a",
            "instruction": "retn"
          },
          {
            "addr": "141288770",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288770"
          },
          {
            "addr": "141288775",
            "instruction": "push rbp"
          },
          {
            "addr": "141288776",
            "instruction": "push r15"
          },
          {
            "addr": "141288778",
            "instruction": "push r14"
          },
          {
            "addr": "14128877a",
            "instruction": "push r13"
          },
          {
            "addr": "14128877c",
            "instruction": "push r12"
          },
          {
            "addr": "14128877e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128877f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288780",
            "instruction": "push rbx"
          },
          {
            "addr": "141288781",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288785",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128878c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288791",
            "instruction": "mov rax, [rbp+660h+var_680]"
          },
          {
            "addr": "141288795",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141288798",
            "instruction": "jz short loc_1412887A8",
            "refs": [
              {
                "addr": "0x1412887a8",
                "name": "loc_1412887A8"
              }
            ]
          },
          {
            "addr": "14128879a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14128879e",
            "instruction": "lea rcx, [rbp+660h+var_680]"
          },
          {
            "addr": "1412887a2",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412887a8",
            "instruction": "mov [rbp+660h+var_64], 1",
            "label": "loc_1412887A8"
          },
          {
            "addr": "1412887af",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412887b4",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412887b8",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412887b9",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412887ba",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412887bb",
            "instruction": "pop r12"
          },
          {
            "addr": "1412887bd",
            "instruction": "pop r13"
          },
          {
            "addr": "1412887bf",
            "instruction": "pop r14"
          },
          {
            "addr": "1412887c1",
            "instruction": "pop r15"
          },
          {
            "addr": "1412887c3",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412887c4",
            "instruction": "retn"
          },
          {
            "addr": "1412887d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412887D0"
          },
          {
            "addr": "1412887d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412887d6",
            "instruction": "push r15"
          },
          {
            "addr": "1412887d8",
            "instruction": "push r14"
          },
          {
            "addr": "1412887da",
            "instruction": "push r13"
          },
          {
            "addr": "1412887dc",
            "instruction": "push r12"
          },
          {
            "addr": "1412887de",
            "instruction": "push rsi"
          },
          {
            "addr": "1412887df",
            "instruction": "push rdi"
          },
          {
            "addr": "1412887e0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412887e1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412887e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412887ec",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412887f1",
            "instruction": "lea rcx, [rbp+660h+var_150+8]"
          },
          {
            "addr": "1412887f8",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1412887fd",
            "instruction": "lea rcx, [rbp+660h+var_160]"
          },
          {
            "addr": "141288804",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288809",
            "instruction": "mov [rbp+660h+var_6D], 1"
          },
          {
            "addr": "141288810",
            "instruction": "mov [rbp+660h+var_6E], 1"
          },
          {
            "addr": "141288817",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "14128881c",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288820",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288821",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288822",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288823",
            "instruction": "pop r12"
          },
          {
            "addr": "141288825",
            "instruction": "pop r13"
          },
          {
            "addr": "141288827",
            "instruction": "pop r14"
          },
          {
            "addr": "141288829",
            "instruction": "pop r15"
          },
          {
            "addr": "14128882b",
            "instruction": "pop rbp"
          },
          {
            "addr": "14128882c",
            "instruction": "retn"
          },
          {
            "addr": "141288830",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288830"
          },
          {
            "addr": "141288835",
            "instruction": "push rbp"
          },
          {
            "addr": "141288836",
            "instruction": "push r15"
          },
          {
            "addr": "141288838",
            "instruction": "push r14"
          },
          {
            "addr": "14128883a",
            "instruction": "push r13"
          },
          {
            "addr": "14128883c",
            "instruction": "push r12"
          },
          {
            "addr": "14128883e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128883f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288840",
            "instruction": "push rbx"
          },
          {
            "addr": "141288841",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288845",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128884c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288851",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_160]"
          },
          {
            "addr": "141288858",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14128885b",
            "instruction": "jz short loc_14128886E",
            "refs": [
              {
                "addr": "0x14128886e",
                "name": "loc_14128886E"
              }
            ]
          },
          {
            "addr": "14128885d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141288860",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288863",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141288868",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128886e",
            "instruction": "mov edx, 78h ; 'x'",
            "label": "loc_14128886E"
          },
          {
            "addr": "141288873",
            "instruction": "mov rcx, [rbp+660h+var_80]"
          },
          {
            "addr": "14128887a",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14128887f",
            "instruction": "mov [rbp+660h+var_108], 0"
          },
          {
            "addr": "14128888a",
            "instruction": "mov [rbp+660h+var_5D], 1"
          },
          {
            "addr": "141288891",
            "instruction": "mov [rbp+660h+var_5E], 1"
          },
          {
            "addr": "141288898",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "14128889d",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412888a1",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412888a2",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412888a3",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412888a4",
            "instruction": "pop r12"
          },
          {
            "addr": "1412888a6",
            "instruction": "pop r13"
          },
          {
            "addr": "1412888a8",
            "instruction": "pop r14"
          },
          {
            "addr": "1412888aa",
            "instruction": "pop r15"
          },
          {
            "addr": "1412888ac",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412888ad",
            "instruction": "retn"
          },
          {
            "addr": "1412888b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412888B0"
          },
          {
            "addr": "1412888b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412888b6",
            "instruction": "push r15"
          },
          {
            "addr": "1412888b8",
            "instruction": "push r14"
          },
          {
            "addr": "1412888ba",
            "instruction": "push r13"
          },
          {
            "addr": "1412888bc",
            "instruction": "push r12"
          },
          {
            "addr": "1412888be",
            "instruction": "push rsi"
          },
          {
            "addr": "1412888bf",
            "instruction": "push rdi"
          },
          {
            "addr": "1412888c0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412888c1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412888c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412888cc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412888d1",
            "instruction": "mov rax, [rbp+660h+var_4F0]"
          },
          {
            "addr": "1412888d8",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1412888db",
            "instruction": "jz short loc_1412888EE",
            "refs": [
              {
                "addr": "0x1412888ee",
                "name": "loc_1412888EE"
              }
            ]
          },
          {
            "addr": "1412888dd",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412888e1",
            "instruction": "lea rcx, [rbp+660h+var_4F0]"
          },
          {
            "addr": "1412888e8",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412888ee",
            "instruction": "mov [rbp+660h+var_6B], 1",
            "label": "loc_1412888EE"
          },
          {
            "addr": "1412888f5",
            "instruction": "mov [rbp+660h+var_6C], 1"
          },
          {
            "addr": "1412888fc",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288901",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288905",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288906",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288907",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288908",
            "instruction": "pop r12"
          },
          {
            "addr": "14128890a",
            "instruction": "pop r13"
          },
          {
            "addr": "14128890c",
            "instruction": "pop r14"
          },
          {
            "addr": "14128890e",
            "instruction": "pop r15"
          },
          {
            "addr": "141288910",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288911",
            "instruction": "retn"
          },
          {
            "addr": "141288920",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288920"
          },
          {
            "addr": "141288925",
            "instruction": "push rbp"
          },
          {
            "addr": "141288926",
            "instruction": "push r15"
          },
          {
            "addr": "141288928",
            "instruction": "push r14"
          },
          {
            "addr": "14128892a",
            "instruction": "push r13"
          },
          {
            "addr": "14128892c",
            "instruction": "push r12"
          },
          {
            "addr": "14128892e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128892f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288930",
            "instruction": "push rbx"
          },
          {
            "addr": "141288931",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288935",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128893c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288941",
            "instruction": "mov rax, [rbp+660h+var_530]"
          },
          {
            "addr": "141288948",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14128894b",
            "instruction": "jz short loc_14128895E",
            "refs": [
              {
                "addr": "0x14128895e",
                "name": "loc_14128895E"
              }
            ]
          },
          {
            "addr": "14128894d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288951",
            "instruction": "lea rcx, [rbp+660h+var_530]"
          },
          {
            "addr": "141288958",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128895e",
            "instruction": "mov [rbp+660h+var_6F], 1",
            "label": "loc_14128895E"
          },
          {
            "addr": "141288965",
            "instruction": "mov [rbp+660h+var_70], 1"
          },
          {
            "addr": "14128896c",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288971",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288975",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288976",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288977",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288978",
            "instruction": "pop r12"
          },
          {
            "addr": "14128897a",
            "instruction": "pop r13"
          },
          {
            "addr": "14128897c",
            "instruction": "pop r14"
          },
          {
            "addr": "14128897e",
            "instruction": "pop r15"
          },
          {
            "addr": "141288980",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288981",
            "instruction": "retn"
          },
          {
            "addr": "141288990",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288990"
          },
          {
            "addr": "141288995",
            "instruction": "push rbp"
          },
          {
            "addr": "141288996",
            "instruction": "push r15"
          },
          {
            "addr": "141288998",
            "instruction": "push r14"
          },
          {
            "addr": "14128899a",
            "instruction": "push r13"
          },
          {
            "addr": "14128899c",
            "instruction": "push r12"
          },
          {
            "addr": "14128899e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128899f",
            "instruction": "push rdi"
          },
          {
            "addr": "1412889a0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412889a1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412889a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412889ac",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412889b1",
            "instruction": "lea rcx, [rbp+660h+var_220]"
          },
          {
            "addr": "1412889b8",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1412889bd",
            "instruction": "mov [rbp+660h+var_71], 1"
          },
          {
            "addr": "1412889c4",
            "instruction": "mov [rbp+660h+var_72], 1"
          },
          {
            "addr": "1412889cb",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412889d0",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412889d4",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412889d5",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412889d6",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412889d7",
            "instruction": "pop r12"
          },
          {
            "addr": "1412889d9",
            "instruction": "pop r13"
          },
          {
            "addr": "1412889db",
            "instruction": "pop r14"
          },
          {
            "addr": "1412889dd",
            "instruction": "pop r15"
          },
          {
            "addr": "1412889df",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412889e0",
            "instruction": "retn"
          },
          {
            "addr": "1412889f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412889F0"
          },
          {
            "addr": "1412889f5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412889f6",
            "instruction": "push r15"
          },
          {
            "addr": "1412889f8",
            "instruction": "push r14"
          },
          {
            "addr": "1412889fa",
            "instruction": "push r13"
          },
          {
            "addr": "1412889fc",
            "instruction": "push r12"
          },
          {
            "addr": "1412889fe",
            "instruction": "push rsi"
          },
          {
            "addr": "1412889ff",
            "instruction": "push rdi"
          },
          {
            "addr": "141288a00",
            "instruction": "push rbx"
          },
          {
            "addr": "141288a01",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288a05",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288a0c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288a11",
            "instruction": "lea rcx, [rbp+660h+var_5F0]"
          },
          {
            "addr": "141288a15",
            "instruction": "call sub_141289400",
            "refs": [
              {
                "addr": "0x141289400",
                "name": "sub_141289400"
              }
            ]
          },
          {
            "addr": "141288a1a",
            "instruction": "mov [rbp+660h+var_59], 0"
          },
          {
            "addr": "141288a21",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288a26",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288a2a",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288a2b",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288a2c",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288a2d",
            "instruction": "pop r12"
          },
          {
            "addr": "141288a2f",
            "instruction": "pop r13"
          },
          {
            "addr": "141288a31",
            "instruction": "pop r14"
          },
          {
            "addr": "141288a33",
            "instruction": "pop r15"
          },
          {
            "addr": "141288a35",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288a36",
            "instruction": "retn"
          },
          {
            "addr": "141288a40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288A40"
          },
          {
            "addr": "141288a45",
            "instruction": "push rbp"
          },
          {
            "addr": "141288a46",
            "instruction": "push r15"
          },
          {
            "addr": "141288a48",
            "instruction": "push r14"
          },
          {
            "addr": "141288a4a",
            "instruction": "push r13"
          },
          {
            "addr": "141288a4c",
            "instruction": "push r12"
          },
          {
            "addr": "141288a4e",
            "instruction": "push rsi"
          },
          {
            "addr": "141288a4f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288a50",
            "instruction": "push rbx"
          },
          {
            "addr": "141288a51",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288a55",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288a5c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288a61",
            "instruction": "mov edx, 208h"
          },
          {
            "addr": "141288a66",
            "instruction": "mov rcx, [rbp+660h+var_80]"
          },
          {
            "addr": "141288a6d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "141288a72",
            "instruction": "mov [rbp+660h+var_61], 1"
          },
          {
            "addr": "141288a79",
            "instruction": "mov [rbp+660h+var_62], 1"
          },
          {
            "addr": "141288a80",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288a85",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288a89",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288a8a",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288a8b",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288a8c",
            "instruction": "pop r12"
          },
          {
            "addr": "141288a8e",
            "instruction": "pop r13"
          },
          {
            "addr": "141288a90",
            "instruction": "pop r14"
          },
          {
            "addr": "141288a92",
            "instruction": "pop r15"
          },
          {
            "addr": "141288a94",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288a95",
            "instruction": "retn"
          },
          {
            "addr": "141288aa0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288AA0"
          },
          {
            "addr": "141288aa5",
            "instruction": "push rbp"
          },
          {
            "addr": "141288aa6",
            "instruction": "push r15"
          },
          {
            "addr": "141288aa8",
            "instruction": "push r14"
          },
          {
            "addr": "141288aaa",
            "instruction": "push r13"
          },
          {
            "addr": "141288aac",
            "instruction": "push r12"
          },
          {
            "addr": "141288aae",
            "instruction": "push rsi"
          },
          {
            "addr": "141288aaf",
            "instruction": "push rdi"
          },
          {
            "addr": "141288ab0",
            "instruction": "push rbx"
          },
          {
            "addr": "141288ab1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288ab5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288abc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288ac1",
            "instruction": "lea rcx, [rbp+660h+var_640]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 2800
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "141288ac5",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "141288aca",
            "instruction": "mov [rbp+660h+var_65], 1"
          },
          {
            "addr": "141288ad1",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288ad6",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288ada",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288adb",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288adc",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288add",
            "instruction": "pop r12"
          },
          {
            "addr": "141288adf",
            "instruction": "pop r13"
          },
          {
            "addr": "141288ae1",
            "instruction": "pop r14"
          },
          {
            "addr": "141288ae3",
            "instruction": "pop r15"
          },
          {
            "addr": "141288ae5",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288ae6",
            "instruction": "retn"
          },
          {
            "addr": "141288af0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288AF0"
          },
          {
            "addr": "141288af5",
            "instruction": "push rbp"
          },
          {
            "addr": "141288af6",
            "instruction": "push r15"
          },
          {
            "addr": "141288af8",
            "instruction": "push r14"
          },
          {
            "addr": "141288afa",
            "instruction": "push r13"
          },
          {
            "addr": "141288afc",
            "instruction": "push r12"
          },
          {
            "addr": "141288afe",
            "instruction": "push rsi"
          },
          {
            "addr": "141288aff",
            "instruction": "push rdi"
          },
          {
            "addr": "141288b00",
            "instruction": "push rbx"
          },
          {
            "addr": "141288b01",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288b05",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288b0c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288b11",
            "instruction": "movzx ebx, [rbp+660h+var_59]"
          },
          {
            "addr": "141288b18",
            "instruction": "lea rcx, [rbp+660h+var_640]"
          },
          {
            "addr": "141288b1c",
            "instruction": "call sub_1435A1A50",
            "refs": [
              {
                "addr": "0x1435a1a50",
                "name": "sub_1435A1A50"
              }
            ]
          },
          {
            "addr": "141288b21",
            "instruction": "mov [rbp+660h+var_66], bl"
          },
          {
            "addr": "141288b27",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288b2c",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288b30",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288b31",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288b32",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288b33",
            "instruction": "pop r12"
          },
          {
            "addr": "141288b35",
            "instruction": "pop r13"
          },
          {
            "addr": "141288b37",
            "instruction": "pop r14"
          },
          {
            "addr": "141288b39",
            "instruction": "pop r15"
          },
          {
            "addr": "141288b3b",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288b3c",
            "instruction": "retn"
          },
          {
            "addr": "141288b40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288B40"
          },
          {
            "addr": "141288b45",
            "instruction": "push rbp"
          },
          {
            "addr": "141288b46",
            "instruction": "push r15"
          },
          {
            "addr": "141288b48",
            "instruction": "push r14"
          },
          {
            "addr": "141288b4a",
            "instruction": "push r13"
          },
          {
            "addr": "141288b4c",
            "instruction": "push r12"
          },
          {
            "addr": "141288b4e",
            "instruction": "push rsi"
          },
          {
            "addr": "141288b4f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288b50",
            "instruction": "push rbx"
          },
          {
            "addr": "141288b51",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288b55",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288b5c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288b61",
            "instruction": "movzx ebx, [rbp+660h+var_66]"
          },
          {
            "addr": "141288b68",
            "instruction": "lea rcx, [rbp+660h+var_330]"
          },
          {
            "addr": "141288b6f",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "141288b74",
            "instruction": "mov [rbp+660h+var_5A], bl"
          },
          {
            "addr": "141288b7a",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288b7f",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288b83",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288b84",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288b85",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288b86",
            "instruction": "pop r12"
          },
          {
            "addr": "141288b88",
            "instruction": "pop r13"
          },
          {
            "addr": "141288b8a",
            "instruction": "pop r14"
          },
          {
            "addr": "141288b8c",
            "instruction": "pop r15"
          },
          {
            "addr": "141288b8e",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288b8f",
            "instruction": "retn"
          },
          {
            "addr": "141288b90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288B90"
          },
          {
            "addr": "141288b95",
            "instruction": "push rbp"
          },
          {
            "addr": "141288b96",
            "instruction": "push r15"
          },
          {
            "addr": "141288b98",
            "instruction": "push r14"
          },
          {
            "addr": "141288b9a",
            "instruction": "push r13"
          },
          {
            "addr": "141288b9c",
            "instruction": "push r12"
          },
          {
            "addr": "141288b9e",
            "instruction": "push rsi"
          },
          {
            "addr": "141288b9f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288ba0",
            "instruction": "push rbx"
          },
          {
            "addr": "141288ba1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288ba5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288bac",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288bb1",
            "instruction": "movzx ebx, [rbp+660h+var_5A]"
          },
          {
            "addr": "141288bb8",
            "instruction": "lea rcx, [rbp+660h+var_2E0]"
          },
          {
            "addr": "141288bbf",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288bc4",
            "instruction": "mov [rbp+660h+var_67], bl"
          },
          {
            "addr": "141288bca",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288bcf",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288bd3",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288bd4",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288bd5",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288bd6",
            "instruction": "pop r12"
          },
          {
            "addr": "141288bd8",
            "instruction": "pop r13"
          },
          {
            "addr": "141288bda",
            "instruction": "pop r14"
          },
          {
            "addr": "141288bdc",
            "instruction": "pop r15"
          },
          {
            "addr": "141288bde",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288bdf",
            "instruction": "retn"
          },
          {
            "addr": "141288be0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288BE0"
          },
          {
            "addr": "141288be5",
            "instruction": "push rbp"
          },
          {
            "addr": "141288be6",
            "instruction": "push r15"
          },
          {
            "addr": "141288be8",
            "instruction": "push r14"
          },
          {
            "addr": "141288bea",
            "instruction": "push r13"
          },
          {
            "addr": "141288bec",
            "instruction": "push r12"
          },
          {
            "addr": "141288bee",
            "instruction": "push rsi"
          },
          {
            "addr": "141288bef",
            "instruction": "push rdi"
          },
          {
            "addr": "141288bf0",
            "instruction": "push rbx"
          },
          {
            "addr": "141288bf1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288bf5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288bfc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288c01",
            "instruction": "movzx ebx, [rbp+660h+var_67]"
          },
          {
            "addr": "141288c08",
            "instruction": "lea rcx, [rbp+660h+var_2B0]"
          },
          {
            "addr": "141288c0f",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288c14",
            "instruction": "lea rcx, [rbp+660h+var_100]"
          },
          {
            "addr": "141288c1b",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288c20",
            "instruction": "mov [rbp+660h+var_5C], bl"
          },
          {
            "addr": "141288c26",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288c2b",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288c2f",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288c30",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288c31",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288c32",
            "instruction": "pop r12"
          },
          {
            "addr": "141288c34",
            "instruction": "pop r13"
          },
          {
            "addr": "141288c36",
            "instruction": "pop r14"
          },
          {
            "addr": "141288c38",
            "instruction": "pop r15"
          },
          {
            "addr": "141288c3a",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288c3b",
            "instruction": "retn"
          },
          {
            "addr": "141288c40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288C40"
          },
          {
            "addr": "141288c45",
            "instruction": "push rbp"
          },
          {
            "addr": "141288c46",
            "instruction": "push r15"
          },
          {
            "addr": "141288c48",
            "instruction": "push r14"
          },
          {
            "addr": "141288c4a",
            "instruction": "push r13"
          },
          {
            "addr": "141288c4c",
            "instruction": "push r12"
          },
          {
            "addr": "141288c4e",
            "instruction": "push rsi"
          },
          {
            "addr": "141288c4f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288c50",
            "instruction": "push rbx"
          },
          {
            "addr": "141288c51",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288c55",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288c5c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288c61",
            "instruction": "movzx ebx, [rbp+660h+var_5C]"
          },
          {
            "addr": "141288c68",
            "instruction": "cmp bl, 1"
          },
          {
            "addr": "141288c6b",
            "instruction": "jnz short loc_141288C8A",
            "refs": [
              {
                "addr": "0x141288c8a",
                "name": "loc_141288C8A"
              }
            ]
          },
          {
            "addr": "141288c6d",
            "instruction": "mov rax, [rbp+660h+var_440]"
          },
          {
            "addr": "141288c74",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141288c77",
            "instruction": "jz short loc_141288C8A",
            "refs": [
              {
                "addr": "0x141288c8a",
                "name": "loc_141288C8A"
              }
            ]
          },
          {
            "addr": "141288c79",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288c7d",
            "instruction": "lea rcx, [rbp+660h+var_440]"
          },
          {
            "addr": "141288c84",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288c8a",
            "instruction": "mov [rbp+660h+var_68], bl",
            "label": "loc_141288C8A"
          },
          {
            "addr": "141288c90",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288c95",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288c99",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288c9a",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288c9b",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288c9c",
            "instruction": "pop r12"
          },
          {
            "addr": "141288c9e",
            "instruction": "pop r13"
          },
          {
            "addr": "141288ca0",
            "instruction": "pop r14"
          },
          {
            "addr": "141288ca2",
            "instruction": "pop r15"
          },
          {
            "addr": "141288ca4",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288ca5",
            "instruction": "retn"
          },
          {
            "addr": "141288cb0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288CB0"
          },
          {
            "addr": "141288cb5",
            "instruction": "push rbp"
          },
          {
            "addr": "141288cb6",
            "instruction": "push r15"
          },
          {
            "addr": "141288cb8",
            "instruction": "push r14"
          },
          {
            "addr": "141288cba",
            "instruction": "push r13"
          },
          {
            "addr": "141288cbc",
            "instruction": "push r12"
          },
          {
            "addr": "141288cbe",
            "instruction": "push rsi"
          },
          {
            "addr": "141288cbf",
            "instruction": "push rdi"
          },
          {
            "addr": "141288cc0",
            "instruction": "push rbx"
          },
          {
            "addr": "141288cc1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288cc5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288ccc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288cd1",
            "instruction": "movzx ebx, [rbp+660h+var_68]"
          },
          {
            "addr": "141288cd8",
            "instruction": "lea rcx, [rbp+660h+var_1D0]"
          },
          {
            "addr": "141288cdf",
            "instruction": "call sub_141289610",
            "refs": [
              {
                "addr": "0x141289610",
                "name": "sub_141289610"
              }
            ]
          },
          {
            "addr": "141288ce4",
            "instruction": "cmp bl, 1"
          },
          {
            "addr": "141288ce7",
            "instruction": "jnz short loc_141288CF2",
            "refs": [
              {
                "addr": "0x141288cf2",
                "name": "loc_141288CF2"
              }
            ]
          },
          {
            "addr": "141288ce9",
            "instruction": "lea rcx, [rbp+660h+var_5F0]"
          },
          {
            "addr": "141288ced",
            "instruction": "call sub_141289830",
            "refs": [
              {
                "addr": "0x141289830",
                "name": "sub_141289830"
              }
            ]
          },
          {
            "addr": "141288cf2",
            "instruction": "lea rcx, [rbp+660h+var_1F0]",
            "label": "loc_141288CF2"
          },
          {
            "addr": "141288cf9",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288cfe",
            "instruction": "mov [rbp+660h+var_69], 0"
          },
          {
            "addr": "141288d05",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288d0a",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288d0e",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288d0f",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288d10",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288d11",
            "instruction": "pop r12"
          },
          {
            "addr": "141288d13",
            "instruction": "pop r13"
          },
          {
            "addr": "141288d15",
            "instruction": "pop r14"
          },
          {
            "addr": "141288d17",
            "instruction": "pop r15"
          },
          {
            "addr": "141288d19",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288d1a",
            "instruction": "retn"
          },
          {
            "addr": "141288d20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288D20"
          },
          {
            "addr": "141288d25",
            "instruction": "push rbp"
          },
          {
            "addr": "141288d26",
            "instruction": "push r15"
          },
          {
            "addr": "141288d28",
            "instruction": "push r14"
          },
          {
            "addr": "141288d2a",
            "instruction": "push r13"
          },
          {
            "addr": "141288d2c",
            "instruction": "push r12"
          },
          {
            "addr": "141288d2e",
            "instruction": "push rsi"
          },
          {
            "addr": "141288d2f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288d30",
            "instruction": "push rbx"
          },
          {
            "addr": "141288d31",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288d35",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288d3c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288d41",
            "instruction": "movzx ebx, [rbp+660h+var_69]"
          },
          {
            "addr": "141288d48",
            "instruction": "cmp bl, 1"
          },
          {
            "addr": "141288d4b",
            "instruction": "jnz short loc_141288D6A",
            "refs": [
              {
                "addr": "0x141288d6a",
                "name": "loc_141288D6A"
              }
            ]
          },
          {
            "addr": "141288d4d",
            "instruction": "mov rcx, [rbp+660h+var_478]"
          },
          {
            "addr": "141288d54",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141288d57",
            "instruction": "jz short loc_141288D6A",
            "refs": [
              {
                "addr": "0x141288d6a",
                "name": "loc_141288D6A"
              }
            ]
          },
          {
            "addr": "141288d59",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141288d5c",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288d5f",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141288d64",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288d6a",
            "instruction": "mov [rbp+660h+var_64], bl",
            "label": "loc_141288D6A"
          },
          {
            "addr": "141288d70",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288d75",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288d79",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288d7a",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288d7b",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288d7c",
            "instruction": "pop r12"
          },
          {
            "addr": "141288d7e",
            "instruction": "pop r13"
          },
          {
            "addr": "141288d80",
            "instruction": "pop r14"
          },
          {
            "addr": "141288d82",
            "instruction": "pop r15"
          },
          {
            "addr": "141288d84",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288d85",
            "instruction": "retn"
          },
          {
            "addr": "141288d90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288D90"
          },
          {
            "addr": "141288d95",
            "instruction": "push rbp"
          },
          {
            "addr": "141288d96",
            "instruction": "push r15"
          },
          {
            "addr": "141288d98",
            "instruction": "push r14"
          },
          {
            "addr": "141288d9a",
            "instruction": "push r13"
          },
          {
            "addr": "141288d9c",
            "instruction": "push r12"
          },
          {
            "addr": "141288d9e",
            "instruction": "push rsi"
          },
          {
            "addr": "141288d9f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288da0",
            "instruction": "push rbx"
          },
          {
            "addr": "141288da1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288da5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288dac",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288db1",
            "instruction": "movzx ebx, [rbp+660h+var_64]"
          },
          {
            "addr": "141288db8",
            "instruction": "lea rcx, [rbp+660h+var_298]"
          },
          {
            "addr": "141288dbf",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288dc4",
            "instruction": "mov [rbp+660h+var_6A], bl"
          },
          {
            "addr": "141288dca",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288dcf",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288dd3",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288dd4",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288dd5",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288dd6",
            "instruction": "pop r12"
          },
          {
            "addr": "141288dd8",
            "instruction": "pop r13"
          },
          {
            "addr": "141288dda",
            "instruction": "pop r14"
          },
          {
            "addr": "141288ddc",
            "instruction": "pop r15"
          },
          {
            "addr": "141288dde",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288ddf",
            "instruction": "retn"
          },
          {
            "addr": "141288de0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288DE0"
          },
          {
            "addr": "141288de5",
            "instruction": "push rbp"
          },
          {
            "addr": "141288de6",
            "instruction": "push r15"
          },
          {
            "addr": "141288de8",
            "instruction": "push r14"
          },
          {
            "addr": "141288dea",
            "instruction": "push r13"
          },
          {
            "addr": "141288dec",
            "instruction": "push r12"
          },
          {
            "addr": "141288dee",
            "instruction": "push rsi"
          },
          {
            "addr": "141288def",
            "instruction": "push rdi"
          },
          {
            "addr": "141288df0",
            "instruction": "push rbx"
          },
          {
            "addr": "141288df1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288df5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288dfc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288e01",
            "instruction": "movzx ebx, [rbp+660h+var_6A]"
          },
          {
            "addr": "141288e08",
            "instruction": "cmp bl, 1"
          },
          {
            "addr": "141288e0b",
            "instruction": "jnz short loc_141288E3D",
            "refs": [
              {
                "addr": "0x141288e3d",
                "name": "loc_141288E3D"
              }
            ]
          },
          {
            "addr": "141288e0d",
            "instruction": "lea rcx, [rbp+660h+var_490]"
          },
          {
            "addr": "141288e14",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288e19",
            "instruction": "lea rcx, [rbp+660h+var_4A0]"
          },
          {
            "addr": "141288e20",
            "instruction": "call sub_140960960",
            "refs": [
              {
                "addr": "0x140960960",
                "name": "sub_140960960"
              }
            ]
          },
          {
            "addr": "141288e25",
            "instruction": "lea rcx, [rbp+660h+var_4B0]"
          },
          {
            "addr": "141288e2c",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "141288e31",
            "instruction": "lea rcx, [rbp+660h+var_570]"
          },
          {
            "addr": "141288e38",
            "instruction": "call sub_141289D70",
            "refs": [
              {
                "addr": "0x141289d70",
                "name": "sub_141289D70"
              }
            ]
          },
          {
            "addr": "141288e3d",
            "instruction": "mov [rbp+660h+var_6B], 0",
            "label": "loc_141288E3D"
          },
          {
            "addr": "141288e44",
            "instruction": "mov [rbp+660h+var_6C], bl"
          },
          {
            "addr": "141288e4a",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288e4f",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288e53",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288e54",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288e55",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288e56",
            "instruction": "pop r12"
          },
          {
            "addr": "141288e58",
            "instruction": "pop r13"
          },
          {
            "addr": "141288e5a",
            "instruction": "pop r14"
          },
          {
            "addr": "141288e5c",
            "instruction": "pop r15"
          },
          {
            "addr": "141288e5e",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288e5f",
            "instruction": "retn"
          },
          {
            "addr": "141288e60",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288E60"
          },
          {
            "addr": "141288e65",
            "instruction": "push rbp"
          },
          {
            "addr": "141288e66",
            "instruction": "push r15"
          },
          {
            "addr": "141288e68",
            "instruction": "push r14"
          },
          {
            "addr": "141288e6a",
            "instruction": "push r13"
          },
          {
            "addr": "141288e6c",
            "instruction": "push r12"
          },
          {
            "addr": "141288e6e",
            "instruction": "push rsi"
          },
          {
            "addr": "141288e6f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288e70",
            "instruction": "push rbx"
          },
          {
            "addr": "141288e71",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288e75",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288e7c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288e81",
            "instruction": "movzx ebx, [rbp+660h+var_6C]"
          },
          {
            "addr": "141288e88",
            "instruction": "movzx esi, [rbp+660h+var_6B]"
          },
          {
            "addr": "141288e8f",
            "instruction": "lea rcx, [rbp+660h+var_160]"
          },
          {
            "addr": "141288e96",
            "instruction": "call sub_1411C30B0",
            "refs": [
              {
                "addr": "0x1411c30b0",
                "name": "sub_1411C30B0"
              }
            ]
          },
          {
            "addr": "141288e9b",
            "instruction": "mov [rbp+660h+var_6D], sil"
          },
          {
            "addr": "141288ea2",
            "instruction": "mov [rbp+660h+var_6E], bl"
          },
          {
            "addr": "141288ea8",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288ead",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288eb1",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288eb2",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288eb3",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288eb4",
            "instruction": "pop r12"
          },
          {
            "addr": "141288eb6",
            "instruction": "pop r13"
          },
          {
            "addr": "141288eb8",
            "instruction": "pop r14"
          },
          {
            "addr": "141288eba",
            "instruction": "pop r15"
          },
          {
            "addr": "141288ebc",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288ebd",
            "instruction": "retn"
          },
          {
            "addr": "141288ec0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288EC0"
          },
          {
            "addr": "141288ec5",
            "instruction": "push rbp"
          },
          {
            "addr": "141288ec6",
            "instruction": "push r15"
          },
          {
            "addr": "141288ec8",
            "instruction": "push r14"
          },
          {
            "addr": "141288eca",
            "instruction": "push r13"
          },
          {
            "addr": "141288ecc",
            "instruction": "push r12"
          },
          {
            "addr": "141288ece",
            "instruction": "push rsi"
          },
          {
            "addr": "141288ecf",
            "instruction": "push rdi"
          },
          {
            "addr": "141288ed0",
            "instruction": "push rbx"
          },
          {
            "addr": "141288ed1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288ed5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288edc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288ee1",
            "instruction": "movzx ebx, [rbp+660h+var_6E]"
          },
          {
            "addr": "141288ee8",
            "instruction": "movzx esi, [rbp+660h+var_6D]"
          },
          {
            "addr": "141288eef",
            "instruction": "cmp sil, 1"
          },
          {
            "addr": "141288ef3",
            "instruction": "jnz short loc_141288F12",
            "refs": [
              {
                "addr": "0x141288f12",
                "name": "loc_141288F12"
              }
            ]
          },
          {
            "addr": "141288ef5",
            "instruction": "mov rax, [rbp+660h+var_530]"
          },
          {
            "addr": "141288efc",
            "instruction": "test rax, rax"
          },
          {
            "addr": "141288eff",
            "instruction": "jz short loc_141288F12",
            "refs": [
              {
                "addr": "0x141288f12",
                "name": "loc_141288F12"
              }
            ]
          },
          {
            "addr": "141288f01",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "141288f05",
            "instruction": "lea rcx, [rbp+660h+var_530]"
          },
          {
            "addr": "141288f0c",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288f12",
            "instruction": "mov [rbp+660h+var_6F], sil",
            "label": "loc_141288F12"
          },
          {
            "addr": "141288f19",
            "instruction": "and bl, 1"
          },
          {
            "addr": "141288f1c",
            "instruction": "mov [rbp+660h+var_70], bl"
          },
          {
            "addr": "141288f22",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288f27",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288f2b",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288f2c",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288f2d",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288f2e",
            "instruction": "pop r12"
          },
          {
            "addr": "141288f30",
            "instruction": "pop r13"
          },
          {
            "addr": "141288f32",
            "instruction": "pop r14"
          },
          {
            "addr": "141288f34",
            "instruction": "pop r15"
          },
          {
            "addr": "141288f36",
            "instruction": "pop rbp"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 3150
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "141288f37",
            "instruction": "retn"
          },
          {
            "addr": "141288f40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288F40"
          },
          {
            "addr": "141288f45",
            "instruction": "push rbp"
          },
          {
            "addr": "141288f46",
            "instruction": "push r15"
          },
          {
            "addr": "141288f48",
            "instruction": "push r14"
          },
          {
            "addr": "141288f4a",
            "instruction": "push r13"
          },
          {
            "addr": "141288f4c",
            "instruction": "push r12"
          },
          {
            "addr": "141288f4e",
            "instruction": "push rsi"
          },
          {
            "addr": "141288f4f",
            "instruction": "push rdi"
          },
          {
            "addr": "141288f50",
            "instruction": "push rbx"
          },
          {
            "addr": "141288f51",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288f55",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288f5c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288f61",
            "instruction": "movzx ebx, [rbp+660h+var_70]"
          },
          {
            "addr": "141288f68",
            "instruction": "movzx esi, [rbp+660h+var_6F]"
          },
          {
            "addr": "141288f6f",
            "instruction": "lea rcx, [rbp+660h+var_280]"
          },
          {
            "addr": "141288f76",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141288f7b",
            "instruction": "cmp sil, 1"
          },
          {
            "addr": "141288f7f",
            "instruction": "jnz short loc_141288F9E",
            "refs": [
              {
                "addr": "0x141288f9e",
                "name": "loc_141288F9E"
              }
            ]
          },
          {
            "addr": "141288f81",
            "instruction": "mov rcx, [rbp+660h+var_538]"
          },
          {
            "addr": "141288f88",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141288f8b",
            "instruction": "jz short loc_141288F9E",
            "refs": [
              {
                "addr": "0x141288f9e",
                "name": "loc_141288F9E"
              }
            ]
          },
          {
            "addr": "141288f8d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141288f90",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141288f93",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141288f98",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "141288f9e",
            "instruction": "mov [rbp+660h+var_108], 0",
            "label": "loc_141288F9E"
          },
          {
            "addr": "141288fa9",
            "instruction": "mov [rbp+660h+var_5D], sil"
          },
          {
            "addr": "141288fb0",
            "instruction": "and bl, 1"
          },
          {
            "addr": "141288fb3",
            "instruction": "mov [rbp+660h+var_5E], bl"
          },
          {
            "addr": "141288fb9",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141288fbe",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141288fc2",
            "instruction": "pop rbx"
          },
          {
            "addr": "141288fc3",
            "instruction": "pop rdi"
          },
          {
            "addr": "141288fc4",
            "instruction": "pop rsi"
          },
          {
            "addr": "141288fc5",
            "instruction": "pop r12"
          },
          {
            "addr": "141288fc7",
            "instruction": "pop r13"
          },
          {
            "addr": "141288fc9",
            "instruction": "pop r14"
          },
          {
            "addr": "141288fcb",
            "instruction": "pop r15"
          },
          {
            "addr": "141288fcd",
            "instruction": "pop rbp"
          },
          {
            "addr": "141288fce",
            "instruction": "retn"
          },
          {
            "addr": "141288fd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141288FD0"
          },
          {
            "addr": "141288fd5",
            "instruction": "push rbp"
          },
          {
            "addr": "141288fd6",
            "instruction": "push r15"
          },
          {
            "addr": "141288fd8",
            "instruction": "push r14"
          },
          {
            "addr": "141288fda",
            "instruction": "push r13"
          },
          {
            "addr": "141288fdc",
            "instruction": "push r12"
          },
          {
            "addr": "141288fde",
            "instruction": "push rsi"
          },
          {
            "addr": "141288fdf",
            "instruction": "push rdi"
          },
          {
            "addr": "141288fe0",
            "instruction": "push rbx"
          },
          {
            "addr": "141288fe1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141288fe5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141288fec",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141288ff1",
            "instruction": "movzx ebx, [rbp+660h+var_5E]"
          },
          {
            "addr": "141288ff8",
            "instruction": "movzx esi, [rbp+660h+var_5D]"
          },
          {
            "addr": "141288fff",
            "instruction": "mov rcx, [rbp+660h+var_108]"
          },
          {
            "addr": "141289006",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141289009",
            "instruction": "jz short loc_14128901C",
            "refs": [
              {
                "addr": "0x14128901c",
                "name": "loc_14128901C"
              }
            ]
          },
          {
            "addr": "14128900b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128900e",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141289011",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141289016",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128901c",
            "instruction": "and sil, 1",
            "label": "loc_14128901C"
          },
          {
            "addr": "141289020",
            "instruction": "mov [rbp+660h+var_5F], sil"
          },
          {
            "addr": "141289027",
            "instruction": "and bl, 1"
          },
          {
            "addr": "14128902a",
            "instruction": "mov [rbp+660h+var_60], bl"
          },
          {
            "addr": "141289030",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141289035",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141289039",
            "instruction": "pop rbx"
          },
          {
            "addr": "14128903a",
            "instruction": "pop rdi"
          },
          {
            "addr": "14128903b",
            "instruction": "pop rsi"
          },
          {
            "addr": "14128903c",
            "instruction": "pop r12"
          },
          {
            "addr": "14128903e",
            "instruction": "pop r13"
          },
          {
            "addr": "141289040",
            "instruction": "pop r14"
          },
          {
            "addr": "141289042",
            "instruction": "pop r15"
          },
          {
            "addr": "141289044",
            "instruction": "pop rbp"
          },
          {
            "addr": "141289045",
            "instruction": "retn"
          },
          {
            "addr": "141289050",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141289050"
          },
          {
            "addr": "141289055",
            "instruction": "push rbp"
          },
          {
            "addr": "141289056",
            "instruction": "push r15"
          },
          {
            "addr": "141289058",
            "instruction": "push r14"
          },
          {
            "addr": "14128905a",
            "instruction": "push r13"
          },
          {
            "addr": "14128905c",
            "instruction": "push r12"
          },
          {
            "addr": "14128905e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128905f",
            "instruction": "push rdi"
          },
          {
            "addr": "141289060",
            "instruction": "push rbx"
          },
          {
            "addr": "141289061",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141289065",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128906c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141289071",
            "instruction": "movzx ebx, [rbp+660h+var_60]"
          },
          {
            "addr": "141289078",
            "instruction": "movzx esi, [rbp+660h+var_5F]"
          },
          {
            "addr": "14128907f",
            "instruction": "mov rcx, [rbp+660h+var_168]"
          },
          {
            "addr": "141289086",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "141289089",
            "instruction": "jz short loc_14128909C",
            "refs": [
              {
                "addr": "0x14128909c",
                "name": "loc_14128909C"
              }
            ]
          },
          {
            "addr": "14128908b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14128908e",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "141289091",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "141289096",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14128909c",
            "instruction": "and sil, 1",
            "label": "loc_14128909C"
          },
          {
            "addr": "1412890a0",
            "instruction": "mov [rbp+660h+var_61], sil"
          },
          {
            "addr": "1412890a7",
            "instruction": "and bl, 1"
          },
          {
            "addr": "1412890aa",
            "instruction": "mov [rbp+660h+var_62], bl"
          },
          {
            "addr": "1412890b0",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412890b5",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412890b9",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412890ba",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412890bb",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412890bc",
            "instruction": "pop r12"
          },
          {
            "addr": "1412890be",
            "instruction": "pop r13"
          },
          {
            "addr": "1412890c0",
            "instruction": "pop r14"
          },
          {
            "addr": "1412890c2",
            "instruction": "pop r15"
          },
          {
            "addr": "1412890c4",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412890c5",
            "instruction": "retn"
          },
          {
            "addr": "1412890d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412890D0"
          },
          {
            "addr": "1412890d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412890d6",
            "instruction": "push r15"
          },
          {
            "addr": "1412890d8",
            "instruction": "push r14"
          },
          {
            "addr": "1412890da",
            "instruction": "push r13"
          },
          {
            "addr": "1412890dc",
            "instruction": "push r12"
          },
          {
            "addr": "1412890de",
            "instruction": "push rsi"
          },
          {
            "addr": "1412890df",
            "instruction": "push rdi"
          },
          {
            "addr": "1412890e0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412890e1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412890e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412890ec",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412890f1",
            "instruction": "movzx ebx, [rbp+660h+var_62]"
          },
          {
            "addr": "1412890f8",
            "instruction": "movzx esi, [rbp+660h+var_61]"
          },
          {
            "addr": "1412890ff",
            "instruction": "lea rcx, [rbp+660h+var_220]"
          },
          {
            "addr": "141289106",
            "instruction": "call sub_141289E60",
            "refs": [
              {
                "addr": "0x141289e60",
                "name": "sub_141289E60"
              }
            ]
          },
          {
            "addr": "14128910b",
            "instruction": "mov [rbp+660h+var_71], sil"
          },
          {
            "addr": "141289112",
            "instruction": "mov [rbp+660h+var_72], bl"
          },
          {
            "addr": "141289118",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "14128911d",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141289121",
            "instruction": "pop rbx"
          },
          {
            "addr": "141289122",
            "instruction": "pop rdi"
          },
          {
            "addr": "141289123",
            "instruction": "pop rsi"
          },
          {
            "addr": "141289124",
            "instruction": "pop r12"
          },
          {
            "addr": "141289126",
            "instruction": "pop r13"
          },
          {
            "addr": "141289128",
            "instruction": "pop r14"
          },
          {
            "addr": "14128912a",
            "instruction": "pop r15"
          },
          {
            "addr": "14128912c",
            "instruction": "pop rbp"
          },
          {
            "addr": "14128912d",
            "instruction": "retn"
          },
          {
            "addr": "141289130",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141289130"
          },
          {
            "addr": "141289135",
            "instruction": "push rbp"
          },
          {
            "addr": "141289136",
            "instruction": "push r15"
          },
          {
            "addr": "141289138",
            "instruction": "push r14"
          },
          {
            "addr": "14128913a",
            "instruction": "push r13"
          },
          {
            "addr": "14128913c",
            "instruction": "push r12"
          },
          {
            "addr": "14128913e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128913f",
            "instruction": "push rdi"
          },
          {
            "addr": "141289140",
            "instruction": "push rbx"
          },
          {
            "addr": "141289141",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141289145",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128914c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141289151",
            "instruction": "movzx ebx, [rbp+660h+var_72]"
          },
          {
            "addr": "141289158",
            "instruction": "cmp [rbp+660h+var_71], 1"
          },
          {
            "addr": "14128915f",
            "instruction": "jnz short loc_14128916D",
            "refs": [
              {
                "addr": "0x14128916d",
                "name": "loc_14128916D"
              }
            ]
          },
          {
            "addr": "141289161",
            "instruction": "lea rcx, [rbp+660h+var_558]"
          },
          {
            "addr": "141289168",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "14128916d",
            "instruction": "and bl, 1",
            "label": "loc_14128916D"
          },
          {
            "addr": "141289170",
            "instruction": "mov [rbp+660h+var_5B], bl"
          },
          {
            "addr": "141289176",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "14128917b",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "14128917f",
            "instruction": "pop rbx"
          },
          {
            "addr": "141289180",
            "instruction": "pop rdi"
          },
          {
            "addr": "141289181",
            "instruction": "pop rsi"
          },
          {
            "addr": "141289182",
            "instruction": "pop r12"
          },
          {
            "addr": "141289184",
            "instruction": "pop r13"
          },
          {
            "addr": "141289186",
            "instruction": "pop r14"
          },
          {
            "addr": "141289188",
            "instruction": "pop r15"
          },
          {
            "addr": "14128918a",
            "instruction": "pop rbp"
          },
          {
            "addr": "14128918b",
            "instruction": "retn"
          },
          {
            "addr": "141289190",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141289190"
          },
          {
            "addr": "141289195",
            "instruction": "push rbp"
          },
          {
            "addr": "141289196",
            "instruction": "push r15"
          },
          {
            "addr": "141289198",
            "instruction": "push r14"
          },
          {
            "addr": "14128919a",
            "instruction": "push r13"
          },
          {
            "addr": "14128919c",
            "instruction": "push r12"
          },
          {
            "addr": "14128919e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128919f",
            "instruction": "push rdi"
          },
          {
            "addr": "1412891a0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412891a1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412891a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412891ac",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412891b1",
            "instruction": "movzx ebx, [rbp+660h+var_5B]"
          },
          {
            "addr": "1412891b8",
            "instruction": "cmp bl, 1"
          },
          {
            "addr": "1412891bb",
            "instruction": "jnz short loc_1412891D5",
            "refs": [
              {
                "addr": "0x1412891d5",
                "name": "loc_1412891D5"
              }
            ]
          },
          {
            "addr": "1412891bd",
            "instruction": "lea rcx, [rbp+660h+var_588]"
          },
          {
            "addr": "1412891c4",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1412891c9",
            "instruction": "lea rcx, [rbp+660h+var_598]"
          },
          {
            "addr": "1412891d0",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1412891d5",
            "instruction": "mov [rbp+660h+var_65], bl",
            "label": "loc_1412891D5"
          },
          {
            "addr": "1412891db",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412891e0",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412891e4",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412891e5",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412891e6",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412891e7",
            "instruction": "pop r12"
          },
          {
            "addr": "1412891e9",
            "instruction": "pop r13"
          },
          {
            "addr": "1412891eb",
            "instruction": "pop r14"
          },
          {
            "addr": "1412891ed",
            "instruction": "pop r15"
          },
          {
            "addr": "1412891ef",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412891f0",
            "instruction": "retn"
          },
          {
            "addr": "141289200",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141289200"
          },
          {
            "addr": "141289205",
            "instruction": "push rbp"
          },
          {
            "addr": "141289206",
            "instruction": "push r15"
          },
          {
            "addr": "141289208",
            "instruction": "push r14"
          },
          {
            "addr": "14128920a",
            "instruction": "push r13"
          },
          {
            "addr": "14128920c",
            "instruction": "push r12"
          },
          {
            "addr": "14128920e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128920f",
            "instruction": "push rdi"
          },
          {
            "addr": "141289210",
            "instruction": "push rbx"
          },
          {
            "addr": "141289211",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141289215",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128921c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141289221",
            "instruction": "movzx ebx, [rbp+660h+var_65]"
          },
          {
            "addr": "141289228",
            "instruction": "lea rcx, [rbp+660h+var_2C8]"
          },
          {
            "addr": "14128922f",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141289234",
            "instruction": "mov [rbp+660h+var_73], bl"
          },
          {
            "addr": "14128923a",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "14128923f",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141289243",
            "instruction": "pop rbx"
          },
          {
            "addr": "141289244",
            "instruction": "pop rdi"
          },
          {
            "addr": "141289245",
            "instruction": "pop rsi"
          },
          {
            "addr": "141289246",
            "instruction": "pop r12"
          },
          {
            "addr": "141289248",
            "instruction": "pop r13"
          },
          {
            "addr": "14128924a",
            "instruction": "pop r14"
          },
          {
            "addr": "14128924c",
            "instruction": "pop r15"
          },
          {
            "addr": "14128924e",
            "instruction": "pop rbp"
          },
          {
            "addr": "14128924f",
            "instruction": "retn"
          },
          {
            "addr": "141289250",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141289250"
          },
          {
            "addr": "141289255",
            "instruction": "push rbp"
          },
          {
            "addr": "141289256",
            "instruction": "push r15"
          },
          {
            "addr": "141289258",
            "instruction": "push r14"
          },
          {
            "addr": "14128925a",
            "instruction": "push r13"
          },
          {
            "addr": "14128925c",
            "instruction": "push r12"
          },
          {
            "addr": "14128925e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128925f",
            "instruction": "push rdi"
          },
          {
            "addr": "141289260",
            "instruction": "push rbx"
          },
          {
            "addr": "141289261",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141289265",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128926c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141289271",
            "instruction": "movzx ebx, [rbp+660h+var_73]"
          },
          {
            "addr": "141289278",
            "instruction": "cmp bl, 1"
          },
          {
            "addr": "14128927b",
            "instruction": "jnz short loc_141289289",
            "refs": [
              {
                "addr": "0x141289289",
                "name": "loc_141289289"
              }
            ]
          },
          {
            "addr": "14128927d",
            "instruction": "lea rcx, [rbp+660h+var_5B8]"
          },
          {
            "addr": "141289284",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "141289289",
            "instruction": "mov [rbp+660h+var_63], bl",
            "label": "loc_141289289"
          },
          {
            "addr": "14128928f",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141289294",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141289298",
            "instruction": "pop rbx"
          },
          {
            "addr": "141289299",
            "instruction": "pop rdi"
          },
          {
            "addr": "14128929a",
            "instruction": "pop rsi"
          },
          {
            "addr": "14128929b",
            "instruction": "pop r12"
          },
          {
            "addr": "14128929d",
            "instruction": "pop r13"
          },
          {
            "addr": "14128929f",
            "instruction": "pop r14"
          },
          {
            "addr": "1412892a1",
            "instruction": "pop r15"
          },
          {
            "addr": "1412892a3",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412892a4",
            "instruction": "retn"
          },
          {
            "addr": "1412892b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412892B0"
          },
          {
            "addr": "1412892b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412892b6",
            "instruction": "push r15"
          },
          {
            "addr": "1412892b8",
            "instruction": "push r14"
          },
          {
            "addr": "1412892ba",
            "instruction": "push r13"
          },
          {
            "addr": "1412892bc",
            "instruction": "push r12"
          },
          {
            "addr": "1412892be",
            "instruction": "push rsi"
          },
          {
            "addr": "1412892bf",
            "instruction": "push rdi"
          },
          {
            "addr": "1412892c0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412892c1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412892c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412892cc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412892d1",
            "instruction": "cmp [rbp+660h+var_63], 1"
          },
          {
            "addr": "1412892d8",
            "instruction": "jnz short loc_1412892F6",
            "refs": [
              {
                "addr": "0x1412892f6",
                "name": "loc_1412892F6"
              }
            ]
          },
          {
            "addr": "1412892da",
            "instruction": "mov rcx, qword ptr [rbp+660h+var_5F0+8]"
          },
          {
            "addr": "1412892de",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1412892e1",
            "instruction": "jz short loc_1412892F6",
            "refs": [
              {
                "addr": "0x1412892f6",
                "name": "loc_1412892F6"
              }
            ]
          },
          {
            "addr": "1412892e3",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1412892e7",
            "instruction": "jnz short loc_1412892F6",
            "refs": [
              {
                "addr": "0x1412892f6",
                "name": "loc_1412892F6"
              }
            ]
          },
          {
            "addr": "1412892e9",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1412892ec",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1412892f0",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1412892f6",
            "instruction": "movaps xmm6, [rsp+90h+var_50]",
            "label": "loc_1412892F6"
          },
          {
            "addr": "1412892fb",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412892ff",
            "instruction": "pop rbx"
          },
          {
            "addr": "141289300",
            "instruction": "pop rdi"
          },
          {
            "addr": "141289301",
            "instruction": "pop rsi"
          },
          {
            "addr": "141289302",
            "instruction": "pop r12"
          },
          {
            "addr": "141289304",
            "instruction": "pop r13"
          },
          {
            "addr": "141289306",
            "instruction": "pop r14"
          },
          {
            "addr": "141289308",
            "instruction": "pop r15"
          },
          {
            "addr": "14128930a",
            "instruction": "pop rbp"
          },
          {
            "addr": "14128930b",
            "instruction": "retn"
          },
          {
            "addr": "141289310",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141289310"
          },
          {
            "addr": "141289315",
            "instruction": "push rbp"
          },
          {
            "addr": "141289316",
            "instruction": "push r15"
          },
          {
            "addr": "141289318",
            "instruction": "push r14"
          },
          {
            "addr": "14128931a",
            "instruction": "push r13"
          },
          {
            "addr": "14128931c",
            "instruction": "push r12"
          },
          {
            "addr": "14128931e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128931f",
            "instruction": "push rdi"
          },
          {
            "addr": "141289320",
            "instruction": "push rbx"
          },
          {
            "addr": "141289321",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141289325",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128932c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141289331",
            "instruction": "lea rcx, [rbp+660h+var_C0]"
          },
          {
            "addr": "141289338",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "14128933d",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141289342",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141289346",
            "instruction": "pop rbx"
          },
          {
            "addr": "141289347",
            "instruction": "pop rdi"
          },
          {
            "addr": "141289348",
            "instruction": "pop rsi"
          },
          {
            "addr": "141289349",
            "instruction": "pop r12"
          },
          {
            "addr": "14128934b",
            "instruction": "pop r13"
          },
          {
            "addr": "14128934d",
            "instruction": "pop r14"
          },
          {
            "addr": "14128934f",
            "instruction": "pop r15"
          },
          {
            "addr": "141289351",
            "instruction": "pop rbp"
          },
          {
            "addr": "141289352",
            "instruction": "retn"
          },
          {
            "addr": "141289360",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141289360"
          },
          {
            "addr": "141289365",
            "instruction": "push rbp"
          },
          {
            "addr": "141289366",
            "instruction": "push r15"
          },
          {
            "addr": "141289368",
            "instruction": "push r14"
          },
          {
            "addr": "14128936a",
            "instruction": "push r13"
          },
          {
            "addr": "14128936c",
            "instruction": "push r12"
          },
          {
            "addr": "14128936e",
            "instruction": "push rsi"
          },
          {
            "addr": "14128936f",
            "instruction": "push rdi"
          },
          {
            "addr": "141289370",
            "instruction": "push rbx"
          },
          {
            "addr": "141289371",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "141289375",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14128937c",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "141289381",
            "instruction": "lea rcx, [rbp+660h+var_260]"
          },
          {
            "addr": "141289388",
            "instruction": "call sub_141289F30",
            "refs": [
              {
                "addr": "0x141289f30",
                "name": "sub_141289F30"
              }
            ]
          },
          {
            "addr": "14128938d",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "141289392",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "141289396",
            "instruction": "pop rbx"
          },
          {
            "addr": "141289397",
            "instruction": "pop rdi"
          },
          {
            "addr": "141289398",
            "instruction": "pop rsi"
          },
          {
            "addr": "141289399",
            "instruction": "pop r12"
          },
          {
            "addr": "14128939b",
            "instruction": "pop r13"
          },
          {
            "addr": "14128939d",
            "instruction": "pop r14"
          },
          {
            "addr": "14128939f",
            "instruction": "pop r15"
          },
          {
            "addr": "1412893a1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412893a2",
            "instruction": "retn"
          },
          {
            "addr": "1412893b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1412893B0"
          },
          {
            "addr": "1412893b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1412893b6",
            "instruction": "push r15"
          },
          {
            "addr": "1412893b8",
            "instruction": "push r14"
          },
          {
            "addr": "1412893ba",
            "instruction": "push r13"
          },
          {
            "addr": "1412893bc",
            "instruction": "push r12"
          },
          {
            "addr": "1412893be",
            "instruction": "push rsi"
          },
          {
            "addr": "1412893bf",
            "instruction": "push rdi"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 3500
      }
    },
    {
      "addr": "0x141285B90",
      "asm": {
        "name": "sub_141285B90",
        "start_ea": "0x141285b90",
        "segment": ".text",
        "lines": [
          {
            "addr": "1412893c0",
            "instruction": "push rbx"
          },
          {
            "addr": "1412893c1",
            "instruction": "sub rsp, 58h"
          },
          {
            "addr": "1412893c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1412893cc",
            "instruction": "movaps [rsp+90h+var_50], xmm6"
          },
          {
            "addr": "1412893d1",
            "instruction": "lea rcx, [rbp+660h+var_A0]"
          },
          {
            "addr": "1412893d8",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1412893dd",
            "instruction": "movaps xmm6, [rsp+90h+var_50]"
          },
          {
            "addr": "1412893e2",
            "instruction": "add rsp, 58h"
          },
          {
            "addr": "1412893e6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1412893e7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1412893e8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1412893e9",
            "instruction": "pop r12"
          },
          {
            "addr": "1412893eb",
            "instruction": "pop r13"
          },
          {
            "addr": "1412893ed",
            "instruction": "pop r14"
          },
          {
            "addr": "1412893ef",
            "instruction": "pop r15"
          },
          {
            "addr": "1412893f1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1412893f2",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "var_6C0",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B8",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6B0",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A8",
            "offset": "0x128",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_698",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_680",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_678",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_640",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5F0",
            "offset": "0x1e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5E0",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D8",
            "offset": "0x1f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5D0",
            "offset": "0x200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C8",
            "offset": "0x208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C0",
            "offset": "0x210",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5B8",
            "offset": "0x218",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_5A8",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5A0",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_598",
            "offset": "0x238",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_588",
            "offset": "0x248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_578",
            "offset": "0x258",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_570",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_568",
            "offset": "0x268",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_560",
            "offset": "0x270",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_558",
            "offset": "0x278",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_540",
            "offset": "0x290",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_538",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_530",
            "offset": "0x2a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_528",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x320",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x330",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x340",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_480",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x360",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_458",
            "offset": "0x378",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_448",
            "offset": "0x388",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x390",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_400",
            "offset": "0x3d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x3d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x3f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3D8",
            "offset": "0x3f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3C8",
            "offset": "0x408",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x428",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x438",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_380",
            "offset": "0x450",
            "size": "0x40",
            "type": "__int128[4]"
          },
          {
            "name": "var_340",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_338",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_320",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x4d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x500",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x520",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x550",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_270",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x570",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x580",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x590",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x5b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x600",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x698",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x6a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x700",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x740",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_73",
            "offset": "0x75d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_72",
            "offset": "0x75e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_71",
            "offset": "0x75f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x760",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6F",
            "offset": "0x761",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6E",
            "offset": "0x762",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6D",
            "offset": "0x763",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6C",
            "offset": "0x764",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6B",
            "offset": "0x765",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A",
            "offset": "0x766",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_69",
            "offset": "0x767",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x768",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_67",
            "offset": "0x769",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_66",
            "offset": "0x76a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_65",
            "offset": "0x76b",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_64",
            "offset": "0x76c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_63",
            "offset": "0x76d",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_62",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_61",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x770",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5F",
            "offset": "0x771",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5E",
            "offset": "0x772",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5D",
            "offset": "0x773",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5C",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5B",
            "offset": "0x775",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_5A",
            "offset": "0x776",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x777",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x780",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64 *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 17,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
