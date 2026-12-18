# NetherNet assembly 0x142974550 offset 480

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
        "addr": "142974e97",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "142974e9a",
        "instruction": "call sub_1408D3000",
        "refs": [
          {
            "addr": "0x1408d3000",
            "name": "sub_1408D3000"
          }
        ]
      },
      {
        "addr": "142974e9f",
        "instruction": "nop"
      },
      {
        "addr": "142974ea0",
        "instruction": "jmp short loc_142974ED9",
        "label": "loc_142974EA0",
        "refs": [
          {
            "addr": "0x142974ed9",
            "name": "loc_142974ED9"
          }
        ]
      },
      {
        "addr": "142974eb0",
        "instruction": "mov rdi, r13",
        "label": "loc_142974EB0"
      },
      {
        "addr": "142974eb3",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142974eb7",
        "instruction": "jb short loc_142974EC0",
        "refs": [
          {
            "addr": "0x142974ec0",
            "name": "loc_142974EC0"
          }
        ]
      },
      {
        "addr": "142974eb9",
        "instruction": "mov rdi, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142974ec0",
        "instruction": "mov [rbp+3A0h+var_200], rsi",
        "label": "loc_142974EC0"
      },
      {
        "addr": "142974ec7",
        "instruction": "mov rcx, rdi; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142974eca",
        "instruction": "mov rdx, r9; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142974ecd",
        "instruction": "mov r8, rsi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142974ed0",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "142974ed5",
        "instruction": "mov byte ptr [rdi+rsi], 0"
      },
      {
        "addr": "142974ed9",
        "instruction": "lea r9, [r15+20h]",
        "label": "loc_142974ED9"
      },
      {
        "addr": "142974edd",
        "instruction": "lea rax, [rbp+3A0h+var_1D8]"
      },
      {
        "addr": "142974ee4",
        "instruction": "cmp rax, r9"
      },
      {
        "addr": "142974ee7",
        "instruction": "jz short loc_142974F4D",
        "refs": [
          {
            "addr": "0x142974f4d",
            "name": "loc_142974F4D"
          }
        ]
      },
      {
        "addr": "142974ee9",
        "instruction": "cmp qword ptr [r15+38h], 10h"
      },
      {
        "addr": "142974eee",
        "instruction": "jb short loc_142974EF4",
        "refs": [
          {
            "addr": "0x142974ef4",
            "name": "loc_142974EF4"
          }
        ]
      },
      {
        "addr": "142974ef0",
        "instruction": "mov r9, [r15+20h]"
      },
      {
        "addr": "142974ef4",
        "instruction": "mov rsi, [r15+30h]",
        "label": "loc_142974EF4"
      },
      {
        "addr": "142974ef8",
        "instruction": "mov rax, [rbp+3A0h+var_1C0]"
      },
      {
        "addr": "142974eff",
        "instruction": "cmp rsi, rax"
      },
      {
        "addr": "142974f02",
        "instruction": "jbe short loc_142974F20",
        "refs": [
          {
            "addr": "0x142974f20",
            "name": "loc_142974F20"
          }
        ]
      },
      {
        "addr": "142974f04",
        "instruction": "lea rcx, [rbp+3A0h+var_1D8]",
        "label": "loc_142974F04"
      },
      {
        "addr": "142974f0b",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "142974f0e",
        "instruction": "call sub_1408D3000",
        "refs": [
          {
            "addr": "0x1408d3000",
            "name": "sub_1408D3000"
          }
        ]
      },
      {
        "addr": "142974f13",
        "instruction": "nop"
      },
      {
        "addr": "142974f14",
        "instruction": "jmp short loc_142974F4D",
        "label": "loc_142974F14",
        "refs": [
          {
            "addr": "0x142974f4d",
            "name": "loc_142974F4D"
          }
        ]
      },
      {
        "addr": "142974f20",
        "instruction": "lea rdi, [rbp+3A0h+var_1D8]",
        "label": "loc_142974F20"
      },
      {
        "addr": "142974f27",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142974f2b",
        "instruction": "jb short loc_142974F34",
        "refs": [
          {
            "addr": "0x142974f34",
            "name": "loc_142974F34"
          }
        ]
      },
      {
        "addr": "142974f2d",
        "instruction": "mov rdi, [rbp+3A0h+var_1D8]"
      },
      {
        "addr": "142974f34",
        "instruction": "mov [rbp+3A0h+var_1C8], rsi",
        "label": "loc_142974F34"
      },
      {
        "addr": "142974f3b",
        "instruction": "mov rcx, rdi; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142974f3e",
        "instruction": "mov rdx, r9; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142974f41",
        "instruction": "mov r8, rsi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142974f44",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "142974f49",
        "instruction": "mov byte ptr [rdi+rsi], 0"
      },
      {
        "addr": "142974f4d",
        "instruction": "lea r9, [r15+40h]",
        "label": "loc_142974F4D"
      },
      {
        "addr": "142974f51",
        "instruction": "lea rax, [rbp+3A0h+var_1B8]"
      },
      {
        "addr": "142974f58",
        "instruction": "cmp rax, r9"
      },
      {
        "addr": "142974f5b",
        "instruction": "jz short loc_142974FBD",
        "refs": [
          {
            "addr": "0x142974fbd",
            "name": "loc_142974FBD"
          }
        ]
      },
      {
        "addr": "142974f5d",
        "instruction": "cmp qword ptr [r15+58h], 10h"
      },
      {
        "addr": "142974f62",
        "instruction": "jb short loc_142974F68",
        "refs": [
          {
            "addr": "0x142974f68",
            "name": "loc_142974F68"
          }
        ]
      },
      {
        "addr": "142974f64",
        "instruction": "mov r9, [r15+40h]"
      },
      {
        "addr": "142974f68",
        "instruction": "mov rsi, [r15+50h]",
        "label": "loc_142974F68"
      },
      {
        "addr": "142974f6c",
        "instruction": "mov rax, [rbp+3A0h+var_1A0]"
      },
      {
        "addr": "142974f73",
        "instruction": "cmp rsi, rax"
      },
      {
        "addr": "142974f76",
        "instruction": "jbe short loc_142974F90",
        "refs": [
          {
            "addr": "0x142974f90",
            "name": "loc_142974F90"
          }
        ]
      },
      {
        "addr": "142974f78",
        "instruction": "lea rcx, [rbp+3A0h+var_1B8]",
        "label": "loc_142974F78"
      },
      {
        "addr": "142974f7f",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "142974f82",
        "instruction": "call sub_1408D3000",
        "refs": [
          {
            "addr": "0x1408d3000",
            "name": "sub_1408D3000"
          }
        ]
      },
      {
        "addr": "142974f87",
        "instruction": "nop"
      },
      {
        "addr": "142974f88",
        "instruction": "jmp short loc_142974FBD",
        "label": "loc_142974F88",
        "refs": [
          {
            "addr": "0x142974fbd",
            "name": "loc_142974FBD"
          }
        ]
      },
      {
        "addr": "142974f90",
        "instruction": "lea rdi, [rbp+3A0h+var_1B8]",
        "label": "loc_142974F90"
      },
      {
        "addr": "142974f97",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142974f9b",
        "instruction": "jb short loc_142974FA4",
        "refs": [
          {
            "addr": "0x142974fa4",
            "name": "loc_142974FA4"
          }
        ]
      },
      {
        "addr": "142974f9d",
        "instruction": "mov rdi, [rbp+3A0h+var_1B8]"
      },
      {
        "addr": "142974fa4",
        "instruction": "mov [rbp+3A0h+var_1A8], rsi",
        "label": "loc_142974FA4"
      },
      {
        "addr": "142974fab",
        "instruction": "mov rcx, rdi; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142974fae",
        "instruction": "mov rdx, r9; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142974fb1",
        "instruction": "mov r8, rsi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142974fb4",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "142974fb9",
        "instruction": "mov byte ptr [rdi+rsi], 0"
      },
      {
        "addr": "142974fbd",
        "instruction": "mov r15, [rbp+3A0h+var_3D0]",
        "label": "loc_142974FBD"
      },
      {
        "addr": "142974fc1",
        "instruction": "cmp r15, [rbp+3A0h+var_3C8]"
      },
      {
        "addr": "142974fc5",
        "instruction": "jz short loc_142974FF0",
        "refs": [
          {
            "addr": "0x142974ff0",
            "name": "loc_142974FF0"
          }
        ]
      },
      {
        "addr": "142974fc7",
        "instruction": "mov rcx, r15",
        "label": "loc_142974FC7"
      },
      {
        "addr": "142974fca",
        "instruction": "mov rdx, r13"
      },
      {
        "addr": "142974fcd",
        "instruction": "call sub_140078550",
        "refs": [
          {
            "addr": "0x140078550",
            "name": "sub_140078550"
          }
        ]
      },
      {
        "addr": "142974fd2",
        "instruction": "nop"
      },
      {
        "addr": "142974fd3",
        "instruction": "add [rbp+3A0h+var_3D0], 0D0h"
      },
      {
        "addr": "142974fdb",
        "instruction": "mov r14, [rbp+3A0h+var_68]"
      },
      {
        "addr": "142974fe2",
        "instruction": "jmp loc_142974E3F",
        "refs": [
          {
            "addr": "0x142974e3f",
            "name": "loc_142974E3F"
          }
        ]
      },
      {
        "addr": "142974ff0",
        "instruction": "mov rbx, r15",
        "label": "loc_142974FF0"
      },
      {
        "addr": "142974ff3",
        "instruction": "sub rbx, [rbp+3A0h+var_3D8]"
      },
      {
        "addr": "142974ff7",
        "instruction": "mov rax, rbx"
      },
      {
        "addr": "142974ffa",
        "instruction": "sar rax, 4"
      },
      {
        "addr": "142974ffe",
        "instruction": "mov rcx, 4EC4EC4EC4EC4EC5h"
      },
      {
        "addr": "142975008",
        "instruction": "imul rax, rcx"
      },
      {
        "addr": "14297500c",
        "instruction": "lea r8, [rax+1]"
      },
      {
        "addr": "142975010",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "142975013",
        "instruction": "shr r14, 1"
      },
      {
        "addr": "142975016",
        "instruction": "mov rdx, 13B13B13B13B13Bh"
      },
      {
        "addr": "142975020",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "142975023",
        "instruction": "sub rcx, r14"
      },
      {
        "addr": "142975026",
        "instruction": "add r14, rax"
      },
      {
        "addr": "142975029",
        "instruction": "cmp r14, r8"
      },
      {
        "addr": "14297502c",
        "instruction": "cmovbe r14, r8"
      },
      {
        "addr": "142975030",
        "instruction": "cmp rax, rcx"
      },
      {
        "addr": "142975033",
        "instruction": "cmova r14, rdx"
      },
      {
        "addr": "142975037",
        "instruction": "mov rax, 13B13B13B13B13Ch"
      },
      {
        "addr": "142975041",
        "instruction": "cmp r14, rax"
      },
      {
        "addr": "142975044",
        "instruction": "jnb loc_142975E24",
        "refs": [
          {
            "addr": "0x142975e24",
            "name": "loc_142975E24"
          }
        ]
      },
      {
        "addr": "14297504a",
        "instruction": "imul rdx, r14, 0D0h"
      },
      {
        "addr": "142975051",
        "instruction": "test r14, r14"
      },
      {
        "addr": "142975054",
        "instruction": "mov [rbp+3A0h+var_90], rdx"
      },
      {
        "addr": "14297505b",
        "instruction": "mov [rbp+3A0h+var_108], r8"
      },
      {
        "addr": "142975062",
        "instruction": "jz short loc_1429750E0",
        "refs": [
          {
            "addr": "0x1429750e0",
            "name": "loc_1429750E0"
          }
        ]
      },
      {
        "addr": "142975064",
        "instruction": "cmp r14, 14h"
      },
      {
        "addr": "142975068",
        "instruction": "jb short loc_1429750B9",
        "refs": [
          {
            "addr": "0x1429750b9",
            "name": "loc_1429750B9"
          }
        ]
      },
      {
        "addr": "14297506a",
        "instruction": "mov rax, 13B13B13B13B13Bh"
      },
      {
        "addr": "142975074",
        "instruction": "cmp r14, rax"
      },
      {
        "addr": "142975077",
        "instruction": "jz loc_142975E44",
        "refs": [
          {
            "addr": "0x142975e44",
            "name": "loc_142975E44"
          }
        ]
      },
      {
        "addr": "14297507d",
        "instruction": "add rdx, 27h ; '''"
      },
      {
        "addr": "142975081",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142975088",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14297508b",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14297508f",
        "instruction": "mov rdi, rdx"
      },
      {
        "addr": "142975092",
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
        "addr": "142975098",
        "instruction": "nop"
      },
      {
        "addr": "142975099",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "14297509c",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297509f",
        "instruction": "jz loc_1429752A6",
        "refs": [
          {
            "addr": "0x1429752a6",
            "name": "loc_1429752A6"
          }
        ]
      },
      {
        "addr": "1429750a5",
        "instruction": "mov rax, rsi",
        "label": "loc_1429750A5"
      },
      {
        "addr": "1429750a8",
        "instruction": "add rsi, 27h ; '''"
      },
      {
        "addr": "1429750ac",
        "instruction": "and rsi, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "1429750b0",
        "instruction": "mov [rsi-8], rax"
      },
      {
        "addr": "1429750b4",
        "instruction": "mov rax, rsi"
      },
      {
        "addr": "1429750b7",
        "instruction": "jmp short loc_1429750E2",
        "refs": [
          {
            "addr": "0x1429750e2",
            "name": "loc_1429750E2"
          }
        ]
      },
      {
        "addr": "1429750b9",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "label": "loc_1429750B9",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429750c0",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429750c3",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429750c7",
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
        "addr": "1429750cd",
        "instruction": "nop"
      },
      {
        "addr": "1429750ce",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429750d1",
        "instruction": "jnz short loc_1429750E2",
        "refs": [
          {
            "addr": "0x1429750e2",
            "name": "loc_1429750E2"
          }
        ]
      },
      {
        "addr": "1429750d3",
        "instruction": "mov rcx, [rbp+3A0h+var_90]"
      },
      {
        "addr": "1429750da",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429750df",
        "instruction": "nop"
      },
      {
        "addr": "1429750e0",
        "instruction": "xor eax, eax",
        "label": "loc_1429750E0"
      },
      {
        "addr": "1429750e2",
        "instruction": "mov rcx, rax",
        "label": "loc_1429750E2"
      },
      {
        "addr": "1429750e5",
        "instruction": "lea rsi, [rax+rbx]"
      },
      {
        "addr": "1429750e9",
        "instruction": "lea rdx, [rax+rbx]"
      },
      {
        "addr": "1429750ed",
        "instruction": "add rdx, 0D0h"
      },
      {
        "addr": "1429750f4",
        "instruction": "lea rax, [rbp+3A0h+var_3D8]"
      },
      {
        "addr": "1429750f8",
        "instruction": "mov [rbp+3A0h+var_B8], rax"
      },
      {
        "addr": "1429750ff",
        "instruction": "mov [rbp+3A0h+var_70], rcx"
      },
      {
        "addr": "142975106",
        "instruction": "mov qword ptr [rbp+3A0h+var_B0], rcx"
      },
      {
        "addr": "14297510d",
        "instruction": "mov qword ptr [rbp+3A0h+var_B0+8], r14"
      },
      {
        "addr": "142975114",
        "instruction": "mov r14, rdx"
      },
      {
        "addr": "142975117",
        "instruction": "mov [rbp+3A0h+var_A0], rdx"
      },
      {
        "addr": "14297511e",
        "instruction": "mov [rbp+3A0h+var_98], rdx"
      },
      {
        "addr": "142975125",
        "instruction": "mov rcx, rsi",
        "label": "loc_142975125"
      },
      {
        "addr": "142975128",
        "instruction": "mov rdx, r13"
      },
      {
        "addr": "14297512b",
        "instruction": "call sub_140078550",
        "refs": [
          {
            "addr": "0x140078550",
            "name": "sub_140078550"
          }
        ]
      },
      {
        "addr": "142975130",
        "instruction": "nop"
      },
      {
        "addr": "142975131",
        "instruction": "mov [rbp+3A0h+var_A0], rsi"
      },
      {
        "addr": "142975138",
        "instruction": "mov rsi, [rbp+3A0h+var_3D8]"
      },
      {
        "addr": "14297513c",
        "instruction": "mov rbx, [rbp+3A0h+var_3D0]"
      },
      {
        "addr": "142975140",
        "instruction": "cmp r15, rbx"
      },
      {
        "addr": "142975143",
        "instruction": "jz loc_1429751EE",
        "refs": [
          {
            "addr": "0x1429751ee",
            "name": "loc_1429751EE"
          }
        ]
      },
      {
        "addr": "142975149",
        "instruction": "cmp rsi, r15"
      },
      {
        "addr": "14297514c",
        "instruction": "jz short loc_14297518C",
        "refs": [
          {
            "addr": "0x14297518c",
            "name": "loc_14297518C"
          }
        ]
      },
      {
        "addr": "14297514e",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "142975150",
        "instruction": "mov [rbp+3A0h+var_60], rcx",
        "label": "loc_142975150"
      },
      {
        "addr": "142975157",
        "instruction": "lea rdx, [rsi+rcx]"
      },
      {
        "addr": "14297515b",
        "instruction": "mov rax, [rbp+3A0h+var_70]"
      },
      {
        "addr": "142975162",
        "instruction": "add rcx, rax"
      },
      {
        "addr": "142975165",
        "instruction": "call sub_140078550",
        "label": "loc_142975165",
        "refs": [
          {
            "addr": "0x140078550",
            "name": "sub_140078550"
          }
        ]
      },
      {
        "addr": "14297516a",
        "instruction": "nop"
      },
      {
        "addr": "14297516b",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975172",
        "instruction": "lea rax, [rsi+rcx]"
      },
      {
        "addr": "142975176",
        "instruction": "add rax, 0D0h"
      },
      {
        "addr": "14297517c",
        "instruction": "add rcx, 0D0h"
      },
      {
        "addr": "142975183",
        "instruction": "cmp rax, r15"
      },
      {
        "addr": "142975186",
        "instruction": "jnz short loc_142975150",
        "refs": [
          {
            "addr": "0x142975150",
            "name": "loc_142975150"
          }
        ]
      },
      {
        "addr": "142975188",
        "instruction": "mov rbx, [rbp+3A0h+var_3D0]"
      },
      {
        "addr": "14297518c",
        "instruction": "mov rax, [rbp+3A0h+var_70]",
        "label": "loc_14297518C"
      },
      {
        "addr": "142975193",
        "instruction": "mov [rbp+3A0h+var_A0], rax"
      },
      {
        "addr": "14297519a",
        "instruction": "cmp r15, rbx"
      },
      {
        "addr": "14297519d",
        "instruction": "jz loc_142975238",
        "refs": [
          {
            "addr": "0x142975238",
            "name": "loc_142975238"
          }
        ]
      },
      {
        "addr": "1429751a3",
        "instruction": "xor eax, eax"
      },
      {
        "addr": "1429751a5",
        "instruction": "mov [rbp+3A0h+var_80], r14"
      },
      {
        "addr": "1429751ac",
        "instruction": "nop dword ptr [rax+00h]"
      },
      {
        "addr": "1429751b0",
        "instruction": "lea rdx, [r15+rax]",
        "label": "loc_1429751B0"
      },
      {
        "addr": "1429751b4",
        "instruction": "mov [rbp+3A0h+var_60], rax"
      },
      {
        "addr": "1429751bb",
        "instruction": "lea rcx, [r14+rax]"
      },
      {
        "addr": "1429751bf",
        "instruction": "call sub_140078550",
        "label": "loc_1429751BF",
        "refs": [
          {
            "addr": "0x140078550",
            "name": "sub_140078550"
          }
        ]
      },
      {
        "addr": "1429751c4",
        "instruction": "nop"
      },
      {
        "addr": "1429751c5",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "1429751cc",
        "instruction": "lea rax, [r15+rcx]"
      },
      {
        "addr": "1429751d0",
        "instruction": "add rax, 0D0h"
      },
      {
        "addr": "1429751d6",
        "instruction": "add rcx, 0D0h"
      },
      {
        "addr": "1429751dd",
        "instruction": "cmp rax, rbx"
      },
      {
        "addr": "1429751e0",
        "instruction": "mov r14, [rbp+3A0h+var_80]"
      },
      {
        "addr": "1429751e7",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "1429751ea",
        "instruction": "jnz short loc_1429751B0",
        "refs": [
          {
            "addr": "0x1429751b0",
            "name": "loc_1429751B0"
          }
        ]
      },
      {
        "addr": "1429751ec",
        "instruction": "jmp short loc_142975238",
        "refs": [
          {
            "addr": "0x142975238",
            "name": "loc_142975238"
          }
        ]
      },
      {
        "addr": "1429751ee",
        "instruction": "cmp rsi, r15",
        "label": "loc_1429751EE"
      },
      {
        "addr": "1429751f1",
        "instruction": "jz short loc_14297523C",
        "refs": [
          {
            "addr": "0x14297523c",
            "name": "loc_14297523C"
          }
        ]
      },
      {
        "addr": "1429751f3",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "1429751f5",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "142975200",
        "instruction": "mov [rbp+3A0h+var_60], rcx",
        "label": "loc_142975200"
      },
      {
        "addr": "142975207",
        "instruction": "lea rdx, [rsi+rcx]"
      },
      {
        "addr": "14297520b",
        "instruction": "mov rax, [rbp+3A0h+var_70]"
      },
      {
        "addr": "142975212",
        "instruction": "add rcx, rax"
      },
      {
        "addr": "142975215",
        "instruction": "call sub_140078550",
        "label": "loc_142975215",
        "refs": [
          {
            "addr": "0x140078550",
            "name": "sub_140078550"
          }
        ]
      },
      {
        "addr": "14297521a",
        "instruction": "nop"
      },
      {
        "addr": "14297521b",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975222",
        "instruction": "lea rax, [rsi+rcx]"
      },
      {
        "addr": "142975226",
        "instruction": "add rax, 0D0h"
      },
      {
        "addr": "14297522c",
        "instruction": "add rcx, 0D0h"
      },
      {
        "addr": "142975233",
        "instruction": "cmp rax, r15"
      },
      {
        "addr": "142975236",
        "instruction": "jnz short loc_142975200",
        "refs": [
          {
            "addr": "0x142975200",
            "name": "loc_142975200"
          }
        ]
      },
      {
        "addr": "142975238",
        "instruction": "mov rsi, [rbp+3A0h+var_3D8]",
        "label": "loc_142975238"
      },
      {
        "addr": "14297523c",
        "instruction": "mov qword ptr [rbp+3A0h+var_B0], 0",
        "label": "loc_14297523C"
      },
      {
        "addr": "142975247",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "14297524a",
        "instruction": "mov r14, [rbp+3A0h+var_68]"
      },
      {
        "addr": "142975251",
        "instruction": "jz loc_142974E14",
        "refs": [
          {
            "addr": "0x142974e14",
            "name": "loc_142974E14"
          }
        ]
      },
      {
        "addr": "142975257",
        "instruction": "mov rbx, [rbp+3A0h+var_3D0]"
      },
      {
        "addr": "14297525b",
        "instruction": "cmp rsi, rbx"
      },
      {
        "addr": "14297525e",
        "instruction": "jz short loc_142975278",
        "refs": [
          {
            "addr": "0x142975278",
            "name": "loc_142975278"
          }
        ]
      },
      {
        "addr": "142975260",
        "instruction": "mov rcx, rsi",
        "label": "loc_142975260"
      },
      {
        "addr": "142975263",
        "instruction": "call sub_140078AD0",
        "refs": [
          {
            "addr": "0x140078ad0",
            "name": "sub_140078AD0"
          }
        ]
      },
      {
        "addr": "142975268",
        "instruction": "add rsi, 0D0h"
      },
      {
        "addr": "14297526f",
        "instruction": "cmp rsi, rbx"
      },
      {
        "addr": "142975272",
        "instruction": "jnz short loc_142975260",
        "refs": [
          {
            "addr": "0x142975260",
            "name": "loc_142975260"
          }
        ]
      },
      {
        "addr": "142975274",
        "instruction": "mov rsi, [rbp+3A0h+var_3D8]"
      },
      {
        "addr": "142975278",
        "instruction": "mov rdx, [rbp+3A0h+var_3C8]",
        "label": "loc_142975278"
      },
      {
        "addr": "14297527c",
        "instruction": "sub rdx, rsi"
      },
      {
        "addr": "14297527f",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142975286",
        "instruction": "jb loc_142974E0C",
        "refs": [
          {
            "addr": "0x142974e0c",
            "name": "loc_142974E0C"
          }
        ]
      },
      {
        "addr": "14297528c",
        "instruction": "mov rax, [rsi-8]"
      },
      {
        "addr": "142975290",
        "instruction": "add rsi, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142975294",
        "instruction": "sub rsi, rax"
      },
      {
        "addr": "142975297",
        "instruction": "cmp rsi, 20h ; ' '"
      },
      {
        "addr": "14297529b",
        "instruction": "jb loc_142974E05",
        "refs": [
          {
            "addr": "0x142974e05",
            "name": "loc_142974E05"
          }
        ]
      },
      {
        "addr": "1429752a1",
        "instruction": "jmp loc_142975E2A",
        "refs": [
          {
            "addr": "0x142975e2a",
            "name": "loc_142975E2A"
          }
        ]
      },
      {
        "addr": "1429752a6",
        "instruction": "mov rcx, rdi",
        "label": "loc_1429752A6"
      },
      {
        "addr": "1429752a9",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429752ae",
        "instruction": "nop"
      },
      {
        "addr": "1429752af",
        "instruction": "jmp loc_1429750A5",
        "refs": [
          {
            "addr": "0x1429750a5",
            "name": "loc_1429750A5"
          }
        ]
      },
      {
        "addr": "1429752b4",
        "instruction": "lea rdx, [rbp+3A0h+var_3D8]",
        "label": "loc_1429752B4"
      },
      {
        "addr": "1429752b8",
        "instruction": "mov rcx, [rbp+3A0h+var_218]"
      },
      {
        "addr": "1429752bf",
        "instruction": "call sub_142976650",
        "refs": [
          {
            "addr": "0x142976650",
            "name": "sub_142976650"
          }
        ]
      },
      {
        "addr": "1429752c4",
        "instruction": "nop"
      },
      {
        "addr": "1429752c5",
        "instruction": "mov rax, [rbp+3A0h+var_68]"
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
    "next": 720
  }
}
```
