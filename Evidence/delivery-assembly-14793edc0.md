# Complete provider constructor assembly

Windows Client 26.70.i64; session ab1c78d6; AMD64. Page lengths, advancing cursors and done checked. Supersedes bounded prefix for complete instruction coverage.

```json
{
  "addr": "0x14793EDC0",
  "pages": [
    {
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "14793edc0",
            "instruction": "push rbp",
            "label": "sub_14793EDC0"
          },
          {
            "addr": "14793edc1",
            "instruction": "push r15"
          },
          {
            "addr": "14793edc3",
            "instruction": "push r14"
          },
          {
            "addr": "14793edc5",
            "instruction": "push r13"
          },
          {
            "addr": "14793edc7",
            "instruction": "push r12"
          },
          {
            "addr": "14793edc9",
            "instruction": "push rsi"
          },
          {
            "addr": "14793edca",
            "instruction": "push rdi"
          },
          {
            "addr": "14793edcb",
            "instruction": "push rbx"
          },
          {
            "addr": "14793edcc",
            "instruction": "sub rsp, 7B8h"
          },
          {
            "addr": "14793edd3",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "14793eddb",
            "instruction": "movaps [rbp+770h+var_50], xmm6"
          },
          {
            "addr": "14793ede2",
            "instruction": "mov [rbp+770h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "14793eded",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "14793edf0",
            "instruction": "mov r13, rcx"
          },
          {
            "addr": "14793edf3",
            "instruction": "lea r12, off_150270BF0",
            "refs": [
              {
                "addr": "0x150270bf0",
                "name": "off_150270BF0"
              }
            ]
          },
          {
            "addr": "14793edfa",
            "instruction": "mov [rcx], r12"
          },
          {
            "addr": "14793edfd",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793ee04",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793ee07",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793ee0b",
            "instruction": "mov edx, 18h"
          },
          {
            "addr": "14793ee10",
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
            "addr": "14793ee16",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793ee19",
            "instruction": "jz loc_1479410E8",
            "refs": [
              {
                "addr": "0x1479410e8",
                "name": "loc_1479410E8"
              }
            ]
          },
          {
            "addr": "14793ee1f",
            "instruction": "mov r14, 100000001h",
            "label": "loc_14793EE1F"
          },
          {
            "addr": "14793ee29",
            "instruction": "mov [rax+8], r14"
          },
          {
            "addr": "14793ee2d",
            "instruction": "lea r15, off_150270C00",
            "refs": [
              {
                "addr": "0x150270c00",
                "name": "off_150270C00"
              }
            ]
          },
          {
            "addr": "14793ee34",
            "instruction": "mov [rax], r15"
          },
          {
            "addr": "14793ee37",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "14793ee3a",
            "instruction": "add rcx, 10h"
          },
          {
            "addr": "14793ee3e",
            "instruction": "mov byte ptr [rax+10h], 1"
          },
          {
            "addr": "14793ee42",
            "instruction": "mov [r13+8], rcx"
          },
          {
            "addr": "14793ee46",
            "instruction": "mov [r13+10h], rax"
          },
          {
            "addr": "14793ee4a",
            "instruction": "lea rax, off_1505B3FA0",
            "refs": [
              {
                "addr": "0x1505b3fa0",
                "name": "off_1505B3FA0"
              }
            ]
          },
          {
            "addr": "14793ee51",
            "instruction": "mov [r13+0], rax"
          },
          {
            "addr": "14793ee55",
            "instruction": "lea rax, off_1505B4B78",
            "refs": [
              {
                "addr": "0x1505b4b78",
                "name": "off_1505B4B78"
              }
            ]
          },
          {
            "addr": "14793ee5c",
            "instruction": "mov [r13+18h], rax"
          },
          {
            "addr": "14793ee60",
            "instruction": "lea rax, off_15031D600",
            "refs": [
              {
                "addr": "0x15031d600",
                "name": "off_15031D600"
              }
            ]
          },
          {
            "addr": "14793ee67",
            "instruction": "mov [r13+20h], rax"
          },
          {
            "addr": "14793ee6b",
            "instruction": "lea rcx, [r13+38h]; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "14793ee6f",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "14793ee72",
            "instruction": "movups xmmword ptr [r13+40h], xmm6"
          },
          {
            "addr": "14793ee77",
            "instruction": "movups xmmword ptr [r13+50h], xmm6"
          },
          {
            "addr": "14793ee7c",
            "instruction": "movups xmmword ptr [r13+60h], xmm6"
          },
          {
            "addr": "14793ee81",
            "instruction": "movups xmmword ptr [r13+70h], xmm6"
          },
          {
            "addr": "14793ee86",
            "instruction": "mov qword ptr [r13+80h], 0"
          },
          {
            "addr": "14793ee91",
            "instruction": "movups xmmword ptr [r13+28h], xmm6"
          },
          {
            "addr": "14793ee96",
            "instruction": "mov dword ptr [r13+38h], 0"
          },
          {
            "addr": "14793ee9e",
            "instruction": "mov edx, 2; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "14793eea3",
            "instruction": "call _Mtx_init_in_situ",
            "refs": [
              {
                "addr": "0x1500ca900",
                "name": "_Mtx_init_in_situ"
              }
            ]
          },
          {
            "addr": "14793eea8",
            "instruction": "movups xmmword ptr [r13+0A8h], xmm6"
          },
          {
            "addr": "14793eeb0",
            "instruction": "lea rax, off_1505B31B0",
            "refs": [
              {
                "addr": "0x1505b31b0",
                "name": "off_1505B31B0"
              }
            ]
          },
          {
            "addr": "14793eeb7",
            "instruction": "mov [r13+0], rax"
          },
          {
            "addr": "14793eebb",
            "instruction": "lea rax, off_1505B3D88",
            "refs": [
              {
                "addr": "0x1505b3d88",
                "name": "off_1505B3D88"
              }
            ]
          },
          {
            "addr": "14793eec2",
            "instruction": "mov [r13+18h], rax"
          },
          {
            "addr": "14793eec6",
            "instruction": "lea rax, off_1505B3D90",
            "refs": [
              {
                "addr": "0x1505b3d90",
                "name": "off_1505B3D90"
              }
            ]
          },
          {
            "addr": "14793eecd",
            "instruction": "mov [r13+20h], rax"
          },
          {
            "addr": "14793eed1",
            "instruction": "lea rax, off_1505B3DC0",
            "refs": [
              {
                "addr": "0x1505b3dc0",
                "name": "off_1505B3DC0"
              }
            ]
          },
          {
            "addr": "14793eed8",
            "instruction": "mov [r13+88h], rax"
          },
          {
            "addr": "14793eedf",
            "instruction": "lea rax, off_1505B3E10",
            "refs": [
              {
                "addr": "0x1505b3e10",
                "name": "off_1505B3E10"
              }
            ]
          },
          {
            "addr": "14793eee6",
            "instruction": "mov [r13+90h], rax"
          },
          {
            "addr": "14793eeed",
            "instruction": "lea rax, off_1505B3E30",
            "refs": [
              {
                "addr": "0x1505b3e30",
                "name": "off_1505B3E30"
              }
            ]
          },
          {
            "addr": "14793eef4",
            "instruction": "mov [r13+98h], rax"
          },
          {
            "addr": "14793eefb",
            "instruction": "lea rax, off_1505B3E50",
            "refs": [
              {
                "addr": "0x1505b3e50",
                "name": "off_1505B3E50"
              }
            ]
          },
          {
            "addr": "14793ef02",
            "instruction": "mov [r13+0A0h], rax"
          },
          {
            "addr": "14793ef09",
            "instruction": "mov dword ptr [r13+0B8h], 0"
          },
          {
            "addr": "14793ef14",
            "instruction": "lea rdx, [r13+0C0h]"
          },
          {
            "addr": "14793ef1b",
            "instruction": "movups xmmword ptr [r13+0C0h], xmm6"
          },
          {
            "addr": "14793ef23",
            "instruction": "mov rax, [rsi+98h]"
          },
          {
            "addr": "14793ef2a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793ef2d",
            "instruction": "mov [rbp+770h+var_E0], rdx"
          },
          {
            "addr": "14793ef34",
            "instruction": "jz short loc_14793EF4E",
            "refs": [
              {
                "addr": "0x14793ef4e",
                "name": "loc_14793EF4E"
              }
            ]
          },
          {
            "addr": "14793ef36",
            "instruction": "lea rdi, [rsi+98h]"
          },
          {
            "addr": "14793ef3d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793ef40",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ef43",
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
            "addr": "14793ef49",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ef4c",
            "instruction": "jmp short loc_14793EF50",
            "refs": [
              {
                "addr": "0x14793ef50",
                "name": "loc_14793EF50"
              }
            ]
          },
          {
            "addr": "14793ef4e",
            "instruction": "xor eax, eax",
            "label": "loc_14793EF4E"
          },
          {
            "addr": "14793ef50",
            "instruction": "mov qword ptr [rsi+98h], 0",
            "label": "loc_14793EF50"
          },
          {
            "addr": "14793ef5b",
            "instruction": "mov [r13+0C0h], rax"
          },
          {
            "addr": "14793ef62",
            "instruction": "lea rdx, [r13+100h]"
          },
          {
            "addr": "14793ef69",
            "instruction": "movups xmmword ptr [r13+100h], xmm6"
          },
          {
            "addr": "14793ef71",
            "instruction": "mov rax, [rsi+0D8h]"
          },
          {
            "addr": "14793ef78",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793ef7b",
            "instruction": "mov [rbp+770h+var_D8], rdx"
          },
          {
            "addr": "14793ef82",
            "instruction": "jz short loc_14793EF9C",
            "refs": [
              {
                "addr": "0x14793ef9c",
                "name": "loc_14793EF9C"
              }
            ]
          },
          {
            "addr": "14793ef84",
            "instruction": "lea rdi, [rsi+0D8h]"
          },
          {
            "addr": "14793ef8b",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793ef8e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ef91",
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
            "addr": "14793ef97",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ef9a",
            "instruction": "jmp short loc_14793EF9E",
            "refs": [
              {
                "addr": "0x14793ef9e",
                "name": "loc_14793EF9E"
              }
            ]
          },
          {
            "addr": "14793ef9c",
            "instruction": "xor eax, eax",
            "label": "loc_14793EF9C"
          },
          {
            "addr": "14793ef9e",
            "instruction": "mov qword ptr [rsi+0D8h], 0",
            "label": "loc_14793EF9E"
          },
          {
            "addr": "14793efa9",
            "instruction": "mov [r13+100h], rax"
          },
          {
            "addr": "14793efb0",
            "instruction": "lea rdx, [r13+140h]"
          },
          {
            "addr": "14793efb7",
            "instruction": "movups xmmword ptr [r13+140h], xmm6"
          },
          {
            "addr": "14793efbf",
            "instruction": "mov rax, [rsi+118h]"
          },
          {
            "addr": "14793efc6",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793efc9",
            "instruction": "mov [rbp+770h+var_D0], rdx"
          },
          {
            "addr": "14793efd0",
            "instruction": "jz short loc_14793EFEA",
            "refs": [
              {
                "addr": "0x14793efea",
                "name": "loc_14793EFEA"
              }
            ]
          },
          {
            "addr": "14793efd2",
            "instruction": "lea rdi, [rsi+118h]"
          },
          {
            "addr": "14793efd9",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793efdc",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793efdf",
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
            "addr": "14793efe5",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793efe8",
            "instruction": "jmp short loc_14793EFEC",
            "refs": [
              {
                "addr": "0x14793efec",
                "name": "loc_14793EFEC"
              }
            ]
          },
          {
            "addr": "14793efea",
            "instruction": "xor eax, eax",
            "label": "loc_14793EFEA"
          },
          {
            "addr": "14793efec",
            "instruction": "mov qword ptr [rsi+118h], 0",
            "label": "loc_14793EFEC"
          },
          {
            "addr": "14793eff7",
            "instruction": "mov [r13+140h], rax"
          },
          {
            "addr": "14793effe",
            "instruction": "movups xmmword ptr [r13+180h], xmm6"
          },
          {
            "addr": "14793f006",
            "instruction": "mov qword ptr [r13+190h], 0"
          },
          {
            "addr": "14793f011",
            "instruction": "lea rax, [r13+198h]"
          },
          {
            "addr": "14793f018",
            "instruction": "mov [rbp+770h+var_2E0], rax"
          },
          {
            "addr": "14793f01f",
            "instruction": "mov rbx, [rsi+10h]"
          },
          {
            "addr": "14793f023",
            "instruction": "movups xmmword ptr [r13+198h], xmm6"
          },
          {
            "addr": "14793f02b",
            "instruction": "mov qword ptr [r13+1A8h], 0"
          },
          {
            "addr": "14793f036",
            "instruction": "mov rax, [rbx+10h]"
          },
          {
            "addr": "14793f03a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f03d",
            "instruction": "jz short loc_14793F096",
            "refs": [
              {
                "addr": "0x14793f096",
                "name": "loc_14793F096"
              }
            ]
          },
          {
            "addr": "14793f03f",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14793f043",
            "instruction": "mov rdi, [r13+1A0h]"
          },
          {
            "addr": "14793f04a",
            "instruction": "movups xmm0, xmmword ptr [rbx+8]"
          },
          {
            "addr": "14793f04e",
            "instruction": "mov rax, [rbx+8]"
          },
          {
            "addr": "14793f052",
            "instruction": "movups xmmword ptr [r13+198h], xmm0"
          },
          {
            "addr": "14793f05a",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14793f05d",
            "instruction": "jz short loc_14793F0AC",
            "refs": [
              {
                "addr": "0x14793f0ac",
                "name": "loc_14793F0AC"
              }
            ]
          },
          {
            "addr": "14793f05f",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14793f063",
            "instruction": "jnz short loc_14793F08A",
            "refs": [
              {
                "addr": "0x14793f08a",
                "name": "loc_14793F08A"
              }
            ]
          },
          {
            "addr": "14793f065",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793f068",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793f06b",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793f06e",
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
            "addr": "14793f074",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14793f078",
            "instruction": "jnz short loc_14793F08A",
            "refs": [
              {
                "addr": "0x14793f08a",
                "name": "loc_14793F08A"
              }
            ]
          },
          {
            "addr": "14793f07a",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793f07d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f081",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793f084",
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
            "addr": "14793f08a",
            "instruction": "lea rax, [r13+198h]",
            "label": "loc_14793F08A"
          },
          {
            "addr": "14793f091",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793f094",
            "instruction": "jmp short loc_14793F0AC",
            "refs": [
              {
                "addr": "0x14793f0ac",
                "name": "loc_14793F0AC"
              }
            ]
          },
          {
            "addr": "14793f096",
            "instruction": "mov rax, [rbx+8]",
            "label": "loc_14793F096"
          },
          {
            "addr": "14793f09a",
            "instruction": "mov [r13+198h], rax"
          },
          {
            "addr": "14793f0a1",
            "instruction": "mov qword ptr [r13+1A0h], 0"
          },
          {
            "addr": "14793f0ac",
            "instruction": "test rax, rax",
            "label": "loc_14793F0AC"
          },
          {
            "addr": "14793f0af",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "14793f0b5",
            "instruction": "mov [r13+1A8h], rbx"
          },
          {
            "addr": "14793f0bc",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14793f0bf",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "14793f0c5",
            "instruction": "mov rax, [rsi+18h]"
          },
          {
            "addr": "14793f0c9",
            "instruction": "mov [r13+1B0h], rax"
          },
          {
            "addr": "14793f0d0",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793f0d3",
            "instruction": "movups xmmword ptr [r13+1B8h], xmm0"
          },
          {
            "addr": "14793f0db",
            "instruction": "mov rax, [rsi+28h]"
          },
          {
            "addr": "14793f0df",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f0e2",
            "instruction": "jz short loc_14793F0EE",
            "refs": [
              {
                "addr": "0x14793f0ee",
                "name": "loc_14793F0EE"
              }
            ]
          },
          {
            "addr": "14793f0e4",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14793f0e8",
            "instruction": "mov rax, [rsi+28h]"
          },
          {
            "addr": "14793f0ec",
            "instruction": "jmp short loc_14793F0F0",
            "refs": [
              {
                "addr": "0x14793f0f0",
                "name": "loc_14793F0F0"
              }
            ]
          },
          {
            "addr": "14793f0ee",
            "instruction": "xor eax, eax",
            "label": "loc_14793F0EE"
          },
          {
            "addr": "14793f0f0",
            "instruction": "mov rcx, [rsi+20h]",
            "label": "loc_14793F0F0"
          },
          {
            "addr": "14793f0f4",
            "instruction": "mov [r13+1B8h], rcx"
          },
          {
            "addr": "14793f0fb",
            "instruction": "mov [r13+1C0h], rax"
          },
          {
            "addr": "14793f102",
            "instruction": "mov rax, [rsi+30h]"
          },
          {
            "addr": "14793f106",
            "instruction": "mov [r13+1C8h], rax"
          },
          {
            "addr": "14793f10d",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14793f110",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "14793f116",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "14793f119",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "14793f11f",
            "instruction": "lea rax, [r13+20h]"
          },
          {
            "addr": "14793f123",
            "instruction": "mov [rbp+770h+var_2D8], rax"
          },
          {
            "addr": "14793f12a",
            "instruction": "lea rax, [r13+180h]"
          },
          {
            "addr": "14793f131",
            "instruction": "mov [rbp+770h+var_2D0], rax"
          },
          {
            "addr": "14793f138",
            "instruction": "lea rax, [r13+1B8h]"
          },
          {
            "addr": "14793f13f",
            "instruction": "mov [rbp+770h+var_2C8], rax"
          },
          {
            "addr": "14793f146",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14793f149",
            "instruction": "mov [r13+1D0h], rax"
          },
          {
            "addr": "14793f150",
            "instruction": "mov rax, [rsi+8]"
          },
          {
            "addr": "14793f154",
            "instruction": "mov [r13+1D8h], rax"
          },
          {
            "addr": "14793f15b",
            "instruction": "mov qword ptr [r13+1E0h], 0"
          },
          {
            "addr": "14793f166",
            "instruction": "mov byte ptr [r13+1E8h], 0"
          },
          {
            "addr": "14793f16e",
            "instruction": "lea rax, [r13+1F0h]"
          },
          {
            "addr": "14793f175",
            "instruction": "mov [rbp+770h+var_2C0], rax"
          },
          {
            "addr": "14793f17c",
            "instruction": "lea rax, [r13+1F8h]"
          },
          {
            "addr": "14793f183",
            "instruction": "mov [rbp+770h+var_2B8], rax"
          },
          {
            "addr": "14793f18a",
            "instruction": "lea rax, [r13+210h]"
          },
          {
            "addr": "14793f191",
            "instruction": "mov [rbp+770h+var_2B0], rax"
          },
          {
            "addr": "14793f198",
            "instruction": "movups xmmword ptr [r13+1F0h], xmm0"
          },
          {
            "addr": "14793f1a0",
            "instruction": "movups xmmword ptr [r13+200h], xmm0"
          },
          {
            "addr": "14793f1a8",
            "instruction": "mov [rbp+770h+var_60], r13"
          },
          {
            "addr": "14793f1af",
            "instruction": "mov qword ptr [r13+210h], 0"
          },
          {
            "addr": "14793f1ba",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793f1c1",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f1c4",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f1c8",
            "instruction": "mov edx, 0A0h",
            "label": "loc_14793F1C8"
          },
          {
            "addr": "14793f1cd",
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
            "addr": "14793f1d3",
            "instruction": "nop"
          },
          {
            "addr": "14793f1d4",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793f1d7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f1da",
            "instruction": "jz loc_1479410FD",
            "refs": [
              {
                "addr": "0x1479410fd",
                "name": "loc_1479410FD"
              }
            ]
          },
          {
            "addr": "14793f1e0",
            "instruction": "lea rax, off_15032E180",
            "label": "loc_14793F1E0",
            "refs": [
              {
                "addr": "0x15032e180",
                "name": "off_15032E180"
              }
            ]
          },
          {
            "addr": "14793f1e7",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "14793f1ea",
            "instruction": "mov byte ptr [rdi+8], 0"
          },
          {
            "addr": "14793f1ee",
            "instruction": "and byte ptr [rdi+9], 0F8h"
          },
          {
            "addr": "14793f1f2",
            "instruction": "mov dword ptr [rdi+0Ch], 0"
          },
          {
            "addr": "14793f1f9",
            "instruction": "mov qword ptr [rdi+48h], 0"
          },
          {
            "addr": "14793f201",
            "instruction": "mov qword ptr [rdi+88h], 0"
          },
          {
            "addr": "14793f20c",
            "instruction": "mov rcx, [rbp+770h+var_60]"
          },
          {
            "addr": "14793f213",
            "instruction": "mov [rdi+90h], rcx"
          },
          {
            "addr": "14793f21a",
            "instruction": "mov word ptr [rdi+98h], 0"
          },
          {
            "addr": "14793f223",
            "instruction": "mov dword ptr [rdi+9Ch], 0"
          },
          {
            "addr": "14793f22d",
            "instruction": "mov [rcx+218h], rdi"
          },
          {
            "addr": "14793f234",
            "instruction": "lea rax, [rcx+220h]"
          },
          {
            "addr": "14793f23b",
            "instruction": "mov [rbp+770h+var_2A8], rax"
          },
          {
            "addr": "14793f242",
            "instruction": "lea rax, [rcx+228h]"
          },
          {
            "addr": "14793f249",
            "instruction": "mov [rbp+770h+var_2A0], rax"
          },
          {
            "addr": "14793f250",
            "instruction": "lea rax, [rcx+240h]"
          },
          {
            "addr": "14793f257",
            "instruction": "mov [rbp+770h+var_298], rax"
          },
          {
            "addr": "14793f25e",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793f261",
            "instruction": "movups xmmword ptr [rcx+220h], xmm0"
          },
          {
            "addr": "14793f268",
            "instruction": "movups xmmword ptr [rcx+230h], xmm0"
          },
          {
            "addr": "14793f26f",
            "instruction": "movups xmmword ptr [rcx+240h], xmm0"
          },
          {
            "addr": "14793f276",
            "instruction": "mov qword ptr [rcx+250h], 0"
          },
          {
            "addr": "14793f281",
            "instruction": "mov dword ptr [rcx+258h], 0FFFFFFFFh"
          },
          {
            "addr": "14793f28b",
            "instruction": "movups xmmword ptr [rcx+260h], xmm0"
          },
          {
            "addr": "14793f292",
            "instruction": "mov dword ptr [rcx+270h], 0FFFFFFFFh"
          },
          {
            "addr": "14793f29c",
            "instruction": "movups xmmword ptr [rcx+278h], xmm0"
          },
          {
            "addr": "14793f2a3",
            "instruction": "mov dword ptr [rcx+288h], 0FFFFFFFFh"
          },
          {
            "addr": "14793f2ad",
            "instruction": "lea rax, [rcx+290h]"
          },
          {
            "addr": "14793f2b4",
            "instruction": "mov [rbp+770h+var_290], rax"
          },
          {
            "addr": "14793f2bb",
            "instruction": "lea rax, [rcx+298h]"
          },
          {
            "addr": "14793f2c2",
            "instruction": "mov [rcx+298h], rax"
          },
          {
            "addr": "14793f2c9",
            "instruction": "mov [rcx+2A0h], rax"
          },
          {
            "addr": "14793f2d0",
            "instruction": "mov dword ptr [rcx+2A8h], 0"
          },
          {
            "addr": "14793f2da",
            "instruction": "lea rax, off_150272218",
            "refs": [
              {
                "addr": "0x150272218",
                "name": "off_150272218"
              }
            ]
          },
          {
            "addr": "14793f2e1",
            "instruction": "mov [rcx+290h], rax"
          },
          {
            "addr": "14793f2e8",
            "instruction": "lea rax, off_150275D10",
            "refs": [
              {
                "addr": "0x150275d10",
                "name": "off_150275D10"
              }
            ]
          },
          {
            "addr": "14793f2ef",
            "instruction": "mov [rcx+2B8h], rax"
          },
          {
            "addr": "14793f2f6",
            "instruction": "lea rax, [rcx+2C0h]"
          },
          {
            "addr": "14793f2fd",
            "instruction": "mov [rbp+770h+var_288], rax"
          },
          {
            "addr": "14793f304",
            "instruction": "lea rax, [rcx+2D8h]"
          },
          {
            "addr": "14793f30b",
            "instruction": "mov [rbp+770h+var_280], rax"
          },
          {
            "addr": "14793f312",
            "instruction": "movups xmmword ptr [rcx+2D8h], xmm0"
          },
          {
            "addr": "14793f319",
            "instruction": "mov qword ptr [rcx+2E8h], 0"
          },
          {
            "addr": "14793f324",
            "instruction": "movups xmmword ptr [rcx+2C0h], xmm0"
          },
          {
            "addr": "14793f32b",
            "instruction": "mov dword ptr [rcx+2D0h], 0"
          },
          {
            "addr": "14793f335",
            "instruction": "mov word ptr [rcx+2F0h], 1"
          },
          {
            "addr": "14793f33e",
            "instruction": "lea rdx, [rcx+2F8h]"
          },
          {
            "addr": "14793f345",
            "instruction": "lea rax, off_150271E50",
            "refs": [
              {
                "addr": "0x150271e50",
                "name": "off_150271E50"
              }
            ]
          },
          {
            "addr": "14793f34c",
            "instruction": "mov [rcx+2F8h], rax"
          },
          {
            "addr": "14793f353",
            "instruction": "mov [rbp+770h+var_210], rdx"
          },
          {
            "addr": "14793f35a",
            "instruction": "mov [rcx+330h], rdx"
          },
          {
            "addr": "14793f361",
            "instruction": "movups xmmword ptr [rcx+344h], xmm0"
          },
          {
            "addr": "14793f368",
            "instruction": "movups xmmword ptr [rcx+338h], xmm0"
          },
          {
            "addr": "14793f36f",
            "instruction": "mov dword ptr [rcx+354h], 3F800000h"
          },
          {
            "addr": "14793f379",
            "instruction": "lea rax, [rcx+360h]"
          },
          {
            "addr": "14793f380",
            "instruction": "mov [rbp+770h+var_C8], rax"
          },
          {
            "addr": "14793f387",
            "instruction": "movups xmmword ptr [rcx+358h], xmm0"
          },
          {
            "addr": "14793f38e",
            "instruction": "mov qword ptr [rcx+368h], 0"
          },
          {
            "addr": "14793f399",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793f3a0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f3a3",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f3a7",
            "instruction": "mov edx, 48h ; 'H'",
            "label": "loc_14793F3A7"
          },
          {
            "addr": "14793f3ac",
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
            "addr": "14793f3b2",
            "instruction": "nop"
          },
          {
            "addr": "14793f3b3",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793f3b6",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f3b9",
            "instruction": "jz loc_14794110D",
            "refs": [
              {
                "addr": "0x14794110d",
                "name": "loc_14794110D"
              }
            ]
          },
          {
            "addr": "14793f3bf",
            "instruction": "mov [rdi+8], r14",
            "label": "loc_14793F3BF"
          },
          {
            "addr": "14793f3c3",
            "instruction": "lea rax, off_15036F860",
            "refs": [
              {
                "addr": "0x15036f860",
                "name": "off_15036F860"
              }
            ]
          },
          {
            "addr": "14793f3ca",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "14793f3cd",
            "instruction": "mov [rbp+770h+var_68], rdi"
          },
          {
            "addr": "14793f3d4",
            "instruction": "add rdi, 10h"
          },
          {
            "addr": "14793f3d8",
            "instruction": "lea rax, xmmword_150277450",
            "refs": [
              {
                "addr": "0x150277450",
                "name": "xmmword_150277450"
              }
            ]
          },
          {
            "addr": "14793f3df",
            "instruction": "mov [rbp+770h+SRWLock], rax"
          },
          {
            "addr": "14793f3e3",
            "instruction": "mov [rbp+770h+SRWLock+8], 0"
          },
          {
            "addr": "14793f3eb",
            "instruction": "lea rdx, [rbp+770h+SRWLock]",
            "label": "loc_14793F3EB"
          },
          {
            "addr": "14793f3ef",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793f3f2",
            "instruction": "call sub_140FE4E40",
            "refs": [
              {
                "addr": "0x140fe4e40",
                "name": "sub_140FE4E40"
              }
            ]
          },
          {
            "addr": "14793f3f7",
            "instruction": "nop"
          },
          {
            "addr": "14793f3f8",
            "instruction": "mov rbx, [rbp+770h+var_60]"
          },
          {
            "addr": "14793f3ff",
            "instruction": "mov [rbx+370h], rdi"
          },
          {
            "addr": "14793f406",
            "instruction": "mov rax, [rbp+770h+var_68]"
          },
          {
            "addr": "14793f40d",
            "instruction": "mov [rbx+378h], rax"
          },
          {
            "addr": "14793f414",
            "instruction": "mov qword ptr [rbx+380h], 0"
          },
          {
            "addr": "14793f41f",
            "instruction": "lea rcx, [rbx+388h]"
          },
          {
            "addr": "14793f426",
            "instruction": "mov [rbp+770h+var_C0], rcx",
            "label": "loc_14793F426"
          },
          {
            "addr": "14793f42d",
            "instruction": "call sub_144B81480",
            "refs": [
              {
                "addr": "0x144b81480",
                "name": "sub_144B81480"
              }
            ]
          },
          {
            "addr": "14793f432",
            "instruction": "nop"
          },
          {
            "addr": "14793f433",
            "instruction": "lea rcx, [rbx+3C8h]"
          },
          {
            "addr": "14793f43a",
            "instruction": "mov [rbp+770h+var_68], rcx",
            "label": "loc_14793F43A"
          },
          {
            "addr": "14793f441",
            "instruction": "call sub_144B81480",
            "refs": [
              {
                "addr": "0x144b81480",
                "name": "sub_144B81480"
              }
            ]
          },
          {
            "addr": "14793f446",
            "instruction": "nop"
          },
          {
            "addr": "14793f447",
            "instruction": "lea rcx, [rbx+408h]"
          },
          {
            "addr": "14793f44e",
            "instruction": "call sub_144B81480",
            "label": "loc_14793F44E",
            "refs": [
              {
                "addr": "0x144b81480",
                "name": "sub_144B81480"
              }
            ]
          },
          {
            "addr": "14793f453",
            "instruction": "nop"
          },
          {
            "addr": "14793f454",
            "instruction": "mov dword ptr [rbx+448h], 3F800000h"
          },
          {
            "addr": "14793f45e",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793f461",
            "instruction": "movups xmmword ptr [rbx+44Ch], xmm0"
          },
          {
            "addr": "14793f468",
            "instruction": "mov dword ptr [rbx+45Ch], 3F800000h"
          },
          {
            "addr": "14793f472",
            "instruction": "movups xmmword ptr [rbx+460h], xmm0"
          },
          {
            "addr": "14793f479",
            "instruction": "mov dword ptr [rbx+470h], 3F800000h"
          },
          {
            "addr": "14793f483",
            "instruction": "movups xmmword ptr [rbx+474h], xmm0"
          },
          {
            "addr": "14793f48a",
            "instruction": "mov dword ptr [rbx+484h], 3F800000h"
          },
          {
            "addr": "14793f494",
            "instruction": "movups xmmword ptr [rbx+488h], xmm0"
          },
          {
            "addr": "14793f49b",
            "instruction": "movups xmmword ptr [rbx+498h], xmm0"
          },
          {
            "addr": "14793f4a2",
            "instruction": "movups xmmword ptr [rbx+4A8h], xmm0"
          },
          {
            "addr": "14793f4a9",
            "instruction": "movups xmmword ptr [rbx+4B8h], xmm0"
          },
          {
            "addr": "14793f4b0",
            "instruction": "movups xmmword ptr [rbx+4C8h], xmm0"
          },
          {
            "addr": "14793f4b7",
            "instruction": "movups xmmword ptr [rbx+4D8h], xmm0"
          },
          {
            "addr": "14793f4be",
            "instruction": "movups xmmword ptr [rbx+4E8h], xmm0"
          },
          {
            "addr": "14793f4c5",
            "instruction": "movups xmmword ptr [rbx+4F8h], xmm0"
          },
          {
            "addr": "14793f4cc",
            "instruction": "movups xmmword ptr [rbx+508h], xmm0"
          },
          {
            "addr": "14793f4d3",
            "instruction": "movups xmmword ptr [rbx+518h], xmm0"
          },
          {
            "addr": "14793f4da",
            "instruction": "movups xmmword ptr [rbx+528h], xmm0"
          },
          {
            "addr": "14793f4e1",
            "instruction": "movups xmmword ptr [rbx+538h], xmm0"
          },
          {
            "addr": "14793f4e8",
            "instruction": "movups xmmword ptr [rbx+548h], xmm0"
          },
          {
            "addr": "14793f4ef",
            "instruction": "movups xmmword ptr [rbx+558h], xmm0"
          },
          {
            "addr": "14793f4f6",
            "instruction": "movups xmmword ptr [rbx+568h], xmm0"
          },
          {
            "addr": "14793f4fd",
            "instruction": "movups xmmword ptr [rbx+578h], xmm0"
          },
          {
            "addr": "14793f504",
            "instruction": "movups xmm1, cs:xmmword_150282040",
            "refs": [
              {
                "addr": "0x150282040",
                "name": "xmmword_150282040"
              }
            ]
          },
          {
            "addr": "14793f50b",
            "instruction": "movups xmmword ptr [rbx+588h], xmm1"
          },
          {
            "addr": "14793f512",
            "instruction": "mov byte ptr [rbx+598h], 0"
          },
          {
            "addr": "14793f519",
            "instruction": "movups xmmword ptr [rbx+59Ch], xmm1"
          },
          {
            "addr": "14793f520",
            "instruction": "mov byte ptr [rbx+5ACh], 0"
          },
          {
            "addr": "14793f527",
            "instruction": "mov qword ptr [rbx+5B0h], 0"
          },
          {
            "addr": "14793f532",
            "instruction": "mov dword ptr [rbx+5B8h], 0"
          },
          {
            "addr": "14793f53c",
            "instruction": "movups xmmword ptr [rbx+5C0h], xmm0"
          },
          {
            "addr": "14793f543",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793f54a",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f54d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f551",
            "instruction": "mov edx, 20h ; ' '",
            "label": "loc_14793F551"
          },
          {
            "addr": "14793f556",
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
            "addr": "14793f55c",
            "instruction": "nop"
          },
          {
            "addr": "14793f55d",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793f560",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f563",
            "instruction": "jz loc_14794111D",
            "refs": [
              {
                "addr": "0x14794111d",
                "name": "loc_14794111D"
              }
            ]
          },
          {
            "addr": "14793f569",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_14793F569"
          },
          {
            "addr": "14793f570",
            "instruction": "lea rcx, [rax+5C0h]"
          },
          {
            "addr": "14793f577",
            "instruction": "mov [rbp+770h+var_278], rcx"
          },
          {
            "addr": "14793f57e",
            "instruction": "mov [rdi], rdi"
          },
          {
            "addr": "14793f581",
            "instruction": "mov [rdi+8], rdi"
          },
          {
            "addr": "14793f585",
            "instruction": "mov [rdi+10h], rdi"
          },
          {
            "addr": "14793f589",
            "instruction": "mov word ptr [rdi+18h], 101h"
          },
          {
            "addr": "14793f58f",
            "instruction": "mov [rax+5C0h], rdi"
          },
          {
            "addr": "14793f596",
            "instruction": "mov byte ptr [rax+5D0h], 0"
          },
          {
            "addr": "14793f59d",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793f5a0",
            "instruction": "movups xmmword ptr [rax+5D4h], xmm0"
          },
          {
            "addr": "14793f5a7",
            "instruction": "movups xmmword ptr [rax+5E0h], xmm0"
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "14793f5ae",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793f5b5",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f5b8",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f5bc",
            "instruction": "mov edx, 28h ; '('",
            "label": "loc_14793F5BC"
          },
          {
            "addr": "14793f5c1",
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
            "addr": "14793f5c7",
            "instruction": "nop"
          },
          {
            "addr": "14793f5c8",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793f5cb",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f5ce",
            "instruction": "jz loc_14794112D",
            "refs": [
              {
                "addr": "0x14794112d",
                "name": "loc_14794112D"
              }
            ]
          },
          {
            "addr": "14793f5d4",
            "instruction": "mov [rdi], rdi",
            "label": "loc_14793F5D4"
          },
          {
            "addr": "14793f5d7",
            "instruction": "mov [rdi+8], rdi"
          },
          {
            "addr": "14793f5db",
            "instruction": "mov [rdi+10h], rdi"
          },
          {
            "addr": "14793f5df",
            "instruction": "mov word ptr [rdi+18h], 101h"
          },
          {
            "addr": "14793f5e5",
            "instruction": "mov rbx, [rbp+770h+var_60]"
          },
          {
            "addr": "14793f5ec",
            "instruction": "mov [rbx+5E0h], rdi"
          },
          {
            "addr": "14793f5f3",
            "instruction": "mov dword ptr [rbx+5F0h], 0FFFFFFFFh"
          },
          {
            "addr": "14793f5fd",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793f600",
            "instruction": "movups xmmword ptr [rbx+5F8h], xmm0"
          },
          {
            "addr": "14793f607",
            "instruction": "movups xmmword ptr [rbx+608h], xmm0"
          },
          {
            "addr": "14793f60e",
            "instruction": "movups xmmword ptr [rbx+618h], xmm0"
          },
          {
            "addr": "14793f615",
            "instruction": "movups xmmword ptr [rbx+628h], xmm0"
          },
          {
            "addr": "14793f61c",
            "instruction": "movups xmmword ptr [rbx+638h], xmm0"
          },
          {
            "addr": "14793f623",
            "instruction": "movups xmmword ptr [rbx+648h], xmm0"
          },
          {
            "addr": "14793f62a",
            "instruction": "movups xmmword ptr [rbx+658h], xmm0"
          },
          {
            "addr": "14793f631",
            "instruction": "movups xmmword ptr [rbx+668h], xmm0"
          },
          {
            "addr": "14793f638",
            "instruction": "movups xmmword ptr [rbx+678h], xmm0"
          },
          {
            "addr": "14793f63f",
            "instruction": "movups xmmword ptr [rbx+688h], xmm0"
          },
          {
            "addr": "14793f646",
            "instruction": "mov qword ptr [rbx+698h], 0"
          },
          {
            "addr": "14793f651",
            "instruction": "movzx eax, byte ptr [rsi+38h]"
          },
          {
            "addr": "14793f655",
            "instruction": "mov [rbx+6A0h], al"
          },
          {
            "addr": "14793f65b",
            "instruction": "lea rdi, stru_153958C80",
            "refs": [
              {
                "addr": "0x153958c80",
                "name": "stru_153958C80"
              }
            ]
          },
          {
            "addr": "14793f662",
            "instruction": "mov rcx, rdi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "14793f665",
            "instruction": "call AcquireSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e08",
                "name": "AcquireSRWLockShared"
              }
            ]
          },
          {
            "addr": "14793f66a",
            "instruction": "lock inc cs:qword_153958CE0",
            "refs": [
              {
                "addr": "0x153958ce0",
                "name": "qword_153958CE0"
              }
            ]
          },
          {
            "addr": "14793f672",
            "instruction": "mov rcx, rdi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "14793f675",
            "instruction": "call ReleaseSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e2c",
                "name": "ReleaseSRWLockShared"
              }
            ]
          },
          {
            "addr": "14793f67a",
            "instruction": "mov rax, qword ptr cs:xmmword_153958CE8",
            "refs": [
              {
                "addr": "0x153958ce8",
                "name": "xmmword_153958CE8"
              }
            ]
          },
          {
            "addr": "14793f681",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f684",
            "instruction": "jz loc_14794133F",
            "refs": [
              {
                "addr": "0x14794133f",
                "name": "loc_14794133F"
              }
            ]
          },
          {
            "addr": "14793f68a",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "14793f68d",
            "instruction": "jnz loc_14794133F",
            "refs": [
              {
                "addr": "0x14794133f",
                "name": "loc_14794133F"
              }
            ]
          },
          {
            "addr": "14793f693",
            "instruction": "mov rcx, qword ptr cs:xmmword_153958CE8+8"
          },
          {
            "addr": "14793f69a",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14793f69d",
            "instruction": "jz short loc_14793F6B3",
            "refs": [
              {
                "addr": "0x14793f6b3",
                "name": "loc_14793F6B3"
              }
            ]
          },
          {
            "addr": "14793f69f",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "14793f6a3",
            "instruction": "mov rax, qword ptr cs:xmmword_153958CE8",
            "refs": [
              {
                "addr": "0x153958ce8",
                "name": "xmmword_153958CE8"
              }
            ]
          },
          {
            "addr": "14793f6aa",
            "instruction": "mov rdx, qword ptr cs:xmmword_153958CE8+8"
          },
          {
            "addr": "14793f6b1",
            "instruction": "jmp short loc_14793F6B5",
            "refs": [
              {
                "addr": "0x14793f6b5",
                "name": "loc_14793F6B5"
              }
            ]
          },
          {
            "addr": "14793f6b3",
            "instruction": "xor edx, edx",
            "label": "loc_14793F6B3"
          },
          {
            "addr": "14793f6b5",
            "instruction": "mov rcx, cs:qword_153958CF8",
            "label": "loc_14793F6B5",
            "refs": [
              {
                "addr": "0x153958cf8",
                "name": "qword_153958CF8"
              }
            ]
          },
          {
            "addr": "14793f6bc",
            "instruction": "mov [rbp+770h+SRWLock], rdi"
          },
          {
            "addr": "14793f6c0",
            "instruction": "mov byte ptr [rbp+770h+SRWLock+8], 1"
          },
          {
            "addr": "14793f6c4",
            "instruction": "mov qword ptr [rbp+770h+var_7A0], rax"
          },
          {
            "addr": "14793f6c8",
            "instruction": "mov qword ptr [rbp+770h+var_7A0+8], rdx"
          },
          {
            "addr": "14793f6cc",
            "instruction": "mov [rbp+770h+var_790], rcx"
          },
          {
            "addr": "14793f6d0",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f6d3",
            "instruction": "jz short loc_14793F6EB",
            "refs": [
              {
                "addr": "0x14793f6eb",
                "name": "loc_14793F6EB"
              }
            ]
          },
          {
            "addr": "14793f6d5",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14793f6d8",
            "instruction": "jnz short loc_14793F6EB",
            "refs": [
              {
                "addr": "0x14793f6eb",
                "name": "loc_14793F6EB"
              }
            ]
          },
          {
            "addr": "14793f6da",
            "instruction": "mov rax, cs:qword_153958D00",
            "refs": [
              {
                "addr": "0x153958d00",
                "name": "qword_153958D00"
              }
            ]
          },
          {
            "addr": "14793f6e1",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "14793f6e7",
            "instruction": "mov rcx, [rbp+770h+var_790]"
          },
          {
            "addr": "14793f6eb",
            "instruction": "lea rax, [rbx+5E0h]",
            "label": "loc_14793F6EB"
          },
          {
            "addr": "14793f6f2",
            "instruction": "mov [rbp+770h+var_270], rax"
          },
          {
            "addr": "14793f6f9",
            "instruction": "lea rax, [rbx+5F8h]"
          },
          {
            "addr": "14793f700",
            "instruction": "mov [rbp+770h+var_268], rax"
          },
          {
            "addr": "14793f707",
            "instruction": "lea rax, [rbx+600h]"
          },
          {
            "addr": "14793f70e",
            "instruction": "mov [rbp+770h+var_260], rax"
          },
          {
            "addr": "14793f715",
            "instruction": "lea rax, [rbx+610h]"
          },
          {
            "addr": "14793f71c",
            "instruction": "mov [rbp+770h+var_258], rax"
          },
          {
            "addr": "14793f723",
            "instruction": "lea rax, [rbx+620h]"
          },
          {
            "addr": "14793f72a",
            "instruction": "mov [rbp+770h+var_250], rax"
          },
          {
            "addr": "14793f731",
            "instruction": "lea rax, [rbx+638h]"
          },
          {
            "addr": "14793f738",
            "instruction": "mov [rbp+770h+var_248], rax"
          },
          {
            "addr": "14793f73f",
            "instruction": "lea rax, [rbx+640h]"
          },
          {
            "addr": "14793f746",
            "instruction": "mov [rbp+770h+var_240], rax"
          },
          {
            "addr": "14793f74d",
            "instruction": "lea rax, [rbx+648h]"
          },
          {
            "addr": "14793f754",
            "instruction": "mov [rbp+770h+var_238], rax"
          },
          {
            "addr": "14793f75b",
            "instruction": "lea rax, [rbx+658h]"
          },
          {
            "addr": "14793f762",
            "instruction": "mov [rbp+770h+var_230], rax"
          },
          {
            "addr": "14793f769",
            "instruction": "lea rax, [rbx+680h]"
          },
          {
            "addr": "14793f770",
            "instruction": "mov [rbp+770h+var_228], rax"
          },
          {
            "addr": "14793f777",
            "instruction": "lea rax, [rbx+688h]"
          },
          {
            "addr": "14793f77e",
            "instruction": "mov [rbp+770h+var_220], rax"
          },
          {
            "addr": "14793f785",
            "instruction": "lea rax, [rbx+690h]"
          },
          {
            "addr": "14793f78c",
            "instruction": "mov [rbp+770h+var_218], rax"
          },
          {
            "addr": "14793f793",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f796",
            "instruction": "mov rax, [rax+310h]"
          },
          {
            "addr": "14793f79d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_14793F79D",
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
            "addr": "14793f7a3",
            "instruction": "nop"
          },
          {
            "addr": "14793f7a4",
            "instruction": "mov edi, eax"
          },
          {
            "addr": "14793f7a6",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793f7ad",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f7b0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f7b4",
            "instruction": "mov edx, 0C8h"
          },
          {
            "addr": "14793f7b9",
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
            "addr": "14793f7bf",
            "instruction": "nop"
          },
          {
            "addr": "14793f7c0",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14793f7c3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f7c6",
            "instruction": "jz loc_14794113D",
            "refs": [
              {
                "addr": "0x14794113d",
                "name": "loc_14794113D"
              }
            ]
          },
          {
            "addr": "14793f7cc",
            "instruction": "mov [rbp+770h+var_68], rbx",
            "label": "loc_14793F7CC"
          },
          {
            "addr": "14793f7d3",
            "instruction": "mov [rbx], r12"
          },
          {
            "addr": "14793f7d6",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793f7dd",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f7e0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f7e4",
            "instruction": "mov edx, 18h",
            "label": "loc_14793F7E4"
          },
          {
            "addr": "14793f7e9",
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
            "addr": "14793f7ef",
            "instruction": "nop"
          },
          {
            "addr": "14793f7f0",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14793f7f3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f7f6",
            "instruction": "jz loc_14794114D",
            "refs": [
              {
                "addr": "0x14794114d",
                "name": "loc_14794114D"
              }
            ]
          },
          {
            "addr": "14793f7fc",
            "instruction": "mov [rbx+8], r14",
            "label": "loc_14793F7FC"
          },
          {
            "addr": "14793f800",
            "instruction": "mov [rbx], r15"
          },
          {
            "addr": "14793f803",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "14793f806",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "14793f80a",
            "instruction": "mov byte ptr [rbx+10h], 1"
          },
          {
            "addr": "14793f80e",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "14793f815",
            "instruction": "mov [rcx+8], rax"
          },
          {
            "addr": "14793f819",
            "instruction": "mov [rcx+10h], rbx"
          },
          {
            "addr": "14793f81d",
            "instruction": "lea rax, off_15027FCF0",
            "refs": [
              {
                "addr": "0x15027fcf0",
                "name": "off_15027FCF0"
              }
            ]
          },
          {
            "addr": "14793f824",
            "instruction": "mov [rcx+18h], rax"
          },
          {
            "addr": "14793f828",
            "instruction": "movups xmmword ptr [rcx+20h], xmm6"
          },
          {
            "addr": "14793f82c",
            "instruction": "mov byte ptr [rcx+30h], 0"
          },
          {
            "addr": "14793f830",
            "instruction": "test edi, edi"
          },
          {
            "addr": "14793f832",
            "instruction": "jz short loc_14793F858",
            "refs": [
              {
                "addr": "0x14793f858",
                "name": "loc_14793F858"
              }
            ]
          },
          {
            "addr": "14793f834",
            "instruction": "mov rax, [rbp+770h+var_68]",
            "label": "loc_14793F834"
          },
          {
            "addr": "14793f83b",
            "instruction": "lea rcx, [rax+18h]"
          },
          {
            "addr": "14793f83f",
            "instruction": "add rax, 20h ; ' '"
          },
          {
            "addr": "14793f843",
            "instruction": "mov [rbp+770h+var_80], rax"
          },
          {
            "addr": "14793f84a",
            "instruction": "movss xmm1, cs:dword_1500CD070",
            "refs": [
              {
                "addr": "0x1500cd070",
                "name": "dword_1500CD070"
              }
            ]
          },
          {
            "addr": "14793f852",
            "instruction": "call sub_140B283A0",
            "refs": [
              {
                "addr": "0x140b283a0",
                "name": "sub_140B283A0"
              }
            ]
          },
          {
            "addr": "14793f857",
            "instruction": "nop"
          },
          {
            "addr": "14793f858",
            "instruction": "lea rax, off_1502720A0",
            "label": "loc_14793F858",
            "refs": [
              {
                "addr": "0x1502720a0",
                "name": "off_1502720A0"
              }
            ]
          },
          {
            "addr": "14793f85f",
            "instruction": "mov r13, [rbp+770h+var_68]"
          },
          {
            "addr": "14793f866",
            "instruction": "mov [r13+0], rax"
          },
          {
            "addr": "14793f86a",
            "instruction": "lea rax, off_1502720B0",
            "refs": [
              {
                "addr": "0x1502720b0",
                "name": "off_1502720B0"
              }
            ]
          },
          {
            "addr": "14793f871",
            "instruction": "mov [r13+18h], rax"
          },
          {
            "addr": "14793f875",
            "instruction": "movups xmmword ptr [r13+38h], xmm6"
          },
          {
            "addr": "14793f87a",
            "instruction": "mov qword ptr [r13+48h], 0"
          },
          {
            "addr": "14793f882",
            "instruction": "mov qword ptr [r13+50h], 0Fh"
          },
          {
            "addr": "14793f88a",
            "instruction": "mov [r13+58h], edi"
          },
          {
            "addr": "14793f88e",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "14793f891",
            "instruction": "add rcx, 78h ; 'x'; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "14793f895",
            "instruction": "movups xmmword ptr [r13+80h], xmm6"
          },
          {
            "addr": "14793f89d",
            "instruction": "movups xmmword ptr [r13+90h], xmm6"
          },
          {
            "addr": "14793f8a5",
            "instruction": "movups xmmword ptr [r13+0A0h], xmm6"
          },
          {
            "addr": "14793f8ad",
            "instruction": "movups xmmword ptr [r13+0B0h], xmm6"
          },
          {
            "addr": "14793f8b5",
            "instruction": "mov qword ptr [r13+0C0h], 0"
          },
          {
            "addr": "14793f8c0",
            "instruction": "movups xmmword ptr [r13+60h], xmm6"
          },
          {
            "addr": "14793f8c5",
            "instruction": "movups xmmword ptr [r13+6Ch], xmm6"
          },
          {
            "addr": "14793f8ca",
            "instruction": "mov edx, 2; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "14793f8cf",
            "instruction": "call _Mtx_init_in_situ",
            "refs": [
              {
                "addr": "0x1500ca900",
                "name": "_Mtx_init_in_situ"
              }
            ]
          },
          {
            "addr": "14793f8d4",
            "instruction": "mov rbx, [rbp+770h+var_60]"
          },
          {
            "addr": "14793f8db",
            "instruction": "mov [rbx+6A8h], r13"
          },
          {
            "addr": "14793f8e2",
            "instruction": "mov rdi, qword ptr [rbp+770h+var_7A0+8]"
          },
          {
            "addr": "14793f8e6",
            "instruction": "movups [rbp+770h+var_7A0], xmm6"
          },
          {
            "addr": "14793f8ea",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14793f8ed",
            "instruction": "jz short loc_14793F956",
            "refs": [
              {
                "addr": "0x14793f956",
                "name": "loc_14793F956"
              }
            ]
          },
          {
            "addr": "14793f8ef",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14793f8f3",
            "instruction": "jnz short loc_14793F91A",
            "refs": [
              {
                "addr": "0x14793f91a",
                "name": "loc_14793F91A"
              }
            ]
          },
          {
            "addr": "14793f8f5",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793f8f8",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793f8fb",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793f8fe",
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
            "addr": "14793f904",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14793f908",
            "instruction": "jnz short loc_14793F91A",
            "refs": [
              {
                "addr": "0x14793f91a",
                "name": "loc_14793F91A"
              }
            ]
          },
          {
            "addr": "14793f90a",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793f90d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f911",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793f914",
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
            "addr": "14793f91a",
            "instruction": "mov rdi, qword ptr [rbp+770h+var_7A0+8]",
            "label": "loc_14793F91A"
          },
          {
            "addr": "14793f91e",
            "instruction": "mov [rbp+770h+var_790], 0"
          },
          {
            "addr": "14793f926",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14793f929",
            "instruction": "jz short loc_14793F956",
            "refs": [
              {
                "addr": "0x14793f956",
                "name": "loc_14793F956"
              }
            ]
          },
          {
            "addr": "14793f92b",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14793f92f",
            "instruction": "jnz short loc_14793F956",
            "refs": [
              {
                "addr": "0x14793f956",
                "name": "loc_14793F956"
              }
            ]
          },
          {
            "addr": "14793f931",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793f934",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793f937",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793f93a",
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
            "addr": "14793f940",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14793f944",
            "instruction": "jnz short loc_14793F956",
            "refs": [
              {
                "addr": "0x14793f956",
                "name": "loc_14793F956"
              }
            ]
          },
          {
            "addr": "14793f946",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793f949",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f94d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793f950",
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
            "addr": "14793f956",
            "instruction": "cmp byte ptr [rbp+770h+SRWLock+8], 1",
            "label": "loc_14793F956"
          },
          {
            "addr": "14793f95a",
            "instruction": "jnz short loc_14793F965",
            "refs": [
              {
                "addr": "0x14793f965",
                "name": "loc_14793F965"
              }
            ]
          },
          {
            "addr": "14793f95c",
            "instruction": "mov rcx, [rbp+770h+SRWLock]; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "14793f960",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "14793f965",
            "instruction": "lea rax, [rbx+6B0h]",
            "label": "loc_14793F965"
          },
          {
            "addr": "14793f96c",
            "instruction": "mov [rbp+770h+var_208], rax"
          },
          {
            "addr": "14793f973",
            "instruction": "lea rax, [rbx+6C0h]"
          },
          {
            "addr": "14793f97a",
            "instruction": "mov [rbp+770h+var_200], rax"
          },
          {
            "addr": "14793f981",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793f984",
            "instruction": "movups xmmword ptr [rbx+6B0h], xmm0"
          },
          {
            "addr": "14793f98b",
            "instruction": "mov qword ptr [rbx+6C0h], 0"
          },
          {
            "addr": "14793f996",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793f99d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f9a0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f9a4",
            "instruction": "mov edx, 0E8h",
            "label": "loc_14793F9A4"
          },
          {
            "addr": "14793f9a9",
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
            "addr": "14793f9af",
            "instruction": "nop"
          },
          {
            "addr": "14793f9b0",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793f9b3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793f9b6",
            "instruction": "jz loc_14794115D",
            "refs": [
              {
                "addr": "0x14794115d",
                "name": "loc_14794115D"
              }
            ]
          },
          {
            "addr": "14793f9bc",
            "instruction": "mov rcx, rdi",
            "label": "loc_14793F9BC"
          },
          {
            "addr": "14793f9bf",
            "instruction": "mov [rbp+770h+var_68], rdi"
          },
          {
            "addr": "14793f9c6",
            "instruction": "call sub_1462829D0",
            "refs": [
              {
                "addr": "0x1462829d0",
                "name": "sub_1462829D0"
              }
            ]
          },
          {
            "addr": "14793f9cb",
            "instruction": "nop"
          },
          {
            "addr": "14793f9cc",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "14793f9d3",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "14793f9da",
            "instruction": "mov [rax+6C8h], rcx"
          },
          {
            "addr": "14793f9e1",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793f9e8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793f9eb",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793f9ef",
            "instruction": "mov edx, 38h ; '8'",
            "label": "loc_14793F9EF"
          },
          {
            "addr": "14793f9f4",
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
            "addr": "14793f9fa",
            "instruction": "nop"
          },
          {
            "addr": "14793f9fb",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793f9fe",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793fa01",
            "instruction": "jz loc_14794116D",
            "refs": [
              {
                "addr": "0x14794116d",
                "name": "loc_14794116D"
              }
            ]
          },
          {
            "addr": "14793fa07",
            "instruction": "mov [rbp+770h+var_68], rdi",
            "label": "loc_14793FA07"
          },
          {
            "addr": "14793fa0e",
            "instruction": "mov [rdi], r12"
          },
          {
            "addr": "14793fa11",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793fa18",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793fa1b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793fa1f",
            "instruction": "mov edx, 18h",
            "label": "loc_14793FA1F"
          },
          {
            "addr": "14793fa24",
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
            "addr": "14793fa2a",
            "instruction": "nop"
          },
          {
            "addr": "14793fa2b",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793fa2e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793fa31",
            "instruction": "jz loc_14794117D",
            "refs": [
              {
                "addr": "0x14794117d",
                "name": "loc_14794117D"
              }
            ]
          },
          {
            "addr": "14793fa37",
            "instruction": "mov [rdi+8], r14",
            "label": "loc_14793FA37"
          },
          {
            "addr": "14793fa3b",
            "instruction": "mov [rdi], r15"
          },
          {
            "addr": "14793fa3e",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "14793fa41",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "14793fa45",
            "instruction": "mov byte ptr [rdi+10h], 1"
          },
          {
            "addr": "14793fa49",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "14793fa50",
            "instruction": "mov [rcx+8], rax"
          },
          {
            "addr": "14793fa54",
            "instruction": "mov [rcx+10h], rdi"
          },
          {
            "addr": "14793fa58",
            "instruction": "lea rax, off_1503B4C20",
            "refs": [
              {
                "addr": "0x1503b4c20",
                "name": "off_1503B4C20"
              }
            ]
          },
          {
            "addr": "14793fa5f",
            "instruction": "mov [rcx], rax"
          },
          {
            "addr": "14793fa62",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793fa65",
            "instruction": "movups xmmword ptr [rcx+18h], xmm0"
          },
          {
            "addr": "14793fa69",
            "instruction": "mov qword ptr [rcx+28h], 0"
          },
          {
            "addr": "14793fa71",
            "instruction": "lea rax, qword_153A86968",
            "refs": [
              {
                "addr": "0x153a86968",
                "name": "qword_153A86968"
              }
            ]
          },
          {
            "addr": "14793fa78",
            "instruction": "mov [rcx+30h], rax"
          },
          {
            "addr": "14793fa7c",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "14793fa83",
            "instruction": "mov [rax+6D0h], rcx"
          },
          {
            "addr": "14793fa8a",
            "instruction": "mov byte ptr [rax+6D8h], 0"
          },
          {
            "addr": "14793fa91",
            "instruction": "mov rdi, [rsi+10h]"
          },
          {
            "addr": "14793fa95",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793fa9c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793fa9f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793faa3",
            "instruction": "mov edx, 188h",
            "label": "loc_14793FAA3"
          },
          {
            "addr": "14793faa8",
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
            "addr": "14793faae",
            "instruction": "nop"
          },
          {
            "addr": "14793faaf",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14793fab2",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793fab5",
            "instruction": "jz loc_14794118D",
            "refs": [
              {
                "addr": "0x14794118d",
                "name": "loc_14794118D"
              }
            ]
          },
          {
            "addr": "14793fabb",
            "instruction": "add rdi, 30h ; '0'",
            "label": "loc_14793FABB"
          },
          {
            "addr": "14793fabf",
            "instruction": "mov rcx, rbx",
            "label": "loc_14793FABF"
          },
          {
            "addr": "14793fac2",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "14793fac5",
            "instruction": "mov [rbp+770h+var_68], rbx"
          },
          {
            "addr": "14793facc",
            "instruction": "call sub_1464191F0",
            "refs": [
              {
                "addr": "0x1464191f0",
                "name": "sub_1464191F0"
              }
            ]
          },
          {
            "addr": "14793fad1",
            "instruction": "nop"
          },
          {
            "addr": "14793fad2",
            "instruction": "mov r8, [rbp+770h+var_60]"
          },
          {
            "addr": "14793fad9",
            "instruction": "mov rax, [rbp+770h+var_68]"
          },
          {
            "addr": "14793fae0",
            "instruction": "mov [r8+6E0h], rax"
          },
          {
            "addr": "14793fae7",
            "instruction": "mov qword ptr [r8+6E8h], 0"
          },
          {
            "addr": "14793faf2",
            "instruction": "lea rcx, [r8+6F0h]"
          },
          {
            "addr": "14793faf9",
            "instruction": "lea rdx, [rsi+158h]"
          },
          {
            "addr": "14793fb00",
            "instruction": "mov rax, [rsi+158h]"
          },
          {
            "addr": "14793fb07",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14793fb0b",
            "instruction": "mov [rbp+770h+var_1F8], rcx",
            "label": "loc_14793FB0B"
          },
          {
            "addr": "14793fb12",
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
            "addr": "14793fb18",
            "instruction": "nop"
          },
          {
            "addr": "14793fb19",
            "instruction": "mov rcx, [rbp+770h+var_60]"
          },
          {
            "addr": "14793fb20",
            "instruction": "lea rax, [rcx+708h]"
          },
          {
            "addr": "14793fb27",
            "instruction": "mov [rbp+770h+var_1B8], rax"
          },
          {
            "addr": "14793fb2e",
            "instruction": "mov byte ptr [rcx+0A10h], 0"
          },
          {
            "addr": "14793fb35",
            "instruction": "mov byte ptr [rcx+0A18h], 0"
          },
          {
            "addr": "14793fb3c",
            "instruction": "mov byte ptr [rcx+0A19h], 0"
          },
          {
            "addr": "14793fb43",
            "instruction": "mov dword ptr [rcx+0A1Ch], 0"
          },
          {
            "addr": "14793fb4d",
            "instruction": "mov byte ptr [rcx+0A20h], 0"
          },
          {
            "addr": "14793fb54",
            "instruction": "mov qword ptr [rcx+0A28h], 0"
          },
          {
            "addr": "14793fb5f",
            "instruction": "mov qword ptr [rcx+700h], 0"
          },
          {
            "addr": "14793fb6a",
            "instruction": "mov qword ptr [rcx+0A30h], 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "14793fb75",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793fb78",
            "instruction": "movups xmmword ptr [rcx+0A38h], xmm0"
          },
          {
            "addr": "14793fb7f",
            "instruction": "movups xmmword ptr [rcx+0A48h], xmm0"
          },
          {
            "addr": "14793fb86",
            "instruction": "mov qword ptr [rcx+0A58h], 0"
          },
          {
            "addr": "14793fb91",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793fb98",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793fb9b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793fb9f",
            "instruction": "mov edx, 10h",
            "label": "loc_14793FB9F"
          },
          {
            "addr": "14793fba4",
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
            "addr": "14793fbaa",
            "instruction": "nop"
          },
          {
            "addr": "14793fbab",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793fbae",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793fbb1",
            "instruction": "jz loc_14794119D",
            "refs": [
              {
                "addr": "0x14794119d",
                "name": "loc_14794119D"
              }
            ]
          },
          {
            "addr": "14793fbb7",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_14793FBB7"
          },
          {
            "addr": "14793fbbe",
            "instruction": "lea rcx, [rax+0A38h]"
          },
          {
            "addr": "14793fbc5",
            "instruction": "mov qword ptr [rdi+8], 0"
          },
          {
            "addr": "14793fbcd",
            "instruction": "mov [rax+0A38h], rdi"
          },
          {
            "addr": "14793fbd4",
            "instruction": "mov [rbp+770h+var_1F0], rcx"
          },
          {
            "addr": "14793fbdb",
            "instruction": "mov [rdi], rcx"
          },
          {
            "addr": "14793fbde",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793fbe1",
            "instruction": "movups xmmword ptr [rax+0A70h], xmm0"
          },
          {
            "addr": "14793fbe8",
            "instruction": "movups xmmword ptr [rax+0A60h], xmm0"
          },
          {
            "addr": "14793fbef",
            "instruction": "mov qword ptr [rax+0A80h], 0"
          },
          {
            "addr": "14793fbfa",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793fc01",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793fc04",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793fc08",
            "instruction": "mov edx, 10h",
            "label": "loc_14793FC08"
          },
          {
            "addr": "14793fc0d",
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
            "addr": "14793fc13",
            "instruction": "nop"
          },
          {
            "addr": "14793fc14",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793fc17",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793fc1a",
            "instruction": "jz loc_1479411AD",
            "refs": [
              {
                "addr": "0x1479411ad",
                "name": "loc_1479411AD"
              }
            ]
          },
          {
            "addr": "14793fc20",
            "instruction": "mov rcx, [rbp+770h+var_60]",
            "label": "loc_14793FC20"
          },
          {
            "addr": "14793fc27",
            "instruction": "lea rax, [rcx+0A60h]"
          },
          {
            "addr": "14793fc2e",
            "instruction": "mov qword ptr [rdi+8], 0"
          },
          {
            "addr": "14793fc36",
            "instruction": "mov [rcx+0A60h], rdi"
          },
          {
            "addr": "14793fc3d",
            "instruction": "mov [rbp+770h+var_1E8], rax"
          },
          {
            "addr": "14793fc44",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "14793fc47",
            "instruction": "lea rax, [rcx+0A88h]"
          },
          {
            "addr": "14793fc4e",
            "instruction": "mov [rbp+770h+var_1E0], rax"
          },
          {
            "addr": "14793fc55",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793fc58",
            "instruction": "movups xmmword ptr [rcx+0A88h], xmm0"
          },
          {
            "addr": "14793fc5f",
            "instruction": "lea rdx, [rcx+0A98h]"
          },
          {
            "addr": "14793fc66",
            "instruction": "lea rax, off_150271E50",
            "refs": [
              {
                "addr": "0x150271e50",
                "name": "off_150271E50"
              }
            ]
          },
          {
            "addr": "14793fc6d",
            "instruction": "mov [rcx+0A98h], rax"
          },
          {
            "addr": "14793fc74",
            "instruction": "mov [rbp+770h+var_1B0], rdx"
          },
          {
            "addr": "14793fc7b",
            "instruction": "mov [rcx+0AD0h], rdx"
          },
          {
            "addr": "14793fc82",
            "instruction": "lea rax, [rcx+0AD8h]"
          },
          {
            "addr": "14793fc89",
            "instruction": "mov [rbp+770h+var_1D8], rax"
          },
          {
            "addr": "14793fc90",
            "instruction": "movups xmmword ptr [rcx+0AD8h], xmm0"
          },
          {
            "addr": "14793fc97",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793fc9e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793fca1",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793fca5",
            "instruction": "mov edx, 60h ; '`'",
            "label": "loc_14793FCA5"
          },
          {
            "addr": "14793fcaa",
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
            "addr": "14793fcb0",
            "instruction": "nop"
          },
          {
            "addr": "14793fcb1",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14793fcb4",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793fcb7",
            "instruction": "jz loc_1479411BD",
            "refs": [
              {
                "addr": "0x1479411bd",
                "name": "loc_1479411BD"
              }
            ]
          },
          {
            "addr": "14793fcbd",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_14793FCBD"
          },
          {
            "addr": "14793fcc0",
            "instruction": "movaps xmmword ptr [rdi], xmm0"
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "14793fcc3",
            "instruction": "movaps xmmword ptr [rdi+50h], xmm0"
          },
          {
            "addr": "14793fcc7",
            "instruction": "movaps xmmword ptr [rdi+40h], xmm0"
          },
          {
            "addr": "14793fccb",
            "instruction": "movaps xmmword ptr [rdi+30h], xmm0"
          },
          {
            "addr": "14793fccf",
            "instruction": "movaps xmmword ptr [rdi+20h], xmm0"
          },
          {
            "addr": "14793fcd3",
            "instruction": "movaps xmmword ptr [rdi+10h], xmm0"
          },
          {
            "addr": "14793fcd7",
            "instruction": "lea rax, off_150288560",
            "refs": [
              {
                "addr": "0x150288560",
                "name": "off_150288560"
              }
            ]
          },
          {
            "addr": "14793fcde",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "14793fce1",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "14793fce8",
            "instruction": "mov [rax+0AE8h], rdi"
          },
          {
            "addr": "14793fcef",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14793fcf6",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793fcf9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793fcfd",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "14793fd04",
            "instruction": "mov [rbp+770h+var_B8], rdi"
          },
          {
            "addr": "14793fd0b",
            "instruction": "mov edx, 60h ; '`'",
            "label": "loc_14793FD0B"
          },
          {
            "addr": "14793fd10",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "14793fd13",
            "instruction": "nop"
          },
          {
            "addr": "14793fd14",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793fd17",
            "instruction": "jz loc_1479411CD",
            "refs": [
              {
                "addr": "0x1479411cd",
                "name": "loc_1479411CD"
              }
            ]
          },
          {
            "addr": "14793fd1d",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_14793FD1D"
          },
          {
            "addr": "14793fd20",
            "instruction": "movaps xmmword ptr [rax], xmm0"
          },
          {
            "addr": "14793fd23",
            "instruction": "movaps xmmword ptr [rax+50h], xmm0"
          },
          {
            "addr": "14793fd27",
            "instruction": "movaps xmmword ptr [rax+40h], xmm0"
          },
          {
            "addr": "14793fd2b",
            "instruction": "movaps xmmword ptr [rax+30h], xmm0"
          },
          {
            "addr": "14793fd2f",
            "instruction": "movaps xmmword ptr [rax+20h], xmm0"
          },
          {
            "addr": "14793fd33",
            "instruction": "movaps xmmword ptr [rax+10h], xmm0"
          },
          {
            "addr": "14793fd37",
            "instruction": "lea rcx, off_150288560",
            "refs": [
              {
                "addr": "0x150288560",
                "name": "off_150288560"
              }
            ]
          },
          {
            "addr": "14793fd3e",
            "instruction": "mov [rax], rcx"
          },
          {
            "addr": "14793fd41",
            "instruction": "mov rcx, [rbp+770h+var_60]"
          },
          {
            "addr": "14793fd48",
            "instruction": "mov [rcx+0AF0h], rax"
          },
          {
            "addr": "14793fd4f",
            "instruction": "movups xmmword ptr [rcx+0AF8h], xmm0"
          },
          {
            "addr": "14793fd56",
            "instruction": "movups xmmword ptr [rcx+0B08h], xmm0"
          },
          {
            "addr": "14793fd5d",
            "instruction": "mov qword ptr [rcx+0B18h], 0"
          },
          {
            "addr": "14793fd68",
            "instruction": "mov dword ptr [rcx+0B20h], 3F800000h"
          },
          {
            "addr": "14793fd72",
            "instruction": "mov rax, [rsi+48h]"
          },
          {
            "addr": "14793fd76",
            "instruction": "mov [rcx+0B28h], rax"
          },
          {
            "addr": "14793fd7d",
            "instruction": "mov qword ptr [rcx+0B30h], 0"
          },
          {
            "addr": "14793fd88",
            "instruction": "mov rax, [rsi+40h]"
          },
          {
            "addr": "14793fd8c",
            "instruction": "movups xmmword ptr [rcx+0B38h], xmm0"
          },
          {
            "addr": "14793fd93",
            "instruction": "mov rdx, [rax+8]"
          },
          {
            "addr": "14793fd97",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "14793fd9a",
            "instruction": "jz short loc_14793FDA0",
            "refs": [
              {
                "addr": "0x14793fda0",
                "name": "loc_14793FDA0"
              }
            ]
          },
          {
            "addr": "14793fd9c",
            "instruction": "lock inc dword ptr [rdx+8]"
          },
          {
            "addr": "14793fda0",
            "instruction": "lea rdx, [rcx+0AF8h]",
            "label": "loc_14793FDA0"
          },
          {
            "addr": "14793fda7",
            "instruction": "mov [rbp+770h+var_80], rdx"
          },
          {
            "addr": "14793fdae",
            "instruction": "lea rdx, [rcx+0B38h]"
          },
          {
            "addr": "14793fdb5",
            "instruction": "mov [rbp+770h+var_1D0], rdx"
          },
          {
            "addr": "14793fdbc",
            "instruction": "mov rdx, [rax]"
          },
          {
            "addr": "14793fdbf",
            "instruction": "mov [rcx+0B38h], rdx"
          },
          {
            "addr": "14793fdc6",
            "instruction": "mov rdx, [rax+8]"
          },
          {
            "addr": "14793fdca",
            "instruction": "mov [rcx+0B40h], rdx"
          },
          {
            "addr": "14793fdd1",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14793fdd5",
            "instruction": "mov [rcx+0B48h], rax"
          },
          {
            "addr": "14793fddc",
            "instruction": "lea rax, [rcx+0B50h]"
          },
          {
            "addr": "14793fde3",
            "instruction": "mov [rbp+770h+var_1C8], rax"
          },
          {
            "addr": "14793fdea",
            "instruction": "movups xmmword ptr [rcx+0B50h], xmm0"
          },
          {
            "addr": "14793fdf1",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14793fdf4",
            "instruction": "mov rax, [rax+440h]"
          },
          {
            "addr": "14793fdfb",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_14793FDFB",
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
            "addr": "14793fe01",
            "instruction": "nop"
          },
          {
            "addr": "14793fe02",
            "instruction": "mov ebx, eax"
          },
          {
            "addr": "14793fe04",
            "instruction": "lea rdi, stru_153958C80",
            "refs": [
              {
                "addr": "0x153958c80",
                "name": "stru_153958C80"
              }
            ]
          },
          {
            "addr": "14793fe0b",
            "instruction": "mov rcx, rdi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "14793fe0e",
            "instruction": "call AcquireSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e08",
                "name": "AcquireSRWLockShared"
              }
            ]
          },
          {
            "addr": "14793fe13",
            "instruction": "lock inc cs:qword_153958CE0",
            "refs": [
              {
                "addr": "0x153958ce0",
                "name": "qword_153958CE0"
              }
            ]
          },
          {
            "addr": "14793fe1b",
            "instruction": "mov rcx, rdi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "14793fe1e",
            "instruction": "call ReleaseSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e2c",
                "name": "ReleaseSRWLockShared"
              }
            ]
          },
          {
            "addr": "14793fe23",
            "instruction": "mov rax, qword ptr cs:xmmword_153958CE8",
            "refs": [
              {
                "addr": "0x153958ce8",
                "name": "xmmword_153958CE8"
              }
            ]
          },
          {
            "addr": "14793fe2a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14793fe2d",
            "instruction": "jz short loc_14793FE62",
            "refs": [
              {
                "addr": "0x14793fe62",
                "name": "loc_14793FE62"
              }
            ]
          },
          {
            "addr": "14793fe2f",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "14793fe32",
            "instruction": "jnz short loc_14793FE62",
            "refs": [
              {
                "addr": "0x14793fe62",
                "name": "loc_14793FE62"
              }
            ]
          },
          {
            "addr": "14793fe34",
            "instruction": "mov rcx, qword ptr cs:xmmword_153958CE8+8"
          },
          {
            "addr": "14793fe3b",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14793fe3e",
            "instruction": "mov r8, [rbp+770h+var_60]"
          },
          {
            "addr": "14793fe45",
            "instruction": "jz loc_147940A80",
            "refs": [
              {
                "addr": "0x147940a80",
                "name": "loc_147940A80"
              }
            ]
          },
          {
            "addr": "14793fe4b",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "14793fe4f",
            "instruction": "mov rax, qword ptr cs:xmmword_153958CE8",
            "refs": [
              {
                "addr": "0x153958ce8",
                "name": "xmmword_153958CE8"
              }
            ]
          },
          {
            "addr": "14793fe56",
            "instruction": "mov rdx, qword ptr cs:xmmword_153958CE8+8"
          },
          {
            "addr": "14793fe5d",
            "instruction": "jmp loc_147940A82",
            "refs": [
              {
                "addr": "0x147940a82",
                "name": "loc_147940A82"
              }
            ]
          },
          {
            "addr": "14793fe62",
            "instruction": "mov [rbp+770h+SRWLock], 0",
            "label": "loc_14793FE62"
          },
          {
            "addr": "14793fe6a",
            "instruction": "mov byte ptr [rbp+770h+SRWLock+8], 0"
          },
          {
            "addr": "14793fe6e",
            "instruction": "movups [rbp+770h+var_7A0], xmm6"
          },
          {
            "addr": "14793fe72",
            "instruction": "mov [rbp+770h+var_790], 0"
          },
          {
            "addr": "14793fe7a",
            "instruction": "lea rcx, stru_153958C80; SRWLock",
            "comments": [
              "SRWLock"
            ],
            "refs": [
              {
                "addr": "0x153958c80",
                "name": "stru_153958C80"
              }
            ]
          },
          {
            "addr": "14793fe81",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "14793fe86",
            "instruction": "movaps [rbp+770h+var_150], xmm6"
          },
          {
            "addr": "14793fe8d",
            "instruction": "mov [rbp+770h+var_140], 0"
          },
          {
            "addr": "14793fe98",
            "instruction": "mov r8, [rbp+770h+var_60]"
          },
          {
            "addr": "14793fe9f",
            "instruction": "mov rax, cs:qword_1539592D0",
            "label": "loc_14793FE9F",
            "refs": [
              {
                "addr": "0x1539592d0",
                "name": "qword_1539592D0"
              }
            ]
          },
          {
            "addr": "14793fea6",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "14793feac",
            "instruction": "mov rax, qword ptr [rbp+770h+var_150]"
          },
          {
            "addr": "14793feb3",
            "instruction": "lea r15, [r8+0B60h]",
            "label": "loc_14793FEB3"
          },
          {
            "addr": "14793feba",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "14793febd",
            "instruction": "jnz short loc_14793FECC",
            "refs": [
              {
                "addr": "0x14793fecc",
                "name": "loc_14793FECC"
              }
            ]
          },
          {
            "addr": "14793febf",
            "instruction": "mov rax, cs:qword_1539592D8",
            "refs": [
              {
                "addr": "0x1539592d8",
                "name": "qword_1539592D8"
              }
            ]
          },
          {
            "addr": "14793fec6",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "14793fecc",
            "instruction": "mov rdx, [rbp+770h+var_140]",
            "label": "loc_14793FECC"
          },
          {
            "addr": "14793fed3",
            "instruction": "mov rcx, r15",
            "label": "loc_14793FED3"
          },
          {
            "addr": "14793fed6",
            "instruction": "mov r8d, ebx"
          },
          {
            "addr": "14793fed9",
            "instruction": "call sub_148C4F9C0",
            "refs": [
              {
                "addr": "0x148c4f9c0",
                "name": "sub_148C4F9C0"
              }
            ]
          },
          {
            "addr": "14793fede",
            "instruction": "nop"
          },
          {
            "addr": "14793fedf",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_14793FEDF"
          },
          {
            "addr": "14793fee6",
            "instruction": "mov qword ptr [rax+0B68h], 0"
          },
          {
            "addr": "14793fef1",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14793fef4",
            "instruction": "mov rdi, qword ptr [rbp+770h+var_150+8]"
          },
          {
            "addr": "14793fefb",
            "instruction": "movaps [rbp+770h+var_150], xmm0"
          },
          {
            "addr": "14793ff02",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14793ff05",
            "instruction": "jz short loc_14793FF76",
            "refs": [
              {
                "addr": "0x14793ff76",
                "name": "loc_14793FF76"
              }
            ]
          },
          {
            "addr": "14793ff07",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14793ff0b",
            "instruction": "jnz short loc_14793FF32",
            "refs": [
              {
                "addr": "0x14793ff32",
                "name": "loc_14793FF32"
              }
            ]
          },
          {
            "addr": "14793ff0d",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ff10",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793ff13",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ff16",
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
            "addr": "14793ff1c",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14793ff20",
            "instruction": "jnz short loc_14793FF32",
            "refs": [
              {
                "addr": "0x14793ff32",
                "name": "loc_14793FF32"
              }
            ]
          },
          {
            "addr": "14793ff22",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ff25",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793ff29",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ff2c",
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
            "addr": "14793ff32",
            "instruction": "mov rdi, qword ptr [rbp+770h+var_150+8]",
            "label": "loc_14793FF32"
          },
          {
            "addr": "14793ff39",
            "instruction": "mov [rbp+770h+var_140], 0"
          },
          {
            "addr": "14793ff44",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14793ff47",
            "instruction": "jz short loc_14793FF81",
            "refs": [
              {
                "addr": "0x14793ff81",
                "name": "loc_14793FF81"
              }
            ]
          },
          {
            "addr": "14793ff49",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14793ff4d",
            "instruction": "jnz short loc_14793FF81",
            "refs": [
              {
                "addr": "0x14793ff81",
                "name": "loc_14793FF81"
              }
            ]
          },
          {
            "addr": "14793ff4f",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ff52",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793ff55",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ff58",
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
            "addr": "14793ff5e",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14793ff62",
            "instruction": "jnz short loc_14793FF81",
            "refs": [
              {
                "addr": "0x14793ff81",
                "name": "loc_14793FF81"
              }
            ]
          },
          {
            "addr": "14793ff64",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ff67",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793ff6b",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ff6e",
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
            "addr": "14793ff74",
            "instruction": "jmp short loc_14793FF81",
            "refs": [
              {
                "addr": "0x14793ff81",
                "name": "loc_14793FF81"
              }
            ]
          },
          {
            "addr": "14793ff76",
            "instruction": "mov [rbp+770h+var_140], 0",
            "label": "loc_14793FF76"
          },
          {
            "addr": "14793ff81",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_14793FF81"
          },
          {
            "addr": "14793ff84",
            "instruction": "mov rdi, qword ptr [rbp+770h+var_7A0+8]"
          },
          {
            "addr": "14793ff88",
            "instruction": "movups [rbp+770h+var_7A0], xmm0"
          },
          {
            "addr": "14793ff8c",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14793ff8f",
            "instruction": "jz short loc_14793FFFA",
            "refs": [
              {
                "addr": "0x14793fffa",
                "name": "loc_14793FFFA"
              }
            ]
          },
          {
            "addr": "14793ff91",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14793ff95",
            "instruction": "jnz short loc_14793FFBC",
            "refs": [
              {
                "addr": "0x14793ffbc",
                "name": "loc_14793FFBC"
              }
            ]
          },
          {
            "addr": "14793ff97",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ff9a",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793ff9d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ffa0",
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
            "addr": "14793ffa6",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14793ffaa",
            "instruction": "jnz short loc_14793FFBC",
            "refs": [
              {
                "addr": "0x14793ffbc",
                "name": "loc_14793FFBC"
              }
            ]
          },
          {
            "addr": "14793ffac",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ffaf",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793ffb3",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ffb6",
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
            "addr": "14793ffbc",
            "instruction": "mov rdi, qword ptr [rbp+770h+var_7A0+8]",
            "label": "loc_14793FFBC"
          },
          {
            "addr": "14793ffc0",
            "instruction": "mov [rbp+770h+var_790], 0"
          },
          {
            "addr": "14793ffc8",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14793ffcb",
            "instruction": "jz short loc_147940002",
            "refs": [
              {
                "addr": "0x147940002",
                "name": "loc_147940002"
              }
            ]
          },
          {
            "addr": "14793ffcd",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "14793ffd1",
            "instruction": "jnz short loc_147940002",
            "refs": [
              {
                "addr": "0x147940002",
                "name": "loc_147940002"
              }
            ]
          },
          {
            "addr": "14793ffd3",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ffd6",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14793ffd9",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793ffdc",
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
            "addr": "14793ffe2",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "14793ffe6",
            "instruction": "jnz short loc_147940002",
            "refs": [
              {
                "addr": "0x147940002",
                "name": "loc_147940002"
              }
            ]
          },
          {
            "addr": "14793ffe8",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14793ffeb",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14793ffef",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14793fff2",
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
            "addr": "14793fff8",
            "instruction": "jmp short loc_147940002",
            "refs": [
              {
                "addr": "0x147940002",
                "name": "loc_147940002"
              }
            ]
          },
          {
            "addr": "14793fffa",
            "instruction": "mov [rbp+770h+var_790], 0",
            "label": "loc_14793FFFA"
          },
          {
            "addr": "147940002",
            "instruction": "mov [rbp+770h+var_1C0], r15",
            "label": "loc_147940002"
          },
          {
            "addr": "147940009",
            "instruction": "cmp byte ptr [rbp+770h+SRWLock+8], 1"
          },
          {
            "addr": "14794000d",
            "instruction": "jnz short loc_147940018",
            "refs": [
              {
                "addr": "0x147940018",
                "name": "loc_147940018"
              }
            ]
          },
          {
            "addr": "14794000f",
            "instruction": "mov rcx, [rbp+770h+SRWLock]; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "147940013",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "147940018",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_147940018",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14794001f",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940022",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940026",
            "instruction": "mov edx, 40h ; '@'",
            "label": "loc_147940026"
          },
          {
            "addr": "14794002b",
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
            "addr": "147940031",
            "instruction": "nop"
          },
          {
            "addr": "147940032",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "147940035",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940038",
            "instruction": "jz loc_1479411E9",
            "refs": [
              {
                "addr": "0x1479411e9",
                "name": "loc_1479411E9"
              }
            ]
          },
          {
            "addr": "14794003e",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_14794003E"
          },
          {
            "addr": "147940041",
            "instruction": "movups xmmword ptr [rdi+30h], xmm0"
          },
          {
            "addr": "147940045",
            "instruction": "movups xmmword ptr [rdi+20h], xmm0"
          },
          {
            "addr": "147940049",
            "instruction": "movups xmmword ptr [rdi+10h], xmm0"
          },
          {
            "addr": "14794004d",
            "instruction": "mov [rbp+770h+var_68], rdi"
          },
          {
            "addr": "147940054",
            "instruction": "movups xmmword ptr [rdi], xmm0"
          },
          {
            "addr": "147940057",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14794005e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940061",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940065",
            "instruction": "mov edx, 0C0h",
            "label": "loc_147940065"
          },
          {
            "addr": "14794006a",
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
            "addr": "147940070",
            "instruction": "nop"
          },
          {
            "addr": "147940071",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "147940074",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940077",
            "instruction": "jz loc_1479411F9",
            "refs": [
              {
                "addr": "0x1479411f9",
                "name": "loc_1479411F9"
              }
            ]
          },
          {
            "addr": "14794007d",
            "instruction": "mov rax, [rbp+770h+var_68]",
            "label": "loc_14794007D"
          },
          {
            "addr": "147940084",
            "instruction": "lea rcx, [rax+8]"
          },
          {
            "addr": "147940088",
            "instruction": "mov [rbp+770h+var_88], rcx"
          },
          {
            "addr": "14794008f",
            "instruction": "mov [rdi], rdi"
          },
          {
            "addr": "147940092",
            "instruction": "mov [rdi+8], rdi"
          },
          {
            "addr": "147940096",
            "instruction": "mov [rax+8], rdi"
          },
          {
            "addr": "14794009a",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "14794009d",
            "instruction": "add rcx, 18h"
          },
          {
            "addr": "1479400a1",
            "instruction": "mov [rbp+770h+var_78], rcx"
          },
          {
            "addr": "1479400a8",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479400ab",
            "instruction": "movups xmmword ptr [rax+18h], xmm0"
          },
          {
            "addr": "1479400af",
            "instruction": "mov qword ptr [rax+28h], 0"
          },
          {
            "addr": "1479400b7",
            "instruction": "mov qword ptr [rax+30h], 7"
          },
          {
            "addr": "1479400bf",
            "instruction": "mov qword ptr [rax+38h], 8"
          },
          {
            "addr": "1479400c7",
            "instruction": "mov dword ptr [rax], 3F800000h"
          },
          {
            "addr": "1479400cd",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479400d4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479400d7",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479400db",
            "instruction": "mov edx, 80h",
            "label": "loc_1479400DB"
          },
          {
            "addr": "1479400e0",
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
            "addr": "1479400e6",
            "instruction": "nop"
          },
          {
            "addr": "1479400e7",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "1479400ea",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479400ed",
            "instruction": "jz loc_147941209",
            "refs": [
              {
                "addr": "0x147941209",
                "name": "loc_147941209"
              }
            ]
          },
          {
            "addr": "1479400f3",
            "instruction": "mov r12, [rbp+770h+var_68]",
            "label": "loc_1479400F3"
          },
          {
            "addr": "1479400fa",
            "instruction": "mov rcx, [r12+18h]"
          },
          {
            "addr": "1479400ff",
            "instruction": "mov rdx, [r12+28h]"
          },
          {
            "addr": "147940104",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "147940107",
            "instruction": "mov r15, [rbp+770h+var_60]"
          },
          {
            "addr": "14794010e",
            "instruction": "jz short loc_14794013A",
            "refs": [
              {
                "addr": "0x14794013a",
                "name": "loc_14794013A"
              }
            ]
          },
          {
            "addr": "147940110",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "147940117",
            "instruction": "jb short loc_147940135",
            "refs": [
              {
                "addr": "0x147940135",
                "name": "loc_147940135"
              }
            ]
          },
          {
            "addr": "147940119",
            "instruction": "mov rax, [rcx-8]"
          },
          {
            "addr": "14794011d",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "147940121",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "147940124",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "147940128",
            "instruction": "jnb loc_1479412E3",
            "refs": [
              {
                "addr": "0x1479412e3",
                "name": "loc_1479412E3"
              }
            ]
          },
          {
            "addr": "14794012e",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "147940132",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "147940135",
            "instruction": "call sub_1500BAE10",
            "label": "loc_147940135",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14794013a",
            "instruction": "lea rax, [r15+0B70h]",
            "label": "loc_14794013A"
          },
          {
            "addr": "147940141",
            "instruction": "mov [rbp+770h+var_1A8], rax"
          },
          {
            "addr": "147940148",
            "instruction": "mov [r12+18h], rbx"
          },
          {
            "addr": "14794014d",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "147940150",
            "instruction": "sub rax, 0FFFFFFFFFFFFFF80h"
          },
          {
            "addr": "147940154",
            "instruction": "mov [r12+20h], rax"
          },
          {
            "addr": "147940159",
            "instruction": "mov [r12+28h], rax"
          },
          {
            "addr": "14794015e",
            "instruction": "mov [rbx], rdi"
          },
          {
            "addr": "147940161",
            "instruction": "mov [rbx+8], rdi"
          },
          {
            "addr": "147940165",
            "instruction": "mov [rbx+10h], rdi"
          },
          {
            "addr": "147940169",
            "instruction": "mov [rbx+18h], rdi"
          },
          {
            "addr": "14794016d",
            "instruction": "mov [rbx+20h], rdi"
          },
          {
            "addr": "147940171",
            "instruction": "mov [rbx+28h], rdi"
          },
          {
            "addr": "147940175",
            "instruction": "mov [rbx+30h], rdi"
          },
          {
            "addr": "147940179",
            "instruction": "mov [rbx+38h], rdi"
          },
          {
            "addr": "14794017d",
            "instruction": "mov [rbx+40h], rdi"
          },
          {
            "addr": "147940181",
            "instruction": "mov [rbx+48h], rdi"
          },
          {
            "addr": "147940185",
            "instruction": "mov [rbx+50h], rdi"
          },
          {
            "addr": "147940189",
            "instruction": "mov [rbx+58h], rdi"
          },
          {
            "addr": "14794018d",
            "instruction": "mov [rbx+60h], rdi"
          },
          {
            "addr": "147940191",
            "instruction": "mov [rbx+68h], rdi"
          },
          {
            "addr": "147940195",
            "instruction": "mov [rbx+70h], rdi"
          },
          {
            "addr": "147940199",
            "instruction": "mov [rbx+78h], rdi"
          },
          {
            "addr": "14794019d",
            "instruction": "mov [r15+0B70h], r12"
          },
          {
            "addr": "1479401a4",
            "instruction": "mov rax, [rsi+10h]"
          },
          {
            "addr": "1479401a8",
            "instruction": "lea rcx, off_15057A660",
            "refs": [
              {
                "addr": "0x15057a660",
                "name": "off_15057A660"
              }
            ]
          },
          {
            "addr": "1479401af",
            "instruction": "mov [r15+0B78h], rcx"
          },
          {
            "addr": "1479401b6",
            "instruction": "mov [r15+0B80h], r15"
          },
          {
            "addr": "1479401bd",
            "instruction": "mov [r15+0B88h], rax"
          },
          {
            "addr": "1479401c4",
            "instruction": "mov rcx, [rsi]"
          },
          {
            "addr": "1479401c7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479401ca",
            "instruction": "mov rax, [rax+410h]"
          },
          {
            "addr": "1479401d1",
            "instruction": "lea rdx, [rbp+770h+SRWLock]",
            "label": "loc_1479401D1"
          },
          {
            "addr": "1479401d5",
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
            "addr": "1479401db",
            "instruction": "nop"
          },
          {
            "addr": "1479401dc",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479401e3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479401e6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479401ea",
            "instruction": "mov edx, 68h ; 'h'",
            "label": "loc_1479401EA"
          },
          {
            "addr": "1479401ef",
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
            "addr": "1479401f5",
            "instruction": "nop"
          },
          {
            "addr": "1479401f6",
            "instruction": "mov rdi, rax",
            "label": "loc_1479401F6"
          },
          {
            "addr": "1479401f9",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479401fc",
            "instruction": "jz loc_147941219",
            "refs": [
              {
                "addr": "0x147941219",
                "name": "loc_147941219"
              }
            ]
          },
          {
            "addr": "147940202",
            "instruction": "mov [rdi+8], r14",
            "label": "loc_147940202"
          },
          {
            "addr": "147940206",
            "instruction": "lea rax, off_1503A0560",
            "refs": [
              {
                "addr": "0x1503a0560",
                "name": "off_1503A0560"
              }
            ]
          },
          {
            "addr": "14794020d",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "147940210",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147940213",
            "instruction": "movups xmmword ptr [rdi+18h], xmm0"
          },
          {
            "addr": "147940217",
            "instruction": "lea rax, off_15036ECB0",
            "refs": [
              {
                "addr": "0x15036ecb0",
                "name": "off_15036ECB0"
              }
            ]
          },
          {
            "addr": "14794021e",
            "instruction": "mov [rdi+10h], rax"
          },
          {
            "addr": "147940222",
            "instruction": "mov rax, [rbp+770h+SRWLock]"
          },
          {
            "addr": "147940226",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940229",
            "instruction": "jnz short loc_14794023C",
            "refs": [
              {
                "addr": "0x14794023c",
                "name": "loc_14794023C"
              }
            ]
          },
          {
            "addr": "14794022b",
            "instruction": "mov rax, cs:qword_153959168",
            "refs": [
              {
                "addr": "0x153959168",
                "name": "qword_153959168"
              }
            ]
          },
          {
            "addr": "147940232",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "147940238",
            "instruction": "mov rax, [rbp+770h+SRWLock]"
          },
          {
            "addr": "14794023c",
            "instruction": "lea rcx, [rdi+28h]",
            "label": "loc_14794023C"
          },
          {
            "addr": "147940240",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "147940243",
            "instruction": "mov r15, [rbp+770h+var_60]"
          },
          {
            "addr": "14794024a",
            "instruction": "jnz short loc_147940259",
            "refs": [
              {
                "addr": "0x147940259",
                "name": "loc_147940259"
              }
            ]
          },
          {
            "addr": "14794024c",
            "instruction": "mov rax, cs:qword_153959170",
            "refs": [
              {
                "addr": "0x153959170",
                "name": "qword_153959170"
              }
            ]
          },
          {
            "addr": "147940253",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "147940259",
            "instruction": "mov rax, rdi",
            "label": "loc_147940259"
          },
          {
            "addr": "14794025c",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "147940260",
            "instruction": "mov rdx, qword ptr [rbp+770h+var_7A0]"
          },
          {
            "addr": "147940264",
            "instruction": "movups xmmword ptr [rcx], xmm0"
          },
          {
            "addr": "147940267",
            "instruction": "mov rcx, [rdx+108h]"
          },
          {
            "addr": "14794026e",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147940271",
            "instruction": "jz short loc_147940286",
            "refs": [
              {
                "addr": "0x147940286",
                "name": "loc_147940286"
              }
            ]
          },
          {
            "addr": "147940273",
            "instruction": "mov rdx, [rdx+100h]"
          },
          {
            "addr": "14794027a",
            "instruction": "mov [rdi+28h], rdx"
          },
          {
            "addr": "14794027e",
            "instruction": "mov [rdi+30h], rcx"
          },
          {
            "addr": "147940282",
            "instruction": "lock inc dword ptr [rcx+0Ch]"
          },
          {
            "addr": "147940286",
            "instruction": "mov byte ptr [rdi+38h], 0",
            "label": "loc_147940286"
          },
          {
            "addr": "14794028a",
            "instruction": "movups xmmword ptr [rdi+40h], xmm0"
          },
          {
            "addr": "14794028e",
            "instruction": "movups xmmword ptr [rdi+50h], xmm0"
          },
          {
            "addr": "147940292",
            "instruction": "mov qword ptr [rdi+60h], 0"
          },
          {
            "addr": "14794029a",
            "instruction": "mov [r15+0B90h], rax"
          },
          {
            "addr": "1479402a1",
            "instruction": "mov [r15+0B98h], rdi"
          },
          {
            "addr": "1479402a8",
            "instruction": "mov rcx, [rdi+20h]"
          },
          {
            "addr": "1479402ac",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479402af",
            "instruction": "jz short loc_1479402B7",
            "refs": [
              {
                "addr": "0x1479402b7",
                "name": "loc_1479402B7"
              }
            ]
          },
          {
            "addr": "1479402b1",
            "instruction": "cmp dword ptr [rcx+8], 0"
          },
          {
            "addr": "1479402b5",
            "instruction": "jnz short loc_147940323",
            "refs": [
              {
                "addr": "0x147940323",
                "name": "loc_147940323"
              }
            ]
          },
          {
            "addr": "1479402b7",
            "instruction": "lock inc dword ptr [rdi+8]",
            "label": "loc_1479402B7"
          },
          {
            "addr": "1479402bb",
            "instruction": "mov rbx, [r15+0B98h]"
          },
          {
            "addr": "1479402c2",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "1479402c5",
            "instruction": "jz short loc_1479402CD",
            "refs": [
              {
                "addr": "0x1479402cd",
                "name": "loc_1479402CD"
              }
            ]
          },
          {
            "addr": "1479402c7",
            "instruction": "lock inc dword ptr [rbx+0Ch]"
          },
          {
            "addr": "1479402cb",
            "instruction": "jmp short loc_1479402CF",
            "refs": [
              {
                "addr": "0x1479402cf",
                "name": "loc_1479402CF"
              }
            ]
          },
          {
            "addr": "1479402cd",
            "instruction": "xor eax, eax",
            "label": "loc_1479402CD"
          },
          {
            "addr": "1479402cf",
            "instruction": "mov [rdi+18h], rax",
            "label": "loc_1479402CF"
          },
          {
            "addr": "1479402d3",
            "instruction": "mov rcx, [rdi+20h]"
          },
          {
            "addr": "1479402d7",
            "instruction": "mov [rdi+20h], rbx"
          },
          {
            "addr": "1479402db",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479402de",
            "instruction": "jz short loc_1479402F3",
            "refs": [
              {
                "addr": "0x1479402f3",
                "name": "loc_1479402F3"
              }
            ]
          },
          {
            "addr": "1479402e0",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1479402e4",
            "instruction": "jnz short loc_1479402F3",
            "refs": [
              {
                "addr": "0x1479402f3",
                "name": "loc_1479402F3"
              }
            ]
          },
          {
            "addr": "1479402e6",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479402e9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479402ed",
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
            "addr": "1479402f3",
            "instruction": "test rbx, rbx",
            "label": "loc_1479402F3"
          },
          {
            "addr": "1479402f6",
            "instruction": "jz short loc_147940323",
            "refs": [
              {
                "addr": "0x147940323",
                "name": "loc_147940323"
              }
            ]
          },
          {
            "addr": "1479402f8",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "1479402fc",
            "instruction": "jnz short loc_147940323",
            "refs": [
              {
                "addr": "0x147940323",
                "name": "loc_147940323"
              }
            ]
          },
          {
            "addr": "1479402fe",
            "instruction": "mov rax, [rbx]"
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "147940301",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147940304",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "147940307",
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
            "addr": "14794030d",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "147940311",
            "instruction": "jnz short loc_147940323",
            "refs": [
              {
                "addr": "0x147940323",
                "name": "loc_147940323"
              }
            ]
          },
          {
            "addr": "147940313",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "147940316",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14794031a",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "14794031d",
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
            "addr": "147940323",
            "instruction": "mov rdi, [rbp+770h+SRWLock+8]",
            "label": "loc_147940323"
          },
          {
            "addr": "147940327",
            "instruction": "movups xmmword ptr [rbp+770h+SRWLock], xmm6"
          },
          {
            "addr": "14794032b",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14794032e",
            "instruction": "jz short loc_147940397",
            "refs": [
              {
                "addr": "0x147940397",
                "name": "loc_147940397"
              }
            ]
          },
          {
            "addr": "147940330",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "147940334",
            "instruction": "jnz short loc_14794035B",
            "refs": [
              {
                "addr": "0x14794035b",
                "name": "loc_14794035B"
              }
            ]
          },
          {
            "addr": "147940336",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "147940339",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14794033c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14794033f",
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
            "addr": "147940345",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "147940349",
            "instruction": "jnz short loc_14794035B",
            "refs": [
              {
                "addr": "0x14794035b",
                "name": "loc_14794035B"
              }
            ]
          },
          {
            "addr": "14794034b",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14794034e",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940352",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "147940355",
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
            "addr": "14794035b",
            "instruction": "mov rdi, [rbp+770h+SRWLock+8]",
            "label": "loc_14794035B"
          },
          {
            "addr": "14794035f",
            "instruction": "mov qword ptr [rbp+770h+var_7A0], 0"
          },
          {
            "addr": "147940367",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14794036a",
            "instruction": "jz short loc_147940397",
            "refs": [
              {
                "addr": "0x147940397",
                "name": "loc_147940397"
              }
            ]
          },
          {
            "addr": "14794036c",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "147940370",
            "instruction": "jnz short loc_147940397",
            "refs": [
              {
                "addr": "0x147940397",
                "name": "loc_147940397"
              }
            ]
          },
          {
            "addr": "147940372",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "147940375",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147940378",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14794037b",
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
            "addr": "147940381",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "147940385",
            "instruction": "jnz short loc_147940397",
            "refs": [
              {
                "addr": "0x147940397",
                "name": "loc_147940397"
              }
            ]
          },
          {
            "addr": "147940387",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "14794038a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14794038e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "147940391",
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
            "addr": "147940397",
            "instruction": "mov byte ptr [r15+0DA0h], 0",
            "label": "loc_147940397"
          },
          {
            "addr": "14794039f",
            "instruction": "mov word ptr [r15+0DA8h], 0"
          },
          {
            "addr": "1479403a9",
            "instruction": "movups xmmword ptr [r15+0BA0h], xmm6"
          },
          {
            "addr": "1479403b1",
            "instruction": "mov qword ptr [r15+0BADh], 0"
          },
          {
            "addr": "1479403bc",
            "instruction": "mov [r15+0DB0h], r15"
          },
          {
            "addr": "1479403c3",
            "instruction": "movups xmmword ptr [r15+0DB8h], xmm6"
          },
          {
            "addr": "1479403cb",
            "instruction": "mov rax, [rsi+58h]"
          },
          {
            "addr": "1479403cf",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479403d2",
            "instruction": "jz short loc_1479403DE",
            "refs": [
              {
                "addr": "0x1479403de",
                "name": "loc_1479403DE"
              }
            ]
          },
          {
            "addr": "1479403d4",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1479403d8",
            "instruction": "mov rax, [rsi+58h]"
          },
          {
            "addr": "1479403dc",
            "instruction": "jmp short loc_1479403E0",
            "refs": [
              {
                "addr": "0x1479403e0",
                "name": "loc_1479403E0"
              }
            ]
          },
          {
            "addr": "1479403de",
            "instruction": "xor eax, eax",
            "label": "loc_1479403DE"
          },
          {
            "addr": "1479403e0",
            "instruction": "mov rcx, [rsi+50h]",
            "label": "loc_1479403E0"
          },
          {
            "addr": "1479403e4",
            "instruction": "mov [r15+0DB8h], rcx"
          },
          {
            "addr": "1479403eb",
            "instruction": "mov [r15+0DC0h], rax"
          },
          {
            "addr": "1479403f2",
            "instruction": "mov rax, [rsi+60h]"
          },
          {
            "addr": "1479403f6",
            "instruction": "mov [r15+0DC8h], rax"
          },
          {
            "addr": "1479403fd",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147940400",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "147940406",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "147940409",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "14794040f",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147940412",
            "instruction": "movups xmmword ptr [r15+0DE0h], xmm0"
          },
          {
            "addr": "14794041a",
            "instruction": "movups xmmword ptr [r15+0DD0h], xmm0"
          },
          {
            "addr": "147940422",
            "instruction": "mov qword ptr [r15+0DF0h], 0"
          },
          {
            "addr": "14794042d",
            "instruction": "mov rax, [rsi+58h]"
          },
          {
            "addr": "147940431",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940434",
            "instruction": "jz short loc_147940440",
            "refs": [
              {
                "addr": "0x147940440",
                "name": "loc_147940440"
              }
            ]
          },
          {
            "addr": "147940436",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "14794043a",
            "instruction": "mov rax, [rsi+58h]"
          },
          {
            "addr": "14794043e",
            "instruction": "jmp short loc_147940442",
            "refs": [
              {
                "addr": "0x147940442",
                "name": "loc_147940442"
              }
            ]
          },
          {
            "addr": "147940440",
            "instruction": "xor eax, eax",
            "label": "loc_147940440"
          },
          {
            "addr": "147940442",
            "instruction": "mov rcx, [rsi+50h]",
            "label": "loc_147940442"
          },
          {
            "addr": "147940446",
            "instruction": "mov [r15+0DE8h], rcx"
          },
          {
            "addr": "14794044d",
            "instruction": "mov [r15+0DF0h], rax"
          },
          {
            "addr": "147940454",
            "instruction": "mov rax, [rsi+60h]"
          },
          {
            "addr": "147940458",
            "instruction": "mov [r15+0DF8h], rax"
          },
          {
            "addr": "14794045f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147940462",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "147940468",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "14794046b",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "147940471",
            "instruction": "movups xmmword ptr [r15+0E00h], xmm0"
          },
          {
            "addr": "147940479",
            "instruction": "mov rax, [rsi+70h]"
          },
          {
            "addr": "14794047d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940480",
            "instruction": "jz short loc_14794048C",
            "refs": [
              {
                "addr": "0x14794048c",
                "name": "loc_14794048C"
              }
            ]
          },
          {
            "addr": "147940482",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "147940486",
            "instruction": "mov rax, [rsi+70h]"
          },
          {
            "addr": "14794048a",
            "instruction": "jmp short loc_14794048E",
            "refs": [
              {
                "addr": "0x14794048e",
                "name": "loc_14794048E"
              }
            ]
          },
          {
            "addr": "14794048c",
            "instruction": "xor eax, eax",
            "label": "loc_14794048C"
          },
          {
            "addr": "14794048e",
            "instruction": "mov rcx, [rsi+68h]",
            "label": "loc_14794048E"
          },
          {
            "addr": "147940492",
            "instruction": "mov [r15+0E00h], rcx"
          },
          {
            "addr": "147940499",
            "instruction": "mov [r15+0E08h], rax"
          },
          {
            "addr": "1479404a0",
            "instruction": "mov rax, [rsi+78h]"
          },
          {
            "addr": "1479404a4",
            "instruction": "mov [r15+0E10h], rax"
          },
          {
            "addr": "1479404ab",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479404ae",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "1479404b4",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "1479404b7",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "1479404bd",
            "instruction": "movups xmmword ptr [r15+0E18h], xmm0"
          },
          {
            "addr": "1479404c5",
            "instruction": "mov rax, [rsi+88h]"
          },
          {
            "addr": "1479404cc",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479404cf",
            "instruction": "jz short loc_1479404DE",
            "refs": [
              {
                "addr": "0x1479404de",
                "name": "loc_1479404DE"
              }
            ]
          },
          {
            "addr": "1479404d1",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1479404d5",
            "instruction": "mov rax, [rsi+88h]"
          },
          {
            "addr": "1479404dc",
            "instruction": "jmp short loc_1479404E0",
            "refs": [
              {
                "addr": "0x1479404e0",
                "name": "loc_1479404E0"
              }
            ]
          },
          {
            "addr": "1479404de",
            "instruction": "xor eax, eax",
            "label": "loc_1479404DE"
          },
          {
            "addr": "1479404e0",
            "instruction": "mov rcx, [rsi+80h]",
            "label": "loc_1479404E0"
          },
          {
            "addr": "1479404e7",
            "instruction": "mov [r15+0E18h], rcx"
          },
          {
            "addr": "1479404ee",
            "instruction": "mov [r15+0E20h], rax"
          },
          {
            "addr": "1479404f5",
            "instruction": "mov rax, [rsi+90h]"
          },
          {
            "addr": "1479404fc",
            "instruction": "mov [r15+0E28h], rax"
          },
          {
            "addr": "147940503",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147940506",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "14794050c",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "14794050f",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "147940515",
            "instruction": "lea rax, [r15+0B90h]"
          },
          {
            "addr": "14794051c",
            "instruction": "mov [rbp+770h+var_88], rax"
          },
          {
            "addr": "147940523",
            "instruction": "lea rax, [r15+0BA0h]"
          },
          {
            "addr": "14794052a",
            "instruction": "mov [rbp+770h+var_78], rax"
          },
          {
            "addr": "147940531",
            "instruction": "lea rax, [r15+0BB0h]"
          },
          {
            "addr": "147940538",
            "instruction": "mov [rbp+770h+var_1A0], rax"
          },
          {
            "addr": "14794053f",
            "instruction": "lea rax, [r15+0DE8h]"
          },
          {
            "addr": "147940546",
            "instruction": "mov [rbp+770h+var_198], rax"
          },
          {
            "addr": "14794054d",
            "instruction": "lea rax, [r15+0E00h]"
          },
          {
            "addr": "147940554",
            "instruction": "mov [rbp+770h+var_190], rax"
          },
          {
            "addr": "14794055b",
            "instruction": "lea rax, [r15+0E18h]"
          },
          {
            "addr": "147940562",
            "instruction": "mov [rbp+770h+var_188], rax"
          },
          {
            "addr": "147940569",
            "instruction": "mov byte ptr [r15+0E30h], 0"
          },
          {
            "addr": "147940571",
            "instruction": "mov qword ptr [r15+0E34h], 0"
          },
          {
            "addr": "14794057c",
            "instruction": "lea rax, [r15+0E40h]"
          },
          {
            "addr": "147940583",
            "instruction": "mov [rbp+770h+var_180], rax"
          },
          {
            "addr": "14794058a",
            "instruction": "lea rcx, [r15+0E50h]; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "147940591",
            "instruction": "movups xmmword ptr [r15+0E58h], xmm6"
          },
          {
            "addr": "147940599",
            "instruction": "movups xmmword ptr [r15+0E68h], xmm6"
          },
          {
            "addr": "1479405a1",
            "instruction": "movups xmmword ptr [r15+0E78h], xmm6"
          },
          {
            "addr": "1479405a9",
            "instruction": "movups xmmword ptr [r15+0E88h], xmm6"
          },
          {
            "addr": "1479405b1",
            "instruction": "mov qword ptr [r15+0E98h], 0"
          },
          {
            "addr": "1479405bc",
            "instruction": "movups xmmword ptr [r15+0E40h], xmm6"
          },
          {
            "addr": "1479405c4",
            "instruction": "mov dword ptr [r15+0E50h], 0"
          },
          {
            "addr": "1479405cf",
            "instruction": "mov edx, 2; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "1479405d4",
            "instruction": "call _Mtx_init_in_situ",
            "refs": [
              {
                "addr": "0x1500ca900",
                "name": "_Mtx_init_in_situ"
              }
            ]
          },
          {
            "addr": "1479405d9",
            "instruction": "lea rax, [r15+0EA0h]"
          },
          {
            "addr": "1479405e0",
            "instruction": "mov [rbp+770h+var_178], rax"
          },
          {
            "addr": "1479405e7",
            "instruction": "lea rax, [r15+0EB0h]"
          },
          {
            "addr": "1479405ee",
            "instruction": "mov [rbp+770h+var_170], rax"
          },
          {
            "addr": "1479405f5",
            "instruction": "movups xmmword ptr [r15+0EB0h], xmm6"
          },
          {
            "addr": "1479405fd",
            "instruction": "movups xmmword ptr [r15+0EA0h], xmm6"
          },
          {
            "addr": "147940605",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14794060c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14794060f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940613",
            "instruction": "mov edx, 48h ; 'H'",
            "label": "loc_147940613"
          },
          {
            "addr": "147940618",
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
            "addr": "14794061e",
            "instruction": "nop"
          },
          {
            "addr": "14794061f",
            "instruction": "mov rsi, rax",
            "label": "loc_14794061F"
          },
          {
            "addr": "147940622",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940625",
            "instruction": "jz loc_147941229",
            "refs": [
              {
                "addr": "0x147941229",
                "name": "loc_147941229"
              }
            ]
          },
          {
            "addr": "14794062b",
            "instruction": "mov rbx, [rbp+770h+var_60]",
            "label": "loc_14794062B"
          },
          {
            "addr": "147940632",
            "instruction": "lea rax, [rbx+0EC0h]"
          },
          {
            "addr": "147940639",
            "instruction": "mov [rbp+770h+var_168], rax"
          },
          {
            "addr": "147940640",
            "instruction": "movups xmmword ptr [rsi+30h], xmm6"
          },
          {
            "addr": "147940644",
            "instruction": "movups xmmword ptr [rsi+20h], xmm6"
          },
          {
            "addr": "147940648",
            "instruction": "movups xmmword ptr [rsi+10h], xmm6"
          },
          {
            "addr": "14794064c",
            "instruction": "movups xmmword ptr [rsi], xmm6"
          },
          {
            "addr": "14794064f",
            "instruction": "mov qword ptr [rsi+40h], 0"
          },
          {
            "addr": "147940657",
            "instruction": "mov [rbx+0EC0h], rsi"
          },
          {
            "addr": "14794065e",
            "instruction": "mov eax, cs:dword_1539DB640",
            "refs": [
              {
                "addr": "0x1539db640",
                "name": "dword_1539DB640"
              }
            ]
          },
          {
            "addr": "147940664",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "14794066a",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "147940673",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "147940677",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "14794067d",
            "instruction": "jg loc_147941279",
            "refs": [
              {
                "addr": "0x147941279",
                "name": "loc_147941279"
              }
            ]
          },
          {
            "addr": "147940683",
            "instruction": "lea rax, [rbx+0EC8h]",
            "label": "loc_147940683"
          },
          {
            "addr": "14794068a",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "14794068d",
            "instruction": "mov [rbp+770h+var_68], rax"
          },
          {
            "addr": "147940694",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "14794069c",
            "instruction": "mov rax, qword ptr cs:xmmword_1539DB5C8+8"
          },
          {
            "addr": "1479406a3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479406a6",
            "instruction": "jz short loc_147940704",
            "refs": [
              {
                "addr": "0x147940704",
                "name": "loc_147940704"
              }
            ]
          },
          {
            "addr": "1479406a8",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1479406ac",
            "instruction": "mov rsi, [rbx+0ED0h]"
          },
          {
            "addr": "1479406b3",
            "instruction": "movups xmm0, cs:xmmword_1539DB5C8",
            "refs": [
              {
                "addr": "0x1539db5c8",
                "name": "xmmword_1539DB5C8"
              }
            ]
          },
          {
            "addr": "1479406ba",
            "instruction": "mov rax, qword ptr cs:xmmword_1539DB5C8",
            "refs": [
              {
                "addr": "0x1539db5c8",
                "name": "xmmword_1539DB5C8"
              }
            ]
          },
          {
            "addr": "1479406c1",
            "instruction": "movups xmmword ptr [rbx+0EC8h], xmm0"
          },
          {
            "addr": "1479406c8",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "1479406cb",
            "instruction": "jz short loc_14794071D",
            "refs": [
              {
                "addr": "0x14794071d",
                "name": "loc_14794071D"
              }
            ]
          },
          {
            "addr": "1479406cd",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "1479406d1",
            "instruction": "jnz short loc_1479406F8",
            "refs": [
              {
                "addr": "0x1479406f8",
                "name": "loc_1479406F8"
              }
            ]
          },
          {
            "addr": "1479406d3",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1479406d6",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479406d9",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1479406dc",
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
            "addr": "1479406e2",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "1479406e6",
            "instruction": "jnz short loc_1479406F8",
            "refs": [
              {
                "addr": "0x1479406f8",
                "name": "loc_1479406F8"
              }
            ]
          },
          {
            "addr": "1479406e8",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1479406eb",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479406ef",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1479406f2",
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
            "addr": "1479406f8",
            "instruction": "lea rax, [rbx+0EC8h]",
            "label": "loc_1479406F8"
          },
          {
            "addr": "1479406ff",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147940702",
            "instruction": "jmp short loc_14794071D",
            "refs": [
              {
                "addr": "0x14794071d",
                "name": "loc_14794071D"
              }
            ]
          },
          {
            "addr": "147940704",
            "instruction": "mov rax, qword ptr cs:xmmword_1539DB5C8",
            "label": "loc_147940704",
            "refs": [
              {
                "addr": "0x1539db5c8",
                "name": "xmmword_1539DB5C8"
              }
            ]
          },
          {
            "addr": "14794070b",
            "instruction": "mov [rbx+0EC8h], rax"
          },
          {
            "addr": "147940712",
            "instruction": "mov qword ptr [rbx+0ED0h], 0"
          },
          {
            "addr": "14794071d",
            "instruction": "test rax, rax",
            "label": "loc_14794071D"
          },
          {
            "addr": "147940720",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "147940726",
            "instruction": "lea rcx, qword_1539DB5C0",
            "refs": [
              {
                "addr": "0x1539db5c0",
                "name": "qword_1539DB5C0"
              }
            ]
          },
          {
            "addr": "14794072d",
            "instruction": "mov [rbx+0ED8h], rcx"
          },
          {
            "addr": "147940734",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "147940737",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "14794073d",
            "instruction": "lea rax, [rbx+0EE8h]"
          },
          {
            "addr": "147940744",
            "instruction": "mov [rbp+770h+var_160], rax"
          },
          {
            "addr": "14794074b",
            "instruction": "lea rax, [rbx+0EF8h]"
          },
          {
            "addr": "147940752",
            "instruction": "mov [rbp+770h+var_158], rax"
          },
          {
            "addr": "147940759",
            "instruction": "lea rcx, [rbx+0F00h]"
          },
          {
            "addr": "147940760",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147940763",
            "instruction": "movups xmmword ptr [rbx+0EF0h], xmm0"
          },
          {
            "addr": "14794076a",
            "instruction": "movups xmmword ptr [rbx+0EE0h], xmm0"
          },
          {
            "addr": "147940771",
            "instruction": "lea rsi, off_150270DC0",
            "refs": [
              {
                "addr": "0x150270dc0",
                "name": "off_150270DC0"
              }
            ]
          },
          {
            "addr": "147940778",
            "instruction": "mov [rbp+770h+var_3A8], rsi"
          },
          {
            "addr": "14794077f",
            "instruction": "lea rdi, sub_143012DA0",
            "refs": [
              {
                "addr": "0x143012da0",
                "name": "sub_143012DA0"
              }
            ]
          },
          {
            "addr": "147940786",
            "instruction": "mov [rbp+770h+var_3A0], rdi"
          },
          {
            "addr": "14794078d",
            "instruction": "lea r8, [rbp+770h+var_3A8]"
          },
          {
            "addr": "147940794",
            "instruction": "mov [rbp+770h+var_370], r8"
          },
          {
            "addr": "14794079b",
            "instruction": "movss xmm1, cs:dword_150275904",
            "label": "loc_14794079B",
            "refs": [
              {
                "addr": "0x150275904",
                "name": "dword_150275904"
              }
            ]
          },
          {
            "addr": "1479407a3",
            "instruction": "call sub_143012A40",
            "refs": [
              {
                "addr": "0x143012a40",
                "name": "sub_143012A40"
              }
            ]
          },
          {
            "addr": "1479407a8",
            "instruction": "nop"
          },
          {
            "addr": "1479407a9",
            "instruction": "lea rcx, [rbx+0F70h]"
          },
          {
            "addr": "1479407b0",
            "instruction": "mov [rbp+770h+var_368], rsi"
          },
          {
            "addr": "1479407b7",
            "instruction": "mov [rbp+770h+var_360], rdi"
          },
          {
            "addr": "1479407be",
            "instruction": "lea r8, [rbp+770h+var_368]"
          },
          {
            "addr": "1479407c5",
            "instruction": "mov [rbp+770h+var_330], r8"
          },
          {
            "addr": "1479407cc",
            "instruction": "movss xmm1, cs:dword_150275904",
            "label": "loc_1479407CC",
            "refs": [
              {
                "addr": "0x150275904",
                "name": "dword_150275904"
              }
            ]
          },
          {
            "addr": "1479407d4",
            "instruction": "call sub_143012A40",
            "refs": [
              {
                "addr": "0x143012a40",
                "name": "sub_143012A40"
              }
            ]
          },
          {
            "addr": "1479407d9",
            "instruction": "nop"
          },
          {
            "addr": "1479407da",
            "instruction": "mov rcx, [rbp+770h+var_60]"
          },
          {
            "addr": "1479407e1",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479407e4",
            "instruction": "mov rax, [rax+440h]"
          },
          {
            "addr": "1479407eb",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1479407EB",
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
            "addr": "1479407f1",
            "instruction": "nop"
          },
          {
            "addr": "1479407f2",
            "instruction": "test al, al"
          },
          {
            "addr": "1479407f4",
            "instruction": "jz loc_147940E31",
            "refs": [
              {
                "addr": "0x147940e31",
                "name": "loc_147940E31"
              }
            ]
          },
          {
            "addr": "1479407fa",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "147940801",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940804",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940808",
            "instruction": "mov edx, 120h"
          },
          {
            "addr": "14794080d",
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
            "addr": "147940813",
            "instruction": "nop"
          },
          {
            "addr": "147940814",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "147940817",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14794081a",
            "instruction": "jz loc_147941249",
            "refs": [
              {
                "addr": "0x147941249",
                "name": "loc_147941249"
              }
            ]
          },
          {
            "addr": "147940820",
            "instruction": "mov [rsi+8], r14",
            "label": "loc_147940820"
          },
          {
            "addr": "147940824",
            "instruction": "lea rax, off_150388230",
            "refs": [
              {
                "addr": "0x150388230",
                "name": "off_150388230"
              }
            ]
          },
          {
            "addr": "14794082b",
            "instruction": "mov [rsi], rax"
          },
          {
            "addr": "14794082e",
            "instruction": "lea rax, off_15045BE70",
            "refs": [
              {
                "addr": "0x15045be70",
                "name": "off_15045BE70"
              }
            ]
          },
          {
            "addr": "147940835",
            "instruction": "mov [rsi+10h], rax"
          },
          {
            "addr": "147940839",
            "instruction": "mov byte ptr [rsi+18h], 0"
          },
          {
            "addr": "14794083d",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147940840",
            "instruction": "movups xmmword ptr [rsi+20h], xmm0"
          },
          {
            "addr": "147940844",
            "instruction": "movups xmmword ptr [rsi+30h], xmm0"
          },
          {
            "addr": "147940848",
            "instruction": "mov [rbp+770h+var_70], rsi"
          },
          {
            "addr": "14794084f",
            "instruction": "mov qword ptr [rsi+40h], 0"
          },
          {
            "addr": "147940857",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14794085e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940861",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940865",
            "instruction": "mov edx, 10h",
            "label": "loc_147940865"
          },
          {
            "addr": "14794086a",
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
            "addr": "147940870",
            "instruction": "nop"
          },
          {
            "addr": "147940871",
            "instruction": "mov rsi, rax",
            "label": "loc_147940871"
          },
          {
            "addr": "147940874",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940877",
            "instruction": "jz loc_147941259",
            "refs": [
              {
                "addr": "0x147941259",
                "name": "loc_147941259"
              }
            ]
          },
          {
            "addr": "14794087d",
            "instruction": "mov rdx, [rbp+770h+var_70]",
            "label": "loc_14794087D"
          },
          {
            "addr": "147940884",
            "instruction": "lea rax, [rdx+10h]"
          },
          {
            "addr": "147940888",
            "instruction": "lea rcx, [rdx+20h]"
          },
          {
            "addr": "14794088c",
            "instruction": "mov qword ptr [rsi+8], 0"
          },
          {
            "addr": "147940894",
            "instruction": "mov [rdx+20h], rsi"
          },
          {
            "addr": "147940898",
            "instruction": "mov [rsi], rcx"
          },
          {
            "addr": "14794089b",
            "instruction": "mov byte ptr [rdx+0B8h], 0"
          },
          {
            "addr": "1479408a2",
            "instruction": "lea rcx, [rdx+0C8h]"
          },
          {
            "addr": "1479408a9",
            "instruction": "mov [rdx+0C8h], rcx"
          },
          {
            "addr": "1479408b0",
            "instruction": "mov [rdx+0D0h], rcx"
          },
          {
            "addr": "1479408b7",
            "instruction": "mov dword ptr [rdx+0D8h], 0"
          },
          {
            "addr": "1479408c1",
            "instruction": "lea rcx, off_150272218",
            "refs": [
              {
                "addr": "0x150272218",
                "name": "off_150272218"
              }
            ]
          },
          {
            "addr": "1479408c8",
            "instruction": "mov [rdx+0C0h], rcx"
          },
          {
            "addr": "1479408cf",
            "instruction": "lea rcx, off_150272228",
            "refs": [
              {
                "addr": "0x150272228",
                "name": "off_150272228"
              }
            ]
          },
          {
            "addr": "1479408d6",
            "instruction": "mov [rdx+0E8h], rcx"
          },
          {
            "addr": "1479408dd",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "1479408e0",
            "instruction": "add rcx, 0F8h"
          },
          {
            "addr": "1479408e7",
            "instruction": "mov [rdx+0F8h], rcx"
          },
          {
            "addr": "1479408ee",
            "instruction": "mov [rdx+100h], rcx"
          },
          {
            "addr": "1479408f5",
            "instruction": "mov dword ptr [rdx+108h], 0"
          },
          {
            "addr": "1479408ff",
            "instruction": "lea rcx, off_150272218",
            "refs": [
              {
                "addr": "0x150272218",
                "name": "off_150272218"
              }
            ]
          },
          {
            "addr": "147940906",
            "instruction": "mov [rdx+0F0h], rcx"
          },
          {
            "addr": "14794090d",
            "instruction": "lea rcx, off_150275D10",
            "refs": [
              {
                "addr": "0x150275d10",
                "name": "off_150275D10"
              }
            ]
          },
          {
            "addr": "147940914",
            "instruction": "mov [rdx+118h], rcx"
          },
          {
            "addr": "14794091b",
            "instruction": "mov rcx, [rbp+770h+var_60]"
          },
          {
            "addr": "147940922",
            "instruction": "mov [rcx+0A88h], rax"
          },
          {
            "addr": "147940929",
            "instruction": "mov rsi, [rcx+0A90h]"
          },
          {
            "addr": "147940930",
            "instruction": "mov [rcx+0A90h], rdx"
          },
          {
            "addr": "147940937",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "14794093a",
            "instruction": "jz short loc_147940967",
            "refs": [
              {
                "addr": "0x147940967",
                "name": "loc_147940967"
              }
            ]
          },
          {
            "addr": "14794093c",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "147940940",
            "instruction": "jnz short loc_147940967",
            "refs": [
              {
                "addr": "0x147940967",
                "name": "loc_147940967"
              }
            ]
          },
          {
            "addr": "147940942",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147940945",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147940948",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14794094b",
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
            "addr": "147940951",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "147940955",
            "instruction": "jnz short loc_147940967",
            "refs": [
              {
                "addr": "0x147940967",
                "name": "loc_147940967"
              }
            ]
          },
          {
            "addr": "147940957",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "14794095a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14794095e",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147940961",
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
            "addr": "147940967",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_147940967",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14794096e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940971",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940975",
            "instruction": "mov edx, 5C8h",
            "label": "loc_147940975"
          },
          {
            "addr": "14794097a",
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
            "addr": "147940980",
            "instruction": "nop"
          },
          {
            "addr": "147940981",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "147940984",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940987",
            "instruction": "jz loc_147941269",
            "refs": [
              {
                "addr": "0x147941269",
                "name": "loc_147941269"
              }
            ]
          },
          {
            "addr": "14794098d",
            "instruction": "mov rcx, rsi",
            "label": "loc_14794098D"
          },
          {
            "addr": "147940990",
            "instruction": "mov [rbp+770h+var_70], rsi"
          },
          {
            "addr": "147940997",
            "instruction": "call sub_1409389A0",
            "refs": [
              {
                "addr": "0x1409389a0",
                "name": "sub_1409389A0"
              }
            ]
          },
          {
            "addr": "14794099c",
            "instruction": "nop"
          },
          {
            "addr": "14794099d",
            "instruction": "mov rsi, [rbp+770h+var_78]",
            "label": "loc_14794099D"
          },
          {
            "addr": "1479409a4",
            "instruction": "mov rcx, [rsi]"
          },
          {
            "addr": "1479409a7",
            "instruction": "mov rax, [rbp+770h+var_70]"
          },
          {
            "addr": "1479409ae",
            "instruction": "mov [rsi], rax"
          },
          {
            "addr": "1479409b1",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479409b4",
            "instruction": "jz short loc_1479409CA",
            "refs": [
              {
                "addr": "0x1479409ca",
                "name": "loc_1479409CA"
              }
            ]
          },
          {
            "addr": "1479409b6",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479409b9",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479409bc",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479409c1",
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
            "addr": "1479409c7",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1479409ca",
            "instruction": "mov rcx, rax",
            "label": "loc_1479409CA"
          },
          {
            "addr": "1479409cd",
            "instruction": "call sub_14093D560",
            "refs": [
              {
                "addr": "0x14093d560",
                "name": "sub_14093D560"
              }
            ]
          },
          {
            "addr": "1479409d2",
            "instruction": "nop"
          },
          {
            "addr": "1479409d3",
            "instruction": "lea rsi, stru_153958C80",
            "refs": [
              {
                "addr": "0x153958c80",
                "name": "stru_153958C80"
              }
            ]
          },
          {
            "addr": "1479409da",
            "instruction": "mov rcx, rsi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "1479409dd",
            "instruction": "call AcquireSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e08",
                "name": "AcquireSRWLockShared"
              }
            ]
          },
          {
            "addr": "1479409e2",
            "instruction": "lock inc cs:qword_153958CE0",
            "refs": [
              {
                "addr": "0x153958ce0",
                "name": "qword_153958CE0"
              }
            ]
          },
          {
            "addr": "1479409ea",
            "instruction": "mov rcx, rsi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "1479409ed",
            "instruction": "call ReleaseSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e2c",
                "name": "ReleaseSRWLockShared"
              }
            ]
          },
          {
            "addr": "1479409f2",
            "instruction": "mov rax, qword ptr cs:xmmword_153958CE8",
            "refs": [
              {
                "addr": "0x153958ce8",
                "name": "xmmword_153958CE8"
              }
            ]
          },
          {
            "addr": "1479409f9",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479409fc",
            "instruction": "jz short loc_147940A31",
            "refs": [
              {
                "addr": "0x147940a31",
                "name": "loc_147940A31"
              }
            ]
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479409fe",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "147940a01",
            "instruction": "jnz short loc_147940A31",
            "refs": [
              {
                "addr": "0x147940a31",
                "name": "loc_147940A31"
              }
            ]
          },
          {
            "addr": "147940a03",
            "instruction": "mov rcx, qword ptr cs:xmmword_153958CE8+8"
          },
          {
            "addr": "147940a0a",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147940a0d",
            "instruction": "mov r8, [rbp+770h+var_60]"
          },
          {
            "addr": "147940a14",
            "instruction": "jz loc_147940AE3",
            "refs": [
              {
                "addr": "0x147940ae3",
                "name": "loc_147940AE3"
              }
            ]
          },
          {
            "addr": "147940a1a",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "147940a1e",
            "instruction": "mov rax, qword ptr cs:xmmword_153958CE8",
            "refs": [
              {
                "addr": "0x153958ce8",
                "name": "xmmword_153958CE8"
              }
            ]
          },
          {
            "addr": "147940a25",
            "instruction": "mov rcx, qword ptr cs:xmmword_153958CE8+8"
          },
          {
            "addr": "147940a2c",
            "instruction": "jmp loc_147940AE5",
            "refs": [
              {
                "addr": "0x147940ae5",
                "name": "loc_147940AE5"
              }
            ]
          },
          {
            "addr": "147940a31",
            "instruction": "mov [rbp+770h+var_B0], 0",
            "label": "loc_147940A31"
          },
          {
            "addr": "147940a3c",
            "instruction": "mov [rbp+770h+var_A8], 0"
          },
          {
            "addr": "147940a43",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147940a46",
            "instruction": "movups [rbp+770h+var_A0], xmm0"
          },
          {
            "addr": "147940a4d",
            "instruction": "mov [rbp+770h+var_90], 0"
          },
          {
            "addr": "147940a58",
            "instruction": "lea rcx, stru_153958C80; SRWLock",
            "comments": [
              "SRWLock"
            ],
            "refs": [
              {
                "addr": "0x153958c80",
                "name": "stru_153958C80"
              }
            ]
          },
          {
            "addr": "147940a5f",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "147940a64",
            "instruction": "mov rax, qword ptr [rbp+770h+var_A0]"
          },
          {
            "addr": "147940a6b",
            "instruction": "mov r8, [rbp+770h+var_60]"
          },
          {
            "addr": "147940a72",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940a75",
            "instruction": "jnz loc_147940B18",
            "refs": [
              {
                "addr": "0x147940b18",
                "name": "loc_147940B18"
              }
            ]
          },
          {
            "addr": "147940a7b",
            "instruction": "jmp loc_147940D8C",
            "refs": [
              {
                "addr": "0x147940d8c",
                "name": "loc_147940D8C"
              }
            ]
          },
          {
            "addr": "147940a80",
            "instruction": "xor edx, edx",
            "label": "loc_147940A80"
          },
          {
            "addr": "147940a82",
            "instruction": "mov rcx, cs:qword_153958CF8",
            "label": "loc_147940A82",
            "refs": [
              {
                "addr": "0x153958cf8",
                "name": "qword_153958CF8"
              }
            ]
          },
          {
            "addr": "147940a89",
            "instruction": "mov [rbp+770h+SRWLock], rdi"
          },
          {
            "addr": "147940a8d",
            "instruction": "mov byte ptr [rbp+770h+SRWLock+8], 1"
          },
          {
            "addr": "147940a91",
            "instruction": "mov qword ptr [rbp+770h+var_7A0], rax"
          },
          {
            "addr": "147940a95",
            "instruction": "mov qword ptr [rbp+770h+var_7A0+8], rdx"
          },
          {
            "addr": "147940a99",
            "instruction": "mov [rbp+770h+var_790], rcx"
          },
          {
            "addr": "147940a9d",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147940aa0",
            "instruction": "movaps [rbp+770h+var_150], xmm0"
          },
          {
            "addr": "147940aa7",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "147940aaa",
            "instruction": "jz short loc_147940ABE",
            "refs": [
              {
                "addr": "0x147940abe",
                "name": "loc_147940ABE"
              }
            ]
          },
          {
            "addr": "147940aac",
            "instruction": "lock inc dword ptr [rdx+8]"
          },
          {
            "addr": "147940ab0",
            "instruction": "mov rax, qword ptr [rbp+770h+var_7A0]"
          },
          {
            "addr": "147940ab4",
            "instruction": "mov rdx, qword ptr [rbp+770h+var_7A0+8]"
          },
          {
            "addr": "147940ab8",
            "instruction": "mov rcx, [rbp+770h+var_790]"
          },
          {
            "addr": "147940abc",
            "instruction": "jmp short loc_147940AC0",
            "refs": [
              {
                "addr": "0x147940ac0",
                "name": "loc_147940AC0"
              }
            ]
          },
          {
            "addr": "147940abe",
            "instruction": "xor edx, edx",
            "label": "loc_147940ABE"
          },
          {
            "addr": "147940ac0",
            "instruction": "mov qword ptr [rbp+770h+var_150], rax",
            "label": "loc_147940AC0"
          },
          {
            "addr": "147940ac7",
            "instruction": "mov qword ptr [rbp+770h+var_150+8], rdx"
          },
          {
            "addr": "147940ace",
            "instruction": "mov [rbp+770h+var_140], rcx"
          },
          {
            "addr": "147940ad5",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940ad8",
            "instruction": "jnz loc_14793FEB3",
            "refs": [
              {
                "addr": "0x14793feb3",
                "name": "loc_14793FEB3"
              }
            ]
          },
          {
            "addr": "147940ade",
            "instruction": "jmp loc_14793FE9F",
            "refs": [
              {
                "addr": "0x14793fe9f",
                "name": "loc_14793FE9F"
              }
            ]
          },
          {
            "addr": "147940ae3",
            "instruction": "xor ecx, ecx",
            "label": "loc_147940AE3"
          },
          {
            "addr": "147940ae5",
            "instruction": "mov rdx, cs:qword_153958CF8",
            "label": "loc_147940AE5",
            "refs": [
              {
                "addr": "0x153958cf8",
                "name": "qword_153958CF8"
              }
            ]
          },
          {
            "addr": "147940aec",
            "instruction": "mov [rbp+770h+var_B0], rsi"
          },
          {
            "addr": "147940af3",
            "instruction": "mov [rbp+770h+var_A8], 1"
          },
          {
            "addr": "147940afa",
            "instruction": "mov qword ptr [rbp+770h+var_A0], rax"
          },
          {
            "addr": "147940b01",
            "instruction": "mov qword ptr [rbp+770h+var_A0+8], rcx"
          },
          {
            "addr": "147940b08",
            "instruction": "mov [rbp+770h+var_90], rdx"
          },
          {
            "addr": "147940b0f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940b12",
            "instruction": "jz loc_147940D8C",
            "refs": [
              {
                "addr": "0x147940d8c",
                "name": "loc_147940D8C"
              }
            ]
          },
          {
            "addr": "147940b18",
            "instruction": "cmp byte ptr [rax], 1",
            "label": "loc_147940B18"
          },
          {
            "addr": "147940b1b",
            "instruction": "jnz loc_147940D8C",
            "refs": [
              {
                "addr": "0x147940d8c",
                "name": "loc_147940D8C"
              }
            ]
          },
          {
            "addr": "147940b21",
            "instruction": "mov rcx, [r8+1D0h]"
          },
          {
            "addr": "147940b28",
            "instruction": "mov rax, [rcx+18h]"
          },
          {
            "addr": "147940b2c",
            "instruction": "add rcx, 18h"
          },
          {
            "addr": "147940b30",
            "instruction": "mov rax, [rax+38h]"
          },
          {
            "addr": "147940b34",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_147940B34",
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
            "addr": "147940b3a",
            "instruction": "nop"
          },
          {
            "addr": "147940b3b",
            "instruction": "test al, al"
          },
          {
            "addr": "147940b3d",
            "instruction": "jz loc_147940D8C",
            "refs": [
              {
                "addr": "0x147940d8c",
                "name": "loc_147940D8C"
              }
            ]
          },
          {
            "addr": "147940b43",
            "instruction": "mov rax, qword ptr [rbp+770h+var_A0]"
          },
          {
            "addr": "147940b4a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940b4d",
            "instruction": "jz short loc_147940B61",
            "refs": [
              {
                "addr": "0x147940b61",
                "name": "loc_147940B61"
              }
            ]
          },
          {
            "addr": "147940b4f",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "147940b52",
            "instruction": "jnz short loc_147940B61",
            "refs": [
              {
                "addr": "0x147940b61",
                "name": "loc_147940B61"
              }
            ]
          },
          {
            "addr": "147940b54",
            "instruction": "mov rax, cs:qword_153958D00",
            "refs": [
              {
                "addr": "0x153958d00",
                "name": "qword_153958D00"
              }
            ]
          },
          {
            "addr": "147940b5b",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "147940b61",
            "instruction": "mov rcx, [rbp+770h+var_90]",
            "label": "loc_147940B61"
          },
          {
            "addr": "147940b68",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940b6b",
            "instruction": "mov rax, [rax+138h]"
          },
          {
            "addr": "147940b72",
            "instruction": "lea rsi, [rbp+770h+var_100]"
          },
          {
            "addr": "147940b79",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "147940b7c",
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
            "addr": "147940b82",
            "instruction": "nop"
          },
          {
            "addr": "147940b83",
            "instruction": "mov rax, [rbp+770h+var_F0]"
          },
          {
            "addr": "147940b8a",
            "instruction": "cmp [rbp+770h+var_E8], 10h"
          },
          {
            "addr": "147940b92",
            "instruction": "jb short loc_147940B9B",
            "refs": [
              {
                "addr": "0x147940b9b",
                "name": "loc_147940B9B"
              }
            ]
          },
          {
            "addr": "147940b94",
            "instruction": "mov rsi, [rbp+770h+var_100]"
          },
          {
            "addr": "147940b9b",
            "instruction": "mov qword ptr [rbp+770h+var_150], rsi",
            "label": "loc_147940B9B"
          },
          {
            "addr": "147940ba2",
            "instruction": "mov qword ptr [rbp+770h+var_150+8], rax"
          },
          {
            "addr": "147940ba9",
            "instruction": "lea rax, aDefinitionsDis_0; \"definitions/disconnection_errors/discon\"...",
            "refs": [
              {
                "addr": "0x15086c5ee",
                "name": "aDefinitionsDis_0",
                "string": "definitions/disconnection_errors/disconnection_error_messaging_edu.json"
              }
            ]
          },
          {
            "addr": "147940bb0",
            "instruction": "mov [rbp+770h+var_140], rax"
          },
          {
            "addr": "147940bb7",
            "instruction": "mov [rbp+770h+var_138], 47h ; 'G'"
          },
          {
            "addr": "147940bc2",
            "instruction": "lea rsi, [rbp+770h+SRWLock]",
            "label": "loc_147940BC2"
          },
          {
            "addr": "147940bc6",
            "instruction": "lea rdx, [rbp+770h+var_150]"
          },
          {
            "addr": "147940bcd",
            "instruction": "mov r8d, 2"
          },
          {
            "addr": "147940bd3",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147940bd6",
            "instruction": "mov r9b, 2Fh ; '/'"
          },
          {
            "addr": "147940bd9",
            "instruction": "call sub_1408EAD40",
            "refs": [
              {
                "addr": "0x1408ead40",
                "name": "sub_1408EAD40"
              }
            ]
          },
          {
            "addr": "147940bde",
            "instruction": "nop"
          },
          {
            "addr": "147940bdf",
            "instruction": "mov rax, [rbp+770h+var_E8]"
          },
          {
            "addr": "147940be6",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "147940bea",
            "instruction": "jb short loc_147940C24",
            "refs": [
              {
                "addr": "0x147940c24",
                "name": "loc_147940C24"
              }
            ]
          },
          {
            "addr": "147940bec",
            "instruction": "mov rcx, [rbp+770h+var_100]"
          },
          {
            "addr": "147940bf3",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "147940bf7",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "147940bfe",
            "instruction": "jb short loc_147940C1F",
            "refs": [
              {
                "addr": "0x147940c1f",
                "name": "loc_147940C1F"
              }
            ]
          },
          {
            "addr": "147940c00",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "147940c04",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "147940c08",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "147940c0b",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "147940c0f",
            "instruction": "jnb loc_1479412E3",
            "refs": [
              {
                "addr": "0x1479412e3",
                "name": "loc_1479412E3"
              }
            ]
          },
          {
            "addr": "147940c15",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "147940c19",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "147940c1c",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "147940c1f",
            "instruction": "call sub_1500BAE10",
            "label": "loc_147940C1F",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147940c24",
            "instruction": "mov eax, cs:dword_1539A6CE0",
            "label": "loc_147940C24",
            "refs": [
              {
                "addr": "0x1539a6ce0",
                "name": "dword_1539A6CE0"
              }
            ]
          },
          {
            "addr": "147940c2a",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "147940c30",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "147940c39",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "147940c3d",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "147940c43",
            "instruction": "jg loc_1479412FC",
            "refs": [
              {
                "addr": "0x1479412fc",
                "name": "loc_1479412FC"
              }
            ]
          },
          {
            "addr": "147940c49",
            "instruction": "mov rax, [rbp+770h+var_3B0]",
            "label": "loc_147940C49"
          },
          {
            "addr": "147940c50",
            "instruction": "mov [rbp+770h+var_2F8], rsi"
          },
          {
            "addr": "147940c57",
            "instruction": "mov [rbp+770h+var_2F0], rax"
          },
          {
            "addr": "147940c5e",
            "instruction": "lea rcx, qword_1539A6CC0",
            "refs": [
              {
                "addr": "0x1539a6cc0",
                "name": "qword_1539A6CC0"
              }
            ]
          },
          {
            "addr": "147940c65",
            "instruction": "mov rax, cs:qword_1539A6CC0",
            "refs": [
              {
                "addr": "0x1539a6cc0",
                "name": "qword_1539A6CC0"
              }
            ]
          },
          {
            "addr": "147940c6c",
            "instruction": "mov rax, [rax+58h]"
          },
          {
            "addr": "147940c70",
            "instruction": "lea rdx, [rbp+770h+var_150]",
            "label": "loc_147940C70"
          },
          {
            "addr": "147940c77",
            "instruction": "lea r8, [rbp+770h+var_2F8]"
          },
          {
            "addr": "147940c7e",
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
            "addr": "147940c84",
            "instruction": "nop"
          },
          {
            "addr": "147940c85",
            "instruction": "mov rax, 0FADB5485153C30BBh"
          },
          {
            "addr": "147940c8f",
            "instruction": "mov [rbp+770h+var_100], rax"
          },
          {
            "addr": "147940c96",
            "instruction": "lea rax, asc_150B8482D+0Fh; \"-\""
          },
          {
            "addr": "147940c9d",
            "instruction": "mov [rbp+770h+var_F8], rax"
          },
          {
            "addr": "147940ca4",
            "instruction": "mov [rbp+770h+var_F0], 1"
          },
          {
            "addr": "147940caf",
            "instruction": "mov dword ptr [rbp+770h+var_E8], 1E2h"
          },
          {
            "addr": "147940cb9",
            "instruction": "lea rax, sub_1408E3B90",
            "refs": [
              {
                "addr": "0x1408e3b90",
                "name": "sub_1408E3B90"
              }
            ]
          },
          {
            "addr": "147940cc0",
            "instruction": "mov [rbp+770h+var_308], rax"
          },
          {
            "addr": "147940cc7",
            "instruction": "lea rax, sub_140CE7750",
            "refs": [
              {
                "addr": "0x140ce7750",
                "name": "sub_140CE7750"
              }
            ]
          },
          {
            "addr": "147940cce",
            "instruction": "mov [rbp+770h+var_300], rax"
          },
          {
            "addr": "147940cd5",
            "instruction": "lea rax, Src",
            "refs": [
              {
                "addr": "0x150bbc481",
                "name": "Src"
              }
            ]
          },
          {
            "addr": "147940cdc",
            "instruction": "mov [rbp+770h+var_2E8], rax"
          },
          {
            "addr": "147940ce3",
            "instruction": "lea rax, [rbp+770h+var_100]",
            "label": "loc_147940CE3"
          },
          {
            "addr": "147940cea",
            "instruction": "mov [rsp+7F0h+var_7C0], rax"
          },
          {
            "addr": "147940cef",
            "instruction": "lea rax, [rbp+770h+var_308]"
          },
          {
            "addr": "147940cf6",
            "instruction": "mov [rsp+7F0h+var_7C8], rax"
          },
          {
            "addr": "147940cfb",
            "instruction": "mov dword ptr [rsp+7F0h+Reserved], 2Dh ; '-'"
          },
          {
            "addr": "147940d03",
            "instruction": "lea rcx, [rbp+770h+var_150]"
          },
          {
            "addr": "147940d0a",
            "instruction": "lea rdx, [rbp+770h+var_328]"
          },
          {
            "addr": "147940d11",
            "instruction": "lea r8, [rbp+770h+var_2E8]"
          },
          {
            "addr": "147940d18",
            "instruction": "mov r9d, 2"
          },
          {
            "addr": "147940d1e",
            "instruction": "call sub_14097B3A0",
            "refs": [
              {
                "addr": "0x14097b3a0",
                "name": "sub_14097B3A0"
              }
            ]
          },
          {
            "addr": "147940d23",
            "instruction": "nop"
          },
          {
            "addr": "147940d24",
            "instruction": "lea rcx, [rbp+770h+var_150]"
          },
          {
            "addr": "147940d2b",
            "instruction": "call sub_140CE9260",
            "refs": [
              {
                "addr": "0x140ce9260",
                "name": "sub_140CE9260"
              }
            ]
          },
          {
            "addr": "147940d30",
            "instruction": "mov rax, [rbp+770h+var_78]"
          },
          {
            "addr": "147940d37",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "147940d3a",
            "instruction": "lea rdx, [rbp+770h+var_328]",
            "label": "loc_147940D3A"
          },
          {
            "addr": "147940d41",
            "instruction": "call sub_14093E870",
            "refs": [
              {
                "addr": "0x14093e870",
                "name": "sub_14093E870"
              }
            ]
          },
          {
            "addr": "147940d46",
            "instruction": "nop"
          },
          {
            "addr": "147940d47",
            "instruction": "mov rax, [rbp+770h+var_310]",
            "label": "loc_147940D47"
          },
          {
            "addr": "147940d4e",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "147940d52",
            "instruction": "jb short loc_147940D8C",
            "refs": [
              {
                "addr": "0x147940d8c",
                "name": "loc_147940D8C"
              }
            ]
          },
          {
            "addr": "147940d54",
            "instruction": "mov rcx, [rbp+770h+var_328]"
          },
          {
            "addr": "147940d5b",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "147940d5f",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "147940d66",
            "instruction": "jb short loc_147940D87",
            "refs": [
              {
                "addr": "0x147940d87",
                "name": "loc_147940D87"
              }
            ]
          },
          {
            "addr": "147940d68",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "147940d6c",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "147940d70",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "147940d73",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "147940d77",
            "instruction": "jnb loc_1479412E3",
            "refs": [
              {
                "addr": "0x1479412e3",
                "name": "loc_1479412E3"
              }
            ]
          },
          {
            "addr": "147940d7d",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "147940d81",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "147940d84",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "147940d87",
            "instruction": "call sub_1500BAE10",
            "label": "loc_147940D87",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147940d8c",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_147940D8C"
          },
          {
            "addr": "147940d8f",
            "instruction": "mov rsi, qword ptr [rbp+770h+var_A0+8]"
          },
          {
            "addr": "147940d96",
            "instruction": "movups [rbp+770h+var_A0], xmm0"
          },
          {
            "addr": "147940d9d",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "147940da0",
            "instruction": "jz short loc_147940E11",
            "refs": [
              {
                "addr": "0x147940e11",
                "name": "loc_147940E11"
              }
            ]
          },
          {
            "addr": "147940da2",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "147940da6",
            "instruction": "jnz short loc_147940DCD",
            "refs": [
              {
                "addr": "0x147940dcd",
                "name": "loc_147940DCD"
              }
            ]
          },
          {
            "addr": "147940da8",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147940dab",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147940dae",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147940db1",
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
            "addr": "147940db7",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "147940dbb",
            "instruction": "jnz short loc_147940DCD",
            "refs": [
              {
                "addr": "0x147940dcd",
                "name": "loc_147940DCD"
              }
            ]
          },
          {
            "addr": "147940dbd",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147940dc0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940dc4",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147940dc7",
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
            "addr": "147940dcd",
            "instruction": "mov rsi, qword ptr [rbp+770h+var_A0+8]",
            "label": "loc_147940DCD"
          },
          {
            "addr": "147940dd4",
            "instruction": "mov [rbp+770h+var_90], 0"
          },
          {
            "addr": "147940ddf",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "147940de2",
            "instruction": "jz short loc_147940E1C",
            "refs": [
              {
                "addr": "0x147940e1c",
                "name": "loc_147940E1C"
              }
            ]
          },
          {
            "addr": "147940de4",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "147940de8",
            "instruction": "jnz short loc_147940E1C",
            "refs": [
              {
                "addr": "0x147940e1c",
                "name": "loc_147940E1C"
              }
            ]
          },
          {
            "addr": "147940dea",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147940ded",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147940df0",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147940df3",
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
            "addr": "147940df9",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "147940dfd",
            "instruction": "jnz short loc_147940E1C",
            "refs": [
              {
                "addr": "0x147940e1c",
                "name": "loc_147940E1C"
              }
            ]
          },
          {
            "addr": "147940dff",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147940e02",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940e06",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147940e09",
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
            "addr": "147940e0f",
            "instruction": "jmp short loc_147940E1C",
            "refs": [
              {
                "addr": "0x147940e1c",
                "name": "loc_147940E1C"
              }
            ]
          },
          {
            "addr": "147940e11",
            "instruction": "mov [rbp+770h+var_90], 0",
            "label": "loc_147940E11"
          },
          {
            "addr": "147940e1c",
            "instruction": "cmp [rbp+770h+var_A8], 1",
            "label": "loc_147940E1C"
          },
          {
            "addr": "147940e23",
            "instruction": "jnz short loc_147940E31",
            "refs": [
              {
                "addr": "0x147940e31",
                "name": "loc_147940E31"
              }
            ]
          },
          {
            "addr": "147940e25",
            "instruction": "mov rcx, [rbp+770h+var_B0]; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "147940e2c",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "147940e31",
            "instruction": "mov rax, 1E001D001C001Bh",
            "label": "loc_147940E31"
          },
          {
            "addr": "147940e3b",
            "instruction": "mov [rbp+770h+SRWLock], rax"
          },
          {
            "addr": "147940e3f",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147940e46",
            "instruction": "movzx eax, byte ptr [rax+6A0h]"
          },
          {
            "addr": "147940e4d",
            "instruction": "cmp rax, 3"
          },
          {
            "addr": "147940e51",
            "instruction": "ja short loc_147940E5A",
            "refs": [
              {
                "addr": "0x147940e5a",
                "name": "loc_147940E5A"
              }
            ]
          },
          {
            "addr": "147940e53",
            "instruction": "movzx edx, word ptr [rbp+rax*2+770h+SRWLock]"
          },
          {
            "addr": "147940e58",
            "instruction": "jmp short loc_147940E5C",
            "refs": [
              {
                "addr": "0x147940e5c",
                "name": "loc_147940E5C"
              }
            ]
          },
          {
            "addr": "147940e5a",
            "instruction": "xor edx, edx",
            "label": "loc_147940E5A"
          },
          {
            "addr": "147940e5c",
            "instruction": "lea rcx, [rbp+770h+SRWLock]",
            "label": "loc_147940E5C"
          },
          {
            "addr": "147940e60",
            "instruction": "mov r8w, 42h ; 'B'"
          },
          {
            "addr": "147940e65",
            "instruction": "call sub_140CE59E0",
            "refs": [
              {
                "addr": "0x140ce59e0",
                "name": "sub_140CE59E0"
              }
            ]
          },
          {
            "addr": "147940e6a",
            "instruction": "lea rcx, dword_1539A5478; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ],
            "refs": [
              {
                "addr": "0x1539a5478",
                "name": "dword_1539A5478"
              }
            ]
          },
          {
            "addr": "147940e71",
            "instruction": "call _Mtx_lock",
            "refs": [
              {
                "addr": "0x1500caa80",
                "name": "_Mtx_lock"
              }
            ]
          },
          {
            "addr": "147940e76",
            "instruction": "test eax, eax"
          },
          {
            "addr": "147940e78",
            "instruction": "jnz loc_1479412C3",
            "refs": [
              {
                "addr": "0x1479412c3",
                "name": "loc_1479412C3"
              }
            ]
          },
          {
            "addr": "147940e7e",
            "instruction": "cmp cs:dword_1539A54C4, 7FFFFFFFh",
            "refs": [
              {
                "addr": "0x1539a54c4",
                "name": "dword_1539A54C4"
              }
            ]
          },
          {
            "addr": "147940e88",
            "instruction": "jz loc_1479412CE",
            "refs": [
              {
                "addr": "0x1479412ce",
                "name": "loc_1479412CE"
              }
            ]
          },
          {
            "addr": "147940e8e",
            "instruction": "mov rax, cs:qword_1539A5470",
            "refs": [
              {
                "addr": "0x1539a5470",
                "name": "qword_1539A5470"
              }
            ]
          },
          {
            "addr": "147940e95",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940e98",
            "instruction": "jz short loc_147940EC8",
            "refs": [
              {
                "addr": "0x147940ec8",
                "name": "loc_147940EC8"
              }
            ]
          },
          {
            "addr": "147940e9a",
            "instruction": "mov ecx, [rax+0F78h]"
          },
          {
            "addr": "147940ea0",
            "instruction": "inc ecx"
          },
          {
            "addr": "147940ea2",
            "instruction": "mov [rax+0F78h], ecx"
          },
          {
            "addr": "147940ea8",
            "instruction": "and ecx, 0FFFh"
          },
          {
            "addr": "147940eae",
            "instruction": "lea rcx, [rcx+rcx*2]"
          },
          {
            "addr": "147940eb2",
            "instruction": "mov edx, dword ptr [rbp+770h+SRWLock+8]"
          },
          {
            "addr": "147940eb5",
            "instruction": "mov [rax+rcx*4+0F88h], edx"
          },
          {
            "addr": "147940ebc",
            "instruction": "mov rdx, [rbp+770h+SRWLock]"
          },
          {
            "addr": "147940ec0",
            "instruction": "mov [rax+rcx*4+0F80h], rdx"
          },
          {
            "addr": "147940ec8",
            "instruction": "lea rcx, dword_1539A5478; _Mtx_t",
            "label": "loc_147940EC8",
            "comments": [
              "_Mtx_t"
            ],
            "refs": [
              {
                "addr": "0x1539a5478",
                "name": "dword_1539A5478"
              }
            ]
          },
          {
            "addr": "147940ecf",
            "instruction": "call _Mtx_unlock",
            "refs": [
              {
                "addr": "0x1500caaa0",
                "name": "_Mtx_unlock"
              }
            ]
          },
          {
            "addr": "147940ed4",
            "instruction": "mov rax, [rbp+770h+var_88]"
          },
          {
            "addr": "147940edb",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "147940ede",
            "instruction": "call sub_141C6E7D0",
            "label": "loc_147940EDE",
            "refs": [
              {
                "addr": "0x141c6e7d0",
                "name": "sub_141C6E7D0"
              }
            ]
          },
          {
            "addr": "147940ee3",
            "instruction": "nop"
          },
          {
            "addr": "147940ee4",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "147940eeb",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940eee",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147940ef2",
            "instruction": "mov edx, 90h"
          },
          {
            "addr": "147940ef7",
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
            "addr": "147940efd",
            "instruction": "nop"
          },
          {
            "addr": "147940efe",
            "instruction": "mov rsi, rax",
            "label": "loc_147940EFE"
          },
          {
            "addr": "147940f01",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147940f04",
            "instruction": "jz loc_147941239",
            "refs": [
              {
                "addr": "0x147941239",
                "name": "loc_147941239"
              }
            ]
          },
          {
            "addr": "147940f0a",
            "instruction": "lea rax, off_150289610",
            "label": "loc_147940F0A",
            "refs": [
              {
                "addr": "0x150289610",
                "name": "off_150289610"
              }
            ]
          },
          {
            "addr": "147940f11",
            "instruction": "mov [rsi], rax"
          },
          {
            "addr": "147940f14",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147940f17",
            "instruction": "movups xmmword ptr [rsi+8], xmm0"
          },
          {
            "addr": "147940f1b",
            "instruction": "mov qword ptr [rsi+18h], 0"
          },
          {
            "addr": "147940f23",
            "instruction": "mov dword ptr [rsi+20h], 3"
          },
          {
            "addr": "147940f2a",
            "instruction": "mov byte ptr [rsi+24h], 0"
          },
          {
            "addr": "147940f2e",
            "instruction": "movups xmmword ptr [rsi+48h], xmm0"
          },
          {
            "addr": "147940f32",
            "instruction": "movups xmmword ptr [rsi+28h], xmm0"
          },
          {
            "addr": "147940f36",
            "instruction": "movups xmmword ptr [rsi+38h], xmm0"
          },
          {
            "addr": "147940f3a",
            "instruction": "mov dword ptr [rsi+50h], 0FFFFFFFFh"
          },
          {
            "addr": "147940f41",
            "instruction": "mov rax, cs:qword_150282560",
            "refs": [
              {
                "addr": "0x150282560",
                "name": "qword_150282560"
              }
            ]
          },
          {
            "addr": "147940f48",
            "instruction": "mov [rsi+58h], rax"
          },
          {
            "addr": "147940f4c",
            "instruction": "mov eax, cs:dword_150282568",
            "refs": [
              {
                "addr": "0x150282568",
                "name": "dword_150282568"
              }
            ]
          },
          {
            "addr": "147940f52",
            "instruction": "mov [rsi+60h], eax"
          },
          {
            "addr": "147940f55",
            "instruction": "mov rax, cs:qword_15028256C",
            "refs": [
              {
                "addr": "0x15028256c",
                "name": "qword_15028256C"
              }
            ]
          },
          {
            "addr": "147940f5c",
            "instruction": "mov [rsi+64h], rax"
          },
          {
            "addr": "147940f60",
            "instruction": "mov eax, cs:dword_150282574",
            "refs": [
              {
                "addr": "0x150282574",
                "name": "dword_150282574"
              }
            ]
          },
          {
            "addr": "147940f66",
            "instruction": "mov [rsi+6Ch], eax"
          },
          {
            "addr": "147940f69",
            "instruction": "mov word ptr [rsi+70h], 0"
          },
          {
            "addr": "147940f6f",
            "instruction": "movups xmmword ptr [rsi+7Dh], xmm0"
          },
          {
            "addr": "147940f73",
            "instruction": "movups xmmword ptr [rsi+74h], xmm0"
          },
          {
            "addr": "147940f77",
            "instruction": "mov rax, [rbp+770h+var_80]"
          },
          {
            "addr": "147940f7e",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "147940f81",
            "instruction": "mov [rax], rsi"
          },
          {
            "addr": "147940f84",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147940f87",
            "instruction": "jz short loc_147940F9A",
            "refs": [
              {
                "addr": "0x147940f9a",
                "name": "loc_147940F9A"
              }
            ]
          },
          {
            "addr": "147940f89",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940f8c",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147940f8f",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147940f94",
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
            "addr": "147940f9a",
            "instruction": "mov rcx, [rbp+770h+var_60]",
            "label": "loc_147940F9A"
          },
          {
            "addr": "147940fa1",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147940fa4",
            "instruction": "mov rax, [rax+0A98h]"
          },
          {
            "addr": "147940fab",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_147940FAB",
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
            "addr": "147940fb1",
            "instruction": "nop"
          },
          {
            "addr": "147940fb2",
            "instruction": "mov rcx, [rbp+770h+var_80]"
          },
          {
            "addr": "147940fb9",
            "instruction": "mov rcx, [rcx]"
          },
          {
            "addr": "147940fbc",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147940fbf",
            "instruction": "jz loc_1479410E3",
            "refs": [
              {
                "addr": "0x1479410e3",
                "name": "loc_1479410E3"
              }
            ]
          },
          {
            "addr": "147940fc5",
            "instruction": "mov r8, [rax+8]"
          },
          {
            "addr": "147940fc9",
            "instruction": "mov rdx, [rax+10h]"
          },
          {
            "addr": "147940fcd",
            "instruction": "cmp r8, rdx"
          },
          {
            "addr": "147940fd0",
            "instruction": "mov r9, [rbp+770h+var_60]"
          },
          {
            "addr": "147940fd7",
            "instruction": "jz short loc_147940FF2",
            "refs": [
              {
                "addr": "0x147940ff2",
                "name": "loc_147940FF2"
              }
            ]
          },
          {
            "addr": "147940fd9",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "147940fe0",
            "instruction": "cmp [r8], rcx",
            "label": "loc_147940FE0"
          },
          {
            "addr": "147940fe3",
            "instruction": "jz loc_147941075",
            "refs": [
              {
                "addr": "0x147941075",
                "name": "loc_147941075"
              }
            ]
          },
          {
            "addr": "147940fe9",
            "instruction": "add r8, 8"
          },
          {
            "addr": "147940fed",
            "instruction": "cmp r8, rdx"
          },
          {
            "addr": "147940ff0",
            "instruction": "jnz short loc_147940FE0",
            "refs": [
              {
                "addr": "0x147940fe0",
                "name": "loc_147940FE0"
              }
            ]
          },
          {
            "addr": "147940ff2",
            "instruction": "mov r8, [rax+20h]",
            "label": "loc_147940FF2"
          },
          {
            "addr": "147940ff6",
            "instruction": "cmp r8, [rax+28h]"
          },
          {
            "addr": "147940ffa",
            "instruction": "jz short loc_147941036",
            "refs": [
              {
                "addr": "0x147941036",
                "name": "loc_147941036"
              }
            ]
          },
          {
            "addr": "147940ffc",
            "instruction": "mov r8, [rax+38h]"
          },
          {
            "addr": "147941000",
            "instruction": "mov rdx, [rax+40h]"
          },
          {
            "addr": "147941004",
            "instruction": "cmp r8, rdx"
          },
          {
            "addr": "147941007",
            "instruction": "jz short loc_14794101E",
            "refs": [
              {
                "addr": "0x14794101e",
                "name": "loc_14794101E"
              }
            ]
          },
          {
            "addr": "147941009",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "147941010",
            "instruction": "cmp [r8], rcx",
            "label": "loc_147941010"
          },
          {
            "addr": "147941013",
            "instruction": "jz short loc_147941075",
            "refs": [
              {
                "addr": "0x147941075",
                "name": "loc_147941075"
              }
            ]
          },
          {
            "addr": "147941015",
            "instruction": "add r8, 8"
          },
          {
            "addr": "147941019",
            "instruction": "cmp r8, rdx"
          },
          {
            "addr": "14794101c",
            "instruction": "jnz short loc_147941010",
            "refs": [
              {
                "addr": "0x147941010",
                "name": "loc_147941010"
              }
            ]
          },
          {
            "addr": "14794101e",
            "instruction": "mov byte ptr [rax+50h], 1",
            "label": "loc_14794101E"
          },
          {
            "addr": "147941022",
            "instruction": "mov [rbp+770h+SRWLock], rcx"
          },
          {
            "addr": "147941026",
            "instruction": "cmp rdx, [rax+48h]"
          },
          {
            "addr": "14794102a",
            "instruction": "jz short loc_14794104A",
            "refs": [
              {
                "addr": "0x14794104a",
                "name": "loc_14794104A"
              }
            ]
          },
          {
            "addr": "14794102c",
            "instruction": "mov [rdx], rcx"
          },
          {
            "addr": "14794102f",
            "instruction": "add qword ptr [rax+40h], 8"
          },
          {
            "addr": "147941034",
            "instruction": "jmp short loc_14794106E",
            "refs": [
              {
                "addr": "0x14794106e",
                "name": "loc_14794106E"
              }
            ]
          },
          {
            "addr": "147941036",
            "instruction": "mov [rbp+770h+SRWLock], rcx",
            "label": "loc_147941036"
          },
          {
            "addr": "14794103a",
            "instruction": "cmp rdx, [rax+18h]"
          },
          {
            "addr": "14794103e",
            "instruction": "jz short loc_14794105D",
            "refs": [
              {
                "addr": "0x14794105d",
                "name": "loc_14794105D"
              }
            ]
          },
          {
            "addr": "147941040",
            "instruction": "mov [rdx], rcx"
          },
          {
            "addr": "147941043",
            "instruction": "add qword ptr [rax+10h], 8"
          },
          {
            "addr": "147941048",
            "instruction": "jmp short loc_14794106E",
            "refs": [
              {
                "addr": "0x14794106e",
                "name": "loc_14794106E"
              }
            ]
          },
          {
            "addr": "14794104a",
            "instruction": "add rax, 38h ; '8'",
            "label": "loc_14794104A"
          },
          {
            "addr": "14794104e",
            "instruction": "lea r8, [rbp+770h+SRWLock]"
          },
          {
            "addr": "147941052",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "147941055",
            "instruction": "call sub_1408DB590",
            "refs": [
              {
                "addr": "0x1408db590",
                "name": "sub_1408DB590"
              }
            ]
          },
          {
            "addr": "14794105a",
            "instruction": "nop"
          },
          {
            "addr": "14794105b",
            "instruction": "jmp short loc_14794106E",
            "refs": [
              {
                "addr": "0x14794106e",
                "name": "loc_14794106E"
              }
            ]
          },
          {
            "addr": "14794105d",
            "instruction": "add rax, 8",
            "label": "loc_14794105D"
          },
          {
            "addr": "147941061",
            "instruction": "lea r8, [rbp+770h+SRWLock]"
          },
          {
            "addr": "147941065",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "147941068",
            "instruction": "call sub_1408DB590",
            "refs": [
              {
                "addr": "0x1408db590",
                "name": "sub_1408DB590"
              }
            ]
          },
          {
            "addr": "14794106d",
            "instruction": "nop"
          },
          {
            "addr": "14794106e",
            "instruction": "mov r9, [rbp+770h+var_60]",
            "label": "loc_14794106E"
          },
          {
            "addr": "147941075",
            "instruction": "mov rax, [rbp+770h+var_68]",
            "label": "loc_147941075"
          },
          {
            "addr": "14794107c",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14794107f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147941082",
            "instruction": "jz short loc_1479410C5",
            "refs": [
              {
                "addr": "0x1479410c5",
                "name": "loc_1479410C5"
              }
            ]
          },
          {
            "addr": "147941084",
            "instruction": "cmp byte ptr [rax], 0"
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "147941087",
            "instruction": "jnz short loc_147941096",
            "refs": [
              {
                "addr": "0x147941096",
                "name": "loc_147941096"
              }
            ]
          },
          {
            "addr": "147941089",
            "instruction": "mov rax, cs:qword_1539A4770",
            "label": "loc_147941089",
            "refs": [
              {
                "addr": "0x1539a4770",
                "name": "qword_1539A4770"
              }
            ]
          },
          {
            "addr": "147941090",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "147941096",
            "instruction": "mov rcx, [r9+0ED8h]",
            "label": "loc_147941096"
          },
          {
            "addr": "14794109d",
            "instruction": "call sub_1462747A0",
            "refs": [
              {
                "addr": "0x1462747a0",
                "name": "sub_1462747A0"
              }
            ]
          },
          {
            "addr": "1479410a2",
            "instruction": "nop"
          },
          {
            "addr": "1479410a3",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_1479410A3"
          },
          {
            "addr": "1479410aa",
            "instruction": "movaps xmm6, [rbp+770h+var_50]"
          },
          {
            "addr": "1479410b1",
            "instruction": "add rsp, 7B8h"
          },
          {
            "addr": "1479410b8",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479410b9",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479410ba",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479410bb",
            "instruction": "pop r12"
          },
          {
            "addr": "1479410bd",
            "instruction": "pop r13"
          },
          {
            "addr": "1479410bf",
            "instruction": "pop r14"
          },
          {
            "addr": "1479410c1",
            "instruction": "pop r15"
          },
          {
            "addr": "1479410c3",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479410c4",
            "instruction": "retn"
          },
          {
            "addr": "1479410c5",
            "instruction": "mov rax, cs:qword_1539A4768",
            "label": "loc_1479410C5",
            "refs": [
              {
                "addr": "0x1539a4768",
                "name": "qword_1539A4768"
              }
            ]
          },
          {
            "addr": "1479410cc",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479410d2",
            "instruction": "mov rax, [rbp+770h+var_68]"
          },
          {
            "addr": "1479410d9",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479410dc",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479410df",
            "instruction": "jz short loc_147941089",
            "refs": [
              {
                "addr": "0x147941089",
                "name": "loc_147941089"
              }
            ]
          },
          {
            "addr": "1479410e1",
            "instruction": "jmp short loc_147941096",
            "refs": [
              {
                "addr": "0x147941096",
                "name": "loc_147941096"
              }
            ]
          },
          {
            "addr": "1479410e3",
            "instruction": "call sub_1408ADBD0",
            "label": "loc_1479410E3",
            "refs": [
              {
                "addr": "0x1408adbd0",
                "name": "sub_1408ADBD0"
              }
            ]
          },
          {
            "addr": "1479410e8",
            "instruction": "mov ecx, 18h",
            "label": "loc_1479410E8"
          },
          {
            "addr": "1479410ed",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479410f0",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479410f5",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "1479410f8",
            "instruction": "jmp loc_14793EE1F",
            "refs": [
              {
                "addr": "0x14793ee1f",
                "name": "loc_14793EE1F"
              }
            ]
          },
          {
            "addr": "1479410fd",
            "instruction": "mov ecx, 0A0h",
            "label": "loc_1479410FD"
          },
          {
            "addr": "147941102",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941107",
            "instruction": "nop"
          },
          {
            "addr": "147941108",
            "instruction": "jmp loc_14793F1E0",
            "refs": [
              {
                "addr": "0x14793f1e0",
                "name": "loc_14793F1E0"
              }
            ]
          },
          {
            "addr": "14794110d",
            "instruction": "mov ecx, 48h ; 'H'",
            "label": "loc_14794110D"
          },
          {
            "addr": "147941112",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941117",
            "instruction": "nop"
          },
          {
            "addr": "147941118",
            "instruction": "jmp loc_14793F3BF",
            "refs": [
              {
                "addr": "0x14793f3bf",
                "name": "loc_14793F3BF"
              }
            ]
          },
          {
            "addr": "14794111d",
            "instruction": "mov ecx, 20h ; ' '",
            "label": "loc_14794111D"
          },
          {
            "addr": "147941122",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941127",
            "instruction": "nop"
          },
          {
            "addr": "147941128",
            "instruction": "jmp loc_14793F569",
            "refs": [
              {
                "addr": "0x14793f569",
                "name": "loc_14793F569"
              }
            ]
          },
          {
            "addr": "14794112d",
            "instruction": "mov ecx, 28h ; '('",
            "label": "loc_14794112D"
          },
          {
            "addr": "147941132",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941137",
            "instruction": "nop"
          },
          {
            "addr": "147941138",
            "instruction": "jmp loc_14793F5D4",
            "refs": [
              {
                "addr": "0x14793f5d4",
                "name": "loc_14793F5D4"
              }
            ]
          },
          {
            "addr": "14794113d",
            "instruction": "mov ecx, 0C8h",
            "label": "loc_14794113D"
          },
          {
            "addr": "147941142",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941147",
            "instruction": "nop"
          },
          {
            "addr": "147941148",
            "instruction": "jmp loc_14793F7CC",
            "refs": [
              {
                "addr": "0x14793f7cc",
                "name": "loc_14793F7CC"
              }
            ]
          },
          {
            "addr": "14794114d",
            "instruction": "mov ecx, 18h",
            "label": "loc_14794114D"
          },
          {
            "addr": "147941152",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941157",
            "instruction": "nop"
          },
          {
            "addr": "147941158",
            "instruction": "jmp loc_14793F7FC",
            "refs": [
              {
                "addr": "0x14793f7fc",
                "name": "loc_14793F7FC"
              }
            ]
          },
          {
            "addr": "14794115d",
            "instruction": "mov ecx, 0E8h",
            "label": "loc_14794115D"
          },
          {
            "addr": "147941162",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941167",
            "instruction": "nop"
          },
          {
            "addr": "147941168",
            "instruction": "jmp loc_14793F9BC",
            "refs": [
              {
                "addr": "0x14793f9bc",
                "name": "loc_14793F9BC"
              }
            ]
          },
          {
            "addr": "14794116d",
            "instruction": "mov ecx, 38h ; '8'",
            "label": "loc_14794116D"
          },
          {
            "addr": "147941172",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941177",
            "instruction": "nop"
          },
          {
            "addr": "147941178",
            "instruction": "jmp loc_14793FA07",
            "refs": [
              {
                "addr": "0x14793fa07",
                "name": "loc_14793FA07"
              }
            ]
          },
          {
            "addr": "14794117d",
            "instruction": "mov ecx, 18h",
            "label": "loc_14794117D"
          },
          {
            "addr": "147941182",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941187",
            "instruction": "nop"
          },
          {
            "addr": "147941188",
            "instruction": "jmp loc_14793FA37",
            "refs": [
              {
                "addr": "0x14793fa37",
                "name": "loc_14793FA37"
              }
            ]
          },
          {
            "addr": "14794118d",
            "instruction": "mov ecx, 188h",
            "label": "loc_14794118D"
          },
          {
            "addr": "147941192",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941197",
            "instruction": "nop"
          },
          {
            "addr": "147941198",
            "instruction": "jmp loc_14793FABB",
            "refs": [
              {
                "addr": "0x14793fabb",
                "name": "loc_14793FABB"
              }
            ]
          },
          {
            "addr": "14794119d",
            "instruction": "mov ecx, 10h",
            "label": "loc_14794119D"
          },
          {
            "addr": "1479411a2",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479411a7",
            "instruction": "nop"
          },
          {
            "addr": "1479411a8",
            "instruction": "jmp loc_14793FBB7",
            "refs": [
              {
                "addr": "0x14793fbb7",
                "name": "loc_14793FBB7"
              }
            ]
          },
          {
            "addr": "1479411ad",
            "instruction": "mov ecx, 10h",
            "label": "loc_1479411AD"
          },
          {
            "addr": "1479411b2",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479411b7",
            "instruction": "nop"
          },
          {
            "addr": "1479411b8",
            "instruction": "jmp loc_14793FC20",
            "refs": [
              {
                "addr": "0x14793fc20",
                "name": "loc_14793FC20"
              }
            ]
          },
          {
            "addr": "1479411bd",
            "instruction": "mov ecx, 60h ; '`'",
            "label": "loc_1479411BD"
          },
          {
            "addr": "1479411c2",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479411c7",
            "instruction": "nop"
          },
          {
            "addr": "1479411c8",
            "instruction": "jmp loc_14793FCBD",
            "refs": [
              {
                "addr": "0x14793fcbd",
                "name": "loc_14793FCBD"
              }
            ]
          },
          {
            "addr": "1479411cd",
            "instruction": "mov [rbp+770h+var_B8], rdi",
            "label": "loc_1479411CD"
          },
          {
            "addr": "1479411d4",
            "instruction": "mov ecx, 60h ; '`'",
            "label": "loc_1479411D4"
          },
          {
            "addr": "1479411d9",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479411dc",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479411e1",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "1479411e4",
            "instruction": "jmp loc_14793FD1D",
            "refs": [
              {
                "addr": "0x14793fd1d",
                "name": "loc_14793FD1D"
              }
            ]
          },
          {
            "addr": "1479411e9",
            "instruction": "mov ecx, 40h ; '@'",
            "label": "loc_1479411E9"
          },
          {
            "addr": "1479411ee",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479411f3",
            "instruction": "nop"
          },
          {
            "addr": "1479411f4",
            "instruction": "jmp loc_14794003E",
            "refs": [
              {
                "addr": "0x14794003e",
                "name": "loc_14794003E"
              }
            ]
          },
          {
            "addr": "1479411f9",
            "instruction": "mov ecx, 0C0h",
            "label": "loc_1479411F9"
          },
          {
            "addr": "1479411fe",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941203",
            "instruction": "nop"
          },
          {
            "addr": "147941204",
            "instruction": "jmp loc_14794007D",
            "refs": [
              {
                "addr": "0x14794007d",
                "name": "loc_14794007D"
              }
            ]
          },
          {
            "addr": "147941209",
            "instruction": "mov ecx, 80h",
            "label": "loc_147941209"
          },
          {
            "addr": "14794120e",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941213",
            "instruction": "nop"
          },
          {
            "addr": "147941214",
            "instruction": "jmp loc_1479400F3",
            "refs": [
              {
                "addr": "0x1479400f3",
                "name": "loc_1479400F3"
              }
            ]
          },
          {
            "addr": "147941219",
            "instruction": "mov ecx, 68h ; 'h'",
            "label": "loc_147941219"
          },
          {
            "addr": "14794121e",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941223",
            "instruction": "nop"
          },
          {
            "addr": "147941224",
            "instruction": "jmp loc_147940202",
            "refs": [
              {
                "addr": "0x147940202",
                "name": "loc_147940202"
              }
            ]
          },
          {
            "addr": "147941229",
            "instruction": "mov ecx, 48h ; 'H'",
            "label": "loc_147941229"
          },
          {
            "addr": "14794122e",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941233",
            "instruction": "nop"
          },
          {
            "addr": "147941234",
            "instruction": "jmp loc_14794062B",
            "refs": [
              {
                "addr": "0x14794062b",
                "name": "loc_14794062B"
              }
            ]
          },
          {
            "addr": "147941239",
            "instruction": "mov ecx, 90h",
            "label": "loc_147941239"
          },
          {
            "addr": "14794123e",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941243",
            "instruction": "nop"
          },
          {
            "addr": "147941244",
            "instruction": "jmp loc_147940F0A",
            "refs": [
              {
                "addr": "0x147940f0a",
                "name": "loc_147940F0A"
              }
            ]
          },
          {
            "addr": "147941249",
            "instruction": "mov ecx, 120h",
            "label": "loc_147941249"
          },
          {
            "addr": "14794124e",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941253",
            "instruction": "nop"
          },
          {
            "addr": "147941254",
            "instruction": "jmp loc_147940820",
            "refs": [
              {
                "addr": "0x147940820",
                "name": "loc_147940820"
              }
            ]
          },
          {
            "addr": "147941259",
            "instruction": "mov ecx, 10h",
            "label": "loc_147941259"
          },
          {
            "addr": "14794125e",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941263",
            "instruction": "nop"
          },
          {
            "addr": "147941264",
            "instruction": "jmp loc_14794087D",
            "refs": [
              {
                "addr": "0x14794087d",
                "name": "loc_14794087D"
              }
            ]
          },
          {
            "addr": "147941269",
            "instruction": "mov ecx, 5C8h",
            "label": "loc_147941269"
          },
          {
            "addr": "14794126e",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147941273",
            "instruction": "nop"
          },
          {
            "addr": "147941274",
            "instruction": "jmp loc_14794098D",
            "refs": [
              {
                "addr": "0x14794098d",
                "name": "loc_14794098D"
              }
            ]
          },
          {
            "addr": "147941279",
            "instruction": "lea rcx, dword_1539DB640",
            "label": "loc_147941279",
            "refs": [
              {
                "addr": "0x1539db640",
                "name": "dword_1539DB640"
              }
            ]
          },
          {
            "addr": "147941280",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "147941285",
            "instruction": "cmp cs:dword_1539DB640, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539db640",
                "name": "dword_1539DB640"
              }
            ]
          },
          {
            "addr": "14794128c",
            "instruction": "jnz loc_147940683",
            "refs": [
              {
                "addr": "0x147940683",
                "name": "loc_147940683"
              }
            ]
          },
          {
            "addr": "147941292",
            "instruction": "lea rcx, qword_1539DB5C0",
            "label": "loc_147941292",
            "refs": [
              {
                "addr": "0x1539db5c0",
                "name": "qword_1539DB5C0"
              }
            ]
          },
          {
            "addr": "147941299",
            "instruction": "call sub_142C74A10",
            "refs": [
              {
                "addr": "0x142c74a10",
                "name": "sub_142C74A10"
              }
            ]
          },
          {
            "addr": "14794129e",
            "instruction": "nop"
          },
          {
            "addr": "14794129f",
            "instruction": "lea rcx, sub_142C74B70; void (__cdecl *)()",
            "comments": [
              "void (__cdecl *)()"
            ],
            "refs": [
              {
                "addr": "0x142c74b70",
                "name": "sub_142C74B70"
              }
            ]
          },
          {
            "addr": "1479412a6",
            "instruction": "call atexit",
            "refs": [
              {
                "addr": "0x1500bae50",
                "name": "atexit"
              }
            ]
          },
          {
            "addr": "1479412ab",
            "instruction": "lea rcx, dword_1539DB640",
            "refs": [
              {
                "addr": "0x1539db640",
                "name": "dword_1539DB640"
              }
            ]
          },
          {
            "addr": "1479412b2",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "1479412b7",
            "instruction": "mov rbx, [rbp+770h+var_60]"
          },
          {
            "addr": "1479412be",
            "instruction": "jmp loc_147940683",
            "refs": [
              {
                "addr": "0x147940683",
                "name": "loc_147940683"
              }
            ]
          },
          {
            "addr": "1479412c3",
            "instruction": "mov ecx, 5; int",
            "label": "loc_1479412C3",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "1479412c8",
            "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
            "refs": [
              {
                "addr": "0x1500caa90",
                "name": "?_Throw_Cpp_error@std@@YAXH@Z"
              }
            ]
          },
          {
            "addr": "1479412cd",
            "instruction": "nop"
          },
          {
            "addr": "1479412ce",
            "instruction": "mov cs:dword_1539A54C4, 7FFFFFFEh",
            "label": "loc_1479412CE",
            "refs": [
              {
                "addr": "0x1539a54c4",
                "name": "dword_1539A54C4"
              }
            ]
          },
          {
            "addr": "1479412d8",
            "instruction": "mov ecx, 6; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "1479412dd",
            "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
            "refs": [
              {
                "addr": "0x1500caa90",
                "name": "?_Throw_Cpp_error@std@@YAXH@Z"
              }
            ]
          },
          {
            "addr": "1479412e2",
            "instruction": "nop"
          },
          {
            "addr": "1479412e3",
            "instruction": "mov [rsp+7F0h+Reserved], 0; Reserved",
            "label": "loc_1479412E3",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "1479412ec",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "1479412ee",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "1479412f0",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "1479412f3",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "1479412f6",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "1479412fc",
            "instruction": "lea rcx, dword_1539A6CE0",
            "label": "loc_1479412FC",
            "refs": [
              {
                "addr": "0x1539a6ce0",
                "name": "dword_1539A6CE0"
              }
            ]
          },
          {
            "addr": "147941303",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "147941308",
            "instruction": "cmp cs:dword_1539A6CE0, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539a6ce0",
                "name": "dword_1539A6CE0"
              }
            ]
          },
          {
            "addr": "14794130f",
            "instruction": "jnz loc_147940C49",
            "refs": [
              {
                "addr": "0x147940c49",
                "name": "loc_147940C49"
              }
            ]
          },
          {
            "addr": "147941315",
            "instruction": "lea rcx, qword_1539A6CC0",
            "label": "loc_147941315",
            "refs": [
              {
                "addr": "0x1539a6cc0",
                "name": "qword_1539A6CC0"
              }
            ]
          },
          {
            "addr": "14794131c",
            "instruction": "call sub_140D3C0D0",
            "refs": [
              {
                "addr": "0x140d3c0d0",
                "name": "sub_140D3C0D0"
              }
            ]
          },
          {
            "addr": "147941321",
            "instruction": "nop"
          },
          {
            "addr": "147941322",
            "instruction": "lea rcx, sub_140D3C2F0; void (__cdecl *)()",
            "label": "loc_147941322",
            "comments": [
              "void (__cdecl *)()"
            ],
            "refs": [
              {
                "addr": "0x140d3c2f0",
                "name": "sub_140D3C2F0"
              }
            ]
          },
          {
            "addr": "147941329",
            "instruction": "call atexit",
            "refs": [
              {
                "addr": "0x1500bae50",
                "name": "atexit"
              }
            ]
          },
          {
            "addr": "14794132e",
            "instruction": "lea rcx, dword_1539A6CE0",
            "refs": [
              {
                "addr": "0x1539a6ce0",
                "name": "dword_1539A6CE0"
              }
            ]
          },
          {
            "addr": "147941335",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "14794133a",
            "instruction": "jmp loc_147940C49",
            "refs": [
              {
                "addr": "0x147940c49",
                "name": "loc_147940C49"
              }
            ]
          },
          {
            "addr": "14794133f",
            "instruction": "lea rcx, stru_153958C80; SRWLock",
            "label": "loc_14794133F",
            "comments": [
              "SRWLock"
            ],
            "refs": [
              {
                "addr": "0x153958c80",
                "name": "stru_153958C80"
              }
            ]
          },
          {
            "addr": "147941346",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "14794134b",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "147941350",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941350"
          },
          {
            "addr": "147941355",
            "instruction": "push rbp"
          },
          {
            "addr": "147941356",
            "instruction": "push r15"
          },
          {
            "addr": "147941358",
            "instruction": "push r14"
          },
          {
            "addr": "14794135a",
            "instruction": "push r13"
          },
          {
            "addr": "14794135c",
            "instruction": "push r12"
          },
          {
            "addr": "14794135e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794135f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941360",
            "instruction": "push rbx"
          },
          {
            "addr": "147941361",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941365",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794136c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941371",
            "instruction": "mov edx, 48h ; 'H'"
          },
          {
            "addr": "147941376",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "14794137d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147941382",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941387",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14794138b",
            "instruction": "pop rbx"
          },
          {
            "addr": "14794138c",
            "instruction": "pop rdi"
          },
          {
            "addr": "14794138d",
            "instruction": "pop rsi"
          },
          {
            "addr": "14794138e",
            "instruction": "pop r12"
          },
          {
            "addr": "147941390",
            "instruction": "pop r13"
          },
          {
            "addr": "147941392",
            "instruction": "pop r14"
          },
          {
            "addr": "147941394",
            "instruction": "pop r15"
          },
          {
            "addr": "147941396",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941397",
            "instruction": "retn"
          },
          {
            "addr": "1479413a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479413A0"
          },
          {
            "addr": "1479413a5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479413a6",
            "instruction": "push r15"
          },
          {
            "addr": "1479413a8",
            "instruction": "push r14"
          },
          {
            "addr": "1479413aa",
            "instruction": "push r13"
          },
          {
            "addr": "1479413ac",
            "instruction": "push r12"
          },
          {
            "addr": "1479413ae",
            "instruction": "push rsi"
          },
          {
            "addr": "1479413af",
            "instruction": "push rdi"
          },
          {
            "addr": "1479413b0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479413b1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479413b5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479413bc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479413c1",
            "instruction": "mov rcx, [rbp+770h+var_C8]"
          },
          {
            "addr": "1479413c8",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1479413cd",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479413d2",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479413d6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479413d7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479413d8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479413d9",
            "instruction": "pop r12"
          },
          {
            "addr": "1479413db",
            "instruction": "pop r13"
          },
          {
            "addr": "1479413dd",
            "instruction": "pop r14"
          },
          {
            "addr": "1479413df",
            "instruction": "pop r15"
          },
          {
            "addr": "1479413e1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479413e2",
            "instruction": "retn"
          },
          {
            "addr": "1479413f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479413F0"
          },
          {
            "addr": "1479413f5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479413f6",
            "instruction": "push r15"
          },
          {
            "addr": "1479413f8",
            "instruction": "push r14"
          },
          {
            "addr": "1479413fa",
            "instruction": "push r13"
          },
          {
            "addr": "1479413fc",
            "instruction": "push r12"
          },
          {
            "addr": "1479413fe",
            "instruction": "push rsi"
          },
          {
            "addr": "1479413ff",
            "instruction": "push rdi"
          },
          {
            "addr": "147941400",
            "instruction": "push rbx"
          },
          {
            "addr": "147941401",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941405",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794140c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941411",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "147941418",
            "instruction": "call sub_144B52FE0",
            "refs": [
              {
                "addr": "0x144b52fe0",
                "name": "sub_144B52FE0"
              }
            ]
          },
          {
            "addr": "14794141d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941422",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941426",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941427",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941428",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941429",
            "instruction": "pop r12"
          },
          {
            "addr": "14794142b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794142d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794142f",
            "instruction": "pop r15"
          },
          {
            "addr": "147941431",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941432",
            "instruction": "retn"
          },
          {
            "addr": "147941440",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941440"
          },
          {
            "addr": "147941445",
            "instruction": "push rbp"
          },
          {
            "addr": "147941446",
            "instruction": "push r15"
          },
          {
            "addr": "147941448",
            "instruction": "push r14"
          },
          {
            "addr": "14794144a",
            "instruction": "push r13"
          },
          {
            "addr": "14794144c",
            "instruction": "push r12"
          },
          {
            "addr": "14794144e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794144f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941450",
            "instruction": "push rbx"
          },
          {
            "addr": "147941451",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941455",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794145c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941461",
            "instruction": "mov rcx, [rbp+770h+var_C0]"
          },
          {
            "addr": "147941468",
            "instruction": "call sub_144B52FE0",
            "refs": [
              {
                "addr": "0x144b52fe0",
                "name": "sub_144B52FE0"
              }
            ]
          },
          {
            "addr": "14794146d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941472",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941476",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941477",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941478",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941479",
            "instruction": "pop r12"
          },
          {
            "addr": "14794147b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794147d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794147f",
            "instruction": "pop r15"
          },
          {
            "addr": "147941481",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941482",
            "instruction": "retn"
          },
          {
            "addr": "147941490",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941490"
          },
          {
            "addr": "147941495",
            "instruction": "push rbp"
          },
          {
            "addr": "147941496",
            "instruction": "push r15"
          },
          {
            "addr": "147941498",
            "instruction": "push r14"
          },
          {
            "addr": "14794149a",
            "instruction": "push r13"
          },
          {
            "addr": "14794149c",
            "instruction": "push r12"
          },
          {
            "addr": "14794149e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794149f",
            "instruction": "push rdi"
          },
          {
            "addr": "1479414a0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479414a1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479414a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479414ac",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479414b1",
            "instruction": "mov rcx, [rbp+770h+var_80]"
          },
          {
            "addr": "1479414b8",
            "instruction": "call sub_140960960",
            "refs": [
              {
                "addr": "0x140960960",
                "name": "sub_140960960"
              }
            ]
          },
          {
            "addr": "1479414bd",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "1479414c4",
            "instruction": "call sub_140D55880",
            "refs": [
              {
                "addr": "0x140d55880",
                "name": "sub_140D55880"
              }
            ]
          },
          {
            "addr": "1479414c9",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479414ce",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479414d2",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479414d3",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479414d4",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479414d5",
            "instruction": "pop r12"
          },
          {
            "addr": "1479414d7",
            "instruction": "pop r13"
          },
          {
            "addr": "1479414d9",
            "instruction": "pop r14"
          },
          {
            "addr": "1479414db",
            "instruction": "pop r15"
          },
          {
            "addr": "1479414dd",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479414de",
            "instruction": "retn"
          },
          {
            "addr": "1479414e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479414E0"
          },
          {
            "addr": "1479414e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479414e6",
            "instruction": "push r15"
          },
          {
            "addr": "1479414e8",
            "instruction": "push r14"
          },
          {
            "addr": "1479414ea",
            "instruction": "push r13"
          },
          {
            "addr": "1479414ec",
            "instruction": "push r12"
          },
          {
            "addr": "1479414ee",
            "instruction": "push rsi"
          },
          {
            "addr": "1479414ef",
            "instruction": "push rdi"
          },
          {
            "addr": "1479414f0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479414f1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479414f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479414fc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941501",
            "instruction": "mov edx, 0C8h"
          },
          {
            "addr": "147941506",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "14794150d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147941512",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941517",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14794151b",
            "instruction": "pop rbx"
          },
          {
            "addr": "14794151c",
            "instruction": "pop rdi"
          },
          {
            "addr": "14794151d",
            "instruction": "pop rsi"
          },
          {
            "addr": "14794151e",
            "instruction": "pop r12"
          },
          {
            "addr": "147941520",
            "instruction": "pop r13"
          },
          {
            "addr": "147941522",
            "instruction": "pop r14"
          },
          {
            "addr": "147941524",
            "instruction": "pop r15"
          },
          {
            "addr": "147941526",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941527",
            "instruction": "retn"
          },
          {
            "addr": "147941530",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941530"
          },
          {
            "addr": "147941535",
            "instruction": "push rbp"
          },
          {
            "addr": "147941536",
            "instruction": "push r15"
          },
          {
            "addr": "147941538",
            "instruction": "push r14"
          },
          {
            "addr": "14794153a",
            "instruction": "push r13"
          },
          {
            "addr": "14794153c",
            "instruction": "push r12"
          },
          {
            "addr": "14794153e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794153f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941540",
            "instruction": "push rbx"
          },
          {
            "addr": "147941541",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941545",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794154c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941551",
            "instruction": "mov edx, 0E8h"
          },
          {
            "addr": "147941556",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "14794155d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147941562",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941567",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14794156b",
            "instruction": "pop rbx"
          },
          {
            "addr": "14794156c",
            "instruction": "pop rdi"
          },
          {
            "addr": "14794156d",
            "instruction": "pop rsi"
          },
          {
            "addr": "14794156e",
            "instruction": "pop r12"
          },
          {
            "addr": "147941570",
            "instruction": "pop r13"
          },
          {
            "addr": "147941572",
            "instruction": "pop r14"
          },
          {
            "addr": "147941574",
            "instruction": "pop r15"
          },
          {
            "addr": "147941576",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941577",
            "instruction": "retn"
          },
          {
            "addr": "147941580",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941580"
          },
          {
            "addr": "147941585",
            "instruction": "push rbp"
          },
          {
            "addr": "147941586",
            "instruction": "push r15"
          },
          {
            "addr": "147941588",
            "instruction": "push r14"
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "14794158a",
            "instruction": "push r13"
          },
          {
            "addr": "14794158c",
            "instruction": "push r12"
          },
          {
            "addr": "14794158e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794158f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941590",
            "instruction": "push rbx"
          },
          {
            "addr": "147941591",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941595",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794159c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479415a1",
            "instruction": "mov edx, 38h ; '8'"
          },
          {
            "addr": "1479415a6",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "1479415ad",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479415b2",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479415b7",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479415bb",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479415bc",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479415bd",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479415be",
            "instruction": "pop r12"
          },
          {
            "addr": "1479415c0",
            "instruction": "pop r13"
          },
          {
            "addr": "1479415c2",
            "instruction": "pop r14"
          },
          {
            "addr": "1479415c4",
            "instruction": "pop r15"
          },
          {
            "addr": "1479415c6",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479415c7",
            "instruction": "retn"
          },
          {
            "addr": "1479415d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479415D0"
          },
          {
            "addr": "1479415d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479415d6",
            "instruction": "push r15"
          },
          {
            "addr": "1479415d8",
            "instruction": "push r14"
          },
          {
            "addr": "1479415da",
            "instruction": "push r13"
          },
          {
            "addr": "1479415dc",
            "instruction": "push r12"
          },
          {
            "addr": "1479415de",
            "instruction": "push rsi"
          },
          {
            "addr": "1479415df",
            "instruction": "push rdi"
          },
          {
            "addr": "1479415e0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479415e1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479415e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479415ec",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479415f1",
            "instruction": "mov edx, 188h"
          },
          {
            "addr": "1479415f6",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "1479415fd",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147941602",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941607",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14794160b",
            "instruction": "pop rbx"
          },
          {
            "addr": "14794160c",
            "instruction": "pop rdi"
          },
          {
            "addr": "14794160d",
            "instruction": "pop rsi"
          },
          {
            "addr": "14794160e",
            "instruction": "pop r12"
          },
          {
            "addr": "147941610",
            "instruction": "pop r13"
          },
          {
            "addr": "147941612",
            "instruction": "pop r14"
          },
          {
            "addr": "147941614",
            "instruction": "pop r15"
          },
          {
            "addr": "147941616",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941617",
            "instruction": "retn"
          },
          {
            "addr": "147941620",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941620"
          },
          {
            "addr": "147941625",
            "instruction": "push rbp"
          },
          {
            "addr": "147941626",
            "instruction": "push r15"
          },
          {
            "addr": "147941628",
            "instruction": "push r14"
          },
          {
            "addr": "14794162a",
            "instruction": "push r13"
          },
          {
            "addr": "14794162c",
            "instruction": "push r12"
          },
          {
            "addr": "14794162e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794162f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941630",
            "instruction": "push rbx"
          },
          {
            "addr": "147941631",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941635",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794163c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941641",
            "instruction": "mov rcx, [rbp+770h+var_78]"
          },
          {
            "addr": "147941648",
            "instruction": "call sub_140079400",
            "refs": [
              {
                "addr": "0x140079400",
                "name": "sub_140079400"
              }
            ]
          },
          {
            "addr": "14794164d",
            "instruction": "mov rcx, [rbp+770h+var_88]"
          },
          {
            "addr": "147941654",
            "instruction": "call sub_14797A300",
            "refs": [
              {
                "addr": "0x14797a300",
                "name": "sub_14797A300"
              }
            ]
          },
          {
            "addr": "147941659",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "14794165e",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941662",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941663",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941664",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941665",
            "instruction": "pop r12"
          },
          {
            "addr": "147941667",
            "instruction": "pop r13"
          },
          {
            "addr": "147941669",
            "instruction": "pop r14"
          },
          {
            "addr": "14794166b",
            "instruction": "pop r15"
          },
          {
            "addr": "14794166d",
            "instruction": "pop rbp"
          },
          {
            "addr": "14794166e",
            "instruction": "retn"
          },
          {
            "addr": "147941670",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941670"
          },
          {
            "addr": "147941675",
            "instruction": "push rbp"
          },
          {
            "addr": "147941676",
            "instruction": "push r15"
          },
          {
            "addr": "147941678",
            "instruction": "push r14"
          },
          {
            "addr": "14794167a",
            "instruction": "push r13"
          },
          {
            "addr": "14794167c",
            "instruction": "push r12"
          },
          {
            "addr": "14794167e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794167f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941680",
            "instruction": "push rbx"
          },
          {
            "addr": "147941681",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941685",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794168c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941691",
            "instruction": "mov edx, 40h ; '@'"
          },
          {
            "addr": "147941696",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "14794169d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479416a2",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479416a7",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479416ab",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479416ac",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479416ad",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479416ae",
            "instruction": "pop r12"
          },
          {
            "addr": "1479416b0",
            "instruction": "pop r13"
          },
          {
            "addr": "1479416b2",
            "instruction": "pop r14"
          },
          {
            "addr": "1479416b4",
            "instruction": "pop r15"
          },
          {
            "addr": "1479416b6",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479416b7",
            "instruction": "retn"
          },
          {
            "addr": "1479416c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479416C0"
          },
          {
            "addr": "1479416c5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479416c6",
            "instruction": "push r15"
          },
          {
            "addr": "1479416c8",
            "instruction": "push r14"
          },
          {
            "addr": "1479416ca",
            "instruction": "push r13"
          },
          {
            "addr": "1479416cc",
            "instruction": "push r12"
          },
          {
            "addr": "1479416ce",
            "instruction": "push rsi"
          },
          {
            "addr": "1479416cf",
            "instruction": "push rdi"
          },
          {
            "addr": "1479416d0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479416d1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479416d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479416dc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479416e1",
            "instruction": "lea rcx, [rbp+770h+SRWLock]"
          },
          {
            "addr": "1479416e5",
            "instruction": "call sub_1408ADF50",
            "refs": [
              {
                "addr": "0x1408adf50",
                "name": "sub_1408ADF50"
              }
            ]
          },
          {
            "addr": "1479416ea",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479416ef",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479416f3",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479416f4",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479416f5",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479416f6",
            "instruction": "pop r12"
          },
          {
            "addr": "1479416f8",
            "instruction": "pop r13"
          },
          {
            "addr": "1479416fa",
            "instruction": "pop r14"
          },
          {
            "addr": "1479416fc",
            "instruction": "pop r15"
          },
          {
            "addr": "1479416fe",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479416ff",
            "instruction": "retn"
          },
          {
            "addr": "147941700",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941700"
          },
          {
            "addr": "147941705",
            "instruction": "push rbp"
          },
          {
            "addr": "147941706",
            "instruction": "push r15"
          },
          {
            "addr": "147941708",
            "instruction": "push r14"
          },
          {
            "addr": "14794170a",
            "instruction": "push r13"
          },
          {
            "addr": "14794170c",
            "instruction": "push r12"
          },
          {
            "addr": "14794170e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794170f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941710",
            "instruction": "push rbx"
          },
          {
            "addr": "147941711",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941715",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794171c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941721",
            "instruction": "lea rcx, [rbp+770h+var_150]"
          },
          {
            "addr": "147941728",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "14794172d",
            "instruction": "lea rcx, [rbp+770h+SRWLock]"
          },
          {
            "addr": "147941731",
            "instruction": "call sub_1408ADF50",
            "refs": [
              {
                "addr": "0x1408adf50",
                "name": "sub_1408ADF50"
              }
            ]
          },
          {
            "addr": "147941736",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "14794173b",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14794173f",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941740",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941741",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941742",
            "instruction": "pop r12"
          },
          {
            "addr": "147941744",
            "instruction": "pop r13"
          },
          {
            "addr": "147941746",
            "instruction": "pop r14"
          },
          {
            "addr": "147941748",
            "instruction": "pop r15"
          },
          {
            "addr": "14794174a",
            "instruction": "pop rbp"
          },
          {
            "addr": "14794174b",
            "instruction": "retn"
          },
          {
            "addr": "147941750",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941750"
          },
          {
            "addr": "147941755",
            "instruction": "push rbp"
          },
          {
            "addr": "147941756",
            "instruction": "push r15"
          },
          {
            "addr": "147941758",
            "instruction": "push r14"
          },
          {
            "addr": "14794175a",
            "instruction": "push r13"
          },
          {
            "addr": "14794175c",
            "instruction": "push r12"
          },
          {
            "addr": "14794175e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794175f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941760",
            "instruction": "push rbx"
          },
          {
            "addr": "147941761",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941765",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794176c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941771",
            "instruction": "lea rcx, [rbp+770h+SRWLock]"
          },
          {
            "addr": "147941775",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "14794177a",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "14794177f",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941783",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941784",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941785",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941786",
            "instruction": "pop r12"
          },
          {
            "addr": "147941788",
            "instruction": "pop r13"
          },
          {
            "addr": "14794178a",
            "instruction": "pop r14"
          },
          {
            "addr": "14794178c",
            "instruction": "pop r15"
          },
          {
            "addr": "14794178e",
            "instruction": "pop rbp"
          },
          {
            "addr": "14794178f",
            "instruction": "retn"
          },
          {
            "addr": "147941790",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941790"
          },
          {
            "addr": "147941795",
            "instruction": "push rbp"
          },
          {
            "addr": "147941796",
            "instruction": "push r15"
          },
          {
            "addr": "147941798",
            "instruction": "push r14"
          },
          {
            "addr": "14794179a",
            "instruction": "push r13"
          },
          {
            "addr": "14794179c",
            "instruction": "push r12"
          },
          {
            "addr": "14794179e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794179f",
            "instruction": "push rdi"
          },
          {
            "addr": "1479417a0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479417a1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479417a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479417ac",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479417b1",
            "instruction": "lea rcx, [rbp+770h+var_100]"
          },
          {
            "addr": "1479417b8",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "1479417bd",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479417c2",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479417c6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479417c7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479417c8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479417c9",
            "instruction": "pop r12"
          },
          {
            "addr": "1479417cb",
            "instruction": "pop r13"
          },
          {
            "addr": "1479417cd",
            "instruction": "pop r14"
          },
          {
            "addr": "1479417cf",
            "instruction": "pop r15"
          },
          {
            "addr": "1479417d1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479417d2",
            "instruction": "retn"
          },
          {
            "addr": "1479417e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479417E0"
          },
          {
            "addr": "1479417e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479417e6",
            "instruction": "push r15"
          },
          {
            "addr": "1479417e8",
            "instruction": "push r14"
          },
          {
            "addr": "1479417ea",
            "instruction": "push r13"
          },
          {
            "addr": "1479417ec",
            "instruction": "push r12"
          },
          {
            "addr": "1479417ee",
            "instruction": "push rsi"
          },
          {
            "addr": "1479417ef",
            "instruction": "push rdi"
          },
          {
            "addr": "1479417f0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479417f1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479417f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479417fc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941801",
            "instruction": "lea rcx, [rbp+770h+var_150]"
          },
          {
            "addr": "147941808",
            "instruction": "call sub_140CE9260",
            "refs": [
              {
                "addr": "0x140ce9260",
                "name": "sub_140CE9260"
              }
            ]
          },
          {
            "addr": "14794180d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941812",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941816",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941817",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941818",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941819",
            "instruction": "pop r12"
          },
          {
            "addr": "14794181b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794181d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794181f",
            "instruction": "pop r15"
          },
          {
            "addr": "147941821",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941822",
            "instruction": "retn"
          },
          {
            "addr": "147941830",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941830"
          },
          {
            "addr": "147941835",
            "instruction": "push rbp"
          },
          {
            "addr": "147941836",
            "instruction": "push r15"
          },
          {
            "addr": "147941838",
            "instruction": "push r14"
          },
          {
            "addr": "14794183a",
            "instruction": "push r13"
          },
          {
            "addr": "14794183c",
            "instruction": "push r12"
          },
          {
            "addr": "14794183e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794183f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941840",
            "instruction": "push rbx"
          },
          {
            "addr": "147941841",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941845",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794184c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941851",
            "instruction": "lea rcx, [rbp+770h+var_328]"
          },
          {
            "addr": "147941858",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "14794185d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941862",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941866",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941867",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941868",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941869",
            "instruction": "pop r12"
          },
          {
            "addr": "14794186b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794186d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794186f",
            "instruction": "pop r15"
          },
          {
            "addr": "147941871",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941872",
            "instruction": "retn"
          },
          {
            "addr": "147941880",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941880"
          },
          {
            "addr": "147941885",
            "instruction": "push rbp"
          },
          {
            "addr": "147941886",
            "instruction": "push r15"
          },
          {
            "addr": "147941888",
            "instruction": "push r14"
          },
          {
            "addr": "14794188a",
            "instruction": "push r13"
          },
          {
            "addr": "14794188c",
            "instruction": "push r12"
          },
          {
            "addr": "14794188e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794188f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941890",
            "instruction": "push rbx"
          },
          {
            "addr": "147941891",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941895",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794189c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479418a1",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "1479418a8",
            "instruction": "mov rcx, [rax+0FD8h]"
          },
          {
            "addr": "1479418af",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479418b2",
            "instruction": "jz short loc_1479418E0",
            "refs": [
              {
                "addr": "0x1479418e0",
                "name": "loc_1479418E0"
              }
            ]
          },
          {
            "addr": "1479418b4",
            "instruction": "mov rsi, [rbp+770h+var_60]"
          },
          {
            "addr": "1479418bb",
            "instruction": "lea rax, [rsi+0FA0h]"
          },
          {
            "addr": "1479418c2",
            "instruction": "cmp rcx, rax"
          },
          {
            "addr": "1479418c5",
            "instruction": "setnz dl"
          },
          {
            "addr": "1479418c8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479418cb",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "1479418cf",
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
            "addr": "1479418d5",
            "instruction": "mov qword ptr [rsi+0FD8h], 0"
          },
          {
            "addr": "1479418e0",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_1479418E0"
          },
          {
            "addr": "1479418e5",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479418e9",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479418ea",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479418eb",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479418ec",
            "instruction": "pop r12"
          },
          {
            "addr": "1479418ee",
            "instruction": "pop r13"
          },
          {
            "addr": "1479418f0",
            "instruction": "pop r14"
          },
          {
            "addr": "1479418f2",
            "instruction": "pop r15"
          },
          {
            "addr": "1479418f4",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479418f5",
            "instruction": "retn"
          },
          {
            "addr": "147941900",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941900"
          },
          {
            "addr": "147941905",
            "instruction": "push rbp"
          },
          {
            "addr": "147941906",
            "instruction": "push r15"
          },
          {
            "addr": "147941908",
            "instruction": "push r14"
          },
          {
            "addr": "14794190a",
            "instruction": "push r13"
          },
          {
            "addr": "14794190c",
            "instruction": "push r12"
          },
          {
            "addr": "14794190e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794190f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941910",
            "instruction": "push rbx"
          },
          {
            "addr": "147941911",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941915",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794191c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941921",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941928",
            "instruction": "mov rcx, [rax+0F68h]"
          },
          {
            "addr": "14794192f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941932",
            "instruction": "jz short loc_147941960",
            "refs": [
              {
                "addr": "0x147941960",
                "name": "loc_147941960"
              }
            ]
          },
          {
            "addr": "147941934",
            "instruction": "mov rsi, [rbp+770h+var_60]"
          },
          {
            "addr": "14794193b",
            "instruction": "lea rax, [rsi+0F30h]"
          },
          {
            "addr": "147941942",
            "instruction": "cmp rcx, rax"
          },
          {
            "addr": "147941945",
            "instruction": "setnz dl"
          },
          {
            "addr": "147941948",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14794194b",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "14794194f",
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
            "addr": "147941955",
            "instruction": "mov qword ptr [rsi+0F68h], 0"
          },
          {
            "addr": "147941960",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147941960"
          },
          {
            "addr": "147941965",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941969",
            "instruction": "pop rbx"
          },
          {
            "addr": "14794196a",
            "instruction": "pop rdi"
          },
          {
            "addr": "14794196b",
            "instruction": "pop rsi"
          },
          {
            "addr": "14794196c",
            "instruction": "pop r12"
          },
          {
            "addr": "14794196e",
            "instruction": "pop r13"
          },
          {
            "addr": "147941970",
            "instruction": "pop r14"
          },
          {
            "addr": "147941972",
            "instruction": "pop r15"
          },
          {
            "addr": "147941974",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941975",
            "instruction": "retn"
          },
          {
            "addr": "147941980",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941980"
          },
          {
            "addr": "147941985",
            "instruction": "push rbp"
          },
          {
            "addr": "147941986",
            "instruction": "push r15"
          },
          {
            "addr": "147941988",
            "instruction": "push r14"
          },
          {
            "addr": "14794198a",
            "instruction": "push r13"
          },
          {
            "addr": "14794198c",
            "instruction": "push r12"
          },
          {
            "addr": "14794198e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794198f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941990",
            "instruction": "push rbx"
          },
          {
            "addr": "147941991",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941995",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794199c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479419a1",
            "instruction": "mov rcx, [rbp+770h+var_158]"
          },
          {
            "addr": "1479419a8",
            "instruction": "call sub_147942790",
            "refs": [
              {
                "addr": "0x147942790",
                "name": "sub_147942790"
              }
            ]
          },
          {
            "addr": "1479419ad",
            "instruction": "mov rcx, [rbp+770h+var_160]"
          },
          {
            "addr": "1479419b4",
            "instruction": "call sub_140960960",
            "refs": [
              {
                "addr": "0x140960960",
                "name": "sub_140960960"
              }
            ]
          },
          {
            "addr": "1479419b9",
            "instruction": "mov rcx, [rbp+770h+var_68]"
          },
          {
            "addr": "1479419c0",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479419c5",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479419ca",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479419ce",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479419cf",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479419d0",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479419d1",
            "instruction": "pop r12"
          },
          {
            "addr": "1479419d3",
            "instruction": "pop r13"
          },
          {
            "addr": "1479419d5",
            "instruction": "pop r14"
          },
          {
            "addr": "1479419d7",
            "instruction": "pop r15"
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479419d9",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479419da",
            "instruction": "retn"
          },
          {
            "addr": "1479419e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479419E0"
          },
          {
            "addr": "1479419e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479419e6",
            "instruction": "push r15"
          },
          {
            "addr": "1479419e8",
            "instruction": "push r14"
          },
          {
            "addr": "1479419ea",
            "instruction": "push r13"
          },
          {
            "addr": "1479419ec",
            "instruction": "push r12"
          },
          {
            "addr": "1479419ee",
            "instruction": "push rsi"
          },
          {
            "addr": "1479419ef",
            "instruction": "push rdi"
          },
          {
            "addr": "1479419f0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479419f1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479419f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479419fc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941a01",
            "instruction": "mov rcx, [rbp+770h+var_168]"
          },
          {
            "addr": "147941a08",
            "instruction": "call sub_1479427C0",
            "refs": [
              {
                "addr": "0x1479427c0",
                "name": "sub_1479427C0"
              }
            ]
          },
          {
            "addr": "147941a0d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941a12",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941a16",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941a17",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941a18",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941a19",
            "instruction": "pop r12"
          },
          {
            "addr": "147941a1b",
            "instruction": "pop r13"
          },
          {
            "addr": "147941a1d",
            "instruction": "pop r14"
          },
          {
            "addr": "147941a1f",
            "instruction": "pop r15"
          },
          {
            "addr": "147941a21",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941a22",
            "instruction": "retn"
          },
          {
            "addr": "147941a30",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941A30"
          },
          {
            "addr": "147941a35",
            "instruction": "push rbp"
          },
          {
            "addr": "147941a36",
            "instruction": "push r15"
          },
          {
            "addr": "147941a38",
            "instruction": "push r14"
          },
          {
            "addr": "147941a3a",
            "instruction": "push r13"
          },
          {
            "addr": "147941a3c",
            "instruction": "push r12"
          },
          {
            "addr": "147941a3e",
            "instruction": "push rsi"
          },
          {
            "addr": "147941a3f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941a40",
            "instruction": "push rbx"
          },
          {
            "addr": "147941a41",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941a45",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941a4c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941a51",
            "instruction": "mov rcx, [rbp+770h+var_170]"
          },
          {
            "addr": "147941a58",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "147941a5d",
            "instruction": "mov rcx, [rbp+770h+var_178]"
          },
          {
            "addr": "147941a64",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "147941a69",
            "instruction": "mov rcx, [rbp+770h+var_180]"
          },
          {
            "addr": "147941a70",
            "instruction": "call sub_140960960",
            "refs": [
              {
                "addr": "0x140960960",
                "name": "sub_140960960"
              }
            ]
          },
          {
            "addr": "147941a75",
            "instruction": "mov rcx, [rbp+770h+var_188]"
          },
          {
            "addr": "147941a7c",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "147941a81",
            "instruction": "mov rcx, [rbp+770h+var_190]"
          },
          {
            "addr": "147941a88",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "147941a8d",
            "instruction": "mov rcx, [rbp+770h+var_198]"
          },
          {
            "addr": "147941a94",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "147941a99",
            "instruction": "mov rcx, [rbp+770h+var_1A0]"
          },
          {
            "addr": "147941aa0",
            "instruction": "call sub_1479427F0",
            "refs": [
              {
                "addr": "0x1479427f0",
                "name": "sub_1479427F0"
              }
            ]
          },
          {
            "addr": "147941aa5",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941aac",
            "instruction": "mov rcx, [rax+0BA8h]"
          },
          {
            "addr": "147941ab3",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941ab6",
            "instruction": "jz short loc_147941AC9",
            "refs": [
              {
                "addr": "0x147941ac9",
                "name": "loc_147941AC9"
              }
            ]
          },
          {
            "addr": "147941ab8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941abb",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941abe",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941ac3",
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
            "addr": "147941ac9",
            "instruction": "mov rax, [rbp+770h+var_78]",
            "label": "loc_147941AC9"
          },
          {
            "addr": "147941ad0",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "147941ad3",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941ad6",
            "instruction": "jz short loc_147941AE9",
            "refs": [
              {
                "addr": "0x147941ae9",
                "name": "loc_147941AE9"
              }
            ]
          },
          {
            "addr": "147941ad8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941adb",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941ade",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941ae3",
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
            "addr": "147941ae9",
            "instruction": "mov rcx, [rbp+770h+var_88]",
            "label": "loc_147941AE9"
          },
          {
            "addr": "147941af0",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "147941af5",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941afa",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941afe",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941aff",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941b00",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941b01",
            "instruction": "pop r12"
          },
          {
            "addr": "147941b03",
            "instruction": "pop r13"
          },
          {
            "addr": "147941b05",
            "instruction": "pop r14"
          },
          {
            "addr": "147941b07",
            "instruction": "pop r15"
          },
          {
            "addr": "147941b09",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941b0a",
            "instruction": "retn"
          },
          {
            "addr": "147941b10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941B10"
          },
          {
            "addr": "147941b15",
            "instruction": "push rbp"
          },
          {
            "addr": "147941b16",
            "instruction": "push r15"
          },
          {
            "addr": "147941b18",
            "instruction": "push r14"
          },
          {
            "addr": "147941b1a",
            "instruction": "push r13"
          },
          {
            "addr": "147941b1c",
            "instruction": "push r12"
          },
          {
            "addr": "147941b1e",
            "instruction": "push rsi"
          },
          {
            "addr": "147941b1f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941b20",
            "instruction": "push rbx"
          },
          {
            "addr": "147941b21",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941b25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941b2c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941b31",
            "instruction": "mov rcx, [rbp+770h+var_1A8]"
          },
          {
            "addr": "147941b38",
            "instruction": "call sub_1479429A0",
            "refs": [
              {
                "addr": "0x1479429a0",
                "name": "sub_1479429A0"
              }
            ]
          },
          {
            "addr": "147941b3d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941b42",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941b46",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941b47",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941b48",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941b49",
            "instruction": "pop r12"
          },
          {
            "addr": "147941b4b",
            "instruction": "pop r13"
          },
          {
            "addr": "147941b4d",
            "instruction": "pop r14"
          },
          {
            "addr": "147941b4f",
            "instruction": "pop r15"
          },
          {
            "addr": "147941b51",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941b52",
            "instruction": "retn"
          },
          {
            "addr": "147941b60",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941B60"
          },
          {
            "addr": "147941b65",
            "instruction": "push rbp"
          },
          {
            "addr": "147941b66",
            "instruction": "push r15"
          },
          {
            "addr": "147941b68",
            "instruction": "push r14"
          },
          {
            "addr": "147941b6a",
            "instruction": "push r13"
          },
          {
            "addr": "147941b6c",
            "instruction": "push r12"
          },
          {
            "addr": "147941b6e",
            "instruction": "push rsi"
          },
          {
            "addr": "147941b6f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941b70",
            "instruction": "push rbx"
          },
          {
            "addr": "147941b71",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941b75",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941b7c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941b81",
            "instruction": "mov rcx, [rbp+770h+var_1C0]"
          },
          {
            "addr": "147941b88",
            "instruction": "call sub_147942A80",
            "refs": [
              {
                "addr": "0x147942a80",
                "name": "sub_147942A80"
              }
            ]
          },
          {
            "addr": "147941b8d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941b92",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941b96",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941b97",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941b98",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941b99",
            "instruction": "pop r12"
          },
          {
            "addr": "147941b9b",
            "instruction": "pop r13"
          },
          {
            "addr": "147941b9d",
            "instruction": "pop r14"
          },
          {
            "addr": "147941b9f",
            "instruction": "pop r15"
          },
          {
            "addr": "147941ba1",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941ba2",
            "instruction": "retn"
          },
          {
            "addr": "147941bb0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941BB0"
          },
          {
            "addr": "147941bb5",
            "instruction": "push rbp"
          },
          {
            "addr": "147941bb6",
            "instruction": "push r15"
          },
          {
            "addr": "147941bb8",
            "instruction": "push r14"
          },
          {
            "addr": "147941bba",
            "instruction": "push r13"
          },
          {
            "addr": "147941bbc",
            "instruction": "push r12"
          },
          {
            "addr": "147941bbe",
            "instruction": "push rsi"
          },
          {
            "addr": "147941bbf",
            "instruction": "push rdi"
          },
          {
            "addr": "147941bc0",
            "instruction": "push rbx"
          },
          {
            "addr": "147941bc1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941bc5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941bcc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941bd1",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941bd8",
            "instruction": "mov rcx, [rax+0B58h]"
          },
          {
            "addr": "147941bdf",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941be2",
            "instruction": "jz short loc_147941BF5",
            "refs": [
              {
                "addr": "0x147941bf5",
                "name": "loc_147941BF5"
              }
            ]
          },
          {
            "addr": "147941be4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941be7",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941bea",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941bef",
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
            "addr": "147941bf5",
            "instruction": "mov rax, [rbp+770h+var_1C8]",
            "label": "loc_147941BF5"
          },
          {
            "addr": "147941bfc",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "147941bff",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941c02",
            "instruction": "jz short loc_147941C15",
            "refs": [
              {
                "addr": "0x147941c15",
                "name": "loc_147941C15"
              }
            ]
          },
          {
            "addr": "147941c04",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941c07",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941c0a",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941c0f",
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
            "addr": "147941c15",
            "instruction": "mov rcx, [rbp+770h+var_1D0]",
            "label": "loc_147941C15"
          },
          {
            "addr": "147941c1c",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "147941c21",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941c28",
            "instruction": "mov rcx, [rax+0B30h]"
          },
          {
            "addr": "147941c2f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941c32",
            "instruction": "jz short loc_147941C45",
            "refs": [
              {
                "addr": "0x147941c45",
                "name": "loc_147941C45"
              }
            ]
          },
          {
            "addr": "147941c34",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941c37",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941c3a",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941c3f",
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
            "addr": "147941c45",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_147941C45"
          },
          {
            "addr": "147941c4c",
            "instruction": "mov rcx, [rax+0B08h]"
          },
          {
            "addr": "147941c53",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941c56",
            "instruction": "jz short loc_147941C6B",
            "refs": [
              {
                "addr": "0x147941c6b",
                "name": "loc_147941C6B"
              }
            ]
          },
          {
            "addr": "147941c58",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "147941c5c",
            "instruction": "jnz short loc_147941C6B",
            "refs": [
              {
                "addr": "0x147941c6b",
                "name": "loc_147941C6B"
              }
            ]
          },
          {
            "addr": "147941c5e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941c61",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147941c65",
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
            "addr": "147941c6b",
            "instruction": "mov rax, [rbp+770h+var_80]",
            "label": "loc_147941C6B"
          },
          {
            "addr": "147941c72",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "147941c75",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941c78",
            "instruction": "jz short loc_147941C8B",
            "refs": [
              {
                "addr": "0x147941c8b",
                "name": "loc_147941C8B"
              }
            ]
          },
          {
            "addr": "147941c7a",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941c7d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941c80",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941c85",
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
            "addr": "147941c8b",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_147941C8B"
          },
          {
            "addr": "147941c92",
            "instruction": "mov rcx, [rax+0AF0h]"
          },
          {
            "addr": "147941c99",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941c9c",
            "instruction": "jz short loc_147941CAF",
            "refs": [
              {
                "addr": "0x147941caf",
                "name": "loc_147941CAF"
              }
            ]
          },
          {
            "addr": "147941c9e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941ca1",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941ca4",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941ca9",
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
            "addr": "147941caf",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_147941CAF"
          },
          {
            "addr": "147941cb6",
            "instruction": "mov rax, [rax+0AE8h]"
          },
          {
            "addr": "147941cbd",
            "instruction": "mov [rbp+770h+var_B8], rax"
          },
          {
            "addr": "147941cc4",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941cc9",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941ccd",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941cce",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941ccf",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941cd0",
            "instruction": "pop r12"
          },
          {
            "addr": "147941cd2",
            "instruction": "pop r13"
          },
          {
            "addr": "147941cd4",
            "instruction": "pop r14"
          },
          {
            "addr": "147941cd6",
            "instruction": "pop r15"
          },
          {
            "addr": "147941cd8",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941cd9",
            "instruction": "retn"
          },
          {
            "addr": "147941ce0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941CE0"
          },
          {
            "addr": "147941ce5",
            "instruction": "push rbp"
          },
          {
            "addr": "147941ce6",
            "instruction": "push r15"
          },
          {
            "addr": "147941ce8",
            "instruction": "push r14"
          },
          {
            "addr": "147941cea",
            "instruction": "push r13"
          },
          {
            "addr": "147941cec",
            "instruction": "push r12"
          },
          {
            "addr": "147941cee",
            "instruction": "push rsi"
          },
          {
            "addr": "147941cef",
            "instruction": "push rdi"
          },
          {
            "addr": "147941cf0",
            "instruction": "push rbx"
          },
          {
            "addr": "147941cf1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941cf5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941cfc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941d01",
            "instruction": "mov rcx, [rbp+770h+var_B8]"
          },
          {
            "addr": "147941d08",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941d0b",
            "instruction": "jz short loc_147941D1E",
            "refs": [
              {
                "addr": "0x147941d1e",
                "name": "loc_147941D1E"
              }
            ]
          },
          {
            "addr": "147941d0d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941d10",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941d13",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941d18",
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
            "addr": "147941d1e",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147941D1E"
          },
          {
            "addr": "147941d23",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941d27",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941d28",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941d29",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941d2a",
            "instruction": "pop r12"
          },
          {
            "addr": "147941d2c",
            "instruction": "pop r13"
          },
          {
            "addr": "147941d2e",
            "instruction": "pop r14"
          },
          {
            "addr": "147941d30",
            "instruction": "pop r15"
          },
          {
            "addr": "147941d32",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941d33",
            "instruction": "retn"
          },
          {
            "addr": "147941d40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941D40"
          },
          {
            "addr": "147941d45",
            "instruction": "push rbp"
          },
          {
            "addr": "147941d46",
            "instruction": "push r15"
          },
          {
            "addr": "147941d48",
            "instruction": "push r14"
          },
          {
            "addr": "147941d4a",
            "instruction": "push r13"
          },
          {
            "addr": "147941d4c",
            "instruction": "push r12"
          },
          {
            "addr": "147941d4e",
            "instruction": "push rsi"
          },
          {
            "addr": "147941d4f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941d50",
            "instruction": "push rbx"
          },
          {
            "addr": "147941d51",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941d55",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941d5c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941d61",
            "instruction": "mov rcx, [rbp+770h+var_1D8]"
          },
          {
            "addr": "147941d68",
            "instruction": "call sub_1409FF850",
            "refs": [
              {
                "addr": "0x1409ff850",
                "name": "sub_1409FF850"
              }
            ]
          },
          {
            "addr": "147941d6d",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941d74",
            "instruction": "mov rcx, [rax+0AD0h]"
          },
          {
            "addr": "147941d7b",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941d7e",
            "instruction": "jz short loc_147941DA9",
            "refs": [
              {
                "addr": "0x147941da9",
                "name": "loc_147941DA9"
              }
            ]
          },
          {
            "addr": "147941d80",
            "instruction": "cmp rcx, [rbp+770h+var_1B0]"
          },
          {
            "addr": "147941d87",
            "instruction": "setnz dl"
          },
          {
            "addr": "147941d8a",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941d8d",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "147941d91",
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
            "addr": "147941d97",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941d9e",
            "instruction": "mov qword ptr [rax+0AD0h], 0"
          },
          {
            "addr": "147941da9",
            "instruction": "mov rcx, [rbp+770h+var_1E0]",
            "label": "loc_147941DA9"
          },
          {
            "addr": "147941db0",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "147941db5",
            "instruction": "mov rcx, [rbp+770h+var_1E8]"
          },
          {
            "addr": "147941dbc",
            "instruction": "call sub_1416620E0",
            "refs": [
              {
                "addr": "0x1416620e0",
                "name": "sub_1416620E0"
              }
            ]
          },
          {
            "addr": "147941dc1",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941dc6",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941dca",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941dcb",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941dcc",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941dcd",
            "instruction": "pop r12"
          },
          {
            "addr": "147941dcf",
            "instruction": "pop r13"
          },
          {
            "addr": "147941dd1",
            "instruction": "pop r14"
          },
          {
            "addr": "147941dd3",
            "instruction": "pop r15"
          },
          {
            "addr": "147941dd5",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941dd6",
            "instruction": "retn"
          },
          {
            "addr": "147941de0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941DE0"
          },
          {
            "addr": "147941de5",
            "instruction": "push rbp"
          },
          {
            "addr": "147941de6",
            "instruction": "push r15"
          },
          {
            "addr": "147941de8",
            "instruction": "push r14"
          },
          {
            "addr": "147941dea",
            "instruction": "push r13"
          },
          {
            "addr": "147941dec",
            "instruction": "push r12"
          },
          {
            "addr": "147941dee",
            "instruction": "push rsi"
          },
          {
            "addr": "147941def",
            "instruction": "push rdi"
          },
          {
            "addr": "147941df0",
            "instruction": "push rbx"
          },
          {
            "addr": "147941df1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941df5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941dfc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941e01",
            "instruction": "mov rcx, [rbp+770h+var_1F0]"
          },
          {
            "addr": "147941e08",
            "instruction": "call sub_1416620E0",
            "refs": [
              {
                "addr": "0x1416620e0",
                "name": "sub_1416620E0"
              }
            ]
          },
          {
            "addr": "147941e0d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941e12",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941e16",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941e17",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941e18",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941e19",
            "instruction": "pop r12"
          },
          {
            "addr": "147941e1b",
            "instruction": "pop r13"
          },
          {
            "addr": "147941e1d",
            "instruction": "pop r14"
          },
          {
            "addr": "147941e1f",
            "instruction": "pop r15"
          },
          {
            "addr": "147941e21",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941e22",
            "instruction": "retn"
          },
          {
            "addr": "147941e30",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941E30"
          },
          {
            "addr": "147941e35",
            "instruction": "push rbp"
          },
          {
            "addr": "147941e36",
            "instruction": "push r15"
          },
          {
            "addr": "147941e38",
            "instruction": "push r14"
          },
          {
            "addr": "147941e3a",
            "instruction": "push r13"
          },
          {
            "addr": "147941e3c",
            "instruction": "push r12"
          },
          {
            "addr": "147941e3e",
            "instruction": "push rsi"
          },
          {
            "addr": "147941e3f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941e40",
            "instruction": "push rbx"
          },
          {
            "addr": "147941e41",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941e45",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941e4c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941e51",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941e58",
            "instruction": "cmp byte ptr [rax+0A10h], 1"
          },
          {
            "addr": "147941e5f",
            "instruction": "jnz short loc_147941E6D",
            "refs": [
              {
                "addr": "0x147941e6d",
                "name": "loc_147941E6D"
              }
            ]
          },
          {
            "addr": "147941e61",
            "instruction": "mov rcx, [rbp+770h+var_1B8]"
          },
          {
            "addr": "147941e68",
            "instruction": "call sub_14091D920",
            "refs": [
              {
                "addr": "0x14091d920",
                "name": "sub_14091D920"
              }
            ]
          },
          {
            "addr": "147941e6d",
            "instruction": "mov rcx, [rbp+770h+var_1F8]",
            "label": "loc_147941E6D"
          },
          {
            "addr": "147941e74",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "147941e79",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147941e7e",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941e82",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941e83",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941e84",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941e85",
            "instruction": "pop r12"
          },
          {
            "addr": "147941e87",
            "instruction": "pop r13"
          },
          {
            "addr": "147941e89",
            "instruction": "pop r14"
          },
          {
            "addr": "147941e8b",
            "instruction": "pop r15"
          },
          {
            "addr": "147941e8d",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941e8e",
            "instruction": "retn"
          },
          {
            "addr": "147941e90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941E90"
          },
          {
            "addr": "147941e95",
            "instruction": "push rbp"
          },
          {
            "addr": "147941e96",
            "instruction": "push r15"
          },
          {
            "addr": "147941e98",
            "instruction": "push r14"
          },
          {
            "addr": "147941e9a",
            "instruction": "push r13"
          },
          {
            "addr": "147941e9c",
            "instruction": "push r12"
          },
          {
            "addr": "147941e9e",
            "instruction": "push rsi"
          },
          {
            "addr": "147941e9f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941ea0",
            "instruction": "push rbx"
          },
          {
            "addr": "147941ea1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941ea5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941eac",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941eb1",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941eb8",
            "instruction": "mov rcx, [rax+6E0h]"
          },
          {
            "addr": "147941ebf",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941ec2",
            "instruction": "jz short loc_147941ED5",
            "refs": [
              {
                "addr": "0x147941ed5",
                "name": "loc_147941ED5"
              }
            ]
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "147941ec4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941ec7",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941eca",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941ecf",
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
            "addr": "147941ed5",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147941ED5"
          },
          {
            "addr": "147941eda",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941ede",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941edf",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941ee0",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941ee1",
            "instruction": "pop r12"
          },
          {
            "addr": "147941ee3",
            "instruction": "pop r13"
          },
          {
            "addr": "147941ee5",
            "instruction": "pop r14"
          },
          {
            "addr": "147941ee7",
            "instruction": "pop r15"
          },
          {
            "addr": "147941ee9",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941eea",
            "instruction": "retn"
          },
          {
            "addr": "147941ef0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941EF0"
          },
          {
            "addr": "147941ef5",
            "instruction": "push rbp"
          },
          {
            "addr": "147941ef6",
            "instruction": "push r15"
          },
          {
            "addr": "147941ef8",
            "instruction": "push r14"
          },
          {
            "addr": "147941efa",
            "instruction": "push r13"
          },
          {
            "addr": "147941efc",
            "instruction": "push r12"
          },
          {
            "addr": "147941efe",
            "instruction": "push rsi"
          },
          {
            "addr": "147941eff",
            "instruction": "push rdi"
          },
          {
            "addr": "147941f00",
            "instruction": "push rbx"
          },
          {
            "addr": "147941f01",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941f05",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941f0c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941f11",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941f18",
            "instruction": "mov rcx, [rax+6D0h]"
          },
          {
            "addr": "147941f1f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941f22",
            "instruction": "jz short loc_147941F35",
            "refs": [
              {
                "addr": "0x147941f35",
                "name": "loc_147941F35"
              }
            ]
          },
          {
            "addr": "147941f24",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941f27",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941f2a",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941f2f",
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
            "addr": "147941f35",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147941F35"
          },
          {
            "addr": "147941f3a",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941f3e",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941f3f",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941f40",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941f41",
            "instruction": "pop r12"
          },
          {
            "addr": "147941f43",
            "instruction": "pop r13"
          },
          {
            "addr": "147941f45",
            "instruction": "pop r14"
          },
          {
            "addr": "147941f47",
            "instruction": "pop r15"
          },
          {
            "addr": "147941f49",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941f4a",
            "instruction": "retn"
          },
          {
            "addr": "147941f50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941F50"
          },
          {
            "addr": "147941f55",
            "instruction": "push rbp"
          },
          {
            "addr": "147941f56",
            "instruction": "push r15"
          },
          {
            "addr": "147941f58",
            "instruction": "push r14"
          },
          {
            "addr": "147941f5a",
            "instruction": "push r13"
          },
          {
            "addr": "147941f5c",
            "instruction": "push r12"
          },
          {
            "addr": "147941f5e",
            "instruction": "push rsi"
          },
          {
            "addr": "147941f5f",
            "instruction": "push rdi"
          },
          {
            "addr": "147941f60",
            "instruction": "push rbx"
          },
          {
            "addr": "147941f61",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941f65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941f6c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941f71",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941f78",
            "instruction": "mov rcx, [rax+6C8h]"
          },
          {
            "addr": "147941f7f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941f82",
            "instruction": "jz short loc_147941F95",
            "refs": [
              {
                "addr": "0x147941f95",
                "name": "loc_147941F95"
              }
            ]
          },
          {
            "addr": "147941f84",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941f87",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147941f8a",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147941f8f",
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
            "addr": "147941f95",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147941F95"
          },
          {
            "addr": "147941f9a",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147941f9e",
            "instruction": "pop rbx"
          },
          {
            "addr": "147941f9f",
            "instruction": "pop rdi"
          },
          {
            "addr": "147941fa0",
            "instruction": "pop rsi"
          },
          {
            "addr": "147941fa1",
            "instruction": "pop r12"
          },
          {
            "addr": "147941fa3",
            "instruction": "pop r13"
          },
          {
            "addr": "147941fa5",
            "instruction": "pop r14"
          },
          {
            "addr": "147941fa7",
            "instruction": "pop r15"
          },
          {
            "addr": "147941fa9",
            "instruction": "pop rbp"
          },
          {
            "addr": "147941faa",
            "instruction": "retn"
          },
          {
            "addr": "147941fb0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147941FB0"
          },
          {
            "addr": "147941fb5",
            "instruction": "push rbp"
          },
          {
            "addr": "147941fb6",
            "instruction": "push r15"
          },
          {
            "addr": "147941fb8",
            "instruction": "push r14"
          },
          {
            "addr": "147941fba",
            "instruction": "push r13"
          },
          {
            "addr": "147941fbc",
            "instruction": "push r12"
          },
          {
            "addr": "147941fbe",
            "instruction": "push rsi"
          },
          {
            "addr": "147941fbf",
            "instruction": "push rdi"
          },
          {
            "addr": "147941fc0",
            "instruction": "push rbx"
          },
          {
            "addr": "147941fc1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147941fc5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147941fcc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147941fd1",
            "instruction": "mov rcx, [rbp+770h+var_200]"
          },
          {
            "addr": "147941fd8",
            "instruction": "call sub_147942AE0",
            "refs": [
              {
                "addr": "0x147942ae0",
                "name": "sub_147942AE0"
              }
            ]
          },
          {
            "addr": "147941fdd",
            "instruction": "mov rcx, [rbp+770h+var_208]"
          },
          {
            "addr": "147941fe4",
            "instruction": "call sub_1409FF850",
            "refs": [
              {
                "addr": "0x1409ff850",
                "name": "sub_1409FF850"
              }
            ]
          },
          {
            "addr": "147941fe9",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147941ff0",
            "instruction": "mov rcx, [rax+6A8h]"
          },
          {
            "addr": "147941ff7",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147941ffa",
            "instruction": "jz short loc_14794200D",
            "refs": [
              {
                "addr": "0x14794200d",
                "name": "loc_14794200D"
              }
            ]
          },
          {
            "addr": "147941ffc",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147941fff",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147942002",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147942007",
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
            "addr": "14794200d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_14794200D"
          },
          {
            "addr": "147942012",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147942016",
            "instruction": "pop rbx"
          },
          {
            "addr": "147942017",
            "instruction": "pop rdi"
          },
          {
            "addr": "147942018",
            "instruction": "pop rsi"
          },
          {
            "addr": "147942019",
            "instruction": "pop r12"
          },
          {
            "addr": "14794201b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794201d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794201f",
            "instruction": "pop r15"
          },
          {
            "addr": "147942021",
            "instruction": "pop rbp"
          },
          {
            "addr": "147942022",
            "instruction": "retn"
          },
          {
            "addr": "147942030",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147942030"
          },
          {
            "addr": "147942035",
            "instruction": "push rbp"
          },
          {
            "addr": "147942036",
            "instruction": "push r15"
          },
          {
            "addr": "147942038",
            "instruction": "push r14"
          },
          {
            "addr": "14794203a",
            "instruction": "push r13"
          },
          {
            "addr": "14794203c",
            "instruction": "push r12"
          },
          {
            "addr": "14794203e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794203f",
            "instruction": "push rdi"
          },
          {
            "addr": "147942040",
            "instruction": "push rbx"
          },
          {
            "addr": "147942041",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147942045",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794204c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147942051",
            "instruction": "mov rcx, [rbp+770h+var_218]"
          },
          {
            "addr": "147942058",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14794205d",
            "instruction": "mov rcx, [rbp+770h+var_220]"
          },
          {
            "addr": "147942064",
            "instruction": "call sub_147942B90",
            "refs": [
              {
                "addr": "0x147942b90",
                "name": "sub_147942B90"
              }
            ]
          },
          {
            "addr": "147942069",
            "instruction": "mov rcx, [rbp+770h+var_228]"
          },
          {
            "addr": "147942070",
            "instruction": "call sub_1411950A0",
            "refs": [
              {
                "addr": "0x1411950a0",
                "name": "sub_1411950A0"
              }
            ]
          },
          {
            "addr": "147942075",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "14794207c",
            "instruction": "mov rcx, [rax+678h]"
          },
          {
            "addr": "147942083",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147942086",
            "instruction": "jz short loc_147942099",
            "refs": [
              {
                "addr": "0x147942099",
                "name": "loc_147942099"
              }
            ]
          },
          {
            "addr": "147942088",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14794208b",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14794208e",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147942093",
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
            "addr": "147942099",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_147942099"
          },
          {
            "addr": "1479420a0",
            "instruction": "mov rcx, [rax+670h]"
          },
          {
            "addr": "1479420a7",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479420aa",
            "instruction": "jz short loc_1479420BD",
            "refs": [
              {
                "addr": "0x1479420bd",
                "name": "loc_1479420BD"
              }
            ]
          },
          {
            "addr": "1479420ac",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479420af",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479420b2",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479420b7",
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
            "addr": "1479420bd",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_1479420BD"
          },
          {
            "addr": "1479420c4",
            "instruction": "mov rcx, [rax+668h]"
          },
          {
            "addr": "1479420cb",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479420ce",
            "instruction": "jz short loc_1479420E1",
            "refs": [
              {
                "addr": "0x1479420e1",
                "name": "loc_1479420E1"
              }
            ]
          },
          {
            "addr": "1479420d0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479420d3",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479420d6",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479420db",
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
            "addr": "1479420e1",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_1479420E1"
          },
          {
            "addr": "1479420e8",
            "instruction": "mov rcx, [rax+660h]"
          },
          {
            "addr": "1479420ef",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479420f2",
            "instruction": "jz short loc_147942105",
            "refs": [
              {
                "addr": "0x147942105",
                "name": "loc_147942105"
              }
            ]
          },
          {
            "addr": "1479420f4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479420f7",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479420fa",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479420ff",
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
            "addr": "147942105",
            "instruction": "mov rcx, [rbp+770h+var_230]",
            "label": "loc_147942105"
          },
          {
            "addr": "14794210c",
            "instruction": "call sub_141A721F0",
            "refs": [
              {
                "addr": "0x141a721f0",
                "name": "sub_141A721F0"
              }
            ]
          },
          {
            "addr": "147942111",
            "instruction": "mov rcx, [rbp+770h+var_238]"
          },
          {
            "addr": "147942118",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14794211d",
            "instruction": "mov rcx, [rbp+770h+var_240]"
          },
          {
            "addr": "147942124",
            "instruction": "call sub_147942C10",
            "refs": [
              {
                "addr": "0x147942c10",
                "name": "sub_147942C10"
              }
            ]
          },
          {
            "addr": "147942129",
            "instruction": "mov rcx, [rbp+770h+var_248]"
          },
          {
            "addr": "147942130",
            "instruction": "call sub_145CDBE30",
            "refs": [
              {
                "addr": "0x145cdbe30",
                "name": "sub_145CDBE30"
              }
            ]
          },
          {
            "addr": "147942135",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "14794213c",
            "instruction": "mov rcx, [rax+630h]"
          },
          {
            "addr": "147942143",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147942146",
            "instruction": "jz short loc_147942159",
            "refs": [
              {
                "addr": "0x147942159",
                "name": "loc_147942159"
              }
            ]
          },
          {
            "addr": "147942148",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14794214b",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14794214e",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147942153",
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
            "addr": "147942159",
            "instruction": "mov rcx, [rbp+770h+var_250]",
            "label": "loc_147942159"
          },
          {
            "addr": "147942160",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "147942165",
            "instruction": "mov rcx, [rbp+770h+var_258]"
          },
          {
            "addr": "14794216c",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "147942171",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147942178",
            "instruction": "mov rcx, [rax+608h]"
          },
          {
            "addr": "14794217f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147942182",
            "instruction": "jz short loc_147942195",
            "refs": [
              {
                "addr": "0x147942195",
                "name": "loc_147942195"
              }
            ]
          },
          {
            "addr": "147942184",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147942187",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14794218a",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14794218f",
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
            "addr": "147942195",
            "instruction": "mov rcx, [rbp+770h+var_260]",
            "label": "loc_147942195"
          },
          {
            "addr": "14794219c",
            "instruction": "call sub_141194CB0",
            "refs": [
              {
                "addr": "0x141194cb0",
                "name": "sub_141194CB0"
              }
            ]
          },
          {
            "addr": "1479421a1",
            "instruction": "mov rcx, [rbp+770h+var_268]"
          },
          {
            "addr": "1479421a8",
            "instruction": "call sub_147942D10",
            "refs": [
              {
                "addr": "0x147942d10",
                "name": "sub_147942D10"
              }
            ]
          },
          {
            "addr": "1479421ad",
            "instruction": "mov rcx, [rbp+770h+var_270]"
          },
          {
            "addr": "1479421b4",
            "instruction": "call sub_140918CE0",
            "refs": [
              {
                "addr": "0x140918ce0",
                "name": "sub_140918CE0"
              }
            ]
          },
          {
            "addr": "1479421b9",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479421be",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479421c2",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479421c3",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479421c4",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479421c5",
            "instruction": "pop r12"
          },
          {
            "addr": "1479421c7",
            "instruction": "pop r13"
          },
          {
            "addr": "1479421c9",
            "instruction": "pop r14"
          },
          {
            "addr": "1479421cb",
            "instruction": "pop r15"
          },
          {
            "addr": "1479421cd",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479421ce",
            "instruction": "retn"
          },
          {
            "addr": "1479421d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479421D0"
          },
          {
            "addr": "1479421d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479421d6",
            "instruction": "push r15"
          },
          {
            "addr": "1479421d8",
            "instruction": "push r14"
          },
          {
            "addr": "1479421da",
            "instruction": "push r13"
          },
          {
            "addr": "1479421dc",
            "instruction": "push r12"
          },
          {
            "addr": "1479421de",
            "instruction": "push rsi"
          },
          {
            "addr": "1479421df",
            "instruction": "push rdi"
          },
          {
            "addr": "1479421e0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479421e1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479421e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479421ec",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479421f1",
            "instruction": "mov rcx, [rbp+770h+var_278]"
          },
          {
            "addr": "1479421f8",
            "instruction": "call sub_14025E3F0",
            "refs": [
              {
                "addr": "0x14025e3f0",
                "name": "sub_14025E3F0"
              }
            ]
          },
          {
            "addr": "1479421fd",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147942202",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147942206",
            "instruction": "pop rbx"
          },
          {
            "addr": "147942207",
            "instruction": "pop rdi"
          },
          {
            "addr": "147942208",
            "instruction": "pop rsi"
          },
          {
            "addr": "147942209",
            "instruction": "pop r12"
          },
          {
            "addr": "14794220b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794220d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794220f",
            "instruction": "pop r15"
          },
          {
            "addr": "147942211",
            "instruction": "pop rbp"
          },
          {
            "addr": "147942212",
            "instruction": "retn"
          },
          {
            "addr": "147942220",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147942220"
          },
          {
            "addr": "147942225",
            "instruction": "push rbp"
          },
          {
            "addr": "147942226",
            "instruction": "push r15"
          },
          {
            "addr": "147942228",
            "instruction": "push r14"
          },
          {
            "addr": "14794222a",
            "instruction": "push r13"
          },
          {
            "addr": "14794222c",
            "instruction": "push r12"
          },
          {
            "addr": "14794222e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794222f",
            "instruction": "push rdi"
          },
          {
            "addr": "147942230",
            "instruction": "push rbx"
          },
          {
            "addr": "147942231",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147942235",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794223c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147942241",
            "instruction": "mov rcx, [rbp+770h+var_C0]"
          },
          {
            "addr": "147942248",
            "instruction": "call sub_144B4A0A0",
            "refs": [
              {
                "addr": "0x144b4a0a0",
                "name": "sub_144B4A0A0"
              }
            ]
          },
          {
            "addr": "14794224d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147942252",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147942256",
            "instruction": "pop rbx"
          },
          {
            "addr": "147942257",
            "instruction": "pop rdi"
          },
          {
            "addr": "147942258",
            "instruction": "pop rsi"
          },
          {
            "addr": "147942259",
            "instruction": "pop r12"
          },
          {
            "addr": "14794225b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794225d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794225f",
            "instruction": "pop r15"
          },
          {
            "addr": "147942261",
            "instruction": "pop rbp"
          },
          {
            "addr": "147942262",
            "instruction": "retn"
          },
          {
            "addr": "147942270",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147942270"
          },
          {
            "addr": "147942275",
            "instruction": "push rbp"
          },
          {
            "addr": "147942276",
            "instruction": "push r15"
          },
          {
            "addr": "147942278",
            "instruction": "push r14"
          },
          {
            "addr": "14794227a",
            "instruction": "push r13"
          },
          {
            "addr": "14794227c",
            "instruction": "push r12"
          },
          {
            "addr": "14794227e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794227f",
            "instruction": "push rdi"
          },
          {
            "addr": "147942280",
            "instruction": "push rbx"
          },
          {
            "addr": "147942281",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147942285",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794228c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147942291",
            "instruction": "mov rcx, [rbp+770h+var_C8]"
          },
          {
            "addr": "147942298",
            "instruction": "call sub_14095B3F0",
            "refs": [
              {
                "addr": "0x14095b3f0",
                "name": "sub_14095B3F0"
              }
            ]
          },
          {
            "addr": "14794229d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479422a2",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479422a6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479422a7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479422a8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479422a9",
            "instruction": "pop r12"
          },
          {
            "addr": "1479422ab",
            "instruction": "pop r13"
          },
          {
            "addr": "1479422ad",
            "instruction": "pop r14"
          },
          {
            "addr": "1479422af",
            "instruction": "pop r15"
          },
          {
            "addr": "1479422b1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479422b2",
            "instruction": "retn"
          },
          {
            "addr": "1479422c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479422C0"
          },
          {
            "addr": "1479422c5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479422c6",
            "instruction": "push r15"
          },
          {
            "addr": "1479422c8",
            "instruction": "push r14"
          },
          {
            "addr": "1479422ca",
            "instruction": "push r13"
          },
          {
            "addr": "1479422cc",
            "instruction": "push r12"
          },
          {
            "addr": "1479422ce",
            "instruction": "push rsi"
          },
          {
            "addr": "1479422cf",
            "instruction": "push rdi"
          },
          {
            "addr": "1479422d0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479422d1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479422d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479422dc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479422e1",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "1479422e8",
            "instruction": "mov rcx, [rax+330h]"
          },
          {
            "addr": "1479422ef",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479422f2",
            "instruction": "jz short loc_14794231D",
            "refs": [
              {
                "addr": "0x14794231d",
                "name": "loc_14794231D"
              }
            ]
          },
          {
            "addr": "1479422f4",
            "instruction": "cmp rcx, [rbp+770h+var_210]"
          },
          {
            "addr": "1479422fb",
            "instruction": "setnz dl"
          },
          {
            "addr": "1479422fe",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147942301",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "147942305",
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
            "addr": "14794230b",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147942312",
            "instruction": "mov qword ptr [rax+330h], 0"
          },
          {
            "addr": "14794231d",
            "instruction": "mov rcx, [rbp+770h+var_280]",
            "label": "loc_14794231D"
          },
          {
            "addr": "147942324",
            "instruction": "call sub_1408AA4F0",
            "refs": [
              {
                "addr": "0x1408aa4f0",
                "name": "sub_1408AA4F0"
              }
            ]
          },
          {
            "addr": "147942329",
            "instruction": "mov rax, [rbp+770h+var_288]"
          },
          {
            "addr": "147942330",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "147942333",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147942336",
            "instruction": "jz short loc_147942342",
            "refs": [
              {
                "addr": "0x147942342",
                "name": "loc_147942342"
              }
            ]
          },
          {
            "addr": "147942338",
            "instruction": "mov edx, 4"
          },
          {
            "addr": "14794233d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147942342",
            "instruction": "mov rcx, [rbp+770h+var_290]",
            "label": "loc_147942342"
          },
          {
            "addr": "147942349",
            "instruction": "call sub_140D13250",
            "refs": [
              {
                "addr": "0x140d13250",
                "name": "sub_140D13250"
              }
            ]
          },
          {
            "addr": "14794234e",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147942355",
            "instruction": "mov rcx, [rax+280h]"
          },
          {
            "addr": "14794235c",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14794235f",
            "instruction": "jz short loc_147942374",
            "refs": [
              {
                "addr": "0x147942374",
                "name": "loc_147942374"
              }
            ]
          },
          {
            "addr": "147942361",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "147942365",
            "instruction": "jnz short loc_147942374",
            "refs": [
              {
                "addr": "0x147942374",
                "name": "loc_147942374"
              }
            ]
          },
          {
            "addr": "147942367",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14794236a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14794236e",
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
            "addr": "147942374",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_147942374"
          },
          {
            "addr": "14794237b",
            "instruction": "mov rcx, [rax+268h]"
          },
          {
            "addr": "147942382",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147942385",
            "instruction": "jz short loc_14794239A",
            "refs": [
              {
                "addr": "0x14794239a",
                "name": "loc_14794239A"
              }
            ]
          },
          {
            "addr": "147942387",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "14794238b",
            "instruction": "jnz short loc_14794239A",
            "refs": [
              {
                "addr": "0x14794239a",
                "name": "loc_14794239A"
              }
            ]
          },
          {
            "addr": "14794238d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147942390",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147942394",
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
            "addr": "14794239a",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_14794239A"
          },
          {
            "addr": "1479423a1",
            "instruction": "mov rcx, [rax+250h]"
          },
          {
            "addr": "1479423a8",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479423ab",
            "instruction": "jz short loc_1479423C0",
            "refs": [
              {
                "addr": "0x1479423c0",
                "name": "loc_1479423C0"
              }
            ]
          },
          {
            "addr": "1479423ad",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1479423b1",
            "instruction": "jnz short loc_1479423C0",
            "refs": [
              {
                "addr": "0x1479423c0",
                "name": "loc_1479423C0"
              }
            ]
          },
          {
            "addr": "1479423b3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479423b6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479423ba",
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
            "addr": "1479423c0",
            "instruction": "mov rcx, [rbp+770h+var_298]",
            "label": "loc_1479423C0"
          },
          {
            "addr": "1479423c7",
            "instruction": "call sub_141194B30",
            "refs": [
              {
                "addr": "0x141194b30",
                "name": "sub_141194B30"
              }
            ]
          },
          {
            "addr": "1479423cc",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "1479423d3",
            "instruction": "mov rcx, [rax+238h]"
          },
          {
            "addr": "1479423da",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479423dd",
            "instruction": "jz short loc_1479423F0",
            "refs": [
              {
                "addr": "0x1479423f0",
                "name": "loc_1479423F0"
              }
            ]
          },
          {
            "addr": "1479423df",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479423e2",
            "instruction": "mov rax, [rax]"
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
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
      "addr": "0x14793EDC0",
      "asm": {
        "name": "sub_14793EDC0",
        "start_ea": "0x14793edc0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479423e5",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479423ea",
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
            "addr": "1479423f0",
            "instruction": "mov rcx, [rbp+770h+var_2A0]",
            "label": "loc_1479423F0"
          },
          {
            "addr": "1479423f7",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1479423fc",
            "instruction": "mov rax, [rbp+770h+var_2A8]"
          },
          {
            "addr": "147942403",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "147942406",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147942409",
            "instruction": "jz short loc_14794241C",
            "refs": [
              {
                "addr": "0x14794241c",
                "name": "loc_14794241C"
              }
            ]
          },
          {
            "addr": "14794240b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14794240e",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147942411",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "147942416",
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
            "addr": "14794241c",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_14794241C"
          },
          {
            "addr": "147942423",
            "instruction": "mov rcx, [rax+218h]"
          },
          {
            "addr": "14794242a",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14794242d",
            "instruction": "jz short loc_147942440",
            "refs": [
              {
                "addr": "0x147942440",
                "name": "loc_147942440"
              }
            ]
          },
          {
            "addr": "14794242f",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147942432",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147942435",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14794243a",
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
            "addr": "147942440",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147942440"
          },
          {
            "addr": "147942445",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147942449",
            "instruction": "pop rbx"
          },
          {
            "addr": "14794244a",
            "instruction": "pop rdi"
          },
          {
            "addr": "14794244b",
            "instruction": "pop rsi"
          },
          {
            "addr": "14794244c",
            "instruction": "pop r12"
          },
          {
            "addr": "14794244e",
            "instruction": "pop r13"
          },
          {
            "addr": "147942450",
            "instruction": "pop r14"
          },
          {
            "addr": "147942452",
            "instruction": "pop r15"
          },
          {
            "addr": "147942454",
            "instruction": "pop rbp"
          },
          {
            "addr": "147942455",
            "instruction": "retn"
          },
          {
            "addr": "147942460",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147942460"
          },
          {
            "addr": "147942465",
            "instruction": "push rbp"
          },
          {
            "addr": "147942466",
            "instruction": "push r15"
          },
          {
            "addr": "147942468",
            "instruction": "push r14"
          },
          {
            "addr": "14794246a",
            "instruction": "push r13"
          },
          {
            "addr": "14794246c",
            "instruction": "push r12"
          },
          {
            "addr": "14794246e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794246f",
            "instruction": "push rdi"
          },
          {
            "addr": "147942470",
            "instruction": "push rbx"
          },
          {
            "addr": "147942471",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147942475",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794247c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147942481",
            "instruction": "mov rcx, [rbp+770h+var_2B0]"
          },
          {
            "addr": "147942488",
            "instruction": "call sub_147942D40",
            "refs": [
              {
                "addr": "0x147942d40",
                "name": "sub_147942D40"
              }
            ]
          },
          {
            "addr": "14794248d",
            "instruction": "mov rax, [rbp+770h+var_60]"
          },
          {
            "addr": "147942494",
            "instruction": "mov rcx, [rax+208h]"
          },
          {
            "addr": "14794249b",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14794249e",
            "instruction": "jz short loc_1479424B1",
            "refs": [
              {
                "addr": "0x1479424b1",
                "name": "loc_1479424B1"
              }
            ]
          },
          {
            "addr": "1479424a0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479424a3",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479424a6",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479424ab",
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
            "addr": "1479424b1",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_1479424B1"
          },
          {
            "addr": "1479424b8",
            "instruction": "mov rcx, [rax+200h]"
          },
          {
            "addr": "1479424bf",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479424c2",
            "instruction": "jz short loc_1479424D5",
            "refs": [
              {
                "addr": "0x1479424d5",
                "name": "loc_1479424D5"
              }
            ]
          },
          {
            "addr": "1479424c4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479424c7",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479424ca",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479424cf",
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
            "addr": "1479424d5",
            "instruction": "mov rcx, [rbp+770h+var_2B8]",
            "label": "loc_1479424D5"
          },
          {
            "addr": "1479424dc",
            "instruction": "call sub_147942D70",
            "refs": [
              {
                "addr": "0x147942d70",
                "name": "sub_147942D70"
              }
            ]
          },
          {
            "addr": "1479424e1",
            "instruction": "mov rax, [rbp+770h+var_2C0]"
          },
          {
            "addr": "1479424e8",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "1479424eb",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479424ee",
            "instruction": "jz short loc_147942501",
            "refs": [
              {
                "addr": "0x147942501",
                "name": "loc_147942501"
              }
            ]
          },
          {
            "addr": "1479424f0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479424f3",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479424f6",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479424fb",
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
            "addr": "147942501",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_147942501"
          },
          {
            "addr": "147942508",
            "instruction": "mov rcx, [rax+1E0h]"
          },
          {
            "addr": "14794250f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "147942512",
            "instruction": "jz short loc_147942525",
            "refs": [
              {
                "addr": "0x147942525",
                "name": "loc_147942525"
              }
            ]
          },
          {
            "addr": "147942514",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147942517",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14794251a",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14794251f",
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
            "addr": "147942525",
            "instruction": "mov rcx, [rbp+770h+var_2C8]",
            "label": "loc_147942525"
          },
          {
            "addr": "14794252c",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "147942531",
            "instruction": "mov rcx, [rbp+770h+var_2E0]"
          },
          {
            "addr": "147942538",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "14794253d",
            "instruction": "mov rcx, [rbp+770h+var_2D0]"
          },
          {
            "addr": "147942544",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "147942549",
            "instruction": "mov rax, [rbp+770h+var_D0]"
          },
          {
            "addr": "147942550",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147942553",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147942556",
            "instruction": "jz short loc_147942569",
            "refs": [
              {
                "addr": "0x147942569",
                "name": "loc_147942569"
              }
            ]
          },
          {
            "addr": "147942558",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14794255c",
            "instruction": "mov rcx, [rbp+770h+var_D0]"
          },
          {
            "addr": "147942563",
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
            "addr": "147942569",
            "instruction": "mov rax, [rbp+770h+var_D8]",
            "label": "loc_147942569"
          },
          {
            "addr": "147942570",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147942573",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147942576",
            "instruction": "jz short loc_147942589",
            "refs": [
              {
                "addr": "0x147942589",
                "name": "loc_147942589"
              }
            ]
          },
          {
            "addr": "147942578",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14794257c",
            "instruction": "mov rcx, [rbp+770h+var_D8]"
          },
          {
            "addr": "147942583",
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
            "addr": "147942589",
            "instruction": "mov rax, [rbp+770h+var_E0]",
            "label": "loc_147942589"
          },
          {
            "addr": "147942590",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147942593",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147942596",
            "instruction": "jz short loc_1479425A9",
            "refs": [
              {
                "addr": "0x1479425a9",
                "name": "loc_1479425A9"
              }
            ]
          },
          {
            "addr": "147942598",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14794259c",
            "instruction": "mov rcx, [rbp+770h+var_E0]"
          },
          {
            "addr": "1479425a3",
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
            "addr": "1479425a9",
            "instruction": "mov rax, [rbp+770h+var_60]",
            "label": "loc_1479425A9"
          },
          {
            "addr": "1479425b0",
            "instruction": "mov rcx, [rax+0B0h]"
          },
          {
            "addr": "1479425b7",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479425ba",
            "instruction": "jz short loc_1479425CF",
            "refs": [
              {
                "addr": "0x1479425cf",
                "name": "loc_1479425CF"
              }
            ]
          },
          {
            "addr": "1479425bc",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1479425c0",
            "instruction": "jnz short loc_1479425CF",
            "refs": [
              {
                "addr": "0x1479425cf",
                "name": "loc_1479425CF"
              }
            ]
          },
          {
            "addr": "1479425c2",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479425c5",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479425c9",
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
            "addr": "1479425cf",
            "instruction": "mov rcx, [rbp+770h+var_2D8]",
            "label": "loc_1479425CF"
          },
          {
            "addr": "1479425d6",
            "instruction": "call sub_14111DB10",
            "refs": [
              {
                "addr": "0x14111db10",
                "name": "sub_14111DB10"
              }
            ]
          },
          {
            "addr": "1479425db",
            "instruction": "mov rcx, [rbp+770h+var_60]"
          },
          {
            "addr": "1479425e2",
            "instruction": "call sub_140D55880",
            "refs": [
              {
                "addr": "0x140d55880",
                "name": "sub_140D55880"
              }
            ]
          },
          {
            "addr": "1479425e7",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479425ec",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479425f0",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479425f1",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479425f2",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479425f3",
            "instruction": "pop r12"
          },
          {
            "addr": "1479425f5",
            "instruction": "pop r13"
          },
          {
            "addr": "1479425f7",
            "instruction": "pop r14"
          },
          {
            "addr": "1479425f9",
            "instruction": "pop r15"
          },
          {
            "addr": "1479425fb",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479425fc",
            "instruction": "retn"
          },
          {
            "addr": "147942600",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147942600"
          },
          {
            "addr": "147942605",
            "instruction": "push rbp"
          },
          {
            "addr": "147942606",
            "instruction": "push r15"
          },
          {
            "addr": "147942608",
            "instruction": "push r14"
          },
          {
            "addr": "14794260a",
            "instruction": "push r13"
          },
          {
            "addr": "14794260c",
            "instruction": "push r12"
          },
          {
            "addr": "14794260e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794260f",
            "instruction": "push rdi"
          },
          {
            "addr": "147942610",
            "instruction": "push rbx"
          },
          {
            "addr": "147942611",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147942615",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794261c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147942621",
            "instruction": "lea rcx, dword_1539DB640",
            "refs": [
              {
                "addr": "0x1539db640",
                "name": "dword_1539DB640"
              }
            ]
          },
          {
            "addr": "147942628",
            "instruction": "call sub_1500BE440",
            "refs": [
              {
                "addr": "0x1500be440",
                "name": "sub_1500BE440"
              }
            ]
          },
          {
            "addr": "14794262d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147942632",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147942636",
            "instruction": "pop rbx"
          },
          {
            "addr": "147942637",
            "instruction": "pop rdi"
          },
          {
            "addr": "147942638",
            "instruction": "pop rsi"
          },
          {
            "addr": "147942639",
            "instruction": "pop r12"
          },
          {
            "addr": "14794263b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794263d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794263f",
            "instruction": "pop r15"
          },
          {
            "addr": "147942641",
            "instruction": "pop rbp"
          },
          {
            "addr": "147942642",
            "instruction": "retn"
          },
          {
            "addr": "147942650",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147942650"
          },
          {
            "addr": "147942655",
            "instruction": "push rbp"
          },
          {
            "addr": "147942656",
            "instruction": "push r15"
          },
          {
            "addr": "147942658",
            "instruction": "push r14"
          },
          {
            "addr": "14794265a",
            "instruction": "push r13"
          },
          {
            "addr": "14794265c",
            "instruction": "push r12"
          },
          {
            "addr": "14794265e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794265f",
            "instruction": "push rdi"
          },
          {
            "addr": "147942660",
            "instruction": "push rbx"
          },
          {
            "addr": "147942661",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147942665",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794266c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147942671",
            "instruction": "mov edx, 120h"
          },
          {
            "addr": "147942676",
            "instruction": "mov rcx, [rbp+770h+var_70]"
          },
          {
            "addr": "14794267d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147942682",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147942687",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14794268b",
            "instruction": "pop rbx"
          },
          {
            "addr": "14794268c",
            "instruction": "pop rdi"
          },
          {
            "addr": "14794268d",
            "instruction": "pop rsi"
          },
          {
            "addr": "14794268e",
            "instruction": "pop r12"
          },
          {
            "addr": "147942690",
            "instruction": "pop r13"
          },
          {
            "addr": "147942692",
            "instruction": "pop r14"
          },
          {
            "addr": "147942694",
            "instruction": "pop r15"
          },
          {
            "addr": "147942696",
            "instruction": "pop rbp"
          },
          {
            "addr": "147942697",
            "instruction": "retn"
          },
          {
            "addr": "1479426a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479426A0"
          },
          {
            "addr": "1479426a5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479426a6",
            "instruction": "push r15"
          },
          {
            "addr": "1479426a8",
            "instruction": "push r14"
          },
          {
            "addr": "1479426aa",
            "instruction": "push r13"
          },
          {
            "addr": "1479426ac",
            "instruction": "push r12"
          },
          {
            "addr": "1479426ae",
            "instruction": "push rsi"
          },
          {
            "addr": "1479426af",
            "instruction": "push rdi"
          },
          {
            "addr": "1479426b0",
            "instruction": "push rbx"
          },
          {
            "addr": "1479426b1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1479426b5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479426bc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1479426c1",
            "instruction": "mov edx, 5C8h"
          },
          {
            "addr": "1479426c6",
            "instruction": "mov rcx, [rbp+770h+var_70]"
          },
          {
            "addr": "1479426cd",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479426d2",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1479426d7",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1479426db",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479426dc",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479426dd",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479426de",
            "instruction": "pop r12"
          },
          {
            "addr": "1479426e0",
            "instruction": "pop r13"
          },
          {
            "addr": "1479426e2",
            "instruction": "pop r14"
          },
          {
            "addr": "1479426e4",
            "instruction": "pop r15"
          },
          {
            "addr": "1479426e6",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479426e7",
            "instruction": "retn"
          },
          {
            "addr": "1479426f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479426F0"
          },
          {
            "addr": "1479426f5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479426f6",
            "instruction": "push r15"
          },
          {
            "addr": "1479426f8",
            "instruction": "push r14"
          },
          {
            "addr": "1479426fa",
            "instruction": "push r13"
          },
          {
            "addr": "1479426fc",
            "instruction": "push r12"
          },
          {
            "addr": "1479426fe",
            "instruction": "push rsi"
          },
          {
            "addr": "1479426ff",
            "instruction": "push rdi"
          },
          {
            "addr": "147942700",
            "instruction": "push rbx"
          },
          {
            "addr": "147942701",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147942705",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794270c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147942711",
            "instruction": "lea rcx, dword_1539A6CE0",
            "refs": [
              {
                "addr": "0x1539a6ce0",
                "name": "dword_1539A6CE0"
              }
            ]
          },
          {
            "addr": "147942718",
            "instruction": "call sub_1500BE440",
            "refs": [
              {
                "addr": "0x1500be440",
                "name": "sub_1500BE440"
              }
            ]
          },
          {
            "addr": "14794271d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147942722",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147942726",
            "instruction": "pop rbx"
          },
          {
            "addr": "147942727",
            "instruction": "pop rdi"
          },
          {
            "addr": "147942728",
            "instruction": "pop rsi"
          },
          {
            "addr": "147942729",
            "instruction": "pop r12"
          },
          {
            "addr": "14794272b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794272d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794272f",
            "instruction": "pop r15"
          },
          {
            "addr": "147942731",
            "instruction": "pop rbp"
          },
          {
            "addr": "147942732",
            "instruction": "retn"
          },
          {
            "addr": "147942740",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147942740"
          },
          {
            "addr": "147942745",
            "instruction": "push rbp"
          },
          {
            "addr": "147942746",
            "instruction": "push r15"
          },
          {
            "addr": "147942748",
            "instruction": "push r14"
          },
          {
            "addr": "14794274a",
            "instruction": "push r13"
          },
          {
            "addr": "14794274c",
            "instruction": "push r12"
          },
          {
            "addr": "14794274e",
            "instruction": "push rsi"
          },
          {
            "addr": "14794274f",
            "instruction": "push rdi"
          },
          {
            "addr": "147942750",
            "instruction": "push rbx"
          },
          {
            "addr": "147942751",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147942755",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14794275c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147942761",
            "instruction": "lea rcx, [rbp+770h+var_B0]"
          },
          {
            "addr": "147942768",
            "instruction": "call sub_1408ADF50",
            "refs": [
              {
                "addr": "0x1408adf50",
                "name": "sub_1408ADF50"
              }
            ]
          },
          {
            "addr": "14794276d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147942772",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147942776",
            "instruction": "pop rbx"
          },
          {
            "addr": "147942777",
            "instruction": "pop rdi"
          },
          {
            "addr": "147942778",
            "instruction": "pop rsi"
          },
          {
            "addr": "147942779",
            "instruction": "pop r12"
          },
          {
            "addr": "14794277b",
            "instruction": "pop r13"
          },
          {
            "addr": "14794277d",
            "instruction": "pop r14"
          },
          {
            "addr": "14794277f",
            "instruction": "pop r15"
          },
          {
            "addr": "147942781",
            "instruction": "pop rbp"
          },
          {
            "addr": "147942782",
            "instruction": "retn"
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
            "name": "var_7C8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x98",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_7A0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_790",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x4a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x4a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_368",
            "offset": "0x4e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_360",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x518",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_328",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x538",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x548",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x578",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x580",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x588",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2A0",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_298",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_288",
            "offset": "0x5c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_280",
            "offset": "0x5c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_278",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_268",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x5f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x5f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_248",
            "offset": "0x600",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_240",
            "offset": "0x608",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x610",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_230",
            "offset": "0x618",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x620",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x648",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x650",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x658",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x660",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x670",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x678",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x680",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x688",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x698",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x6a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x6a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x6b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x6c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x6d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0x6e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x6e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x6f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0x6f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0x710",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x748",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x750",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x758",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x780",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x788",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x790",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x798",
            "size": "0x8",
            "type": "PSRWLOCK"
          },
          {
            "name": "var_A8",
            "offset": "0x7a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A0",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x7c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x7d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x7e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x7f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x850",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 257,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
