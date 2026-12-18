# NetherNet assembly 0x142970920 offset 960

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
        "addr": "142971be9",
        "instruction": "mov [rax], r11",
        "label": "loc_142971BE9"
      },
      {
        "addr": "142971bec",
        "instruction": "mov [rax+8], r11"
      },
      {
        "addr": "142971bf0",
        "instruction": "mov [rax+10h], r11"
      },
      {
        "addr": "142971bf4",
        "instruction": "jmp short loc_142971C12",
        "refs": [
          {
            "addr": "0x142971c12",
            "name": "loc_142971C12"
          }
        ]
      },
      {
        "addr": "142971bf6",
        "instruction": "mov [r14], r11",
        "label": "loc_142971BF6"
      },
      {
        "addr": "142971bf9",
        "instruction": "cmp r14, [rax]"
      },
      {
        "addr": "142971bfc",
        "instruction": "jnz short loc_142971C01",
        "refs": [
          {
            "addr": "0x142971c01",
            "name": "loc_142971C01"
          }
        ]
      },
      {
        "addr": "142971bfe",
        "instruction": "mov [rax], r11"
      },
      {
        "addr": "142971c01",
        "instruction": "mov rcx, [rdx]",
        "label": "loc_142971C01"
      },
      {
        "addr": "142971c04",
        "instruction": "cmp byte ptr [rcx+18h], 0"
      },
      {
        "addr": "142971c08",
        "instruction": "jz loc_142971EE6",
        "refs": [
          {
            "addr": "0x142971ee6",
            "name": "loc_142971EE6"
          }
        ]
      },
      {
        "addr": "142971c0e",
        "instruction": "mov r11, [rax+8]",
        "label": "loc_142971C0E"
      },
      {
        "addr": "142971c12",
        "instruction": "mov byte ptr [r11+18h], 1",
        "label": "loc_142971C12"
      },
      {
        "addr": "142971c17",
        "instruction": "lea rcx, [rbp+370h+var_260]",
        "label": "loc_142971C17"
      },
      {
        "addr": "142971c1e",
        "instruction": "call sub_142968710",
        "refs": [
          {
            "addr": "0x142968710",
            "name": "sub_142968710"
          }
        ]
      },
      {
        "addr": "142971c23",
        "instruction": "movaps xmm0, xmmword ptr [rbp+370h+var_110]"
      },
      {
        "addr": "142971c2a",
        "instruction": "movaps xmm1, [rbp+370h+var_100]"
      },
      {
        "addr": "142971c31",
        "instruction": "movaps [rbp+370h+var_260], xmm0"
      },
      {
        "addr": "142971c38",
        "instruction": "movaps [rbp+370h+var_250], xmm1"
      },
      {
        "addr": "142971c3f",
        "instruction": "mov qword ptr [rbp+370h+var_100], 0"
      },
      {
        "addr": "142971c4a",
        "instruction": "mov qword ptr [rbp+370h+var_100+8], 0Fh"
      },
      {
        "addr": "142971c55",
        "instruction": "mov byte ptr [rbp+370h+var_110], 0"
      },
      {
        "addr": "142971c5c",
        "instruction": "lea rcx, [rbp+370h+var_240]"
      },
      {
        "addr": "142971c63",
        "instruction": "lea rdx, [rbp+370h+var_F0]",
        "label": "loc_142971C63"
      },
      {
        "addr": "142971c6a",
        "instruction": "call sub_14006F440",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "142971c6f",
        "instruction": "nop"
      },
      {
        "addr": "142971c70",
        "instruction": "xor eax, eax"
      },
      {
        "addr": "142971c72",
        "instruction": "lea r12, [rbp+370h+var_290]",
        "label": "loc_142971C72"
      },
      {
        "addr": "142971c79",
        "instruction": "mov [rbp+370h+var_1F0], al"
      },
      {
        "addr": "142971c7f",
        "instruction": "mov rax, qword ptr [rbp+370h+var_D8]"
      },
      {
        "addr": "142971c86",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142971c8a",
        "instruction": "jb short loc_142971CC4",
        "refs": [
          {
            "addr": "0x142971cc4",
            "name": "loc_142971CC4"
          }
        ]
      },
      {
        "addr": "142971c8c",
        "instruction": "mov rcx, [rbp+370h+var_F0]"
      },
      {
        "addr": "142971c93",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142971c97",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142971c9e",
        "instruction": "jb short loc_142971CBF",
        "refs": [
          {
            "addr": "0x142971cbf",
            "name": "loc_142971CBF"
          }
        ]
      },
      {
        "addr": "142971ca0",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142971ca4",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142971ca8",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142971cab",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142971caf",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142971cb5",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142971cb9",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142971cbc",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142971cbf",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142971CBF",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142971cc4",
        "instruction": "mov [rbp+370h+var_E0], 0",
        "label": "loc_142971CC4"
      },
      {
        "addr": "142971ccf",
        "instruction": "mov qword ptr [rbp+370h+var_D8], 0Fh"
      },
      {
        "addr": "142971cda",
        "instruction": "mov byte ptr [rbp+370h+var_F0], 0"
      },
      {
        "addr": "142971ce1",
        "instruction": "mov rax, qword ptr [rbp+370h+var_100+8]"
      },
      {
        "addr": "142971ce8",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142971cec",
        "instruction": "jb short loc_142971D26",
        "refs": [
          {
            "addr": "0x142971d26",
            "name": "loc_142971D26"
          }
        ]
      },
      {
        "addr": "142971cee",
        "instruction": "mov rcx, [rbp+370h+var_110]"
      },
      {
        "addr": "142971cf5",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142971cf9",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142971d00",
        "instruction": "jb short loc_142971D21",
        "refs": [
          {
            "addr": "0x142971d21",
            "name": "loc_142971D21"
          }
        ]
      },
      {
        "addr": "142971d02",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142971d06",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142971d0a",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142971d0d",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142971d11",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142971d17",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142971d1b",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142971d1e",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142971d21",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142971D21",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142971d26",
        "instruction": "movzx eax, [rbp+370h+var_1F0]",
        "label": "loc_142971D26"
      },
      {
        "addr": "142971d2d",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142971d2f",
        "instruction": "jz short loc_142971D40",
        "refs": [
          {
            "addr": "0x142971d40",
            "name": "loc_142971D40"
          }
        ]
      },
      {
        "addr": "142971d31",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "142971d34",
        "instruction": "jz loc_14297126A",
        "refs": [
          {
            "addr": "0x14297126a",
            "name": "loc_14297126A"
          }
        ]
      },
      {
        "addr": "142971d3a",
        "instruction": "call sub_1408D2AB0",
        "label": "loc_142971D3A",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      },
      {
        "addr": "142971d40",
        "instruction": "lea rax, [rbp+370h+var_240]",
        "label": "loc_142971D40"
      },
      {
        "addr": "142971d47",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_250]"
      },
      {
        "addr": "142971d4e",
        "instruction": "cmp qword ptr [rbp+370h+var_250+8], 10h"
      },
      {
        "addr": "142971d56",
        "instruction": "jb short loc_142971D66",
        "refs": [
          {
            "addr": "0x142971d66",
            "name": "loc_142971D66"
          }
        ]
      },
      {
        "addr": "142971d58",
        "instruction": "mov rdx, qword ptr [rbp+370h+var_260]"
      },
      {
        "addr": "142971d5f",
        "instruction": "mov [rbp+370h+var_2E0], rdx"
      },
      {
        "addr": "142971d66",
        "instruction": "mov [rsp+3F0h+var_3C8], rax",
        "label": "loc_142971D66"
      },
      {
        "addr": "142971d6b",
        "instruction": "mov [rsp+3F0h+Reserved], rcx"
      },
      {
        "addr": "142971d70",
        "instruction": "lea rdx, [rbp+370h+var_110]"
      },
      {
        "addr": "142971d77",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142971d7a",
        "instruction": "lea r8, [rdi+140h]"
      },
      {
        "addr": "142971d81",
        "instruction": "mov r9, [rbp+370h+var_2E0]"
      },
      {
        "addr": "142971d88",
        "instruction": "call sub_14296F1C0",
        "refs": [
          {
            "addr": "0x14296f1c0",
            "name": "sub_14296F1C0"
          }
        ]
      },
      {
        "addr": "142971d8d",
        "instruction": "nop"
      },
      {
        "addr": "142971d8e",
        "instruction": "movups xmm0, xmmword ptr [rbp+370h+var_110]"
      },
      {
        "addr": "142971d95",
        "instruction": "movaps [rbp+370h+var_180], xmm0"
      },
      {
        "addr": "142971d9c",
        "instruction": "lea rcx, [rdi+0C0h]"
      },
      {
        "addr": "142971da3",
        "instruction": "mov rax, [rbp+370h+var_160]"
      },
      {
        "addr": "142971daa",
        "instruction": "mov [rbp+370h+var_F0], rax"
      },
      {
        "addr": "142971db1",
        "instruction": "movaps xmm1, [rbp+370h+var_170]"
      },
      {
        "addr": "142971db8",
        "instruction": "movaps [rbp+370h+var_100], xmm1"
      },
      {
        "addr": "142971dbf",
        "instruction": "movaps xmmword ptr [rbp+370h+var_110], xmm0"
      },
      {
        "addr": "142971dc6",
        "instruction": "lea rax, [rbp+370h+var_158]"
      },
      {
        "addr": "142971dcd",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142971dd0",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142971dd4",
        "instruction": "movups xmmword ptr [rbp+288h], xmm0"
      },
      {
        "addr": "142971ddb",
        "instruction": "movups [rbp+370h+var_D8], xmm1"
      },
      {
        "addr": "142971de2",
        "instruction": "mov [rbp+370h+var_148], 0"
      },
      {
        "addr": "142971ded",
        "instruction": "mov [rbp+370h+var_140], 0Fh"
      },
      {
        "addr": "142971df8",
        "instruction": "mov byte ptr [rbp+370h+var_158], 0"
      },
      {
        "addr": "142971dff",
        "instruction": "lea rax, [rbp+370h+Src]"
      },
      {
        "addr": "142971e06",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142971e09",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142971e0d",
        "instruction": "movups [rbp+370h+var_C8], xmm0"
      },
      {
        "addr": "142971e14",
        "instruction": "movups [rbp+370h+var_B8], xmm1"
      },
      {
        "addr": "142971e1b",
        "instruction": "mov qword ptr [rbp+370h+var_128], 0"
      },
      {
        "addr": "142971e26",
        "instruction": "mov qword ptr [rbp+370h+var_128+8], 0Fh"
      },
      {
        "addr": "142971e31",
        "instruction": "mov byte ptr [rbp+370h+Src], 0"
      },
      {
        "addr": "142971e38",
        "instruction": "mov [rbp+370h+var_A8], 0"
      },
      {
        "addr": "142971e3f",
        "instruction": "lea rdx, [rbp+370h+var_110]",
        "label": "loc_142971E3F"
      },
      {
        "addr": "142971e46",
        "instruction": "call sub_1409151A0",
        "refs": [
          {
            "addr": "0x1409151a0",
            "name": "sub_1409151A0"
          }
        ]
      },
      {
        "addr": "142971e4b",
        "instruction": "nop"
      },
      {
        "addr": "142971e4c",
        "instruction": "movsx rcx, [rbp+370h+var_A8]"
      },
      {
        "addr": "142971e54",
        "instruction": "inc rcx"
      },
      {
        "addr": "142971e57",
        "instruction": "lea rdx, [rbp+370h+var_110]"
      },
      {
        "addr": "142971e5e",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "142971e63",
        "instruction": "cmp byte ptr [rdi+218h], 0"
      },
      {
        "addr": "142971e6a",
        "instruction": "jnz loc_1429712A1",
        "refs": [
          {
            "addr": "0x1429712a1",
            "name": "loc_1429712A1"
          }
        ]
      },
      {
        "addr": "142971e70",
        "instruction": "cmp qword ptr [rdi+1E8h], 0"
      },
      {
        "addr": "142971e78",
        "instruction": "jz loc_1429712A1",
        "refs": [
          {
            "addr": "0x1429712a1",
            "name": "loc_1429712A1"
          }
        ]
      },
      {
        "addr": "142971e7e",
        "instruction": "mov byte ptr [rdi+218h], 1"
      },
      {
        "addr": "142971e85",
        "instruction": "mov byte ptr [rbp+370h+var_70], 0"
      },
      {
        "addr": "142971e8c",
        "instruction": "mov [rbp+370h+var_110], rbx"
      },
      {
        "addr": "142971e93",
        "instruction": "lea rax, sub_1429A61F0",
        "refs": [
          {
            "addr": "0x1429a61f0",
            "name": "sub_1429A61F0"
          }
        ]
      },
      {
        "addr": "142971e9a",
        "instruction": "mov qword ptr [rbp+370h+var_100], rax"
      },
      {
        "addr": "142971ea1",
        "instruction": "lea rax, sub_1429A80B0",
        "refs": [
          {
            "addr": "0x1429a80b0",
            "name": "sub_1429A80B0"
          }
        ]
      },
      {
        "addr": "142971ea8",
        "instruction": "mov qword ptr [rbp+370h+var_100+8], rax"
      },
      {
        "addr": "142971eaf",
        "instruction": "mov rax, [rdi-108h]"
      },
      {
        "addr": "142971eb6",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "142971eba",
        "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "142971ec1",
        "instruction": "mov [rsp+3F0h+Reserved], r12",
        "label": "loc_142971EC1"
      },
      {
        "addr": "142971ec6",
        "instruction": "lea rdx, [rbp+370h+var_110]"
      },
      {
        "addr": "142971ecd",
        "instruction": "lea r9, [rbp+370h+var_70]"
      },
      {
        "addr": "142971ed4",
        "instruction": "mov r8d, 186A0h"
      },
      {
        "addr": "142971eda",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142971edd",
        "instruction": "call r10 ; _guard_dispatch_icall_nop",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          }
        ]
      },
      {
        "addr": "142971ee0",
        "instruction": "nop"
      },
      {
        "addr": "142971ee1",
        "instruction": "jmp loc_1429712A1",
        "refs": [
          {
            "addr": "0x1429712a1",
            "name": "loc_1429712A1"
          }
        ]
      },
      {
        "addr": "142971ee6",
        "instruction": "lea r9, [rcx+18h]",
        "label": "loc_142971EE6"
      },
      {
        "addr": "142971eea",
        "instruction": "jmp short loc_142971F20",
        "refs": [
          {
            "addr": "0x142971f20",
            "name": "loc_142971F20"
          }
        ]
      },
      {
        "addr": "142971eec",
        "instruction": "mov byte ptr [r9], 1",
        "label": "loc_142971EEC"
      },
      {
        "addr": "142971ef0",
        "instruction": "mov byte ptr [r10+18h], 1"
      },
      {
        "addr": "142971ef5",
        "instruction": "mov rcx, [rdx]"
      },
      {
        "addr": "142971ef8",
        "instruction": "mov rcx, [rcx+8]"
      },
      {
        "addr": "142971efc",
        "instruction": "mov byte ptr [rcx+18h], 0"
      },
      {
        "addr": "142971f00",
        "instruction": "mov rcx, [rdx]"
      },
      {
        "addr": "142971f03",
        "instruction": "mov rcx, [rcx+8]"
      },
      {
        "addr": "142971f07",
        "instruction": "mov r11, rcx",
        "label": "loc_142971F07"
      },
      {
        "addr": "142971f0a",
        "instruction": "lea rdx, [rcx+8]"
      },
      {
        "addr": "142971f0e",
        "instruction": "mov rcx, [rcx+8]"
      },
      {
        "addr": "142971f12",
        "instruction": "lea r9, [rcx+18h]"
      },
      {
        "addr": "142971f16",
        "instruction": "cmp byte ptr [rcx+18h], 0"
      },
      {
        "addr": "142971f1a",
        "instruction": "jnz loc_142971C0E",
        "refs": [
          {
            "addr": "0x142971c0e",
            "name": "loc_142971C0E"
          }
        ]
      },
      {
        "addr": "142971f20",
        "instruction": "mov r8, [rcx+8]",
        "label": "loc_142971F20"
      },
      {
        "addr": "142971f24",
        "instruction": "mov r10, [r8]"
      },
      {
        "addr": "142971f27",
        "instruction": "cmp rcx, r10"
      },
      {
        "addr": "142971f2a",
        "instruction": "jz short loc_142971F46",
        "refs": [
          {
            "addr": "0x142971f46",
            "name": "loc_142971F46"
          }
        ]
      },
      {
        "addr": "142971f2c",
        "instruction": "cmp byte ptr [r10+18h], 0"
      },
      {
        "addr": "142971f31",
        "instruction": "jz short loc_142971EEC",
        "refs": [
          {
            "addr": "0x142971eec",
            "name": "loc_142971EEC"
          }
        ]
      },
      {
        "addr": "142971f33",
        "instruction": "mov rdx, [rcx]"
      },
      {
        "addr": "142971f36",
        "instruction": "cmp r11, rdx"
      },
      {
        "addr": "142971f39",
        "instruction": "jz short loc_142971F65",
        "refs": [
          {
            "addr": "0x142971f65",
            "name": "loc_142971F65"
          }
        ]
      },
      {
        "addr": "142971f3b",
        "instruction": "mov rdx, rcx"
      },
      {
        "addr": "142971f3e",
        "instruction": "mov rcx, r11"
      },
      {
        "addr": "142971f41",
        "instruction": "jmp loc_142971FE3",
        "refs": [
          {
            "addr": "0x142971fe3",
            "name": "loc_142971FE3"
          }
        ]
      },
      {
        "addr": "142971f46",
        "instruction": "mov r10, [r8+10h]",
        "label": "loc_142971F46"
      },
      {
        "addr": "142971f4a",
        "instruction": "cmp byte ptr [r10+18h], 0"
      },
      {
        "addr": "142971f4f",
        "instruction": "jz short loc_142971EEC",
        "refs": [
          {
            "addr": "0x142971eec",
            "name": "loc_142971EEC"
          }
        ]
      },
      {
        "addr": "142971f51",
        "instruction": "mov rdx, [rcx+10h]"
      },
      {
        "addr": "142971f55",
        "instruction": "cmp r11, rdx"
      },
      {
        "addr": "142971f58",
        "instruction": "jz short loc_142971F97",
        "refs": [
          {
            "addr": "0x142971f97",
            "name": "loc_142971F97"
          }
        ]
      },
      {
        "addr": "142971f5a",
        "instruction": "mov rdx, rcx"
      },
      {
        "addr": "142971f5d",
        "instruction": "mov rcx, r11"
      },
      {
        "addr": "142971f60",
        "instruction": "jmp loc_142972056",
        "refs": [
          {
            "addr": "0x142972056",
            "name": "loc_142972056"
          }
        ]
      },
      {
        "addr": "142971f65",
        "instruction": "mov r9, [rdx+10h]",
        "label": "loc_142971F65"
      },
      {
        "addr": "142971f69",
        "instruction": "mov [rcx], r9"
      },
      {
        "addr": "142971f6c",
        "instruction": "cmp byte ptr [r9+19h], 0"
      },
      {
        "addr": "142971f71",
        "instruction": "jnz short loc_142971F7B",
        "refs": [
          {
            "addr": "0x142971f7b",
            "name": "loc_142971F7B"
          }
        ]
      },
      {
        "addr": "142971f73",
        "instruction": "mov [r9+8], rcx"
      },
      {
        "addr": "142971f77",
        "instruction": "mov r8, [rcx+8]"
      },
      {
        "addr": "142971f7b",
        "instruction": "mov [rdx+8], r8",
        "label": "loc_142971F7B"
      },
      {
        "addr": "142971f7f",
        "instruction": "mov r9, [rdi+1E0h]"
      },
      {
        "addr": "142971f86",
        "instruction": "cmp rcx, [r9+8]"
      },
      {
        "addr": "142971f8a",
        "instruction": "jz short loc_142971FD1",
        "refs": [
          {
            "addr": "0x142971fd1",
            "name": "loc_142971FD1"
          }
        ]
      },
      {
        "addr": "142971f8c",
        "instruction": "cmp rcx, [r8+10h]"
      },
      {
        "addr": "142971f90",
        "instruction": "jz short loc_142971FD7",
        "refs": [
          {
            "addr": "0x142971fd7",
            "name": "loc_142971FD7"
          }
        ]
      },
      {
        "addr": "142971f92",
        "instruction": "mov [r8], rdx"
      },
      {
        "addr": "142971f95",
        "instruction": "jmp short loc_142971FDB",
        "refs": [
          {
            "addr": "0x142971fdb",
            "name": "loc_142971FDB"
          }
        ]
      },
      {
        "addr": "142971f97",
        "instruction": "mov r9, [rdx]",
        "label": "loc_142971F97"
      },
      {
        "addr": "142971f9a",
        "instruction": "mov [rcx+10h], r9"
      },
      {
        "addr": "142971f9e",
        "instruction": "cmp byte ptr [r9+19h], 0"
      },
      {
        "addr": "142971fa3",
        "instruction": "jnz short loc_142971FAD",
        "refs": [
          {
            "addr": "0x142971fad",
            "name": "loc_142971FAD"
          }
        ]
      },
      {
        "addr": "142971fa5",
        "instruction": "mov [r9+8], rcx"
      },
      {
        "addr": "142971fa9",
        "instruction": "mov r8, [rcx+8]"
      },
      {
        "addr": "142971fad",
        "instruction": "mov [rdx+8], r8",
        "label": "loc_142971FAD"
      },
      {
        "addr": "142971fb1",
        "instruction": "mov r9, [rdi+1E0h]"
      },
      {
        "addr": "142971fb8",
        "instruction": "cmp rcx, [r9+8]"
      },
      {
        "addr": "142971fbc",
        "instruction": "jz loc_142972046",
        "refs": [
          {
            "addr": "0x142972046",
            "name": "loc_142972046"
          }
        ]
      },
      {
        "addr": "142971fc2",
        "instruction": "cmp rcx, [r8]"
      },
      {
        "addr": "142971fc5",
        "instruction": "jz loc_14297204C",
        "refs": [
          {
            "addr": "0x14297204c",
            "name": "loc_14297204C"
          }
        ]
      },
      {
        "addr": "142971fcb",
        "instruction": "mov [r8+10h], rdx"
      },
      {
        "addr": "142971fcf",
        "instruction": "jmp short loc_14297204F",
        "refs": [
          {
            "addr": "0x14297204f",
            "name": "loc_14297204F"
          }
        ]
      },
      {
        "addr": "142971fd1",
        "instruction": "mov [r9+8], rdx",
        "label": "loc_142971FD1"
      },
      {
        "addr": "142971fd5",
        "instruction": "jmp short loc_142971FDB",
        "refs": [
          {
            "addr": "0x142971fdb",
            "name": "loc_142971FDB"
          }
        ]
      },
      {
        "addr": "142971fd7",
        "instruction": "mov [r8+10h], rdx",
        "label": "loc_142971FD7"
      },
      {
        "addr": "142971fdb",
        "instruction": "mov [rdx+10h], rcx",
        "label": "loc_142971FDB"
      },
      {
        "addr": "142971fdf",
        "instruction": "mov [rcx+8], rdx"
      },
      {
        "addr": "142971fe3",
        "instruction": "mov byte ptr [rdx+18h], 1",
        "label": "loc_142971FE3"
      },
      {
        "addr": "142971fe7",
        "instruction": "mov rdx, [rcx+8]"
      },
      {
        "addr": "142971feb",
        "instruction": "mov rdx, [rdx+8]"
      },
      {
        "addr": "142971fef",
        "instruction": "mov byte ptr [rdx+18h], 0"
      },
      {
        "addr": "142971ff3",
        "instruction": "mov rdx, [rcx+8]"
      },
      {
        "addr": "142971ff7",
        "instruction": "mov rdx, [rdx+8]"
      },
      {
        "addr": "142971ffb",
        "instruction": "mov r8, [rdx+10h]"
      },
      {
        "addr": "142971fff",
        "instruction": "mov r9, [r8]"
      },
      {
        "addr": "142972002",
        "instruction": "mov [rdx+10h], r9"
      },
      {
        "addr": "142972006",
        "instruction": "cmp byte ptr [r9+19h], 0"
      },
      {
        "addr": "14297200b",
        "instruction": "jnz short loc_142972011",
        "refs": [
          {
            "addr": "0x142972011",
            "name": "loc_142972011"
          }
        ]
      },
      {
        "addr": "14297200d",
        "instruction": "mov [r9+8], rdx"
      },
      {
        "addr": "142972011",
        "instruction": "mov r9, [rdx+8]",
        "label": "loc_142972011"
      },
      {
        "addr": "142972015",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "142972019",
        "instruction": "mov r10, [rdi+1E0h]"
      },
      {
        "addr": "142972020",
        "instruction": "cmp rdx, [r10+8]"
      },
      {
        "addr": "142972024",
        "instruction": "jz short loc_142972031",
        "refs": [
          {
            "addr": "0x142972031",
            "name": "loc_142972031"
          }
        ]
      },
      {
        "addr": "142972026",
        "instruction": "cmp rdx, [r9]"
      },
      {
        "addr": "142972029",
        "instruction": "jz short loc_142972037",
        "refs": [
          {
            "addr": "0x142972037",
            "name": "loc_142972037"
          }
        ]
      },
      {
        "addr": "14297202b",
        "instruction": "mov [r9+10h], r8"
      },
      {
        "addr": "14297202f",
        "instruction": "jmp short loc_14297203A",
        "refs": [
          {
            "addr": "0x14297203a",
            "name": "loc_14297203A"
          }
        ]
      },
      {
        "addr": "142972031",
        "instruction": "mov [r10+8], r8",
        "label": "loc_142972031"
      },
      {
        "addr": "142972035",
        "instruction": "jmp short loc_14297203A",
        "refs": [
          {
            "addr": "0x14297203a",
            "name": "loc_14297203A"
          }
        ]
      },
      {
        "addr": "142972037",
        "instruction": "mov [r9], r8",
        "label": "loc_142972037"
      },
      {
        "addr": "14297203a",
        "instruction": "mov [r8], rdx",
        "label": "loc_14297203A"
      },
      {
        "addr": "14297203d",
        "instruction": "mov [rdx+8], r8",
        "label": "loc_14297203D"
      },
      {
        "addr": "142972041",
        "instruction": "jmp loc_142971F07",
        "refs": [
          {
            "addr": "0x142971f07",
            "name": "loc_142971F07"
          }
        ]
      },
      {
        "addr": "142972046",
        "instruction": "mov [r9+8], rdx",
        "label": "loc_142972046"
      },
      {
        "addr": "14297204a",
        "instruction": "jmp short loc_14297204F",
        "refs": [
          {
            "addr": "0x14297204f",
            "name": "loc_14297204F"
          }
        ]
      },
      {
        "addr": "14297204c",
        "instruction": "mov [r8], rdx",
        "label": "loc_14297204C"
      },
      {
        "addr": "14297204f",
        "instruction": "mov [rdx], rcx",
        "label": "loc_14297204F"
      },
      {
        "addr": "142972052",
        "instruction": "mov [rcx+8], rdx"
      },
      {
        "addr": "142972056",
        "instruction": "mov byte ptr [rdx+18h], 1",
        "label": "loc_142972056"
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
    "next": 1200
  }
}
```
