# LAN dispatcher assembly 0x1429A6370 offset 240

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
        "addr": "1429a688d",
        "instruction": "mov qword ptr [rbp+2C0h+var_1E0], 0; jumptable 00000001429A644B default case",
        "label": "def_1429A644B",
        "comments": [
          "jumptable 00000001429A644B default case"
        ]
      },
      {
        "addr": "1429a6898",
        "instruction": "lea rax, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a689f",
        "instruction": "mov qword ptr [rbp+2C0h+var_1E0+8], rax"
      },
      {
        "addr": "1429a68a6",
        "instruction": "lea rax, aUnknownDiscove; \"Unknown DiscoveryPacketType recieved, n\"...",
        "refs": [
          {
            "addr": "0x150852264",
            "name": "aUnknownDiscove",
            "string": "Unknown DiscoveryPacketType recieved, not processing further"
          }
        ]
      },
      {
        "addr": "1429a68ad",
        "instruction": "mov [rbp+2C0h+var_218], rax"
      },
      {
        "addr": "1429a68b4",
        "instruction": "mov [rbp+2C0h+var_210], 3Ch ; '<'"
      },
      {
        "addr": "1429a68bf",
        "instruction": "jmp loc_1429A6402",
        "refs": [
          {
            "addr": "0x1429a6402",
            "name": "loc_1429A6402"
          }
        ]
      },
      {
        "addr": "1429a68c4",
        "instruction": "mov r9, 0B2F4FC0794908CF3h",
        "label": "loc_1429A68C4"
      },
      {
        "addr": "1429a68ce",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429a68d1",
        "instruction": "imul r9"
      },
      {
        "addr": "1429a68d4",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "1429a68d7",
        "instruction": "add r8, rcx"
      },
      {
        "addr": "1429a68da",
        "instruction": "mov rax, r8"
      },
      {
        "addr": "1429a68dd",
        "instruction": "shr rax, 3Fh"
      },
      {
        "addr": "1429a68e1",
        "instruction": "sar r8, 18h"
      },
      {
        "addr": "1429a68e5",
        "instruction": "add r8, rax"
      },
      {
        "addr": "1429a68e8",
        "instruction": "imul rax, r8, 16E3600h"
      },
      {
        "addr": "1429a68ef",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1429a68f2",
        "instruction": "imul rcx, 3B9ACA00h"
      },
      {
        "addr": "1429a68f9",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "1429a68fc",
        "instruction": "imul r9"
      },
      {
        "addr": "1429a68ff",
        "instruction": "mov rax, rdx"
      },
      {
        "addr": "1429a6902",
        "instruction": "imul rdx, r8, 3B9ACA00h"
      },
      {
        "addr": "1429a6909",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "1429a690c",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429a690f",
        "instruction": "shr rcx, 3Fh"
      },
      {
        "addr": "1429a6913",
        "instruction": "sar rax, 18h"
      },
      {
        "addr": "1429a6917",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "1429a691a",
        "instruction": "add rax, rdx"
      },
      {
        "addr": "1429a691d",
        "instruction": "jmp short loc_1429A6960",
        "refs": [
          {
            "addr": "0x1429a6960",
            "name": "loc_1429A6960"
          }
        ]
      },
      {
        "addr": "1429a691f",
        "instruction": "mov rcx, rax",
        "label": "loc_1429A691F"
      },
      {
        "addr": "1429a6922",
        "instruction": "or rcx, r14"
      },
      {
        "addr": "1429a6925",
        "instruction": "shr rcx, 20h"
      },
      {
        "addr": "1429a6929",
        "instruction": "jz short loc_1429A6932",
        "refs": [
          {
            "addr": "0x1429a6932",
            "name": "loc_1429A6932"
          }
        ]
      },
      {
        "addr": "1429a692b",
        "instruction": "cqo"
      },
      {
        "addr": "1429a692d",
        "instruction": "idiv r14"
      },
      {
        "addr": "1429a6930",
        "instruction": "jmp short loc_1429A6937",
        "refs": [
          {
            "addr": "0x1429a6937",
            "name": "loc_1429A6937"
          }
        ]
      },
      {
        "addr": "1429a6932",
        "instruction": "xor edx, edx",
        "label": "loc_1429A6932"
      },
      {
        "addr": "1429a6934",
        "instruction": "div r14d"
      },
      {
        "addr": "1429a6937",
        "instruction": "imul rcx, rax, 3B9ACA00h",
        "label": "loc_1429A6937"
      },
      {
        "addr": "1429a693e",
        "instruction": "imul rax, rdx, 3B9ACA00h"
      },
      {
        "addr": "1429a6945",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429a6948",
        "instruction": "or rdx, r14"
      },
      {
        "addr": "1429a694b",
        "instruction": "shr rdx, 20h"
      },
      {
        "addr": "1429a694f",
        "instruction": "jz short loc_1429A6958",
        "refs": [
          {
            "addr": "0x1429a6958",
            "name": "loc_1429A6958"
          }
        ]
      },
      {
        "addr": "1429a6951",
        "instruction": "cqo"
      },
      {
        "addr": "1429a6953",
        "instruction": "idiv r14"
      },
      {
        "addr": "1429a6956",
        "instruction": "jmp short loc_1429A695D",
        "refs": [
          {
            "addr": "0x1429a695d",
            "name": "loc_1429A695D"
          }
        ]
      },
      {
        "addr": "1429a6958",
        "instruction": "xor edx, edx",
        "label": "loc_1429A6958"
      },
      {
        "addr": "1429a695a",
        "instruction": "div r14d"
      },
      {
        "addr": "1429a695d",
        "instruction": "add rax, rcx",
        "label": "loc_1429A695D"
      },
      {
        "addr": "1429a6960",
        "instruction": "cmp rbx, 2Ch ; ','",
        "label": "loc_1429A6960"
      },
      {
        "addr": "1429a6964",
        "instruction": "jb loc_1429A69FB",
        "refs": [
          {
            "addr": "0x1429a69fb",
            "name": "loc_1429A69FB"
          }
        ]
      },
      {
        "addr": "1429a696a",
        "instruction": "cmp qword ptr [r13+0Ch], 1"
      },
      {
        "addr": "1429a696f",
        "instruction": "jnz loc_1429A69FB",
        "refs": [
          {
            "addr": "0x1429a69fb",
            "name": "loc_1429A69FB"
          }
        ]
      },
      {
        "addr": "1429a6975",
        "instruction": "movzx r8d, word ptr [r13+2]"
      },
      {
        "addr": "1429a697a",
        "instruction": "movzx ecx, word ptr [r13+0]"
      },
      {
        "addr": "1429a697f",
        "instruction": "cmp rbx, rcx"
      },
      {
        "addr": "1429a6982",
        "instruction": "setz cl"
      },
      {
        "addr": "1429a6985",
        "instruction": "lea edx, [r8-3]"
      },
      {
        "addr": "1429a6989",
        "instruction": "cmp dx, 2"
      },
      {
        "addr": "1429a698d",
        "instruction": "setb dl"
      },
      {
        "addr": "1429a6990",
        "instruction": "and dl, cl"
      },
      {
        "addr": "1429a6992",
        "instruction": "cmp dl, 1"
      },
      {
        "addr": "1429a6995",
        "instruction": "jnz short loc_1429A69FB",
        "refs": [
          {
            "addr": "0x1429a69fb",
            "name": "loc_1429A69FB"
          }
        ]
      },
      {
        "addr": "1429a6997",
        "instruction": "mov r12, [r13+4]"
      },
      {
        "addr": "1429a699b",
        "instruction": "mov r14, [r13+14h]"
      },
      {
        "addr": "1429a699f",
        "instruction": "mov r11, [r13+1Ch]"
      },
      {
        "addr": "1429a69a3",
        "instruction": "mov r15, [r13+24h]"
      },
      {
        "addr": "1429a69a7",
        "instruction": "mov [rbp+2C0h+var_288], r15"
      },
      {
        "addr": "1429a69ab",
        "instruction": "mov ecx, 32h ; '2'"
      },
      {
        "addr": "1429a69b0",
        "instruction": "lea rdx, aRejectingRelia; \"rejecting reliable packet with invalid \"...",
        "refs": [
          {
            "addr": "0x1508285c3",
            "name": "aRejectingRelia",
            "string": "rejecting reliable packet with invalid identifiers"
          }
        ]
      },
      {
        "addr": "1429a69b7",
        "instruction": "test r12, r12"
      },
      {
        "addr": "1429a69ba",
        "instruction": "jz short loc_1429A69DD",
        "refs": [
          {
            "addr": "0x1429a69dd",
            "name": "loc_1429A69DD"
          }
        ]
      },
      {
        "addr": "1429a69bc",
        "instruction": "test r14, r14"
      },
      {
        "addr": "1429a69bf",
        "instruction": "setz r9b"
      },
      {
        "addr": "1429a69c3",
        "instruction": "test r11, r11"
      },
      {
        "addr": "1429a69c6",
        "instruction": "setz r10b"
      },
      {
        "addr": "1429a69ca",
        "instruction": "or r10b, r9b"
      },
      {
        "addr": "1429a69cd",
        "instruction": "test r15, r15"
      },
      {
        "addr": "1429a69d0",
        "instruction": "setz r9b"
      },
      {
        "addr": "1429a69d4",
        "instruction": "or r9b, r10b"
      },
      {
        "addr": "1429a69d7",
        "instruction": "jz loc_1429A6D26",
        "refs": [
          {
            "addr": "0x1429a6d26",
            "name": "loc_1429A6D26"
          }
        ]
      },
      {
        "addr": "1429a69dd",
        "instruction": "mov [rbp+2C0h+var_170], 0",
        "label": "loc_1429A69DD"
      },
      {
        "addr": "1429a69e4",
        "instruction": "mov [rbp+2C0h+var_100], 0"
      },
      {
        "addr": "1429a69eb",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8], rdx"
      },
      {
        "addr": "1429a69f2",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8+8], rcx"
      },
      {
        "addr": "1429a69f9",
        "instruction": "jmp short loc_1429A6A27",
        "refs": [
          {
            "addr": "0x1429a6a27",
            "name": "loc_1429A6A27"
          }
        ]
      },
      {
        "addr": "1429a69fb",
        "instruction": "mov [rbp+2C0h+var_170], 0",
        "label": "loc_1429A69FB"
      },
      {
        "addr": "1429a6a02",
        "instruction": "mov [rbp+2C0h+var_100], 0"
      },
      {
        "addr": "1429a6a09",
        "instruction": "lea rdx, aRejectingMalfo; \"rejecting malformed reliable packet\"",
        "refs": [
          {
            "addr": "0x150816d80",
            "name": "aRejectingMalfo",
            "string": "rejecting malformed reliable packet"
          }
        ]
      },
      {
        "addr": "1429a6a10",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8], rdx"
      },
      {
        "addr": "1429a6a17",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8+8], 23h ; '#'"
      },
      {
        "addr": "1429a6a22",
        "instruction": "mov ecx, 23h ; '#'"
      },
      {
        "addr": "1429a6a27",
        "instruction": "mov [rbp+2C0h+var_218], rdx",
        "label": "loc_1429A6A27"
      },
      {
        "addr": "1429a6a2e",
        "instruction": "mov [rbp+2C0h+var_210], rcx"
      },
      {
        "addr": "1429a6a35",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0], 0Dh"
      },
      {
        "addr": "1429a6a40",
        "instruction": "lea rax, [rbp+2C0h+var_218]"
      },
      {
        "addr": "1429a6a47",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0+8], rax"
      },
      {
        "addr": "1429a6a4e",
        "instruction": "lea rax, aLan; \"[LAN] {}\"",
        "refs": [
          {
            "addr": "0x1507de1b7",
            "name": "aLan",
            "string": "[LAN] {}"
          }
        ]
      },
      {
        "addr": "1429a6a55",
        "instruction": "mov qword ptr [rbp+2C0h+var_270], rax"
      },
      {
        "addr": "1429a6a59",
        "instruction": "mov qword ptr [rbp+2C0h+var_270+8], 8"
      },
      {
        "addr": "1429a6a61",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1429a6a64",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429a6a68",
        "instruction": "lea r8, [rbp+2C0h+var_270]",
        "label": "loc_1429A6A68"
      },
      {
        "addr": "1429a6a6c",
        "instruction": "lea r9, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a6a73",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429a6a76",
        "instruction": "mov edx, 3"
      },
      {
        "addr": "1429a6a7b",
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
        "addr": "1429a6a81",
        "instruction": "nop"
      },
      {
        "addr": "1429a6a82",
        "instruction": "cmp [rbp+2C0h+var_170], 1",
        "label": "loc_1429A6A82"
      },
      {
        "addr": "1429a6a89",
        "instruction": "jnz loc_1429A6C24",
        "refs": [
          {
            "addr": "0x1429a6c24",
            "name": "loc_1429A6C24"
          }
        ]
      },
      {
        "addr": "1429a6a8f",
        "instruction": "call _Query_perf_frequency",
        "refs": [
          {
            "addr": "0x1500ca9b0",
            "name": "_Query_perf_frequency"
          }
        ]
      },
      {
        "addr": "1429a6a94",
        "instruction": "mov rbx, rax"
      },
      {
        "addr": "1429a6a97",
        "instruction": "call _Query_perf_counter",
        "refs": [
          {
            "addr": "0x1500ca9c0",
            "name": "_Query_perf_counter"
          }
        ]
      },
      {
        "addr": "1429a6a9c",
        "instruction": "cmp rbx, 16E3600h"
      },
      {
        "addr": "1429a6aa3",
        "instruction": "jz short loc_1429A6AB7",
        "refs": [
          {
            "addr": "0x1429a6ab7",
            "name": "loc_1429A6AB7"
          }
        ]
      },
      {
        "addr": "1429a6aa5",
        "instruction": "cmp rbx, 989680h"
      },
      {
        "addr": "1429a6aac",
        "instruction": "jnz short loc_1429A6B12",
        "refs": [
          {
            "addr": "0x1429a6b12",
            "name": "loc_1429A6B12"
          }
        ]
      },
      {
        "addr": "1429a6aae",
        "instruction": "imul r9, rax, 64h ; 'd'"
      },
      {
        "addr": "1429a6ab2",
        "instruction": "jmp loc_1429A6B57",
        "refs": [
          {
            "addr": "0x1429a6b57",
            "name": "loc_1429A6B57"
          }
        ]
      },
      {
        "addr": "1429a6ab7",
        "instruction": "mov r9, 0B2F4FC0794908CF3h",
        "label": "loc_1429A6AB7"
      },
      {
        "addr": "1429a6ac1",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429a6ac4",
        "instruction": "imul r9"
      },
      {
        "addr": "1429a6ac7",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "1429a6aca",
        "instruction": "add r8, rcx"
      },
      {
        "addr": "1429a6acd",
        "instruction": "mov rax, r8"
      },
      {
        "addr": "1429a6ad0",
        "instruction": "shr rax, 3Fh"
      },
      {
        "addr": "1429a6ad4",
        "instruction": "sar r8, 18h"
      },
      {
        "addr": "1429a6ad8",
        "instruction": "add r8, rax"
      },
      {
        "addr": "1429a6adb",
        "instruction": "imul rax, r8, 16E3600h"
      },
      {
        "addr": "1429a6ae2",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1429a6ae5",
        "instruction": "imul rcx, 3B9ACA00h"
      },
      {
        "addr": "1429a6aec",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "1429a6aef",
        "instruction": "imul r9"
      },
      {
        "addr": "1429a6af2",
        "instruction": "mov r9, rdx"
      },
      {
        "addr": "1429a6af5",
        "instruction": "imul rax, r8, 3B9ACA00h"
      },
      {
        "addr": "1429a6afc",
        "instruction": "add r9, rcx"
      },
      {
        "addr": "1429a6aff",
        "instruction": "mov rcx, r9"
      },
      {
        "addr": "1429a6b02",
        "instruction": "shr rcx, 3Fh"
      },
      {
        "addr": "1429a6b06",
        "instruction": "sar r9, 18h"
      },
      {
        "addr": "1429a6b0a",
        "instruction": "add r9, rcx"
      },
      {
        "addr": "1429a6b0d",
        "instruction": "add r9, rax"
      },
      {
        "addr": "1429a6b10",
        "instruction": "jmp short loc_1429A6B57",
        "refs": [
          {
            "addr": "0x1429a6b57",
            "name": "loc_1429A6B57"
          }
        ]
      },
      {
        "addr": "1429a6b12",
        "instruction": "mov rcx, rax",
        "label": "loc_1429A6B12"
      },
      {
        "addr": "1429a6b15",
        "instruction": "or rcx, rbx"
      },
      {
        "addr": "1429a6b18",
        "instruction": "shr rcx, 20h"
      },
      {
        "addr": "1429a6b1c",
        "instruction": "jz short loc_1429A6B25",
        "refs": [
          {
            "addr": "0x1429a6b25",
            "name": "loc_1429A6B25"
          }
        ]
      },
      {
        "addr": "1429a6b1e",
        "instruction": "cqo"
      },
      {
        "addr": "1429a6b20",
        "instruction": "idiv rbx"
      },
      {
        "addr": "1429a6b23",
        "instruction": "jmp short loc_1429A6B29",
        "refs": [
          {
            "addr": "0x1429a6b29",
            "name": "loc_1429A6B29"
          }
        ]
      },
      {
        "addr": "1429a6b25",
        "instruction": "xor edx, edx",
        "label": "loc_1429A6B25"
      },
      {
        "addr": "1429a6b27",
        "instruction": "div ebx"
      },
      {
        "addr": "1429a6b29",
        "instruction": "imul rcx, rax, 3B9ACA00h",
        "label": "loc_1429A6B29"
      },
      {
        "addr": "1429a6b30",
        "instruction": "imul rax, rdx, 3B9ACA00h"
      },
      {
        "addr": "1429a6b37",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429a6b3a",
        "instruction": "or rdx, rbx"
      },
      {
        "addr": "1429a6b3d",
        "instruction": "shr rdx, 20h"
      },
      {
        "addr": "1429a6b41",
        "instruction": "jz short loc_1429A6B4D",
        "refs": [
          {
            "addr": "0x1429a6b4d",
            "name": "loc_1429A6B4D"
          }
        ]
      },
      {
        "addr": "1429a6b43",
        "instruction": "cqo"
      },
      {
        "addr": "1429a6b45",
        "instruction": "idiv rbx"
      },
      {
        "addr": "1429a6b48",
        "instruction": "mov r9, rax"
      },
      {
        "addr": "1429a6b4b",
        "instruction": "jmp short loc_1429A6B54",
        "refs": [
          {
            "addr": "0x1429a6b54",
            "name": "loc_1429A6B54"
          }
        ]
      },
      {
        "addr": "1429a6b4d",
        "instruction": "xor edx, edx",
        "label": "loc_1429A6B4D"
      },
      {
        "addr": "1429a6b4f",
        "instruction": "div ebx"
      },
      {
        "addr": "1429a6b51",
        "instruction": "mov r9d, eax"
      },
      {
        "addr": "1429a6b54",
        "instruction": "add r9, rcx",
        "label": "loc_1429A6B54"
      },
      {
        "addr": "1429a6b57",
        "instruction": "mov rax, [r13+4]",
        "label": "loc_1429A6B57"
      },
      {
        "addr": "1429a6b5b",
        "instruction": "mov [rbp+2C0h+var_218], rax"
      },
      {
        "addr": "1429a6b62",
        "instruction": "mov [rbp+2C0h+var_208], 1"
      },
      {
        "addr": "1429a6b69",
        "instruction": "lea rcx, [rsi+150h]"
      },
      {
        "addr": "1429a6b70",
        "instruction": "lea rdx, [rbp+2C0h+var_218]"
      },
      {
        "addr": "1429a6b77",
        "instruction": "mov r8, rdi"
      },
      {
        "addr": "1429a6b7a",
        "instruction": "call sub_14296B250",
        "refs": [
          {
            "addr": "0x14296b250",
            "name": "sub_14296B250"
          }
        ]
      },
      {
        "addr": "1429a6b7f",
        "instruction": "nop"
      },
      {
        "addr": "1429a6b80",
        "instruction": "lea rax, [rbp+2C0h+var_1C0]"
      },
      {
        "addr": "1429a6b87",
        "instruction": "mov rcx, qword ptr [rbp+2C0h+var_1D0]"
      },
      {
        "addr": "1429a6b8e",
        "instruction": "cmp qword ptr [rbp+2C0h+var_1D0+8], 10h"
      },
      {
        "addr": "1429a6b96",
        "instruction": "jb short loc_1429A6BA1",
        "refs": [
          {
            "addr": "0x1429a6ba1",
            "name": "loc_1429A6BA1"
          }
        ]
      },
      {
        "addr": "1429a6b98",
        "instruction": "mov r9, qword ptr [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a6b9f",
        "instruction": "jmp short loc_1429A6BA8",
        "refs": [
          {
            "addr": "0x1429a6ba8",
            "name": "loc_1429A6BA8"
          }
        ]
      },
      {
        "addr": "1429a6ba1",
        "instruction": "lea r9, [rbp+2C0h+var_1E0]",
        "label": "loc_1429A6BA1"
      },
      {
        "addr": "1429a6ba8",
        "instruction": "lea r8, [rsi+278h]",
        "label": "loc_1429A6BA8"
      },
      {
        "addr": "1429a6baf",
        "instruction": "mov [rsp+340h+var_318], rax"
      },
      {
        "addr": "1429a6bb4",
        "instruction": "mov [rsp+340h+var_320], rcx"
      },
      {
        "addr": "1429a6bb9",
        "instruction": "lea rdx, [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a6bbd",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429a6bc0",
        "instruction": "call sub_14296F1C0",
        "refs": [
          {
            "addr": "0x14296f1c0",
            "name": "sub_14296F1C0"
          }
        ]
      },
      {
        "addr": "1429a6bc5",
        "instruction": "nop"
      },
      {
        "addr": "1429a6bc6",
        "instruction": "mov r8d, dword ptr [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a6bca",
        "instruction": "test r8d, r8d"
      },
      {
        "addr": "1429a6bcd",
        "instruction": "jz short loc_1429A6C24",
        "refs": [
          {
            "addr": "0x1429a6c24",
            "name": "loc_1429A6C24"
          }
        ]
      },
      {
        "addr": "1429a6bcf",
        "instruction": "mov rcx, qword ptr [rbp+2C0h+var_270+8]"
      },
      {
        "addr": "1429a6bd3",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a6bd6",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "1429a6bda",
        "instruction": "lea rdx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a6be1",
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
        "addr": "1429a6be7",
        "instruction": "nop"
      },
      {
        "addr": "1429a6be8",
        "instruction": "lea rax, aLanAckSendFail; \"[LAN] ACK send failed: {}\"",
        "refs": [
          {
            "addr": "0x1507e061d",
            "name": "aLanAckSendFail",
            "string": "[LAN] ACK send failed: {}"
          }
        ]
      },
      {
        "addr": "1429a6bef",
        "instruction": "mov qword ptr [rbp+2C0h+var_240], rax"
      },
      {
        "addr": "1429a6bf6",
        "instruction": "mov qword ptr [rbp+2C0h+var_240+8], 19h"
      },
      {
        "addr": "1429a6c01",
        "instruction": "lea rdx, [rbp+2C0h+var_240]",
        "label": "loc_1429A6C01"
      },
      {
        "addr": "1429a6c08",
        "instruction": "lea r8, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a6c0f",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429a6c12",
        "instruction": "call sub_14296A610",
        "refs": [
          {
            "addr": "0x14296a610",
            "name": "sub_14296A610"
          }
        ]
      },
      {
        "addr": "1429a6c17",
        "instruction": "nop"
      },
      {
        "addr": "1429a6c18",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a6c1f",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a6c24",
        "instruction": "lea rdi, [rbp+2C0h+var_168]",
        "label": "loc_1429A6C24"
      },
      {
        "addr": "1429a6c2b",
        "instruction": "cmp [rbp+2C0h+var_100], 1"
      },
      {
        "addr": "1429a6c32",
        "instruction": "jnz loc_1429A6CF7",
        "refs": [
          {
            "addr": "0x1429a6cf7",
            "name": "loc_1429A6CF7"
          }
        ]
      },
      {
        "addr": "1429a6c38",
        "instruction": "add rsi, 1F8h"
      },
      {
        "addr": "1429a6c3f",
        "instruction": "movups xmm0, xmmword ptr [rdi]"
      },
      {
        "addr": "1429a6c42",
        "instruction": "movups xmm1, xmmword ptr [rdi+10h]"
      },
      {
        "addr": "1429a6c46",
        "instruction": "movups xmm2, xmmword ptr [rdi+20h]"
      },
      {
        "addr": "1429a6c4a",
        "instruction": "movaps [rbp+2C0h+var_C0], xmm2"
      },
      {
        "addr": "1429a6c51",
        "instruction": "movaps [rbp+2C0h+var_D0], xmm1"
      },
      {
        "addr": "1429a6c58",
        "instruction": "movaps [rbp+2C0h+var_E0], xmm0"
      },
      {
        "addr": "1429a6c5f",
        "instruction": "movups xmm0, [rbp+2C0h+var_138]"
      },
      {
        "addr": "1429a6c66",
        "instruction": "movups xmm1, [rbp+2C0h+var_128]"
      },
      {
        "addr": "1429a6c6d",
        "instruction": "movups xmm2, [rbp+2C0h+var_118]"
      },
      {
        "addr": "1429a6c74",
        "instruction": "movaps [rbp+2C0h+var_B0], xmm0"
      },
      {
        "addr": "1429a6c7b",
        "instruction": "movaps [rbp+2C0h+var_A0], xmm1"
      },
      {
        "addr": "1429a6c82",
        "instruction": "mov qword ptr [rbp+2C0h+var_128], 0"
      },
      {
        "addr": "1429a6c8d",
        "instruction": "mov qword ptr [rbp+2C0h+var_128+8], 0Fh"
      },
      {
        "addr": "1429a6c98",
        "instruction": "mov byte ptr [rbp+2C0h+var_138], 0"
      },
      {
        "addr": "1429a6c9f",
        "instruction": "mov rax, [rbp+2C0h+var_108]"
      },
      {
        "addr": "1429a6ca6",
        "instruction": "mov [rbp+2C0h+var_108], 0"
      },
      {
        "addr": "1429a6cb1",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429a6cb4",
        "instruction": "movups [rbp+2C0h+var_118], xmm0"
      },
      {
        "addr": "1429a6cbb",
        "instruction": "movaps [rbp+2C0h+var_90], xmm2"
      },
      {
        "addr": "1429a6cc2",
        "instruction": "mov [rbp+2C0h+var_80], rax"
      },
      {
        "addr": "1429a6cc9",
        "instruction": "mov [rbp+2C0h+var_78], 1"
      },
      {
        "addr": "1429a6cd0",
        "instruction": "lea rdx, [rbp+2C0h+var_E0]",
        "label": "loc_1429A6CD0"
      },
      {
        "addr": "1429a6cd7",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429a6cda",
        "instruction": "call sub_1409151A0",
        "refs": [
          {
            "addr": "0x1409151a0",
            "name": "sub_1409151A0"
          }
        ]
      },
      {
        "addr": "1429a6cdf",
        "instruction": "nop"
      },
      {
        "addr": "1429a6ce0",
        "instruction": "movsx rcx, [rbp+2C0h+var_78]",
        "label": "loc_1429A6CE0"
      },
      {
        "addr": "1429a6ce8",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429a6ceb",
        "instruction": "lea rdx, [rbp+2C0h+var_E0]"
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
    "next": 480
  }
}
```
