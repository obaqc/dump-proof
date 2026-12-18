# Full signaling send assembly

Windows Client 26.70.i64; session ab1c78d6; AMD64. All returned page lengths checked against instruction_count.

```json
{
  "addr": "0x1422FBFF0",
  "pages": [
    {
      "addr": "0x1422FBFF0",
      "asm": {
        "name": "sub_1422FBFF0",
        "start_ea": "0x1422fbff0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1422fbff0",
            "instruction": "push rbp",
            "label": "sub_1422FBFF0"
          },
          {
            "addr": "1422fbff1",
            "instruction": "push r15"
          },
          {
            "addr": "1422fbff3",
            "instruction": "push r14"
          },
          {
            "addr": "1422fbff5",
            "instruction": "push r13"
          },
          {
            "addr": "1422fbff7",
            "instruction": "push r12"
          },
          {
            "addr": "1422fbff9",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fbffa",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fbffb",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fbffc",
            "instruction": "sub rsp, 868h"
          },
          {
            "addr": "1422fc003",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "1422fc00b",
            "instruction": "movaps [rbp+820h+var_50], xmm6"
          },
          {
            "addr": "1422fc012",
            "instruction": "mov [rbp+820h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "1422fc01d",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "1422fc020",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fc023",
            "instruction": "movaps [rbp+820h+var_1A0], xmm0"
          },
          {
            "addr": "1422fc02a",
            "instruction": "mov rdx, [rcx+20h]"
          },
          {
            "addr": "1422fc02e",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "1422fc031",
            "instruction": "jz short loc_1422FC06C",
            "refs": [
              {
                "addr": "0x1422fc06c",
                "name": "loc_1422FC06C"
              }
            ]
          },
          {
            "addr": "1422fc033",
            "instruction": "mov rdi, [rbp+820h+Src]"
          },
          {
            "addr": "1422fc03a",
            "instruction": "mov eax, [rdx+8]"
          },
          {
            "addr": "1422fc03d",
            "instruction": "nop dword ptr [rax]"
          },
          {
            "addr": "1422fc040",
            "instruction": "test eax, eax",
            "label": "loc_1422FC040"
          },
          {
            "addr": "1422fc042",
            "instruction": "jz loc_1422FC149",
            "refs": [
              {
                "addr": "0x1422fc149",
                "name": "loc_1422FC149"
              }
            ]
          },
          {
            "addr": "1422fc048",
            "instruction": "lea r10d, [rax+1]"
          },
          {
            "addr": "1422fc04c",
            "instruction": "lock cmpxchg [rdx+8], r10d"
          },
          {
            "addr": "1422fc052",
            "instruction": "jnz short loc_1422FC040",
            "refs": [
              {
                "addr": "0x1422fc040",
                "name": "loc_1422FC040"
              }
            ]
          },
          {
            "addr": "1422fc054",
            "instruction": "movups xmm0, xmmword ptr [rcx+18h]"
          },
          {
            "addr": "1422fc058",
            "instruction": "mov r12, [rcx+18h]"
          },
          {
            "addr": "1422fc05c",
            "instruction": "movaps [rbp+820h+var_1A0], xmm0"
          },
          {
            "addr": "1422fc063",
            "instruction": "test r12, r12"
          },
          {
            "addr": "1422fc066",
            "instruction": "jnz loc_1422FC159",
            "refs": [
              {
                "addr": "0x1422fc159",
                "name": "loc_1422FC159"
              }
            ]
          },
          {
            "addr": "1422fc06c",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_1422FC06C",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fc073",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fc076",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc07a",
            "instruction": "mov edx, 38h ; '8'",
            "label": "loc_1422FC07A"
          },
          {
            "addr": "1422fc07f",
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
            "addr": "1422fc085",
            "instruction": "nop"
          },
          {
            "addr": "1422fc086",
            "instruction": "mov rdi, rax",
            "label": "loc_1422FC086"
          },
          {
            "addr": "1422fc089",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fc08c",
            "instruction": "jz loc_1422FD998",
            "refs": [
              {
                "addr": "0x1422fd998",
                "name": "loc_1422FD998"
              }
            ]
          },
          {
            "addr": "1422fc092",
            "instruction": "lea r14, [rdi+8]",
            "label": "loc_1422FC092"
          },
          {
            "addr": "1422fc096",
            "instruction": "mov rax, 100000001h"
          },
          {
            "addr": "1422fc0a0",
            "instruction": "mov [rdi+8], rax"
          },
          {
            "addr": "1422fc0a4",
            "instruction": "lea rax, off_150271C30",
            "refs": [
              {
                "addr": "0x150271c30",
                "name": "off_150271C30"
              }
            ]
          },
          {
            "addr": "1422fc0ab",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "1422fc0ae",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fc0b1",
            "instruction": "movups xmmword ptr [rdi+18h], xmm0"
          },
          {
            "addr": "1422fc0b5",
            "instruction": "lea rax, off_150271C50",
            "refs": [
              {
                "addr": "0x150271c50",
                "name": "off_150271C50"
              }
            ]
          },
          {
            "addr": "1422fc0bc",
            "instruction": "mov [rdi+10h], rax"
          },
          {
            "addr": "1422fc0c0",
            "instruction": "lea rax, off_150271C70",
            "refs": [
              {
                "addr": "0x150271c70",
                "name": "off_150271C70"
              }
            ]
          },
          {
            "addr": "1422fc0c7",
            "instruction": "mov [rdi+28h], rax"
          },
          {
            "addr": "1422fc0cb",
            "instruction": "mov dword ptr [rdi+30h], 18h"
          },
          {
            "addr": "1422fc0d2",
            "instruction": "mov byte ptr [rdi+34h], 1"
          },
          {
            "addr": "1422fc0d6",
            "instruction": "lock inc dword ptr [rdi+8]"
          },
          {
            "addr": "1422fc0da",
            "instruction": "lea rbx, [rdi+10h]"
          },
          {
            "addr": "1422fc0de",
            "instruction": "lock inc dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fc0e2",
            "instruction": "mov [rdi+18h], rbx"
          },
          {
            "addr": "1422fc0e6",
            "instruction": "mov rcx, [rdi+20h]"
          },
          {
            "addr": "1422fc0ea",
            "instruction": "mov [rdi+20h], rdi"
          },
          {
            "addr": "1422fc0ee",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fc0f1",
            "instruction": "jz short loc_1422FC106",
            "refs": [
              {
                "addr": "0x1422fc106",
                "name": "loc_1422FC106"
              }
            ]
          },
          {
            "addr": "1422fc0f3",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1422fc0f7",
            "instruction": "jnz short loc_1422FC106",
            "refs": [
              {
                "addr": "0x1422fc106",
                "name": "loc_1422FC106"
              }
            ]
          },
          {
            "addr": "1422fc0f9",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fc0fc",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc100",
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
            "addr": "1422fc106",
            "instruction": "lock dec dword ptr [r14]",
            "label": "loc_1422FC106"
          },
          {
            "addr": "1422fc10a",
            "instruction": "jnz short loc_1422FC13D",
            "refs": [
              {
                "addr": "0x1422fc13d",
                "name": "loc_1422FC13D"
              }
            ]
          },
          {
            "addr": "1422fc10c",
            "instruction": "mov r14, rsi"
          },
          {
            "addr": "1422fc10f",
            "instruction": "mov rsi, rdi"
          },
          {
            "addr": "1422fc112",
            "instruction": "add rsi, 0Ch"
          },
          {
            "addr": "1422fc116",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fc119",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fc11c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc11f",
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
            "addr": "1422fc125",
            "instruction": "lock dec dword ptr [rsi]"
          },
          {
            "addr": "1422fc128",
            "instruction": "mov rsi, r14"
          },
          {
            "addr": "1422fc12b",
            "instruction": "jnz short loc_1422FC13D",
            "refs": [
              {
                "addr": "0x1422fc13d",
                "name": "loc_1422FC13D"
              }
            ]
          },
          {
            "addr": "1422fc12d",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fc130",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc134",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc137",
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
            "addr": "1422fc13d",
            "instruction": "mov [rsi], rbx",
            "label": "loc_1422FC13D"
          },
          {
            "addr": "1422fc140",
            "instruction": "mov [rsi+8], rdi"
          },
          {
            "addr": "1422fc144",
            "instruction": "jmp loc_1422FC45E",
            "refs": [
              {
                "addr": "0x1422fc45e",
                "name": "loc_1422FC45E"
              }
            ]
          },
          {
            "addr": "1422fc149",
            "instruction": "mov r12, qword ptr [rbp+820h+var_1A0]",
            "label": "loc_1422FC149"
          },
          {
            "addr": "1422fc150",
            "instruction": "test r12, r12"
          },
          {
            "addr": "1422fc153",
            "instruction": "jz loc_1422FC06C",
            "refs": [
              {
                "addr": "0x1422fc06c",
                "name": "loc_1422FC06C"
              }
            ]
          },
          {
            "addr": "1422fc159",
            "instruction": "mov rax, [r8+10h]",
            "label": "loc_1422FC159"
          },
          {
            "addr": "1422fc15d",
            "instruction": "mov [rbp+820h+var_340], rax"
          },
          {
            "addr": "1422fc164",
            "instruction": "movups xmm0, xmmword ptr [r8]"
          },
          {
            "addr": "1422fc168",
            "instruction": "movaps [rbp+820h+var_350], xmm0"
          },
          {
            "addr": "1422fc16f",
            "instruction": "mov rbx, [r9]"
          },
          {
            "addr": "1422fc172",
            "instruction": "mov r14, [r9+8]"
          },
          {
            "addr": "1422fc176",
            "instruction": "movzx r15d, byte ptr [r9+10h]"
          },
          {
            "addr": "1422fc17b",
            "instruction": "lea rcx, [r12+38h]; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "1422fc180",
            "instruction": "mov [rbp+820h+var_188], rcx"
          },
          {
            "addr": "1422fc187",
            "instruction": "call _Mtx_lock",
            "refs": [
              {
                "addr": "0x1500caa80",
                "name": "_Mtx_lock"
              }
            ]
          },
          {
            "addr": "1422fc18c",
            "instruction": "test eax, eax"
          },
          {
            "addr": "1422fc18e",
            "instruction": "jnz loc_1422FDA36",
            "refs": [
              {
                "addr": "0x1422fda36",
                "name": "loc_1422FDA36"
              }
            ]
          },
          {
            "addr": "1422fc194",
            "instruction": "cmp dword ptr [r12+84h], 7FFFFFFFh"
          },
          {
            "addr": "1422fc1a0",
            "instruction": "jz loc_1422FDA41",
            "refs": [
              {
                "addr": "0x1422fda41",
                "name": "loc_1422FDA41"
              }
            ]
          },
          {
            "addr": "1422fc1a6",
            "instruction": "movzx eax, r15b"
          },
          {
            "addr": "1422fc1aa",
            "instruction": "cmp eax, 1"
          },
          {
            "addr": "1422fc1ad",
            "instruction": "jg short loc_1422FC1BB",
            "refs": [
              {
                "addr": "0x1422fc1bb",
                "name": "loc_1422FC1BB"
              }
            ]
          },
          {
            "addr": "1422fc1af",
            "instruction": "test eax, eax"
          },
          {
            "addr": "1422fc1b1",
            "instruction": "jnz short loc_1422FC1D3",
            "refs": [
              {
                "addr": "0x1422fc1d3",
                "name": "loc_1422FC1D3"
              }
            ]
          },
          {
            "addr": "1422fc1b3",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "1422fc1b6",
            "instruction": "jmp loc_1422FC286",
            "refs": [
              {
                "addr": "0x1422fc286",
                "name": "loc_1422FC286"
              }
            ]
          },
          {
            "addr": "1422fc1bb",
            "instruction": "cmp eax, 2",
            "label": "loc_1422FC1BB"
          },
          {
            "addr": "1422fc1be",
            "instruction": "jnz loc_1422FDA58",
            "refs": [
              {
                "addr": "0x1422fda58",
                "name": "loc_1422FDA58"
              }
            ]
          },
          {
            "addr": "1422fc1c4",
            "instruction": "imul rdx, r14, 1F1F1F1Fh"
          },
          {
            "addr": "1422fc1cb",
            "instruction": "xor rdx, rbx"
          },
          {
            "addr": "1422fc1ce",
            "instruction": "jmp loc_1422FC286",
            "refs": [
              {
                "addr": "0x1422fc286",
                "name": "loc_1422FC286"
              }
            ]
          },
          {
            "addr": "1422fc1d3",
            "instruction": "mov [rbp+820h+var_60], r12",
            "label": "loc_1422FC1D3"
          },
          {
            "addr": "1422fc1da",
            "instruction": "mov r12, rsi"
          },
          {
            "addr": "1422fc1dd",
            "instruction": "mov rsi, rbx"
          },
          {
            "addr": "1422fc1e0",
            "instruction": "shr rsi, 8"
          },
          {
            "addr": "1422fc1e4",
            "instruction": "mov r13, rbx"
          },
          {
            "addr": "1422fc1e7",
            "instruction": "shr r13, 10h"
          },
          {
            "addr": "1422fc1eb",
            "instruction": "mov r11, rbx"
          },
          {
            "addr": "1422fc1ee",
            "instruction": "shr r11, 18h"
          },
          {
            "addr": "1422fc1f2",
            "instruction": "mov r10, rbx"
          },
          {
            "addr": "1422fc1f5",
            "instruction": "shr r10, 20h"
          },
          {
            "addr": "1422fc1f9",
            "instruction": "mov r9, rbx"
          },
          {
            "addr": "1422fc1fc",
            "instruction": "shr r9, 28h"
          },
          {
            "addr": "1422fc200",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "1422fc203",
            "instruction": "shr rdx, 30h"
          },
          {
            "addr": "1422fc207",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1422fc20a",
            "instruction": "shr rcx, 38h"
          },
          {
            "addr": "1422fc20e",
            "instruction": "movzx r8d, bl"
          },
          {
            "addr": "1422fc212",
            "instruction": "mov rdi, 0CBF29CE484222325h"
          },
          {
            "addr": "1422fc21c",
            "instruction": "xor rdi, r8"
          },
          {
            "addr": "1422fc21f",
            "instruction": "mov r8, 100000001B3h"
          },
          {
            "addr": "1422fc229",
            "instruction": "imul rdi, r8"
          },
          {
            "addr": "1422fc22d",
            "instruction": "movzx esi, sil"
          },
          {
            "addr": "1422fc231",
            "instruction": "xor rsi, rdi"
          },
          {
            "addr": "1422fc234",
            "instruction": "imul rsi, r8"
          },
          {
            "addr": "1422fc238",
            "instruction": "movzx edi, r13b"
          },
          {
            "addr": "1422fc23c",
            "instruction": "xor rdi, rsi"
          },
          {
            "addr": "1422fc23f",
            "instruction": "mov rsi, r12"
          },
          {
            "addr": "1422fc242",
            "instruction": "mov r12, [rbp+820h+var_60]"
          },
          {
            "addr": "1422fc249",
            "instruction": "imul rdi, r8"
          },
          {
            "addr": "1422fc24d",
            "instruction": "movzx r11d, r11b"
          },
          {
            "addr": "1422fc251",
            "instruction": "xor r11, rdi"
          },
          {
            "addr": "1422fc254",
            "instruction": "mov rdi, [rbp+820h+Src]"
          },
          {
            "addr": "1422fc25b",
            "instruction": "imul r11, r8"
          },
          {
            "addr": "1422fc25f",
            "instruction": "movzx r10d, r10b"
          },
          {
            "addr": "1422fc263",
            "instruction": "xor r10, r11"
          },
          {
            "addr": "1422fc266",
            "instruction": "imul r10, r8"
          },
          {
            "addr": "1422fc26a",
            "instruction": "movzx r9d, r9b"
          },
          {
            "addr": "1422fc26e",
            "instruction": "xor r9, r10"
          },
          {
            "addr": "1422fc271",
            "instruction": "imul r9, r8"
          },
          {
            "addr": "1422fc275",
            "instruction": "movzx edx, dl"
          },
          {
            "addr": "1422fc278",
            "instruction": "xor rdx, r9"
          },
          {
            "addr": "1422fc27b",
            "instruction": "imul rdx, r8"
          },
          {
            "addr": "1422fc27f",
            "instruction": "xor rdx, rcx"
          },
          {
            "addr": "1422fc282",
            "instruction": "imul rdx, r8"
          },
          {
            "addr": "1422fc286",
            "instruction": "and rdx, [r12+0B8h]",
            "label": "loc_1422FC286"
          },
          {
            "addr": "1422fc28e",
            "instruction": "mov rcx, [r12+90h]"
          },
          {
            "addr": "1422fc296",
            "instruction": "mov r8, [r12+0A0h]"
          },
          {
            "addr": "1422fc29e",
            "instruction": "shl rdx, 4"
          },
          {
            "addr": "1422fc2a2",
            "instruction": "mov r13, [r8+rdx+8]"
          },
          {
            "addr": "1422fc2a7",
            "instruction": "cmp r13, rcx"
          },
          {
            "addr": "1422fc2aa",
            "instruction": "jz loc_1422FC37A",
            "refs": [
              {
                "addr": "0x1422fc37a",
                "name": "loc_1422FC37A"
              }
            ]
          },
          {
            "addr": "1422fc2b0",
            "instruction": "mov rdx, [r8+rdx]"
          },
          {
            "addr": "1422fc2b4",
            "instruction": "test r15b, r15b"
          },
          {
            "addr": "1422fc2b7",
            "instruction": "jz short loc_1422FC314",
            "refs": [
              {
                "addr": "0x1422fc314",
                "name": "loc_1422FC314"
              }
            ]
          },
          {
            "addr": "1422fc2b9",
            "instruction": "cmp eax, 2"
          },
          {
            "addr": "1422fc2bc",
            "instruction": "jnz short loc_1422FC2F4",
            "refs": [
              {
                "addr": "0x1422fc2f4",
                "name": "loc_1422FC2F4"
              }
            ]
          },
          {
            "addr": "1422fc2be",
            "instruction": "xchg ax, ax"
          },
          {
            "addr": "1422fc2c0",
            "instruction": "cmp byte ptr [r13+20h], 2"
          },
          {
            "addr": "1422fc2c5",
            "instruction": "jnz short loc_1422FC2D3",
            "refs": [
              {
                "addr": "0x1422fc2d3",
                "name": "loc_1422FC2D3"
              }
            ]
          },
          {
            "addr": "1422fc2c7",
            "instruction": "cmp rbx, [r13+10h]",
            "label": "loc_1422FC2C7"
          },
          {
            "addr": "1422fc2cb",
            "instruction": "jnz short loc_1422FC2D3",
            "refs": [
              {
                "addr": "0x1422fc2d3",
                "name": "loc_1422FC2D3"
              }
            ]
          },
          {
            "addr": "1422fc2cd",
            "instruction": "cmp r14, [r13+18h]"
          },
          {
            "addr": "1422fc2d1",
            "instruction": "jz short loc_1422FC322",
            "refs": [
              {
                "addr": "0x1422fc322",
                "name": "loc_1422FC322"
              }
            ]
          },
          {
            "addr": "1422fc2d3",
            "instruction": "cmp r13, rdx",
            "label": "loc_1422FC2D3"
          },
          {
            "addr": "1422fc2d6",
            "instruction": "jz loc_1422FC37A",
            "refs": [
              {
                "addr": "0x1422fc37a",
                "name": "loc_1422FC37A"
              }
            ]
          },
          {
            "addr": "1422fc2dc",
            "instruction": "mov r13, [r13+8]"
          },
          {
            "addr": "1422fc2e0",
            "instruction": "cmp byte ptr [r13+20h], 2"
          },
          {
            "addr": "1422fc2e5",
            "instruction": "jz short loc_1422FC2C7",
            "refs": [
              {
                "addr": "0x1422fc2c7",
                "name": "loc_1422FC2C7"
              }
            ]
          },
          {
            "addr": "1422fc2e7",
            "instruction": "jmp short loc_1422FC2D3",
            "refs": [
              {
                "addr": "0x1422fc2d3",
                "name": "loc_1422FC2D3"
              }
            ]
          },
          {
            "addr": "1422fc2f0",
            "instruction": "mov r13, [r13+8]",
            "label": "loc_1422FC2F0"
          },
          {
            "addr": "1422fc2f4",
            "instruction": "cmp byte ptr [r13+20h], 1",
            "label": "loc_1422FC2F4"
          },
          {
            "addr": "1422fc2f9",
            "instruction": "jnz short loc_1422FC301",
            "refs": [
              {
                "addr": "0x1422fc301",
                "name": "loc_1422FC301"
              }
            ]
          },
          {
            "addr": "1422fc2fb",
            "instruction": "cmp rbx, [r13+10h]"
          },
          {
            "addr": "1422fc2ff",
            "instruction": "jz short loc_1422FC322",
            "refs": [
              {
                "addr": "0x1422fc322",
                "name": "loc_1422FC322"
              }
            ]
          },
          {
            "addr": "1422fc301",
            "instruction": "cmp r13, rdx",
            "label": "loc_1422FC301"
          },
          {
            "addr": "1422fc304",
            "instruction": "jnz short loc_1422FC2F0",
            "refs": [
              {
                "addr": "0x1422fc2f0",
                "name": "loc_1422FC2F0"
              }
            ]
          },
          {
            "addr": "1422fc306",
            "instruction": "jmp short loc_1422FC37A",
            "refs": [
              {
                "addr": "0x1422fc37a",
                "name": "loc_1422FC37A"
              }
            ]
          },
          {
            "addr": "1422fc310",
            "instruction": "mov r13, [r13+8]",
            "label": "loc_1422FC310"
          },
          {
            "addr": "1422fc314",
            "instruction": "cmp byte ptr [r13+20h], 0",
            "label": "loc_1422FC314"
          },
          {
            "addr": "1422fc319",
            "instruction": "jz short loc_1422FC322",
            "refs": [
              {
                "addr": "0x1422fc322",
                "name": "loc_1422FC322"
              }
            ]
          },
          {
            "addr": "1422fc31b",
            "instruction": "cmp r13, rdx"
          },
          {
            "addr": "1422fc31e",
            "instruction": "jnz short loc_1422FC310",
            "refs": [
              {
                "addr": "0x1422fc310",
                "name": "loc_1422FC310"
              }
            ]
          },
          {
            "addr": "1422fc320",
            "instruction": "jmp short loc_1422FC37A",
            "refs": [
              {
                "addr": "0x1422fc37a",
                "name": "loc_1422FC37A"
              }
            ]
          },
          {
            "addr": "1422fc322",
            "instruction": "cmp r13, rcx",
            "label": "loc_1422FC322"
          },
          {
            "addr": "1422fc325",
            "instruction": "jz short loc_1422FC37A",
            "refs": [
              {
                "addr": "0x1422fc37a",
                "name": "loc_1422FC37A"
              }
            ]
          },
          {
            "addr": "1422fc327",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fc32a",
            "instruction": "movaps [rbp+820h+var_1C0], xmm0"
          },
          {
            "addr": "1422fc331",
            "instruction": "movaps [rbp+820h+var_1B0], xmm0"
          },
          {
            "addr": "1422fc338",
            "instruction": "mov rbx, [rdi+10h]"
          },
          {
            "addr": "1422fc33c",
            "instruction": "cmp qword ptr [rdi+18h], 10h"
          },
          {
            "addr": "1422fc341",
            "instruction": "jb short loc_1422FC346",
            "refs": [
              {
                "addr": "0x1422fc346",
                "name": "loc_1422FC346"
              }
            ]
          },
          {
            "addr": "1422fc343",
            "instruction": "mov rdi, [rdi]"
          },
          {
            "addr": "1422fc346",
            "instruction": "test rbx, rbx",
            "label": "loc_1422FC346"
          },
          {
            "addr": "1422fc349",
            "instruction": "js loc_1422FDA78",
            "refs": [
              {
                "addr": "0x1422fda78",
                "name": "loc_1422FDA78"
              }
            ]
          },
          {
            "addr": "1422fc34f",
            "instruction": "cmp rbx, 0Fh"
          },
          {
            "addr": "1422fc353",
            "instruction": "ja loc_1422FC4B3",
            "refs": [
              {
                "addr": "0x1422fc4b3",
                "name": "loc_1422FC4B3"
              }
            ]
          },
          {
            "addr": "1422fc359",
            "instruction": "mov qword ptr [rbp+820h+var_1B0], rbx"
          },
          {
            "addr": "1422fc360",
            "instruction": "mov qword ptr [rbp+820h+var_1B0+8], 0Fh"
          },
          {
            "addr": "1422fc36b",
            "instruction": "movups xmm0, xmmword ptr [rdi]"
          },
          {
            "addr": "1422fc36e",
            "instruction": "movaps [rbp+820h+var_1C0], xmm0"
          },
          {
            "addr": "1422fc375",
            "instruction": "jmp loc_1422FC545",
            "refs": [
              {
                "addr": "0x1422fc545",
                "name": "loc_1422FC545"
              }
            ]
          },
          {
            "addr": "1422fc37a",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_1422FC37A",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fc381",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fc384",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc388",
            "instruction": "mov edx, 38h ; '8'",
            "label": "loc_1422FC388"
          },
          {
            "addr": "1422fc38d",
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
            "addr": "1422fc393",
            "instruction": "nop"
          },
          {
            "addr": "1422fc394",
            "instruction": "mov rdi, rax",
            "label": "loc_1422FC394"
          },
          {
            "addr": "1422fc397",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fc39a",
            "instruction": "jz loc_1422FD9A8",
            "refs": [
              {
                "addr": "0x1422fd9a8",
                "name": "loc_1422FD9A8"
              }
            ]
          },
          {
            "addr": "1422fc3a0",
            "instruction": "lea r14, [rdi+8]",
            "label": "loc_1422FC3A0"
          },
          {
            "addr": "1422fc3a4",
            "instruction": "mov rax, 100000001h"
          },
          {
            "addr": "1422fc3ae",
            "instruction": "mov [rdi+8], rax"
          },
          {
            "addr": "1422fc3b2",
            "instruction": "lea rax, off_150271C30",
            "refs": [
              {
                "addr": "0x150271c30",
                "name": "off_150271C30"
              }
            ]
          },
          {
            "addr": "1422fc3b9",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "1422fc3bc",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fc3bf",
            "instruction": "movups xmmword ptr [rdi+18h], xmm0"
          },
          {
            "addr": "1422fc3c3",
            "instruction": "lea rax, off_150271C50",
            "refs": [
              {
                "addr": "0x150271c50",
                "name": "off_150271C50"
              }
            ]
          },
          {
            "addr": "1422fc3ca",
            "instruction": "mov [rdi+10h], rax"
          },
          {
            "addr": "1422fc3ce",
            "instruction": "lea rax, off_150271C70",
            "refs": [
              {
                "addr": "0x150271c70",
                "name": "off_150271C70"
              }
            ]
          },
          {
            "addr": "1422fc3d5",
            "instruction": "mov [rdi+28h], rax"
          },
          {
            "addr": "1422fc3d9",
            "instruction": "mov dword ptr [rdi+30h], 18h"
          },
          {
            "addr": "1422fc3e0",
            "instruction": "mov byte ptr [rdi+34h], 1"
          },
          {
            "addr": "1422fc3e4",
            "instruction": "lock inc dword ptr [rdi+8]"
          },
          {
            "addr": "1422fc3e8",
            "instruction": "lea rbx, [rdi+10h]"
          },
          {
            "addr": "1422fc3ec",
            "instruction": "lock inc dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fc3f0",
            "instruction": "mov [rdi+18h], rbx"
          },
          {
            "addr": "1422fc3f4",
            "instruction": "mov rcx, [rdi+20h]"
          },
          {
            "addr": "1422fc3f8",
            "instruction": "mov [rdi+20h], rdi"
          },
          {
            "addr": "1422fc3fc",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fc3ff",
            "instruction": "jz short loc_1422FC414",
            "refs": [
              {
                "addr": "0x1422fc414",
                "name": "loc_1422FC414"
              }
            ]
          },
          {
            "addr": "1422fc401",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1422fc405",
            "instruction": "jnz short loc_1422FC414",
            "refs": [
              {
                "addr": "0x1422fc414",
                "name": "loc_1422FC414"
              }
            ]
          },
          {
            "addr": "1422fc407",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fc40a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc40e",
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
            "addr": "1422fc414",
            "instruction": "lock dec dword ptr [r14]",
            "label": "loc_1422FC414"
          },
          {
            "addr": "1422fc418",
            "instruction": "jnz short loc_1422FC44B",
            "refs": [
              {
                "addr": "0x1422fc44b",
                "name": "loc_1422FC44B"
              }
            ]
          },
          {
            "addr": "1422fc41a",
            "instruction": "mov r14, rsi"
          },
          {
            "addr": "1422fc41d",
            "instruction": "mov rsi, rdi"
          },
          {
            "addr": "1422fc420",
            "instruction": "add rsi, 0Ch"
          },
          {
            "addr": "1422fc424",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fc427",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fc42a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc42d",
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
            "addr": "1422fc433",
            "instruction": "lock dec dword ptr [rsi]"
          },
          {
            "addr": "1422fc436",
            "instruction": "mov rsi, r14"
          },
          {
            "addr": "1422fc439",
            "instruction": "jnz short loc_1422FC44B",
            "refs": [
              {
                "addr": "0x1422fc44b",
                "name": "loc_1422FC44B"
              }
            ]
          },
          {
            "addr": "1422fc43b",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fc43e",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc442",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc445",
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
            "addr": "1422fc44b",
            "instruction": "mov [rsi], rbx",
            "label": "loc_1422FC44B"
          },
          {
            "addr": "1422fc44e",
            "instruction": "mov [rsi+8], rdi"
          },
          {
            "addr": "1422fc452",
            "instruction": "mov rcx, [rbp+820h+var_188]; _Mtx_t",
            "label": "loc_1422FC452",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "1422fc459",
            "instruction": "call _Mtx_unlock",
            "refs": [
              {
                "addr": "0x1500caaa0",
                "name": "_Mtx_unlock"
              }
            ]
          },
          {
            "addr": "1422fc45e",
            "instruction": "mov rdi, qword ptr [rbp+820h+var_1A0+8]",
            "label": "loc_1422FC45E"
          },
          {
            "addr": "1422fc465",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fc468",
            "instruction": "jz short loc_1422FC495",
            "refs": [
              {
                "addr": "0x1422fc495",
                "name": "loc_1422FC495"
              }
            ]
          },
          {
            "addr": "1422fc46a",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1422fc46e",
            "instruction": "jnz short loc_1422FC495",
            "refs": [
              {
                "addr": "0x1422fc495",
                "name": "loc_1422FC495"
              }
            ]
          },
          {
            "addr": "1422fc470",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fc473",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fc476",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc479",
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
            "addr": "1422fc47f",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fc483",
            "instruction": "jnz short loc_1422FC495",
            "refs": [
              {
                "addr": "0x1422fc495",
                "name": "loc_1422FC495"
              }
            ]
          },
          {
            "addr": "1422fc485",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fc488",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc48c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc48f",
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
            "addr": "1422fc495",
            "instruction": "mov rax, rsi",
            "label": "loc_1422FC495"
          },
          {
            "addr": "1422fc498",
            "instruction": "movaps xmm6, [rbp+820h+var_50]"
          },
          {
            "addr": "1422fc49f",
            "instruction": "add rsp, 868h"
          },
          {
            "addr": "1422fc4a6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fc4a7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fc4a8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fc4a9",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fc4ab",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fc4ad",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fc4af",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fc4b1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fc4b2",
            "instruction": "retn"
          },
          {
            "addr": "1422fc4b3",
            "instruction": "mov rdx, rbx",
            "label": "loc_1422FC4B3"
          },
          {
            "addr": "1422fc4b6",
            "instruction": "or rdx, 0Fh"
          },
          {
            "addr": "1422fc4ba",
            "instruction": "cmp rdx, 17h"
          },
          {
            "addr": "1422fc4be",
            "instruction": "mov r15d, 16h"
          },
          {
            "addr": "1422fc4c4",
            "instruction": "cmovnb r15, rdx"
          },
          {
            "addr": "1422fc4c8",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fc4cf",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fc4d2",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc4d6",
            "instruction": "cmp rdx, 0FFFh"
          },
          {
            "addr": "1422fc4dd",
            "instruction": "jb short loc_1422FC507",
            "refs": [
              {
                "addr": "0x1422fc507",
                "name": "loc_1422FC507"
              }
            ]
          },
          {
            "addr": "1422fc4df",
            "instruction": "lea rdx, [r15+28h]"
          },
          {
            "addr": "1422fc4e3",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1422FC4E3",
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
            "addr": "1422fc4e9",
            "instruction": "nop"
          },
          {
            "addr": "1422fc4ea",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "1422fc4ed",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fc4f0",
            "instruction": "jz loc_1422FD9DE",
            "refs": [
              {
                "addr": "0x1422fd9de",
                "name": "loc_1422FD9DE"
              }
            ]
          },
          {
            "addr": "1422fc4f6",
            "instruction": "mov rax, r14",
            "label": "loc_1422FC4F6"
          },
          {
            "addr": "1422fc4f9",
            "instruction": "add r14, 27h ; '''"
          },
          {
            "addr": "1422fc4fd",
            "instruction": "and r14, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "1422fc501",
            "instruction": "mov [r14-8], rax"
          },
          {
            "addr": "1422fc505",
            "instruction": "jmp short loc_1422FC51E",
            "refs": [
              {
                "addr": "0x1422fc51e",
                "name": "loc_1422FC51E"
              }
            ]
          },
          {
            "addr": "1422fc507",
            "instruction": "lea rdx, [r15+1]",
            "label": "loc_1422FC507"
          },
          {
            "addr": "1422fc50b",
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
            "addr": "1422fc511",
            "instruction": "nop"
          },
          {
            "addr": "1422fc512",
            "instruction": "mov r14, rax",
            "label": "loc_1422FC512"
          },
          {
            "addr": "1422fc515",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fc518",
            "instruction": "jz loc_1422FD9ED",
            "refs": [
              {
                "addr": "0x1422fd9ed",
                "name": "loc_1422FD9ED"
              }
            ]
          },
          {
            "addr": "1422fc51e",
            "instruction": "mov qword ptr [rbp+820h+var_1C0], r14",
            "label": "loc_1422FC51E"
          },
          {
            "addr": "1422fc525",
            "instruction": "mov qword ptr [rbp+820h+var_1B0], rbx"
          },
          {
            "addr": "1422fc52c",
            "instruction": "mov qword ptr [rbp+820h+var_1B0+8], r15"
          },
          {
            "addr": "1422fc533",
            "instruction": "inc rbx"
          },
          {
            "addr": "1422fc536",
            "instruction": "mov rcx, r14; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "1422fc539",
            "instruction": "mov rdx, rdi; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "1422fc53c",
            "instruction": "mov r8, rbx; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "1422fc53f",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "1422fc544",
            "instruction": "nop"
          },
          {
            "addr": "1422fc545",
            "instruction": "lea rcx, [rbp+820h+var_350]",
            "label": "loc_1422FC545"
          },
          {
            "addr": "1422fc54c",
            "instruction": "lea rdx, [rbp+820h+var_7F0]"
          },
          {
            "addr": "1422fc550",
            "instruction": "call sub_14296A6A0",
            "refs": [
              {
                "addr": "0x14296a6a0",
                "name": "sub_14296A6A0"
              }
            ]
          },
          {
            "addr": "1422fc555",
            "instruction": "nop"
          },
          {
            "addr": "1422fc556",
            "instruction": "lea rdi, [rbp+820h+var_870]",
            "label": "loc_1422FC556"
          },
          {
            "addr": "1422fc55a",
            "instruction": "lea rdx, [rbp+820h+var_7F0]"
          },
          {
            "addr": "1422fc55e",
            "instruction": "lea r8, [rbp+820h+var_1C0]"
          },
          {
            "addr": "1422fc565",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc568",
            "instruction": "call sub_142319A80",
            "refs": [
              {
                "addr": "0x142319a80",
                "name": "sub_142319A80"
              }
            ]
          },
          {
            "addr": "1422fc56d",
            "instruction": "nop"
          },
          {
            "addr": "1422fc56e",
            "instruction": "mov r15, r12"
          },
          {
            "addr": "1422fc571",
            "instruction": "mov r14, [r12+0F8h]"
          },
          {
            "addr": "1422fc579",
            "instruction": "lea rax, [r14+128h]"
          },
          {
            "addr": "1422fc580",
            "instruction": "mov [rbp+820h+var_7C8], rax"
          },
          {
            "addr": "1422fc584",
            "instruction": "mov [rbp+820h+var_7C0], 0FFFFFFFFh"
          },
          {
            "addr": "1422fc58b",
            "instruction": "lea r12, [rbp+820h+var_7A8]"
          },
          {
            "addr": "1422fc58f",
            "instruction": "mov [rbp+820h+var_7B8], r12"
          },
          {
            "addr": "1422fc593",
            "instruction": "mov rax, 800000000h"
          },
          {
            "addr": "1422fc59d",
            "instruction": "mov [rbp+820h+var_7B0], rax"
          },
          {
            "addr": "1422fc5a1",
            "instruction": "lea rcx, [rbp+820h+var_698]"
          },
          {
            "addr": "1422fc5a8",
            "instruction": "mov [rbp+820h+var_6A8], rcx"
          },
          {
            "addr": "1422fc5af",
            "instruction": "mov [rbp+820h+var_6A0], rax"
          },
          {
            "addr": "1422fc5b6",
            "instruction": "mov [rbp+820h+var_518], 0FFFCh"
          },
          {
            "addr": "1422fc5bf",
            "instruction": "mov [rbp+820h+var_516], 1"
          },
          {
            "addr": "1422fc5c6",
            "instruction": "mov rax, 0FFFFFFFF00000000h"
          },
          {
            "addr": "1422fc5d0",
            "instruction": "mov [rbp+820h+var_510], rax"
          },
          {
            "addr": "1422fc5d7",
            "instruction": "mov [rbp+820h+var_508], 0"
          },
          {
            "addr": "1422fc5e2",
            "instruction": "mov [rbp+820h+var_500], 0"
          },
          {
            "addr": "1422fc5eb",
            "instruction": "lea rax, off_150280B88",
            "refs": [
              {
                "addr": "0x150280b88",
                "name": "off_150280B88"
              }
            ]
          },
          {
            "addr": "1422fc5f2",
            "instruction": "mov [rbp+820h+var_7D0], rax"
          },
          {
            "addr": "1422fc5f6",
            "instruction": "mov [rbp+820h+var_4F0], 0"
          },
          {
            "addr": "1422fc5ff",
            "instruction": "lea rax, off_150280B90",
            "refs": [
              {
                "addr": "0x150280b90",
                "name": "off_150280B90"
              }
            ]
          },
          {
            "addr": "1422fc606",
            "instruction": "mov [rbp+820h+var_4F8], rax"
          },
          {
            "addr": "1422fc60d",
            "instruction": "lea rax, [rbp+820h+var_4D8+8]"
          },
          {
            "addr": "1422fc614",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fc617",
            "instruction": "movups [rbp+820h+var_4E8], xmm0"
          },
          {
            "addr": "1422fc61e",
            "instruction": "movups [rbp+820h+var_4D8], xmm0"
          },
          {
            "addr": "1422fc625",
            "instruction": "movups xmmword ptr [rbp+820h+var_4C8], xmm0"
          },
          {
            "addr": "1422fc62c",
            "instruction": "movups [rbp+820h+var_4B8], xmm0"
          },
          {
            "addr": "1422fc633",
            "instruction": "mov [rbp+820h+var_4A8], 100h"
          },
          {
            "addr": "1422fc63e",
            "instruction": "movups [rbp+820h+var_4A0], xmm0"
          },
          {
            "addr": "1422fc645",
            "instruction": "mov [rbp+820h+var_490], rax"
          },
          {
            "addr": "1422fc64c",
            "instruction": "movups [rbp+820h+var_488], xmm0"
          },
          {
            "addr": "1422fc653",
            "instruction": "movups xmmword ptr [rbp+820h+var_478], xmm0"
          },
          {
            "addr": "1422fc65a",
            "instruction": "mov [rbp+820h+var_468], 0"
          },
          {
            "addr": "1422fc665",
            "instruction": "mov [rbp+820h+var_460], 200h"
          },
          {
            "addr": "1422fc670",
            "instruction": "mov [rbp+820h+var_458], 144h"
          },
          {
            "addr": "1422fc67a",
            "instruction": "mov [rbp+820h+var_454], 0"
          },
          {
            "addr": "1422fc681",
            "instruction": "mov [rbp+820h+var_448], 0"
          },
          {
            "addr": "1422fc68a",
            "instruction": "lea rax, off_150280D60",
            "refs": [
              {
                "addr": "0x150280d60",
                "name": "off_150280D60"
              }
            ]
          },
          {
            "addr": "1422fc691",
            "instruction": "mov [rbp+820h+var_450], rax"
          },
          {
            "addr": "1422fc698",
            "instruction": "lea rax, [rbp+820h+var_430+8]"
          },
          {
            "addr": "1422fc69f",
            "instruction": "movups [rbp+820h+var_440], xmm0"
          },
          {
            "addr": "1422fc6a6",
            "instruction": "movups [rbp+820h+var_430], xmm0"
          },
          {
            "addr": "1422fc6ad",
            "instruction": "movups xmmword ptr [rbp+820h+var_420], xmm0"
          },
          {
            "addr": "1422fc6b4",
            "instruction": "movups [rbp+820h+var_410], xmm0"
          },
          {
            "addr": "1422fc6bb",
            "instruction": "mov [rbp+820h+var_400], 100h"
          },
          {
            "addr": "1422fc6c6",
            "instruction": "movups [rbp+820h+var_3F8], xmm0"
          },
          {
            "addr": "1422fc6cd",
            "instruction": "mov [rbp+820h+var_3E8], rax"
          },
          {
            "addr": "1422fc6d4",
            "instruction": "movups xmmword ptr [rbp+820h+Block], xmm0"
          },
          {
            "addr": "1422fc6db",
            "instruction": "movups [rbp+820h+var_3E0], xmm0"
          },
          {
            "addr": "1422fc6e2",
            "instruction": "mov [rbp+820h+var_3C0], 0"
          },
          {
            "addr": "1422fc6ed",
            "instruction": "mov [rbp+820h+var_3B8], 200h"
          },
          {
            "addr": "1422fc6f8",
            "instruction": "mov [rbp+820h+var_3B0], 144h"
          },
          {
            "addr": "1422fc702",
            "instruction": "mov [rbp+820h+var_3AC], 0"
          },
          {
            "addr": "1422fc709",
            "instruction": "mov [rbp+820h+var_3A8], 20h ; ' '"
          },
          {
            "addr": "1422fc710",
            "instruction": "mov [rbp+820h+var_3A4], 4"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x348",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_870",
            "offset": "0x358",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7F0",
            "offset": "0x3d8",
            "size": "0x20",
            "type": "size_t[4]"
          },
          {
            "name": "var_7D0",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x408",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_7B8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7A8",
            "offset": "0x420",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A8",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A0",
            "offset": "0x528",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_698",
            "offset": "0x530",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_518",
            "offset": "0x6b0",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_516",
            "offset": "0x6b2",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_510",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_508",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_500",
            "offset": "0x6c8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4F8",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x6d8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x700",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_4B8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x728",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_478",
            "offset": "0x750",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_468",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x770",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_454",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_450",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x780",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_440",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_430",
            "offset": "0x798",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_420",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_410",
            "offset": "0x7b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x7e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Block",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_3C0",
            "offset": "0x808",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x810",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x818",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3AC",
            "offset": "0x81c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A4",
            "offset": "0x824",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x830",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_390",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x878",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_340",
            "offset": "0x888",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x898",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_320",
            "offset": "0x8a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x8b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x8b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x8c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x8d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x8e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x8f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x8f8",
            "size": "0x60",
            "type": "char[96]"
          },
          {
            "name": "var_270",
            "offset": "0x958",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x970",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x978",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x998",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x9a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x9a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x9b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x9b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x9c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x9c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x9d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x9e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x9f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C8",
            "offset": "0xa00",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0xa08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0xa18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0xa28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa40",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_180",
            "offset": "0xa48",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_160",
            "offset": "0xa68",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0xa78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xa80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xa88",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_130",
            "offset": "0xa98",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_128",
            "offset": "0xaa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xaa8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_110",
            "offset": "0xab8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_100",
            "offset": "0xac8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0xad8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0xb08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0xb18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0xb28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0xb38",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0xb58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_60",
            "offset": "0xb68",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_58",
            "offset": "0xb70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xb78",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0xbc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0xbd0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0xbe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0xbf8",
            "size": "0x8",
            "type": "void *"
          }
        ],
        "return_type": "_QWORD *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
            "type": "_QWORD *"
          },
          {
            "name": "arg2",
            "type": "__int128 *"
          },
          {
            "name": "arg3",
            "type": "__int64 *"
          },
          {
            "name": "Src",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 400
      }
    },
    {
      "addr": "0x1422FBFF0",
      "asm": {
        "name": "sub_1422FBFF0",
        "start_ea": "0x1422fbff0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1422fc71b",
            "instruction": "mov [rbp+820h+var_398], 0"
          },
          {
            "addr": "1422fc722",
            "instruction": "mov qword ptr [rbp+820h+var_160+8], 0"
          },
          {
            "addr": "1422fc72d",
            "instruction": "lea rax, off_150392D90",
            "refs": [
              {
                "addr": "0x150392d90",
                "name": "off_150392D90"
              }
            ]
          },
          {
            "addr": "1422fc734",
            "instruction": "mov qword ptr [rbp+820h+var_160], rax"
          },
          {
            "addr": "1422fc73b",
            "instruction": "cmp cs:qword_153958688, 0",
            "refs": [
              {
                "addr": "0x153958688",
                "name": "qword_153958688"
              }
            ]
          },
          {
            "addr": "1422fc743",
            "instruction": "jnz short loc_1422FC74B",
            "refs": [
              {
                "addr": "0x1422fc74b",
                "name": "loc_1422FC74B"
              }
            ]
          },
          {
            "addr": "1422fc745",
            "instruction": "call sub_14092AC20",
            "label": "loc_1422FC745",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "1422fc74a",
            "instruction": "nop"
          },
          {
            "addr": "1422fc74b",
            "instruction": "lea rbx, [rbp+820h+var_4F8]",
            "label": "loc_1422FC74B"
          },
          {
            "addr": "1422fc752",
            "instruction": "add r14, 140h"
          },
          {
            "addr": "1422fc759",
            "instruction": "lea rax, sub_142371040",
            "refs": [
              {
                "addr": "0x142371040",
                "name": "sub_142371040"
              }
            ]
          },
          {
            "addr": "1422fc760",
            "instruction": "mov [rbp+820h+var_320], rax"
          },
          {
            "addr": "1422fc767",
            "instruction": "mov [rbp+820h+var_318], 0"
          },
          {
            "addr": "1422fc772",
            "instruction": "mov dword ptr [rbp+820h+var_310], 0EADCF076h"
          },
          {
            "addr": "1422fc77c",
            "instruction": "mov byte ptr [rbp+820h+var_310+4], 4"
          },
          {
            "addr": "1422fc783",
            "instruction": "mov [rbp+820h+var_330], rdi"
          },
          {
            "addr": "1422fc78a",
            "instruction": "mov [rbp+820h+var_308], r14"
          },
          {
            "addr": "1422fc791",
            "instruction": "mov [rbp+820h+var_300], 0"
          },
          {
            "addr": "1422fc79c",
            "instruction": "lea rax, sub_142371020",
            "refs": [
              {
                "addr": "0x142371020",
                "name": "sub_142371020"
              }
            ]
          },
          {
            "addr": "1422fc7a3",
            "instruction": "mov [rbp+820h+var_2F8], rax"
          },
          {
            "addr": "1422fc7aa",
            "instruction": "lea rcx, [rbp+820h+var_7D0]"
          },
          {
            "addr": "1422fc7ae",
            "instruction": "lea r8, [rbp+820h+var_330]"
          },
          {
            "addr": "1422fc7b5",
            "instruction": "lea rdi, [rbp+820h+var_160]"
          },
          {
            "addr": "1422fc7bc",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "1422fc7bf",
            "instruction": "mov r9, rdi"
          },
          {
            "addr": "1422fc7c2",
            "instruction": "call sub_142C7DEA0",
            "refs": [
              {
                "addr": "0x142c7dea0",
                "name": "sub_142C7DEA0"
              }
            ]
          },
          {
            "addr": "1422fc7c7",
            "instruction": "nop"
          },
          {
            "addr": "1422fc7c8",
            "instruction": "test al, al"
          },
          {
            "addr": "1422fc7ca",
            "instruction": "jz short loc_1422FC7F2",
            "refs": [
              {
                "addr": "0x1422fc7f2",
                "name": "loc_1422FC7F2"
              }
            ]
          },
          {
            "addr": "1422fc7cc",
            "instruction": "cmp [rbp+820h+var_398], 1"
          },
          {
            "addr": "1422fc7d3",
            "instruction": "jnz loc_1422FC8CF",
            "refs": [
              {
                "addr": "0x1422fc8cf",
                "name": "loc_1422FC8CF"
              }
            ]
          },
          {
            "addr": "1422fc7d9",
            "instruction": "lea rcx, [rbp+820h+var_450]"
          },
          {
            "addr": "1422fc7e0",
            "instruction": "lea rdx, [rbp+820h+var_270]"
          },
          {
            "addr": "1422fc7e7",
            "instruction": "call sub_140B4E930",
            "refs": [
              {
                "addr": "0x140b4e930",
                "name": "sub_140B4E930"
              }
            ]
          },
          {
            "addr": "1422fc7ec",
            "instruction": "nop"
          },
          {
            "addr": "1422fc7ed",
            "instruction": "jmp loc_1422FC8DF",
            "refs": [
              {
                "addr": "0x1422fc8df",
                "name": "loc_1422FC8DF"
              }
            ]
          },
          {
            "addr": "1422fc7f2",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_1422FC7F2",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fc7f9",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fc7fc",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc800",
            "instruction": "mov edx, 38h ; '8'"
          },
          {
            "addr": "1422fc805",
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
            "addr": "1422fc80b",
            "instruction": "nop"
          },
          {
            "addr": "1422fc80c",
            "instruction": "mov rdi, rax",
            "label": "loc_1422FC80C"
          },
          {
            "addr": "1422fc80f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fc812",
            "instruction": "jz loc_1422FD9BE",
            "refs": [
              {
                "addr": "0x1422fd9be",
                "name": "loc_1422FD9BE"
              }
            ]
          },
          {
            "addr": "1422fc818",
            "instruction": "lea r14, [rdi+8]",
            "label": "loc_1422FC818"
          },
          {
            "addr": "1422fc81c",
            "instruction": "mov rax, 100000001h"
          },
          {
            "addr": "1422fc826",
            "instruction": "mov [rdi+8], rax"
          },
          {
            "addr": "1422fc82a",
            "instruction": "lea rax, off_150271C30",
            "refs": [
              {
                "addr": "0x150271c30",
                "name": "off_150271C30"
              }
            ]
          },
          {
            "addr": "1422fc831",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "1422fc834",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fc837",
            "instruction": "movups xmmword ptr [rdi+18h], xmm0"
          },
          {
            "addr": "1422fc83b",
            "instruction": "lea rax, off_150271C50",
            "refs": [
              {
                "addr": "0x150271c50",
                "name": "off_150271C50"
              }
            ]
          },
          {
            "addr": "1422fc842",
            "instruction": "mov [rdi+10h], rax"
          },
          {
            "addr": "1422fc846",
            "instruction": "lea rax, off_150271C70",
            "refs": [
              {
                "addr": "0x150271c70",
                "name": "off_150271C70"
              }
            ]
          },
          {
            "addr": "1422fc84d",
            "instruction": "mov [rdi+28h], rax"
          },
          {
            "addr": "1422fc851",
            "instruction": "mov dword ptr [rdi+30h], 21h ; '!'"
          },
          {
            "addr": "1422fc858",
            "instruction": "mov byte ptr [rdi+34h], 1"
          },
          {
            "addr": "1422fc85c",
            "instruction": "lock inc dword ptr [rdi+8]"
          },
          {
            "addr": "1422fc860",
            "instruction": "lea rbx, [rdi+10h]"
          },
          {
            "addr": "1422fc864",
            "instruction": "lock inc dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fc868",
            "instruction": "mov [rdi+18h], rbx"
          },
          {
            "addr": "1422fc86c",
            "instruction": "mov rcx, [rdi+20h]"
          },
          {
            "addr": "1422fc870",
            "instruction": "mov [rdi+20h], rdi"
          },
          {
            "addr": "1422fc874",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fc877",
            "instruction": "jz short loc_1422FC88C",
            "refs": [
              {
                "addr": "0x1422fc88c",
                "name": "loc_1422FC88C"
              }
            ]
          },
          {
            "addr": "1422fc879",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1422fc87d",
            "instruction": "jnz short loc_1422FC88C",
            "refs": [
              {
                "addr": "0x1422fc88c",
                "name": "loc_1422FC88C"
              }
            ]
          },
          {
            "addr": "1422fc87f",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fc882",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc886",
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
            "addr": "1422fc88c",
            "instruction": "lock dec dword ptr [r14]",
            "label": "loc_1422FC88C"
          },
          {
            "addr": "1422fc890",
            "instruction": "jnz short loc_1422FC8C3",
            "refs": [
              {
                "addr": "0x1422fc8c3",
                "name": "loc_1422FC8C3"
              }
            ]
          },
          {
            "addr": "1422fc892",
            "instruction": "mov r14, rsi"
          },
          {
            "addr": "1422fc895",
            "instruction": "mov rsi, rdi"
          },
          {
            "addr": "1422fc898",
            "instruction": "add rsi, 0Ch"
          },
          {
            "addr": "1422fc89c",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fc89f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fc8a2",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc8a5",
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
            "addr": "1422fc8ab",
            "instruction": "lock dec dword ptr [rsi]"
          },
          {
            "addr": "1422fc8ae",
            "instruction": "mov rsi, r14"
          },
          {
            "addr": "1422fc8b1",
            "instruction": "jnz short loc_1422FC8C3",
            "refs": [
              {
                "addr": "0x1422fc8c3",
                "name": "loc_1422FC8C3"
              }
            ]
          },
          {
            "addr": "1422fc8b3",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fc8b6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fc8ba",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fc8bd",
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
            "addr": "1422fc8c3",
            "instruction": "mov [rsi], rbx",
            "label": "loc_1422FC8C3"
          },
          {
            "addr": "1422fc8c6",
            "instruction": "mov [rsi+8], rdi"
          },
          {
            "addr": "1422fc8ca",
            "instruction": "jmp loc_1422FD6E5",
            "refs": [
              {
                "addr": "0x1422fd6e5",
                "name": "loc_1422FD6E5"
              }
            ]
          },
          {
            "addr": "1422fc8cf",
            "instruction": "lea rdx, [rbp+820h+var_270]",
            "label": "loc_1422FC8CF"
          },
          {
            "addr": "1422fc8d6",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1422fc8d9",
            "instruction": "call sub_140B4E930",
            "refs": [
              {
                "addr": "0x140b4e930",
                "name": "sub_140B4E930"
              }
            ]
          },
          {
            "addr": "1422fc8de",
            "instruction": "nop"
          },
          {
            "addr": "1422fc8df",
            "instruction": "mov rax, [r13+28h]",
            "label": "loc_1422FC8DF"
          },
          {
            "addr": "1422fc8e3",
            "instruction": "mov rcx, [r13+30h]"
          },
          {
            "addr": "1422fc8e7",
            "instruction": "movzx edx, cx"
          },
          {
            "addr": "1422fc8ea",
            "instruction": "mov r8, rcx"
          },
          {
            "addr": "1422fc8ed",
            "instruction": "shr r8, 10h"
          },
          {
            "addr": "1422fc8f1",
            "instruction": "shr rcx, 30h"
          },
          {
            "addr": "1422fc8f5",
            "instruction": "movzx r9d, ax"
          },
          {
            "addr": "1422fc8f9",
            "instruction": "mov r10d, eax"
          },
          {
            "addr": "1422fc8fc",
            "instruction": "shr r10d, 10h"
          },
          {
            "addr": "1422fc900",
            "instruction": "shr rax, 20h"
          },
          {
            "addr": "1422fc904",
            "instruction": "mov dword ptr [rbp+820h+var_160], eax"
          },
          {
            "addr": "1422fc90a",
            "instruction": "mov dword ptr [rbp+820h+var_150], r10d"
          },
          {
            "addr": "1422fc911",
            "instruction": "mov [rbp+820h+var_140], r9d"
          },
          {
            "addr": "1422fc918",
            "instruction": "mov [rbp+820h+var_130], ecx"
          },
          {
            "addr": "1422fc91e",
            "instruction": "mov [rbp+820h+var_120], r8d"
          },
          {
            "addr": "1422fc925",
            "instruction": "mov [rbp+820h+var_110], edx"
          },
          {
            "addr": "1422fc92b",
            "instruction": "mov qword ptr [rbp+820h+var_100], 122112h"
          },
          {
            "addr": "1422fc936",
            "instruction": "mov qword ptr [rbp+820h+var_100+8], rdi"
          },
          {
            "addr": "1422fc93d",
            "instruction": "lea rbx, a08x04x04x04x08; \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x\"...",
            "refs": [
              {
                "addr": "0x1507e11d0",
                "name": "a08x04x04x04x08",
                "string": "{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}"
              }
            ]
          },
          {
            "addr": "1422fc944",
            "instruction": "mov [rbp+820h+var_200], rbx"
          },
          {
            "addr": "1422fc94b",
            "instruction": "mov [rbp+820h+var_1F8], 28h ; '('"
          },
          {
            "addr": "1422fc956",
            "instruction": "lea rcx, [rbp+820h+var_B0]; void *",
            "label": "loc_1422FC956",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "1422fc95d",
            "instruction": "lea rdx, [rbp+820h+var_200]"
          },
          {
            "addr": "1422fc964",
            "instruction": "lea r8, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fc96b",
            "instruction": "call sub_140005C70",
            "refs": [
              {
                "addr": "0x140005c70",
                "name": "sub_140005C70"
              }
            ]
          },
          {
            "addr": "1422fc970",
            "instruction": "nop"
          },
          {
            "addr": "1422fc971",
            "instruction": "lea rcx, [rbp+820h+var_330]",
            "label": "loc_1422FC971"
          },
          {
            "addr": "1422fc978",
            "instruction": "lea rdx, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fc97f",
            "instruction": "lea r8, [rbp+820h+var_270]"
          },
          {
            "addr": "1422fc986",
            "instruction": "call sub_142319CF0",
            "refs": [
              {
                "addr": "0x142319cf0",
                "name": "sub_142319CF0"
              }
            ]
          },
          {
            "addr": "1422fc98b",
            "instruction": "nop"
          },
          {
            "addr": "1422fc98c",
            "instruction": "mov r12, r15"
          },
          {
            "addr": "1422fc98f",
            "instruction": "mov rax, qword ptr [rbp+820h+var_A0+8]"
          },
          {
            "addr": "1422fc996",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "1422fc99a",
            "instruction": "jb short loc_1422FC9D4",
            "refs": [
              {
                "addr": "0x1422fc9d4",
                "name": "loc_1422FC9D4"
              }
            ]
          },
          {
            "addr": "1422fc99c",
            "instruction": "mov rcx, qword ptr [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fc9a3",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "1422fc9a7",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1422fc9ae",
            "instruction": "jb short loc_1422FC9CF",
            "refs": [
              {
                "addr": "0x1422fc9cf",
                "name": "loc_1422FC9CF"
              }
            ]
          },
          {
            "addr": "1422fc9b0",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "1422fc9b4",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fc9b8",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "1422fc9bb",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1422fc9bf",
            "instruction": "jnb loc_1422FDA5E",
            "refs": [
              {
                "addr": "0x1422fda5e",
                "name": "loc_1422FDA5E"
              }
            ]
          },
          {
            "addr": "1422fc9c5",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "1422fc9c9",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "1422fc9cc",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "1422fc9cf",
            "instruction": "call sub_1500BAE10",
            "label": "loc_1422FC9CF",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fc9d4",
            "instruction": "mov rax, [r13+28h]",
            "label": "loc_1422FC9D4"
          },
          {
            "addr": "1422fc9d8",
            "instruction": "mov rcx, [r13+30h]"
          },
          {
            "addr": "1422fc9dc",
            "instruction": "movzx edx, cx"
          },
          {
            "addr": "1422fc9df",
            "instruction": "mov r8, rcx"
          },
          {
            "addr": "1422fc9e2",
            "instruction": "shr r8, 10h"
          },
          {
            "addr": "1422fc9e6",
            "instruction": "shr rcx, 30h"
          },
          {
            "addr": "1422fc9ea",
            "instruction": "movzx r9d, ax"
          },
          {
            "addr": "1422fc9ee",
            "instruction": "mov r10d, eax"
          },
          {
            "addr": "1422fc9f1",
            "instruction": "shr r10d, 10h"
          },
          {
            "addr": "1422fc9f5",
            "instruction": "shr rax, 20h"
          },
          {
            "addr": "1422fc9f9",
            "instruction": "mov dword ptr [rbp+820h+var_160], eax"
          },
          {
            "addr": "1422fc9ff",
            "instruction": "mov dword ptr [rbp+820h+var_150], r10d"
          },
          {
            "addr": "1422fca06",
            "instruction": "mov [rbp+820h+var_140], r9d"
          },
          {
            "addr": "1422fca0d",
            "instruction": "mov [rbp+820h+var_130], ecx"
          },
          {
            "addr": "1422fca13",
            "instruction": "mov [rbp+820h+var_120], r8d"
          },
          {
            "addr": "1422fca1a",
            "instruction": "mov [rbp+820h+var_110], edx"
          },
          {
            "addr": "1422fca20",
            "instruction": "mov qword ptr [rbp+820h+var_B0], 122112h"
          },
          {
            "addr": "1422fca2b",
            "instruction": "mov qword ptr [rbp+820h+var_B0+8], rdi"
          },
          {
            "addr": "1422fca32",
            "instruction": "mov qword ptr [rbp+820h+var_100], rbx"
          },
          {
            "addr": "1422fca39",
            "instruction": "mov qword ptr [rbp+820h+var_100+8], 28h ; '('"
          },
          {
            "addr": "1422fca44",
            "instruction": "lea rbx, [rbp+820h+var_200]",
            "label": "loc_1422FCA44"
          },
          {
            "addr": "1422fca4b",
            "instruction": "lea rdx, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fca52",
            "instruction": "lea r8, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fca59",
            "instruction": "mov rcx, rbx; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "1422fca5c",
            "instruction": "call sub_140005C70",
            "refs": [
              {
                "addr": "0x140005c70",
                "name": "sub_140005C70"
              }
            ]
          },
          {
            "addr": "1422fca61",
            "instruction": "nop"
          },
          {
            "addr": "1422fca62",
            "instruction": "mov rcx, [r12+0F8h]"
          },
          {
            "addr": "1422fca6a",
            "instruction": "lea rdx, [rbp+820h+var_160]",
            "label": "loc_1422FCA6A"
          },
          {
            "addr": "1422fca71",
            "instruction": "lea r8, [rbp+820h+var_330]"
          },
          {
            "addr": "1422fca78",
            "instruction": "call sub_142371820",
            "refs": [
              {
                "addr": "0x142371820",
                "name": "sub_142371820"
              }
            ]
          },
          {
            "addr": "1422fca7d",
            "instruction": "nop"
          },
          {
            "addr": "1422fca7e",
            "instruction": "cmp byte ptr [rbp+820h+var_140], 0"
          },
          {
            "addr": "1422fca85",
            "instruction": "jz short loc_1422FCAC0",
            "refs": [
              {
                "addr": "0x1422fcac0",
                "name": "loc_1422FCAC0"
              }
            ]
          },
          {
            "addr": "1422fca87",
            "instruction": "mov rax, [r12+0F8h]"
          },
          {
            "addr": "1422fca8f",
            "instruction": "mov rcx, [rax+1E0h]"
          },
          {
            "addr": "1422fca96",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fca99",
            "instruction": "jz loc_1422FCC40",
            "refs": [
              {
                "addr": "0x1422fcc40",
                "name": "loc_1422FCC40"
              }
            ]
          },
          {
            "addr": "1422fca9f",
            "instruction": "mov rax, [rbp+820h+var_300]"
          },
          {
            "addr": "1422fcaa6",
            "instruction": "cmp [rbp+820h+var_2F8], 10h"
          },
          {
            "addr": "1422fcaae",
            "instruction": "jb loc_1422FCBE0",
            "refs": [
              {
                "addr": "0x1422fcbe0",
                "name": "loc_1422FCBE0"
              }
            ]
          },
          {
            "addr": "1422fcab4",
            "instruction": "mov rdx, [rbp+820h+var_310]"
          },
          {
            "addr": "1422fcabb",
            "instruction": "jmp loc_1422FCBE7",
            "refs": [
              {
                "addr": "0x1422fcbe7",
                "name": "loc_1422FCBE7"
              }
            ]
          },
          {
            "addr": "1422fcac0",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_1422FCAC0",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fcac7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fcaca",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fcace",
            "instruction": "mov edx, 48h ; 'H'",
            "label": "loc_1422FCACE"
          },
          {
            "addr": "1422fcad3",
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
            "addr": "1422fcad9",
            "instruction": "nop"
          },
          {
            "addr": "1422fcada",
            "instruction": "mov rbx, rax",
            "label": "loc_1422FCADA"
          },
          {
            "addr": "1422fcadd",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fcae0",
            "instruction": "jz loc_1422FD9FF",
            "refs": [
              {
                "addr": "0x1422fd9ff",
                "name": "loc_1422FD9FF"
              }
            ]
          },
          {
            "addr": "1422fcae6",
            "instruction": "lea r14, [rbx+8]",
            "label": "loc_1422FCAE6"
          },
          {
            "addr": "1422fcaea",
            "instruction": "mov rax, 100000001h"
          },
          {
            "addr": "1422fcaf4",
            "instruction": "mov [rbx+8], rax"
          },
          {
            "addr": "1422fcaf8",
            "instruction": "lea rax, off_15035B9D0",
            "refs": [
              {
                "addr": "0x15035b9d0",
                "name": "off_15035B9D0"
              }
            ]
          },
          {
            "addr": "1422fcaff",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "1422fcb02",
            "instruction": "mov dword ptr [rbx+30h], 68h ; 'h'"
          },
          {
            "addr": "1422fcb09",
            "instruction": "lea rax, off_1502723F0",
            "refs": [
              {
                "addr": "0x1502723f0",
                "name": "off_1502723F0"
              }
            ]
          },
          {
            "addr": "1422fcb10",
            "instruction": "mov [rbx+38h], rax"
          },
          {
            "addr": "1422fcb14",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fcb17",
            "instruction": "movups xmmword ptr [rbx+18h], xmm0"
          },
          {
            "addr": "1422fcb1b",
            "instruction": "lea rax, off_15035B9F0",
            "refs": [
              {
                "addr": "0x15035b9f0",
                "name": "off_15035B9F0"
              }
            ]
          },
          {
            "addr": "1422fcb22",
            "instruction": "mov [rbx+10h], rax"
          },
          {
            "addr": "1422fcb26",
            "instruction": "lea rax, off_15035BA10",
            "refs": [
              {
                "addr": "0x15035ba10",
                "name": "off_15035BA10"
              }
            ]
          },
          {
            "addr": "1422fcb2d",
            "instruction": "mov [rbx+28h], rax"
          },
          {
            "addr": "1422fcb31",
            "instruction": "mov byte ptr [rbx+40h], 1"
          },
          {
            "addr": "1422fcb35",
            "instruction": "lock inc dword ptr [rbx+8]"
          },
          {
            "addr": "1422fcb39",
            "instruction": "lea rdi, [rbx+10h]"
          },
          {
            "addr": "1422fcb3d",
            "instruction": "lock inc dword ptr [rbx+0Ch]"
          },
          {
            "addr": "1422fcb41",
            "instruction": "mov [rbx+18h], rdi"
          },
          {
            "addr": "1422fcb45",
            "instruction": "mov rcx, [rbx+20h]"
          },
          {
            "addr": "1422fcb49",
            "instruction": "mov [rbx+20h], rbx"
          },
          {
            "addr": "1422fcb4d",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fcb50",
            "instruction": "jz short loc_1422FCB65",
            "refs": [
              {
                "addr": "0x1422fcb65",
                "name": "loc_1422FCB65"
              }
            ]
          },
          {
            "addr": "1422fcb52",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1422fcb56",
            "instruction": "jnz short loc_1422FCB65",
            "refs": [
              {
                "addr": "0x1422fcb65",
                "name": "loc_1422FCB65"
              }
            ]
          },
          {
            "addr": "1422fcb58",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fcb5b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fcb5f",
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
            "addr": "1422fcb65",
            "instruction": "lock dec dword ptr [r14]",
            "label": "loc_1422FCB65"
          },
          {
            "addr": "1422fcb69",
            "instruction": "jnz short loc_1422FCB9C",
            "refs": [
              {
                "addr": "0x1422fcb9c",
                "name": "loc_1422FCB9C"
              }
            ]
          },
          {
            "addr": "1422fcb6b",
            "instruction": "mov r14, rsi"
          },
          {
            "addr": "1422fcb6e",
            "instruction": "mov rsi, rbx"
          },
          {
            "addr": "1422fcb71",
            "instruction": "add rsi, 0Ch"
          },
          {
            "addr": "1422fcb75",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "1422fcb78",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fcb7b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1422fcb7e",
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
            "addr": "1422fcb84",
            "instruction": "lock dec dword ptr [rsi]"
          },
          {
            "addr": "1422fcb87",
            "instruction": "mov rsi, r14"
          },
          {
            "addr": "1422fcb8a",
            "instruction": "jnz short loc_1422FCB9C",
            "refs": [
              {
                "addr": "0x1422fcb9c",
                "name": "loc_1422FCB9C"
              }
            ]
          },
          {
            "addr": "1422fcb8c",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "1422fcb8f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fcb93",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1422fcb96",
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
            "addr": "1422fcb9c",
            "instruction": "mov qword ptr [rbp+820h+var_B0], rdi",
            "label": "loc_1422FCB9C"
          },
          {
            "addr": "1422fcba3",
            "instruction": "mov qword ptr [rbp+820h+var_B0+8], rbx"
          },
          {
            "addr": "1422fcbaa",
            "instruction": "mov rcx, [r12+0F8h]"
          },
          {
            "addr": "1422fcbb2",
            "instruction": "lea rdx, [rbp+820h+var_100]",
            "label": "loc_1422FCBB2"
          },
          {
            "addr": "1422fcbb9",
            "instruction": "call sub_142371EA0",
            "refs": [
              {
                "addr": "0x142371ea0",
                "name": "sub_142371EA0"
              }
            ]
          },
          {
            "addr": "1422fcbbe",
            "instruction": "nop"
          },
          {
            "addr": "1422fcbbf",
            "instruction": "mov qword ptr [rbp+820h+var_180], rdi"
          },
          {
            "addr": "1422fcbc6",
            "instruction": "mov qword ptr [rbp+820h+var_180+8], rbx"
          },
          {
            "addr": "1422fcbcd",
            "instruction": "movaps xmm0, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fcbd4",
            "instruction": "movaps [rbp+820h+var_170], xmm0"
          },
          {
            "addr": "1422fcbdb",
            "instruction": "jmp loc_1422FCE8A",
            "refs": [
              {
                "addr": "0x1422fce8a",
                "name": "loc_1422FCE8A"
              }
            ]
          },
          {
            "addr": "1422fcbe0",
            "instruction": "lea rdx, [rbp+820h+var_310]",
            "label": "loc_1422FCBE0"
          },
          {
            "addr": "1422fcbe7",
            "instruction": "mov [rbp+820h+var_390], rdx",
            "label": "loc_1422FCBE7"
          },
          {
            "addr": "1422fcbee",
            "instruction": "mov [rbp+820h+var_388], rax"
          },
          {
            "addr": "1422fcbf5",
            "instruction": "cmp [rbp+820h+var_2D8], 10h"
          },
          {
            "addr": "1422fcbfd",
            "instruction": "jb short loc_1422FCC08",
            "refs": [
              {
                "addr": "0x1422fcc08",
                "name": "loc_1422FCC08"
              }
            ]
          },
          {
            "addr": "1422fcbff",
            "instruction": "mov rax, [rbp+820h+var_2F0]"
          },
          {
            "addr": "1422fcc06",
            "instruction": "jmp short loc_1422FCC0F",
            "refs": [
              {
                "addr": "0x1422fcc0f",
                "name": "loc_1422FCC0F"
              }
            ]
          },
          {
            "addr": "1422fcc08",
            "instruction": "lea rax, [rbp+820h+var_2F0]",
            "label": "loc_1422FCC08"
          },
          {
            "addr": "1422fcc0f",
            "instruction": "mov rdx, [rbp+820h+var_2E0]",
            "label": "loc_1422FCC0F"
          },
          {
            "addr": "1422fcc16",
            "instruction": "mov [rbp+820h+var_220], rax"
          },
          {
            "addr": "1422fcc1d",
            "instruction": "mov [rbp+820h+var_218], rdx"
          },
          {
            "addr": "1422fcc24",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fcc27",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fcc2b",
            "instruction": "lea rdx, [rbp+820h+var_220]",
            "label": "loc_1422FCC2B"
          },
          {
            "addr": "1422fcc32",
            "instruction": "lea r8, [rbp+820h+var_390]"
          },
          {
            "addr": "1422fcc39",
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
            "addr": "1422fcc3f",
            "instruction": "nop"
          },
          {
            "addr": "1422fcc40",
            "instruction": "mov r14, [r12+0E8h]",
            "label": "loc_1422FCC40"
          },
          {
            "addr": "1422fcc48",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fcc4b",
            "instruction": "movaps [rbp+820h+var_A0], xmm0"
          },
          {
            "addr": "1422fcc52",
            "instruction": "movaps [rbp+820h+var_B0], xmm0"
          },
          {
            "addr": "1422fcc59",
            "instruction": "mov r15, [rbp+820h+var_300]"
          },
          {
            "addr": "1422fcc60",
            "instruction": "cmp [rbp+820h+var_2F8], 10h"
          },
          {
            "addr": "1422fcc68",
            "instruction": "jb short loc_1422FCC73",
            "refs": [
              {
                "addr": "0x1422fcc73",
                "name": "loc_1422FCC73"
              }
            ]
          },
          {
            "addr": "1422fcc6a",
            "instruction": "mov rax, [rbp+820h+var_310]"
          },
          {
            "addr": "1422fcc71",
            "instruction": "jmp short loc_1422FCC7A",
            "refs": [
              {
                "addr": "0x1422fcc7a",
                "name": "loc_1422FCC7A"
              }
            ]
          },
          {
            "addr": "1422fcc73",
            "instruction": "lea rax, [rbp+820h+var_310]",
            "label": "loc_1422FCC73"
          },
          {
            "addr": "1422fcc7a",
            "instruction": "test r15, r15",
            "label": "loc_1422FCC7A"
          },
          {
            "addr": "1422fcc7d",
            "instruction": "js loc_1422FDA7E",
            "refs": [
              {
                "addr": "0x1422fda7e",
                "name": "loc_1422FDA7E"
              }
            ]
          },
          {
            "addr": "1422fcc83",
            "instruction": "cmp r15, 0Fh"
          },
          {
            "addr": "1422fcc87",
            "instruction": "ja short loc_1422FCCAA",
            "refs": [
              {
                "addr": "0x1422fccaa",
                "name": "loc_1422FCCAA"
              }
            ]
          },
          {
            "addr": "1422fcc89",
            "instruction": "mov qword ptr [rbp+820h+var_A0], r15"
          },
          {
            "addr": "1422fcc90",
            "instruction": "mov qword ptr [rbp+820h+var_A0+8], 0Fh"
          },
          {
            "addr": "1422fcc9b",
            "instruction": "movups xmm0, xmmword ptr [rax]"
          },
          {
            "addr": "1422fcc9e",
            "instruction": "movaps [rbp+820h+var_B0], xmm0"
          },
          {
            "addr": "1422fcca5",
            "instruction": "jmp loc_1422FCD45",
            "refs": [
              {
                "addr": "0x1422fcd45",
                "name": "loc_1422FCD45"
              }
            ]
          },
          {
            "addr": "1422fccaa",
            "instruction": "mov [rbp+820h+var_60], rax",
            "label": "loc_1422FCCAA"
          },
          {
            "addr": "1422fccb1",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "1422fccb4",
            "instruction": "or rdx, 0Fh"
          },
          {
            "addr": "1422fccb8",
            "instruction": "cmp rdx, 17h"
          },
          {
            "addr": "1422fccbc",
            "instruction": "mov edi, 16h"
          },
          {
            "addr": "1422fccc1",
            "instruction": "cmovnb rdi, rdx"
          },
          {
            "addr": "1422fccc5",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fcccc",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fcccf",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fccd3",
            "instruction": "cmp rdx, 0FFFh"
          },
          {
            "addr": "1422fccda",
            "instruction": "jb short loc_1422FCD04",
            "refs": [
              {
                "addr": "0x1422fcd04",
                "name": "loc_1422FCD04"
              }
            ]
          },
          {
            "addr": "1422fccdc",
            "instruction": "lea rdx, [rdi+28h]"
          },
          {
            "addr": "1422fcce0",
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
            "addr": "1422fcce6",
            "instruction": "nop"
          },
          {
            "addr": "1422fcce7",
            "instruction": "mov r13, rax"
          },
          {
            "addr": "1422fccea",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fcced",
            "instruction": "jz loc_1422FDA0F",
            "refs": [
              {
                "addr": "0x1422fda0f",
                "name": "loc_1422FDA0F"
              }
            ]
          },
          {
            "addr": "1422fccf3",
            "instruction": "mov rax, r13",
            "label": "loc_1422FCCF3"
          },
          {
            "addr": "1422fccf6",
            "instruction": "add r13, 27h ; '''"
          },
          {
            "addr": "1422fccfa",
            "instruction": "and r13, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "1422fccfe",
            "instruction": "mov [r13-8], rax"
          },
          {
            "addr": "1422fcd02",
            "instruction": "jmp short loc_1422FCD1B",
            "refs": [
              {
                "addr": "0x1422fcd1b",
                "name": "loc_1422FCD1B"
              }
            ]
          },
          {
            "addr": "1422fcd04",
            "instruction": "lea rdx, [rdi+1]",
            "label": "loc_1422FCD04"
          },
          {
            "addr": "1422fcd08",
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
            "addr": "1422fcd0e",
            "instruction": "nop"
          },
          {
            "addr": "1422fcd0f",
            "instruction": "mov r13, rax",
            "label": "loc_1422FCD0F"
          },
          {
            "addr": "1422fcd12",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fcd15",
            "instruction": "jz loc_1422FDA1E",
            "refs": [
              {
                "addr": "0x1422fda1e",
                "name": "loc_1422FDA1E"
              }
            ]
          },
          {
            "addr": "1422fcd1b",
            "instruction": "mov qword ptr [rbp+820h+var_B0], r13",
            "label": "loc_1422FCD1B"
          },
          {
            "addr": "1422fcd22",
            "instruction": "mov qword ptr [rbp+820h+var_A0], r15"
          },
          {
            "addr": "1422fcd29",
            "instruction": "mov qword ptr [rbp+820h+var_A0+8], rdi"
          },
          {
            "addr": "1422fcd30",
            "instruction": "inc r15"
          },
          {
            "addr": "1422fcd33",
            "instruction": "mov rcx, r13; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "1422fcd36",
            "instruction": "mov rdx, [rbp+820h+var_60]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "1422fcd3d",
            "instruction": "mov r8, r15; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "1422fcd40",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "1422fcd45",
            "instruction": "mov [rbp+820h+var_90], 1",
            "label": "loc_1422FCD45"
          },
          {
            "addr": "1422fcd4c",
            "instruction": "mov rax, [rbp+820h+var_1F0]"
          },
          {
            "addr": "1422fcd53",
            "instruction": "cmp [rbp+820h+var_1E8], 10h"
          },
          {
            "addr": "1422fcd5b",
            "instruction": "jb short loc_1422FCD64",
            "refs": [
              {
                "addr": "0x1422fcd64",
                "name": "loc_1422FCD64"
              }
            ]
          },
          {
            "addr": "1422fcd5d",
            "instruction": "mov rbx, [rbp+820h+var_200]"
          },
          {
            "addr": "1422fcd64",
            "instruction": "mov qword ptr [rbp+820h+var_100], rbx",
            "label": "loc_1422FCD64"
          },
          {
            "addr": "1422fcd6b",
            "instruction": "mov qword ptr [rbp+820h+var_100+8], rax"
          },
          {
            "addr": "1422fcd72",
            "instruction": "lea rcx, [rbp+820h+var_70]",
            "label": "loc_1422FCD72"
          },
          {
            "addr": "1422fcd79",
            "instruction": "lea rdx, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fcd80",
            "instruction": "call sub_140BA5540",
            "refs": [
              {
                "addr": "0x140ba5540",
                "name": "sub_140BA5540"
              }
            ]
          },
          {
            "addr": "1422fcd85",
            "instruction": "nop"
          },
          {
            "addr": "1422fcd86",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "1422fcd89",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "1422fcd8d",
            "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "1422fcd94",
            "instruction": "lea rcx, [rbp+820h+var_160]",
            "label": "loc_1422FCD94"
          },
          {
            "addr": "1422fcd9b",
            "instruction": "mov [rsp+8A0h+Reserved], rcx"
          },
          {
            "addr": "1422fcda0",
            "instruction": "lea rdx, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fcda7",
            "instruction": "lea r8, [rbp+820h+var_70]"
          },
          {
            "addr": "1422fcdae",
            "instruction": "lea r9, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fcdb5",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "1422fcdb8",
            "instruction": "call r10 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "1422fcdbb",
            "instruction": "nop"
          },
          {
            "addr": "1422fcdbc",
            "instruction": "cmp [rbp+820h+var_90], 1"
          },
          {
            "addr": "1422fcdc3",
            "instruction": "jnz short loc_1422FCE0A",
            "refs": [
              {
                "addr": "0x1422fce0a",
                "name": "loc_1422FCE0A"
              }
            ]
          },
          {
            "addr": "1422fcdc5",
            "instruction": "mov rax, qword ptr [rbp+820h+var_A0+8]"
          },
          {
            "addr": "1422fcdcc",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "1422fcdd0",
            "instruction": "jb short loc_1422FCE0A",
            "refs": [
              {
                "addr": "0x1422fce0a",
                "name": "loc_1422FCE0A"
              }
            ]
          },
          {
            "addr": "1422fcdd2",
            "instruction": "mov rcx, qword ptr [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fcdd9",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "1422fcddd",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1422fcde4",
            "instruction": "jb short loc_1422FCE05",
            "refs": [
              {
                "addr": "0x1422fce05",
                "name": "loc_1422FCE05"
              }
            ]
          },
          {
            "addr": "1422fcde6",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "1422fcdea",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fcdee",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "1422fcdf1",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1422fcdf5",
            "instruction": "jnb loc_1422FDA5E",
            "refs": [
              {
                "addr": "0x1422fda5e",
                "name": "loc_1422FDA5E"
              }
            ]
          },
          {
            "addr": "1422fcdfb",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "1422fcdff",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "1422fce02",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "1422fce05",
            "instruction": "call sub_1500BAE10",
            "label": "loc_1422FCE05",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fce0a",
            "instruction": "mov rcx, [r12+0F8h]",
            "label": "loc_1422FCE0A"
          },
          {
            "addr": "1422fce12",
            "instruction": "lea rdx, [rbp+820h+var_B0]",
            "label": "loc_1422FCE12"
          },
          {
            "addr": "1422fce19",
            "instruction": "lea r8, [rbp+820h+var_330]"
          },
          {
            "addr": "1422fce20",
            "instruction": "lea r9, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fce27",
            "instruction": "call sub_1423720E0",
            "refs": [
              {
                "addr": "0x1423720e0",
                "name": "sub_1423720E0"
              }
            ]
          },
          {
            "addr": "1422fce2c",
            "instruction": "nop"
          },
          {
            "addr": "1422fce2d",
            "instruction": "movups xmm0, [rbp+820h+var_F0]",
            "label": "loc_1422FCE2D"
          },
          {
            "addr": "1422fce34",
            "instruction": "movaps [rbp+820h+var_180], xmm0"
          },
          {
            "addr": "1422fce3b",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fce3e",
            "instruction": "movups [rbp+820h+var_F0], xmm0"
          },
          {
            "addr": "1422fce45",
            "instruction": "movaps xmm0, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fce4c",
            "instruction": "movaps [rbp+820h+var_170], xmm0"
          },
          {
            "addr": "1422fce53",
            "instruction": "mov rbx, qword ptr [rbp+820h+var_100+8]"
          },
          {
            "addr": "1422fce5a",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "1422fce5d",
            "instruction": "jz short loc_1422FCE8A",
            "refs": [
              {
                "addr": "0x1422fce8a",
                "name": "loc_1422FCE8A"
              }
            ]
          },
          {
            "addr": "1422fce5f",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "1422fce63",
            "instruction": "jnz short loc_1422FCE8A",
            "refs": [
              {
                "addr": "0x1422fce8a",
                "name": "loc_1422FCE8A"
              }
            ]
          },
          {
            "addr": "1422fce65",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "1422fce68",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fce6b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1422fce6e",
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
            "addr": "1422fce74",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "1422fce78",
            "instruction": "jnz short loc_1422FCE8A",
            "refs": [
              {
                "addr": "0x1422fce8a",
                "name": "loc_1422FCE8A"
              }
            ]
          },
          {
            "addr": "1422fce7a",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "1422fce7d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fce81",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1422fce84",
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
            "addr": "1422fce8a",
            "instruction": "cmp byte ptr [rbp+820h+var_140], 1",
            "label": "loc_1422FCE8A"
          },
          {
            "addr": "1422fce91",
            "instruction": "jnz short loc_1422FCED8",
            "refs": [
              {
                "addr": "0x1422fced8",
                "name": "loc_1422FCED8"
              }
            ]
          },
          {
            "addr": "1422fce93",
            "instruction": "mov rax, [rbp+820h+var_148]"
          },
          {
            "addr": "1422fce9a",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "1422fce9e",
            "instruction": "jb short loc_1422FCED8",
            "refs": [
              {
                "addr": "0x1422fced8",
                "name": "loc_1422FCED8"
              }
            ]
          },
          {
            "addr": "1422fcea0",
            "instruction": "mov rcx, qword ptr [rbp+820h+var_160]"
          },
          {
            "addr": "1422fcea7",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "1422fceab",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1422fceb2",
            "instruction": "jb short loc_1422FCED3",
            "refs": [
              {
                "addr": "0x1422fced3",
                "name": "loc_1422FCED3"
              }
            ]
          },
          {
            "addr": "1422fceb4",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "1422fceb8",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fcebc",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "1422fcebf",
            "instruction": "cmp rcx, 20h ; ' '"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x348",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_870",
            "offset": "0x358",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7F0",
            "offset": "0x3d8",
            "size": "0x20",
            "type": "size_t[4]"
          },
          {
            "name": "var_7D0",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x408",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_7B8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7A8",
            "offset": "0x420",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A8",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A0",
            "offset": "0x528",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_698",
            "offset": "0x530",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_518",
            "offset": "0x6b0",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_516",
            "offset": "0x6b2",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_510",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_508",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_500",
            "offset": "0x6c8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4F8",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x6d8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x700",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_4B8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x728",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_478",
            "offset": "0x750",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_468",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x770",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_454",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_450",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x780",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_440",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_430",
            "offset": "0x798",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_420",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_410",
            "offset": "0x7b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x7e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Block",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_3C0",
            "offset": "0x808",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x810",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x818",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3AC",
            "offset": "0x81c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A4",
            "offset": "0x824",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x830",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_390",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x878",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_340",
            "offset": "0x888",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x898",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_320",
            "offset": "0x8a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x8b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x8b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x8c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x8d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x8e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x8f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x8f8",
            "size": "0x60",
            "type": "char[96]"
          },
          {
            "name": "var_270",
            "offset": "0x958",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x970",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x978",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x998",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x9a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x9a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x9b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x9b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x9c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x9c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x9d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x9e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x9f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C8",
            "offset": "0xa00",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0xa08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0xa18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0xa28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa40",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_180",
            "offset": "0xa48",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_160",
            "offset": "0xa68",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0xa78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xa80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xa88",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_130",
            "offset": "0xa98",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_128",
            "offset": "0xaa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xaa8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_110",
            "offset": "0xab8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_100",
            "offset": "0xac8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0xad8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0xb08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0xb18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0xb28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0xb38",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0xb58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_60",
            "offset": "0xb68",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_58",
            "offset": "0xb70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xb78",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0xbc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0xbd0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0xbe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0xbf8",
            "size": "0x8",
            "type": "void *"
          }
        ],
        "return_type": "_QWORD *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
            "type": "_QWORD *"
          },
          {
            "name": "arg2",
            "type": "__int128 *"
          },
          {
            "name": "arg3",
            "type": "__int64 *"
          },
          {
            "name": "Src",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 800
      }
    },
    {
      "addr": "0x1422FBFF0",
      "asm": {
        "name": "sub_1422FBFF0",
        "start_ea": "0x1422fbff0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1422fcec3",
            "instruction": "jnb loc_1422FDA5E",
            "refs": [
              {
                "addr": "0x1422fda5e",
                "name": "loc_1422FDA5E"
              }
            ]
          },
          {
            "addr": "1422fcec9",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "1422fcecd",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "1422fced0",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "1422fced3",
            "instruction": "call sub_1500BAE10",
            "label": "loc_1422FCED3",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fced8",
            "instruction": "mov rax, [rbp+820h+var_1E8]",
            "label": "loc_1422FCED8"
          },
          {
            "addr": "1422fcedf",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "1422fcee3",
            "instruction": "jb short loc_1422FCF1D",
            "refs": [
              {
                "addr": "0x1422fcf1d",
                "name": "loc_1422FCF1D"
              }
            ]
          },
          {
            "addr": "1422fcee5",
            "instruction": "mov rcx, [rbp+820h+var_200]"
          },
          {
            "addr": "1422fceec",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "1422fcef0",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1422fcef7",
            "instruction": "jb short loc_1422FCF18",
            "refs": [
              {
                "addr": "0x1422fcf18",
                "name": "loc_1422FCF18"
              }
            ]
          },
          {
            "addr": "1422fcef9",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "1422fcefd",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fcf01",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "1422fcf04",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1422fcf08",
            "instruction": "jnb loc_1422FDA5E",
            "refs": [
              {
                "addr": "0x1422fda5e",
                "name": "loc_1422FDA5E"
              }
            ]
          },
          {
            "addr": "1422fcf0e",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "1422fcf12",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "1422fcf15",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "1422fcf18",
            "instruction": "call sub_1500BAE10",
            "label": "loc_1422FCF18",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fcf1d",
            "instruction": "lea rcx, [rbp+820h+var_170]",
            "label": "loc_1422FCF1D"
          },
          {
            "addr": "1422fcf24",
            "instruction": "mov rax, 0BB994DF42F2409A3h"
          },
          {
            "addr": "1422fcf2e",
            "instruction": "mov [rbp+820h+var_220], rax"
          },
          {
            "addr": "1422fcf35",
            "instruction": "lea rax, asc_150B8482D+0Fh; \"-\""
          },
          {
            "addr": "1422fcf3c",
            "instruction": "mov [rbp+820h+var_218], rax"
          },
          {
            "addr": "1422fcf43",
            "instruction": "mov [rbp+820h+var_210], 1"
          },
          {
            "addr": "1422fcf4e",
            "instruction": "mov [rbp+820h+var_208], 0CAh"
          },
          {
            "addr": "1422fcf58",
            "instruction": "lea rax, off_1503867E8",
            "refs": [
              {
                "addr": "0x1503867e8",
                "name": "off_1503867E8"
              }
            ]
          },
          {
            "addr": "1422fcf5f",
            "instruction": "mov [rbp+820h+var_390], rax"
          },
          {
            "addr": "1422fcf66",
            "instruction": "lea rax, sub_140CE7750",
            "refs": [
              {
                "addr": "0x140ce7750",
                "name": "sub_140CE7750"
              }
            ]
          },
          {
            "addr": "1422fcf6d",
            "instruction": "mov [rbp+820h+var_388], rax"
          },
          {
            "addr": "1422fcf74",
            "instruction": "mov rdx, [r12+18h]"
          },
          {
            "addr": "1422fcf79",
            "instruction": "lea r8, [rbp+820h+var_390]"
          },
          {
            "addr": "1422fcf80",
            "instruction": "lea r9, [rbp+820h+var_220]"
          },
          {
            "addr": "1422fcf87",
            "instruction": "call sub_14231A000",
            "refs": [
              {
                "addr": "0x14231a000",
                "name": "sub_14231A000"
              }
            ]
          },
          {
            "addr": "1422fcf8c",
            "instruction": "mov rbx, [r12+18h]"
          },
          {
            "addr": "1422fcf91",
            "instruction": "lea rax, aBedrockThreadi_73; \"Bedrock::Threading::Async<NetherNet::ES\"...",
            "refs": [
              {
                "addr": "0x150ba1111",
                "name": "aBedrockThreadi_73",
                "string": "Bedrock::Threading::Async<NetherNet::ESessionError> __cdecl JsonRpc::WebRtcComponent::sendJsonRpcSignal(NetherNet::NetworkID, NetherNet::NetworkID, const std::string &)"
              }
            ]
          },
          {
            "addr": "1422fcf98",
            "instruction": "mov [rbp+820h+var_200], rax"
          },
          {
            "addr": "1422fcf9f",
            "instruction": "mov [rbp+820h+var_1F8], 0A8h"
          },
          {
            "addr": "1422fcfaa",
            "instruction": "lea rax, aDAWork1SHandhe_86; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src/common\"...",
            "refs": [
              {
                "addr": "0x15085bc5d",
                "name": "aDAWork1SHandhe_86",
                "string": "D:\\a\\_work\\1\\s\\handheld/src/common/network/services/signaling/WebRtcComponent.cpp"
              }
            ]
          },
          {
            "addr": "1422fcfb1",
            "instruction": "mov [rbp+820h+var_1F0], rax"
          },
          {
            "addr": "1422fcfb8",
            "instruction": "mov [rbp+820h+var_1E8], 51h ; 'Q'"
          },
          {
            "addr": "1422fcfc3",
            "instruction": "movaps xmm0, cs:xmmword_150390CA0",
            "refs": [
              {
                "addr": "0x150390ca0",
                "name": "xmmword_150390CA0"
              }
            ]
          },
          {
            "addr": "1422fcfca",
            "instruction": "movups [rbp+820h+var_1E0], xmm0"
          },
          {
            "addr": "1422fcfd1",
            "instruction": "mov [rbp+820h+var_1D0], 0"
          },
          {
            "addr": "1422fcfd8",
            "instruction": "mov [rbp+820h+var_1C8], 0"
          },
          {
            "addr": "1422fcfe3",
            "instruction": "mov rdi, qword ptr [rbp+820h+var_180]"
          },
          {
            "addr": "1422fcfea",
            "instruction": "mov r14, qword ptr [rbp+820h+var_180+8]"
          },
          {
            "addr": "1422fcff1",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fcff4",
            "instruction": "movaps [rbp+820h+var_180], xmm0"
          },
          {
            "addr": "1422fcffb",
            "instruction": "mov qword ptr [rbp+820h+var_100+8], 0"
          },
          {
            "addr": "1422fd006",
            "instruction": "lea rax, off_150391D90",
            "refs": [
              {
                "addr": "0x150391d90",
                "name": "off_150391D90"
              }
            ]
          },
          {
            "addr": "1422fd00d",
            "instruction": "mov qword ptr [rbp+820h+var_100], rax"
          },
          {
            "addr": "1422fd014",
            "instruction": "movaps [rbp+820h+var_240], xmm0"
          },
          {
            "addr": "1422fd01b",
            "instruction": "movaps [rbp+820h+var_250], xmm0"
          },
          {
            "addr": "1422fd022",
            "instruction": "mov qword ptr [rbp+820h+var_C0], rdi"
          },
          {
            "addr": "1422fd029",
            "instruction": "mov qword ptr [rbp+820h+var_C0+8], r14"
          },
          {
            "addr": "1422fd030",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fd037",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fd03a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd03e",
            "instruction": "mov edx, 1B0h",
            "label": "loc_1422FD03E"
          },
          {
            "addr": "1422fd043",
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
            "addr": "1422fd049",
            "instruction": "nop"
          },
          {
            "addr": "1422fd04a",
            "instruction": "mov r12, rax",
            "label": "loc_1422FD04A"
          },
          {
            "addr": "1422fd04d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd050",
            "instruction": "jz loc_1422FD9CE",
            "refs": [
              {
                "addr": "0x1422fd9ce",
                "name": "loc_1422FD9CE"
              }
            ]
          },
          {
            "addr": "1422fd056",
            "instruction": "mov rax, 100000001h",
            "label": "loc_1422FD056"
          },
          {
            "addr": "1422fd060",
            "instruction": "mov [r12+8], rax"
          },
          {
            "addr": "1422fd065",
            "instruction": "lea rax, off_150277C40",
            "refs": [
              {
                "addr": "0x150277c40",
                "name": "off_150277C40"
              }
            ]
          },
          {
            "addr": "1422fd06c",
            "instruction": "mov [r12], rax"
          },
          {
            "addr": "1422fd070",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fd073",
            "instruction": "movaps [rbp+820h+var_70], xmm0"
          },
          {
            "addr": "1422fd07a",
            "instruction": "test r14, r14"
          },
          {
            "addr": "1422fd07d",
            "instruction": "jz short loc_1422FD094",
            "refs": [
              {
                "addr": "0x1422fd094",
                "name": "loc_1422FD094"
              }
            ]
          },
          {
            "addr": "1422fd07f",
            "instruction": "lock inc dword ptr [r14+8]"
          },
          {
            "addr": "1422fd084",
            "instruction": "mov rdi, qword ptr [rbp+820h+var_C0]"
          },
          {
            "addr": "1422fd08b",
            "instruction": "mov r15, qword ptr [rbp+820h+var_C0+8]"
          },
          {
            "addr": "1422fd092",
            "instruction": "jmp short loc_1422FD097",
            "refs": [
              {
                "addr": "0x1422fd097",
                "name": "loc_1422FD097"
              }
            ]
          },
          {
            "addr": "1422fd094",
            "instruction": "xor r15d, r15d",
            "label": "loc_1422FD094"
          },
          {
            "addr": "1422fd097",
            "instruction": "mov qword ptr [rbp+820h+var_70], rdi",
            "label": "loc_1422FD097"
          },
          {
            "addr": "1422fd09e",
            "instruction": "mov qword ptr [rbp+820h+var_70+8], r15"
          },
          {
            "addr": "1422fd0a5",
            "instruction": "movaps [rbp+820h+var_B0], xmm0"
          },
          {
            "addr": "1422fd0ac",
            "instruction": "mov rax, qword ptr [rbp+820h+var_100]"
          },
          {
            "addr": "1422fd0b3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd0b6",
            "instruction": "jz short loc_1422FD0D8",
            "refs": [
              {
                "addr": "0x1422fd0d8",
                "name": "loc_1422FD0D8"
              }
            ]
          },
          {
            "addr": "1422fd0b8",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd0bb",
            "instruction": "lea rcx, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fd0c2",
            "instruction": "lea rdx, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fd0c9",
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
            "addr": "1422fd0cf",
            "instruction": "mov rax, qword ptr [rbp+820h+var_100]"
          },
          {
            "addr": "1422fd0d6",
            "instruction": "jmp short loc_1422FD0DA",
            "refs": [
              {
                "addr": "0x1422fd0da",
                "name": "loc_1422FD0DA"
              }
            ]
          },
          {
            "addr": "1422fd0d8",
            "instruction": "xor eax, eax",
            "label": "loc_1422FD0D8"
          },
          {
            "addr": "1422fd0da",
            "instruction": "mov qword ptr [rbp+820h+var_100], 0",
            "label": "loc_1422FD0DA"
          },
          {
            "addr": "1422fd0e5",
            "instruction": "mov qword ptr [rbp+820h+var_B0], rax"
          },
          {
            "addr": "1422fd0ec",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "1422fd0ef",
            "instruction": "jz loc_1422FD9B8",
            "refs": [
              {
                "addr": "0x1422fd9b8",
                "name": "loc_1422FD9B8"
              }
            ]
          },
          {
            "addr": "1422fd0f5",
            "instruction": "mov [rbp+820h+var_60], r12"
          },
          {
            "addr": "1422fd0fc",
            "instruction": "lea r14, [r12+10h]"
          },
          {
            "addr": "1422fd101",
            "instruction": "lea r8, [rbp+820h+var_200]",
            "label": "loc_1422FD101"
          },
          {
            "addr": "1422fd108",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "1422fd10b",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "1422fd10e",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "1422fd111",
            "instruction": "call sub_140FF9380",
            "refs": [
              {
                "addr": "0x140ff9380",
                "name": "sub_140FF9380"
              }
            ]
          },
          {
            "addr": "1422fd116",
            "instruction": "nop"
          },
          {
            "addr": "1422fd117",
            "instruction": "xorps xmm6, xmm6",
            "label": "loc_1422FD117"
          },
          {
            "addr": "1422fd11a",
            "instruction": "movaps [rbp+820h+var_160], xmm6"
          },
          {
            "addr": "1422fd121",
            "instruction": "mov rax, qword ptr [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fd128",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd12b",
            "instruction": "jz short loc_1422FD14D",
            "refs": [
              {
                "addr": "0x1422fd14d",
                "name": "loc_1422FD14D"
              }
            ]
          },
          {
            "addr": "1422fd12d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd130",
            "instruction": "lea rcx, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fd137",
            "instruction": "lea rdx, [rbp+820h+var_160]"
          },
          {
            "addr": "1422fd13e",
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
            "addr": "1422fd144",
            "instruction": "mov rax, qword ptr [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fd14b",
            "instruction": "jmp short loc_1422FD14F",
            "refs": [
              {
                "addr": "0x1422fd14f",
                "name": "loc_1422FD14F"
              }
            ]
          },
          {
            "addr": "1422fd14d",
            "instruction": "xor eax, eax",
            "label": "loc_1422FD14D"
          },
          {
            "addr": "1422fd14f",
            "instruction": "mov r13, [rbp+820h+var_60]",
            "label": "loc_1422FD14F"
          },
          {
            "addr": "1422fd156",
            "instruction": "mov qword ptr [rbp+820h+var_B0], 0"
          },
          {
            "addr": "1422fd161",
            "instruction": "mov qword ptr [rbp+820h+var_160], rax"
          },
          {
            "addr": "1422fd168",
            "instruction": "movups xmmword ptr [r13+0A8h], xmm6"
          },
          {
            "addr": "1422fd170",
            "instruction": "lea rcx, off_150272B00",
            "refs": [
              {
                "addr": "0x150272b00",
                "name": "off_150272B00"
              }
            ]
          },
          {
            "addr": "1422fd177",
            "instruction": "mov [r13+0A0h], rcx"
          },
          {
            "addr": "1422fd17e",
            "instruction": "lea rcx, off_150391D30",
            "refs": [
              {
                "addr": "0x150391d30",
                "name": "off_150391D30"
              }
            ]
          },
          {
            "addr": "1422fd185",
            "instruction": "mov [r13+0B8h], rcx"
          },
          {
            "addr": "1422fd18c",
            "instruction": "movups xmmword ptr [r13+0C0h], xmm6"
          },
          {
            "addr": "1422fd194",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd197",
            "instruction": "jz short loc_1422FD1B9",
            "refs": [
              {
                "addr": "0x1422fd1b9",
                "name": "loc_1422FD1B9"
              }
            ]
          },
          {
            "addr": "1422fd199",
            "instruction": "lea rdx, [r13+0C0h]"
          },
          {
            "addr": "1422fd1a0",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd1a3",
            "instruction": "lea rcx, [rbp+820h+var_160]"
          },
          {
            "addr": "1422fd1aa",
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
            "addr": "1422fd1b0",
            "instruction": "mov rax, qword ptr [rbp+820h+var_160]"
          },
          {
            "addr": "1422fd1b7",
            "instruction": "jmp short loc_1422FD1BB",
            "refs": [
              {
                "addr": "0x1422fd1bb",
                "name": "loc_1422FD1BB"
              }
            ]
          },
          {
            "addr": "1422fd1b9",
            "instruction": "xor eax, eax",
            "label": "loc_1422FD1B9"
          },
          {
            "addr": "1422fd1bb",
            "instruction": "mov qword ptr [rbp+820h+var_160], 0",
            "label": "loc_1422FD1BB"
          },
          {
            "addr": "1422fd1c6",
            "instruction": "mov [r13+0C0h], rax"
          },
          {
            "addr": "1422fd1cd",
            "instruction": "mov dword ptr [r13+100h], 0"
          },
          {
            "addr": "1422fd1d8",
            "instruction": "lea rax, off_150272280",
            "refs": [
              {
                "addr": "0x150272280",
                "name": "off_150272280"
              }
            ]
          },
          {
            "addr": "1422fd1df",
            "instruction": "mov [r13+108h], rax"
          },
          {
            "addr": "1422fd1e6",
            "instruction": "mov byte ptr [r13+110h], 1"
          },
          {
            "addr": "1422fd1ee",
            "instruction": "mov byte ptr [r13+11Ch], 0"
          },
          {
            "addr": "1422fd1f6",
            "instruction": "lea rax, off_150391CB0",
            "refs": [
              {
                "addr": "0x150391cb0",
                "name": "off_150391CB0"
              }
            ]
          },
          {
            "addr": "1422fd1fd",
            "instruction": "mov [r13+10h], rax"
          },
          {
            "addr": "1422fd201",
            "instruction": "lea rax, off_150391CE0",
            "refs": [
              {
                "addr": "0x150391ce0",
                "name": "off_150391CE0"
              }
            ]
          },
          {
            "addr": "1422fd208",
            "instruction": "mov [r13+0A0h], rax"
          },
          {
            "addr": "1422fd20f",
            "instruction": "lea rax, off_150391D00",
            "refs": [
              {
                "addr": "0x150391d00",
                "name": "off_150391D00"
              }
            ]
          },
          {
            "addr": "1422fd216",
            "instruction": "mov [r13+0B8h], rax"
          },
          {
            "addr": "1422fd21d",
            "instruction": "lea rcx, [r13+120h]; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "1422fd224",
            "instruction": "mov dword ptr [r13+120h], 0"
          },
          {
            "addr": "1422fd22f",
            "instruction": "movups xmmword ptr [r13+128h], xmm6"
          },
          {
            "addr": "1422fd237",
            "instruction": "movups xmmword ptr [r13+138h], xmm6"
          },
          {
            "addr": "1422fd23f",
            "instruction": "movups xmmword ptr [r13+148h], xmm6"
          },
          {
            "addr": "1422fd247",
            "instruction": "movups xmmword ptr [r13+158h], xmm6"
          },
          {
            "addr": "1422fd24f",
            "instruction": "mov qword ptr [r13+168h], 0"
          },
          {
            "addr": "1422fd25a",
            "instruction": "mov edx, 2; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "1422fd25f",
            "instruction": "call _Mtx_init_in_situ",
            "refs": [
              {
                "addr": "0x1500ca900",
                "name": "_Mtx_init_in_situ"
              }
            ]
          },
          {
            "addr": "1422fd264",
            "instruction": "xor eax, eax"
          },
          {
            "addr": "1422fd266",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fd269",
            "instruction": "setz al"
          },
          {
            "addr": "1422fd26c",
            "instruction": "mov [r13+170h], eax"
          },
          {
            "addr": "1422fd273",
            "instruction": "movups xmmword ptr [r13+178h], xmm6"
          },
          {
            "addr": "1422fd27b",
            "instruction": "movups xmmword ptr [r13+181h], xmm6"
          },
          {
            "addr": "1422fd283",
            "instruction": "mov [r13+198h], rdi"
          },
          {
            "addr": "1422fd28a",
            "instruction": "mov [r13+1A0h], r15"
          },
          {
            "addr": "1422fd291",
            "instruction": "movaps [rbp+820h+var_70], xmm6"
          },
          {
            "addr": "1422fd298",
            "instruction": "mov qword ptr [r13+1A8h], 0"
          },
          {
            "addr": "1422fd2a3",
            "instruction": "cmp qword ptr [r13+0C0h], 0"
          },
          {
            "addr": "1422fd2ab",
            "instruction": "jnz short loc_1422FD2BA",
            "refs": [
              {
                "addr": "0x1422fd2ba",
                "name": "loc_1422FD2BA"
              }
            ]
          },
          {
            "addr": "1422fd2ad",
            "instruction": "mov rax, cs:qword_1539CAAE0",
            "refs": [
              {
                "addr": "0x1539caae0",
                "name": "qword_1539CAAE0"
              }
            ]
          },
          {
            "addr": "1422fd2b4",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1422fd2ba",
            "instruction": "mov rax, qword ptr [rbp+820h+var_B0]",
            "label": "loc_1422FD2BA"
          },
          {
            "addr": "1422fd2c1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd2c4",
            "instruction": "jz short loc_1422FD2D7",
            "refs": [
              {
                "addr": "0x1422fd2d7",
                "name": "loc_1422FD2D7"
              }
            ]
          },
          {
            "addr": "1422fd2c6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd2ca",
            "instruction": "lea rcx, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fd2d1",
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
            "addr": "1422fd2d7",
            "instruction": "mov r15, qword ptr [rbp+820h+var_70+8]",
            "label": "loc_1422FD2D7"
          },
          {
            "addr": "1422fd2de",
            "instruction": "test r15, r15"
          },
          {
            "addr": "1422fd2e1",
            "instruction": "jz short loc_1422FD310",
            "refs": [
              {
                "addr": "0x1422fd310",
                "name": "loc_1422FD310"
              }
            ]
          },
          {
            "addr": "1422fd2e3",
            "instruction": "lock dec dword ptr [r15+8]"
          },
          {
            "addr": "1422fd2e8",
            "instruction": "jnz short loc_1422FD310",
            "refs": [
              {
                "addr": "0x1422fd310",
                "name": "loc_1422FD310"
              }
            ]
          },
          {
            "addr": "1422fd2ea",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "1422fd2ed",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd2f0",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "1422fd2f3",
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
            "addr": "1422fd2f9",
            "instruction": "lock dec dword ptr [r15+0Ch]"
          },
          {
            "addr": "1422fd2fe",
            "instruction": "jnz short loc_1422FD310",
            "refs": [
              {
                "addr": "0x1422fd310",
                "name": "loc_1422FD310"
              }
            ]
          },
          {
            "addr": "1422fd300",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "1422fd303",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd307",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "1422fd30a",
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
            "addr": "1422fd310",
            "instruction": "lea r12, [r13+0A0h]",
            "label": "loc_1422FD310"
          },
          {
            "addr": "1422fd317",
            "instruction": "mov [rbp+820h+var_230], r14"
          },
          {
            "addr": "1422fd31e",
            "instruction": "mov [rbp+820h+var_228], r13"
          },
          {
            "addr": "1422fd325",
            "instruction": "mov rax, [r13+0B0h]"
          },
          {
            "addr": "1422fd32c",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd32f",
            "instruction": "jz short loc_1422FD337",
            "refs": [
              {
                "addr": "0x1422fd337",
                "name": "loc_1422FD337"
              }
            ]
          },
          {
            "addr": "1422fd331",
            "instruction": "cmp dword ptr [rax+8], 0"
          },
          {
            "addr": "1422fd335",
            "instruction": "jnz short loc_1422FD3AA",
            "refs": [
              {
                "addr": "0x1422fd3aa",
                "name": "loc_1422FD3AA"
              }
            ]
          },
          {
            "addr": "1422fd337",
            "instruction": "lock inc dword ptr [r13+8]",
            "label": "loc_1422FD337"
          },
          {
            "addr": "1422fd33c",
            "instruction": "lea rdi, [r13+8]"
          },
          {
            "addr": "1422fd340",
            "instruction": "lock inc dword ptr [r13+0Ch]"
          },
          {
            "addr": "1422fd345",
            "instruction": "mov [r13+0A8h], r12"
          },
          {
            "addr": "1422fd34c",
            "instruction": "mov rcx, [r13+0B0h]"
          },
          {
            "addr": "1422fd353",
            "instruction": "mov [r13+0B0h], r13"
          },
          {
            "addr": "1422fd35a",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fd35d",
            "instruction": "jz short loc_1422FD372",
            "refs": [
              {
                "addr": "0x1422fd372",
                "name": "loc_1422FD372"
              }
            ]
          },
          {
            "addr": "1422fd35f",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1422fd363",
            "instruction": "jnz short loc_1422FD372",
            "refs": [
              {
                "addr": "0x1422fd372",
                "name": "loc_1422FD372"
              }
            ]
          },
          {
            "addr": "1422fd365",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fd368",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd36c",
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
            "addr": "1422fd372",
            "instruction": "lock dec dword ptr [rdi]",
            "label": "loc_1422FD372"
          },
          {
            "addr": "1422fd375",
            "instruction": "jnz short loc_1422FD3AA",
            "refs": [
              {
                "addr": "0x1422fd3aa",
                "name": "loc_1422FD3AA"
              }
            ]
          },
          {
            "addr": "1422fd377",
            "instruction": "mov rdi, rsi"
          },
          {
            "addr": "1422fd37a",
            "instruction": "mov rsi, r13"
          },
          {
            "addr": "1422fd37d",
            "instruction": "add rsi, 0Ch"
          },
          {
            "addr": "1422fd381",
            "instruction": "mov rax, [r13+0]"
          },
          {
            "addr": "1422fd385",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd388",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "1422fd38b",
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
            "addr": "1422fd391",
            "instruction": "lock dec dword ptr [rsi]"
          },
          {
            "addr": "1422fd394",
            "instruction": "mov rsi, rdi"
          },
          {
            "addr": "1422fd397",
            "instruction": "jnz short loc_1422FD3AA",
            "refs": [
              {
                "addr": "0x1422fd3aa",
                "name": "loc_1422FD3AA"
              }
            ]
          },
          {
            "addr": "1422fd399",
            "instruction": "mov rax, [r13+0]"
          },
          {
            "addr": "1422fd39d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd3a1",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "1422fd3a4",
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
            "addr": "1422fd3aa",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1422FD3AA"
          },
          {
            "addr": "1422fd3ad",
            "instruction": "movaps [rbp+820h+var_B0], xmm0"
          },
          {
            "addr": "1422fd3b4",
            "instruction": "lock inc dword ptr [r13+8]"
          },
          {
            "addr": "1422fd3b9",
            "instruction": "mov qword ptr [rbp+820h+var_B0], r14"
          },
          {
            "addr": "1422fd3c0",
            "instruction": "mov qword ptr [rbp+820h+var_B0+8], r13"
          },
          {
            "addr": "1422fd3c7",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "1422fd3ca",
            "instruction": "mov rax, [rax+18h]"
          },
          {
            "addr": "1422fd3ce",
            "instruction": "lea rdx, [rbp+820h+var_B0]",
            "label": "loc_1422FD3CE"
          },
          {
            "addr": "1422fd3d5",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1422fd3d8",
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
            "addr": "1422fd3de",
            "instruction": "nop"
          },
          {
            "addr": "1422fd3df",
            "instruction": "mov rax, qword ptr [rbp+820h+var_C0]",
            "label": "loc_1422FD3DF"
          },
          {
            "addr": "1422fd3e6",
            "instruction": "mov r15, qword ptr [rbp+820h+var_C0+8]"
          },
          {
            "addr": "1422fd3ed",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd3f0",
            "instruction": "jz loc_1422FD525",
            "refs": [
              {
                "addr": "0x1422fd525",
                "name": "loc_1422FD525"
              }
            ]
          },
          {
            "addr": "1422fd3f6",
            "instruction": "mov qword ptr [rbp+820h+var_70], rax"
          },
          {
            "addr": "1422fd3fd",
            "instruction": "mov qword ptr [rbp+820h+var_70+8], r15"
          },
          {
            "addr": "1422fd404",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fd407",
            "instruction": "movaps [rbp+820h+var_C0], xmm0"
          },
          {
            "addr": "1422fd40e",
            "instruction": "mov rcx, [r13+0B0h]"
          },
          {
            "addr": "1422fd415",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fd418",
            "instruction": "jz loc_1422FDA30",
            "refs": [
              {
                "addr": "0x1422fda30",
                "name": "loc_1422FDA30"
              }
            ]
          },
          {
            "addr": "1422fd41e",
            "instruction": "mov eax, [rcx+8]"
          },
          {
            "addr": "1422fd421",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "1422fd430",
            "instruction": "test eax, eax",
            "label": "loc_1422FD430"
          },
          {
            "addr": "1422fd432",
            "instruction": "jz loc_1422FDA30",
            "refs": [
              {
                "addr": "0x1422fda30",
                "name": "loc_1422FDA30"
              }
            ]
          },
          {
            "addr": "1422fd438",
            "instruction": "lea edx, [rax+1]"
          },
          {
            "addr": "1422fd43b",
            "instruction": "lock cmpxchg [rcx+8], edx"
          },
          {
            "addr": "1422fd440",
            "instruction": "jnz short loc_1422FD430",
            "refs": [
              {
                "addr": "0x1422fd430",
                "name": "loc_1422FD430"
              }
            ]
          },
          {
            "addr": "1422fd442",
            "instruction": "mov rax, [r13+0A8h]"
          },
          {
            "addr": "1422fd449",
            "instruction": "mov r15, [r13+0B0h]"
          },
          {
            "addr": "1422fd450",
            "instruction": "lea rdi, [rax-90h]"
          },
          {
            "addr": "1422fd457",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd45a",
            "instruction": "cmovz rdi, rax"
          },
          {
            "addr": "1422fd45e",
            "instruction": "test r15, r15"
          },
          {
            "addr": "1422fd461",
            "instruction": "jz short loc_1422FD4A6",
            "refs": [
              {
                "addr": "0x1422fd4a6",
                "name": "loc_1422FD4A6"
              }
            ]
          },
          {
            "addr": "1422fd463",
            "instruction": "lock inc dword ptr [r15+0Ch]"
          },
          {
            "addr": "1422fd468",
            "instruction": "lock dec dword ptr [r15+8]"
          },
          {
            "addr": "1422fd46d",
            "instruction": "jnz short loc_1422FD4A8",
            "refs": [
              {
                "addr": "0x1422fd4a8",
                "name": "loc_1422FD4A8"
              }
            ]
          },
          {
            "addr": "1422fd46f",
            "instruction": "mov r13, rsi"
          },
          {
            "addr": "1422fd472",
            "instruction": "lea rsi, [r15+0Ch]"
          },
          {
            "addr": "1422fd476",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "1422fd479",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd47c",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "1422fd47f",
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
            "addr": "1422fd485",
            "instruction": "lock dec dword ptr [rsi]"
          },
          {
            "addr": "1422fd488",
            "instruction": "jnz short loc_1422FD49A",
            "refs": [
              {
                "addr": "0x1422fd49a",
                "name": "loc_1422FD49A"
              }
            ]
          },
          {
            "addr": "1422fd48a",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "1422fd48d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd491",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "1422fd494",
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
            "addr": "1422fd49a",
            "instruction": "mov rsi, r13",
            "label": "loc_1422FD49A"
          },
          {
            "addr": "1422fd49d",
            "instruction": "mov r13, [rbp+820h+var_60]"
          },
          {
            "addr": "1422fd4a4",
            "instruction": "jmp short loc_1422FD4A8",
            "refs": [
              {
                "addr": "0x1422fd4a8",
                "name": "loc_1422FD4A8"
              }
            ]
          },
          {
            "addr": "1422fd4a6",
            "instruction": "xor edi, edi",
            "label": "loc_1422FD4A6"
          },
          {
            "addr": "1422fd4a8",
            "instruction": "mov rcx, qword ptr [rbp+820h+var_70]",
            "label": "loc_1422FD4A8"
          },
          {
            "addr": "1422fd4af",
            "instruction": "lea rax, off_150391D60",
            "refs": [
              {
                "addr": "0x150391d60",
                "name": "off_150391D60"
              }
            ]
          },
          {
            "addr": "1422fd4b6",
            "instruction": "mov qword ptr [rbp+820h+var_160], rax"
          },
          {
            "addr": "1422fd4bd",
            "instruction": "mov qword ptr [rbp+820h+var_160+8], rdi"
          },
          {
            "addr": "1422fd4c4",
            "instruction": "mov [rbp+820h+var_150], r15"
          },
          {
            "addr": "1422fd4cb",
            "instruction": "lea rdx, [rbp+820h+var_160]"
          },
          {
            "addr": "1422fd4d2",
            "instruction": "mov [rbp+820h+var_128], rdx"
          },
          {
            "addr": "1422fd4d9",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fd4dc",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "1422fd4e0",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1422FD4E0",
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
            "addr": "1422fd4e6",
            "instruction": "nop"
          },
          {
            "addr": "1422fd4e7",
            "instruction": "mov rdi, qword ptr [rbp+820h+var_70+8]",
            "label": "loc_1422FD4E7"
          },
          {
            "addr": "1422fd4ee",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fd4f1",
            "instruction": "jz short loc_1422FD51E",
            "refs": [
              {
                "addr": "0x1422fd51e",
                "name": "loc_1422FD51E"
              }
            ]
          },
          {
            "addr": "1422fd4f3",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1422fd4f7",
            "instruction": "jnz short loc_1422FD51E",
            "refs": [
              {
                "addr": "0x1422fd51e",
                "name": "loc_1422FD51E"
              }
            ]
          },
          {
            "addr": "1422fd4f9",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd4fc",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd4ff",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd502",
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
            "addr": "1422fd508",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fd50c",
            "instruction": "jnz short loc_1422FD51E",
            "refs": [
              {
                "addr": "0x1422fd51e",
                "name": "loc_1422FD51E"
              }
            ]
          },
          {
            "addr": "1422fd50e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd511",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd515",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd518",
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
            "addr": "1422fd51e",
            "instruction": "mov r15, qword ptr [rbp+820h+var_C0+8]",
            "label": "loc_1422FD51E"
          },
          {
            "addr": "1422fd525",
            "instruction": "test r15, r15",
            "label": "loc_1422FD525"
          },
          {
            "addr": "1422fd528",
            "instruction": "jz short loc_1422FD557",
            "refs": [
              {
                "addr": "0x1422fd557",
                "name": "loc_1422FD557"
              }
            ]
          },
          {
            "addr": "1422fd52a",
            "instruction": "lock dec dword ptr [r15+8]"
          },
          {
            "addr": "1422fd52f",
            "instruction": "jnz short loc_1422FD557",
            "refs": [
              {
                "addr": "0x1422fd557",
                "name": "loc_1422FD557"
              }
            ]
          },
          {
            "addr": "1422fd531",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "1422fd534",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd537",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "1422fd53a",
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
            "addr": "1422fd540",
            "instruction": "lock dec dword ptr [r15+0Ch]"
          },
          {
            "addr": "1422fd545",
            "instruction": "jnz short loc_1422FD557",
            "refs": [
              {
                "addr": "0x1422fd557",
                "name": "loc_1422FD557"
              }
            ]
          },
          {
            "addr": "1422fd547",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "1422fd54a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd54e",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "1422fd551",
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
            "addr": "1422fd557",
            "instruction": "mov rdi, qword ptr [rbp+820h+var_250+8]",
            "label": "loc_1422FD557"
          },
          {
            "addr": "1422fd55e",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fd561",
            "instruction": "jz short loc_1422FD58E",
            "refs": [
              {
                "addr": "0x1422fd58e",
                "name": "loc_1422FD58E"
              }
            ]
          },
          {
            "addr": "1422fd563",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1422fd567",
            "instruction": "jnz short loc_1422FD58E",
            "refs": [
              {
                "addr": "0x1422fd58e",
                "name": "loc_1422FD58E"
              }
            ]
          },
          {
            "addr": "1422fd569",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd56c",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd56f",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd572",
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
            "addr": "1422fd578",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fd57c",
            "instruction": "jnz short loc_1422FD58E",
            "refs": [
              {
                "addr": "0x1422fd58e",
                "name": "loc_1422FD58E"
              }
            ]
          },
          {
            "addr": "1422fd57e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd581",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd585",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd588",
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
            "addr": "1422fd58e",
            "instruction": "mov rax, qword ptr [rbp+820h+var_100]",
            "label": "loc_1422FD58E"
          },
          {
            "addr": "1422fd595",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd598",
            "instruction": "jz short loc_1422FD5AB",
            "refs": [
              {
                "addr": "0x1422fd5ab",
                "name": "loc_1422FD5AB"
              }
            ]
          },
          {
            "addr": "1422fd59a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd59e",
            "instruction": "lea rcx, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fd5a5",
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
            "addr": "1422fd5ab",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1422FD5AB"
          },
          {
            "addr": "1422fd5ae",
            "instruction": "movaps [rbp+820h+var_160], xmm0"
          },
          {
            "addr": "1422fd5b5",
            "instruction": "lock inc dword ptr [r13+8]"
          },
          {
            "addr": "1422fd5ba",
            "instruction": "mov qword ptr [rbp+820h+var_160], r14"
          },
          {
            "addr": "1422fd5c1",
            "instruction": "mov qword ptr [rbp+820h+var_160+8], r13"
          },
          {
            "addr": "1422fd5c8",
            "instruction": "lea rdx, [rbp+820h+var_160]",
            "label": "loc_1422FD5C8"
          },
          {
            "addr": "1422fd5cf",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "1422fd5d2",
            "instruction": "call sub_14110A7C0",
            "refs": [
              {
                "addr": "0x14110a7c0",
                "name": "sub_14110A7C0"
              }
            ]
          },
          {
            "addr": "1422fd5d7",
            "instruction": "nop"
          },
          {
            "addr": "1422fd5d8",
            "instruction": "mov rdi, qword ptr [rbp+820h+var_240+8]",
            "label": "loc_1422FD5D8"
          },
          {
            "addr": "1422fd5df",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fd5e2",
            "instruction": "jz short loc_1422FD60F",
            "refs": [
              {
                "addr": "0x1422fd60f",
                "name": "loc_1422FD60F"
              }
            ]
          },
          {
            "addr": "1422fd5e4",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1422fd5e8",
            "instruction": "jnz short loc_1422FD60F",
            "refs": [
              {
                "addr": "0x1422fd60f",
                "name": "loc_1422FD60F"
              }
            ]
          },
          {
            "addr": "1422fd5ea",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd5ed",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd5f0",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd5f3",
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
            "addr": "1422fd5f9",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fd5fd",
            "instruction": "jnz short loc_1422FD60F",
            "refs": [
              {
                "addr": "0x1422fd60f",
                "name": "loc_1422FD60F"
              }
            ]
          },
          {
            "addr": "1422fd5ff",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd602",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd606",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd609",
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
            "addr": "1422fd60f",
            "instruction": "mov [rsi], r12",
            "label": "loc_1422FD60F"
          },
          {
            "addr": "1422fd612",
            "instruction": "mov [rsi+8], r13"
          },
          {
            "addr": "1422fd616",
            "instruction": "mov rdi, qword ptr [rbp+820h+var_170+8]"
          },
          {
            "addr": "1422fd61d",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fd620",
            "instruction": "jz short loc_1422FD64D",
            "refs": [
              {
                "addr": "0x1422fd64d",
                "name": "loc_1422FD64D"
              }
            ]
          },
          {
            "addr": "1422fd622",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1422fd626",
            "instruction": "jnz short loc_1422FD64D",
            "refs": [
              {
                "addr": "0x1422fd64d",
                "name": "loc_1422FD64D"
              }
            ]
          },
          {
            "addr": "1422fd628",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd62b",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd62e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd631",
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
            "addr": "1422fd637",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fd63b",
            "instruction": "jnz short loc_1422FD64D",
            "refs": [
              {
                "addr": "0x1422fd64d",
                "name": "loc_1422FD64D"
              }
            ]
          },
          {
            "addr": "1422fd63d",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd640",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd644",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd647",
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
            "addr": "1422fd64d",
            "instruction": "mov rdi, qword ptr [rbp+820h+var_180+8]",
            "label": "loc_1422FD64D"
          },
          {
            "addr": "1422fd654",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fd657",
            "instruction": "lea r12, [rbp+820h+var_7A8]"
          },
          {
            "addr": "1422fd65b",
            "instruction": "jz short loc_1422FD688",
            "refs": [
              {
                "addr": "0x1422fd688",
                "name": "loc_1422FD688"
              }
            ]
          },
          {
            "addr": "1422fd65d",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1422fd661",
            "instruction": "jnz short loc_1422FD688",
            "refs": [
              {
                "addr": "0x1422fd688",
                "name": "loc_1422FD688"
              }
            ]
          },
          {
            "addr": "1422fd663",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1422fd666",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1422fd669",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd66c",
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
            "addr": "1422fd672",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1422fd676",
            "instruction": "jnz short loc_1422FD688",
            "refs": [
              {
                "addr": "0x1422fd688",
                "name": "loc_1422FD688"
              }
            ]
          },
          {
            "addr": "1422fd678",
            "instruction": "mov rax, [rdi]"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x348",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_870",
            "offset": "0x358",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7F0",
            "offset": "0x3d8",
            "size": "0x20",
            "type": "size_t[4]"
          },
          {
            "name": "var_7D0",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x408",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_7B8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7A8",
            "offset": "0x420",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A8",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A0",
            "offset": "0x528",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_698",
            "offset": "0x530",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_518",
            "offset": "0x6b0",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_516",
            "offset": "0x6b2",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_510",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_508",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_500",
            "offset": "0x6c8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4F8",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x6d8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x700",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_4B8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x728",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_478",
            "offset": "0x750",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_468",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x770",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_454",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_450",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x780",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_440",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_430",
            "offset": "0x798",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_420",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_410",
            "offset": "0x7b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x7e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Block",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_3C0",
            "offset": "0x808",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x810",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x818",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3AC",
            "offset": "0x81c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A4",
            "offset": "0x824",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x830",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_390",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x878",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_340",
            "offset": "0x888",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x898",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_320",
            "offset": "0x8a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x8b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x8b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x8c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x8d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x8e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x8f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x8f8",
            "size": "0x60",
            "type": "char[96]"
          },
          {
            "name": "var_270",
            "offset": "0x958",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x970",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x978",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x998",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x9a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x9a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x9b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x9b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x9c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x9c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x9d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x9e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x9f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C8",
            "offset": "0xa00",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0xa08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0xa18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0xa28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa40",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_180",
            "offset": "0xa48",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_160",
            "offset": "0xa68",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0xa78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xa80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xa88",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_130",
            "offset": "0xa98",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_128",
            "offset": "0xaa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xaa8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_110",
            "offset": "0xab8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_100",
            "offset": "0xac8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0xad8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0xb08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0xb18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0xb28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0xb38",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0xb58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_60",
            "offset": "0xb68",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_58",
            "offset": "0xb70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xb78",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0xbc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0xbd0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0xbe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0xbf8",
            "size": "0x8",
            "type": "void *"
          }
        ],
        "return_type": "_QWORD *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
            "type": "_QWORD *"
          },
          {
            "name": "arg2",
            "type": "__int128 *"
          },
          {
            "name": "arg3",
            "type": "__int64 *"
          },
          {
            "name": "Src",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 1200
      }
    },
    {
      "addr": "0x1422FBFF0",
      "asm": {
        "name": "sub_1422FBFF0",
        "start_ea": "0x1422fbff0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1422fd67b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fd67f",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1422fd682",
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
            "addr": "1422fd688",
            "instruction": "lea rcx, [rbp+820h+var_2D0]",
            "label": "loc_1422FD688"
          },
          {
            "addr": "1422fd68f",
            "instruction": "call sub_14091E260",
            "refs": [
              {
                "addr": "0x14091e260",
                "name": "sub_14091E260"
              }
            ]
          },
          {
            "addr": "1422fd694",
            "instruction": "lea rcx, [rbp+820h+var_330]"
          },
          {
            "addr": "1422fd69b",
            "instruction": "call sub_14091E260",
            "refs": [
              {
                "addr": "0x14091e260",
                "name": "sub_14091E260"
              }
            ]
          },
          {
            "addr": "1422fd6a0",
            "instruction": "mov rax, [rbp+820h+var_258]"
          },
          {
            "addr": "1422fd6a7",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "1422fd6ab",
            "instruction": "jb short loc_1422FD6E5",
            "refs": [
              {
                "addr": "0x1422fd6e5",
                "name": "loc_1422FD6E5"
              }
            ]
          },
          {
            "addr": "1422fd6ad",
            "instruction": "mov rcx, [rbp+820h+var_270]"
          },
          {
            "addr": "1422fd6b4",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "1422fd6b8",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1422fd6bf",
            "instruction": "jb short loc_1422FD6E0",
            "refs": [
              {
                "addr": "0x1422fd6e0",
                "name": "loc_1422FD6E0"
              }
            ]
          },
          {
            "addr": "1422fd6c1",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "1422fd6c5",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fd6c9",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "1422fd6cc",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1422fd6d0",
            "instruction": "jnb loc_1422FDA5E",
            "refs": [
              {
                "addr": "0x1422fda5e",
                "name": "loc_1422FDA5E"
              }
            ]
          },
          {
            "addr": "1422fd6d6",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "1422fd6da",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "1422fd6dd",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "1422fd6e0",
            "instruction": "call sub_1500BAE10",
            "label": "loc_1422FD6E0",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fd6e5",
            "instruction": "lea rax, off_150280B88",
            "label": "loc_1422FD6E5",
            "refs": [
              {
                "addr": "0x150280b88",
                "name": "off_150280B88"
              }
            ]
          },
          {
            "addr": "1422fd6ec",
            "instruction": "mov [rbp+820h+var_7D0], rax"
          },
          {
            "addr": "1422fd6f0",
            "instruction": "lea rax, off_150280D60",
            "refs": [
              {
                "addr": "0x150280d60",
                "name": "off_150280D60"
              }
            ]
          },
          {
            "addr": "1422fd6f7",
            "instruction": "mov [rbp+820h+var_450], rax"
          },
          {
            "addr": "1422fd6fe",
            "instruction": "mov rcx, [rbp+820h+Block]; Block",
            "comments": [
              "Block"
            ]
          },
          {
            "addr": "1422fd705",
            "instruction": "call cs:__imp_free",
            "refs": [
              {
                "addr": "0x150cccbe8",
                "name": "__imp_free"
              }
            ]
          },
          {
            "addr": "1422fd70b",
            "instruction": "mov rcx, qword ptr [rbp+820h+var_3E0+8]"
          },
          {
            "addr": "1422fd712",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fd715",
            "instruction": "jz short loc_1422FD721",
            "refs": [
              {
                "addr": "0x1422fd721",
                "name": "loc_1422FD721"
              }
            ]
          },
          {
            "addr": "1422fd717",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1422fd71c",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fd721",
            "instruction": "mov rcx, [rbp+820h+var_420+8]; Block",
            "label": "loc_1422FD721",
            "comments": [
              "Block"
            ]
          },
          {
            "addr": "1422fd728",
            "instruction": "call cs:__imp_free",
            "refs": [
              {
                "addr": "0x150cccbe8",
                "name": "__imp_free"
              }
            ]
          },
          {
            "addr": "1422fd72e",
            "instruction": "mov rcx, [rbp+820h+var_420]"
          },
          {
            "addr": "1422fd735",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fd738",
            "instruction": "jz short loc_1422FD744",
            "refs": [
              {
                "addr": "0x1422fd744",
                "name": "loc_1422FD744"
              }
            ]
          },
          {
            "addr": "1422fd73a",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1422fd73f",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fd744",
            "instruction": "mov rcx, qword ptr [rbp+820h+var_440]",
            "label": "loc_1422FD744"
          },
          {
            "addr": "1422fd74b",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fd74e",
            "instruction": "jz short loc_1422FD7A4",
            "refs": [
              {
                "addr": "0x1422fd7a4",
                "name": "loc_1422FD7A4"
              }
            ]
          },
          {
            "addr": "1422fd750",
            "instruction": "mov rdx, qword ptr [rbp+820h+var_430]"
          },
          {
            "addr": "1422fd757",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "1422fd75a",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1422fd761",
            "instruction": "jb short loc_1422FD784",
            "refs": [
              {
                "addr": "0x1422fd784",
                "name": "loc_1422FD784"
              }
            ]
          },
          {
            "addr": "1422fd763",
            "instruction": "mov rax, [rcx-8]"
          },
          {
            "addr": "1422fd767",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fd76b",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "1422fd76e",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1422fd772",
            "instruction": "jnb loc_1422FDA5E",
            "refs": [
              {
                "addr": "0x1422fda5e",
                "name": "loc_1422FDA5E"
              }
            ]
          },
          {
            "addr": "1422fd778",
            "instruction": "mov rdi, rsi"
          },
          {
            "addr": "1422fd77b",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "1422fd77f",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "1422fd782",
            "instruction": "jmp short loc_1422FD787",
            "refs": [
              {
                "addr": "0x1422fd787",
                "name": "loc_1422FD787"
              }
            ]
          },
          {
            "addr": "1422fd784",
            "instruction": "mov rdi, rsi",
            "label": "loc_1422FD784"
          },
          {
            "addr": "1422fd787",
            "instruction": "lea rsi, [rbp+820h+var_440]",
            "label": "loc_1422FD787"
          },
          {
            "addr": "1422fd78e",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fd793",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fd796",
            "instruction": "movups xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "1422fd799",
            "instruction": "mov qword ptr [rsi+10h], 0"
          },
          {
            "addr": "1422fd7a1",
            "instruction": "mov rsi, rdi"
          },
          {
            "addr": "1422fd7a4",
            "instruction": "lea rax, off_150280B90",
            "label": "loc_1422FD7A4",
            "refs": [
              {
                "addr": "0x150280b90",
                "name": "off_150280B90"
              }
            ]
          },
          {
            "addr": "1422fd7ab",
            "instruction": "mov [rbp+820h+var_4F8], rax"
          },
          {
            "addr": "1422fd7b2",
            "instruction": "mov rcx, [rbp+820h+var_478]; Block",
            "comments": [
              "Block"
            ]
          },
          {
            "addr": "1422fd7b9",
            "instruction": "call cs:__imp_free",
            "refs": [
              {
                "addr": "0x150cccbe8",
                "name": "__imp_free"
              }
            ]
          },
          {
            "addr": "1422fd7bf",
            "instruction": "mov rcx, qword ptr [rbp+820h+var_488+8]"
          },
          {
            "addr": "1422fd7c6",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fd7c9",
            "instruction": "jz short loc_1422FD7D5",
            "refs": [
              {
                "addr": "0x1422fd7d5",
                "name": "loc_1422FD7D5"
              }
            ]
          },
          {
            "addr": "1422fd7cb",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1422fd7d0",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fd7d5",
            "instruction": "mov rcx, [rbp+820h+var_4C8+8]; Block",
            "label": "loc_1422FD7D5",
            "comments": [
              "Block"
            ]
          },
          {
            "addr": "1422fd7dc",
            "instruction": "call cs:__imp_free",
            "refs": [
              {
                "addr": "0x150cccbe8",
                "name": "__imp_free"
              }
            ]
          },
          {
            "addr": "1422fd7e2",
            "instruction": "mov rcx, [rbp+820h+var_4C8]"
          },
          {
            "addr": "1422fd7e9",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fd7ec",
            "instruction": "jz short loc_1422FD7F8",
            "refs": [
              {
                "addr": "0x1422fd7f8",
                "name": "loc_1422FD7F8"
              }
            ]
          },
          {
            "addr": "1422fd7ee",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1422fd7f3",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fd7f8",
            "instruction": "mov rcx, qword ptr [rbp+820h+var_4E8]",
            "label": "loc_1422FD7F8"
          },
          {
            "addr": "1422fd7ff",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1422fd802",
            "instruction": "jz short loc_1422FD858",
            "refs": [
              {
                "addr": "0x1422fd858",
                "name": "loc_1422FD858"
              }
            ]
          },
          {
            "addr": "1422fd804",
            "instruction": "mov rdx, qword ptr [rbp+820h+var_4D8]"
          },
          {
            "addr": "1422fd80b",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "1422fd80e",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1422fd815",
            "instruction": "jb short loc_1422FD838",
            "refs": [
              {
                "addr": "0x1422fd838",
                "name": "loc_1422FD838"
              }
            ]
          },
          {
            "addr": "1422fd817",
            "instruction": "mov rax, [rcx-8]"
          },
          {
            "addr": "1422fd81b",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fd81f",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "1422fd822",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1422fd826",
            "instruction": "jnb loc_1422FDA5E",
            "refs": [
              {
                "addr": "0x1422fda5e",
                "name": "loc_1422FDA5E"
              }
            ]
          },
          {
            "addr": "1422fd82c",
            "instruction": "mov rdi, rsi"
          },
          {
            "addr": "1422fd82f",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "1422fd833",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "1422fd836",
            "instruction": "jmp short loc_1422FD83B",
            "refs": [
              {
                "addr": "0x1422fd83b",
                "name": "loc_1422FD83B"
              }
            ]
          },
          {
            "addr": "1422fd838",
            "instruction": "mov rdi, rsi",
            "label": "loc_1422FD838"
          },
          {
            "addr": "1422fd83b",
            "instruction": "lea rsi, [rbp+820h+var_4E8]",
            "label": "loc_1422FD83B"
          },
          {
            "addr": "1422fd842",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fd847",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1422fd84a",
            "instruction": "movups xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "1422fd84d",
            "instruction": "mov qword ptr [rsi+10h], 0"
          },
          {
            "addr": "1422fd855",
            "instruction": "mov rsi, rdi"
          },
          {
            "addr": "1422fd858",
            "instruction": "lea rax, off_1502746F8",
            "label": "loc_1422FD858",
            "refs": [
              {
                "addr": "0x1502746f8",
                "name": "off_1502746F8"
              }
            ]
          },
          {
            "addr": "1422fd85f",
            "instruction": "mov [rbp+820h+var_7D0], rax"
          },
          {
            "addr": "1422fd863",
            "instruction": "mov rdi, [rbp+820h+var_6A8]"
          },
          {
            "addr": "1422fd86a",
            "instruction": "mov eax, dword ptr [rbp+820h+var_6A0]"
          },
          {
            "addr": "1422fd870",
            "instruction": "mov rbx, 0FF00FFFFFFFFFFFFh"
          },
          {
            "addr": "1422fd87a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fd87d",
            "instruction": "jz short loc_1422FD8DB",
            "refs": [
              {
                "addr": "0x1422fd8db",
                "name": "loc_1422FD8DB"
              }
            ]
          },
          {
            "addr": "1422fd87f",
            "instruction": "shl rax, 4"
          },
          {
            "addr": "1422fd883",
            "instruction": "lea r14, [rax+rax*2]"
          },
          {
            "addr": "1422fd887",
            "instruction": "xor r15d, r15d"
          },
          {
            "addr": "1422fd88a",
            "instruction": "jmp short loc_1422FD8A2",
            "refs": [
              {
                "addr": "0x1422fd8a2",
                "name": "loc_1422FD8A2"
              }
            ]
          },
          {
            "addr": "1422fd890",
            "instruction": "mov qword ptr [rdi+r15+8], 0",
            "label": "loc_1422FD890"
          },
          {
            "addr": "1422fd899",
            "instruction": "add r15, 30h ; '0'",
            "label": "loc_1422FD899"
          },
          {
            "addr": "1422fd89d",
            "instruction": "cmp r14, r15"
          },
          {
            "addr": "1422fd8a0",
            "instruction": "jz short loc_1422FD8D4",
            "refs": [
              {
                "addr": "0x1422fd8d4",
                "name": "loc_1422FD8D4"
              }
            ]
          },
          {
            "addr": "1422fd8a2",
            "instruction": "cmp byte ptr [rdi+r15+10h], 1",
            "label": "loc_1422FD8A2"
          },
          {
            "addr": "1422fd8a8",
            "instruction": "jnz short loc_1422FD899",
            "refs": [
              {
                "addr": "0x1422fd899",
                "name": "loc_1422FD899"
              }
            ]
          },
          {
            "addr": "1422fd8aa",
            "instruction": "mov rdx, [rdi+r15+8]"
          },
          {
            "addr": "1422fd8af",
            "instruction": "bt rdx, 37h ; '7'"
          },
          {
            "addr": "1422fd8b4",
            "instruction": "jnb short loc_1422FD890",
            "refs": [
              {
                "addr": "0x1422fd890",
                "name": "loc_1422FD890"
              }
            ]
          },
          {
            "addr": "1422fd8b6",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fd8bd",
            "instruction": "and rdx, rbx"
          },
          {
            "addr": "1422fd8c0",
            "instruction": "add rdx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fd8c4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fd8c7",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "1422fd8cb",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1422FD8CB",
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
            "addr": "1422fd8d1",
            "instruction": "nop"
          },
          {
            "addr": "1422fd8d2",
            "instruction": "jmp short loc_1422FD890",
            "refs": [
              {
                "addr": "0x1422fd890",
                "name": "loc_1422FD890"
              }
            ]
          },
          {
            "addr": "1422fd8d4",
            "instruction": "mov rdi, [rbp+820h+var_6A8]",
            "label": "loc_1422FD8D4"
          },
          {
            "addr": "1422fd8db",
            "instruction": "lea rax, [rbp+820h+var_698]",
            "label": "loc_1422FD8DB"
          },
          {
            "addr": "1422fd8e2",
            "instruction": "cmp rax, rdi"
          },
          {
            "addr": "1422fd8e5",
            "instruction": "jz short loc_1422FD904",
            "refs": [
              {
                "addr": "0x1422fd904",
                "name": "loc_1422FD904"
              }
            ]
          },
          {
            "addr": "1422fd8e7",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fd8ee",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fd8f1",
            "instruction": "jz short loc_1422FD904",
            "refs": [
              {
                "addr": "0x1422fd904",
                "name": "loc_1422FD904"
              }
            ]
          },
          {
            "addr": "1422fd8f3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fd8f6",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "1422fd8fa",
            "instruction": "mov rdx, rdi",
            "label": "loc_1422FD8FA"
          },
          {
            "addr": "1422fd8fd",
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
            "addr": "1422fd903",
            "instruction": "nop"
          },
          {
            "addr": "1422fd904",
            "instruction": "mov rdi, [rbp+820h+var_7B8]",
            "label": "loc_1422FD904"
          },
          {
            "addr": "1422fd908",
            "instruction": "mov r14d, dword ptr [rbp+820h+var_7B0]"
          },
          {
            "addr": "1422fd90c",
            "instruction": "test r14, r14"
          },
          {
            "addr": "1422fd90f",
            "instruction": "jz short loc_1422FD968",
            "refs": [
              {
                "addr": "0x1422fd968",
                "name": "loc_1422FD968"
              }
            ]
          },
          {
            "addr": "1422fd911",
            "instruction": "shl r14, 5"
          },
          {
            "addr": "1422fd915",
            "instruction": "xor r15d, r15d"
          },
          {
            "addr": "1422fd918",
            "instruction": "jmp short loc_1422FD932",
            "refs": [
              {
                "addr": "0x1422fd932",
                "name": "loc_1422FD932"
              }
            ]
          },
          {
            "addr": "1422fd920",
            "instruction": "mov qword ptr [rdi+r15+8], 0",
            "label": "loc_1422FD920"
          },
          {
            "addr": "1422fd929",
            "instruction": "add r15, 20h ; ' '",
            "label": "loc_1422FD929"
          },
          {
            "addr": "1422fd92d",
            "instruction": "cmp r14, r15"
          },
          {
            "addr": "1422fd930",
            "instruction": "jz short loc_1422FD964",
            "refs": [
              {
                "addr": "0x1422fd964",
                "name": "loc_1422FD964"
              }
            ]
          },
          {
            "addr": "1422fd932",
            "instruction": "cmp byte ptr [rdi+r15+10h], 1",
            "label": "loc_1422FD932"
          },
          {
            "addr": "1422fd938",
            "instruction": "jnz short loc_1422FD929",
            "refs": [
              {
                "addr": "0x1422fd929",
                "name": "loc_1422FD929"
              }
            ]
          },
          {
            "addr": "1422fd93a",
            "instruction": "mov rdx, [rdi+r15+8]"
          },
          {
            "addr": "1422fd93f",
            "instruction": "bt rdx, 37h ; '7'"
          },
          {
            "addr": "1422fd944",
            "instruction": "jnb short loc_1422FD920",
            "refs": [
              {
                "addr": "0x1422fd920",
                "name": "loc_1422FD920"
              }
            ]
          },
          {
            "addr": "1422fd946",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fd94d",
            "instruction": "and rdx, rbx"
          },
          {
            "addr": "1422fd950",
            "instruction": "add rdx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1422fd954",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fd957",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "1422fd95b",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1422FD95B",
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
            "addr": "1422fd961",
            "instruction": "nop"
          },
          {
            "addr": "1422fd962",
            "instruction": "jmp short loc_1422FD920",
            "refs": [
              {
                "addr": "0x1422fd920",
                "name": "loc_1422FD920"
              }
            ]
          },
          {
            "addr": "1422fd964",
            "instruction": "mov rdi, [rbp+820h+var_7B8]",
            "label": "loc_1422FD964"
          },
          {
            "addr": "1422fd968",
            "instruction": "cmp r12, rdi",
            "label": "loc_1422FD968"
          },
          {
            "addr": "1422fd96b",
            "instruction": "jz short loc_1422FD98A",
            "refs": [
              {
                "addr": "0x1422fd98a",
                "name": "loc_1422FD98A"
              }
            ]
          },
          {
            "addr": "1422fd96d",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1422fd974",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1422fd977",
            "instruction": "jz short loc_1422FD98A",
            "refs": [
              {
                "addr": "0x1422fd98a",
                "name": "loc_1422FD98A"
              }
            ]
          },
          {
            "addr": "1422fd979",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1422fd97c",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "1422fd980",
            "instruction": "mov rdx, rdi",
            "label": "loc_1422FD980"
          },
          {
            "addr": "1422fd983",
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
            "addr": "1422fd989",
            "instruction": "nop"
          },
          {
            "addr": "1422fd98a",
            "instruction": "lea rcx, [rbp+820h+var_870]",
            "label": "loc_1422FD98A"
          },
          {
            "addr": "1422fd98e",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1422fd993",
            "instruction": "jmp loc_1422FC452",
            "refs": [
              {
                "addr": "0x1422fc452",
                "name": "loc_1422FC452"
              }
            ]
          },
          {
            "addr": "1422fd998",
            "instruction": "mov ecx, 38h ; '8'",
            "label": "loc_1422FD998"
          },
          {
            "addr": "1422fd99d",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fd9a2",
            "instruction": "nop"
          },
          {
            "addr": "1422fd9a3",
            "instruction": "jmp loc_1422FC092",
            "refs": [
              {
                "addr": "0x1422fc092",
                "name": "loc_1422FC092"
              }
            ]
          },
          {
            "addr": "1422fd9a8",
            "instruction": "mov ecx, 38h ; '8'",
            "label": "loc_1422FD9A8"
          },
          {
            "addr": "1422fd9ad",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fd9b2",
            "instruction": "nop"
          },
          {
            "addr": "1422fd9b3",
            "instruction": "jmp loc_1422FC3A0",
            "refs": [
              {
                "addr": "0x1422fc3a0",
                "name": "loc_1422FC3A0"
              }
            ]
          },
          {
            "addr": "1422fd9b8",
            "instruction": "call sub_1408ADBD0",
            "label": "loc_1422FD9B8",
            "refs": [
              {
                "addr": "0x1408adbd0",
                "name": "sub_1408ADBD0"
              }
            ]
          },
          {
            "addr": "1422fd9be",
            "instruction": "mov ecx, 38h ; '8'",
            "label": "loc_1422FD9BE"
          },
          {
            "addr": "1422fd9c3",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fd9c8",
            "instruction": "nop"
          },
          {
            "addr": "1422fd9c9",
            "instruction": "jmp loc_1422FC818",
            "refs": [
              {
                "addr": "0x1422fc818",
                "name": "loc_1422FC818"
              }
            ]
          },
          {
            "addr": "1422fd9ce",
            "instruction": "mov ecx, 1B0h",
            "label": "loc_1422FD9CE"
          },
          {
            "addr": "1422fd9d3",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fd9d8",
            "instruction": "nop"
          },
          {
            "addr": "1422fd9d9",
            "instruction": "jmp loc_1422FD056",
            "refs": [
              {
                "addr": "0x1422fd056",
                "name": "loc_1422FD056"
              }
            ]
          },
          {
            "addr": "1422fd9de",
            "instruction": "lea rcx, [r15+28h]",
            "label": "loc_1422FD9DE"
          },
          {
            "addr": "1422fd9e2",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fd9e7",
            "instruction": "nop"
          },
          {
            "addr": "1422fd9e8",
            "instruction": "jmp loc_1422FC4F6",
            "refs": [
              {
                "addr": "0x1422fc4f6",
                "name": "loc_1422FC4F6"
              }
            ]
          },
          {
            "addr": "1422fd9ed",
            "instruction": "lea rcx, [r15+1]",
            "label": "loc_1422FD9ED"
          },
          {
            "addr": "1422fd9f1",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fd9f6",
            "instruction": "nop"
          },
          {
            "addr": "1422fd9f7",
            "instruction": "xor r14d, r14d"
          },
          {
            "addr": "1422fd9fa",
            "instruction": "jmp loc_1422FC51E",
            "refs": [
              {
                "addr": "0x1422fc51e",
                "name": "loc_1422FC51E"
              }
            ]
          },
          {
            "addr": "1422fd9ff",
            "instruction": "mov ecx, 48h ; 'H'",
            "label": "loc_1422FD9FF"
          },
          {
            "addr": "1422fda04",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fda09",
            "instruction": "nop"
          },
          {
            "addr": "1422fda0a",
            "instruction": "jmp loc_1422FCAE6",
            "refs": [
              {
                "addr": "0x1422fcae6",
                "name": "loc_1422FCAE6"
              }
            ]
          },
          {
            "addr": "1422fda0f",
            "instruction": "lea rcx, [rdi+28h]",
            "label": "loc_1422FDA0F"
          },
          {
            "addr": "1422fda13",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fda18",
            "instruction": "nop"
          },
          {
            "addr": "1422fda19",
            "instruction": "jmp loc_1422FCCF3",
            "refs": [
              {
                "addr": "0x1422fccf3",
                "name": "loc_1422FCCF3"
              }
            ]
          },
          {
            "addr": "1422fda1e",
            "instruction": "lea rcx, [rdi+1]",
            "label": "loc_1422FDA1E"
          },
          {
            "addr": "1422fda22",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1422fda27",
            "instruction": "nop"
          },
          {
            "addr": "1422fda28",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "1422fda2b",
            "instruction": "jmp loc_1422FCD1B",
            "refs": [
              {
                "addr": "0x1422fcd1b",
                "name": "loc_1422FCD1B"
              }
            ]
          },
          {
            "addr": "1422fda30",
            "instruction": "call sub_1408DADB0",
            "label": "loc_1422FDA30",
            "refs": [
              {
                "addr": "0x1408dadb0",
                "name": "sub_1408DADB0"
              }
            ]
          },
          {
            "addr": "1422fda36",
            "instruction": "mov ecx, 5; int",
            "label": "loc_1422FDA36",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "1422fda3b",
            "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
            "refs": [
              {
                "addr": "0x1500caa90",
                "name": "?_Throw_Cpp_error@std@@YAXH@Z"
              }
            ]
          },
          {
            "addr": "1422fda40",
            "instruction": "nop"
          },
          {
            "addr": "1422fda41",
            "instruction": "mov dword ptr [r12+84h], 7FFFFFFEh",
            "label": "loc_1422FDA41"
          },
          {
            "addr": "1422fda4d",
            "instruction": "mov ecx, 6; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "1422fda52",
            "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
            "refs": [
              {
                "addr": "0x1500caa90",
                "name": "?_Throw_Cpp_error@std@@YAXH@Z"
              }
            ]
          },
          {
            "addr": "1422fda57",
            "instruction": "nop"
          },
          {
            "addr": "1422fda58",
            "instruction": "call sub_140279C90",
            "label": "loc_1422FDA58",
            "refs": [
              {
                "addr": "0x140279c90",
                "name": "sub_140279C90"
              }
            ]
          },
          {
            "addr": "1422fda5e",
            "instruction": "mov [rsp+8A0h+Reserved], 0; Reserved",
            "label": "loc_1422FDA5E",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "1422fda67",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "1422fda69",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "1422fda6b",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "1422fda6e",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "1422fda71",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "1422fda78",
            "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
            "label": "loc_1422FDA78",
            "refs": [
              {
                "addr": "0x1408aa060",
                "name": "unknown_libname_5"
              }
            ]
          },
          {
            "addr": "1422fda7e",
            "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
            "label": "loc_1422FDA7E",
            "refs": [
              {
                "addr": "0x1408aa060",
                "name": "unknown_libname_5"
              }
            ]
          },
          {
            "addr": "1422fda90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDA90"
          },
          {
            "addr": "1422fda95",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fda96",
            "instruction": "push r15"
          },
          {
            "addr": "1422fda98",
            "instruction": "push r14"
          },
          {
            "addr": "1422fda9a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fda9c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fda9e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fda9f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdaa0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdaa1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdaa5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdaac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdab1",
            "instruction": "lea rcx, [rbp+820h+var_1C0]"
          },
          {
            "addr": "1422fdab8",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "1422fdabd",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdac2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdac6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdac7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdac8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdac9",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdacb",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdacd",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdacf",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdad1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdad2",
            "instruction": "retn"
          },
          {
            "addr": "1422fdae0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDAE0"
          },
          {
            "addr": "1422fdae5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdae6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdae8",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdaea",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdaec",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdaee",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdaef",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdaf0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdaf1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdaf5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdafc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdb01",
            "instruction": "lea rcx, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fdb08",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fdb0d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdb12",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdb16",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdb17",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdb18",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdb19",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdb1b",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdb1d",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdb1f",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdb21",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdb22",
            "instruction": "retn"
          },
          {
            "addr": "1422fdb30",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDB30"
          },
          {
            "addr": "1422fdb35",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdb36",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdb38",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdb3a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdb3c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdb3e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdb3f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdb40",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdb41",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdb45",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdb4c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdb51",
            "instruction": "lea rcx, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fdb58",
            "instruction": "call sub_140262A50",
            "refs": [
              {
                "addr": "0x140262a50",
                "name": "sub_140262A50"
              }
            ]
          },
          {
            "addr": "1422fdb5d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdb62",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdb66",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdb67",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdb68",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdb69",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdb6b",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdb6d",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdb6f",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdb71",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdb72",
            "instruction": "retn"
          },
          {
            "addr": "1422fdb80",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDB80"
          },
          {
            "addr": "1422fdb85",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdb86",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdb88",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdb8a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdb8c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdb8e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdb8f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdb90",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdb91",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdb95",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdb9c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdba1",
            "instruction": "lea rcx, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fdba8",
            "instruction": "call sub_14095B3F0",
            "refs": [
              {
                "addr": "0x14095b3f0",
                "name": "sub_14095B3F0"
              }
            ]
          },
          {
            "addr": "1422fdbad",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdbb2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdbb6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdbb7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdbb8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdbb9",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdbbb",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdbbd",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdbbf",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdbc1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdbc2",
            "instruction": "retn"
          },
          {
            "addr": "1422fdbd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDBD0"
          },
          {
            "addr": "1422fdbd5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdbd6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdbd8",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdbda",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdbdc",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdbde",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdbdf",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdbe0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdbe1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdbe5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdbec",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdbf1",
            "instruction": "lea rcx, [rbp+820h+var_160]"
          },
          {
            "addr": "1422fdbf8",
            "instruction": "call sub_140262A50",
            "refs": [
              {
                "addr": "0x140262a50",
                "name": "sub_140262A50"
              }
            ]
          },
          {
            "addr": "1422fdbfd",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdc02",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdc06",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdc07",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdc08",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdc09",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdc0b",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdc0d",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdc0f",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdc11",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdc12",
            "instruction": "retn"
          },
          {
            "addr": "1422fdc20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDC20"
          },
          {
            "addr": "1422fdc25",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdc26",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdc28",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdc2a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdc2c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdc2e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdc2f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdc30",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdc31",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdc35",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdc3c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdc41",
            "instruction": "mov rax, qword ptr [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fdc48",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fdc4b",
            "instruction": "jz short loc_1422FDC5E",
            "refs": [
              {
                "addr": "0x1422fdc5e",
                "name": "loc_1422FDC5E"
              }
            ]
          },
          {
            "addr": "1422fdc4d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fdc51",
            "instruction": "lea rcx, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fdc58",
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
            "addr": "1422fdc5e",
            "instruction": "lea rcx, [rbp+820h+var_70]",
            "label": "loc_1422FDC5E"
          },
          {
            "addr": "1422fdc65",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fdc6a",
            "instruction": "mov edx, 1B0h"
          },
          {
            "addr": "1422fdc6f",
            "instruction": "mov rcx, [rbp+820h+var_60]"
          },
          {
            "addr": "1422fdc76",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1422fdc7b",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdc80",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdc84",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdc85",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdc86",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdc87",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdc89",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdc8b",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdc8d",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdc8f",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdc90",
            "instruction": "retn"
          },
          {
            "addr": "1422fdca0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDCA0"
          },
          {
            "addr": "1422fdca5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdca6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdca8",
            "instruction": "push r14"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x348",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_870",
            "offset": "0x358",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7F0",
            "offset": "0x3d8",
            "size": "0x20",
            "type": "size_t[4]"
          },
          {
            "name": "var_7D0",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x408",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_7B8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7A8",
            "offset": "0x420",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A8",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A0",
            "offset": "0x528",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_698",
            "offset": "0x530",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_518",
            "offset": "0x6b0",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_516",
            "offset": "0x6b2",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_510",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_508",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_500",
            "offset": "0x6c8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4F8",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x6d8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x700",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_4B8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x728",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_478",
            "offset": "0x750",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_468",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x770",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_454",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_450",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x780",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_440",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_430",
            "offset": "0x798",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_420",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_410",
            "offset": "0x7b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x7e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Block",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_3C0",
            "offset": "0x808",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x810",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x818",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3AC",
            "offset": "0x81c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A4",
            "offset": "0x824",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x830",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_390",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x878",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_340",
            "offset": "0x888",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x898",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_320",
            "offset": "0x8a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x8b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x8b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x8c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x8d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x8e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x8f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x8f8",
            "size": "0x60",
            "type": "char[96]"
          },
          {
            "name": "var_270",
            "offset": "0x958",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x970",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x978",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x998",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x9a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x9a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x9b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x9b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x9c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x9c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x9d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x9e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x9f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C8",
            "offset": "0xa00",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0xa08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0xa18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0xa28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa40",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_180",
            "offset": "0xa48",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_160",
            "offset": "0xa68",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0xa78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xa80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xa88",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_130",
            "offset": "0xa98",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_128",
            "offset": "0xaa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xaa8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_110",
            "offset": "0xab8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_100",
            "offset": "0xac8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0xad8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0xb08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0xb18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0xb28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0xb38",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0xb58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_60",
            "offset": "0xb68",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_58",
            "offset": "0xb70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xb78",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0xbc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0xbd0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0xbe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0xbf8",
            "size": "0x8",
            "type": "void *"
          }
        ],
        "return_type": "_QWORD *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
            "type": "_QWORD *"
          },
          {
            "name": "arg2",
            "type": "__int128 *"
          },
          {
            "name": "arg3",
            "type": "__int64 *"
          },
          {
            "name": "Src",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 1600
      }
    },
    {
      "addr": "0x1422FBFF0",
      "asm": {
        "name": "sub_1422FBFF0",
        "start_ea": "0x1422fbff0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1422fdcaa",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdcac",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdcae",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdcaf",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdcb0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdcb1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdcb5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdcbc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdcc1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "1422fdcc6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "1422fdcd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDCD0"
          },
          {
            "addr": "1422fdcd5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdcd6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdcd8",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdcda",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdcdc",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdcde",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdcdf",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdce0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdce1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdce5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdcec",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdcf1",
            "instruction": "lea rcx, [rbp+820h+var_230]"
          },
          {
            "addr": "1422fdcf8",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fdcfd",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdd02",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdd06",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdd07",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdd08",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdd09",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdd0b",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdd0d",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdd0f",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdd11",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdd12",
            "instruction": "retn"
          },
          {
            "addr": "1422fdd20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDD20"
          },
          {
            "addr": "1422fdd25",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdd26",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdd28",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdd2a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdd2c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdd2e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdd2f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdd30",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdd31",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdd35",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdd3c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdd41",
            "instruction": "lea rcx, [rbp+820h+var_C0]"
          },
          {
            "addr": "1422fdd48",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fdd4d",
            "instruction": "lea rcx, [rbp+820h+var_250]"
          },
          {
            "addr": "1422fdd54",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fdd59",
            "instruction": "mov rax, qword ptr [rbp+820h+var_100]"
          },
          {
            "addr": "1422fdd60",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1422fdd63",
            "instruction": "jz short loc_1422FDD76",
            "refs": [
              {
                "addr": "0x1422fdd76",
                "name": "loc_1422FDD76"
              }
            ]
          },
          {
            "addr": "1422fdd65",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1422fdd69",
            "instruction": "lea rcx, [rbp+820h+var_100]"
          },
          {
            "addr": "1422fdd70",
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
            "addr": "1422fdd76",
            "instruction": "movaps xmm6, [rsp+70h+var_50]",
            "label": "loc_1422FDD76"
          },
          {
            "addr": "1422fdd7b",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdd7f",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdd80",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdd81",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdd82",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdd84",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdd86",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdd88",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdd8a",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdd8b",
            "instruction": "retn"
          },
          {
            "addr": "1422fdd90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDD90"
          },
          {
            "addr": "1422fdd95",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdd96",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdd98",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdd9a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdd9c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdd9e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdd9f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdda0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdda1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdda5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fddac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fddb1",
            "instruction": "lea rcx, [rbp+820h+var_230]"
          },
          {
            "addr": "1422fddb8",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fddbd",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fddc2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fddc6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fddc7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fddc8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fddc9",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fddcb",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fddcd",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fddcf",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fddd1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fddd2",
            "instruction": "retn"
          },
          {
            "addr": "1422fdde0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDDE0"
          },
          {
            "addr": "1422fdde5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdde6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdde8",
            "instruction": "push r14"
          },
          {
            "addr": "1422fddea",
            "instruction": "push r13"
          },
          {
            "addr": "1422fddec",
            "instruction": "push r12"
          },
          {
            "addr": "1422fddee",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fddef",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fddf0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fddf1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fddf5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fddfc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fde01",
            "instruction": "lea rcx, [rbp+820h+var_240]"
          },
          {
            "addr": "1422fde08",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fde0d",
            "instruction": "lea rcx, [rbp+820h+var_180]"
          },
          {
            "addr": "1422fde14",
            "instruction": "call sub_14095B3F0",
            "refs": [
              {
                "addr": "0x14095b3f0",
                "name": "sub_14095B3F0"
              }
            ]
          },
          {
            "addr": "1422fde19",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fde1e",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fde22",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fde23",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fde24",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fde25",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fde27",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fde29",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fde2b",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fde2d",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fde2e",
            "instruction": "retn"
          },
          {
            "addr": "1422fde30",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDE30"
          },
          {
            "addr": "1422fde35",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fde36",
            "instruction": "push r15"
          },
          {
            "addr": "1422fde38",
            "instruction": "push r14"
          },
          {
            "addr": "1422fde3a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fde3c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fde3e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fde3f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fde40",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fde41",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fde45",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fde4c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fde51",
            "instruction": "lea rcx, [rbp+820h+var_B0]"
          },
          {
            "addr": "1422fde58",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "1422fde5d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fde62",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fde66",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fde67",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fde68",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fde69",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fde6b",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fde6d",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fde6f",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fde71",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fde72",
            "instruction": "retn"
          },
          {
            "addr": "1422fde80",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDE80"
          },
          {
            "addr": "1422fde85",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fde86",
            "instruction": "push r15"
          },
          {
            "addr": "1422fde88",
            "instruction": "push r14"
          },
          {
            "addr": "1422fde8a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fde8c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fde8e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fde8f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fde90",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fde91",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fde95",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fde9c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdea1",
            "instruction": "lea rcx, [rbp+820h+var_200]"
          },
          {
            "addr": "1422fdea8",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "1422fdead",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdeb2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdeb6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdeb7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdeb8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdeb9",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdebb",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdebd",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdebf",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdec1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdec2",
            "instruction": "retn"
          },
          {
            "addr": "1422fded0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDED0"
          },
          {
            "addr": "1422fded5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fded6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fded8",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdeda",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdedc",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdede",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdedf",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdee0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdee1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdee5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdeec",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdef1",
            "instruction": "lea rcx, [rbp+820h+var_2D0]"
          },
          {
            "addr": "1422fdef8",
            "instruction": "call sub_14091E260",
            "refs": [
              {
                "addr": "0x14091e260",
                "name": "sub_14091E260"
              }
            ]
          },
          {
            "addr": "1422fdefd",
            "instruction": "lea rcx, [rbp+820h+var_330]"
          },
          {
            "addr": "1422fdf04",
            "instruction": "call sub_14091E260",
            "refs": [
              {
                "addr": "0x14091e260",
                "name": "sub_14091E260"
              }
            ]
          },
          {
            "addr": "1422fdf09",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdf0e",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdf12",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdf13",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdf14",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdf15",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdf17",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdf19",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdf1b",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdf1d",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdf1e",
            "instruction": "retn"
          },
          {
            "addr": "1422fdf20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDF20"
          },
          {
            "addr": "1422fdf25",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdf26",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdf28",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdf2a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdf2c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdf2e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdf2f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdf30",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdf31",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdf35",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdf3c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdf41",
            "instruction": "lea rcx, [rbp+820h+var_270]"
          },
          {
            "addr": "1422fdf48",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "1422fdf4d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdf52",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdf56",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdf57",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdf58",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdf59",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdf5b",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdf5d",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdf5f",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdf61",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdf62",
            "instruction": "retn"
          },
          {
            "addr": "1422fdf70",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDF70"
          },
          {
            "addr": "1422fdf75",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdf76",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdf78",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdf7a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdf7c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdf7e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdf7f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdf80",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdf81",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdf85",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdf8c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdf91",
            "instruction": "lea rcx, [rbp+820h+var_7D0]"
          },
          {
            "addr": "1422fdf95",
            "instruction": "call sub_140B35C00",
            "refs": [
              {
                "addr": "0x140b35c00",
                "name": "sub_140B35C00"
              }
            ]
          },
          {
            "addr": "1422fdf9a",
            "instruction": "lea rcx, [rbp+820h+var_870]"
          },
          {
            "addr": "1422fdf9e",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1422fdfa3",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdfa8",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdfac",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdfad",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdfae",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdfaf",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdfb1",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdfb3",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdfb5",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fdfb7",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fdfb8",
            "instruction": "retn"
          },
          {
            "addr": "1422fdfc0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FDFC0"
          },
          {
            "addr": "1422fdfc5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fdfc6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fdfc8",
            "instruction": "push r14"
          },
          {
            "addr": "1422fdfca",
            "instruction": "push r13"
          },
          {
            "addr": "1422fdfcc",
            "instruction": "push r12"
          },
          {
            "addr": "1422fdfce",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fdfcf",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fdfd0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fdfd1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fdfd5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fdfdc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fdfe1",
            "instruction": "lea rcx, [rbp+820h+var_1A0]"
          },
          {
            "addr": "1422fdfe8",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fdfed",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fdff2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fdff6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fdff7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fdff8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fdff9",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fdffb",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fdffd",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fdfff",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fe001",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fe002",
            "instruction": "retn"
          },
          {
            "addr": "1422fe010",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FE010"
          },
          {
            "addr": "1422fe015",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fe016",
            "instruction": "push r15"
          },
          {
            "addr": "1422fe018",
            "instruction": "push r14"
          },
          {
            "addr": "1422fe01a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fe01c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fe01e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fe01f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fe020",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fe021",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fe025",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fe02c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fe031",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "1422fe036",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "1422fe040",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FE040"
          },
          {
            "addr": "1422fe045",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fe046",
            "instruction": "push r15"
          },
          {
            "addr": "1422fe048",
            "instruction": "push r14"
          },
          {
            "addr": "1422fe04a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fe04c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fe04e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fe04f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fe050",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fe051",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fe055",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fe05c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fe061",
            "instruction": "lea rcx, [rbp+820h+var_70]"
          },
          {
            "addr": "1422fe068",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1422fe06d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fe072",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fe076",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fe077",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fe078",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fe079",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fe07b",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fe07d",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fe07f",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fe081",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fe082",
            "instruction": "retn"
          },
          {
            "addr": "1422fe090",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FE090"
          },
          {
            "addr": "1422fe095",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fe096",
            "instruction": "push r15"
          },
          {
            "addr": "1422fe098",
            "instruction": "push r14"
          },
          {
            "addr": "1422fe09a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fe09c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fe09e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fe09f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fe0a0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fe0a1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fe0a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fe0ac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fe0b1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "1422fe0b6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "1422fe0c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FE0C0"
          },
          {
            "addr": "1422fe0c5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fe0c6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fe0c8",
            "instruction": "push r14"
          },
          {
            "addr": "1422fe0ca",
            "instruction": "push r13"
          },
          {
            "addr": "1422fe0cc",
            "instruction": "push r12"
          },
          {
            "addr": "1422fe0ce",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fe0cf",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fe0d0",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fe0d1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fe0d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fe0dc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fe0e1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "1422fe0e6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "1422fe0f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FE0F0"
          },
          {
            "addr": "1422fe0f5",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fe0f6",
            "instruction": "push r15"
          },
          {
            "addr": "1422fe0f8",
            "instruction": "push r14"
          },
          {
            "addr": "1422fe0fa",
            "instruction": "push r13"
          },
          {
            "addr": "1422fe0fc",
            "instruction": "push r12"
          },
          {
            "addr": "1422fe0fe",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fe0ff",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fe100",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fe101",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fe105",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fe10c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fe111",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "1422fe116",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "1422fe120",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FE120"
          },
          {
            "addr": "1422fe125",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fe126",
            "instruction": "push r15"
          },
          {
            "addr": "1422fe128",
            "instruction": "push r14"
          },
          {
            "addr": "1422fe12a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fe12c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fe12e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fe12f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fe130",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fe131",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fe135",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fe13c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fe141",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "1422fe146",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "1422fe150",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1422FE150"
          },
          {
            "addr": "1422fe155",
            "instruction": "push rbp"
          },
          {
            "addr": "1422fe156",
            "instruction": "push r15"
          },
          {
            "addr": "1422fe158",
            "instruction": "push r14"
          },
          {
            "addr": "1422fe15a",
            "instruction": "push r13"
          },
          {
            "addr": "1422fe15c",
            "instruction": "push r12"
          },
          {
            "addr": "1422fe15e",
            "instruction": "push rsi"
          },
          {
            "addr": "1422fe15f",
            "instruction": "push rdi"
          },
          {
            "addr": "1422fe160",
            "instruction": "push rbx"
          },
          {
            "addr": "1422fe161",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "1422fe165",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1422fe16c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "1422fe171",
            "instruction": "mov rcx, [rbp+820h+var_188]; _Mtx_t",
            "comments": [
              "_Mtx_t"
            ]
          },
          {
            "addr": "1422fe178",
            "instruction": "call _Mtx_unlock",
            "refs": [
              {
                "addr": "0x1500caaa0",
                "name": "_Mtx_unlock"
              }
            ]
          },
          {
            "addr": "1422fe17d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "1422fe182",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "1422fe186",
            "instruction": "pop rbx"
          },
          {
            "addr": "1422fe187",
            "instruction": "pop rdi"
          },
          {
            "addr": "1422fe188",
            "instruction": "pop rsi"
          },
          {
            "addr": "1422fe189",
            "instruction": "pop r12"
          },
          {
            "addr": "1422fe18b",
            "instruction": "pop r13"
          },
          {
            "addr": "1422fe18d",
            "instruction": "pop r14"
          },
          {
            "addr": "1422fe18f",
            "instruction": "pop r15"
          },
          {
            "addr": "1422fe191",
            "instruction": "pop rbp"
          },
          {
            "addr": "1422fe192",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x348",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_870",
            "offset": "0x358",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7F0",
            "offset": "0x3d8",
            "size": "0x20",
            "type": "size_t[4]"
          },
          {
            "name": "var_7D0",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7C0",
            "offset": "0x408",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_7B8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_7A8",
            "offset": "0x420",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_6A8",
            "offset": "0x520",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_6A0",
            "offset": "0x528",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_698",
            "offset": "0x530",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_518",
            "offset": "0x6b0",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_516",
            "offset": "0x6b2",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_510",
            "offset": "0x6b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_508",
            "offset": "0x6c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_500",
            "offset": "0x6c8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4F8",
            "offset": "0x6d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x6d8",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x700",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_4B8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x728",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x738",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_478",
            "offset": "0x750",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_468",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_460",
            "offset": "0x768",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x770",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_454",
            "offset": "0x774",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_450",
            "offset": "0x778",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_448",
            "offset": "0x780",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_440",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_430",
            "offset": "0x798",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_420",
            "offset": "0x7a8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_410",
            "offset": "0x7b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_400",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3F8",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3E8",
            "offset": "0x7e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3E0",
            "offset": "0x7e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Block",
            "offset": "0x7f8",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_3C0",
            "offset": "0x808",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x810",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x818",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_3AC",
            "offset": "0x81c",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3A4",
            "offset": "0x824",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x830",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_390",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x878",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_340",
            "offset": "0x888",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x898",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_320",
            "offset": "0x8a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_318",
            "offset": "0x8b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x8b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0x8c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x8d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x8e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x8f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x8f8",
            "size": "0x60",
            "type": "char[96]"
          },
          {
            "name": "var_270",
            "offset": "0x958",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_258",
            "offset": "0x970",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x978",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x998",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_228",
            "offset": "0x9a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x9a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x9b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x9b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x9c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x9c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x9d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x9e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x9f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C8",
            "offset": "0xa00",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0xa08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0xa18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0xa28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa40",
            "size": "0x8",
            "type": "_Mtx_t"
          },
          {
            "name": "var_180",
            "offset": "0xa48",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_160",
            "offset": "0xa68",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_150",
            "offset": "0xa78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xa80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xa88",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_130",
            "offset": "0xa98",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_128",
            "offset": "0xaa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xaa8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_110",
            "offset": "0xab8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_100",
            "offset": "0xac8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0xad8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0xb08",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0xb18",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0xb28",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0xb38",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0xb58",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_60",
            "offset": "0xb68",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_58",
            "offset": "0xb70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xb78",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0xbc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0xbd0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0xbe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0xbf8",
            "size": "0x8",
            "type": "void *"
          }
        ],
        "return_type": "_QWORD *",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          },
          {
            "name": "arg1",
            "type": "_QWORD *"
          },
          {
            "name": "arg2",
            "type": "__int128 *"
          },
          {
            "name": "arg3",
            "type": "__int64 *"
          },
          {
            "name": "Src",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 394,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
