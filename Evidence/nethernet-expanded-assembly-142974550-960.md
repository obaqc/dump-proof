# NetherNet assembly 0x142974550 offset 960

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
        "addr": "1429757c3",
        "instruction": "mov r8, r13"
      },
      {
        "addr": "1429757c6",
        "instruction": "call sub_141109CE0",
        "refs": [
          {
            "addr": "0x141109ce0",
            "name": "sub_141109CE0"
          }
        ]
      },
      {
        "addr": "1429757cb",
        "instruction": "nop"
      },
      {
        "addr": "1429757cc",
        "instruction": "lea rax, [r14+28h]"
      },
      {
        "addr": "1429757d0",
        "instruction": "mov rcx, [rax]"
      },
      {
        "addr": "1429757d3",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429757d6",
        "instruction": "jnz short loc_1429757E8",
        "refs": [
          {
            "addr": "0x1429757e8",
            "name": "loc_1429757E8"
          }
        ]
      },
      {
        "addr": "1429757d8",
        "instruction": "mov rcx, cs:qword_1539D6490",
        "refs": [
          {
            "addr": "0x1539d6490",
            "name": "qword_1539D6490"
          }
        ]
      },
      {
        "addr": "1429757df",
        "instruction": "mov dword ptr [rcx], 0DEADC0DEh"
      },
      {
        "addr": "1429757e5",
        "instruction": "mov rcx, [rax]"
      },
      {
        "addr": "1429757e8",
        "instruction": "mov [rbp+3A0h+var_88], rsi",
        "label": "loc_1429757E8"
      },
      {
        "addr": "1429757ef",
        "instruction": "cmp byte ptr [rcx], 0"
      },
      {
        "addr": "1429757f2",
        "instruction": "jnz short loc_142975801",
        "refs": [
          {
            "addr": "0x142975801",
            "name": "loc_142975801"
          }
        ]
      },
      {
        "addr": "1429757f4",
        "instruction": "mov rax, cs:qword_1539D6498",
        "refs": [
          {
            "addr": "0x1539d6498",
            "name": "qword_1539D6498"
          }
        ]
      },
      {
        "addr": "1429757fb",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142975801",
        "instruction": "mov rcx, [r14+38h]",
        "label": "loc_142975801"
      },
      {
        "addr": "142975805",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142975808",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "14297580c",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "label": "loc_14297580C",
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
        "addr": "142975812",
        "instruction": "nop"
      },
      {
        "addr": "142975813",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "142975816",
        "instruction": "call _Lock_shared_ptr_spin_lock",
        "refs": [
          {
            "addr": "0x1500cad30",
            "name": "_Lock_shared_ptr_spin_lock"
          }
        ]
      },
      {
        "addr": "14297581b",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14297581e",
        "instruction": "movaps [rbp+3A0h+var_140], xmm0"
      },
      {
        "addr": "142975825",
        "instruction": "mov rax, [rdi+8]"
      },
      {
        "addr": "142975829",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297582c",
        "instruction": "jz short loc_142975838",
        "refs": [
          {
            "addr": "0x142975838",
            "name": "loc_142975838"
          }
        ]
      },
      {
        "addr": "14297582e",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "142975832",
        "instruction": "mov rsi, [rdi+8]"
      },
      {
        "addr": "142975836",
        "instruction": "jmp short loc_14297583A",
        "refs": [
          {
            "addr": "0x14297583a",
            "name": "loc_14297583A"
          }
        ]
      },
      {
        "addr": "142975838",
        "instruction": "xor esi, esi",
        "label": "loc_142975838"
      },
      {
        "addr": "14297583a",
        "instruction": "mov rdi, [rdi]",
        "label": "loc_14297583A"
      },
      {
        "addr": "14297583d",
        "instruction": "mov qword ptr [rbp+3A0h+var_140], rdi"
      },
      {
        "addr": "142975844",
        "instruction": "mov qword ptr [rbp+3A0h+var_140+8], rsi"
      },
      {
        "addr": "14297584b",
        "instruction": "call _Unlock_shared_ptr_spin_lock",
        "refs": [
          {
            "addr": "0x1500cad40",
            "name": "_Unlock_shared_ptr_spin_lock"
          }
        ]
      },
      {
        "addr": "142975850",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "142975853",
        "instruction": "jz short loc_1429758A5",
        "refs": [
          {
            "addr": "0x1429758a5",
            "name": "loc_1429758A5"
          }
        ]
      },
      {
        "addr": "142975855",
        "instruction": "mov rax, [rbp+3A0h+var_70]"
      },
      {
        "addr": "14297585c",
        "instruction": "mov [rbp+3A0h+var_B8], rax"
      },
      {
        "addr": "142975863",
        "instruction": "lea rax, sub_1429A61F0",
        "refs": [
          {
            "addr": "0x1429a61f0",
            "name": "sub_1429A61F0"
          }
        ]
      },
      {
        "addr": "14297586a",
        "instruction": "mov qword ptr [rbp+3A0h+var_B0+8], rax"
      },
      {
        "addr": "142975871",
        "instruction": "lea rax, sub_1429AEC50",
        "refs": [
          {
            "addr": "0x1429aec50",
            "name": "sub_1429AEC50"
          }
        ]
      },
      {
        "addr": "142975878",
        "instruction": "mov [rbp+3A0h+var_A0], rax"
      },
      {
        "addr": "14297587f",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "142975882",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142975886",
        "instruction": "lea rdx, [rbp+3A0h+var_B8]",
        "label": "loc_142975886"
      },
      {
        "addr": "14297588d",
        "instruction": "lea r8, [rbp+3A0h+var_238]"
      },
      {
        "addr": "142975894",
        "instruction": "lea r9, [rbp+3A0h+var_228]"
      },
      {
        "addr": "14297589b",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14297589e",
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
        "addr": "1429758a4",
        "instruction": "nop"
      },
      {
        "addr": "1429758a5",
        "instruction": "test rsi, rsi",
        "label": "loc_1429758A5"
      },
      {
        "addr": "1429758a8",
        "instruction": "jz short loc_1429758D5",
        "refs": [
          {
            "addr": "0x1429758d5",
            "name": "loc_1429758D5"
          }
        ]
      },
      {
        "addr": "1429758aa",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "1429758ae",
        "instruction": "jnz short loc_1429758D5",
        "refs": [
          {
            "addr": "0x1429758d5",
            "name": "loc_1429758D5"
          }
        ]
      },
      {
        "addr": "1429758b0",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1429758b3",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "1429758b6",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429758b9",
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
        "addr": "1429758bf",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "1429758c3",
        "instruction": "jnz short loc_1429758D5",
        "refs": [
          {
            "addr": "0x1429758d5",
            "name": "loc_1429758D5"
          }
        ]
      },
      {
        "addr": "1429758c5",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1429758c8",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429758cc",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429758cf",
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
        "addr": "1429758d5",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_120+8]",
        "label": "loc_1429758D5"
      },
      {
        "addr": "1429758dc",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429758e0",
        "instruction": "mov rsi, [rbp+3A0h+var_60]"
      },
      {
        "addr": "1429758e7",
        "instruction": "jb short loc_142975921",
        "refs": [
          {
            "addr": "0x142975921",
            "name": "loc_142975921"
          }
        ]
      },
      {
        "addr": "1429758e9",
        "instruction": "mov rcx, qword ptr [rbp+3A0h+var_130]"
      },
      {
        "addr": "1429758f0",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1429758f4",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429758fb",
        "instruction": "jb short loc_14297591C",
        "refs": [
          {
            "addr": "0x14297591c",
            "name": "loc_14297591C"
          }
        ]
      },
      {
        "addr": "1429758fd",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142975901",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142975905",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142975908",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14297590c",
        "instruction": "jnb loc_142975E2A",
        "refs": [
          {
            "addr": "0x142975e2a",
            "name": "loc_142975E2A"
          }
        ]
      },
      {
        "addr": "142975912",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142975916",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142975919",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14297591c",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14297591C",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142975921",
        "instruction": "lea rax, off_1503B3700",
        "label": "loc_142975921",
        "refs": [
          {
            "addr": "0x1503b3700",
            "name": "off_1503B3700"
          }
        ]
      },
      {
        "addr": "142975928",
        "instruction": "mov [rsi+10h], rax"
      },
      {
        "addr": "14297592c",
        "instruction": "lea rax, off_1503B3758",
        "refs": [
          {
            "addr": "0x1503b3758",
            "name": "off_1503B3758"
          }
        ]
      },
      {
        "addr": "142975933",
        "instruction": "mov [rsi+40h], rax"
      },
      {
        "addr": "142975937",
        "instruction": "lea rax, off_1503B3760",
        "refs": [
          {
            "addr": "0x1503b3760",
            "name": "off_1503B3760"
          }
        ]
      },
      {
        "addr": "14297593e",
        "instruction": "mov [rsi+208h], rax"
      },
      {
        "addr": "142975945",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "142975948",
        "instruction": "movups xmmword ptr [rsi+210h], xmm0"
      },
      {
        "addr": "14297594f",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142975956",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142975959",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14297595d",
        "instruction": "mov edx, 100h",
        "label": "loc_14297595D"
      },
      {
        "addr": "142975962",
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
        "addr": "142975968",
        "instruction": "nop"
      },
      {
        "addr": "142975969",
        "instruction": "mov rsi, rax",
        "label": "loc_142975969"
      },
      {
        "addr": "14297596c",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297596f",
        "instruction": "jz loc_142975DD5",
        "refs": [
          {
            "addr": "0x142975dd5",
            "name": "loc_142975DD5"
          }
        ]
      },
      {
        "addr": "142975975",
        "instruction": "mov [rsi], rsi",
        "label": "loc_142975975"
      },
      {
        "addr": "142975978",
        "instruction": "mov [rsi+8], rsi"
      },
      {
        "addr": "14297597c",
        "instruction": "mov [rsi+10h], rsi"
      },
      {
        "addr": "142975980",
        "instruction": "mov word ptr [rsi+18h], 101h"
      },
      {
        "addr": "142975986",
        "instruction": "mov rdi, [rbp+3A0h+var_60]"
      },
      {
        "addr": "14297598d",
        "instruction": "mov [rdi+210h], rsi"
      },
      {
        "addr": "142975994",
        "instruction": "lea rax, [rdi+228h]"
      },
      {
        "addr": "14297599b",
        "instruction": "mov [rdi+228h], rax"
      },
      {
        "addr": "1429759a2",
        "instruction": "mov [rdi+230h], rax"
      },
      {
        "addr": "1429759a9",
        "instruction": "mov dword ptr [rdi+238h], 0"
      },
      {
        "addr": "1429759b3",
        "instruction": "lea rax, off_1502867F0",
        "refs": [
          {
            "addr": "0x1502867f0",
            "name": "off_1502867F0"
          }
        ]
      },
      {
        "addr": "1429759ba",
        "instruction": "mov [rdi+220h], rax"
      },
      {
        "addr": "1429759c1",
        "instruction": "lea rcx, [rdi+240h]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429759c8",
        "instruction": "mov dword ptr [rdi+240h], 0"
      },
      {
        "addr": "1429759d2",
        "instruction": "xorps xmm6, xmm6"
      },
      {
        "addr": "1429759d5",
        "instruction": "movups xmmword ptr [rdi+248h], xmm6"
      },
      {
        "addr": "1429759dc",
        "instruction": "movups xmmword ptr [rdi+258h], xmm6"
      },
      {
        "addr": "1429759e3",
        "instruction": "movups xmmword ptr [rdi+268h], xmm6"
      },
      {
        "addr": "1429759ea",
        "instruction": "movups xmmword ptr [rdi+278h], xmm6"
      },
      {
        "addr": "1429759f1",
        "instruction": "mov qword ptr [rdi+288h], 0"
      },
      {
        "addr": "1429759fc",
        "instruction": "mov edx, 2; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142975a01",
        "instruction": "call _Mtx_init_in_situ",
        "refs": [
          {
            "addr": "0x1500ca900",
            "name": "_Mtx_init_in_situ"
          }
        ]
      },
      {
        "addr": "142975a06",
        "instruction": "mov qword ptr [rdi+290h], 0"
      },
      {
        "addr": "142975a11",
        "instruction": "lea rax, off_15026EF60",
        "refs": [
          {
            "addr": "0x15026ef60",
            "name": "off_15026EF60"
          }
        ]
      },
      {
        "addr": "142975a18",
        "instruction": "mov [rdi+220h], rax"
      },
      {
        "addr": "142975a1f",
        "instruction": "lea rax, off_150272268",
        "refs": [
          {
            "addr": "0x150272268",
            "name": "off_150272268"
          }
        ]
      },
      {
        "addr": "142975a26",
        "instruction": "mov [rdi+298h], rax"
      },
      {
        "addr": "142975a2d",
        "instruction": "lea rdx, [rdi+2A0h]"
      },
      {
        "addr": "142975a34",
        "instruction": "movups xmmword ptr [rdi+2A0h], xmm6"
      },
      {
        "addr": "142975a3b",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142975a42",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142975a45",
        "instruction": "mov [rbp+3A0h+var_80], rdx"
      },
      {
        "addr": "142975a4c",
        "instruction": "jz short loc_142975A67",
        "refs": [
          {
            "addr": "0x142975a67",
            "name": "loc_142975A67"
          }
        ]
      },
      {
        "addr": "142975a4e",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142975a51",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142975a58",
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
        "addr": "142975a5e",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142975a65",
        "instruction": "jmp short loc_142975A69",
        "refs": [
          {
            "addr": "0x142975a69",
            "name": "loc_142975A69"
          }
        ]
      },
      {
        "addr": "142975a67",
        "instruction": "xor eax, eax",
        "label": "loc_142975A67"
      },
      {
        "addr": "142975a69",
        "instruction": "lea rcx, [rdi+210h]",
        "label": "loc_142975A69"
      },
      {
        "addr": "142975a70",
        "instruction": "mov [rbp+3A0h+var_68], rcx"
      },
      {
        "addr": "142975a77",
        "instruction": "lea rcx, [rdi+220h]"
      },
      {
        "addr": "142975a7e",
        "instruction": "mov [rbp+3A0h+var_90], rcx"
      },
      {
        "addr": "142975a85",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], 0"
      },
      {
        "addr": "142975a90",
        "instruction": "mov [rdi+2A0h], rax"
      },
      {
        "addr": "142975a97",
        "instruction": "lea rcx, [rdi+2E0h]"
      },
      {
        "addr": "142975a9e",
        "instruction": "call sub_14007BD50",
        "label": "loc_142975A9E",
        "refs": [
          {
            "addr": "0x14007bd50",
            "name": "sub_14007BD50"
          }
        ]
      },
      {
        "addr": "142975aa3",
        "instruction": "nop"
      },
      {
        "addr": "142975aa4",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_D0+8]",
        "label": "loc_142975AA4"
      },
      {
        "addr": "142975aab",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142975aaf",
        "instruction": "mov rbx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975ab6",
        "instruction": "jb short loc_142975AF0",
        "refs": [
          {
            "addr": "0x142975af0",
            "name": "loc_142975AF0"
          }
        ]
      },
      {
        "addr": "142975ab8",
        "instruction": "mov rcx, qword ptr [rbp+3A0h+var_E0]"
      },
      {
        "addr": "142975abf",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142975ac3",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142975aca",
        "instruction": "jb short loc_142975AEB",
        "refs": [
          {
            "addr": "0x142975aeb",
            "name": "loc_142975AEB"
          }
        ]
      },
      {
        "addr": "142975acc",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142975ad0",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142975ad4",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142975ad7",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142975adb",
        "instruction": "jnb loc_142975E2A",
        "refs": [
          {
            "addr": "0x142975e2a",
            "name": "loc_142975E2A"
          }
        ]
      },
      {
        "addr": "142975ae1",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142975ae5",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142975ae8",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142975aeb",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142975AEB",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142975af0",
        "instruction": "mov rax, [rbp+3A0h+var_78]",
        "label": "loc_142975AF0"
      },
      {
        "addr": "142975af7",
        "instruction": "lea rsi, [rax+30h]"
      },
      {
        "addr": "142975afb",
        "instruction": "lea rdi, [rbx+208h]"
      },
      {
        "addr": "142975b02",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142975b09",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142975b0c",
        "instruction": "jz short loc_142975B1F",
        "refs": [
          {
            "addr": "0x142975b1f",
            "name": "loc_142975B1F"
          }
        ]
      },
      {
        "addr": "142975b0e",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142975b12",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142975b19",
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
        "addr": "142975b1f",
        "instruction": "xorps xmm0, xmm0",
        "label": "loc_142975B1F"
      },
      {
        "addr": "142975b22",
        "instruction": "movaps [rbp+3A0h+var_210], xmm0"
      },
      {
        "addr": "142975b29",
        "instruction": "lock inc dword ptr [rbx+8]"
      },
      {
        "addr": "142975b2d",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], rdi"
      },
      {
        "addr": "142975b34",
        "instruction": "mov qword ptr [rbp+3A0h+var_210+8], rbx"
      },
      {
        "addr": "142975b3b",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142975b3e",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "142975b42",
        "instruction": "lea rdx, [rbp+3A0h+var_210]",
        "label": "loc_142975B42"
      },
      {
        "addr": "142975b49",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142975b4c",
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
        "addr": "142975b52",
        "instruction": "nop"
      },
      {
        "addr": "142975b53",
        "instruction": "lea rdi, [rbx+8]",
        "label": "loc_142975B53"
      },
      {
        "addr": "142975b57",
        "instruction": "mov rsi, qword ptr [rbp+3A0h+var_210+8]"
      },
      {
        "addr": "142975b5e",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142975b61",
        "instruction": "jz short loc_142975B8E",
        "refs": [
          {
            "addr": "0x142975b8e",
            "name": "loc_142975B8E"
          }
        ]
      },
      {
        "addr": "142975b63",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142975b67",
        "instruction": "jnz short loc_142975B8E",
        "refs": [
          {
            "addr": "0x142975b8e",
            "name": "loc_142975B8E"
          }
        ]
      },
      {
        "addr": "142975b69",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142975b6c",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142975b6f",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142975b72",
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
        "addr": "142975b78",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142975b7c",
        "instruction": "jnz short loc_142975B8E",
        "refs": [
          {
            "addr": "0x142975b8e",
            "name": "loc_142975B8E"
          }
        ]
      },
      {
        "addr": "142975b7e",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142975b81",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142975b85",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142975b88",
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
        "addr": "142975b8e",
        "instruction": "lock dec dword ptr [rdi]",
        "label": "loc_142975B8E"
      },
      {
        "addr": "142975b91",
        "instruction": "jnz short loc_142975BBE",
        "refs": [
          {
            "addr": "0x142975bbe",
            "name": "loc_142975BBE"
          }
        ]
      },
      {
        "addr": "142975b93",
        "instruction": "mov rsi, rbx"
      },
      {
        "addr": "142975b96",
        "instruction": "add rsi, 0Ch"
      },
      {
        "addr": "142975b9a",
        "instruction": "mov rax, [rbx]"
      },
      {
        "addr": "142975b9d",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142975ba0",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142975ba3",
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
        "addr": "142975ba9",
        "instruction": "lock dec dword ptr [rsi]"
      },
      {
        "addr": "142975bac",
        "instruction": "jnz short loc_142975BBE",
        "refs": [
          {
            "addr": "0x142975bbe",
            "name": "loc_142975BBE"
          }
        ]
      },
      {
        "addr": "142975bae",
        "instruction": "mov rax, [rbx]"
      },
      {
        "addr": "142975bb1",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142975bb5",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142975bb8",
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
        "addr": "142975bbe",
        "instruction": "lea rcx, [rbp+3A0h+var_3D8]",
        "label": "loc_142975BBE"
      },
      {
        "addr": "142975bc2",
        "instruction": "call sub_140079470",
        "refs": [
          {
            "addr": "0x140079470",
            "name": "sub_140079470"
          }
        ]
      },
      {
        "addr": "142975bc7",
        "instruction": "mov rax, [rbp+3A0h+var_78]"
      },
      {
        "addr": "142975bce",
        "instruction": "movaps xmm6, [rbp+3A0h+var_50]"
      },
      {
        "addr": "142975bd5",
        "instruction": "add rsp, 3E8h"
      },
      {
        "addr": "142975bdc",
        "instruction": "pop rbx"
      },
      {
        "addr": "142975bdd",
        "instruction": "pop rdi"
      },
      {
        "addr": "142975bde",
        "instruction": "pop rsi"
      },
      {
        "addr": "142975bdf",
        "instruction": "pop r12"
      },
      {
        "addr": "142975be1",
        "instruction": "pop r13"
      },
      {
        "addr": "142975be3",
        "instruction": "pop r14"
      },
      {
        "addr": "142975be5",
        "instruction": "pop r15"
      },
      {
        "addr": "142975be7",
        "instruction": "pop rbp"
      },
      {
        "addr": "142975be8",
        "instruction": "retn"
      },
      {
        "addr": "142975be9",
        "instruction": "lea rcx, [rbp+3A0h+var_B8]",
        "label": "loc_142975BE9"
      },
      {
        "addr": "142975bf0",
        "instruction": "lea rdx, [rbp+3A0h+var_100]"
      },
      {
        "addr": "142975bf7",
        "instruction": "call sub_140073810",
        "refs": [
          {
            "addr": "0x140073810",
            "name": "sub_140073810"
          }
        ]
      },
      {
        "addr": "142975bfc",
        "instruction": "nop"
      },
      {
        "addr": "142975bfd",
        "instruction": "lea rcx, [rbp+3A0h+var_100]"
      },
      {
        "addr": "142975c04",
        "instruction": "call sub_140073E40",
        "refs": [
          {
            "addr": "0x140073e40",
            "name": "sub_140073E40"
          }
        ]
      },
      {
        "addr": "142975c09",
        "instruction": "nop"
      },
      {
        "addr": "142975c0a",
        "instruction": "test al, al"
      },
      {
        "addr": "142975c0c",
        "instruction": "mov rbx, [rbp+3A0h+var_68]"
      },
      {
        "addr": "142975c13",
        "instruction": "jnz loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "142975c19",
        "instruction": "movzx edi, word ptr [rbp+3A0h+var_26C]"
      },
      {
        "addr": "142975c20",
        "instruction": "lea rcx, [rbp+3A0h+var_100]"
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
    "next": 1200
  }
}
```
