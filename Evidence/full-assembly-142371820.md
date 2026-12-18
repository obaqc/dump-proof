# Full assembly capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Page lengths checked against instruction_count.

```json
{
  "addr": "0x142371820",
  "pages": [
    {
      "addr": "0x142371820",
      "asm": {
        "name": "sub_142371820",
        "start_ea": "0x142371820",
        "segment": ".text",
        "lines": [
          {
            "addr": "142371820",
            "instruction": "push rbp",
            "label": "sub_142371820"
          },
          {
            "addr": "142371821",
            "instruction": "push r15"
          },
          {
            "addr": "142371823",
            "instruction": "push r14"
          },
          {
            "addr": "142371825",
            "instruction": "push r13"
          },
          {
            "addr": "142371827",
            "instruction": "push r12"
          },
          {
            "addr": "142371829",
            "instruction": "push rsi"
          },
          {
            "addr": "14237182a",
            "instruction": "push rdi"
          },
          {
            "addr": "14237182b",
            "instruction": "push rbx"
          },
          {
            "addr": "14237182c",
            "instruction": "sub rsp, 4C8h"
          },
          {
            "addr": "142371833",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "14237183b",
            "instruction": "mov [rbp+480h+var_40], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "142371846",
            "instruction": "mov rdi, r8"
          },
          {
            "addr": "142371849",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "14237184c",
            "instruction": "mov rbx, rcx"
          },
          {
            "addr": "14237184f",
            "instruction": "lea rax, [rcx+128h]"
          },
          {
            "addr": "142371856",
            "instruction": "mov [rbp+480h+var_4C8], rax"
          },
          {
            "addr": "14237185a",
            "instruction": "mov [rbp+480h+var_4C0], 0FFFFFFFFh"
          },
          {
            "addr": "142371861",
            "instruction": "lea rax, [rbp+480h+var_4A8]"
          },
          {
            "addr": "142371865",
            "instruction": "mov [rbp+480h+var_4B8], rax"
          },
          {
            "addr": "142371869",
            "instruction": "mov rax, 800000000h"
          },
          {
            "addr": "142371873",
            "instruction": "mov [rbp+480h+var_4B0], rax"
          },
          {
            "addr": "142371877",
            "instruction": "lea rcx, [rbp+480h+var_398]"
          },
          {
            "addr": "14237187e",
            "instruction": "mov [rbp+480h+var_3A8], rcx"
          },
          {
            "addr": "142371885",
            "instruction": "mov [rbp+480h+var_3A0], rax"
          },
          {
            "addr": "14237188c",
            "instruction": "mov [rbp+480h+var_218], 0FFFCh"
          },
          {
            "addr": "142371895",
            "instruction": "mov [rbp+480h+var_216], 1"
          },
          {
            "addr": "14237189c",
            "instruction": "mov rax, 0FFFFFFFF00000000h"
          },
          {
            "addr": "1423718a6",
            "instruction": "mov [rbp+480h+var_210], rax"
          },
          {
            "addr": "1423718ad",
            "instruction": "mov [rbp+480h+var_208], 0"
          },
          {
            "addr": "1423718b8",
            "instruction": "mov [rbp+480h+var_200], 0"
          },
          {
            "addr": "1423718c1",
            "instruction": "lea r15, off_150280B88",
            "refs": [
              {
                "addr": "0x150280b88",
                "name": "off_150280B88"
              }
            ]
          },
          {
            "addr": "1423718c8",
            "instruction": "mov [rbp+480h+var_4D0], r15"
          },
          {
            "addr": "1423718cc",
            "instruction": "mov [rbp+480h+var_1F0], 0"
          },
          {
            "addr": "1423718d5",
            "instruction": "lea r13, off_150280B90",
            "refs": [
              {
                "addr": "0x150280b90",
                "name": "off_150280B90"
              }
            ]
          },
          {
            "addr": "1423718dc",
            "instruction": "mov [rbp+480h+var_1F8], r13"
          },
          {
            "addr": "1423718e3",
            "instruction": "lea rax, [rbp+480h+var_1D8+8]"
          },
          {
            "addr": "1423718ea",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1423718ed",
            "instruction": "movups [rbp+480h+var_1E8], xmm0"
          },
          {
            "addr": "1423718f4",
            "instruction": "movups [rbp+480h+var_1D8], xmm0"
          },
          {
            "addr": "1423718fb",
            "instruction": "movups xmmword ptr [rbp+480h+var_1C8], xmm0"
          },
          {
            "addr": "142371902",
            "instruction": "movups [rbp+480h+var_1B8], xmm0"
          },
          {
            "addr": "142371909",
            "instruction": "mov [rbp+480h+var_1A8], 100h"
          },
          {
            "addr": "142371914",
            "instruction": "movups [rbp+480h+var_1A0], xmm0"
          },
          {
            "addr": "14237191b",
            "instruction": "mov [rbp+480h+var_190], rax"
          },
          {
            "addr": "142371922",
            "instruction": "movups [rbp+480h+var_188], xmm0"
          },
          {
            "addr": "142371929",
            "instruction": "movups xmmword ptr [rbp+480h+var_178], xmm0"
          },
          {
            "addr": "142371930",
            "instruction": "mov [rbp+480h+var_168], 0"
          },
          {
            "addr": "14237193b",
            "instruction": "mov [rbp+480h+var_160], 200h"
          },
          {
            "addr": "142371946",
            "instruction": "mov [rbp+480h+var_158], 144h"
          },
          {
            "addr": "142371950",
            "instruction": "mov [rbp+480h+var_154], 0"
          },
          {
            "addr": "142371957",
            "instruction": "mov [rbp+480h+var_148], 0"
          },
          {
            "addr": "142371960",
            "instruction": "lea r12, off_150280D60",
            "refs": [
              {
                "addr": "0x150280d60",
                "name": "off_150280D60"
              }
            ]
          },
          {
            "addr": "142371967",
            "instruction": "mov [rbp+480h+var_150], r12"
          },
          {
            "addr": "14237196e",
            "instruction": "lea rax, [rbp+480h+var_130+8]"
          },
          {
            "addr": "142371975",
            "instruction": "movups [rbp+480h+var_140], xmm0"
          },
          {
            "addr": "14237197c",
            "instruction": "movups [rbp+480h+var_130], xmm0"
          },
          {
            "addr": "142371983",
            "instruction": "movups xmmword ptr [rbp+480h+var_120], xmm0"
          },
          {
            "addr": "14237198a",
            "instruction": "movups [rbp+480h+var_110], xmm0"
          },
          {
            "addr": "142371991",
            "instruction": "mov [rbp+480h+var_100], 100h"
          },
          {
            "addr": "14237199c",
            "instruction": "movups [rbp+480h+var_F8], xmm0"
          },
          {
            "addr": "1423719a3",
            "instruction": "mov [rbp+480h+var_E8], rax"
          },
          {
            "addr": "1423719aa",
            "instruction": "movups xmmword ptr [rbp+480h+Block], xmm0"
          },
          {
            "addr": "1423719b1",
            "instruction": "movups [rbp+480h+var_E0], xmm0"
          },
          {
            "addr": "1423719b8",
            "instruction": "mov [rbp+480h+var_C0], 0"
          },
          {
            "addr": "1423719c3",
            "instruction": "mov [rbp+480h+var_B8], 200h"
          },
          {
            "addr": "1423719ce",
            "instruction": "mov [rbp+480h+var_B0], 144h"
          },
          {
            "addr": "1423719d8",
            "instruction": "mov [rbp+480h+var_AC], 0"
          },
          {
            "addr": "1423719df",
            "instruction": "mov [rbp+480h+var_A8], 20h ; ' '"
          },
          {
            "addr": "1423719e6",
            "instruction": "mov [rbp+480h+var_A4], 4"
          },
          {
            "addr": "1423719f1",
            "instruction": "mov [rbp+480h+var_98], 0"
          },
          {
            "addr": "1423719f8",
            "instruction": "mov [rbp+480h+var_88], 0"
          },
          {
            "addr": "142371a03",
            "instruction": "lea rax, off_150392DF0",
            "refs": [
              {
                "addr": "0x150392df0",
                "name": "off_150392DF0"
              }
            ]
          },
          {
            "addr": "142371a0a",
            "instruction": "mov [rbp+480h+var_90], rax"
          },
          {
            "addr": "142371a11",
            "instruction": "cmp cs:qword_153958688, 0",
            "refs": [
              {
                "addr": "0x153958688",
                "name": "qword_153958688"
              }
            ]
          },
          {
            "addr": "142371a19",
            "instruction": "jnz short loc_142371A21",
            "refs": [
              {
                "addr": "0x142371a21",
                "name": "loc_142371A21"
              }
            ]
          },
          {
            "addr": "142371a1b",
            "instruction": "call sub_14092AC20",
            "label": "loc_142371A1B",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "142371a20",
            "instruction": "nop"
          },
          {
            "addr": "142371a21",
            "instruction": "lea r14, [rbp+480h+var_1F8]",
            "label": "loc_142371A21"
          },
          {
            "addr": "142371a28",
            "instruction": "add rbx, 140h"
          },
          {
            "addr": "142371a2f",
            "instruction": "lea rax, sub_142373340",
            "refs": [
              {
                "addr": "0x142373340",
                "name": "sub_142373340"
              }
            ]
          },
          {
            "addr": "142371a36",
            "instruction": "mov qword ptr [rbp+480h+var_70], rax"
          },
          {
            "addr": "142371a3d",
            "instruction": "mov qword ptr [rbp+480h+var_70+8], 0"
          },
          {
            "addr": "142371a48",
            "instruction": "mov [rbp+480h+var_60], 4AE46644h"
          },
          {
            "addr": "142371a52",
            "instruction": "mov [rbp+480h+var_5C], 4"
          },
          {
            "addr": "142371a59",
            "instruction": "mov qword ptr [rbp+480h+var_80], rdi"
          },
          {
            "addr": "142371a60",
            "instruction": "mov [rbp+480h+var_58], rbx"
          },
          {
            "addr": "142371a67",
            "instruction": "mov [rbp+480h+var_50], 0"
          },
          {
            "addr": "142371a72",
            "instruction": "lea rax, sub_142373180",
            "refs": [
              {
                "addr": "0x142373180",
                "name": "sub_142373180"
              }
            ]
          },
          {
            "addr": "142371a79",
            "instruction": "mov [rbp+480h+var_48], rax"
          },
          {
            "addr": "142371a80",
            "instruction": "lea rcx, [rbp+480h+var_4D0]"
          },
          {
            "addr": "142371a84",
            "instruction": "lea r8, [rbp+480h+var_80]"
          },
          {
            "addr": "142371a8b",
            "instruction": "lea r9, [rbp+480h+var_90]"
          },
          {
            "addr": "142371a92",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "142371a95",
            "instruction": "call sub_142C7DEA0",
            "refs": [
              {
                "addr": "0x142c7dea0",
                "name": "sub_142C7DEA0"
              }
            ]
          },
          {
            "addr": "142371a9a",
            "instruction": "nop"
          },
          {
            "addr": "142371a9b",
            "instruction": "test al, al"
          },
          {
            "addr": "142371a9d",
            "instruction": "jz short loc_142371ABE",
            "refs": [
              {
                "addr": "0x142371abe",
                "name": "loc_142371ABE"
              }
            ]
          },
          {
            "addr": "142371a9f",
            "instruction": "cmp [rbp+480h+var_98], 1"
          },
          {
            "addr": "142371aa6",
            "instruction": "jnz short loc_142371AC4",
            "refs": [
              {
                "addr": "0x142371ac4",
                "name": "loc_142371AC4"
              }
            ]
          },
          {
            "addr": "142371aa8",
            "instruction": "lea rcx, [rbp+480h+var_150]"
          },
          {
            "addr": "142371aaf",
            "instruction": "lea rdx, [rbp+480h+var_80]"
          },
          {
            "addr": "142371ab6",
            "instruction": "call sub_140B4E930",
            "refs": [
              {
                "addr": "0x140b4e930",
                "name": "sub_140B4E930"
              }
            ]
          },
          {
            "addr": "142371abb",
            "instruction": "nop"
          },
          {
            "addr": "142371abc",
            "instruction": "jmp short loc_142371AD4",
            "refs": [
              {
                "addr": "0x142371ad4",
                "name": "loc_142371AD4"
              }
            ]
          },
          {
            "addr": "142371abe",
            "instruction": "mov byte ptr [rsi+20h], 0",
            "label": "loc_142371ABE"
          },
          {
            "addr": "142371ac2",
            "instruction": "jmp short loc_142371AED",
            "refs": [
              {
                "addr": "0x142371aed",
                "name": "loc_142371AED"
              }
            ]
          },
          {
            "addr": "142371ac4",
            "instruction": "lea rdx, [rbp+480h+var_80]",
            "label": "loc_142371AC4"
          },
          {
            "addr": "142371acb",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "142371ace",
            "instruction": "call sub_140B4E930",
            "refs": [
              {
                "addr": "0x140b4e930",
                "name": "sub_140B4E930"
              }
            ]
          },
          {
            "addr": "142371ad3",
            "instruction": "nop"
          },
          {
            "addr": "142371ad4",
            "instruction": "movups xmm0, [rbp+480h+var_80]",
            "label": "loc_142371AD4"
          },
          {
            "addr": "142371adb",
            "instruction": "movups xmm1, [rbp+480h+var_70]"
          },
          {
            "addr": "142371ae2",
            "instruction": "movups xmmword ptr [rsi+10h], xmm1"
          },
          {
            "addr": "142371ae6",
            "instruction": "movups xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "142371ae9",
            "instruction": "mov byte ptr [rsi+20h], 1"
          },
          {
            "addr": "142371aed",
            "instruction": "mov [rbp+480h+var_4D0], r15",
            "label": "loc_142371AED"
          },
          {
            "addr": "142371af1",
            "instruction": "mov [rbp+480h+var_150], r12"
          },
          {
            "addr": "142371af8",
            "instruction": "mov rcx, [rbp+480h+Block]; Block",
            "comments": [
              "Block"
            ]
          },
          {
            "addr": "142371aff",
            "instruction": "call cs:__imp_free",
            "refs": [
              {
                "addr": "0x150cccbe8",
                "name": "__imp_free"
              }
            ]
          },
          {
            "addr": "142371b05",
            "instruction": "mov rcx, qword ptr [rbp+480h+var_E0+8]"
          },
          {
            "addr": "142371b0c",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142371b0f",
            "instruction": "jz short loc_142371B1B",
            "refs": [
              {
                "addr": "0x142371b1b",
                "name": "loc_142371B1B"
              }
            ]
          },
          {
            "addr": "142371b11",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "142371b16",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142371b1b",
            "instruction": "mov rcx, [rbp+480h+var_120+8]; Block",
            "label": "loc_142371B1B",
            "comments": [
              "Block"
            ]
          },
          {
            "addr": "142371b22",
            "instruction": "call cs:__imp_free",
            "refs": [
              {
                "addr": "0x150cccbe8",
                "name": "__imp_free"
              }
            ]
          },
          {
            "addr": "142371b28",
            "instruction": "mov rcx, [rbp+480h+var_120]"
          },
          {
            "addr": "142371b2f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142371b32",
            "instruction": "jz short loc_142371B3E",
            "refs": [
              {
                "addr": "0x142371b3e",
                "name": "loc_142371B3E"
              }
            ]
          },
          {
            "addr": "142371b34",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "142371b39",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142371b3e",
            "instruction": "mov rcx, qword ptr [rbp+480h+var_140]",
            "label": "loc_142371B3E"
          },
          {
            "addr": "142371b45",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142371b48",
            "instruction": "jz short loc_142371B93",
            "refs": [
              {
                "addr": "0x142371b93",
                "name": "loc_142371B93"
              }
            ]
          },
          {
            "addr": "142371b4a",
            "instruction": "mov rdx, qword ptr [rbp+480h+var_130]"
          },
          {
            "addr": "142371b51",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "142371b54",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142371b5b",
            "instruction": "jb short loc_142371B79",
            "refs": [
              {
                "addr": "0x142371b79",
                "name": "loc_142371B79"
              }
            ]
          },
          {
            "addr": "142371b5d",
            "instruction": "mov rax, [rcx-8]"
          },
          {
            "addr": "142371b61",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142371b65",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142371b68",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142371b6c",
            "instruction": "jnb loc_142371D85",
            "refs": [
              {
                "addr": "0x142371d85",
                "name": "loc_142371D85"
              }
            ]
          },
          {
            "addr": "142371b72",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "142371b76",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142371b79",
            "instruction": "lea rdi, [rbp+480h+var_140]",
            "label": "loc_142371B79"
          },
          {
            "addr": "142371b80",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142371b85",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "142371b88",
            "instruction": "movups xmmword ptr [rdi], xmm0"
          },
          {
            "addr": "142371b8b",
            "instruction": "mov qword ptr [rdi+10h], 0"
          },
          {
            "addr": "142371b93",
            "instruction": "mov [rbp+480h+var_1F8], r13",
            "label": "loc_142371B93"
          },
          {
            "addr": "142371b9a",
            "instruction": "mov rcx, [rbp+480h+var_178]; Block",
            "comments": [
              "Block"
            ]
          },
          {
            "addr": "142371ba1",
            "instruction": "call cs:__imp_free",
            "refs": [
              {
                "addr": "0x150cccbe8",
                "name": "__imp_free"
              }
            ]
          },
          {
            "addr": "142371ba7",
            "instruction": "mov rcx, qword ptr [rbp+480h+var_188+8]"
          },
          {
            "addr": "142371bae",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142371bb1",
            "instruction": "jz short loc_142371BBD",
            "refs": [
              {
                "addr": "0x142371bbd",
                "name": "loc_142371BBD"
              }
            ]
          },
          {
            "addr": "142371bb3",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "142371bb8",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142371bbd",
            "instruction": "mov rcx, [rbp+480h+var_1C8+8]; Block",
            "label": "loc_142371BBD",
            "comments": [
              "Block"
            ]
          },
          {
            "addr": "142371bc4",
            "instruction": "call cs:__imp_free",
            "refs": [
              {
                "addr": "0x150cccbe8",
                "name": "__imp_free"
              }
            ]
          },
          {
            "addr": "142371bca",
            "instruction": "mov rcx, [rbp+480h+var_1C8]"
          },
          {
            "addr": "142371bd1",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142371bd4",
            "instruction": "jz short loc_142371BE0",
            "refs": [
              {
                "addr": "0x142371be0",
                "name": "loc_142371BE0"
              }
            ]
          },
          {
            "addr": "142371bd6",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "142371bdb",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142371be0",
            "instruction": "mov rcx, qword ptr [rbp+480h+var_1E8]",
            "label": "loc_142371BE0"
          },
          {
            "addr": "142371be7",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "142371bea",
            "instruction": "jz short loc_142371C35",
            "refs": [
              {
                "addr": "0x142371c35",
                "name": "loc_142371C35"
              }
            ]
          },
          {
            "addr": "142371bec",
            "instruction": "mov rdx, qword ptr [rbp+480h+var_1D8]"
          },
          {
            "addr": "142371bf3",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "142371bf6",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "142371bfd",
            "instruction": "jb short loc_142371C1B",
            "refs": [
              {
                "addr": "0x142371c1b",
                "name": "loc_142371C1B"
              }
            ]
          },
          {
            "addr": "142371bff",
            "instruction": "mov rax, [rcx-8]"
          },
          {
            "addr": "142371c03",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142371c07",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "142371c0a",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "142371c0e",
            "instruction": "jnb loc_142371D85",
            "refs": [
              {
                "addr": "0x142371d85",
                "name": "loc_142371D85"
              }
            ]
          },
          {
            "addr": "142371c14",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "142371c18",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "142371c1b",
            "instruction": "lea rdi, [rbp+480h+var_1E8]",
            "label": "loc_142371C1B"
          },
          {
            "addr": "142371c22",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "142371c27",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "142371c2a",
            "instruction": "movups xmmword ptr [rdi], xmm0"
          },
          {
            "addr": "142371c2d",
            "instruction": "mov qword ptr [rdi+10h], 0"
          },
          {
            "addr": "142371c35",
            "instruction": "lea rax, off_1502746F8",
            "label": "loc_142371C35",
            "refs": [
              {
                "addr": "0x1502746f8",
                "name": "off_1502746F8"
              }
            ]
          },
          {
            "addr": "142371c3c",
            "instruction": "mov [rbp+480h+var_4D0], rax"
          },
          {
            "addr": "142371c40",
            "instruction": "mov rdi, [rbp+480h+var_3A8]"
          },
          {
            "addr": "142371c47",
            "instruction": "mov eax, dword ptr [rbp+480h+var_3A0]"
          },
          {
            "addr": "142371c4d",
            "instruction": "mov rbx, 0FF00FFFFFFFFFFFFh"
          },
          {
            "addr": "142371c57",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142371c5a",
            "instruction": "jz short loc_142371CBB",
            "refs": [
              {
                "addr": "0x142371cbb",
                "name": "loc_142371CBB"
              }
            ]
          },
          {
            "addr": "142371c5c",
            "instruction": "shl rax, 4"
          },
          {
            "addr": "142371c60",
            "instruction": "lea r14, [rax+rax*2]"
          },
          {
            "addr": "142371c64",
            "instruction": "xor r15d, r15d"
          },
          {
            "addr": "142371c67",
            "instruction": "jmp short loc_142371C82",
            "refs": [
              {
                "addr": "0x142371c82",
                "name": "loc_142371C82"
              }
            ]
          },
          {
            "addr": "142371c70",
            "instruction": "mov qword ptr [rdi+r15+8], 0",
            "label": "loc_142371C70"
          },
          {
            "addr": "142371c79",
            "instruction": "add r15, 30h ; '0'",
            "label": "loc_142371C79"
          },
          {
            "addr": "142371c7d",
            "instruction": "cmp r14, r15"
          },
          {
            "addr": "142371c80",
            "instruction": "jz short loc_142371CB4",
            "refs": [
              {
                "addr": "0x142371cb4",
                "name": "loc_142371CB4"
              }
            ]
          },
          {
            "addr": "142371c82",
            "instruction": "cmp byte ptr [rdi+r15+10h], 1",
            "label": "loc_142371C82"
          },
          {
            "addr": "142371c88",
            "instruction": "jnz short loc_142371C79",
            "refs": [
              {
                "addr": "0x142371c79",
                "name": "loc_142371C79"
              }
            ]
          },
          {
            "addr": "142371c8a",
            "instruction": "mov rdx, [rdi+r15+8]"
          },
          {
            "addr": "142371c8f",
            "instruction": "bt rdx, 37h ; '7'"
          },
          {
            "addr": "142371c94",
            "instruction": "jnb short loc_142371C70",
            "refs": [
              {
                "addr": "0x142371c70",
                "name": "loc_142371C70"
              }
            ]
          },
          {
            "addr": "142371c96",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142371c9d",
            "instruction": "and rdx, rbx"
          },
          {
            "addr": "142371ca0",
            "instruction": "add rdx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142371ca4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142371ca7",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "142371cab",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_142371CAB",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "142371cb1",
            "instruction": "nop"
          },
          {
            "addr": "142371cb2",
            "instruction": "jmp short loc_142371C70",
            "refs": [
              {
                "addr": "0x142371c70",
                "name": "loc_142371C70"
              }
            ]
          },
          {
            "addr": "142371cb4",
            "instruction": "mov rdi, [rbp+480h+var_3A8]",
            "label": "loc_142371CB4"
          },
          {
            "addr": "142371cbb",
            "instruction": "lea rax, [rbp+480h+var_398]",
            "label": "loc_142371CBB"
          },
          {
            "addr": "142371cc2",
            "instruction": "cmp rax, rdi"
          },
          {
            "addr": "142371cc5",
            "instruction": "jz short loc_142371CE4",
            "refs": [
              {
                "addr": "0x142371ce4",
                "name": "loc_142371CE4"
              }
            ]
          },
          {
            "addr": "142371cc7",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142371cce",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142371cd1",
            "instruction": "jz short loc_142371CE4",
            "refs": [
              {
                "addr": "0x142371ce4",
                "name": "loc_142371CE4"
              }
            ]
          },
          {
            "addr": "142371cd3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142371cd6",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "142371cda",
            "instruction": "mov rdx, rdi",
            "label": "loc_142371CDA"
          },
          {
            "addr": "142371cdd",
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
            "addr": "142371ce3",
            "instruction": "nop"
          },
          {
            "addr": "142371ce4",
            "instruction": "mov rdi, [rbp+480h+var_4B8]",
            "label": "loc_142371CE4"
          },
          {
            "addr": "142371ce8",
            "instruction": "mov r14d, dword ptr [rbp+480h+var_4B0]"
          },
          {
            "addr": "142371cec",
            "instruction": "test r14, r14"
          },
          {
            "addr": "142371cef",
            "instruction": "jz short loc_142371D48",
            "refs": [
              {
                "addr": "0x142371d48",
                "name": "loc_142371D48"
              }
            ]
          },
          {
            "addr": "142371cf1",
            "instruction": "shl r14, 5"
          },
          {
            "addr": "142371cf5",
            "instruction": "xor r15d, r15d"
          },
          {
            "addr": "142371cf8",
            "instruction": "jmp short loc_142371D12",
            "refs": [
              {
                "addr": "0x142371d12",
                "name": "loc_142371D12"
              }
            ]
          },
          {
            "addr": "142371d00",
            "instruction": "mov qword ptr [rdi+r15+8], 0",
            "label": "loc_142371D00"
          },
          {
            "addr": "142371d09",
            "instruction": "add r15, 20h ; ' '",
            "label": "loc_142371D09"
          },
          {
            "addr": "142371d0d",
            "instruction": "cmp r14, r15"
          },
          {
            "addr": "142371d10",
            "instruction": "jz short loc_142371D44",
            "refs": [
              {
                "addr": "0x142371d44",
                "name": "loc_142371D44"
              }
            ]
          },
          {
            "addr": "142371d12",
            "instruction": "cmp byte ptr [rdi+r15+10h], 1",
            "label": "loc_142371D12"
          },
          {
            "addr": "142371d18",
            "instruction": "jnz short loc_142371D09",
            "refs": [
              {
                "addr": "0x142371d09",
                "name": "loc_142371D09"
              }
            ]
          },
          {
            "addr": "142371d1a",
            "instruction": "mov rdx, [rdi+r15+8]"
          },
          {
            "addr": "142371d1f",
            "instruction": "bt rdx, 37h ; '7'"
          },
          {
            "addr": "142371d24",
            "instruction": "jnb short loc_142371D00",
            "refs": [
              {
                "addr": "0x142371d00",
                "name": "loc_142371D00"
              }
            ]
          },
          {
            "addr": "142371d26",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142371d2d",
            "instruction": "and rdx, rbx"
          },
          {
            "addr": "142371d30",
            "instruction": "add rdx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "142371d34",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142371d37",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "142371d3b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_142371D3B",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              },
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "142371d41",
            "instruction": "nop"
          },
          {
            "addr": "142371d42",
            "instruction": "jmp short loc_142371D00",
            "refs": [
              {
                "addr": "0x142371d00",
                "name": "loc_142371D00"
              }
            ]
          },
          {
            "addr": "142371d44",
            "instruction": "mov rdi, [rbp+480h+var_4B8]",
            "label": "loc_142371D44"
          },
          {
            "addr": "142371d48",
            "instruction": "lea rax, [rbp+480h+var_4A8]",
            "label": "loc_142371D48"
          },
          {
            "addr": "142371d4c",
            "instruction": "cmp rax, rdi"
          },
          {
            "addr": "142371d4f",
            "instruction": "jz short loc_142371D6E",
            "refs": [
              {
                "addr": "0x142371d6e",
                "name": "loc_142371D6E"
              }
            ]
          },
          {
            "addr": "142371d51",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "142371d58",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "142371d5b",
            "instruction": "jz short loc_142371D6E",
            "refs": [
              {
                "addr": "0x142371d6e",
                "name": "loc_142371D6E"
              }
            ]
          },
          {
            "addr": "142371d5d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "142371d60",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "142371d64",
            "instruction": "mov rdx, rdi",
            "label": "loc_142371D64"
          },
          {
            "addr": "142371d67",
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
            "addr": "142371d6d",
            "instruction": "nop"
          },
          {
            "addr": "142371d6e",
            "instruction": "mov rax, rsi",
            "label": "loc_142371D6E"
          },
          {
            "addr": "142371d71",
            "instruction": "add rsp, 4C8h"
          },
          {
            "addr": "142371d78",
            "instruction": "pop rbx"
          },
          {
            "addr": "142371d79",
            "instruction": "pop rdi"
          },
          {
            "addr": "142371d7a",
            "instruction": "pop rsi"
          },
          {
            "addr": "142371d7b",
            "instruction": "pop r12"
          },
          {
            "addr": "142371d7d",
            "instruction": "pop r13"
          },
          {
            "addr": "142371d7f",
            "instruction": "pop r14"
          },
          {
            "addr": "142371d81",
            "instruction": "pop r15"
          },
          {
            "addr": "142371d83",
            "instruction": "pop rbp"
          },
          {
            "addr": "142371d84",
            "instruction": "retn"
          },
          {
            "addr": "142371d85",
            "instruction": "mov [rsp+500h+Reserved], 0; Reserved",
            "label": "loc_142371D85",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "142371d8e",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "142371d90",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "142371d92",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "142371d95",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "142371d98",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "142371da0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142371DA0"
          },
          {
            "addr": "142371da5",
            "instruction": "push rbp"
          },
          {
            "addr": "142371da6",
            "instruction": "push r15"
          },
          {
            "addr": "142371da8",
            "instruction": "push r14"
          },
          {
            "addr": "142371daa",
            "instruction": "push r13"
          },
          {
            "addr": "142371dac",
            "instruction": "push r12"
          },
          {
            "addr": "142371dae",
            "instruction": "push rsi"
          },
          {
            "addr": "142371daf",
            "instruction": "push rdi"
          },
          {
            "addr": "142371db0",
            "instruction": "push rbx"
          },
          {
            "addr": "142371db1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142371db5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142371dbc",
            "instruction": "lea rcx, [rbp+480h+var_4D0]"
          },
          {
            "addr": "142371dc0",
            "instruction": "call sub_140B35C00",
            "refs": [
              {
                "addr": "0x140b35c00",
                "name": "sub_140B35C00"
              }
            ]
          },
          {
            "addr": "142371dc5",
            "instruction": "nop"
          },
          {
            "addr": "142371dc6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "142371dca",
            "instruction": "pop rbx"
          },
          {
            "addr": "142371dcb",
            "instruction": "pop rdi"
          },
          {
            "addr": "142371dcc",
            "instruction": "pop rsi"
          },
          {
            "addr": "142371dcd",
            "instruction": "pop r12"
          },
          {
            "addr": "142371dcf",
            "instruction": "pop r13"
          },
          {
            "addr": "142371dd1",
            "instruction": "pop r14"
          },
          {
            "addr": "142371dd3",
            "instruction": "pop r15"
          },
          {
            "addr": "142371dd5",
            "instruction": "pop rbp"
          },
          {
            "addr": "142371dd6",
            "instruction": "retn"
          },
          {
            "addr": "142371de0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142371DE0"
          },
          {
            "addr": "142371de5",
            "instruction": "push rbp"
          },
          {
            "addr": "142371de6",
            "instruction": "push r15"
          },
          {
            "addr": "142371de8",
            "instruction": "push r14"
          },
          {
            "addr": "142371dea",
            "instruction": "push r13"
          },
          {
            "addr": "142371dec",
            "instruction": "push r12"
          },
          {
            "addr": "142371dee",
            "instruction": "push rsi"
          },
          {
            "addr": "142371def",
            "instruction": "push rdi"
          },
          {
            "addr": "142371df0",
            "instruction": "push rbx"
          },
          {
            "addr": "142371df1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142371df5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142371dfc",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "142371e01",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "142371e10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142371E10"
          },
          {
            "addr": "142371e15",
            "instruction": "push rbp"
          },
          {
            "addr": "142371e16",
            "instruction": "push r15"
          },
          {
            "addr": "142371e18",
            "instruction": "push r14"
          },
          {
            "addr": "142371e1a",
            "instruction": "push r13"
          },
          {
            "addr": "142371e1c",
            "instruction": "push r12"
          },
          {
            "addr": "142371e1e",
            "instruction": "push rsi"
          },
          {
            "addr": "142371e1f",
            "instruction": "push rdi"
          },
          {
            "addr": "142371e20",
            "instruction": "push rbx"
          },
          {
            "addr": "142371e21",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142371e25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142371e2c",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "142371e31",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "142371e40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142371E40"
          },
          {
            "addr": "142371e45",
            "instruction": "push rbp"
          },
          {
            "addr": "142371e46",
            "instruction": "push r15"
          },
          {
            "addr": "142371e48",
            "instruction": "push r14"
          },
          {
            "addr": "142371e4a",
            "instruction": "push r13"
          },
          {
            "addr": "142371e4c",
            "instruction": "push r12"
          },
          {
            "addr": "142371e4e",
            "instruction": "push rsi"
          },
          {
            "addr": "142371e4f",
            "instruction": "push rdi"
          },
          {
            "addr": "142371e50",
            "instruction": "push rbx"
          },
          {
            "addr": "142371e51",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142371e55",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142371e5c",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "142371e61",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "142371e70",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142371E70"
          },
          {
            "addr": "142371e75",
            "instruction": "push rbp"
          },
          {
            "addr": "142371e76",
            "instruction": "push r15"
          },
          {
            "addr": "142371e78",
            "instruction": "push r14"
          },
          {
            "addr": "142371e7a",
            "instruction": "push r13"
          },
          {
            "addr": "142371e7c",
            "instruction": "push r12"
          },
          {
            "addr": "142371e7e",
            "instruction": "push rsi"
          },
          {
            "addr": "142371e7f",
            "instruction": "push rdi"
          },
          {
            "addr": "142371e80",
            "instruction": "push rbx"
          },
          {
            "addr": "142371e81",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142371e85",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142371e8c",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x148",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_4D0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x160",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4C0",
            "offset": "0x168",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4B8",
            "offset": "0x170",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x180",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A8",
            "offset": "0x280",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x288",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x290",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_218",
            "offset": "0x410",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_216",
            "offset": "0x412",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_210",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x420",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_200",
            "offset": "0x428",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x438",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x440",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x450",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x460",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_1B8",
            "offset": "0x470",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x480",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x488",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0x498",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x4a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_178",
            "offset": "0x4b0",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_168",
            "offset": "0x4c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0x4c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x4d0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_154",
            "offset": "0x4d4",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_150",
            "offset": "0x4d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0x4e0",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_140",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_120",
            "offset": "0x508",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_110",
            "offset": "0x518",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x528",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x530",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x540",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x548",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Block",
            "offset": "0x558",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_C0",
            "offset": "0x568",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x578",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_AC",
            "offset": "0x57c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A8",
            "offset": "0x580",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_A4",
            "offset": "0x584",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x590",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_90",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x5a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x5a8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x5b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_60",
            "offset": "0x5c8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_5C",
            "offset": "0x5cc",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x5d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x5d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0x5e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0x5e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x628",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x630",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x640",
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
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 352,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
