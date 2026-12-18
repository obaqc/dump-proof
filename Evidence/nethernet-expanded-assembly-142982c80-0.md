# NetherNet assembly 0x142982C80 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 224; declared 224.

```json
{
  "addr": "0x142982C80",
  "asm": {
    "name": "sub_142982C80",
    "start_ea": "0x142982c80",
    "segment": ".text",
    "lines": [
      {
        "addr": "142982c80",
        "instruction": "push rbp",
        "label": "sub_142982C80"
      },
      {
        "addr": "142982c81",
        "instruction": "push r14"
      },
      {
        "addr": "142982c83",
        "instruction": "push rsi"
      },
      {
        "addr": "142982c84",
        "instruction": "push rdi"
      },
      {
        "addr": "142982c85",
        "instruction": "push rbx"
      },
      {
        "addr": "142982c86",
        "instruction": "sub rsp, 0B0h"
      },
      {
        "addr": "142982c8d",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "142982c95",
        "instruction": "mov [rbp+50h+var_28], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142982c9d",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "142982ca0",
        "instruction": "lea rdi, [rcx+540h]"
      },
      {
        "addr": "142982ca7",
        "instruction": "mov rcx, rdi; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142982caa",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "142982caf",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142982cb1",
        "instruction": "jnz loc_142982F25",
        "refs": [
          {
            "addr": "0x142982f25",
            "name": "loc_142982F25"
          }
        ]
      },
      {
        "addr": "142982cb7",
        "instruction": "cmp dword ptr [rsi+58Ch], 7FFFFFFFh"
      },
      {
        "addr": "142982cc1",
        "instruction": "jz loc_142982F2F",
        "refs": [
          {
            "addr": "0x142982f2f",
            "name": "loc_142982F2F"
          }
        ]
      },
      {
        "addr": "142982cc7",
        "instruction": "mov rbx, [rsi+590h]"
      },
      {
        "addr": "142982cce",
        "instruction": "mov rcx, rdi; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142982cd1",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142982cd6",
        "instruction": "call _Query_perf_frequency",
        "refs": [
          {
            "addr": "0x1500ca9b0",
            "name": "_Query_perf_frequency"
          }
        ]
      },
      {
        "addr": "142982cdb",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "142982cde",
        "instruction": "call _Query_perf_counter",
        "refs": [
          {
            "addr": "0x1500ca9c0",
            "name": "_Query_perf_counter"
          }
        ]
      },
      {
        "addr": "142982ce3",
        "instruction": "cmp rdi, 16E3600h"
      },
      {
        "addr": "142982cea",
        "instruction": "jz short loc_142982CFE",
        "refs": [
          {
            "addr": "0x142982cfe",
            "name": "loc_142982CFE"
          }
        ]
      },
      {
        "addr": "142982cec",
        "instruction": "cmp rdi, 989680h"
      },
      {
        "addr": "142982cf3",
        "instruction": "jnz short loc_142982D59",
        "refs": [
          {
            "addr": "0x142982d59",
            "name": "loc_142982D59"
          }
        ]
      },
      {
        "addr": "142982cf5",
        "instruction": "imul rax, 64h ; 'd'"
      },
      {
        "addr": "142982cf9",
        "instruction": "jmp loc_142982D98",
        "refs": [
          {
            "addr": "0x142982d98",
            "name": "loc_142982D98"
          }
        ]
      },
      {
        "addr": "142982cfe",
        "instruction": "mov r9, 0B2F4FC0794908CF3h",
        "label": "loc_142982CFE"
      },
      {
        "addr": "142982d08",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142982d0b",
        "instruction": "imul r9"
      },
      {
        "addr": "142982d0e",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "142982d11",
        "instruction": "add r8, rcx"
      },
      {
        "addr": "142982d14",
        "instruction": "mov rax, r8"
      },
      {
        "addr": "142982d17",
        "instruction": "shr rax, 3Fh"
      },
      {
        "addr": "142982d1b",
        "instruction": "sar r8, 18h"
      },
      {
        "addr": "142982d1f",
        "instruction": "add r8, rax"
      },
      {
        "addr": "142982d22",
        "instruction": "imul rax, r8, 16E3600h"
      },
      {
        "addr": "142982d29",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "142982d2c",
        "instruction": "imul rcx, 3B9ACA00h"
      },
      {
        "addr": "142982d33",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "142982d36",
        "instruction": "imul r9"
      },
      {
        "addr": "142982d39",
        "instruction": "mov rax, rdx"
      },
      {
        "addr": "142982d3c",
        "instruction": "imul rdx, r8, 3B9ACA00h"
      },
      {
        "addr": "142982d43",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "142982d46",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142982d49",
        "instruction": "shr rcx, 3Fh"
      },
      {
        "addr": "142982d4d",
        "instruction": "sar rax, 18h"
      },
      {
        "addr": "142982d51",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "142982d54",
        "instruction": "add rax, rdx"
      },
      {
        "addr": "142982d57",
        "instruction": "jmp short loc_142982D98",
        "refs": [
          {
            "addr": "0x142982d98",
            "name": "loc_142982D98"
          }
        ]
      },
      {
        "addr": "142982d59",
        "instruction": "mov rcx, rax",
        "label": "loc_142982D59"
      },
      {
        "addr": "142982d5c",
        "instruction": "or rcx, rdi"
      },
      {
        "addr": "142982d5f",
        "instruction": "shr rcx, 20h"
      },
      {
        "addr": "142982d63",
        "instruction": "jz short loc_142982D6C",
        "refs": [
          {
            "addr": "0x142982d6c",
            "name": "loc_142982D6C"
          }
        ]
      },
      {
        "addr": "142982d65",
        "instruction": "cqo"
      },
      {
        "addr": "142982d67",
        "instruction": "idiv rdi"
      },
      {
        "addr": "142982d6a",
        "instruction": "jmp short loc_142982D70",
        "refs": [
          {
            "addr": "0x142982d70",
            "name": "loc_142982D70"
          }
        ]
      },
      {
        "addr": "142982d6c",
        "instruction": "xor edx, edx",
        "label": "loc_142982D6C"
      },
      {
        "addr": "142982d6e",
        "instruction": "div edi"
      },
      {
        "addr": "142982d70",
        "instruction": "imul rcx, rax, 3B9ACA00h",
        "label": "loc_142982D70"
      },
      {
        "addr": "142982d77",
        "instruction": "imul rax, rdx, 3B9ACA00h"
      },
      {
        "addr": "142982d7e",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142982d81",
        "instruction": "or rdx, rdi"
      },
      {
        "addr": "142982d84",
        "instruction": "shr rdx, 20h"
      },
      {
        "addr": "142982d88",
        "instruction": "jz short loc_142982D91",
        "refs": [
          {
            "addr": "0x142982d91",
            "name": "loc_142982D91"
          }
        ]
      },
      {
        "addr": "142982d8a",
        "instruction": "cqo"
      },
      {
        "addr": "142982d8c",
        "instruction": "idiv rdi"
      },
      {
        "addr": "142982d8f",
        "instruction": "jmp short loc_142982D95",
        "refs": [
          {
            "addr": "0x142982d95",
            "name": "loc_142982D95"
          }
        ]
      },
      {
        "addr": "142982d91",
        "instruction": "xor edx, edx",
        "label": "loc_142982D91"
      },
      {
        "addr": "142982d93",
        "instruction": "div edi"
      },
      {
        "addr": "142982d95",
        "instruction": "add rax, rcx",
        "label": "loc_142982D95"
      },
      {
        "addr": "142982d98",
        "instruction": "sub rax, rbx",
        "label": "loc_142982D98"
      },
      {
        "addr": "142982d9b",
        "instruction": "cmp rax, 7744D640h"
      },
      {
        "addr": "142982da1",
        "instruction": "jl loc_142982F17",
        "refs": [
          {
            "addr": "0x142982f17",
            "name": "loc_142982F17"
          }
        ]
      },
      {
        "addr": "142982da7",
        "instruction": "mov cl, 1"
      },
      {
        "addr": "142982da9",
        "instruction": "xor eax, eax"
      },
      {
        "addr": "142982dab",
        "instruction": "lock cmpxchg [rsi+39h], cl"
      },
      {
        "addr": "142982db0",
        "instruction": "jnz loc_142982F17",
        "refs": [
          {
            "addr": "0x142982f17",
            "name": "loc_142982F17"
          }
        ]
      },
      {
        "addr": "142982db6",
        "instruction": "mov rax, [rsi+18h]"
      },
      {
        "addr": "142982dba",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142982dbd",
        "instruction": "jnz short loc_142982DD0",
        "refs": [
          {
            "addr": "0x142982dd0",
            "name": "loc_142982DD0"
          }
        ]
      },
      {
        "addr": "142982dbf",
        "instruction": "mov rax, cs:qword_1539D6490",
        "refs": [
          {
            "addr": "0x1539d6490",
            "name": "qword_1539D6490"
          }
        ]
      },
      {
        "addr": "142982dc6",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142982dcc",
        "instruction": "mov rax, [rsi+18h]"
      },
      {
        "addr": "142982dd0",
        "instruction": "cmp byte ptr [rax], 0",
        "label": "loc_142982DD0"
      },
      {
        "addr": "142982dd3",
        "instruction": "jnz short loc_142982DE2",
        "refs": [
          {
            "addr": "0x142982de2",
            "name": "loc_142982DE2"
          }
        ]
      },
      {
        "addr": "142982dd5",
        "instruction": "mov rax, cs:qword_1539D6498",
        "refs": [
          {
            "addr": "0x1539d6498",
            "name": "qword_1539D6498"
          }
        ]
      },
      {
        "addr": "142982ddc",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142982de2",
        "instruction": "mov rcx, [rsi+28h]",
        "label": "loc_142982DE2"
      },
      {
        "addr": "142982de6",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142982de9",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142982ded",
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
        "addr": "142982df3",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "142982df6",
        "instruction": "mov rbx, [rsi+688h]"
      },
      {
        "addr": "142982dfd",
        "instruction": "test rbx, rbx"
      },
      {
        "addr": "142982e00",
        "instruction": "jz short loc_142982E05",
        "refs": [
          {
            "addr": "0x142982e05",
            "name": "loc_142982E05"
          }
        ]
      },
      {
        "addr": "142982e02",
        "instruction": "lock inc dword ptr [rbx]"
      },
      {
        "addr": "142982e05",
        "instruction": "call _Lock_shared_ptr_spin_lock",
        "label": "loc_142982E05",
        "refs": [
          {
            "addr": "0x1500cad30",
            "name": "_Lock_shared_ptr_spin_lock"
          }
        ]
      },
      {
        "addr": "142982e0a",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "142982e0d",
        "instruction": "movaps [rbp+50h+var_60], xmm0"
      },
      {
        "addr": "142982e11",
        "instruction": "mov rax, [r14+8]"
      },
      {
        "addr": "142982e15",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142982e18",
        "instruction": "jz short loc_142982E24",
        "refs": [
          {
            "addr": "0x142982e24",
            "name": "loc_142982E24"
          }
        ]
      },
      {
        "addr": "142982e1a",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "142982e1e",
        "instruction": "mov rdi, [r14+8]"
      },
      {
        "addr": "142982e22",
        "instruction": "jmp short loc_142982E26",
        "refs": [
          {
            "addr": "0x142982e26",
            "name": "loc_142982E26"
          }
        ]
      },
      {
        "addr": "142982e24",
        "instruction": "xor edi, edi",
        "label": "loc_142982E24"
      },
      {
        "addr": "142982e26",
        "instruction": "mov r14, [r14]",
        "label": "loc_142982E26"
      },
      {
        "addr": "142982e29",
        "instruction": "mov qword ptr [rbp+50h+var_60], r14"
      },
      {
        "addr": "142982e2d",
        "instruction": "mov qword ptr [rbp+50h+var_60+8], rdi"
      },
      {
        "addr": "142982e31",
        "instruction": "call _Unlock_shared_ptr_spin_lock",
        "refs": [
          {
            "addr": "0x1500cad40",
            "name": "_Unlock_shared_ptr_spin_lock"
          }
        ]
      },
      {
        "addr": "142982e36",
        "instruction": "test r14, r14"
      },
      {
        "addr": "142982e39",
        "instruction": "jz loc_142982ECF",
        "refs": [
          {
            "addr": "0x142982ecf",
            "name": "loc_142982ECF"
          }
        ]
      },
      {
        "addr": "142982e3f",
        "instruction": "mov [rbp+50h+var_88], rsi"
      },
      {
        "addr": "142982e43",
        "instruction": "lea rax, sub_1429AB090",
        "refs": [
          {
            "addr": "0x1429ab090",
            "name": "sub_1429AB090"
          }
        ]
      },
      {
        "addr": "142982e4a",
        "instruction": "mov [rbp+50h+var_70], rax"
      },
      {
        "addr": "142982e4e",
        "instruction": "lea rax, sub_1429A61F0",
        "refs": [
          {
            "addr": "0x1429a61f0",
            "name": "sub_1429A61F0"
          }
        ]
      },
      {
        "addr": "142982e55",
        "instruction": "mov [rbp+50h+var_78], rax"
      },
      {
        "addr": "142982e59",
        "instruction": "mov [rbp+50h+var_68], rbx"
      },
      {
        "addr": "142982e5d",
        "instruction": "mov rcx, rbp",
        "label": "loc_142982E5D"
      },
      {
        "addr": "142982e60",
        "instruction": "lea rdx, [rbp+50h+var_68]"
      },
      {
        "addr": "142982e64",
        "instruction": "lea r8, [rbp+50h+var_88]"
      },
      {
        "addr": "142982e68",
        "instruction": "call sub_1429A1AA0",
        "refs": [
          {
            "addr": "0x1429a1aa0",
            "name": "sub_1429A1AA0"
          }
        ]
      },
      {
        "addr": "142982e6d",
        "instruction": "nop"
      },
      {
        "addr": "142982e6e",
        "instruction": "mov rax, qword ptr [rbp+50h+var_40]",
        "label": "loc_142982E6E"
      },
      {
        "addr": "142982e72",
        "instruction": "mov rdx, rbp"
      },
      {
        "addr": "142982e75",
        "instruction": "lea rsi, [rbp+50h+var_A8]"
      },
      {
        "addr": "142982e79",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "142982e7b",
        "instruction": "mov r8, rsi"
      },
      {
        "addr": "142982e7e",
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
        "addr": "142982e84",
        "instruction": "movups xmm0, [rbp+50h+var_40]"
      },
      {
        "addr": "142982e88",
        "instruction": "movups [rbp+50h+var_98], xmm0"
      },
      {
        "addr": "142982e8c",
        "instruction": "lea rax, nullsub_1",
        "refs": [
          {
            "addr": "0x140001290",
            "name": "nullsub_1"
          }
        ]
      },
      {
        "addr": "142982e93",
        "instruction": "mov qword ptr [rbp+50h+var_40], rax"
      },
      {
        "addr": "142982e97",
        "instruction": "mov qword ptr [rbp+50h+var_40+8], 0"
      },
      {
        "addr": "142982e9f",
        "instruction": "mov rax, [r14]"
      },
      {
        "addr": "142982ea2",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142982ea6",
        "instruction": "lea r8, [rbp+50h+var_2A]",
        "label": "loc_142982EA6"
      },
      {
        "addr": "142982eaa",
        "instruction": "lea r9, [rbp+50h+var_29]"
      },
      {
        "addr": "142982eae",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142982eb1",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "142982eb4",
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
        "addr": "142982eba",
        "instruction": "nop"
      },
      {
        "addr": "142982ebb",
        "instruction": "mov rax, qword ptr [rbp+50h+var_40]",
        "label": "loc_142982EBB"
      },
      {
        "addr": "142982ebf",
        "instruction": "mov rdx, rbp"
      },
      {
        "addr": "142982ec2",
        "instruction": "mov cl, 1"
      },
      {
        "addr": "142982ec4",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "142982ec7",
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
        "addr": "142982ecd",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "142982ecf",
        "instruction": "test rdi, rdi",
        "label": "loc_142982ECF"
      },
      {
        "addr": "142982ed2",
        "instruction": "jz short loc_142982EFF",
        "refs": [
          {
            "addr": "0x142982eff",
            "name": "loc_142982EFF"
          }
        ]
      },
      {
        "addr": "142982ed4",
        "instruction": "lock dec dword ptr [rdi+8]"
      },
      {
        "addr": "142982ed8",
        "instruction": "jnz short loc_142982EFF",
        "refs": [
          {
            "addr": "0x142982eff",
            "name": "loc_142982EFF"
          }
        ]
      },
      {
        "addr": "142982eda",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "142982edd",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142982ee0",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142982ee3",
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
        "addr": "142982ee9",
        "instruction": "lock dec dword ptr [rdi+0Ch]"
      },
      {
        "addr": "142982eed",
        "instruction": "jnz short loc_142982EFF",
        "refs": [
          {
            "addr": "0x142982eff",
            "name": "loc_142982EFF"
          }
        ]
      },
      {
        "addr": "142982eef",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "142982ef2",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142982ef6",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142982ef9",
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
        "addr": "142982eff",
        "instruction": "test rbx, rbx",
        "label": "loc_142982EFF"
      },
      {
        "addr": "142982f02",
        "instruction": "jz short loc_142982F17",
        "refs": [
          {
            "addr": "0x142982f17",
            "name": "loc_142982F17"
          }
        ]
      },
      {
        "addr": "142982f04",
        "instruction": "lock dec dword ptr [rbx]"
      },
      {
        "addr": "142982f07",
        "instruction": "jnz short loc_142982F17",
        "refs": [
          {
            "addr": "0x142982f17",
            "name": "loc_142982F17"
          }
        ]
      },
      {
        "addr": "142982f09",
        "instruction": "mov edx, 8"
      },
      {
        "addr": "142982f0e",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142982f11",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142982f16",
        "instruction": "nop"
      },
      {
        "addr": "142982f17",
        "instruction": "add rsp, 0B0h",
        "label": "loc_142982F17"
      },
      {
        "addr": "142982f1e",
        "instruction": "pop rbx"
      },
      {
        "addr": "142982f1f",
        "instruction": "pop rdi"
      },
      {
        "addr": "142982f20",
        "instruction": "pop rsi"
      },
      {
        "addr": "142982f21",
        "instruction": "pop r14"
      },
      {
        "addr": "142982f23",
        "instruction": "pop rbp"
      },
      {
        "addr": "142982f24",
        "instruction": "retn"
      },
      {
        "addr": "142982f25",
        "instruction": "mov ecx, 5; int",
        "label": "loc_142982F25",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142982f2a",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142982f2f",
        "instruction": "mov dword ptr [rsi+58Ch], 7FFFFFFEh",
        "label": "loc_142982F2F"
      },
      {
        "addr": "142982f39",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142982f3e",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142982f43",
        "instruction": "int 3; Trap to Debugger",
        "comments": [
          "Trap to Debugger"
        ]
      },
      {
        "addr": "142982f50",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142982F50"
      },
      {
        "addr": "142982f55",
        "instruction": "push rbp"
      },
      {
        "addr": "142982f56",
        "instruction": "push r14"
      },
      {
        "addr": "142982f58",
        "instruction": "push rsi"
      },
      {
        "addr": "142982f59",
        "instruction": "push rdi"
      },
      {
        "addr": "142982f5a",
        "instruction": "push rbx"
      },
      {
        "addr": "142982f5b",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "142982f5f",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142982f66",
        "instruction": "mov rax, qword ptr [rbp+50h+var_40]"
      },
      {
        "addr": "142982f6a",
        "instruction": "mov rdx, rbp"
      },
      {
        "addr": "142982f6d",
        "instruction": "mov cl, 1"
      },
      {
        "addr": "142982f6f",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "142982f72",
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
        "addr": "142982f78",
        "instruction": "nop"
      },
      {
        "addr": "142982f79",
        "instruction": "add rsp, 20h"
      },
      {
        "addr": "142982f7d",
        "instruction": "pop rbx"
      },
      {
        "addr": "142982f7e",
        "instruction": "pop rdi"
      },
      {
        "addr": "142982f7f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142982f80",
        "instruction": "pop r14"
      },
      {
        "addr": "142982f82",
        "instruction": "pop rbp"
      },
      {
        "addr": "142982f83",
        "instruction": "retn"
      },
      {
        "addr": "142982f90",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142982F90"
      },
      {
        "addr": "142982f95",
        "instruction": "push rbp"
      },
      {
        "addr": "142982f96",
        "instruction": "push r14"
      },
      {
        "addr": "142982f98",
        "instruction": "push rsi"
      },
      {
        "addr": "142982f99",
        "instruction": "push rdi"
      },
      {
        "addr": "142982f9a",
        "instruction": "push rbx"
      },
      {
        "addr": "142982f9b",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "142982f9f",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142982fa6",
        "instruction": "lea rcx, [rbp+50h+var_60]"
      },
      {
        "addr": "142982faa",
        "instruction": "call sub_1408AF1B0",
        "refs": [
          {
            "addr": "0x1408af1b0",
            "name": "sub_1408AF1B0"
          }
        ]
      },
      {
        "addr": "142982faf",
        "instruction": "nop"
      },
      {
        "addr": "142982fb0",
        "instruction": "add rsp, 20h"
      },
      {
        "addr": "142982fb4",
        "instruction": "pop rbx"
      },
      {
        "addr": "142982fb5",
        "instruction": "pop rdi"
      },
      {
        "addr": "142982fb6",
        "instruction": "pop rsi"
      },
      {
        "addr": "142982fb7",
        "instruction": "pop r14"
      },
      {
        "addr": "142982fb9",
        "instruction": "pop rbp"
      },
      {
        "addr": "142982fba",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_A8",
        "offset": "0x28",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_98",
        "offset": "0x38",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_88",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x70",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_40",
        "offset": "0x90",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2A",
        "offset": "0xa6",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_29",
        "offset": "0xa7",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_28",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xe8",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 224,
  "total_instructions": 224,
  "cursor": {
    "done": true
  }
}
```
