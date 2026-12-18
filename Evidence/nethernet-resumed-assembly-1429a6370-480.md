# LAN dispatcher assembly 0x1429A6370 offset 480

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429a6370",
  "asm": {
    "name": "sub_1429A6370",
    "start_ea": "0x1429a6370",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429a6cf2",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "1429a6cf7",
        "instruction": "mov rcx, rdi",
        "label": "loc_1429A6CF7"
      },
      {
        "addr": "1429a6cfa",
        "instruction": "call sub_14299F2D0",
        "refs": [
          {
            "addr": "0x14299f2d0",
            "name": "sub_14299F2D0"
          }
        ]
      },
      {
        "addr": "1429a6cff",
        "instruction": "lea rcx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a6d06",
        "instruction": "call sub_14299F3A0",
        "refs": [
          {
            "addr": "0x14299f3a0",
            "name": "sub_14299F3A0"
          }
        ]
      },
      {
        "addr": "1429a6d0b",
        "instruction": "movaps xmm6, [rbp+2C0h+var_50]",
        "label": "loc_1429A6D0B"
      },
      {
        "addr": "1429a6d12",
        "instruction": "add rsp, 308h"
      },
      {
        "addr": "1429a6d19",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a6d1a",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a6d1b",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a6d1c",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a6d1e",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a6d20",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a6d22",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a6d24",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a6d25",
        "instruction": "retn"
      },
      {
        "addr": "1429a6d26",
        "instruction": "cmp r8w, 4",
        "label": "loc_1429A6D26"
      },
      {
        "addr": "1429a6d2b",
        "instruction": "jnz short loc_1429A6D83",
        "refs": [
          {
            "addr": "0x1429a6d83",
            "name": "loc_1429A6D83"
          }
        ]
      },
      {
        "addr": "1429a6d2d",
        "instruction": "cmp rbx, 2Ch ; ','"
      },
      {
        "addr": "1429a6d31",
        "instruction": "jnz short loc_1429A6D9A",
        "refs": [
          {
            "addr": "0x1429a6d9a",
            "name": "loc_1429A6D9A"
          }
        ]
      },
      {
        "addr": "1429a6d33",
        "instruction": "mov [rbp+2C0h+var_68], r11"
      },
      {
        "addr": "1429a6d3a",
        "instruction": "lea rbx, [rsi+318h]"
      },
      {
        "addr": "1429a6d41",
        "instruction": "lea rdx, [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a6d45",
        "instruction": "lea r8, [rbp+2C0h+var_288]"
      },
      {
        "addr": "1429a6d49",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1429a6d4c",
        "instruction": "call sub_142968880",
        "refs": [
          {
            "addr": "0x142968880",
            "name": "sub_142968880"
          }
        ]
      },
      {
        "addr": "1429a6d51",
        "instruction": "mov r15, qword ptr [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a6d55",
        "instruction": "cmp r15, [rbx]"
      },
      {
        "addr": "1429a6d58",
        "instruction": "jz loc_1429A77F3",
        "refs": [
          {
            "addr": "0x1429a77f3",
            "name": "loc_1429A77F3"
          }
        ]
      },
      {
        "addr": "1429a6d5e",
        "instruction": "lea rdx, [r15+98h]"
      },
      {
        "addr": "1429a6d65",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "1429a6d68",
        "instruction": "call sub_140070720",
        "refs": [
          {
            "addr": "0x140070720",
            "name": "sub_140070720"
          }
        ]
      },
      {
        "addr": "1429a6d6d",
        "instruction": "test al, al"
      },
      {
        "addr": "1429a6d6f",
        "instruction": "jz loc_1429A7455",
        "refs": [
          {
            "addr": "0x1429a7455",
            "name": "loc_1429A7455"
          }
        ]
      },
      {
        "addr": "1429a6d75",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "1429a6d77",
        "instruction": "mov rcx, [rbp+2C0h+var_68]"
      },
      {
        "addr": "1429a6d7e",
        "instruction": "jmp loc_1429A74E7",
        "refs": [
          {
            "addr": "0x1429a74e7",
            "name": "loc_1429A74E7"
          }
        ]
      },
      {
        "addr": "1429a6d83",
        "instruction": "cmp rbx, 4Ch ; 'L'",
        "label": "loc_1429A6D83"
      },
      {
        "addr": "1429a6d87",
        "instruction": "jnb short loc_1429A6DAB",
        "refs": [
          {
            "addr": "0x1429a6dab",
            "name": "loc_1429A6DAB"
          }
        ]
      },
      {
        "addr": "1429a6d89",
        "instruction": "mov ecx, 24h ; '$'"
      },
      {
        "addr": "1429a6d8e",
        "instruction": "lea rdx, aRejectingUnder; \"rejecting undersized wrapped message\"",
        "refs": [
          {
            "addr": "0x1508dea0d",
            "name": "aRejectingUnder",
            "string": "rejecting undersized wrapped message"
          }
        ]
      },
      {
        "addr": "1429a6d95",
        "instruction": "jmp loc_1429A69DD",
        "refs": [
          {
            "addr": "0x1429a69dd",
            "name": "loc_1429A69DD"
          }
        ]
      },
      {
        "addr": "1429a6d9a",
        "instruction": "mov ecx, 25h ; '%'",
        "label": "loc_1429A6D9A"
      },
      {
        "addr": "1429a6d9f",
        "instruction": "lea rdx, aRejectingAckWi; \"rejecting ACK with unexpected payload\"",
        "refs": [
          {
            "addr": "0x1509041bf",
            "name": "aRejectingAckWi",
            "string": "rejecting ACK with unexpected payload"
          }
        ]
      },
      {
        "addr": "1429a6da6",
        "instruction": "jmp loc_1429A69DD",
        "refs": [
          {
            "addr": "0x1429a69dd",
            "name": "loc_1429A69DD"
          }
        ]
      },
      {
        "addr": "1429a6dab",
        "instruction": "mov [rbp+2C0h+var_68], r11",
        "label": "loc_1429A6DAB"
      },
      {
        "addr": "1429a6db2",
        "instruction": "mov [rbp+2C0h+var_60], rax"
      },
      {
        "addr": "1429a6db9",
        "instruction": "mov [rbp+2C0h+var_2E8], 0"
      },
      {
        "addr": "1429a6dc1",
        "instruction": "mov [rbp+2C0h+var_2D8], 1"
      },
      {
        "addr": "1429a6dc5",
        "instruction": "mov [rbp+2C0h+var_2D0], 0"
      },
      {
        "addr": "1429a6dcd",
        "instruction": "mov [rbp+2C0h+var_2C0], 1"
      },
      {
        "addr": "1429a6dd1",
        "instruction": "lea rcx, [rbp+2C0h+var_240]"
      },
      {
        "addr": "1429a6dd8",
        "instruction": "lea rdx, [rbp+2C0h+var_2E8]"
      },
      {
        "addr": "1429a6ddc",
        "instruction": "lea r8, [rbp+2C0h+var_2D0]"
      },
      {
        "addr": "1429a6de0",
        "instruction": "call sub_142963F50",
        "refs": [
          {
            "addr": "0x142963f50",
            "name": "sub_142963F50"
          }
        ]
      },
      {
        "addr": "1429a6de5",
        "instruction": "movups xmm0, xmmword ptr [r13+2Ch]"
      },
      {
        "addr": "1429a6dea",
        "instruction": "movups xmm1, xmmword ptr [r13+3Ch]"
      },
      {
        "addr": "1429a6def",
        "instruction": "movaps [rbp+2C0h+var_240], xmm0"
      },
      {
        "addr": "1429a6df6",
        "instruction": "movaps [rbp+2C0h+var_230], xmm1"
      },
      {
        "addr": "1429a6dfd",
        "instruction": "cmp word ptr [rbp+2C0h+var_240+2], 2"
      },
      {
        "addr": "1429a6e05",
        "instruction": "jnz loc_1429A7424",
        "refs": [
          {
            "addr": "0x1429a7424",
            "name": "loc_1429A7424"
          }
        ]
      },
      {
        "addr": "1429a6e0b",
        "instruction": "cmp qword ptr [rbp+2C0h+var_240+0Ch], 1"
      },
      {
        "addr": "1429a6e13",
        "instruction": "jnz loc_1429A7424",
        "refs": [
          {
            "addr": "0x1429a7424",
            "name": "loc_1429A7424"
          }
        ]
      },
      {
        "addr": "1429a6e19",
        "instruction": "movzx eax, word ptr [rbp+2C0h+var_240]"
      },
      {
        "addr": "1429a6e20",
        "instruction": "cmp rax, 20h ; ' '"
      },
      {
        "addr": "1429a6e24",
        "instruction": "jb loc_1429A7424",
        "refs": [
          {
            "addr": "0x1429a7424",
            "name": "loc_1429A7424"
          }
        ]
      },
      {
        "addr": "1429a6e2a",
        "instruction": "lea rcx, [rbx-2Ch]"
      },
      {
        "addr": "1429a6e2e",
        "instruction": "cmp rcx, rax"
      },
      {
        "addr": "1429a6e31",
        "instruction": "jb loc_1429A7424",
        "refs": [
          {
            "addr": "0x1429a7424",
            "name": "loc_1429A7424"
          }
        ]
      },
      {
        "addr": "1429a6e37",
        "instruction": "cmp qword ptr [rbp+2C0h+var_240+4], r12"
      },
      {
        "addr": "1429a6e3e",
        "instruction": "jnz loc_1429A7424",
        "refs": [
          {
            "addr": "0x1429a7424",
            "name": "loc_1429A7424"
          }
        ]
      },
      {
        "addr": "1429a6e44",
        "instruction": "cmp qword ptr [rbp+2C0h+var_230+4], r14"
      },
      {
        "addr": "1429a6e4b",
        "instruction": "jnz loc_1429A7424",
        "refs": [
          {
            "addr": "0x1429a7424",
            "name": "loc_1429A7424"
          }
        ]
      },
      {
        "addr": "1429a6e51",
        "instruction": "mov [rbp+2C0h+var_E8], r14"
      },
      {
        "addr": "1429a6e58",
        "instruction": "lea r11, [rsi+328h]"
      },
      {
        "addr": "1429a6e5f",
        "instruction": "mov rdx, [rsi+328h]"
      },
      {
        "addr": "1429a6e66",
        "instruction": "mov rcx, [rdx]"
      },
      {
        "addr": "1429a6e69",
        "instruction": "cmp rcx, rdx"
      },
      {
        "addr": "1429a6e6c",
        "instruction": "mov r8, [rbp+2C0h+var_60]"
      },
      {
        "addr": "1429a6e73",
        "instruction": "jnz loc_1429A6F3C",
        "refs": [
          {
            "addr": "0x1429a6f3c",
            "name": "loc_1429A6F3C"
          }
        ]
      },
      {
        "addr": "1429a6e79",
        "instruction": "mov rax, [rbp+2C0h+var_68]",
        "label": "loc_1429A6E79"
      },
      {
        "addr": "1429a6e80",
        "instruction": "mov [rbp+2C0h+var_218], rax"
      },
      {
        "addr": "1429a6e87",
        "instruction": "mov rax, [rbp+2C0h+var_E8]"
      },
      {
        "addr": "1429a6e8e",
        "instruction": "mov [rbp+2C0h+var_210], rax"
      },
      {
        "addr": "1429a6e95",
        "instruction": "mov [rbp+2C0h+var_200], 1"
      },
      {
        "addr": "1429a6e9c",
        "instruction": "mov [rbp+2C0h+var_1F8], r12"
      },
      {
        "addr": "1429a6ea3",
        "instruction": "mov [rbp+2C0h+var_1E8], 1"
      },
      {
        "addr": "1429a6eaa",
        "instruction": "lea rdx, [rbp+2C0h+var_220]"
      },
      {
        "addr": "1429a6eb1",
        "instruction": "lea r8, [rbp+2C0h+var_218]"
      },
      {
        "addr": "1429a6eb8",
        "instruction": "mov rcx, r11"
      },
      {
        "addr": "1429a6ebb",
        "instruction": "mov r14, r11"
      },
      {
        "addr": "1429a6ebe",
        "instruction": "call sub_142968970",
        "refs": [
          {
            "addr": "0x142968970",
            "name": "sub_142968970"
          }
        ]
      },
      {
        "addr": "1429a6ec3",
        "instruction": "mov r9, [rbp+2C0h+var_220]"
      },
      {
        "addr": "1429a6eca",
        "instruction": "cmp r9, [r14]"
      },
      {
        "addr": "1429a6ecd",
        "instruction": "jnz loc_1429A7587",
        "refs": [
          {
            "addr": "0x1429a7587",
            "name": "loc_1429A7587"
          }
        ]
      },
      {
        "addr": "1429a6ed3",
        "instruction": "cmp qword ptr [rsi+330h], 100h"
      },
      {
        "addr": "1429a6ede",
        "instruction": "jb loc_1429A7546",
        "refs": [
          {
            "addr": "0x1429a7546",
            "name": "loc_1429A7546"
          }
        ]
      },
      {
        "addr": "1429a6ee4",
        "instruction": "mov [rbp+2C0h+var_170], 0"
      },
      {
        "addr": "1429a6eeb",
        "instruction": "mov [rbp+2C0h+var_100], 0"
      },
      {
        "addr": "1429a6ef2",
        "instruction": "lea rax, aReliableReceiv; \"reliable receive window limit reached\"",
        "refs": [
          {
            "addr": "0x1509017c9",
            "name": "aReliableReceiv",
            "string": "reliable receive window limit reached"
          }
        ]
      },
      {
        "addr": "1429a6ef9",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8], rax"
      },
      {
        "addr": "1429a6f00",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8+8], 25h ; '%'"
      },
      {
        "addr": "1429a6f0b",
        "instruction": "mov ecx, 25h ; '%'"
      },
      {
        "addr": "1429a6f10",
        "instruction": "jmp loc_1429A780D",
        "refs": [
          {
            "addr": "0x1429a780d",
            "name": "loc_1429A780D"
          }
        ]
      },
      {
        "addr": "1429a6f15",
        "instruction": "mov edx, 88h",
        "label": "loc_1429A6F15"
      },
      {
        "addr": "1429a6f1a",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429a6f1f",
        "instruction": "lea r11, [rsi+328h]"
      },
      {
        "addr": "1429a6f26",
        "instruction": "mov rdx, [r11]"
      },
      {
        "addr": "1429a6f29",
        "instruction": "mov r8, [rbp+2C0h+var_60]"
      },
      {
        "addr": "1429a6f30",
        "instruction": "mov rcx, r14",
        "label": "loc_1429A6F30"
      },
      {
        "addr": "1429a6f33",
        "instruction": "cmp r14, rdx"
      },
      {
        "addr": "1429a6f36",
        "instruction": "jz loc_1429A6E79",
        "refs": [
          {
            "addr": "0x1429a6e79",
            "name": "loc_1429A6E79"
          }
        ]
      },
      {
        "addr": "1429a6f3c",
        "instruction": "mov r10, r8",
        "label": "loc_1429A6F3C"
      },
      {
        "addr": "1429a6f3f",
        "instruction": "sub r10, [rcx+80h]"
      },
      {
        "addr": "1429a6f46",
        "instruction": "mov rax, [rcx+10h]"
      },
      {
        "addr": "1429a6f4a",
        "instruction": "movzx r9d, byte ptr [rax+19h]"
      },
      {
        "addr": "1429a6f4f",
        "instruction": "mov r14, 0DF8475800h"
      },
      {
        "addr": "1429a6f59",
        "instruction": "cmp r10, r14"
      },
      {
        "addr": "1429a6f5c",
        "instruction": "jl loc_1429A702E",
        "refs": [
          {
            "addr": "0x1429a702e",
            "name": "loc_1429A702E"
          }
        ]
      },
      {
        "addr": "1429a6f62",
        "instruction": "mov r8, rax"
      },
      {
        "addr": "1429a6f65",
        "instruction": "test r9b, r9b"
      },
      {
        "addr": "1429a6f68",
        "instruction": "jz short loc_1429A6F9C",
        "refs": [
          {
            "addr": "0x1429a6f9c",
            "name": "loc_1429A6F9C"
          }
        ]
      },
      {
        "addr": "1429a6f6a",
        "instruction": "mov r14, [rcx+8]"
      },
      {
        "addr": "1429a6f6e",
        "instruction": "cmp byte ptr [r14+19h], 0"
      },
      {
        "addr": "1429a6f73",
        "instruction": "jnz loc_1429A706A",
        "refs": [
          {
            "addr": "0x1429a706a",
            "name": "loc_1429A706A"
          }
        ]
      },
      {
        "addr": "1429a6f79",
        "instruction": "mov r8, rcx"
      },
      {
        "addr": "1429a6f7c",
        "instruction": "mov r9, r8",
        "label": "loc_1429A6F7C"
      },
      {
        "addr": "1429a6f7f",
        "instruction": "mov r8, r14"
      },
      {
        "addr": "1429a6f82",
        "instruction": "cmp r9, [r14+10h]"
      },
      {
        "addr": "1429a6f86",
        "instruction": "jnz loc_1429A7067",
        "refs": [
          {
            "addr": "0x1429a7067",
            "name": "loc_1429A7067"
          }
        ]
      },
      {
        "addr": "1429a6f8c",
        "instruction": "mov r14, [r8+8]"
      },
      {
        "addr": "1429a6f90",
        "instruction": "cmp byte ptr [r14+19h], 0"
      },
      {
        "addr": "1429a6f95",
        "instruction": "jz short loc_1429A6F7C",
        "refs": [
          {
            "addr": "0x1429a6f7c",
            "name": "loc_1429A6F7C"
          }
        ]
      },
      {
        "addr": "1429a6f97",
        "instruction": "jmp loc_1429A706A",
        "refs": [
          {
            "addr": "0x1429a706a",
            "name": "loc_1429A706A"
          }
        ]
      },
      {
        "addr": "1429a6f9c",
        "instruction": "mov r14, r8",
        "label": "loc_1429A6F9C"
      },
      {
        "addr": "1429a6f9f",
        "instruction": "mov r8, [r8]"
      },
      {
        "addr": "1429a6fa2",
        "instruction": "cmp byte ptr [r8+19h], 0"
      },
      {
        "addr": "1429a6fa7",
        "instruction": "jz short loc_1429A6F9C",
        "refs": [
          {
            "addr": "0x1429a6f9c",
            "name": "loc_1429A6F9C"
          }
        ]
      },
      {
        "addr": "1429a6fa9",
        "instruction": "mov r8, rax"
      },
      {
        "addr": "1429a6fac",
        "instruction": "mov r9, r8",
        "label": "loc_1429A6FAC"
      },
      {
        "addr": "1429a6faf",
        "instruction": "mov r8, [r8]"
      },
      {
        "addr": "1429a6fb2",
        "instruction": "cmp byte ptr [r8+19h], 0"
      },
      {
        "addr": "1429a6fb7",
        "instruction": "jz short loc_1429A6FAC",
        "refs": [
          {
            "addr": "0x1429a6fac",
            "name": "loc_1429A6FAC"
          }
        ]
      },
      {
        "addr": "1429a6fb9",
        "instruction": "mov r8, [rcx]"
      },
      {
        "addr": "1429a6fbc",
        "instruction": "cmp byte ptr [r8+19h], 0"
      },
      {
        "addr": "1429a6fc1",
        "instruction": "jnz loc_1429A7076",
        "refs": [
          {
            "addr": "0x1429a7076",
            "name": "loc_1429A7076"
          }
        ]
      },
      {
        "addr": "1429a6fc7",
        "instruction": "mov rax, [r9+10h]"
      },
      {
        "addr": "1429a6fcb",
        "instruction": "cmp r9, rcx"
      },
      {
        "addr": "1429a6fce",
        "instruction": "jz loc_1429A7076",
        "refs": [
          {
            "addr": "0x1429a7076",
            "name": "loc_1429A7076"
          }
        ]
      },
      {
        "addr": "1429a6fd4",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "1429a6fd8",
        "instruction": "mov rdx, [rcx]"
      },
      {
        "addr": "1429a6fdb",
        "instruction": "mov [r9], rdx"
      },
      {
        "addr": "1429a6fde",
        "instruction": "mov r8, r9"
      },
      {
        "addr": "1429a6fe1",
        "instruction": "cmp r9, [rcx+10h]"
      },
      {
        "addr": "1429a6fe5",
        "instruction": "jz short loc_1429A700B",
        "refs": [
          {
            "addr": "0x1429a700b",
            "name": "loc_1429A700B"
          }
        ]
      },
      {
        "addr": "1429a6fe7",
        "instruction": "mov r8, [r9+8]"
      },
      {
        "addr": "1429a6feb",
        "instruction": "cmp byte ptr [rax+19h], 0"
      },
      {
        "addr": "1429a6fef",
        "instruction": "jnz short loc_1429A6FF5",
        "refs": [
          {
            "addr": "0x1429a6ff5",
            "name": "loc_1429A6FF5"
          }
        ]
      },
      {
        "addr": "1429a6ff1",
        "instruction": "mov [rax+8], r8"
      },
      {
        "addr": "1429a6ff5",
        "instruction": "mov [r8], rax",
        "label": "loc_1429A6FF5"
      },
      {
        "addr": "1429a6ff8",
        "instruction": "mov rdx, [rcx+10h]"
      },
      {
        "addr": "1429a6ffc",
        "instruction": "mov [r9+10h], rdx"
      },
      {
        "addr": "1429a7000",
        "instruction": "mov [rdx+8], r9"
      },
      {
        "addr": "1429a7004",
        "instruction": "lea r11, [rsi+328h]"
      },
      {
        "addr": "1429a700b",
        "instruction": "mov rdx, [r11]",
        "label": "loc_1429A700B"
      },
      {
        "addr": "1429a700e",
        "instruction": "cmp [rdx+8], rcx"
      },
      {
        "addr": "1429a7012",
        "instruction": "jz loc_1429A710C",
        "refs": [
          {
            "addr": "0x1429a710c",
            "name": "loc_1429A710C"
          }
        ]
      },
      {
        "addr": "1429a7018",
        "instruction": "mov rdx, [rcx+8]"
      },
      {
        "addr": "1429a701c",
        "instruction": "cmp [rdx], rcx"
      },
      {
        "addr": "1429a701f",
        "instruction": "jz loc_1429A7112",
        "refs": [
          {
            "addr": "0x1429a7112",
            "name": "loc_1429A7112"
          }
        ]
      },
      {
        "addr": "1429a7025",
        "instruction": "mov [rdx+10h], r9"
      },
      {
        "addr": "1429a7029",
        "instruction": "jmp loc_1429A7115",
        "refs": [
          {
            "addr": "0x1429a7115",
            "name": "loc_1429A7115"
          }
        ]
      },
      {
        "addr": "1429a702e",
        "instruction": "test r9b, r9b",
        "label": "loc_1429A702E"
      },
      {
        "addr": "1429a7031",
        "instruction": "jz short loc_1429A7056",
        "refs": [
          {
            "addr": "0x1429a7056",
            "name": "loc_1429A7056"
          }
        ]
      },
      {
        "addr": "1429a7033",
        "instruction": "mov r14, [rcx+8]",
        "label": "loc_1429A7033"
      },
      {
        "addr": "1429a7037",
        "instruction": "cmp byte ptr [r14+19h], 0"
      },
      {
        "addr": "1429a703c",
        "instruction": "jnz loc_1429A6F30",
        "refs": [
          {
            "addr": "0x1429a6f30",
            "name": "loc_1429A6F30"
          }
        ]
      },
      {
        "addr": "1429a7042",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "1429a7045",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "1429a7048",
        "instruction": "cmp rax, [r14+10h]"
      },
      {
        "addr": "1429a704c",
        "instruction": "jz short loc_1429A7033",
        "refs": [
          {
            "addr": "0x1429a7033",
            "name": "loc_1429A7033"
          }
        ]
      },
      {
        "addr": "1429a704e",
        "instruction": "mov r14, rcx"
      },
      {
        "addr": "1429a7051",
        "instruction": "jmp loc_1429A6F30",
        "refs": [
          {
            "addr": "0x1429a6f30",
            "name": "loc_1429A6F30"
          }
        ]
      },
      {
        "addr": "1429a7056",
        "instruction": "mov r14, rax",
        "label": "loc_1429A7056"
      },
      {
        "addr": "1429a7059",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "1429a705c",
        "instruction": "cmp byte ptr [rax+19h], 0"
      },
      {
        "addr": "1429a7060",
        "instruction": "jz short loc_1429A7056",
        "refs": [
          {
            "addr": "0x1429a7056",
            "name": "loc_1429A7056"
          }
        ]
      },
      {
        "addr": "1429a7062",
        "instruction": "jmp loc_1429A6F30",
        "refs": [
          {
            "addr": "0x1429a6f30",
            "name": "loc_1429A6F30"
          }
        ]
      },
      {
        "addr": "1429a7067",
        "instruction": "mov r14, r8",
        "label": "loc_1429A7067"
      },
      {
        "addr": "1429a706a",
        "instruction": "mov r8, [rcx]",
        "label": "loc_1429A706A"
      },
      {
        "addr": "1429a706d",
        "instruction": "cmp byte ptr [r8+19h], 0"
      },
      {
        "addr": "1429a7072",
        "instruction": "cmovz rax, r8"
      },
      {
        "addr": "1429a7076",
        "instruction": "mov r8, [rcx+8]",
        "label": "loc_1429A7076"
      },
      {
        "addr": "1429a707a",
        "instruction": "cmp byte ptr [rax+19h], 0"
      },
      {
        "addr": "1429a707e",
        "instruction": "jnz short loc_1429A7087",
        "refs": [
          {
            "addr": "0x1429a7087",
            "name": "loc_1429A7087"
          }
        ]
      },
      {
        "addr": "1429a7080",
        "instruction": "mov [rax+8], r8"
      },
      {
        "addr": "1429a7084",
        "instruction": "mov rdx, [r11]"
      },
      {
        "addr": "1429a7087",
        "instruction": "cmp [rdx+8], rcx",
        "label": "loc_1429A7087"
      },
      {
        "addr": "1429a708b",
        "instruction": "jz short loc_1429A7098",
        "refs": [
          {
            "addr": "0x1429a7098",
            "name": "loc_1429A7098"
          }
        ]
      },
      {
        "addr": "1429a708d",
        "instruction": "cmp [r8], rcx"
      },
      {
        "addr": "1429a7090",
        "instruction": "jz short loc_1429A709E",
        "refs": [
          {
            "addr": "0x1429a709e",
            "name": "loc_1429A709E"
          }
        ]
      },
      {
        "addr": "1429a7092",
        "instruction": "mov [r8+10h], rax"
      },
      {
        "addr": "1429a7096",
        "instruction": "jmp short loc_1429A70A1",
        "refs": [
          {
            "addr": "0x1429a70a1",
            "name": "loc_1429A70A1"
          }
        ]
      },
      {
        "addr": "1429a7098",
        "instruction": "mov [rdx+8], rax",
        "label": "loc_1429A7098"
      },
      {
        "addr": "1429a709c",
        "instruction": "jmp short loc_1429A70A1",
        "refs": [
          {
            "addr": "0x1429a70a1",
            "name": "loc_1429A70A1"
          }
        ]
      },
      {
        "addr": "1429a709e",
        "instruction": "mov [r8], rax",
        "label": "loc_1429A709E"
      },
      {
        "addr": "1429a70a1",
        "instruction": "mov rdx, [r11]",
        "label": "loc_1429A70A1"
      },
      {
        "addr": "1429a70a4",
        "instruction": "cmp [rdx], rcx"
      },
      {
        "addr": "1429a70a7",
        "instruction": "jz short loc_1429A70BE",
        "refs": [
          {
            "addr": "0x1429a70be",
            "name": "loc_1429A70BE"
          }
        ]
      },
      {
        "addr": "1429a70a9",
        "instruction": "cmp [rdx+10h], rcx"
      },
      {
        "addr": "1429a70ad",
        "instruction": "jz short loc_1429A70E3",
        "refs": [
          {
            "addr": "0x1429a70e3",
            "name": "loc_1429A70E3"
          }
        ]
      },
      {
        "addr": "1429a70af",
        "instruction": "cmp byte ptr [rcx+18h], 1",
        "label": "loc_1429A70AF"
      },
      {
        "addr": "1429a70b3",
        "instruction": "jz loc_1429A7149",
        "refs": [
          {
            "addr": "0x1429a7149",
            "name": "loc_1429A7149"
          }
        ]
      },
      {
        "addr": "1429a70b9",
        "instruction": "jmp loc_1429A7405",
        "refs": [
          {
            "addr": "0x1429a7405",
            "name": "loc_1429A7405"
          }
        ]
      },
      {
        "addr": "1429a70be",
        "instruction": "cmp byte ptr [rax+19h], 0",
        "label": "loc_1429A70BE"
      },
      {
        "addr": "1429a70c2",
        "instruction": "mov r9, r8"
      },
      {
        "addr": "1429a70c5",
        "instruction": "jnz short loc_1429A70D7",
        "refs": [
          {
            "addr": "0x1429a70d7",
            "name": "loc_1429A70D7"
          }
        ]
      },
      {
        "addr": "1429a70c7",
        "instruction": "mov r10, rax"
      },
      {
        "addr": "1429a70ca",
        "instruction": "mov r9, r10",
        "label": "loc_1429A70CA"
      },
      {
        "addr": "1429a70cd",
        "instruction": "mov r10, [r10]"
      },
      {
        "addr": "1429a70d0",
        "instruction": "cmp byte ptr [r10+19h], 0"
      },
      {
        "addr": "1429a70d5",
        "instruction": "jz short loc_1429A70CA",
        "refs": [
          {
            "addr": "0x1429a70ca",
            "name": "loc_1429A70CA"
          }
        ]
      },
      {
        "addr": "1429a70d7",
        "instruction": "mov [rdx], r9",
        "label": "loc_1429A70D7"
      },
      {
        "addr": "1429a70da",
        "instruction": "mov rdx, [r11]"
      },
      {
        "addr": "1429a70dd",
        "instruction": "cmp [rdx+10h], rcx"
      },
      {
        "addr": "1429a70e1",
        "instruction": "jnz short loc_1429A70AF",
        "refs": [
          {
            "addr": "0x1429a70af",
            "name": "loc_1429A70AF"
          }
        ]
      },
      {
        "addr": "1429a70e3",
        "instruction": "cmp byte ptr [rax+19h], 0",
        "label": "loc_1429A70E3"
      },
      {
        "addr": "1429a70e7",
        "instruction": "mov r9, r8"
      },
      {
        "addr": "1429a70ea",
        "instruction": "jnz short loc_1429A70FD",
        "refs": [
          {
            "addr": "0x1429a70fd",
            "name": "loc_1429A70FD"
          }
        ]
      },
      {
        "addr": "1429a70ec",
        "instruction": "mov r10, rax"
      },
      {
        "addr": "1429a70ef",
        "instruction": "mov r9, r10",
        "label": "loc_1429A70EF"
      },
      {
        "addr": "1429a70f2",
        "instruction": "mov r10, [r10+10h]"
      },
      {
        "addr": "1429a70f6",
        "instruction": "cmp byte ptr [r10+19h], 0"
      },
      {
        "addr": "1429a70fb",
        "instruction": "jz short loc_1429A70EF",
        "refs": [
          {
            "addr": "0x1429a70ef",
            "name": "loc_1429A70EF"
          }
        ]
      },
      {
        "addr": "1429a70fd",
        "instruction": "mov [rdx+10h], r9",
        "label": "loc_1429A70FD"
      },
      {
        "addr": "1429a7101",
        "instruction": "cmp byte ptr [rcx+18h], 1"
      },
      {
        "addr": "1429a7105",
        "instruction": "jz short loc_1429A7149",
        "refs": [
          {
            "addr": "0x1429a7149",
            "name": "loc_1429A7149"
          }
        ]
      },
      {
        "addr": "1429a7107",
        "instruction": "jmp loc_1429A7405",
        "refs": [
          {
            "addr": "0x1429a7405",
            "name": "loc_1429A7405"
          }
        ]
      },
      {
        "addr": "1429a710c",
        "instruction": "mov [rdx+8], r9",
        "label": "loc_1429A710C"
      },
      {
        "addr": "1429a7110",
        "instruction": "jmp short loc_1429A7115",
        "refs": [
          {
            "addr": "0x1429a7115",
            "name": "loc_1429A7115"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "var_320",
        "offset": "0x78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_318",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_308",
        "offset": "0x90",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0xc0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2D0",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0xd8",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2B8",
        "offset": "0xe0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2A8",
        "offset": "0xf0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2A0",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x108",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_288",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_280",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_278",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_270",
        "offset": "0x128",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_260",
        "offset": "0x138",
        "size": "0x1c",
        "type": "_BYTE[28]"
      },
      {
        "name": "var_240",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x168",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x188",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_208",
        "offset": "0x190",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_200",
        "offset": "0x198",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1F8",
        "offset": "0x1a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0x1b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1E0",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1D0",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0x1e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_190",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_180",
        "offset": "0x218",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_178",
        "offset": "0x220",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_170",
        "offset": "0x228",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_168",
        "offset": "0x230",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_138",
        "offset": "0x260",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x270",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_118",
        "offset": "0x280",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x290",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x298",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_F8",
        "offset": "0x2a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x2b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x2c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C0",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x2f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_90",
        "offset": "0x308",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_80",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x320",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_68",
        "offset": "0x330",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x338",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x340",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x398",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x3a0",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x3b0",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "void",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD **"
      },
      {
        "name": "arg1",
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "unsigned __int16 **"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1503,
  "cursor": {
    "next": 720
  }
}
```
