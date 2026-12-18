# NetherNet assembly 0x142970920 offset 720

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
        "addr": "14297173a",
        "instruction": "mov [rdi+200h], rax",
        "label": "loc_14297173A"
      },
      {
        "addr": "142971741",
        "instruction": "mov rax, [rbp+370h+var_50]"
      },
      {
        "addr": "142971748",
        "instruction": "mov qword ptr [rbp+370h+var_260], rax"
      },
      {
        "addr": "14297174f",
        "instruction": "mov rax, [rbp+370h+var_268]"
      },
      {
        "addr": "142971756",
        "instruction": "mov qword ptr [rbp+370h+var_260+8], rax"
      },
      {
        "addr": "14297175d",
        "instruction": "mov byte ptr [rbp+370h+var_250], 1"
      },
      {
        "addr": "142971764",
        "instruction": "mov eax, dword ptr [rbp+370h+var_80]"
      },
      {
        "addr": "14297176a",
        "instruction": "mov ecx, dword ptr [rbp+370h+var_80+3]"
      },
      {
        "addr": "142971770",
        "instruction": "mov dword ptr [rbp+370h+var_250+1], eax"
      },
      {
        "addr": "142971776",
        "instruction": "mov dword ptr [rbp+370h+var_250+4], ecx"
      },
      {
        "addr": "14297177c",
        "instruction": "mov rax, [rbp+370h+var_78]"
      },
      {
        "addr": "142971783",
        "instruction": "mov qword ptr [rbp+370h+var_250+8], rax"
      },
      {
        "addr": "14297178a",
        "instruction": "mov rax, [rbp+370h+var_270]"
      },
      {
        "addr": "142971791",
        "instruction": "mov qword ptr [rbp+370h+var_240], rax"
      },
      {
        "addr": "142971798",
        "instruction": "mov byte ptr [rbp+370h+var_240+8], 1"
      },
      {
        "addr": "14297179f",
        "instruction": "mov eax, dword ptr [rbp+370h+var_88]"
      },
      {
        "addr": "1429717a5",
        "instruction": "mov ecx, dword ptr [rbp+370h+var_88+3]"
      },
      {
        "addr": "1429717ab",
        "instruction": "mov dword ptr [rbp+370h+var_240+9], eax"
      },
      {
        "addr": "1429717b1",
        "instruction": "mov dword ptr [rbp+370h+var_240+0Ch], ecx"
      },
      {
        "addr": "1429717b7",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429717ba",
        "instruction": "movups [rbp+370h+var_230], xmm0"
      },
      {
        "addr": "1429717c1",
        "instruction": "movups [rbp+370h+var_220], xmm0"
      },
      {
        "addr": "1429717c8",
        "instruction": "mov r15, qword ptr [rbp+370h+var_128]"
      },
      {
        "addr": "1429717cf",
        "instruction": "cmp qword ptr [rbp+370h+var_128+8], 10h"
      },
      {
        "addr": "1429717d7",
        "instruction": "lea rcx, [rbp+370h+Src]"
      },
      {
        "addr": "1429717de",
        "instruction": "jb short loc_1429717E7",
        "refs": [
          {
            "addr": "0x1429717e7",
            "name": "loc_1429717E7"
          }
        ]
      },
      {
        "addr": "1429717e0",
        "instruction": "mov rcx, qword ptr [rbp+370h+Src]"
      },
      {
        "addr": "1429717e7",
        "instruction": "test r15, r15",
        "label": "loc_1429717E7"
      },
      {
        "addr": "1429717ea",
        "instruction": "js loc_14297218A",
        "refs": [
          {
            "addr": "0x14297218a",
            "name": "loc_14297218A"
          }
        ]
      },
      {
        "addr": "1429717f0",
        "instruction": "lea rax, [rbp+370h+var_230]"
      },
      {
        "addr": "1429717f7",
        "instruction": "cmp r15, 0Fh"
      },
      {
        "addr": "1429717fb",
        "instruction": "ja short loc_14297181A",
        "refs": [
          {
            "addr": "0x14297181a",
            "name": "loc_14297181A"
          }
        ]
      },
      {
        "addr": "1429717fd",
        "instruction": "mov qword ptr [rbp+370h+var_220], r15"
      },
      {
        "addr": "142971804",
        "instruction": "mov qword ptr [rbp+370h+var_220+8], 0Fh"
      },
      {
        "addr": "14297180f",
        "instruction": "movups xmm0, xmmword ptr [rcx]"
      },
      {
        "addr": "142971812",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "142971815",
        "instruction": "jmp loc_1429718BD",
        "refs": [
          {
            "addr": "0x1429718bd",
            "name": "loc_1429718BD"
          }
        ]
      },
      {
        "addr": "14297181a",
        "instruction": "mov [rbp+370h+var_50], rcx",
        "label": "loc_14297181A"
      },
      {
        "addr": "142971821",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "142971824",
        "instruction": "or rdx, 0Fh"
      },
      {
        "addr": "142971828",
        "instruction": "cmp rdx, 17h"
      },
      {
        "addr": "14297182c",
        "instruction": "mov r14d, 16h"
      },
      {
        "addr": "142971832",
        "instruction": "cmovnb r14, rdx"
      },
      {
        "addr": "142971836",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "14297183d",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142971840",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142971844",
        "instruction": "cmp rdx, 0FFFh"
      },
      {
        "addr": "14297184b",
        "instruction": "jb short loc_142971875",
        "refs": [
          {
            "addr": "0x142971875",
            "name": "loc_142971875"
          }
        ]
      },
      {
        "addr": "14297184d",
        "instruction": "lea rdx, [r14+28h]"
      },
      {
        "addr": "142971851",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "label": "loc_142971851",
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
        "addr": "142971857",
        "instruction": "nop"
      },
      {
        "addr": "142971858",
        "instruction": "mov r13, rax"
      },
      {
        "addr": "14297185b",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297185e",
        "instruction": "jz loc_1429720F4",
        "refs": [
          {
            "addr": "0x1429720f4",
            "name": "loc_1429720F4"
          }
        ]
      },
      {
        "addr": "142971864",
        "instruction": "mov rax, r13",
        "label": "loc_142971864"
      },
      {
        "addr": "142971867",
        "instruction": "add r13, 27h ; '''"
      },
      {
        "addr": "14297186b",
        "instruction": "and r13, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "14297186f",
        "instruction": "mov [r13-8], rax"
      },
      {
        "addr": "142971873",
        "instruction": "jmp short loc_14297188C",
        "refs": [
          {
            "addr": "0x14297188c",
            "name": "loc_14297188C"
          }
        ]
      },
      {
        "addr": "142971875",
        "instruction": "lea rdx, [r14+1]",
        "label": "loc_142971875"
      },
      {
        "addr": "142971879",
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
        "addr": "14297187f",
        "instruction": "nop"
      },
      {
        "addr": "142971880",
        "instruction": "mov r13, rax",
        "label": "loc_142971880"
      },
      {
        "addr": "142971883",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142971886",
        "instruction": "jz loc_142972103",
        "refs": [
          {
            "addr": "0x142972103",
            "name": "loc_142972103"
          }
        ]
      },
      {
        "addr": "14297188c",
        "instruction": "mov qword ptr [rbp+370h+var_230], r13",
        "label": "loc_14297188C"
      },
      {
        "addr": "142971893",
        "instruction": "mov qword ptr [rbp+370h+var_220], r15"
      },
      {
        "addr": "14297189a",
        "instruction": "mov qword ptr [rbp+370h+var_220+8], r14"
      },
      {
        "addr": "1429718a1",
        "instruction": "inc r15"
      },
      {
        "addr": "1429718a4",
        "instruction": "mov rcx, r13; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429718a7",
        "instruction": "mov rdx, [rbp+370h+var_50]; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429718ae",
        "instruction": "mov r8, r15; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "1429718b1",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "1429718b6",
        "instruction": "mov r13, qword ptr [rbp+370h+var_100]"
      },
      {
        "addr": "1429718bd",
        "instruction": "xorps xmm0, xmm0",
        "label": "loc_1429718BD"
      },
      {
        "addr": "1429718c0",
        "instruction": "movups xmmword ptr [rbp+170h], xmm0"
      },
      {
        "addr": "1429718c7",
        "instruction": "movups [rbp+370h+var_210], xmm0"
      },
      {
        "addr": "1429718ce",
        "instruction": "cmp qword ptr [rbp+370h+var_100+8], 10h"
      },
      {
        "addr": "1429718d6",
        "instruction": "mov r15, [rbp+370h+var_2D8]"
      },
      {
        "addr": "1429718dd",
        "instruction": "jb short loc_1429718E8",
        "refs": [
          {
            "addr": "0x1429718e8",
            "name": "loc_1429718E8"
          }
        ]
      },
      {
        "addr": "1429718df",
        "instruction": "mov rcx, [rbp+370h+var_110]"
      },
      {
        "addr": "1429718e6",
        "instruction": "jmp short loc_1429718EF",
        "refs": [
          {
            "addr": "0x1429718ef",
            "name": "loc_1429718EF"
          }
        ]
      },
      {
        "addr": "1429718e8",
        "instruction": "lea rcx, [rbp+370h+var_110]",
        "label": "loc_1429718E8"
      },
      {
        "addr": "1429718ef",
        "instruction": "test r13, r13",
        "label": "loc_1429718EF"
      },
      {
        "addr": "1429718f2",
        "instruction": "js loc_142972190",
        "refs": [
          {
            "addr": "0x142972190",
            "name": "loc_142972190"
          }
        ]
      },
      {
        "addr": "1429718f8",
        "instruction": "lea rax, [rbp+370h+var_210]"
      },
      {
        "addr": "1429718ff",
        "instruction": "cmp r13, 0Fh"
      },
      {
        "addr": "142971903",
        "instruction": "ja short loc_142971922",
        "refs": [
          {
            "addr": "0x142971922",
            "name": "loc_142971922"
          }
        ]
      },
      {
        "addr": "142971905",
        "instruction": "mov [rbp+170h], r13"
      },
      {
        "addr": "14297190c",
        "instruction": "mov [rbp+370h+var_1F8], 0Fh"
      },
      {
        "addr": "142971917",
        "instruction": "movups xmm0, xmmword ptr [rcx]"
      },
      {
        "addr": "14297191a",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "14297191d",
        "instruction": "jmp loc_1429719DA",
        "refs": [
          {
            "addr": "0x1429719da",
            "name": "loc_1429719DA"
          }
        ]
      },
      {
        "addr": "142971922",
        "instruction": "mov r12, rcx",
        "label": "loc_142971922"
      },
      {
        "addr": "142971925",
        "instruction": "mov rdx, r13"
      },
      {
        "addr": "142971928",
        "instruction": "or rdx, 0Fh"
      },
      {
        "addr": "14297192c",
        "instruction": "cmp rdx, 17h"
      },
      {
        "addr": "142971930",
        "instruction": "mov r14d, 16h"
      },
      {
        "addr": "142971936",
        "instruction": "cmovnb r14, rdx"
      },
      {
        "addr": "14297193a",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142971941",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142971944",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142971948",
        "instruction": "cmp rdx, 0FFFh"
      },
      {
        "addr": "14297194f",
        "instruction": "jb short loc_142971984",
        "refs": [
          {
            "addr": "0x142971984",
            "name": "loc_142971984"
          }
        ]
      },
      {
        "addr": "142971951",
        "instruction": "lea rdx, [r14+28h]"
      },
      {
        "addr": "142971955",
        "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "14297195c",
        "instruction": "mov [rbp+370h+var_41], 1"
      },
      {
        "addr": "142971963",
        "instruction": "call r8 ; _guard_dispatch_icall_nop",
        "label": "loc_142971963",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          }
        ]
      },
      {
        "addr": "142971966",
        "instruction": "nop"
      },
      {
        "addr": "142971967",
        "instruction": "mov r15, rax"
      },
      {
        "addr": "14297196a",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297196d",
        "instruction": "jz loc_142972115",
        "refs": [
          {
            "addr": "0x142972115",
            "name": "loc_142972115"
          }
        ]
      },
      {
        "addr": "142971973",
        "instruction": "mov rax, r15",
        "label": "loc_142971973"
      },
      {
        "addr": "142971976",
        "instruction": "add r15, 27h ; '''"
      },
      {
        "addr": "14297197a",
        "instruction": "and r15, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "14297197e",
        "instruction": "mov [r15-8], rax"
      },
      {
        "addr": "142971982",
        "instruction": "jmp short loc_1429719A6",
        "refs": [
          {
            "addr": "0x1429719a6",
            "name": "loc_1429719A6"
          }
        ]
      },
      {
        "addr": "142971984",
        "instruction": "lea rdx, [r14+1]",
        "label": "loc_142971984"
      },
      {
        "addr": "142971988",
        "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "14297198f",
        "instruction": "mov [rbp+370h+var_41], 1"
      },
      {
        "addr": "142971996",
        "instruction": "call r8 ; _guard_dispatch_icall_nop",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          }
        ]
      },
      {
        "addr": "142971999",
        "instruction": "nop"
      },
      {
        "addr": "14297199a",
        "instruction": "mov r15, rax",
        "label": "loc_14297199A"
      },
      {
        "addr": "14297199d",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429719a0",
        "instruction": "jz loc_14297212B",
        "refs": [
          {
            "addr": "0x14297212b",
            "name": "loc_14297212B"
          }
        ]
      },
      {
        "addr": "1429719a6",
        "instruction": "mov qword ptr [rbp+370h+var_210], r15",
        "label": "loc_1429719A6"
      },
      {
        "addr": "1429719ad",
        "instruction": "mov [rbp+170h], r13"
      },
      {
        "addr": "1429719b4",
        "instruction": "mov [rbp+370h+var_1F8], r14"
      },
      {
        "addr": "1429719bb",
        "instruction": "inc r13"
      },
      {
        "addr": "1429719be",
        "instruction": "mov rcx, r15; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429719c1",
        "instruction": "mov rdx, r12; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429719c4",
        "instruction": "mov r8, r13; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "1429719c7",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "1429719cc",
        "instruction": "lea r12, [rbp+370h+var_F0]"
      },
      {
        "addr": "1429719d3",
        "instruction": "mov r15, [rbp+370h+var_2D8]"
      },
      {
        "addr": "1429719da",
        "instruction": "lea r13, [rbp+370h+var_1F0]",
        "label": "loc_1429719DA"
      },
      {
        "addr": "1429719e1",
        "instruction": "mov rcx, r13",
        "label": "loc_1429719E1"
      },
      {
        "addr": "1429719e4",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "1429719e7",
        "instruction": "call sub_14006F440",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "1429719ec",
        "instruction": "nop"
      },
      {
        "addr": "1429719ed",
        "instruction": "mov eax, 0B2D05E00h"
      },
      {
        "addr": "1429719f2",
        "instruction": "add rax, r15"
      },
      {
        "addr": "1429719f5",
        "instruction": "mov [rbp+370h+var_1A0], rax"
      },
      {
        "addr": "1429719fc",
        "instruction": "add r15, 5F5E100h"
      },
      {
        "addr": "142971a03",
        "instruction": "mov [rbp+370h+var_198], r15"
      },
      {
        "addr": "142971a0a",
        "instruction": "mov [rbp+370h+var_190], 64h ; 'd'"
      },
      {
        "addr": "142971a15",
        "instruction": "mov r12, [rdi+1E0h]"
      },
      {
        "addr": "142971a1c",
        "instruction": "mov rcx, [r12+8]"
      },
      {
        "addr": "142971a21",
        "instruction": "mov r15b, 1"
      },
      {
        "addr": "142971a24",
        "instruction": "cmp byte ptr [rcx+19h], 0"
      },
      {
        "addr": "142971a28",
        "instruction": "jz short loc_142971A32",
        "refs": [
          {
            "addr": "0x142971a32",
            "name": "loc_142971A32"
          }
        ]
      },
      {
        "addr": "142971a2a",
        "instruction": "mov r14, rcx"
      },
      {
        "addr": "142971a2d",
        "instruction": "mov rax, r12"
      },
      {
        "addr": "142971a30",
        "instruction": "jmp short loc_142971A62",
        "refs": [
          {
            "addr": "0x142971a62",
            "name": "loc_142971A62"
          }
        ]
      },
      {
        "addr": "142971a32",
        "instruction": "mov rax, r12",
        "label": "loc_142971A32"
      },
      {
        "addr": "142971a35",
        "instruction": "mov rdx, [rbp+370h+var_A0]"
      },
      {
        "addr": "142971a3c",
        "instruction": "nop dword ptr [rax+00h]"
      },
      {
        "addr": "142971a40",
        "instruction": "mov r14, rcx",
        "label": "loc_142971A40"
      },
      {
        "addr": "142971a43",
        "instruction": "xor r15d, r15d"
      },
      {
        "addr": "142971a46",
        "instruction": "cmp [rcx+20h], rdx"
      },
      {
        "addr": "142971a4a",
        "instruction": "setb r15b"
      },
      {
        "addr": "142971a4e",
        "instruction": "cmovnb rax, rcx"
      },
      {
        "addr": "142971a52",
        "instruction": "mov ecx, r15d"
      },
      {
        "addr": "142971a55",
        "instruction": "shl ecx, 4"
      },
      {
        "addr": "142971a58",
        "instruction": "mov rcx, [r14+rcx]"
      },
      {
        "addr": "142971a5c",
        "instruction": "cmp byte ptr [rcx+19h], 0"
      },
      {
        "addr": "142971a60",
        "instruction": "jz short loc_142971A40",
        "refs": [
          {
            "addr": "0x142971a40",
            "name": "loc_142971A40"
          }
        ]
      },
      {
        "addr": "142971a62",
        "instruction": "cmp byte ptr [rax+19h], 0",
        "label": "loc_142971A62"
      },
      {
        "addr": "142971a66",
        "instruction": "jnz short loc_142971A79",
        "refs": [
          {
            "addr": "0x142971a79",
            "name": "loc_142971A79"
          }
        ]
      },
      {
        "addr": "142971a68",
        "instruction": "mov rcx, [rbp+370h+var_A0]"
      },
      {
        "addr": "142971a6f",
        "instruction": "cmp rcx, [rax+20h]"
      },
      {
        "addr": "142971a73",
        "instruction": "jnb loc_142971C17",
        "refs": [
          {
            "addr": "0x142971c17",
            "name": "loc_142971C17"
          }
        ]
      },
      {
        "addr": "142971a79",
        "instruction": "mov rax, 0FFFFFFFFFFFFFFh",
        "label": "loc_142971A79"
      },
      {
        "addr": "142971a83",
        "instruction": "cmp [rdi+1E8h], rax"
      },
      {
        "addr": "142971a8a",
        "instruction": "jz loc_14297219D",
        "refs": [
          {
            "addr": "0x14297219d",
            "name": "loc_14297219D"
          }
        ]
      },
      {
        "addr": "142971a90",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142971a97",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142971a9a",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142971a9e",
        "instruction": "mov edx, 100h",
        "label": "loc_142971A9E"
      },
      {
        "addr": "142971aa3",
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
        "addr": "142971aa9",
        "instruction": "mov [rbp+370h+var_50], rax"
      },
      {
        "addr": "142971ab0",
        "instruction": "cmp [rbp+370h+var_50], 0"
      },
      {
        "addr": "142971ab8",
        "instruction": "jz loc_1429720CB",
        "refs": [
          {
            "addr": "0x1429720cb",
            "name": "loc_1429720CB"
          }
        ]
      },
      {
        "addr": "142971abe",
        "instruction": "mov rax, [rbp+370h+var_A0]",
        "label": "loc_142971ABE"
      },
      {
        "addr": "142971ac5",
        "instruction": "mov rcx, [rbp+370h+var_50]"
      },
      {
        "addr": "142971acc",
        "instruction": "mov [rcx+20h], rax"
      },
      {
        "addr": "142971ad0",
        "instruction": "movups xmm0, [rbp+370h+var_260]"
      },
      {
        "addr": "142971ad7",
        "instruction": "movups xmm1, [rbp+370h+var_250]"
      },
      {
        "addr": "142971ade",
        "instruction": "movups xmm2, [rbp+370h+var_240]"
      },
      {
        "addr": "142971ae5",
        "instruction": "movups xmmword ptr [rcx+28h], xmm0"
      },
      {
        "addr": "142971ae9",
        "instruction": "movups xmmword ptr [rcx+38h], xmm1"
      },
      {
        "addr": "142971aed",
        "instruction": "movups xmmword ptr [rcx+48h], xmm2"
      },
      {
        "addr": "142971af1",
        "instruction": "lea rax, [rcx+58h]"
      },
      {
        "addr": "142971af5",
        "instruction": "mov [rbp+370h+var_78], rax"
      },
      {
        "addr": "142971afc",
        "instruction": "lea rax, [rbp+370h+var_230]"
      },
      {
        "addr": "142971b03",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142971b06",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142971b0a",
        "instruction": "movups xmmword ptr [rcx+58h], xmm0"
      },
      {
        "addr": "142971b0e",
        "instruction": "movups xmmword ptr [rcx+68h], xmm1"
      },
      {
        "addr": "142971b12",
        "instruction": "mov qword ptr [rbp+370h+var_220], 0"
      },
      {
        "addr": "142971b1d",
        "instruction": "mov qword ptr [rbp+370h+var_220+8], 0Fh"
      },
      {
        "addr": "142971b28",
        "instruction": "mov byte ptr [rbp+370h+var_230], 0"
      },
      {
        "addr": "142971b2f",
        "instruction": "lea rax, [rcx+78h]"
      },
      {
        "addr": "142971b33",
        "instruction": "mov [rbp+370h+var_90], rax"
      },
      {
        "addr": "142971b3a",
        "instruction": "lea rax, [rbp+370h+var_210]"
      },
      {
        "addr": "142971b41",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142971b44",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142971b48",
        "instruction": "movups xmmword ptr [rcx+88h], xmm1"
      },
      {
        "addr": "142971b4f",
        "instruction": "movups xmmword ptr [rcx+78h], xmm0"
      },
      {
        "addr": "142971b53",
        "instruction": "mov qword ptr [rbp+170h], 0"
      },
      {
        "addr": "142971b5e",
        "instruction": "mov [rbp+370h+var_1F8], 0Fh"
      },
      {
        "addr": "142971b69",
        "instruction": "mov byte ptr [rbp+370h+var_210], 0"
      },
      {
        "addr": "142971b70",
        "instruction": "add rcx, 98h"
      },
      {
        "addr": "142971b77",
        "instruction": "mov rdx, r13",
        "label": "loc_142971B77"
      },
      {
        "addr": "142971b7a",
        "instruction": "call sub_14006F440",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "142971b7f",
        "instruction": "nop"
      },
      {
        "addr": "142971b80",
        "instruction": "lea rax, [rbp+370h+var_1A0]"
      },
      {
        "addr": "142971b87",
        "instruction": "mov rcx, [rax+10h]"
      },
      {
        "addr": "142971b8b",
        "instruction": "mov r11, [rbp+370h+var_50]"
      },
      {
        "addr": "142971b92",
        "instruction": "mov [r11+0F8h], rcx"
      },
      {
        "addr": "142971b99",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142971b9c",
        "instruction": "movups xmmword ptr [r11+0E8h], xmm0"
      },
      {
        "addr": "142971ba4",
        "instruction": "mov [r11], r12"
      },
      {
        "addr": "142971ba7",
        "instruction": "mov [r11+8], r12"
      },
      {
        "addr": "142971bab",
        "instruction": "mov [r11+10h], r12"
      },
      {
        "addr": "142971baf",
        "instruction": "mov word ptr [r11+18h], 0"
      },
      {
        "addr": "142971bb6",
        "instruction": "inc qword ptr [rdi+1E8h]"
      },
      {
        "addr": "142971bbd",
        "instruction": "mov rax, [rdi+1E0h]"
      },
      {
        "addr": "142971bc4",
        "instruction": "mov [r11+8], r14"
      },
      {
        "addr": "142971bc8",
        "instruction": "cmp r14, rax"
      },
      {
        "addr": "142971bcb",
        "instruction": "jz short loc_142971BE9",
        "refs": [
          {
            "addr": "0x142971be9",
            "name": "loc_142971BE9"
          }
        ]
      },
      {
        "addr": "142971bcd",
        "instruction": "mov rdx, r11"
      },
      {
        "addr": "142971bd0",
        "instruction": "add rdx, 8"
      },
      {
        "addr": "142971bd4",
        "instruction": "test r15b, r15b"
      },
      {
        "addr": "142971bd7",
        "instruction": "jz short loc_142971BF6",
        "refs": [
          {
            "addr": "0x142971bf6",
            "name": "loc_142971BF6"
          }
        ]
      },
      {
        "addr": "142971bd9",
        "instruction": "mov [r14+10h], r11"
      },
      {
        "addr": "142971bdd",
        "instruction": "cmp r14, [rax+10h]"
      },
      {
        "addr": "142971be1",
        "instruction": "jnz short loc_142971C01",
        "refs": [
          {
            "addr": "0x142971c01",
            "name": "loc_142971C01"
          }
        ]
      },
      {
        "addr": "142971be3",
        "instruction": "mov [rax+10h], r11"
      },
      {
        "addr": "142971be7",
        "instruction": "jmp short loc_142971C01",
        "refs": [
          {
            "addr": "0x142971c01",
            "name": "loc_142971C01"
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
    "next": 960
  }
}
```
