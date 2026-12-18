# NetherNet assembly 0x142970920 offset 0

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x142970920",
  "asm": {
    "name": "sub_142970920",
    "start_ea": "0x142970920",
    "segment": ".text",
    "lines": [
      {
        "addr": "142970920",
        "instruction": "push rbp",
        "label": "sub_142970920"
      },
      {
        "addr": "142970921",
        "instruction": "push r15"
      },
      {
        "addr": "142970923",
        "instruction": "push r14"
      },
      {
        "addr": "142970925",
        "instruction": "push r13"
      },
      {
        "addr": "142970927",
        "instruction": "push r12"
      },
      {
        "addr": "142970929",
        "instruction": "push rsi"
      },
      {
        "addr": "14297092a",
        "instruction": "push rdi"
      },
      {
        "addr": "14297092b",
        "instruction": "push rbx"
      },
      {
        "addr": "14297092c",
        "instruction": "sub rsp, 3B8h"
      },
      {
        "addr": "142970933",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14297093b",
        "instruction": "mov [rbp+370h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142970946",
        "instruction": "mov [rbp+370h+var_98], r9"
      },
      {
        "addr": "14297094d",
        "instruction": "mov r15, r8"
      },
      {
        "addr": "142970950",
        "instruction": "mov r14, rdx"
      },
      {
        "addr": "142970953",
        "instruction": "mov rdi, rcx"
      },
      {
        "addr": "142970956",
        "instruction": "lea rsi, [rcx-108h]"
      },
      {
        "addr": "14297095d",
        "instruction": "mov rcx, rsi",
        "label": "loc_14297095D"
      },
      {
        "addr": "142970960",
        "instruction": "call sub_1400765A0",
        "refs": [
          {
            "addr": "0x1400765a0",
            "name": "sub_1400765A0"
          }
        ]
      },
      {
        "addr": "142970965",
        "instruction": "nop"
      },
      {
        "addr": "142970966",
        "instruction": "lea rbx, [rdi-138h]"
      },
      {
        "addr": "14297096d",
        "instruction": "test al, al"
      },
      {
        "addr": "14297096f",
        "instruction": "jz loc_142970CC3",
        "refs": [
          {
            "addr": "0x142970cc3",
            "name": "loc_142970CC3"
          }
        ]
      },
      {
        "addr": "142970975",
        "instruction": "mov rax, [rbp+370h+var_98]"
      },
      {
        "addr": "14297097c",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "14297097f",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142970983",
        "instruction": "movaps [rbp+370h+var_310], xmm1"
      },
      {
        "addr": "142970987",
        "instruction": "movaps [rbp+370h+var_320], xmm0"
      },
      {
        "addr": "14297098b",
        "instruction": "mov qword ptr [rax+10h], 0"
      },
      {
        "addr": "142970993",
        "instruction": "mov qword ptr [rax+18h], 0Fh"
      },
      {
        "addr": "14297099b",
        "instruction": "mov byte ptr [rax], 0"
      },
      {
        "addr": "14297099e",
        "instruction": "mov rax, [r15+10h]"
      },
      {
        "addr": "1429709a2",
        "instruction": "mov [rbp+370h+var_2A0], rax"
      },
      {
        "addr": "1429709a9",
        "instruction": "movups xmm0, xmmword ptr [r15]"
      },
      {
        "addr": "1429709ad",
        "instruction": "movaps [rbp+370h+var_2B0], xmm0"
      },
      {
        "addr": "1429709b4",
        "instruction": "movups xmm0, xmmword ptr [r14]"
      },
      {
        "addr": "1429709b8",
        "instruction": "movaps [rbp+370h+var_2D0], xmm0"
      },
      {
        "addr": "1429709bf",
        "instruction": "mov rax, [r14+10h]"
      },
      {
        "addr": "1429709c3",
        "instruction": "mov [rbp+370h+var_2C0], rax"
      },
      {
        "addr": "1429709ca",
        "instruction": "mov dword ptr [rbp+370h+var_180], 0"
      },
      {
        "addr": "1429709d4",
        "instruction": "lea rax, off_150272280",
        "refs": [
          {
            "addr": "0x150272280",
            "name": "off_150272280"
          }
        ]
      },
      {
        "addr": "1429709db",
        "instruction": "mov qword ptr [rbp+370h+var_180+8], rax"
      },
      {
        "addr": "1429709e2",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429709e5",
        "instruction": "movups [rbp+370h+var_158], xmm0"
      },
      {
        "addr": "1429709ec",
        "instruction": "mov [rbp+370h+var_148], 0"
      },
      {
        "addr": "1429709f7",
        "instruction": "mov [rbp+370h+var_140], 0Fh"
      },
      {
        "addr": "142970a02",
        "instruction": "movups xmm0, xmmword ptr [r15]"
      },
      {
        "addr": "142970a06",
        "instruction": "movups [rbp+370h+var_170], xmm0"
      },
      {
        "addr": "142970a0d",
        "instruction": "mov rax, [r15+10h]"
      },
      {
        "addr": "142970a11",
        "instruction": "mov [rbp+370h+var_160], rax"
      },
      {
        "addr": "142970a18",
        "instruction": "movaps xmm0, [rbp+370h+var_320]"
      },
      {
        "addr": "142970a1c",
        "instruction": "movaps xmm1, [rbp+370h+var_310]"
      },
      {
        "addr": "142970a20",
        "instruction": "movups [rbp+370h+Src], xmm0"
      },
      {
        "addr": "142970a27",
        "instruction": "movups [rbp+370h+var_128], xmm1"
      },
      {
        "addr": "142970a2e",
        "instruction": "mov qword ptr [rbp+370h+var_310], 0"
      },
      {
        "addr": "142970a36",
        "instruction": "mov qword ptr [rbp+370h+var_310+8], 0Fh"
      },
      {
        "addr": "142970a3e",
        "instruction": "mov byte ptr [rbp+370h+var_320], 0"
      },
      {
        "addr": "142970a42",
        "instruction": "mov [rbp+370h+var_368], rbx"
      },
      {
        "addr": "142970a46",
        "instruction": "movups xmm0, xmmword ptr [r14]"
      },
      {
        "addr": "142970a4a",
        "instruction": "movups [rbp+370h+var_360], xmm0"
      },
      {
        "addr": "142970a4e",
        "instruction": "mov rax, [r14+10h]"
      },
      {
        "addr": "142970a52",
        "instruction": "mov [rbp+370h+var_350], rax"
      },
      {
        "addr": "142970a56",
        "instruction": "lea rax, [rbp+370h+var_180]"
      },
      {
        "addr": "142970a5d",
        "instruction": "mov [rbp+370h+var_348], rax"
      },
      {
        "addr": "142970a61",
        "instruction": "lea rcx, [rbp+370h+var_3B8]",
        "label": "loc_142970A61"
      },
      {
        "addr": "142970a65",
        "instruction": "call sub_14006F130",
        "refs": [
          {
            "addr": "0x14006f130",
            "name": "sub_14006F130"
          }
        ]
      },
      {
        "addr": "142970a6a",
        "instruction": "nop"
      },
      {
        "addr": "142970a6b",
        "instruction": "lea rcx, [rdi+18h]"
      },
      {
        "addr": "142970a6f",
        "instruction": "lea rdx, [rbp+370h+var_2B0]",
        "label": "loc_142970A6F"
      },
      {
        "addr": "142970a76",
        "instruction": "lea r8, [rbp+370h+var_3B8]"
      },
      {
        "addr": "142970a7a",
        "instruction": "call sub_14296C750",
        "refs": [
          {
            "addr": "0x14296c750",
            "name": "sub_14296C750"
          }
        ]
      },
      {
        "addr": "142970a7f",
        "instruction": "nop"
      },
      {
        "addr": "142970a80",
        "instruction": "test al, al"
      },
      {
        "addr": "142970a82",
        "instruction": "jz loc_142970DFB",
        "refs": [
          {
            "addr": "0x142970dfb",
            "name": "loc_142970DFB"
          }
        ]
      },
      {
        "addr": "142970a88",
        "instruction": "lea r12, [rbp+370h+var_3B8]"
      },
      {
        "addr": "142970a8c",
        "instruction": "lea rdx, [rbp+370h+var_260]; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142970a93",
        "instruction": "mov rcx, r12; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142970a96",
        "instruction": "mov [rbp+370h+var_2E0], rdx"
      },
      {
        "addr": "142970a9d",
        "instruction": "call sub_14006FCF0",
        "refs": [
          {
            "addr": "0x14006fcf0",
            "name": "sub_14006FCF0"
          }
        ]
      },
      {
        "addr": "142970aa2",
        "instruction": "nop"
      },
      {
        "addr": "142970aa3",
        "instruction": "mov rax, [rbp+370h+var_140]"
      },
      {
        "addr": "142970aaa",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142970aae",
        "instruction": "jb short loc_142970AE8",
        "refs": [
          {
            "addr": "0x142970ae8",
            "name": "loc_142970AE8"
          }
        ]
      },
      {
        "addr": "142970ab0",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_158]"
      },
      {
        "addr": "142970ab7",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142970abb",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142970ac2",
        "instruction": "jb short loc_142970AE3",
        "refs": [
          {
            "addr": "0x142970ae3",
            "name": "loc_142970AE3"
          }
        ]
      },
      {
        "addr": "142970ac4",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142970ac8",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142970acc",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142970acf",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142970ad3",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142970ad9",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142970add",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142970ae0",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142970ae3",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142970AE3",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142970ae8",
        "instruction": "lea rax, [rbp+370h+var_158]",
        "label": "loc_142970AE8"
      },
      {
        "addr": "142970aef",
        "instruction": "movups xmm0, [rbp+370h+var_260]"
      },
      {
        "addr": "142970af6",
        "instruction": "movups xmm1, [rbp+370h+var_250]"
      },
      {
        "addr": "142970afd",
        "instruction": "movups xmmword ptr [rax+10h], xmm1"
      },
      {
        "addr": "142970b01",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "142970b04",
        "instruction": "lea rcx, [rbp+370h+var_2B0]"
      },
      {
        "addr": "142970b0b",
        "instruction": "lea r14, [rbp+370h+var_110]"
      },
      {
        "addr": "142970b12",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "142970b15",
        "instruction": "call sub_14296A6A0",
        "refs": [
          {
            "addr": "0x14296a6a0",
            "name": "sub_14296A6A0"
          }
        ]
      },
      {
        "addr": "142970b1a",
        "instruction": "nop"
      },
      {
        "addr": "142970b1b",
        "instruction": "lea rcx, [rbp+370h+var_2D0]",
        "label": "loc_142970B1B"
      },
      {
        "addr": "142970b22",
        "instruction": "lea r15, [rbp+370h+var_70]"
      },
      {
        "addr": "142970b29",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "142970b2c",
        "instruction": "call sub_14296A6A0",
        "refs": [
          {
            "addr": "0x14296a6a0",
            "name": "sub_14296A6A0"
          }
        ]
      },
      {
        "addr": "142970b31",
        "instruction": "nop"
      },
      {
        "addr": "142970b32",
        "instruction": "mov rax, qword ptr [rbp+370h+var_60]"
      },
      {
        "addr": "142970b39",
        "instruction": "cmp qword ptr [rbp+370h+var_60+8], 10h"
      },
      {
        "addr": "142970b41",
        "instruction": "jb short loc_142970B4A",
        "refs": [
          {
            "addr": "0x142970b4a",
            "name": "loc_142970B4A"
          }
        ]
      },
      {
        "addr": "142970b43",
        "instruction": "mov r15, qword ptr [rbp+370h+var_70]"
      },
      {
        "addr": "142970b4a",
        "instruction": "mov qword ptr [rbp+370h+var_260], r15",
        "label": "loc_142970B4A"
      },
      {
        "addr": "142970b51",
        "instruction": "mov qword ptr [rbp+370h+var_260+8], rax"
      },
      {
        "addr": "142970b58",
        "instruction": "mov rax, qword ptr [rbp+370h+var_100]"
      },
      {
        "addr": "142970b5f",
        "instruction": "cmp qword ptr [rbp+370h+var_100+8], 10h"
      },
      {
        "addr": "142970b67",
        "instruction": "jb short loc_142970B70",
        "refs": [
          {
            "addr": "0x142970b70",
            "name": "loc_142970B70"
          }
        ]
      },
      {
        "addr": "142970b69",
        "instruction": "mov r14, [rbp+370h+var_110]"
      },
      {
        "addr": "142970b70",
        "instruction": "mov qword ptr [rbp+370h+var_250], r14",
        "label": "loc_142970B70"
      },
      {
        "addr": "142970b77",
        "instruction": "mov qword ptr [rbp+370h+var_250+8], rax"
      },
      {
        "addr": "142970b7e",
        "instruction": "mov rax, [rbp+370h+var_148]"
      },
      {
        "addr": "142970b85",
        "instruction": "cmp [rbp+370h+var_140], 10h"
      },
      {
        "addr": "142970b8d",
        "instruction": "lea rcx, [rbp+370h+var_158]"
      },
      {
        "addr": "142970b94",
        "instruction": "jb short loc_142970B9D",
        "refs": [
          {
            "addr": "0x142970b9d",
            "name": "loc_142970B9D"
          }
        ]
      },
      {
        "addr": "142970b96",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_158]"
      },
      {
        "addr": "142970b9d",
        "instruction": "mov qword ptr [rbp+370h+var_240], rcx",
        "label": "loc_142970B9D"
      },
      {
        "addr": "142970ba4",
        "instruction": "mov qword ptr [rbp+370h+var_240+8], rax"
      },
      {
        "addr": "142970bab",
        "instruction": "mov qword ptr [rbp+370h+var_290], 0DDDh"
      },
      {
        "addr": "142970bb6",
        "instruction": "lea rax, [rbp+370h+var_260]"
      },
      {
        "addr": "142970bbd",
        "instruction": "mov qword ptr [rbp+370h+var_290+8], rax"
      },
      {
        "addr": "142970bc4",
        "instruction": "lea rax, aSendingSignalT; \"[{}] sending signal to [{}]({}) over LA\"...",
        "refs": [
          {
            "addr": "0x150b1b73c",
            "name": "aSendingSignalT",
            "string": "[{}] sending signal to [{}]({}) over LAN"
          }
        ]
      },
      {
        "addr": "142970bcb",
        "instruction": "mov [rbp+370h+var_2F8], rax"
      },
      {
        "addr": "142970bcf",
        "instruction": "mov [rbp+370h+var_2F0], 28h ; '('"
      },
      {
        "addr": "142970bda",
        "instruction": "mov rax, [rbx]"
      },
      {
        "addr": "142970bdd",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "142970be1",
        "instruction": "lea r8, [rbp+370h+var_2F8]",
        "label": "loc_142970BE1"
      },
      {
        "addr": "142970be5",
        "instruction": "lea r9, [rbp+370h+var_290]"
      },
      {
        "addr": "142970bec",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142970bef",
        "instruction": "mov edx, 4"
      },
      {
        "addr": "142970bf4",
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
        "addr": "142970bfa",
        "instruction": "nop"
      },
      {
        "addr": "142970bfb",
        "instruction": "mov rax, qword ptr [rbp+370h+var_60+8]"
      },
      {
        "addr": "142970c02",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142970c06",
        "instruction": "jb short loc_142970C40",
        "refs": [
          {
            "addr": "0x142970c40",
            "name": "loc_142970C40"
          }
        ]
      },
      {
        "addr": "142970c08",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_70]"
      },
      {
        "addr": "142970c0f",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142970c13",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142970c1a",
        "instruction": "jb short loc_142970C3B",
        "refs": [
          {
            "addr": "0x142970c3b",
            "name": "loc_142970C3B"
          }
        ]
      },
      {
        "addr": "142970c1c",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142970c20",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142970c24",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142970c27",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142970c2b",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142970c31",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142970c35",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142970c38",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142970c3b",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142970C3B",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142970c40",
        "instruction": "mov rax, qword ptr [rbp+370h+var_100+8]",
        "label": "loc_142970C40"
      },
      {
        "addr": "142970c47",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142970c4b",
        "instruction": "jb short loc_142970C85",
        "refs": [
          {
            "addr": "0x142970c85",
            "name": "loc_142970C85"
          }
        ]
      },
      {
        "addr": "142970c4d",
        "instruction": "mov rcx, [rbp+370h+var_110]"
      },
      {
        "addr": "142970c54",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142970c58",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142970c5f",
        "instruction": "jb short loc_142970C80",
        "refs": [
          {
            "addr": "0x142970c80",
            "name": "loc_142970C80"
          }
        ]
      },
      {
        "addr": "142970c61",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142970c65",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142970c69",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142970c6c",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142970c70",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142970c76",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142970c7a",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142970c7d",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142970c80",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142970C80",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142970c85",
        "instruction": "cmp qword ptr [rbp+370h+var_128], 0",
        "label": "loc_142970C85"
      },
      {
        "addr": "142970c8d",
        "instruction": "jz loc_142970E29",
        "refs": [
          {
            "addr": "0x142970e29",
            "name": "loc_142970E29"
          }
        ]
      },
      {
        "addr": "142970c93",
        "instruction": "call _Query_perf_frequency",
        "refs": [
          {
            "addr": "0x1500ca9b0",
            "name": "_Query_perf_frequency"
          }
        ]
      },
      {
        "addr": "142970c98",
        "instruction": "mov r15, rax"
      },
      {
        "addr": "142970c9b",
        "instruction": "call _Query_perf_counter",
        "refs": [
          {
            "addr": "0x1500ca9c0",
            "name": "_Query_perf_counter"
          }
        ]
      },
      {
        "addr": "142970ca0",
        "instruction": "cmp r15, 16E3600h"
      },
      {
        "addr": "142970ca7",
        "instruction": "jz loc_142970FD0",
        "refs": [
          {
            "addr": "0x142970fd0",
            "name": "loc_142970FD0"
          }
        ]
      },
      {
        "addr": "142970cad",
        "instruction": "cmp r15, 989680h"
      },
      {
        "addr": "142970cb4",
        "instruction": "jnz loc_142971028",
        "refs": [
          {
            "addr": "0x142971028",
            "name": "loc_142971028"
          }
        ]
      },
      {
        "addr": "142970cba",
        "instruction": "imul rdx, rax, 64h ; 'd'"
      },
      {
        "addr": "142970cbe",
        "instruction": "jmp loc_14297106E",
        "refs": [
          {
            "addr": "0x14297106e",
            "name": "loc_14297106E"
          }
        ]
      },
      {
        "addr": "142970cc3",
        "instruction": "mov qword ptr [rbp+370h+var_260], rbx",
        "label": "loc_142970CC3"
      },
      {
        "addr": "142970cca",
        "instruction": "mov rax, [r14+10h]"
      },
      {
        "addr": "142970cce",
        "instruction": "mov qword ptr [rbp+370h+var_250+8], rax"
      },
      {
        "addr": "142970cd5",
        "instruction": "movups xmm0, xmmword ptr [r14]"
      },
      {
        "addr": "142970cd9",
        "instruction": "movups [rbp+370h+var_260+8], xmm0"
      },
      {
        "addr": "142970ce0",
        "instruction": "movups xmm0, xmmword ptr [r15]"
      },
      {
        "addr": "142970ce4",
        "instruction": "movups [rbp+370h+var_240], xmm0"
      },
      {
        "addr": "142970ceb",
        "instruction": "mov rax, [r15+10h]"
      },
      {
        "addr": "142970cef",
        "instruction": "mov qword ptr [rbp+370h+var_230], rax"
      },
      {
        "addr": "142970cf6",
        "instruction": "mov rax, [rbp+370h+var_98]"
      },
      {
        "addr": "142970cfd",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142970d00",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142970d04",
        "instruction": "movups [rbp+370h+var_220+8], xmm1"
      },
      {
        "addr": "142970d0b",
        "instruction": "movups [rbp+370h+var_230+8], xmm0"
      },
      {
        "addr": "142970d12",
        "instruction": "mov qword ptr [rax+10h], 0"
      },
      {
        "addr": "142970d1a",
        "instruction": "mov qword ptr [rax+18h], 0Fh"
      },
      {
        "addr": "142970d22",
        "instruction": "mov byte ptr [rax], 0"
      },
      {
        "addr": "142970d25",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142970d2c",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142970d2f",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142970d33",
        "instruction": "mov edx, 58h ; 'X'",
        "label": "loc_142970D33"
      },
      {
        "addr": "142970d38",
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
        "addr": "142970d3e",
        "instruction": "nop"
      },
      {
        "addr": "142970d3f",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "142970d42",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142970d45",
        "instruction": "jz loc_1429720BB",
        "refs": [
          {
            "addr": "0x1429720bb",
            "name": "loc_1429720BB"
          }
        ]
      },
      {
        "addr": "142970d4b",
        "instruction": "lea rax, [rbp+370h+var_230+8]",
        "label": "loc_142970D4B"
      },
      {
        "addr": "142970d52",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_230]"
      },
      {
        "addr": "142970d59",
        "instruction": "mov [rdi+30h], rcx"
      },
      {
        "addr": "142970d5d",
        "instruction": "movups xmm0, [rbp+370h+var_260]"
      },
      {
        "addr": "142970d64",
        "instruction": "movups xmm1, [rbp+370h+var_250]"
      },
      {
        "addr": "142970d6b",
        "instruction": "movups xmm2, [rbp+370h+var_240]"
      },
      {
        "addr": "142970d72",
        "instruction": "movups xmmword ptr [rdi+20h], xmm2"
      },
      {
        "addr": "142970d76",
        "instruction": "movups xmmword ptr [rdi+10h], xmm1"
      },
      {
        "addr": "142970d7a",
        "instruction": "movups xmmword ptr [rdi], xmm0"
      },
      {
        "addr": "142970d7d",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142970d80",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142970d84",
        "instruction": "movups xmmword ptr [rdi+48h], xmm1"
      },
      {
        "addr": "142970d88",
        "instruction": "movups xmmword ptr [rdi+38h], xmm0"
      },
      {
        "addr": "142970d8c",
        "instruction": "mov qword ptr [rbp+370h+var_220+8], 0"
      },
      {
        "addr": "142970d97",
        "instruction": "mov qword ptr [rbp+370h+var_210], 0Fh"
      },
      {
        "addr": "142970da2",
        "instruction": "mov byte ptr [rbp+370h+var_230+8], 0"
      },
      {
        "addr": "142970da9",
        "instruction": "mov [rbp+370h+var_110], rdi"
      },
      {
        "addr": "142970db0",
        "instruction": "lea rax, sub_1429A8020",
        "refs": [
          {
            "addr": "0x1429a8020",
            "name": "sub_1429A8020"
          }
        ]
      },
      {
        "addr": "142970db7",
        "instruction": "mov qword ptr [rbp+370h+var_100], rax"
      },
      {
        "addr": "142970dbe",
        "instruction": "lea rax, sub_1429A7F60",
        "refs": [
          {
            "addr": "0x1429a7f60",
            "name": "sub_1429A7F60"
          }
        ]
      },
      {
        "addr": "142970dc5",
        "instruction": "mov qword ptr [rbp+370h+var_100+8], rax"
      },
      {
        "addr": "142970dcc",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142970dcf",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142970dd3",
        "instruction": "lea rdx, [rbp+370h+var_110]"
      },
      {
        "addr": "142970dda",
        "instruction": "lea r8, [rbp+370h+var_180]"
      },
      {
        "addr": "142970de1",
        "instruction": "lea r9, [rbp+370h+var_3B8]"
      },
      {
        "addr": "142970de5",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142970de8",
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
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x88",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_3C8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3A0",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_368",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_360",
        "offset": "0xf8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_350",
        "offset": "0x108",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_348",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_340",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_338",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_330",
        "offset": "0x128",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_32F",
        "offset": "0x129",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_328",
        "offset": "0x130",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_320",
        "offset": "0x138",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_310",
        "offset": "0x148",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_300",
        "offset": "0x158",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F8",
        "offset": "0x160",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F0",
        "offset": "0x168",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2E8",
        "offset": "0x170",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E7",
        "offset": "0x171",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_2E0",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D0",
        "offset": "0x188",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0x198",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2B0",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2A0",
        "offset": "0x1b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_280",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_270",
        "offset": "0x1e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_268",
        "offset": "0x1f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_260",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_250",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_240",
        "offset": "0x218",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x238",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_210",
        "offset": "0x248",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0x268",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1A0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_198",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x2c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_180",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_160",
        "offset": "0x2f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0x300",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_148",
        "offset": "0x310",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Src",
        "offset": "0x320",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x330",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_110",
        "offset": "0x348",
        "size": "0x10",
        "type": "void *[2]"
      },
      {
        "name": "var_100",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x368",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x390",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x3b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_A0",
        "offset": "0x3b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3d0",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_80",
        "offset": "0x3d8",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_78",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x3e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_60",
        "offset": "0x3f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x408",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_42",
        "offset": "0x416",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_41",
        "offset": "0x417",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_40",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x458",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x460",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x470",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "unsigned __int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "__int128 *"
      },
      {
        "name": "arg2",
        "type": "__int128 *"
      },
      {
        "name": "arg3",
        "type": "_OWORD *"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1739,
  "cursor": {
    "next": 240
  }
}
```
