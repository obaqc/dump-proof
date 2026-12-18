# Provider constructor assembly prefix

Windows Client 26.70.i64; session ab1c78d6; AMD64. Intentionally bounded first 160 instructions; not a complete function capture.

```json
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
  "instruction_count": 160,
  "total_instructions": null,
  "cursor": {
    "next": 160
  }
}
```
