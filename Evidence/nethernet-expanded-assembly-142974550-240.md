# NetherNet assembly 0x142974550 offset 240

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x142974550",
  "asm": {
    "name": "sub_142974550",
    "start_ea": "0x142974550",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429749f2",
        "instruction": "lea r8, a0000_4; \"0.0.0.0\"",
        "refs": [
          {
            "addr": "0x150b42796",
            "name": "a0000_4",
            "string": "0.0.0.0"
          }
        ]
      },
      {
        "addr": "1429749f9",
        "instruction": "call sub_140A9CD10",
        "refs": [
          {
            "addr": "0x140a9cd10",
            "name": "sub_140A9CD10"
          }
        ]
      },
      {
        "addr": "1429749fe",
        "instruction": "nop"
      },
      {
        "addr": "1429749ff",
        "instruction": "cmp [rbp+3A0h+var_1F8], 10h"
      },
      {
        "addr": "142974a07",
        "instruction": "mov rax, r13"
      },
      {
        "addr": "142974a0a",
        "instruction": "jb short loc_142974A13",
        "refs": [
          {
            "addr": "0x142974a13",
            "name": "loc_142974A13"
          }
        ]
      },
      {
        "addr": "142974a0c",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142974a13",
        "instruction": "mov rcx, [rbp+3A0h+var_200]",
        "label": "loc_142974A13"
      },
      {
        "addr": "142974a1a",
        "instruction": "mov [rbp+3A0h+var_238], rax"
      },
      {
        "addr": "142974a21",
        "instruction": "mov [rbp+3A0h+var_230], rcx"
      },
      {
        "addr": "142974a28",
        "instruction": "lea rcx, [rbp+3A0h+var_238]",
        "label": "loc_142974A28"
      },
      {
        "addr": "142974a2f",
        "instruction": "lea rdx, [rbp+3A0h+var_100]"
      },
      {
        "addr": "142974a36",
        "instruction": "call sub_140073D00",
        "refs": [
          {
            "addr": "0x140073d00",
            "name": "sub_140073D00"
          }
        ]
      },
      {
        "addr": "142974a3b",
        "instruction": "nop"
      },
      {
        "addr": "142974a3c",
        "instruction": "test al, al"
      },
      {
        "addr": "142974a3e",
        "instruction": "jz loc_142974BB0",
        "refs": [
          {
            "addr": "0x142974bb0",
            "name": "loc_142974BB0"
          }
        ]
      },
      {
        "addr": "142974a44",
        "instruction": "lea rcx, [rbp+3A0h+var_100]"
      },
      {
        "addr": "142974a4b",
        "instruction": "call sub_140073220",
        "refs": [
          {
            "addr": "0x140073220",
            "name": "sub_140073220"
          }
        ]
      },
      {
        "addr": "142974a50",
        "instruction": "nop"
      },
      {
        "addr": "142974a51",
        "instruction": "mov esi, eax"
      },
      {
        "addr": "142974a53",
        "instruction": "mov rax, [rbp+3A0h+var_1F8]"
      },
      {
        "addr": "142974a5a",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142974a5e",
        "instruction": "jb short loc_142974A98",
        "refs": [
          {
            "addr": "0x142974a98",
            "name": "loc_142974A98"
          }
        ]
      },
      {
        "addr": "142974a60",
        "instruction": "mov rcx, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142974a67",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142974a6b",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142974a72",
        "instruction": "jb short loc_142974A93",
        "refs": [
          {
            "addr": "0x142974a93",
            "name": "loc_142974A93"
          }
        ]
      },
      {
        "addr": "142974a74",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142974a78",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142974a7c",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142974a7f",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142974a83",
        "instruction": "jnb loc_142975E2A",
        "refs": [
          {
            "addr": "0x142975e2a",
            "name": "loc_142975E2A"
          }
        ]
      },
      {
        "addr": "142974a89",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142974a8d",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142974a90",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142974a93",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142974A93",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142974a98",
        "instruction": "test sil, sil",
        "label": "loc_142974A98"
      },
      {
        "addr": "142974a9b",
        "instruction": "jnz loc_1429748D6",
        "refs": [
          {
            "addr": "0x1429748d6",
            "name": "loc_1429748D6"
          }
        ]
      },
      {
        "addr": "142974aa1",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142974aa8",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142974aab",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142974aaf",
        "instruction": "mov edx, 68h ; 'h'",
        "label": "loc_142974AAF"
      },
      {
        "addr": "142974ab4",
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
        "addr": "142974aba",
        "instruction": "nop"
      },
      {
        "addr": "142974abb",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "142974abe",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142974ac1",
        "instruction": "jz loc_142974C4B",
        "refs": [
          {
            "addr": "0x142974c4b",
            "name": "loc_142974C4B"
          }
        ]
      },
      {
        "addr": "142974ac7",
        "instruction": "mov rax, 100000001h",
        "label": "loc_142974AC7"
      },
      {
        "addr": "142974ad1",
        "instruction": "mov [rsi+8], rax"
      },
      {
        "addr": "142974ad5",
        "instruction": "lea rax, off_1503B3C60",
        "refs": [
          {
            "addr": "0x1503b3c60",
            "name": "off_1503B3C60"
          }
        ]
      },
      {
        "addr": "142974adc",
        "instruction": "mov [rsi], rax"
      },
      {
        "addr": "142974adf",
        "instruction": "mov r10, rsi"
      },
      {
        "addr": "142974ae2",
        "instruction": "mov esi, [rdi+58h]"
      },
      {
        "addr": "142974ae5",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], rbx"
      },
      {
        "addr": "142974aec",
        "instruction": "mov eax, dword ptr [rbp+3A0h+var_F8]"
      },
      {
        "addr": "142974af2",
        "instruction": "mov dword ptr [rbp+3A0h+var_210+8], eax"
      },
      {
        "addr": "142974af8",
        "instruction": "lea rax, [rbp+3A0h+var_F8]"
      },
      {
        "addr": "142974aff",
        "instruction": "movups xmm0, xmmword ptr [rax+4]"
      },
      {
        "addr": "142974b03",
        "instruction": "lea rax, [rbp+3A0h+var_210+0Ch]"
      },
      {
        "addr": "142974b0a",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "142974b0d",
        "instruction": "movzx eax, word ptr [rdi+2Ah]"
      },
      {
        "addr": "142974b11",
        "instruction": "mov ecx, [rdi+28h]"
      },
      {
        "addr": "142974b14",
        "instruction": "mov edx, dword ptr [rbp+3A0h+var_B0]"
      },
      {
        "addr": "142974b1a",
        "instruction": "lea r9, off_1503B3688",
        "refs": [
          {
            "addr": "0x1503b3688",
            "name": "off_1503B3688"
          }
        ]
      },
      {
        "addr": "142974b21",
        "instruction": "mov [r10+10h], r9"
      },
      {
        "addr": "142974b25",
        "instruction": "mov [r10+18h], rbx"
      },
      {
        "addr": "142974b29",
        "instruction": "mov [r10+20h], edx"
      },
      {
        "addr": "142974b2d",
        "instruction": "movups xmm0, xmmword ptr [r14+4]"
      },
      {
        "addr": "142974b32",
        "instruction": "movups xmmword ptr [r10+24h], xmm0"
      },
      {
        "addr": "142974b37",
        "instruction": "cmp cx, 1"
      },
      {
        "addr": "142974b3b",
        "instruction": "adc ecx, 0"
      },
      {
        "addr": "142974b3e",
        "instruction": "mov [r10+38h], cx"
      },
      {
        "addr": "142974b43",
        "instruction": "cmp cx, ax"
      },
      {
        "addr": "142974b46",
        "instruction": "cmovbe ecx, eax"
      },
      {
        "addr": "142974b49",
        "instruction": "mov [r10+3Ah], cx"
      },
      {
        "addr": "142974b4e",
        "instruction": "mov [rbp+3A0h+var_60], r10"
      },
      {
        "addr": "142974b55",
        "instruction": "lea rdx, [r10+40h]"
      },
      {
        "addr": "142974b59",
        "instruction": "mov rcx, r13",
        "label": "loc_142974B59"
      },
      {
        "addr": "142974b5c",
        "instruction": "call sub_140073810",
        "refs": [
          {
            "addr": "0x140073810",
            "name": "sub_140073810"
          }
        ]
      },
      {
        "addr": "142974b61",
        "instruction": "nop"
      },
      {
        "addr": "142974b62",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142974b69",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "142974b6c",
        "instruction": "add rax, 10h"
      },
      {
        "addr": "142974b70",
        "instruction": "mov [rcx+60h], esi"
      },
      {
        "addr": "142974b73",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], rax"
      },
      {
        "addr": "142974b7a",
        "instruction": "mov qword ptr [rbp+3A0h+var_210+8], rcx"
      },
      {
        "addr": "142974b81",
        "instruction": "mov rdx, [rbp+3A0h+var_248]"
      },
      {
        "addr": "142974b88",
        "instruction": "cmp rdx, [rbp+3A0h+var_240]"
      },
      {
        "addr": "142974b8f",
        "instruction": "jz short loc_142974BF3",
        "refs": [
          {
            "addr": "0x142974bf3",
            "name": "loc_142974BF3"
          }
        ]
      },
      {
        "addr": "142974b91",
        "instruction": "mov [rdx], rax"
      },
      {
        "addr": "142974b94",
        "instruction": "mov [rdx+8], rcx"
      },
      {
        "addr": "142974b98",
        "instruction": "add [rbp+3A0h+var_248], 10h"
      },
      {
        "addr": "142974ba0",
        "instruction": "jmp loc_1429748D6",
        "refs": [
          {
            "addr": "0x1429748d6",
            "name": "loc_1429748D6"
          }
        ]
      },
      {
        "addr": "142974bb0",
        "instruction": "mov rax, [rbp+3A0h+var_1F8]",
        "label": "loc_142974BB0"
      },
      {
        "addr": "142974bb7",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142974bbb",
        "instruction": "jb loc_1429748D6",
        "refs": [
          {
            "addr": "0x1429748d6",
            "name": "loc_1429748D6"
          }
        ]
      },
      {
        "addr": "142974bc1",
        "instruction": "mov rcx, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142974bc8",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142974bcc",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142974bd3",
        "instruction": "jb loc_1429748D1",
        "refs": [
          {
            "addr": "0x1429748d1",
            "name": "loc_1429748D1"
          }
        ]
      },
      {
        "addr": "142974bd9",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142974bdd",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142974be1",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142974be4",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142974be8",
        "instruction": "jb loc_1429748C7",
        "refs": [
          {
            "addr": "0x1429748c7",
            "name": "loc_1429748C7"
          }
        ]
      },
      {
        "addr": "142974bee",
        "instruction": "jmp loc_142975E2A",
        "refs": [
          {
            "addr": "0x142975e2a",
            "name": "loc_142975E2A"
          }
        ]
      },
      {
        "addr": "142974bf3",
        "instruction": "lea rcx, [rbp+3A0h+var_250]",
        "label": "loc_142974BF3"
      },
      {
        "addr": "142974bfa",
        "instruction": "mov r8, r13"
      },
      {
        "addr": "142974bfd",
        "instruction": "call sub_1416E6F00",
        "refs": [
          {
            "addr": "0x1416e6f00",
            "name": "sub_1416E6F00"
          }
        ]
      },
      {
        "addr": "142974c02",
        "instruction": "nop"
      },
      {
        "addr": "142974c03",
        "instruction": "mov rsi, qword ptr [rbp+3A0h+var_210+8]",
        "label": "loc_142974C03"
      },
      {
        "addr": "142974c0a",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142974c0d",
        "instruction": "jz loc_1429748D6",
        "refs": [
          {
            "addr": "0x1429748d6",
            "name": "loc_1429748D6"
          }
        ]
      },
      {
        "addr": "142974c13",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142974c17",
        "instruction": "jnz loc_1429748D6",
        "refs": [
          {
            "addr": "0x1429748d6",
            "name": "loc_1429748D6"
          }
        ]
      },
      {
        "addr": "142974c1d",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142974c20",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142974c23",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142974c26",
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
        "addr": "142974c2c",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142974c30",
        "instruction": "jnz loc_1429748D6",
        "refs": [
          {
            "addr": "0x1429748d6",
            "name": "loc_1429748D6"
          }
        ]
      },
      {
        "addr": "142974c36",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142974c39",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142974c3d",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142974c40",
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
        "addr": "142974c46",
        "instruction": "jmp loc_1429748D6",
        "refs": [
          {
            "addr": "0x1429748d6",
            "name": "loc_1429748D6"
          }
        ]
      },
      {
        "addr": "142974c4b",
        "instruction": "mov ecx, 68h ; 'h'",
        "label": "loc_142974C4B"
      },
      {
        "addr": "142974c50",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142974c55",
        "instruction": "nop"
      },
      {
        "addr": "142974c56",
        "instruction": "jmp loc_142974AC7",
        "refs": [
          {
            "addr": "0x142974ac7",
            "name": "loc_142974AC7"
          }
        ]
      },
      {
        "addr": "142974c5b",
        "instruction": "mov rbx, [rbp+3A0h+var_68]",
        "label": "loc_142974C5B"
      },
      {
        "addr": "142974c62",
        "instruction": "cmp byte ptr [rbx+0C30h], 1"
      },
      {
        "addr": "142974c69",
        "instruction": "jnz loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "142974c6f",
        "instruction": "cmp word ptr [rbx+0C6Ch], 0"
      },
      {
        "addr": "142974c77",
        "instruction": "jz loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "142974c7d",
        "instruction": "lea rdi, [rbx+0C10h]"
      },
      {
        "addr": "142974c84",
        "instruction": "lea rsi, off_1502747D8",
        "refs": [
          {
            "addr": "0x1502747d8",
            "name": "off_1502747D8"
          }
        ]
      },
      {
        "addr": "142974c8b",
        "instruction": "mov [rbp+3A0h+var_B8], rsi"
      },
      {
        "addr": "142974c92",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "142974c95",
        "instruction": "movups [rbp+3A0h+var_B0], xmm0"
      },
      {
        "addr": "142974c9c",
        "instruction": "mov dword ptr [rbp+3A0h+var_A0], 0"
      },
      {
        "addr": "142974ca6",
        "instruction": "mov rax, [rbx+0C20h]"
      },
      {
        "addr": "142974cad",
        "instruction": "cmp qword ptr [rbx+0C28h], 10h"
      },
      {
        "addr": "142974cb5",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142974cb8",
        "instruction": "jb short loc_142974CC1",
        "refs": [
          {
            "addr": "0x142974cc1",
            "name": "loc_142974CC1"
          }
        ]
      },
      {
        "addr": "142974cba",
        "instruction": "mov rcx, [rbx+0C10h]"
      },
      {
        "addr": "142974cc1",
        "instruction": "mov [rbp+3A0h+var_228], rcx",
        "label": "loc_142974CC1"
      },
      {
        "addr": "142974cc8",
        "instruction": "mov [rbp+3A0h+var_220], rax"
      },
      {
        "addr": "142974ccf",
        "instruction": "lea rcx, [rbp+3A0h+var_228]"
      },
      {
        "addr": "142974cd6",
        "instruction": "lea rdx, [rbp+3A0h+var_B8]"
      },
      {
        "addr": "142974cdd",
        "instruction": "call sub_140073D00",
        "refs": [
          {
            "addr": "0x140073d00",
            "name": "sub_140073D00"
          }
        ]
      },
      {
        "addr": "142974ce2",
        "instruction": "nop"
      },
      {
        "addr": "142974ce3",
        "instruction": "test al, al"
      },
      {
        "addr": "142974ce5",
        "instruction": "jz short loc_142974CFC",
        "refs": [
          {
            "addr": "0x142974cfc",
            "name": "loc_142974CFC"
          }
        ]
      },
      {
        "addr": "142974ce7",
        "instruction": "lea rcx, [rbp+3A0h+var_B8]"
      },
      {
        "addr": "142974cee",
        "instruction": "call sub_140073220",
        "refs": [
          {
            "addr": "0x140073220",
            "name": "sub_140073220"
          }
        ]
      },
      {
        "addr": "142974cf3",
        "instruction": "nop"
      },
      {
        "addr": "142974cf4",
        "instruction": "test al, al",
        "label": "loc_142974CF4"
      },
      {
        "addr": "142974cf6",
        "instruction": "jz loc_1429754E6",
        "refs": [
          {
            "addr": "0x1429754e6",
            "name": "loc_1429754E6"
          }
        ]
      },
      {
        "addr": "142974cfc",
        "instruction": "mov rbx, [rbp+3A0h+var_68]",
        "label": "loc_142974CFC"
      },
      {
        "addr": "142974d03",
        "instruction": "mov rax, [rbx+0C20h]"
      },
      {
        "addr": "142974d0a",
        "instruction": "cmp qword ptr [rbx+0C28h], 10h"
      },
      {
        "addr": "142974d12",
        "instruction": "jb short loc_142974D1B",
        "refs": [
          {
            "addr": "0x142974d1b",
            "name": "loc_142974D1B"
          }
        ]
      },
      {
        "addr": "142974d14",
        "instruction": "mov rdi, [rbx+0C10h]"
      },
      {
        "addr": "142974d1b",
        "instruction": "mov qword ptr [rbp+3A0h+var_E0], rdi",
        "label": "loc_142974D1B"
      },
      {
        "addr": "142974d22",
        "instruction": "mov qword ptr [rbp+3A0h+var_E0+8], rax"
      },
      {
        "addr": "142974d29",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], 0Dh"
      },
      {
        "addr": "142974d34",
        "instruction": "lea rax, [rbp+3A0h+var_E0]"
      },
      {
        "addr": "142974d3b",
        "instruction": "mov qword ptr [rbp+3A0h+var_210+8], rax"
      },
      {
        "addr": "142974d42",
        "instruction": "lea rax, aInvalidDefault; \"Invalid default public UDP address '{}'\"...",
        "refs": [
          {
            "addr": "0x150b8100b",
            "name": "aInvalidDefault",
            "string": "Invalid default public UDP address '{}'."
          }
        ]
      },
      {
        "addr": "142974d49",
        "instruction": "mov [rbp+3A0h+var_100], rax"
      },
      {
        "addr": "142974d50",
        "instruction": "mov qword ptr [rbp+3A0h+var_F8], 28h ; '('"
      },
      {
        "addr": "142974d5b",
        "instruction": "lea rax, aNethernetSimpl; \"NetherNet::SimpleNetworkInterfaceImpl::\"...",
        "refs": [
          {
            "addr": "0x150877e9c",
            "name": "aNethernetSimpl",
            "string": "NetherNet::SimpleNetworkInterfaceImpl::InitializeConfiguration"
          }
        ]
      },
      {
        "addr": "142974d62",
        "instruction": "mov qword ptr [rbp+3A0h+var_130], rax"
      },
      {
        "addr": "142974d69",
        "instruction": "mov qword ptr [rbp+3A0h+var_130+8], 3Eh ; '>'"
      },
      {
        "addr": "142974d74",
        "instruction": "lea rax, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142974d7b",
        "instruction": "mov [rsp+420h+var_3E0], rax"
      },
      {
        "addr": "142974d80",
        "instruction": "lea rax, [rbp+3A0h+var_100]"
      },
      {
        "addr": "142974d87",
        "instruction": "mov [rsp+420h+var_3E8], rax"
      },
      {
        "addr": "142974d8c",
        "instruction": "lea rax, [rbp+3A0h+var_130]"
      },
      {
        "addr": "142974d93",
        "instruction": "mov [rsp+420h+var_3F8], rax"
      },
      {
        "addr": "142974d98",
        "instruction": "mov [rsp+420h+var_3F0], 1EFh"
      },
      {
        "addr": "142974da0",
        "instruction": "mov dword ptr [rsp+420h+Reserved], 8"
      },
      {
        "addr": "142974da8",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "142974daa",
        "instruction": "mov edx, 1"
      },
      {
        "addr": "142974daf",
        "instruction": "xor r8d, r8d"
      },
      {
        "addr": "142974db2",
        "instruction": "mov r9d, 0Ch"
      },
      {
        "addr": "142974db8",
        "instruction": "call sub_140D044C0",
        "refs": [
          {
            "addr": "0x140d044c0",
            "name": "sub_140D044C0"
          }
        ]
      },
      {
        "addr": "142974dbd",
        "instruction": "mov rsi, [rbp+3A0h+var_3D8]",
        "label": "loc_142974DBD"
      },
      {
        "addr": "142974dc1",
        "instruction": "mov rdi, [rbp+3A0h+var_3D0]"
      },
      {
        "addr": "142974dc5",
        "instruction": "cmp rsi, rdi"
      },
      {
        "addr": "142974dc8",
        "instruction": "jz short loc_142974DEC",
        "refs": [
          {
            "addr": "0x142974dec",
            "name": "loc_142974DEC"
          }
        ]
      },
      {
        "addr": "142974dca",
        "instruction": "nop word ptr [rax+rax+00h]"
      },
      {
        "addr": "142974dd0",
        "instruction": "mov rcx, rsi",
        "label": "loc_142974DD0"
      },
      {
        "addr": "142974dd3",
        "instruction": "call sub_140078AD0",
        "refs": [
          {
            "addr": "0x140078ad0",
            "name": "sub_140078AD0"
          }
        ]
      },
      {
        "addr": "142974dd8",
        "instruction": "add rsi, 0D0h"
      },
      {
        "addr": "142974ddf",
        "instruction": "cmp rsi, rdi"
      },
      {
        "addr": "142974de2",
        "instruction": "jnz short loc_142974DD0",
        "refs": [
          {
            "addr": "0x142974dd0",
            "name": "loc_142974DD0"
          }
        ]
      },
      {
        "addr": "142974de4",
        "instruction": "mov rax, [rbp+3A0h+var_3D8]"
      },
      {
        "addr": "142974de8",
        "instruction": "mov [rbp+3A0h+var_3D0], rax"
      },
      {
        "addr": "142974dec",
        "instruction": "cmp dword ptr [rbx+600h], 0",
        "label": "loc_142974DEC"
      },
      {
        "addr": "142974df3",
        "instruction": "jle loc_1429752B4",
        "refs": [
          {
            "addr": "0x1429752b4",
            "name": "loc_1429752B4"
          }
        ]
      },
      {
        "addr": "142974df9",
        "instruction": "xor r12d, r12d"
      },
      {
        "addr": "142974dfc",
        "instruction": "lea r13, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142974e03",
        "instruction": "jmp short loc_142974E5A",
        "refs": [
          {
            "addr": "0x142974e5a",
            "name": "loc_142974E5A"
          }
        ]
      },
      {
        "addr": "142974e05",
        "instruction": "add rdx, 27h ; '''",
        "label": "loc_142974E05"
      },
      {
        "addr": "142974e09",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "142974e0c",
        "instruction": "mov rcx, rsi",
        "label": "loc_142974E0C"
      },
      {
        "addr": "142974e0f",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142974e14",
        "instruction": "mov rcx, [rbp+3A0h+var_70]",
        "label": "loc_142974E14"
      },
      {
        "addr": "142974e1b",
        "instruction": "mov [rbp+3A0h+var_3D8], rcx"
      },
      {
        "addr": "142974e1f",
        "instruction": "imul rax, [rbp+3A0h+var_108], 0D0h"
      },
      {
        "addr": "142974e2a",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "142974e2d",
        "instruction": "mov [rbp+3A0h+var_3D0], rax"
      },
      {
        "addr": "142974e31",
        "instruction": "mov rax, [rbp+3A0h+var_90]"
      },
      {
        "addr": "142974e38",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "142974e3b",
        "instruction": "mov [rbp+3A0h+var_3C8], rax"
      },
      {
        "addr": "142974e3f",
        "instruction": "mov rcx, r13",
        "label": "loc_142974E3F"
      },
      {
        "addr": "142974e42",
        "instruction": "call sub_140078AD0",
        "refs": [
          {
            "addr": "0x140078ad0",
            "name": "sub_140078AD0"
          }
        ]
      },
      {
        "addr": "142974e47",
        "instruction": "inc r12"
      },
      {
        "addr": "142974e4a",
        "instruction": "movsxd rax, dword ptr [r14+600h]"
      },
      {
        "addr": "142974e51",
        "instruction": "cmp r12, rax"
      },
      {
        "addr": "142974e54",
        "instruction": "jge loc_1429752B4",
        "refs": [
          {
            "addr": "0x1429752b4",
            "name": "loc_1429752B4"
          }
        ]
      },
      {
        "addr": "142974e5a",
        "instruction": "mov rcx, r13",
        "label": "loc_142974E5A"
      },
      {
        "addr": "142974e5d",
        "instruction": "call sub_1400784D0",
        "refs": [
          {
            "addr": "0x1400784d0",
            "name": "sub_1400784D0"
          }
        ]
      },
      {
        "addr": "142974e62",
        "instruction": "nop"
      },
      {
        "addr": "142974e63",
        "instruction": "lea r15, [r12+r12*2]"
      },
      {
        "addr": "142974e67",
        "instruction": "shl r15, 5"
      },
      {
        "addr": "142974e6b",
        "instruction": "add r15, [rbp+3A0h+var_68]"
      },
      {
        "addr": "142974e72",
        "instruction": "cmp r13, r15"
      },
      {
        "addr": "142974e75",
        "instruction": "jz short loc_142974ED9",
        "refs": [
          {
            "addr": "0x142974ed9",
            "name": "loc_142974ED9"
          }
        ]
      },
      {
        "addr": "142974e77",
        "instruction": "cmp qword ptr [r15+18h], 10h"
      },
      {
        "addr": "142974e7c",
        "instruction": "mov r9, r15"
      },
      {
        "addr": "142974e7f",
        "instruction": "jb short loc_142974E84",
        "refs": [
          {
            "addr": "0x142974e84",
            "name": "loc_142974E84"
          }
        ]
      },
      {
        "addr": "142974e81",
        "instruction": "mov r9, [r15]"
      },
      {
        "addr": "142974e84",
        "instruction": "mov rsi, [r15+10h]",
        "label": "loc_142974E84"
      },
      {
        "addr": "142974e88",
        "instruction": "mov rax, [rbp+3A0h+var_1F8]"
      },
      {
        "addr": "142974e8f",
        "instruction": "cmp rsi, rax"
      },
      {
        "addr": "142974e92",
        "instruction": "jbe short loc_142974EB0",
        "refs": [
          {
            "addr": "0x142974eb0",
            "name": "loc_142974EB0"
          }
        ]
      },
      {
        "addr": "142974e94",
        "instruction": "mov rcx, r13",
        "label": "loc_142974E94"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x78",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_3F8",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3F0",
        "offset": "0x88",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_3E8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3E0",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D0",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3C8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xc0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_380",
        "offset": "0xf8",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_270",
        "offset": "0x208",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_26C",
        "offset": "0x20c",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_266",
        "offset": "0x212",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_250",
        "offset": "0x228",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_248",
        "offset": "0x230",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_240",
        "offset": "0x238",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_238",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_230",
        "offset": "0x248",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_228",
        "offset": "0x250",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_220",
        "offset": "0x258",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x268",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0x278",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x280",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1D8",
        "offset": "0x2a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1B8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x2d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x2d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x338",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_130",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x370",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x390",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x398",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x3a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x3c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x3d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x3f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x400",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x408",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x410",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x420",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x428",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x478",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x480",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x490",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD *"
      },
      {
        "name": "arg1",
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1944,
  "cursor": {
    "next": 480
  }
}
```
