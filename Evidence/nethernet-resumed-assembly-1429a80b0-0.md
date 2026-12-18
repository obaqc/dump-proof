# NetherNet assembly 0x1429A80B0 offset 0

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429A80B0",
  "asm": {
    "name": "sub_1429A80B0",
    "start_ea": "0x1429a80b0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429a80b0",
        "instruction": "push rbp",
        "label": "sub_1429A80B0"
      },
      {
        "addr": "1429a80b1",
        "instruction": "push r15"
      },
      {
        "addr": "1429a80b3",
        "instruction": "push r14"
      },
      {
        "addr": "1429a80b5",
        "instruction": "push r13"
      },
      {
        "addr": "1429a80b7",
        "instruction": "push r12"
      },
      {
        "addr": "1429a80b9",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a80ba",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a80bb",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a80bc",
        "instruction": "sub rsp, 178h"
      },
      {
        "addr": "1429a80c3",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "1429a80cb",
        "instruction": "movaps [rbp+130h+var_50], xmm6"
      },
      {
        "addr": "1429a80d2",
        "instruction": "mov [rbp+130h+var_58], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "1429a80dd",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a80e0",
        "instruction": "mov [rbp+130h+var_70], rax"
      },
      {
        "addr": "1429a80e7",
        "instruction": "mov byte ptr [rax+350h], 0"
      },
      {
        "addr": "1429a80ee",
        "instruction": "call _Query_perf_frequency",
        "refs": [
          {
            "addr": "0x1500ca9b0",
            "name": "_Query_perf_frequency"
          }
        ]
      },
      {
        "addr": "1429a80f3",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "1429a80f6",
        "instruction": "call _Query_perf_counter",
        "refs": [
          {
            "addr": "0x1500ca9c0",
            "name": "_Query_perf_counter"
          }
        ]
      },
      {
        "addr": "1429a80fb",
        "instruction": "cmp rdi, 16E3600h"
      },
      {
        "addr": "1429a8102",
        "instruction": "jz short loc_1429A8116",
        "refs": [
          {
            "addr": "0x1429a8116",
            "name": "loc_1429A8116"
          }
        ]
      },
      {
        "addr": "1429a8104",
        "instruction": "cmp rdi, 989680h"
      },
      {
        "addr": "1429a810b",
        "instruction": "jnz short loc_1429A8172",
        "refs": [
          {
            "addr": "0x1429a8172",
            "name": "loc_1429A8172"
          }
        ]
      },
      {
        "addr": "1429a810d",
        "instruction": "imul rax, 64h ; 'd'"
      },
      {
        "addr": "1429a8111",
        "instruction": "jmp loc_1429A81B1",
        "refs": [
          {
            "addr": "0x1429a81b1",
            "name": "loc_1429A81B1"
          }
        ]
      },
      {
        "addr": "1429a8116",
        "instruction": "mov r9, 0B2F4FC0794908CF3h",
        "label": "loc_1429A8116"
      },
      {
        "addr": "1429a8120",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429a8123",
        "instruction": "imul r9"
      },
      {
        "addr": "1429a8126",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "1429a8129",
        "instruction": "add r8, rcx"
      },
      {
        "addr": "1429a812c",
        "instruction": "mov rax, r8"
      },
      {
        "addr": "1429a812f",
        "instruction": "shr rax, 3Fh"
      },
      {
        "addr": "1429a8133",
        "instruction": "sar r8, 18h"
      },
      {
        "addr": "1429a8137",
        "instruction": "add r8, rax"
      },
      {
        "addr": "1429a813a",
        "instruction": "imul rax, r8, 16E3600h"
      },
      {
        "addr": "1429a8141",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1429a8144",
        "instruction": "imul rcx, 3B9ACA00h"
      },
      {
        "addr": "1429a814b",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "1429a814e",
        "instruction": "imul r9"
      },
      {
        "addr": "1429a8151",
        "instruction": "imul rax, r8, 3B9ACA00h"
      },
      {
        "addr": "1429a8158",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "1429a815b",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "1429a815e",
        "instruction": "shr rcx, 3Fh"
      },
      {
        "addr": "1429a8162",
        "instruction": "sar rdx, 18h"
      },
      {
        "addr": "1429a8166",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "1429a8169",
        "instruction": "add rdx, rax"
      },
      {
        "addr": "1429a816c",
        "instruction": "mov [rbp+130h+var_C0], rdx"
      },
      {
        "addr": "1429a8170",
        "instruction": "jmp short loc_1429A81B5",
        "refs": [
          {
            "addr": "0x1429a81b5",
            "name": "loc_1429A81B5"
          }
        ]
      },
      {
        "addr": "1429a8172",
        "instruction": "mov rcx, rax",
        "label": "loc_1429A8172"
      },
      {
        "addr": "1429a8175",
        "instruction": "or rcx, rdi"
      },
      {
        "addr": "1429a8178",
        "instruction": "shr rcx, 20h"
      },
      {
        "addr": "1429a817c",
        "instruction": "jz short loc_1429A8185",
        "refs": [
          {
            "addr": "0x1429a8185",
            "name": "loc_1429A8185"
          }
        ]
      },
      {
        "addr": "1429a817e",
        "instruction": "cqo"
      },
      {
        "addr": "1429a8180",
        "instruction": "idiv rdi"
      },
      {
        "addr": "1429a8183",
        "instruction": "jmp short loc_1429A8189",
        "refs": [
          {
            "addr": "0x1429a8189",
            "name": "loc_1429A8189"
          }
        ]
      },
      {
        "addr": "1429a8185",
        "instruction": "xor edx, edx",
        "label": "loc_1429A8185"
      },
      {
        "addr": "1429a8187",
        "instruction": "div edi"
      },
      {
        "addr": "1429a8189",
        "instruction": "imul rcx, rax, 3B9ACA00h",
        "label": "loc_1429A8189"
      },
      {
        "addr": "1429a8190",
        "instruction": "imul rax, rdx, 3B9ACA00h"
      },
      {
        "addr": "1429a8197",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429a819a",
        "instruction": "or rdx, rdi"
      },
      {
        "addr": "1429a819d",
        "instruction": "shr rdx, 20h"
      },
      {
        "addr": "1429a81a1",
        "instruction": "jz short loc_1429A81AA",
        "refs": [
          {
            "addr": "0x1429a81aa",
            "name": "loc_1429A81AA"
          }
        ]
      },
      {
        "addr": "1429a81a3",
        "instruction": "cqo"
      },
      {
        "addr": "1429a81a5",
        "instruction": "idiv rdi"
      },
      {
        "addr": "1429a81a8",
        "instruction": "jmp short loc_1429A81AE",
        "refs": [
          {
            "addr": "0x1429a81ae",
            "name": "loc_1429A81AE"
          }
        ]
      },
      {
        "addr": "1429a81aa",
        "instruction": "xor edx, edx",
        "label": "loc_1429A81AA"
      },
      {
        "addr": "1429a81ac",
        "instruction": "div edi"
      },
      {
        "addr": "1429a81ae",
        "instruction": "add rax, rcx",
        "label": "loc_1429A81AE"
      },
      {
        "addr": "1429a81b1",
        "instruction": "mov [rbp+130h+var_C0], rax",
        "label": "loc_1429A81B1"
      },
      {
        "addr": "1429a81b5",
        "instruction": "mov rcx, [rbp+130h+var_70]",
        "label": "loc_1429A81B5"
      },
      {
        "addr": "1429a81bc",
        "instruction": "lea rax, [rcx+318h]"
      },
      {
        "addr": "1429a81c3",
        "instruction": "mov [rbp+130h+var_D0], rax"
      },
      {
        "addr": "1429a81c7",
        "instruction": "xorps xmm6, xmm6"
      },
      {
        "addr": "1429a81ca",
        "instruction": "movaps [rbp+130h+var_90], xmm6"
      },
      {
        "addr": "1429a81d1",
        "instruction": "movaps [rbp+130h+var_A0], xmm6"
      },
      {
        "addr": "1429a81d8",
        "instruction": "movaps [rbp+130h+var_B0], xmm6"
      },
      {
        "addr": "1429a81df",
        "instruction": "mov rax, [rcx+318h]"
      },
      {
        "addr": "1429a81e6",
        "instruction": "mov r12, [rax]"
      },
      {
        "addr": "1429a81e9",
        "instruction": "jmp short loc_1429A821F",
        "refs": [
          {
            "addr": "0x1429a821f",
            "name": "loc_1429A821F"
          }
        ]
      },
      {
        "addr": "1429a81eb",
        "instruction": "mov rdi, rax",
        "label": "loc_1429A81EB"
      },
      {
        "addr": "1429a81ee",
        "instruction": "xchg ax, ax"
      },
      {
        "addr": "1429a81f0",
        "instruction": "mov rcx, [rbp+130h+var_D0]",
        "label": "loc_1429A81F0"
      },
      {
        "addr": "1429a81f4",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "1429a81f7",
        "instruction": "call sub_140B5D600",
        "refs": [
          {
            "addr": "0x140b5d600",
            "name": "sub_140B5D600"
          }
        ]
      },
      {
        "addr": "1429a81fc",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "1429a81ff",
        "instruction": "lea rcx, [rax+28h]"
      },
      {
        "addr": "1429a8203",
        "instruction": "call sub_142968710",
        "refs": [
          {
            "addr": "0x142968710",
            "name": "sub_142968710"
          }
        ]
      },
      {
        "addr": "1429a8208",
        "instruction": "mov edx, 100h"
      },
      {
        "addr": "1429a820d",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429a8210",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429a8215",
        "instruction": "mov rax, [rbp+130h+var_D0]",
        "label": "loc_1429A8215"
      },
      {
        "addr": "1429a8219",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "1429a821c",
        "instruction": "mov r12, rdi"
      },
      {
        "addr": "1429a821f",
        "instruction": "lea rcx, [rbp+130h+var_120+8]",
        "label": "loc_1429A821F"
      },
      {
        "addr": "1429a8223",
        "instruction": "cmp r12, rax"
      },
      {
        "addr": "1429a8226",
        "instruction": "jz loc_1429A88F3",
        "refs": [
          {
            "addr": "0x1429a88f3",
            "name": "loc_1429A88F3"
          }
        ]
      },
      {
        "addr": "1429a822c",
        "instruction": "mov rax, [rbp+130h+var_C0]"
      },
      {
        "addr": "1429a8230",
        "instruction": "cmp rax, [r12+0E8h]"
      },
      {
        "addr": "1429a8238",
        "instruction": "jge short loc_1429A8280",
        "refs": [
          {
            "addr": "0x1429a8280",
            "name": "loc_1429A8280"
          }
        ]
      },
      {
        "addr": "1429a823a",
        "instruction": "cmp rax, [r12+0F0h]"
      },
      {
        "addr": "1429a8242",
        "instruction": "jl loc_1429A873F",
        "refs": [
          {
            "addr": "0x1429a873f",
            "name": "loc_1429A873F"
          }
        ]
      },
      {
        "addr": "1429a8248",
        "instruction": "lea rbx, [r12+78h]"
      },
      {
        "addr": "1429a824d",
        "instruction": "mov rdi, qword ptr [rbp+130h+var_B0+8]"
      },
      {
        "addr": "1429a8254",
        "instruction": "cmp rdi, qword ptr [rbp+130h+var_A0]"
      },
      {
        "addr": "1429a825b",
        "instruction": "jz loc_1429A83F1",
        "refs": [
          {
            "addr": "0x1429a83f1",
            "name": "loc_1429A83F1"
          }
        ]
      },
      {
        "addr": "1429a8261",
        "instruction": "mov rcx, rdi",
        "label": "loc_1429A8261"
      },
      {
        "addr": "1429a8264",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "1429a8267",
        "instruction": "call sub_14299F890",
        "refs": [
          {
            "addr": "0x14299f890",
            "name": "sub_14299F890"
          }
        ]
      },
      {
        "addr": "1429a826c",
        "instruction": "nop"
      },
      {
        "addr": "1429a826d",
        "instruction": "add qword ptr [rbp+130h+var_B0+8], 70h ; 'p'"
      },
      {
        "addr": "1429a8275",
        "instruction": "jmp loc_1429A870A",
        "refs": [
          {
            "addr": "0x1429a870a",
            "name": "loc_1429A870A"
          }
        ]
      },
      {
        "addr": "1429a8280",
        "instruction": "mov rax, [r12+38h]",
        "label": "loc_1429A8280"
      },
      {
        "addr": "1429a8285",
        "instruction": "mov qword ptr [rbp+130h+var_120], rax"
      },
      {
        "addr": "1429a8289",
        "instruction": "movups xmm0, xmmword ptr [r12+28h]"
      },
      {
        "addr": "1429a828f",
        "instruction": "movaps [rbp+130h+var_130], xmm0"
      },
      {
        "addr": "1429a8293",
        "instruction": "mov rax, [r12+50h]"
      },
      {
        "addr": "1429a8298",
        "instruction": "mov [rcx+10h], rax"
      },
      {
        "addr": "1429a829c",
        "instruction": "movups xmm0, xmmword ptr [r12+40h]"
      },
      {
        "addr": "1429a82a2",
        "instruction": "movups xmmword ptr [rcx], xmm0"
      },
      {
        "addr": "1429a82a5",
        "instruction": "movups xmm0, xmmword ptr [r12+58h]"
      },
      {
        "addr": "1429a82ab",
        "instruction": "movups xmm1, xmmword ptr [r12+68h]"
      },
      {
        "addr": "1429a82b1",
        "instruction": "movups xmmword ptr [rcx+28h], xmm1"
      },
      {
        "addr": "1429a82b5",
        "instruction": "movups xmmword ptr [rcx+18h], xmm0"
      },
      {
        "addr": "1429a82b9",
        "instruction": "mov qword ptr [r12+68h], 0"
      },
      {
        "addr": "1429a82c2",
        "instruction": "mov qword ptr [r12+70h], 0Fh"
      },
      {
        "addr": "1429a82cb",
        "instruction": "mov byte ptr [r12+58h], 0"
      },
      {
        "addr": "1429a82d1",
        "instruction": "mov [rbp+130h+var_E0], 8Ah"
      },
      {
        "addr": "1429a82d8",
        "instruction": "lea rax, off_1502723F0",
        "refs": [
          {
            "addr": "0x1502723f0",
            "name": "off_1502723F0"
          }
        ]
      },
      {
        "addr": "1429a82df",
        "instruction": "mov [rbp+130h+var_D8], rax"
      },
      {
        "addr": "1429a82e3",
        "instruction": "mov rdx, qword ptr [rbp+130h+var_90]"
      },
      {
        "addr": "1429a82ea",
        "instruction": "cmp rdx, qword ptr [rbp+130h+var_90+8]"
      },
      {
        "addr": "1429a82f1",
        "instruction": "jz short loc_1429A832C",
        "refs": [
          {
            "addr": "0x1429a832c",
            "name": "loc_1429A832C"
          }
        ]
      },
      {
        "addr": "1429a82f3",
        "instruction": "movaps xmm0, [rbp+130h+var_130]"
      },
      {
        "addr": "1429a82f7",
        "instruction": "movaps xmm1, [rbp+130h+var_120]"
      },
      {
        "addr": "1429a82fb",
        "instruction": "movaps xmm2, [rbp+130h+var_110]"
      },
      {
        "addr": "1429a82ff",
        "instruction": "movups xmmword ptr [rdx+20h], xmm2"
      },
      {
        "addr": "1429a8303",
        "instruction": "movups xmmword ptr [rdx+10h], xmm1"
      },
      {
        "addr": "1429a8307",
        "instruction": "movups xmmword ptr [rdx], xmm0"
      },
      {
        "addr": "1429a830a",
        "instruction": "movups xmm0, xmmword ptr [rcx+18h]"
      },
      {
        "addr": "1429a830e",
        "instruction": "movups xmm1, xmmword ptr [rcx+28h]"
      },
      {
        "addr": "1429a8312",
        "instruction": "movups xmmword ptr [rdx+40h], xmm1"
      },
      {
        "addr": "1429a8316",
        "instruction": "movups xmmword ptr [rdx+30h], xmm0"
      },
      {
        "addr": "1429a831a",
        "instruction": "movups xmm0, xmmword ptr [rcx+38h]"
      },
      {
        "addr": "1429a831e",
        "instruction": "movups xmmword ptr [rdx+50h], xmm0"
      },
      {
        "addr": "1429a8322",
        "instruction": "add qword ptr [rbp+130h+var_90], 60h ; '`'"
      },
      {
        "addr": "1429a832a",
        "instruction": "jmp short loc_1429A8380",
        "refs": [
          {
            "addr": "0x1429a8380",
            "name": "loc_1429A8380"
          }
        ]
      },
      {
        "addr": "1429a832c",
        "instruction": "lea rcx, [rbp+130h+var_A0+8]",
        "label": "loc_1429A832C"
      },
      {
        "addr": "1429a8333",
        "instruction": "mov r8, rbp"
      },
      {
        "addr": "1429a8336",
        "instruction": "call sub_14299F470",
        "refs": [
          {
            "addr": "0x14299f470",
            "name": "sub_14299F470"
          }
        ]
      },
      {
        "addr": "1429a833b",
        "instruction": "nop"
      },
      {
        "addr": "1429a833c",
        "instruction": "mov rax, [rbp+130h+var_E8]"
      },
      {
        "addr": "1429a8340",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429a8344",
        "instruction": "jb short loc_1429A8380",
        "refs": [
          {
            "addr": "0x1429a8380",
            "name": "loc_1429A8380"
          }
        ]
      },
      {
        "addr": "1429a8346",
        "instruction": "mov rcx, qword ptr [rbp+130h+var_100]"
      },
      {
        "addr": "1429a834a",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1429a834e",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429a8355",
        "instruction": "jb short loc_1429A8376",
        "refs": [
          {
            "addr": "0x1429a8376",
            "name": "loc_1429A8376"
          }
        ]
      },
      {
        "addr": "1429a8357",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "1429a835b",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429a835f",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "1429a8362",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429a8366",
        "instruction": "jnb loc_1429A8A22",
        "refs": [
          {
            "addr": "0x1429a8a22",
            "name": "loc_1429A8A22"
          }
        ]
      },
      {
        "addr": "1429a836c",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "1429a8370",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429a8373",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1429a8376",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429A8376",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429a837b",
        "instruction": "nop dword ptr [rax+rax+00h]"
      },
      {
        "addr": "1429a8380",
        "instruction": "mov rax, [r12+88h]",
        "label": "loc_1429A8380"
      },
      {
        "addr": "1429a8388",
        "instruction": "mov rcx, [rbp+130h+var_70]"
      },
      {
        "addr": "1429a838f",
        "instruction": "sub [rcx+338h], rax"
      },
      {
        "addr": "1429a8396",
        "instruction": "mov rax, [r12+10h]"
      },
      {
        "addr": "1429a839b",
        "instruction": "cmp byte ptr [rax+19h], 0"
      },
      {
        "addr": "1429a839f",
        "instruction": "jz short loc_1429A83E0",
        "refs": [
          {
            "addr": "0x1429a83e0",
            "name": "loc_1429A83E0"
          }
        ]
      },
      {
        "addr": "1429a83a1",
        "instruction": "mov rdi, [r12+8]"
      },
      {
        "addr": "1429a83a6",
        "instruction": "cmp byte ptr [rdi+19h], 0"
      },
      {
        "addr": "1429a83aa",
        "instruction": "jnz loc_1429A81F0",
        "refs": [
          {
            "addr": "0x1429a81f0",
            "name": "loc_1429A81F0"
          }
        ]
      },
      {
        "addr": "1429a83b0",
        "instruction": "mov rax, r12"
      },
      {
        "addr": "1429a83b3",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429a83c0",
        "instruction": "mov rcx, rax",
        "label": "loc_1429A83C0"
      },
      {
        "addr": "1429a83c3",
        "instruction": "mov rax, rdi"
      },
      {
        "addr": "1429a83c6",
        "instruction": "cmp rcx, [rdi+10h]"
      },
      {
        "addr": "1429a83ca",
        "instruction": "jnz loc_1429A81EB",
        "refs": [
          {
            "addr": "0x1429a81eb",
            "name": "loc_1429A81EB"
          }
        ]
      },
      {
        "addr": "1429a83d0",
        "instruction": "mov rdi, [rax+8]"
      },
      {
        "addr": "1429a83d4",
        "instruction": "cmp byte ptr [rdi+19h], 0"
      },
      {
        "addr": "1429a83d8",
        "instruction": "jz short loc_1429A83C0",
        "refs": [
          {
            "addr": "0x1429a83c0",
            "name": "loc_1429A83C0"
          }
        ]
      },
      {
        "addr": "1429a83da",
        "instruction": "jmp loc_1429A81F0",
        "refs": [
          {
            "addr": "0x1429a81f0",
            "name": "loc_1429A81F0"
          }
        ]
      },
      {
        "addr": "1429a83e0",
        "instruction": "mov rdi, rax",
        "label": "loc_1429A83E0"
      },
      {
        "addr": "1429a83e3",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "1429a83e6",
        "instruction": "cmp byte ptr [rax+19h], 0"
      },
      {
        "addr": "1429a83ea",
        "instruction": "jz short loc_1429A83E0",
        "refs": [
          {
            "addr": "0x1429a83e0",
            "name": "loc_1429A83E0"
          }
        ]
      },
      {
        "addr": "1429a83ec",
        "instruction": "jmp loc_1429A81F0",
        "refs": [
          {
            "addr": "0x1429a81f0",
            "name": "loc_1429A81F0"
          }
        ]
      },
      {
        "addr": "1429a83f1",
        "instruction": "mov rsi, rdi",
        "label": "loc_1429A83F1"
      },
      {
        "addr": "1429a83f4",
        "instruction": "sub rsi, qword ptr [rbp+130h+var_B0]"
      },
      {
        "addr": "1429a83fb",
        "instruction": "mov rax, rsi"
      },
      {
        "addr": "1429a83fe",
        "instruction": "sar rax, 4"
      },
      {
        "addr": "1429a8402",
        "instruction": "mov rcx, 6DB6DB6DB6DB6DB7h"
      },
      {
        "addr": "1429a840c",
        "instruction": "imul rax, rcx"
      },
      {
        "addr": "1429a8410",
        "instruction": "lea r8, [rax+1]"
      },
      {
        "addr": "1429a8414",
        "instruction": "mov r15, rax"
      },
      {
        "addr": "1429a8417",
        "instruction": "shr r15, 1"
      },
      {
        "addr": "1429a841a",
        "instruction": "mov rdx, 249249249249249h"
      },
      {
        "addr": "1429a8424",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "1429a8427",
        "instruction": "sub rcx, r15"
      },
      {
        "addr": "1429a842a",
        "instruction": "add r15, rax"
      },
      {
        "addr": "1429a842d",
        "instruction": "cmp r15, r8"
      },
      {
        "addr": "1429a8430",
        "instruction": "mov [rbp+130h+var_148], r8"
      },
      {
        "addr": "1429a8434",
        "instruction": "cmovbe r15, r8"
      },
      {
        "addr": "1429a8438",
        "instruction": "cmp rax, rcx"
      },
      {
        "addr": "1429a843b",
        "instruction": "cmova r15, rdx"
      },
      {
        "addr": "1429a843f",
        "instruction": "mov rax, 24924924924924Ah"
      },
      {
        "addr": "1429a8449",
        "instruction": "cmp r15, rax"
      },
      {
        "addr": "1429a844c",
        "instruction": "jnb loc_1429A8B79",
        "refs": [
          {
            "addr": "0x1429a8b79",
            "name": "loc_1429A8B79"
          }
        ]
      },
      {
        "addr": "1429a8452",
        "instruction": "imul rax, r15, 70h ; 'p'"
      },
      {
        "addr": "1429a8456",
        "instruction": "mov [rbp+130h+var_B8], rax"
      },
      {
        "addr": "1429a845a",
        "instruction": "test r15, r15"
      },
      {
        "addr": "1429a845d",
        "instruction": "jz loc_1429A84E4",
        "refs": [
          {
            "addr": "0x1429a84e4",
            "name": "loc_1429A84E4"
          }
        ]
      },
      {
        "addr": "1429a8463",
        "instruction": "cmp r15, 25h ; '%'"
      },
      {
        "addr": "1429a8467",
        "instruction": "jb short loc_1429A84B9",
        "refs": [
          {
            "addr": "0x1429a84b9",
            "name": "loc_1429A84B9"
          }
        ]
      },
      {
        "addr": "1429a8469",
        "instruction": "mov rax, 249249249249249h"
      },
      {
        "addr": "1429a8473",
        "instruction": "cmp r15, rax"
      },
      {
        "addr": "1429a8476",
        "instruction": "jz loc_1429A8B7F",
        "refs": [
          {
            "addr": "0x1429a8b7f",
            "name": "loc_1429A8B7F"
          }
        ]
      },
      {
        "addr": "1429a847c",
        "instruction": "mov rax, [rbp+130h+var_B8]"
      },
      {
        "addr": "1429a8480",
        "instruction": "lea rdx, [rax+27h]"
      },
      {
        "addr": "1429a8484",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429a848b",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a848e",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429a8492",
        "instruction": "mov r13, rdx",
        "label": "loc_1429A8492"
      },
      {
        "addr": "1429a8495",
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
        "addr": "1429a849b",
        "instruction": "nop"
      },
      {
        "addr": "1429a849c",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "1429a849f",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429a84a2",
        "instruction": "jz loc_1429A88E5",
        "refs": [
          {
            "addr": "0x1429a88e5",
            "name": "loc_1429A88E5"
          }
        ]
      },
      {
        "addr": "1429a84a8",
        "instruction": "mov rax, r14",
        "label": "loc_1429A84A8"
      },
      {
        "addr": "1429a84ab",
        "instruction": "add r14, 27h ; '''"
      },
      {
        "addr": "1429a84af",
        "instruction": "and r14, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "1429a84b3",
        "instruction": "mov [r14-8], rax"
      },
      {
        "addr": "1429a84b7",
        "instruction": "jmp short loc_1429A84E7",
        "refs": [
          {
            "addr": "0x1429a84e7",
            "name": "loc_1429A84E7"
          }
        ]
      },
      {
        "addr": "1429a84b9",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "label": "loc_1429A84B9",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429a84c0",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a84c3",
        "instruction": "mov rax, [rax+8]"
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
        "name": "var_188",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_178",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_170",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_168",
        "offset": "0xa0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_160",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_150",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_148",
        "offset": "0xc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_138",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_130",
        "offset": "0xd8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0xe8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_110",
        "offset": "0xf8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_100",
        "offset": "0x108",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x128",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x130",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x138",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Src",
        "offset": "0x140",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_C0",
        "offset": "0x148",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x150",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x168",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_90",
        "offset": "0x178",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_78",
        "offset": "0x190",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x198",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x1a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x1a8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x1b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x208",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x210",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x220",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64 *"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 886,
  "cursor": {
    "next": 240
  }
}
```
