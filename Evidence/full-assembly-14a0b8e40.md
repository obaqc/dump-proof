# Full registrar assembly

Windows Client 26.70.i64; session ab1c78d6; AMD64. Page lengths checked against instruction_count. Earlier assembly-14a0b8e40.md and its page2 are incomplete captures; decompiler capture was truncated.

```json
{
  "addr": "0x14A0B8E40",
  "pages": [
    {
      "addr": "0x14A0B8E40",
      "asm": {
        "name": "sub_14A0B8E40",
        "start_ea": "0x14a0b8e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "14a0b8e40",
            "instruction": "push rbp",
            "label": "sub_14A0B8E40"
          },
          {
            "addr": "14a0b8e41",
            "instruction": "push r15"
          },
          {
            "addr": "14a0b8e43",
            "instruction": "push r14"
          },
          {
            "addr": "14a0b8e45",
            "instruction": "push r13"
          },
          {
            "addr": "14a0b8e47",
            "instruction": "push r12"
          },
          {
            "addr": "14a0b8e49",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0b8e4a",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0b8e4b",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0b8e4c",
            "instruction": "sub rsp, 308h"
          },
          {
            "addr": "14a0b8e53",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "14a0b8e5b",
            "instruction": "movaps [rbp+2C0h+var_50], xmm6"
          },
          {
            "addr": "14a0b8e62",
            "instruction": "mov [rbp+2C0h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "14a0b8e6d",
            "instruction": "mov rsi, rcx"
          },
          {
            "addr": "14a0b8e70",
            "instruction": "call sub_149E66E50",
            "refs": [
              {
                "addr": "0x149e66e50",
                "name": "sub_149E66E50"
              }
            ]
          },
          {
            "addr": "14a0b8e75",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14a0b8e78",
            "instruction": "call sub_14A1271E0",
            "refs": [
              {
                "addr": "0x14a1271e0",
                "name": "sub_14A1271E0"
              }
            ]
          },
          {
            "addr": "14a0b8e7d",
            "instruction": "lea r15, [rsi+18h]"
          },
          {
            "addr": "14a0b8e81",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "14a0b8e84",
            "instruction": "call sub_14A0DB130",
            "refs": [
              {
                "addr": "0x14a0db130",
                "name": "sub_14A0DB130"
              }
            ]
          },
          {
            "addr": "14a0b8e89",
            "instruction": "cmp dword ptr [rax+60h], 0D4C25870h"
          },
          {
            "addr": "14a0b8e90",
            "instruction": "jnz short loc_14A0B8EAC",
            "refs": [
              {
                "addr": "0x14a0b8eac",
                "name": "loc_14A0B8EAC"
              }
            ]
          },
          {
            "addr": "14a0b8e92",
            "instruction": "mov rax, [rax+68h]"
          },
          {
            "addr": "14a0b8e96",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b8e99",
            "instruction": "jz short loc_14A0B8EAC",
            "refs": [
              {
                "addr": "0x14a0b8eac",
                "name": "loc_14A0B8EAC"
              }
            ]
          },
          {
            "addr": "14a0b8e9b",
            "instruction": "mov rcx, [rax+28h]"
          },
          {
            "addr": "14a0b8e9f",
            "instruction": "cmp qword ptr [rax+30h], 10h"
          },
          {
            "addr": "14a0b8ea4",
            "instruction": "jb short loc_14A0B8EC1",
            "refs": [
              {
                "addr": "0x14a0b8ec1",
                "name": "loc_14A0B8EC1"
              }
            ]
          },
          {
            "addr": "14a0b8ea6",
            "instruction": "mov rax, [rax+18h]"
          },
          {
            "addr": "14a0b8eaa",
            "instruction": "jmp short loc_14A0B8EC5",
            "refs": [
              {
                "addr": "0x14a0b8ec5",
                "name": "loc_14A0B8EC5"
              }
            ]
          },
          {
            "addr": "14a0b8eac",
            "instruction": "lea rax, byte_1509056CD",
            "label": "loc_14A0B8EAC",
            "refs": [
              {
                "addr": "0x1509056cd",
                "name": "byte_1509056CD"
              }
            ]
          },
          {
            "addr": "14a0b8eb3",
            "instruction": "mov qword ptr [rbp+2C0h+var_250], rax"
          },
          {
            "addr": "14a0b8eb7",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], 21h ; '!'"
          },
          {
            "addr": "14a0b8ebf",
            "instruction": "jmp short loc_14A0B8ECD",
            "refs": [
              {
                "addr": "0x14a0b8ecd",
                "name": "loc_14A0B8ECD"
              }
            ]
          },
          {
            "addr": "14a0b8ec1",
            "instruction": "add rax, 18h",
            "label": "loc_14A0B8EC1"
          },
          {
            "addr": "14a0b8ec5",
            "instruction": "mov qword ptr [rbp+2C0h+var_250], rax",
            "label": "loc_14A0B8EC5"
          },
          {
            "addr": "14a0b8ec9",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], rcx"
          },
          {
            "addr": "14a0b8ecd",
            "instruction": "lea rcx, [rbp+2C0h+var_290]",
            "label": "loc_14A0B8ECD"
          },
          {
            "addr": "14a0b8ed1",
            "instruction": "lea r8, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b8ed5",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "14a0b8ed8",
            "instruction": "call sub_14A0DD4C0",
            "refs": [
              {
                "addr": "0x14a0dd4c0",
                "name": "sub_14A0DD4C0"
              }
            ]
          },
          {
            "addr": "14a0b8edd",
            "instruction": "mov [rbp+2C0h+var_257], 1"
          },
          {
            "addr": "14a0b8ee1",
            "instruction": "cmp [rbp+2C0h+var_258], 0"
          },
          {
            "addr": "14a0b8ee5",
            "instruction": "jnz loc_14A0B9E55",
            "refs": [
              {
                "addr": "0x14a0b9e55",
                "name": "loc_14A0B9E55"
              }
            ]
          },
          {
            "addr": "14a0b8eeb",
            "instruction": "lea rax, sub_14061BEE0",
            "refs": [
              {
                "addr": "0x14061bee0",
                "name": "sub_14061BEE0"
              }
            ]
          },
          {
            "addr": "14a0b8ef2",
            "instruction": "mov r9d, eax"
          },
          {
            "addr": "14a0b8ef5",
            "instruction": "shr r9d, 8"
          },
          {
            "addr": "14a0b8ef9",
            "instruction": "mov r10d, eax"
          },
          {
            "addr": "14a0b8efc",
            "instruction": "shr r10d, 10h"
          },
          {
            "addr": "14a0b8f00",
            "instruction": "mov r8, rax"
          },
          {
            "addr": "14a0b8f03",
            "instruction": "shr r8, 20h"
          },
          {
            "addr": "14a0b8f07",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "14a0b8f0a",
            "instruction": "shr rdx, 28h"
          },
          {
            "addr": "14a0b8f0e",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "14a0b8f11",
            "instruction": "shr rcx, 30h"
          },
          {
            "addr": "14a0b8f15",
            "instruction": "movsx r11d, al"
          },
          {
            "addr": "14a0b8f19",
            "instruction": "xor r11d, 811C9DC5h"
          },
          {
            "addr": "14a0b8f20",
            "instruction": "imul r11d, 1000193h"
          },
          {
            "addr": "14a0b8f27",
            "instruction": "movsx r9d, r9b"
          },
          {
            "addr": "14a0b8f2b",
            "instruction": "xor r9d, r11d"
          },
          {
            "addr": "14a0b8f2e",
            "instruction": "imul r9d, 1000193h"
          },
          {
            "addr": "14a0b8f35",
            "instruction": "movsx r10d, r10b"
          },
          {
            "addr": "14a0b8f39",
            "instruction": "xor r10d, r9d"
          },
          {
            "addr": "14a0b8f3c",
            "instruction": "imul r9d, r10d, 1000193h"
          },
          {
            "addr": "14a0b8f43",
            "instruction": "mov r10d, eax"
          },
          {
            "addr": "14a0b8f46",
            "instruction": "sar r10d, 18h"
          },
          {
            "addr": "14a0b8f4a",
            "instruction": "xor r10d, r9d"
          },
          {
            "addr": "14a0b8f4d",
            "instruction": "imul r9d, r10d, 1000193h"
          },
          {
            "addr": "14a0b8f54",
            "instruction": "movsx r8d, r8b"
          },
          {
            "addr": "14a0b8f58",
            "instruction": "xor r8d, r9d"
          },
          {
            "addr": "14a0b8f5b",
            "instruction": "imul r8d, 1000193h"
          },
          {
            "addr": "14a0b8f62",
            "instruction": "movsx edx, dl"
          },
          {
            "addr": "14a0b8f65",
            "instruction": "xor edx, r8d"
          },
          {
            "addr": "14a0b8f68",
            "instruction": "imul edx, 1000193h"
          },
          {
            "addr": "14a0b8f6e",
            "instruction": "movsx ecx, cl"
          },
          {
            "addr": "14a0b8f71",
            "instruction": "xor ecx, edx"
          },
          {
            "addr": "14a0b8f73",
            "instruction": "imul ecx, 1000193h"
          },
          {
            "addr": "14a0b8f79",
            "instruction": "sar rax, 38h"
          },
          {
            "addr": "14a0b8f7d",
            "instruction": "xor eax, ecx"
          },
          {
            "addr": "14a0b8f7f",
            "instruction": "imul r9d, eax, 1000193h"
          },
          {
            "addr": "14a0b8f86",
            "instruction": "lea rax, aContainerId; \"Container Id\"",
            "refs": [
              {
                "addr": "0x15090bbcd",
                "name": "aContainerId",
                "string": "Container Id"
              }
            ]
          },
          {
            "addr": "14a0b8f8d",
            "instruction": "mov qword ptr [rbp+2C0h+var_140], rax"
          },
          {
            "addr": "14a0b8f94",
            "instruction": "mov qword ptr [rbp+2C0h+var_140+8], 0Ch"
          },
          {
            "addr": "14a0b8f9f",
            "instruction": "lea rcx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0b8fa3",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b8fa7",
            "instruction": "lea r8, [rbp+2C0h+var_140]"
          },
          {
            "addr": "14a0b8fae",
            "instruction": "call sub_14A0DE190",
            "refs": [
              {
                "addr": "0x14a0de190",
                "name": "sub_14A0DE190"
              }
            ]
          },
          {
            "addr": "14a0b8fb3",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b8fba",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b8fbd",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b8fc1",
            "instruction": "mov edx, 10h",
            "label": "loc_14A0B8FC1"
          },
          {
            "addr": "14a0b8fc6",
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
            "addr": "14a0b8fcc",
            "instruction": "nop"
          },
          {
            "addr": "14a0b8fcd",
            "instruction": "mov rbx, rax",
            "label": "loc_14A0B8FCD"
          },
          {
            "addr": "14a0b8fd0",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b8fd3",
            "instruction": "jz loc_14A0BACC3",
            "refs": [
              {
                "addr": "0x14a0bacc3",
                "name": "loc_14A0BACC3"
              }
            ]
          },
          {
            "addr": "14a0b8fd9",
            "instruction": "xorps xmm6, xmm6",
            "label": "loc_14A0B8FD9"
          },
          {
            "addr": "14a0b8fdc",
            "instruction": "movaps xmmword ptr [rbx], xmm6"
          },
          {
            "addr": "14a0b8fdf",
            "instruction": "lea rax, off_150370580",
            "refs": [
              {
                "addr": "0x150370580",
                "name": "off_150370580"
              }
            ]
          },
          {
            "addr": "14a0b8fe6",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b8fe9",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_238]"
          },
          {
            "addr": "14a0b8ff0",
            "instruction": "mov qword ptr [rbp+2C0h+var_238], rbx"
          },
          {
            "addr": "14a0b8ff7",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b8ffa",
            "instruction": "jz short loc_14A0B900D",
            "refs": [
              {
                "addr": "0x14a0b900d",
                "name": "loc_14A0B900D"
              }
            ]
          },
          {
            "addr": "14a0b8ffc",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b8fff",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14a0b9002",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b9007",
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
            "addr": "14a0b900d",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250+8]",
            "label": "loc_14A0B900D"
          },
          {
            "addr": "14a0b9011",
            "instruction": "mov eax, dword ptr [rbp+2C0h+var_240]"
          },
          {
            "addr": "14a0b9017",
            "instruction": "mov dword ptr [rbp+2C0h+var_D0], eax"
          },
          {
            "addr": "14a0b901d",
            "instruction": "mov qword ptr [rbp+2C0h+var_C8], 0"
          },
          {
            "addr": "14a0b9028",
            "instruction": "mov dword ptr [rbp+2C0h+var_C8+8], 0"
          },
          {
            "addr": "14a0b9032",
            "instruction": "mov [rbp+2C0h+var_B8], 1"
          },
          {
            "addr": "14a0b903d",
            "instruction": "mov [rbp+2C0h+var_B0], 0"
          },
          {
            "addr": "14a0b9048",
            "instruction": "lea rax, sub_141FCDBE0",
            "refs": [
              {
                "addr": "0x141fcdbe0",
                "name": "sub_141FCDBE0"
              }
            ]
          },
          {
            "addr": "14a0b904f",
            "instruction": "mov [rbp+2C0h+var_A8], rax"
          },
          {
            "addr": "14a0b9056",
            "instruction": "lea rax, sub_1409B4F80",
            "refs": [
              {
                "addr": "0x1409b4f80",
                "name": "sub_1409B4F80"
              }
            ]
          },
          {
            "addr": "14a0b905d",
            "instruction": "mov [rbp+2C0h+var_A0], rax"
          },
          {
            "addr": "14a0b9064",
            "instruction": "lea rax, sub_141CD5F00",
            "refs": [
              {
                "addr": "0x141cd5f00",
                "name": "sub_141CD5F00"
              }
            ]
          },
          {
            "addr": "14a0b906b",
            "instruction": "mov [rbp+2C0h+var_98], rax"
          },
          {
            "addr": "14a0b9072",
            "instruction": "lea rax, sub_14A0DE630",
            "refs": [
              {
                "addr": "0x14a0de630",
                "name": "sub_14A0DE630"
              }
            ]
          },
          {
            "addr": "14a0b9079",
            "instruction": "mov [rbp+2C0h+var_90], rax"
          },
          {
            "addr": "14a0b9080",
            "instruction": "lea rax, sub_14A0DE830",
            "refs": [
              {
                "addr": "0x14a0de830",
                "name": "sub_14A0DE830"
              }
            ]
          },
          {
            "addr": "14a0b9087",
            "instruction": "mov qword ptr [rbp+2C0h+var_88], rax"
          },
          {
            "addr": "14a0b908e",
            "instruction": "mov dword ptr [rbp+2C0h+var_88+8], 0"
          },
          {
            "addr": "14a0b9098",
            "instruction": "movups [rbp+2C0h+var_78], xmm6"
          },
          {
            "addr": "14a0b909f",
            "instruction": "lea rdx, [rbp+2C0h+var_D0]",
            "label": "loc_14A0B909F"
          },
          {
            "addr": "14a0b90a6",
            "instruction": "call sub_1409B4D90",
            "refs": [
              {
                "addr": "0x1409b4d90",
                "name": "sub_1409B4D90"
              }
            ]
          },
          {
            "addr": "14a0b90ab",
            "instruction": "nop"
          },
          {
            "addr": "14a0b90ac",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b90b0",
            "instruction": "movzx eax, byte ptr [rcx+1Ch]"
          },
          {
            "addr": "14a0b90b4",
            "instruction": "cmp eax, 2"
          },
          {
            "addr": "14a0b90b7",
            "instruction": "jz short loc_14A0B9102",
            "refs": [
              {
                "addr": "0x14a0b9102",
                "name": "loc_14A0B9102"
              }
            ]
          },
          {
            "addr": "14a0b90b9",
            "instruction": "cmp eax, 1"
          },
          {
            "addr": "14a0b90bc",
            "instruction": "jz short loc_14A0B90CF",
            "refs": [
              {
                "addr": "0x14a0b90cf",
                "name": "loc_14A0B90CF"
              }
            ]
          },
          {
            "addr": "14a0b90be",
            "instruction": "test eax, eax"
          },
          {
            "addr": "14a0b90c0",
            "instruction": "jnz short loc_14A0B913E",
            "refs": [
              {
                "addr": "0x14a0b913e",
                "name": "loc_14A0B913E"
              }
            ]
          },
          {
            "addr": "14a0b90c2",
            "instruction": "mov rax, [rcx+10h]"
          },
          {
            "addr": "14a0b90c6",
            "instruction": "or dword ptr [rax+18h], 40000h"
          },
          {
            "addr": "14a0b90cd",
            "instruction": "jmp short loc_14A0B913E",
            "refs": [
              {
                "addr": "0x14a0b913e",
                "name": "loc_14A0B913E"
              }
            ]
          },
          {
            "addr": "14a0b90cf",
            "instruction": "mov edx, [rcx+18h]",
            "label": "loc_14A0B90CF"
          },
          {
            "addr": "14a0b90d2",
            "instruction": "mov rax, [rcx+10h]"
          },
          {
            "addr": "14a0b90d6",
            "instruction": "mov rax, [rax+78h]"
          },
          {
            "addr": "14a0b90da",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "14a0b90de",
            "instruction": "cmp [rax], edx"
          },
          {
            "addr": "14a0b90e0",
            "instruction": "jz short loc_14A0B90FC",
            "refs": [
              {
                "addr": "0x14a0b90fc",
                "name": "loc_14A0B90FC"
              }
            ]
          },
          {
            "addr": "14a0b90e2",
            "instruction": "add rax, 68h ; 'h'"
          },
          {
            "addr": "14a0b90e6",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "14a0b90f0",
            "instruction": "cmp [rax], edx",
            "label": "loc_14A0B90F0"
          },
          {
            "addr": "14a0b90f2",
            "instruction": "lea rax, [rax+68h]"
          },
          {
            "addr": "14a0b90f6",
            "instruction": "jnz short loc_14A0B90F0",
            "refs": [
              {
                "addr": "0x14a0b90f0",
                "name": "loc_14A0B90F0"
              }
            ]
          },
          {
            "addr": "14a0b90f8",
            "instruction": "add rax, 0FFFFFFFFFFFFFF98h"
          },
          {
            "addr": "14a0b90fc",
            "instruction": "or byte ptr [rax+12h], 4",
            "label": "loc_14A0B90FC"
          },
          {
            "addr": "14a0b9100",
            "instruction": "jmp short loc_14A0B913E",
            "refs": [
              {
                "addr": "0x14a0b913e",
                "name": "loc_14A0B913E"
              }
            ]
          },
          {
            "addr": "14a0b9102",
            "instruction": "mov rax, [rcx+8]",
            "label": "loc_14A0B9102"
          },
          {
            "addr": "14a0b9106",
            "instruction": "mov r8, [rcx+10h]"
          },
          {
            "addr": "14a0b910a",
            "instruction": "mov edx, [rcx+18h]"
          },
          {
            "addr": "14a0b910d",
            "instruction": "mov rcx, [r8+78h]"
          },
          {
            "addr": "14a0b9111",
            "instruction": "mov rcx, [rcx+60h]"
          },
          {
            "addr": "14a0b9115",
            "instruction": "cmp [rcx], edx"
          },
          {
            "addr": "14a0b9117",
            "instruction": "jz short loc_14A0B9134",
            "refs": [
              {
                "addr": "0x14a0b9134",
                "name": "loc_14A0B9134"
              }
            ]
          },
          {
            "addr": "14a0b9119",
            "instruction": "add rcx, 58h ; 'X'"
          },
          {
            "addr": "14a0b911d",
            "instruction": "nop dword ptr [rax]"
          },
          {
            "addr": "14a0b9120",
            "instruction": "cmp [rcx], edx",
            "label": "loc_14A0B9120"
          },
          {
            "addr": "14a0b9122",
            "instruction": "lea rcx, [rcx+58h]"
          },
          {
            "addr": "14a0b9126",
            "instruction": "jnz short loc_14A0B9120",
            "refs": [
              {
                "addr": "0x14a0b9120",
                "name": "loc_14A0B9120"
              }
            ]
          },
          {
            "addr": "14a0b9128",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFA8h"
          },
          {
            "addr": "14a0b912c",
            "instruction": "jmp short loc_14A0B9134",
            "refs": [
              {
                "addr": "0x14a0b9134",
                "name": "loc_14A0B9134"
              }
            ]
          },
          {
            "addr": "14a0b9130",
            "instruction": "mov rcx, [rcx+38h]",
            "label": "loc_14A0B9130"
          },
          {
            "addr": "14a0b9134",
            "instruction": "cmp [rcx+30h], rax",
            "label": "loc_14A0B9134"
          },
          {
            "addr": "14a0b9138",
            "instruction": "jnz short loc_14A0B9130",
            "refs": [
              {
                "addr": "0x14a0b9130",
                "name": "loc_14A0B9130"
              }
            ]
          },
          {
            "addr": "14a0b913a",
            "instruction": "or byte ptr [rcx+12h], 4"
          },
          {
            "addr": "14a0b913e",
            "instruction": "lea rcx, [rbp+2C0h+var_250]",
            "label": "loc_14A0B913E"
          },
          {
            "addr": "14a0b9142",
            "instruction": "call sub_1409AFFF0",
            "refs": [
              {
                "addr": "0x1409afff0",
                "name": "sub_1409AFFF0"
              }
            ]
          },
          {
            "addr": "14a0b9147",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9148",
            "instruction": "lea rcx, [rbp+2C0h+var_238]",
            "label": "loc_14A0B9148"
          },
          {
            "addr": "14a0b914f",
            "instruction": "call sub_1409B5B60",
            "refs": [
              {
                "addr": "0x1409b5b60",
                "name": "sub_1409B5B60"
              }
            ]
          },
          {
            "addr": "14a0b9154",
            "instruction": "lea rbx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0b9158",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b915c",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "14a0b915f",
            "instruction": "call sub_14A0DE9A0",
            "refs": [
              {
                "addr": "0x14a0de9a0",
                "name": "sub_14A0DE9A0"
              }
            ]
          },
          {
            "addr": "14a0b9164",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b9168",
            "instruction": "mov rax, [rax+58h]"
          },
          {
            "addr": "14a0b916c",
            "instruction": "mov byte ptr [rax+0E0h], 4"
          },
          {
            "addr": "14a0b9173",
            "instruction": "lea rax, aSessionId; \"Session Id\"",
            "refs": [
              {
                "addr": "0x15090bc56",
                "name": "aSessionId",
                "string": "Session Id"
              }
            ]
          },
          {
            "addr": "14a0b917a",
            "instruction": "mov qword ptr [rbp+2C0h+var_140], rax"
          },
          {
            "addr": "14a0b9181",
            "instruction": "mov qword ptr [rbp+2C0h+var_140+8], 0Ah"
          },
          {
            "addr": "14a0b918c",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b9190",
            "instruction": "lea r8, [rbp+2C0h+var_140]"
          },
          {
            "addr": "14a0b9197",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "14a0b919a",
            "instruction": "mov r9d, 0CCF7ED9Dh"
          },
          {
            "addr": "14a0b91a0",
            "instruction": "call sub_14A0DE190",
            "refs": [
              {
                "addr": "0x14a0de190",
                "name": "sub_14A0DE190"
              }
            ]
          },
          {
            "addr": "14a0b91a5",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b91ac",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b91af",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b91b3",
            "instruction": "mov edx, 10h",
            "label": "loc_14A0B91B3"
          },
          {
            "addr": "14a0b91b8",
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
            "addr": "14a0b91be",
            "instruction": "nop"
          },
          {
            "addr": "14a0b91bf",
            "instruction": "mov rbx, rax",
            "label": "loc_14A0B91BF"
          },
          {
            "addr": "14a0b91c2",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b91c5",
            "instruction": "jz loc_14A0BACD3",
            "refs": [
              {
                "addr": "0x14a0bacd3",
                "name": "loc_14A0BACD3"
              }
            ]
          },
          {
            "addr": "14a0b91cb",
            "instruction": "xorps xmm6, xmm6",
            "label": "loc_14A0B91CB"
          },
          {
            "addr": "14a0b91ce",
            "instruction": "movaps xmmword ptr [rbx], xmm6"
          },
          {
            "addr": "14a0b91d1",
            "instruction": "lea rax, off_150280EA0",
            "refs": [
              {
                "addr": "0x150280ea0",
                "name": "off_150280EA0"
              }
            ]
          },
          {
            "addr": "14a0b91d8",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b91db",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_238]"
          },
          {
            "addr": "14a0b91e2",
            "instruction": "mov qword ptr [rbp+2C0h+var_238], rbx"
          },
          {
            "addr": "14a0b91e9",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b91ec",
            "instruction": "jz short loc_14A0B91FF",
            "refs": [
              {
                "addr": "0x14a0b91ff",
                "name": "loc_14A0B91FF"
              }
            ]
          },
          {
            "addr": "14a0b91ee",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b91f1",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14a0b91f4",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b91f9",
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
            "addr": "14a0b91ff",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250+8]",
            "label": "loc_14A0B91FF"
          },
          {
            "addr": "14a0b9203",
            "instruction": "mov eax, dword ptr [rbp+2C0h+var_240]"
          },
          {
            "addr": "14a0b9209",
            "instruction": "mov dword ptr [rbp+2C0h+var_D0], eax"
          },
          {
            "addr": "14a0b920f",
            "instruction": "mov qword ptr [rbp+2C0h+var_C8], 0"
          },
          {
            "addr": "14a0b921a",
            "instruction": "mov dword ptr [rbp+2C0h+var_C8+8], 0"
          },
          {
            "addr": "14a0b9224",
            "instruction": "mov [rbp+2C0h+var_B8], 1"
          },
          {
            "addr": "14a0b922f",
            "instruction": "mov [rbp+2C0h+var_B0], 0"
          },
          {
            "addr": "14a0b923a",
            "instruction": "lea rax, sub_140B673C0",
            "refs": [
              {
                "addr": "0x140b673c0",
                "name": "sub_140B673C0"
              }
            ]
          },
          {
            "addr": "14a0b9241",
            "instruction": "mov [rbp+2C0h+var_A8], rax"
          },
          {
            "addr": "14a0b9248",
            "instruction": "lea rax, sub_1409B4F80",
            "refs": [
              {
                "addr": "0x1409b4f80",
                "name": "sub_1409B4F80"
              }
            ]
          },
          {
            "addr": "14a0b924f",
            "instruction": "mov [rbp+2C0h+var_A0], rax"
          },
          {
            "addr": "14a0b9256",
            "instruction": "lea rax, sub_140B66FF0",
            "refs": [
              {
                "addr": "0x140b66ff0",
                "name": "sub_140B66FF0"
              }
            ]
          },
          {
            "addr": "14a0b925d",
            "instruction": "mov [rbp+2C0h+var_98], rax"
          },
          {
            "addr": "14a0b9264",
            "instruction": "lea rax, sub_14A0DEB00",
            "refs": [
              {
                "addr": "0x14a0deb00",
                "name": "sub_14A0DEB00"
              }
            ]
          },
          {
            "addr": "14a0b926b",
            "instruction": "mov [rbp+2C0h+var_90], rax"
          },
          {
            "addr": "14a0b9272",
            "instruction": "lea rax, sub_14A0DED10",
            "refs": [
              {
                "addr": "0x14a0ded10",
                "name": "sub_14A0DED10"
              }
            ]
          },
          {
            "addr": "14a0b9279",
            "instruction": "mov qword ptr [rbp+2C0h+var_88], rax"
          },
          {
            "addr": "14a0b9280",
            "instruction": "mov dword ptr [rbp+2C0h+var_88+8], 0"
          },
          {
            "addr": "14a0b928a",
            "instruction": "movups [rbp+2C0h+var_78], xmm6"
          },
          {
            "addr": "14a0b9291",
            "instruction": "lea rdx, [rbp+2C0h+var_D0]",
            "label": "loc_14A0B9291"
          },
          {
            "addr": "14a0b9298",
            "instruction": "call sub_1409B4D90",
            "refs": [
              {
                "addr": "0x1409b4d90",
                "name": "sub_1409B4D90"
              }
            ]
          },
          {
            "addr": "14a0b929d",
            "instruction": "nop"
          },
          {
            "addr": "14a0b929e",
            "instruction": "lea rcx, [rbp+2C0h+var_250]",
            "label": "loc_14A0B929E"
          },
          {
            "addr": "14a0b92a2",
            "instruction": "call sub_1409AFFF0",
            "refs": [
              {
                "addr": "0x1409afff0",
                "name": "sub_1409AFFF0"
              }
            ]
          },
          {
            "addr": "14a0b92a7",
            "instruction": "nop"
          },
          {
            "addr": "14a0b92a8",
            "instruction": "lea rcx, [rbp+2C0h+var_238]",
            "label": "loc_14A0B92A8"
          },
          {
            "addr": "14a0b92af",
            "instruction": "call sub_1409B5B60",
            "refs": [
              {
                "addr": "0x1409b5b60",
                "name": "sub_1409B5B60"
              }
            ]
          },
          {
            "addr": "14a0b92b4",
            "instruction": "lea rcx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0b92b8",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b92bc",
            "instruction": "call sub_14A0DE9A0",
            "refs": [
              {
                "addr": "0x14a0de9a0",
                "name": "sub_14A0DE9A0"
              }
            ]
          },
          {
            "addr": "14a0b92c1",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b92c5",
            "instruction": "mov rax, [rax+58h]"
          },
          {
            "addr": "14a0b92c9",
            "instruction": "mov byte ptr [rax+0E0h], 1"
          },
          {
            "addr": "14a0b92d0",
            "instruction": "mov [rbp+2C0h+var_5C], 0"
          },
          {
            "addr": "14a0b92d9",
            "instruction": "mov [rbp+2C0h+var_60], 0"
          },
          {
            "addr": "14a0b92e3",
            "instruction": "mov eax, [rbp+2C0h+var_260]"
          },
          {
            "addr": "14a0b92e6",
            "instruction": "cmp eax, 4"
          },
          {
            "addr": "14a0b92e9",
            "instruction": "jz loc_14A0B96C3",
            "refs": [
              {
                "addr": "0x14a0b96c3",
                "name": "loc_14A0B96C3"
              }
            ]
          },
          {
            "addr": "14a0b92ef",
            "instruction": "cmp eax, 1"
          },
          {
            "addr": "14a0b92f2",
            "instruction": "jnz loc_14A0B93A3",
            "refs": [
              {
                "addr": "0x14a0b93a3",
                "name": "loc_14A0B93A3"
              }
            ]
          },
          {
            "addr": "14a0b92f8",
            "instruction": "lea rcx, [rbp+2C0h+var_290]",
            "label": "loc_14A0B92F8"
          },
          {
            "addr": "14a0b92fc",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b9300",
            "instruction": "call sub_14A0DE9A0",
            "refs": [
              {
                "addr": "0x14a0de9a0",
                "name": "sub_14A0DE9A0"
              }
            ]
          },
          {
            "addr": "14a0b9305",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9306",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b930a",
            "instruction": "mov rdi, [rax+58h]"
          },
          {
            "addr": "14a0b930e",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b9315",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9318",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b931c",
            "instruction": "mov edx, 40h ; '@'"
          },
          {
            "addr": "14a0b9321",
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
            "addr": "14a0b9327",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9328",
            "instruction": "mov rbx, rax",
            "label": "loc_14A0B9328"
          },
          {
            "addr": "14a0b932b",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b932e",
            "instruction": "jz loc_14A0BAD53",
            "refs": [
              {
                "addr": "0x14a0bad53",
                "name": "loc_14A0BAD53"
              }
            ]
          },
          {
            "addr": "14a0b9334",
            "instruction": "mov qword ptr [rbx+8], 0FFFFFFFFFFFFFFFFh",
            "label": "loc_14A0B9334"
          },
          {
            "addr": "14a0b933c",
            "instruction": "mov qword ptr [rbx+10h], 0"
          },
          {
            "addr": "14a0b9344",
            "instruction": "mov byte ptr [rbx+18h], 0FFh"
          },
          {
            "addr": "14a0b9348",
            "instruction": "lea rax, off_150507C80",
            "refs": [
              {
                "addr": "0x150507c80",
                "name": "off_150507C80"
              }
            ]
          },
          {
            "addr": "14a0b934f",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b9352",
            "instruction": "mov qword ptr [rbx+20h], 1"
          },
          {
            "addr": "14a0b935a",
            "instruction": "mov qword ptr [rbx+28h], 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "14a0b9362",
            "instruction": "mov qword ptr [rbx+30h], 0"
          },
          {
            "addr": "14a0b936a",
            "instruction": "mov word ptr [rbx+38h], 0"
          },
          {
            "addr": "14a0b9370",
            "instruction": "mov eax, [rbp+2C0h+var_60]"
          },
          {
            "addr": "14a0b9376",
            "instruction": "mov [rbx+3Ah], eax"
          },
          {
            "addr": "14a0b9379",
            "instruction": "movzx eax, [rbp+2C0h+var_5C]"
          },
          {
            "addr": "14a0b9380",
            "instruction": "mov [rbx+3Eh], ax"
          },
          {
            "addr": "14a0b9384",
            "instruction": "mov rcx, [rdi+18h]"
          },
          {
            "addr": "14a0b9388",
            "instruction": "mov [rdi+18h], rbx"
          },
          {
            "addr": "14a0b938c",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b938f",
            "instruction": "jz short loc_14A0B93A3",
            "refs": [
              {
                "addr": "0x14a0b93a3",
                "name": "loc_14A0B93A3"
              }
            ]
          },
          {
            "addr": "14a0b9391",
            "instruction": "mov rax, [rcx]",
            "label": "loc_14A0B9391"
          },
          {
            "addr": "14a0b9394",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "14a0b9398",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b939d",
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
            "addr": "14a0b93a3",
            "instruction": "lea rax, aTitle; \"Title\"",
            "label": "loc_14A0B93A3",
            "refs": [
              {
                "addr": "0x1508d3a66",
                "name": "aTitle",
                "string": "Title"
              }
            ]
          },
          {
            "addr": "14a0b93aa",
            "instruction": "mov qword ptr [rbp+2C0h+var_140], rax"
          },
          {
            "addr": "14a0b93b1",
            "instruction": "mov qword ptr [rbp+2C0h+var_140+8], 5"
          },
          {
            "addr": "14a0b93bc",
            "instruction": "lea rcx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0b93c0",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b93c4",
            "instruction": "lea r8, [rbp+2C0h+var_140]"
          },
          {
            "addr": "14a0b93cb",
            "instruction": "mov r9d, 4E59E625h"
          },
          {
            "addr": "14a0b93d1",
            "instruction": "call sub_14A0DE190",
            "refs": [
              {
                "addr": "0x14a0de190",
                "name": "sub_14A0DE190"
              }
            ]
          },
          {
            "addr": "14a0b93d6",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b93dd",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b93e0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b93e4",
            "instruction": "mov edx, 10h",
            "label": "loc_14A0B93E4"
          },
          {
            "addr": "14a0b93e9",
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
            "addr": "14a0b93ef",
            "instruction": "nop"
          },
          {
            "addr": "14a0b93f0",
            "instruction": "mov rbx, rax",
            "label": "loc_14A0B93F0"
          },
          {
            "addr": "14a0b93f3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b93f6",
            "instruction": "jz loc_14A0BACE3",
            "refs": [
              {
                "addr": "0x14a0bace3",
                "name": "loc_14A0BACE3"
              }
            ]
          },
          {
            "addr": "14a0b93fc",
            "instruction": "movaps xmmword ptr [rbx], xmm6",
            "label": "loc_14A0B93FC"
          },
          {
            "addr": "14a0b93ff",
            "instruction": "lea rax, off_150274720",
            "refs": [
              {
                "addr": "0x150274720",
                "name": "off_150274720"
              }
            ]
          },
          {
            "addr": "14a0b9406",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b9409",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_238]"
          },
          {
            "addr": "14a0b9410",
            "instruction": "mov qword ptr [rbp+2C0h+var_238], rbx"
          },
          {
            "addr": "14a0b9417",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b941a",
            "instruction": "jz short loc_14A0B942D",
            "refs": [
              {
                "addr": "0x14a0b942d",
                "name": "loc_14A0B942D"
              }
            ]
          },
          {
            "addr": "14a0b941c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b941f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14a0b9422",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b9427",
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
            "addr": "14a0b942d",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250+8]",
            "label": "loc_14A0B942D"
          },
          {
            "addr": "14a0b9431",
            "instruction": "mov eax, dword ptr [rbp+2C0h+var_240]"
          },
          {
            "addr": "14a0b9437",
            "instruction": "mov dword ptr [rbp+2C0h+var_D0], eax"
          },
          {
            "addr": "14a0b943d",
            "instruction": "mov qword ptr [rbp+2C0h+var_C8], 0"
          },
          {
            "addr": "14a0b9448",
            "instruction": "mov dword ptr [rbp+2C0h+var_C8+8], 0"
          },
          {
            "addr": "14a0b9452",
            "instruction": "mov [rbp+2C0h+var_B8], 1"
          },
          {
            "addr": "14a0b945d",
            "instruction": "mov [rbp+2C0h+var_B0], 0"
          },
          {
            "addr": "14a0b9468",
            "instruction": "lea rax, sub_1409B4F50",
            "refs": [
              {
                "addr": "0x1409b4f50",
                "name": "sub_1409B4F50"
              }
            ]
          },
          {
            "addr": "14a0b946f",
            "instruction": "mov [rbp+2C0h+var_A8], rax"
          },
          {
            "addr": "14a0b9476",
            "instruction": "lea rax, sub_1409B4F80",
            "refs": [
              {
                "addr": "0x1409b4f80",
                "name": "sub_1409B4F80"
              }
            ]
          },
          {
            "addr": "14a0b947d",
            "instruction": "mov [rbp+2C0h+var_A0], rax"
          },
          {
            "addr": "14a0b9484",
            "instruction": "lea rax, sub_1409B1700",
            "refs": [
              {
                "addr": "0x1409b1700",
                "name": "sub_1409B1700"
              }
            ]
          },
          {
            "addr": "14a0b948b",
            "instruction": "mov [rbp+2C0h+var_98], rax"
          },
          {
            "addr": "14a0b9492",
            "instruction": "lea rax, sub_14A0DEF50",
            "refs": [
              {
                "addr": "0x14a0def50",
                "name": "sub_14A0DEF50"
              }
            ]
          },
          {
            "addr": "14a0b9499",
            "instruction": "mov [rbp+2C0h+var_90], rax"
          },
          {
            "addr": "14a0b94a0",
            "instruction": "lea rax, sub_14A0DF1B0",
            "refs": [
              {
                "addr": "0x14a0df1b0",
                "name": "sub_14A0DF1B0"
              }
            ]
          },
          {
            "addr": "14a0b94a7",
            "instruction": "mov qword ptr [rbp+2C0h+var_88], rax"
          },
          {
            "addr": "14a0b94ae",
            "instruction": "mov dword ptr [rbp+2C0h+var_88+8], 0"
          },
          {
            "addr": "14a0b94b8",
            "instruction": "movups [rbp+2C0h+var_78], xmm6"
          },
          {
            "addr": "14a0b94bf",
            "instruction": "lea rdx, [rbp+2C0h+var_D0]",
            "label": "loc_14A0B94BF"
          },
          {
            "addr": "14a0b94c6",
            "instruction": "call sub_1409B4D90",
            "refs": [
              {
                "addr": "0x1409b4d90",
                "name": "sub_1409B4D90"
              }
            ]
          },
          {
            "addr": "14a0b94cb",
            "instruction": "nop"
          },
          {
            "addr": "14a0b94cc",
            "instruction": "lea rcx, [rbp+2C0h+var_250]",
            "label": "loc_14A0B94CC"
          },
          {
            "addr": "14a0b94d0",
            "instruction": "call sub_1409AFFF0",
            "refs": [
              {
                "addr": "0x1409afff0",
                "name": "sub_1409AFFF0"
              }
            ]
          },
          {
            "addr": "14a0b94d5",
            "instruction": "nop"
          },
          {
            "addr": "14a0b94d6",
            "instruction": "lea rcx, [rbp+2C0h+var_238]"
          },
          {
            "addr": "14a0b94dd",
            "instruction": "call sub_1409B5B60",
            "refs": [
              {
                "addr": "0x1409b5b60",
                "name": "sub_1409B5B60"
              }
            ]
          },
          {
            "addr": "14a0b94e2",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14a0b94e5",
            "instruction": "movups [rbp+2C0h+var_130+8], xmm0"
          },
          {
            "addr": "14a0b94ec",
            "instruction": "movups [rbp+2C0h+var_118], xmm0"
          },
          {
            "addr": "14a0b94f3",
            "instruction": "movups [rbp+2C0h+var_108], xmm0"
          },
          {
            "addr": "14a0b94fa",
            "instruction": "movups [rbp+2C0h+var_E8], xmm0"
          },
          {
            "addr": "14a0b9501",
            "instruction": "movups xmmword ptr [rbp+2C0h+Src], xmm0"
          },
          {
            "addr": "14a0b9508",
            "instruction": "mov [rbp+2C0h+var_D8], 0"
          },
          {
            "addr": "14a0b9513",
            "instruction": "mov qword ptr [rbp+2C0h+var_140+8], 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "14a0b951e",
            "instruction": "mov qword ptr [rbp+2C0h+var_130], 0"
          },
          {
            "addr": "14a0b9529",
            "instruction": "mov byte ptr [rbp+2C0h+var_130+8], 0FFh"
          },
          {
            "addr": "14a0b9530",
            "instruction": "lea rax, off_150286790",
            "refs": [
              {
                "addr": "0x150286790",
                "name": "off_150286790"
              }
            ]
          },
          {
            "addr": "14a0b9537",
            "instruction": "mov qword ptr [rbp+2C0h+var_140], rax"
          },
          {
            "addr": "14a0b953e",
            "instruction": "movups xmmword ptr [rbp+1A0h], xmm0"
          },
          {
            "addr": "14a0b9545",
            "instruction": "movups [rbp+2C0h+var_118+8], xmm0"
          },
          {
            "addr": "14a0b954c",
            "instruction": "mov qword ptr [rbp+2C0h+var_108+8], 0"
          },
          {
            "addr": "14a0b9557",
            "instruction": "mov cl, 1; bool",
            "label": "loc_14A0B9557",
            "comments": [
              "bool"
            ]
          },
          {
            "addr": "14a0b9559",
            "instruction": "call ?_Init@locale@std@@CAPEAV_Locimp@12@_N@Z; std::locale::_Init(bool)",
            "refs": [
              {
                "addr": "0x1500caae0",
                "name": "?_Init@locale@std@@CAPEAV_Locimp@12@_N@Z"
              }
            ]
          },
          {
            "addr": "14a0b955e",
            "instruction": "nop"
          },
          {
            "addr": "14a0b955f",
            "instruction": "lea rbx, [rbp+2C0h+var_108]"
          },
          {
            "addr": "14a0b9566",
            "instruction": "mov qword ptr [rbp+2C0h+var_108+8], rax"
          },
          {
            "addr": "14a0b956d",
            "instruction": "mov rcx, rbx",
            "label": "loc_14A0B956D"
          },
          {
            "addr": "14a0b9570",
            "instruction": "call sub_1409DACA0",
            "refs": [
              {
                "addr": "0x1409daca0",
                "name": "sub_1409DACA0"
              }
            ]
          },
          {
            "addr": "14a0b9575",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9576",
            "instruction": "mov qword ptr [rbp+2C0h+var_118], rax"
          },
          {
            "addr": "14a0b957d",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "14a0b9580",
            "instruction": "call sub_1409DAE20",
            "refs": [
              {
                "addr": "0x1409dae20",
                "name": "sub_1409DAE20"
              }
            ]
          },
          {
            "addr": "14a0b9585",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9586",
            "instruction": "lea rcx, [rbp+2C0h+var_140+8]"
          },
          {
            "addr": "14a0b958d",
            "instruction": "lea rdx, [rbp+2C0h+var_120]"
          },
          {
            "addr": "14a0b9594",
            "instruction": "mov qword ptr [rbp+2C0h+var_118+8], rax"
          },
          {
            "addr": "14a0b959b",
            "instruction": "movups xmmword ptr [rbp+2C0h+Src], xmm6"
          },
          {
            "addr": "14a0b95a2",
            "instruction": "mov qword ptr [rbp+2C0h+var_E8], 0"
          },
          {
            "addr": "14a0b95ad",
            "instruction": "mov qword ptr [rbp+2C0h+var_E8+8], 0Fh"
          },
          {
            "addr": "14a0b95b8",
            "instruction": "mov [rbp+2C0h+var_D8], 0"
          },
          {
            "addr": "14a0b95c3",
            "instruction": "mov qword ptr [rbp+2C0h+var_140+8], 100h"
          },
          {
            "addr": "14a0b95ce",
            "instruction": "movdqu xmm0, xmmword ptr [rcx]"
          },
          {
            "addr": "14a0b95d2",
            "instruction": "movdqu [rbp+2C0h+var_C8], xmm0"
          },
          {
            "addr": "14a0b95da",
            "instruction": "movzx eax, byte ptr [rcx+10h]"
          },
          {
            "addr": "14a0b95de",
            "instruction": "mov byte ptr [rbp+2C0h+var_B8], al"
          },
          {
            "addr": "14a0b95e4",
            "instruction": "lea rax, off_150286790",
            "refs": [
              {
                "addr": "0x150286790",
                "name": "off_150286790"
              }
            ]
          },
          {
            "addr": "14a0b95eb",
            "instruction": "mov [rbp+2C0h+var_D0], rax"
          },
          {
            "addr": "14a0b95f2",
            "instruction": "lea rcx, [rbp+2C0h+var_B0]"
          },
          {
            "addr": "14a0b95f9",
            "instruction": "call sub_140C39A30",
            "label": "loc_14A0B95F9",
            "refs": [
              {
                "addr": "0x140c39a30",
                "name": "sub_140C39A30"
              }
            ]
          },
          {
            "addr": "14a0b95fe",
            "instruction": "nop"
          },
          {
            "addr": "14a0b95ff",
            "instruction": "movups [rbp+2C0h+var_78], xmm6"
          },
          {
            "addr": "14a0b9606",
            "instruction": "movups [rbp+2C0h+var_88], xmm6"
          },
          {
            "addr": "14a0b960d",
            "instruction": "mov rbx, qword ptr [rbp+2C0h+var_E8]"
          },
          {
            "addr": "14a0b9614",
            "instruction": "cmp qword ptr [rbp+2C0h+var_E8+8], 10h"
          },
          {
            "addr": "14a0b961c",
            "instruction": "jb short loc_14A0B9627",
            "refs": [
              {
                "addr": "0x14a0b9627",
                "name": "loc_14A0B9627"
              }
            ]
          },
          {
            "addr": "14a0b961e",
            "instruction": "mov r14, [rbp+2C0h+Src]"
          },
          {
            "addr": "14a0b9625",
            "instruction": "jmp short loc_14A0B962E",
            "refs": [
              {
                "addr": "0x14a0b962e",
                "name": "loc_14A0B962E"
              }
            ]
          },
          {
            "addr": "14a0b9627",
            "instruction": "lea r14, [rbp+2C0h+Src]",
            "label": "loc_14A0B9627"
          },
          {
            "addr": "14a0b962e",
            "instruction": "test rbx, rbx",
            "label": "loc_14A0B962E"
          },
          {
            "addr": "14a0b9631",
            "instruction": "js loc_14A0BADD8",
            "refs": [
              {
                "addr": "0x14a0badd8",
                "name": "loc_14A0BADD8"
              }
            ]
          },
          {
            "addr": "14a0b9637",
            "instruction": "lea r13, [rbp+2C0h+var_88]"
          },
          {
            "addr": "14a0b963e",
            "instruction": "cmp rbx, 0Fh"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0xf78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_310",
            "offset": "0xf88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0xf90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0xf98",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0xfa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0xfb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0xfc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0xfc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0xfd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0xfd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0xfe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0xfe8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0xff0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_290",
            "offset": "0x1008",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x1038",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_258",
            "offset": "0x1040",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_257",
            "offset": "0x1041",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_250",
            "offset": "0x1048",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x1058",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x1060",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x1070",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x1078",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x1080",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x1088",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_208",
            "offset": "0x1090",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x1158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0x1168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_120",
            "offset": "0x1178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x1180",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_108",
            "offset": "0x1190",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Src",
            "offset": "0x11a0",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_E8",
            "offset": "0x11b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x11c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x11c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x11d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x11e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x11e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x11f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x11f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x1200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x1208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x1210",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1220",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_5C",
            "offset": "0x123c",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_58",
            "offset": "0x1240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x12a0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x12b0",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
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
      "addr": "0x14A0B8E40",
      "asm": {
        "name": "sub_14A0B8E40",
        "start_ea": "0x14a0b8e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "14a0b9642",
            "instruction": "ja short loc_14A0B9666",
            "refs": [
              {
                "addr": "0x14a0b9666",
                "name": "loc_14A0B9666"
              }
            ]
          },
          {
            "addr": "14a0b9644",
            "instruction": "mov qword ptr [rbp+2C0h+var_78], rbx"
          },
          {
            "addr": "14a0b964b",
            "instruction": "mov qword ptr [rbp+2C0h+var_78+8], 0Fh"
          },
          {
            "addr": "14a0b9656",
            "instruction": "movdqu xmm0, xmmword ptr [r14]"
          },
          {
            "addr": "14a0b965b",
            "instruction": "movdqu xmmword ptr [r13+0], xmm0"
          },
          {
            "addr": "14a0b9661",
            "instruction": "jmp loc_14A0B97A9",
            "refs": [
              {
                "addr": "0x14a0b97a9",
                "name": "loc_14A0B97A9"
              }
            ]
          },
          {
            "addr": "14a0b9666",
            "instruction": "mov rdx, rbx",
            "label": "loc_14A0B9666"
          },
          {
            "addr": "14a0b9669",
            "instruction": "or rdx, 0Fh"
          },
          {
            "addr": "14a0b966d",
            "instruction": "cmp rdx, 17h"
          },
          {
            "addr": "14a0b9671",
            "instruction": "mov edi, 16h"
          },
          {
            "addr": "14a0b9676",
            "instruction": "cmovnb rdi, rdx"
          },
          {
            "addr": "14a0b967a",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b9681",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9684",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b9688",
            "instruction": "cmp rdx, 0FFFh"
          },
          {
            "addr": "14a0b968f",
            "instruction": "jb loc_14A0B9765",
            "refs": [
              {
                "addr": "0x14a0b9765",
                "name": "loc_14A0B9765"
              }
            ]
          },
          {
            "addr": "14a0b9695",
            "instruction": "lea r12, [rdi+28h]"
          },
          {
            "addr": "14a0b9699",
            "instruction": "mov rdx, r12",
            "label": "loc_14A0B9699"
          },
          {
            "addr": "14a0b969c",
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
            "addr": "14a0b96a2",
            "instruction": "nop"
          },
          {
            "addr": "14a0b96a3",
            "instruction": "mov r15, rax"
          },
          {
            "addr": "14a0b96a6",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b96a9",
            "instruction": "jz loc_14A0BADB3",
            "refs": [
              {
                "addr": "0x14a0badb3",
                "name": "loc_14A0BADB3"
              }
            ]
          },
          {
            "addr": "14a0b96af",
            "instruction": "mov rax, r15",
            "label": "loc_14A0B96AF"
          },
          {
            "addr": "14a0b96b2",
            "instruction": "add r15, 27h ; '''"
          },
          {
            "addr": "14a0b96b6",
            "instruction": "and r15, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "14a0b96ba",
            "instruction": "mov [r15-8], rax"
          },
          {
            "addr": "14a0b96be",
            "instruction": "jmp loc_14A0B977F",
            "refs": [
              {
                "addr": "0x14a0b977f",
                "name": "loc_14A0B977F"
              }
            ]
          },
          {
            "addr": "14a0b96c3",
            "instruction": "lea rcx, [rbp+2C0h+var_290]",
            "label": "loc_14A0B96C3"
          },
          {
            "addr": "14a0b96c7",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b96cb",
            "instruction": "call sub_140C470D0",
            "refs": [
              {
                "addr": "0x140c470d0",
                "name": "sub_140C470D0"
              }
            ]
          },
          {
            "addr": "14a0b96d0",
            "instruction": "nop"
          },
          {
            "addr": "14a0b96d1",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b96d5",
            "instruction": "mov rdi, [rax+48h]"
          },
          {
            "addr": "14a0b96d9",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b96e0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b96e3",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b96e7",
            "instruction": "mov edx, 40h ; '@'"
          },
          {
            "addr": "14a0b96ec",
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
            "addr": "14a0b96f2",
            "instruction": "nop"
          },
          {
            "addr": "14a0b96f3",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14a0b96f6",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b96f9",
            "instruction": "jz loc_14A0BAD63",
            "refs": [
              {
                "addr": "0x14a0bad63",
                "name": "loc_14A0BAD63"
              }
            ]
          },
          {
            "addr": "14a0b96ff",
            "instruction": "mov qword ptr [rbx+8], 0FFFFFFFFFFFFFFFFh",
            "label": "loc_14A0B96FF"
          },
          {
            "addr": "14a0b9707",
            "instruction": "mov qword ptr [rbx+10h], 0"
          },
          {
            "addr": "14a0b970f",
            "instruction": "mov byte ptr [rbx+18h], 0FFh"
          },
          {
            "addr": "14a0b9713",
            "instruction": "lea rax, off_150507C80",
            "refs": [
              {
                "addr": "0x150507c80",
                "name": "off_150507C80"
              }
            ]
          },
          {
            "addr": "14a0b971a",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b971d",
            "instruction": "mov qword ptr [rbx+20h], 1"
          },
          {
            "addr": "14a0b9725",
            "instruction": "mov qword ptr [rbx+28h], 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "14a0b972d",
            "instruction": "mov qword ptr [rbx+30h], 0"
          },
          {
            "addr": "14a0b9735",
            "instruction": "mov word ptr [rbx+38h], 0"
          },
          {
            "addr": "14a0b973b",
            "instruction": "mov eax, [rbp+2C0h+var_60]"
          },
          {
            "addr": "14a0b9741",
            "instruction": "mov [rbx+3Ah], eax"
          },
          {
            "addr": "14a0b9744",
            "instruction": "movzx eax, [rbp+2C0h+var_5C]"
          },
          {
            "addr": "14a0b974b",
            "instruction": "mov [rbx+3Eh], ax"
          },
          {
            "addr": "14a0b974f",
            "instruction": "mov rcx, [rdi+8]"
          },
          {
            "addr": "14a0b9753",
            "instruction": "mov [rdi+8], rbx"
          },
          {
            "addr": "14a0b9757",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b975a",
            "instruction": "jnz loc_14A0B9391",
            "refs": [
              {
                "addr": "0x14a0b9391",
                "name": "loc_14A0B9391"
              }
            ]
          },
          {
            "addr": "14a0b9760",
            "instruction": "jmp loc_14A0B93A3",
            "refs": [
              {
                "addr": "0x14a0b93a3",
                "name": "loc_14A0B93A3"
              }
            ]
          },
          {
            "addr": "14a0b9765",
            "instruction": "lea r12, [rdi+1]",
            "label": "loc_14A0B9765"
          },
          {
            "addr": "14a0b9769",
            "instruction": "mov rdx, r12",
            "label": "loc_14A0B9769"
          },
          {
            "addr": "14a0b976c",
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
            "addr": "14a0b9772",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9773",
            "instruction": "mov r15, rax",
            "label": "loc_14A0B9773"
          },
          {
            "addr": "14a0b9776",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b9779",
            "instruction": "jz loc_14A0BADC1",
            "refs": [
              {
                "addr": "0x14a0badc1",
                "name": "loc_14A0BADC1"
              }
            ]
          },
          {
            "addr": "14a0b977f",
            "instruction": "mov qword ptr [rbp+2C0h+var_88], r15",
            "label": "loc_14A0B977F"
          },
          {
            "addr": "14a0b9786",
            "instruction": "mov qword ptr [rbp+2C0h+var_78], rbx"
          },
          {
            "addr": "14a0b978d",
            "instruction": "mov qword ptr [rbp+2C0h+var_78+8], rdi"
          },
          {
            "addr": "14a0b9794",
            "instruction": "inc rbx"
          },
          {
            "addr": "14a0b9797",
            "instruction": "mov rcx, r15; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "14a0b979a",
            "instruction": "mov rdx, r14; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "14a0b979d",
            "instruction": "mov r8, rbx; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "14a0b97a0",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "14a0b97a5",
            "instruction": "lea r15, [rsi+18h]"
          },
          {
            "addr": "14a0b97a9",
            "instruction": "lea r14, [rbp+2C0h+var_C8]",
            "label": "loc_14A0B97A9"
          },
          {
            "addr": "14a0b97b0",
            "instruction": "mov rax, [rbp+2C0h+var_D8]"
          },
          {
            "addr": "14a0b97b7",
            "instruction": "mov [rbp+2C0h+var_68], rax"
          },
          {
            "addr": "14a0b97be",
            "instruction": "mov eax, [rbp+2C0h+var_260]"
          },
          {
            "addr": "14a0b97c1",
            "instruction": "cmp eax, 4"
          },
          {
            "addr": "14a0b97c4",
            "instruction": "jz loc_14A0B988F",
            "refs": [
              {
                "addr": "0x14a0b988f",
                "name": "loc_14A0B988F"
              }
            ]
          },
          {
            "addr": "14a0b97ca",
            "instruction": "cmp eax, 1"
          },
          {
            "addr": "14a0b97cd",
            "instruction": "jnz loc_14A0B9960",
            "refs": [
              {
                "addr": "0x14a0b9960",
                "name": "loc_14A0B9960"
              }
            ]
          },
          {
            "addr": "14a0b97d3",
            "instruction": "mov r12, r15",
            "label": "loc_14A0B97D3"
          },
          {
            "addr": "14a0b97d6",
            "instruction": "lea rcx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0b97da",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b97de",
            "instruction": "call sub_14A0DE9A0",
            "refs": [
              {
                "addr": "0x14a0de9a0",
                "name": "sub_14A0DE9A0"
              }
            ]
          },
          {
            "addr": "14a0b97e3",
            "instruction": "nop"
          },
          {
            "addr": "14a0b97e4",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b97e8",
            "instruction": "mov rdi, [rax+58h]"
          },
          {
            "addr": "14a0b97ec",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b97f3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b97f6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b97fa",
            "instruction": "mov edx, 70h ; 'p'"
          },
          {
            "addr": "14a0b97ff",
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
            "addr": "14a0b9805",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9806",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14a0b9809",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b980c",
            "instruction": "jz loc_14A0BAD73",
            "refs": [
              {
                "addr": "0x14a0bad73",
                "name": "loc_14A0BAD73"
              }
            ]
          },
          {
            "addr": "14a0b9812",
            "instruction": "mov r15, rbx",
            "label": "loc_14A0B9812"
          },
          {
            "addr": "14a0b9815",
            "instruction": "movzx eax, byte ptr [r14+10h]"
          },
          {
            "addr": "14a0b981a",
            "instruction": "mov [rbx+18h], al"
          },
          {
            "addr": "14a0b981d",
            "instruction": "movups xmm0, xmmword ptr [r14]"
          },
          {
            "addr": "14a0b9821",
            "instruction": "movups xmmword ptr [rbx+8], xmm0"
          },
          {
            "addr": "14a0b9825",
            "instruction": "lea rax, off_150286790",
            "refs": [
              {
                "addr": "0x150286790",
                "name": "off_150286790"
              }
            ]
          },
          {
            "addr": "14a0b982c",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b982f",
            "instruction": "add rbx, 20h ; ' '"
          },
          {
            "addr": "14a0b9833",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "14a0b9836",
            "instruction": "lea rdx, [rbp+2C0h+var_B0]"
          },
          {
            "addr": "14a0b983d",
            "instruction": "call sub_140C40DB0",
            "refs": [
              {
                "addr": "0x140c40db0",
                "name": "sub_140C40DB0"
              }
            ]
          },
          {
            "addr": "14a0b9842",
            "instruction": "movdqu xmm0, xmmword ptr [r13+0]"
          },
          {
            "addr": "14a0b9848",
            "instruction": "movdqu xmm1, xmmword ptr [r13+10h]"
          },
          {
            "addr": "14a0b984e",
            "instruction": "movdqu xmmword ptr [r15+48h], xmm0"
          },
          {
            "addr": "14a0b9854",
            "instruction": "movdqu xmmword ptr [r15+58h], xmm1"
          },
          {
            "addr": "14a0b985a",
            "instruction": "mov qword ptr [rbp+2C0h+var_78], 0"
          },
          {
            "addr": "14a0b9865",
            "instruction": "mov qword ptr [rbp+2C0h+var_78+8], 0Fh"
          },
          {
            "addr": "14a0b9870",
            "instruction": "mov byte ptr [rbp+2C0h+var_88], 0"
          },
          {
            "addr": "14a0b9877",
            "instruction": "mov rax, [rbp+2C0h+var_68]"
          },
          {
            "addr": "14a0b987e",
            "instruction": "mov [r15+68h], rax"
          },
          {
            "addr": "14a0b9882",
            "instruction": "mov rcx, [rdi+18h]"
          },
          {
            "addr": "14a0b9886",
            "instruction": "mov [rdi+18h], r15"
          },
          {
            "addr": "14a0b988a",
            "instruction": "jmp loc_14A0B9946",
            "refs": [
              {
                "addr": "0x14a0b9946",
                "name": "loc_14A0B9946"
              }
            ]
          },
          {
            "addr": "14a0b988f",
            "instruction": "mov r12, r15",
            "label": "loc_14A0B988F"
          },
          {
            "addr": "14a0b9892",
            "instruction": "lea rcx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0b9896",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b989a",
            "instruction": "call sub_140C470D0",
            "refs": [
              {
                "addr": "0x140c470d0",
                "name": "sub_140C470D0"
              }
            ]
          },
          {
            "addr": "14a0b989f",
            "instruction": "nop"
          },
          {
            "addr": "14a0b98a0",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b98a4",
            "instruction": "mov rdi, [rax+48h]"
          },
          {
            "addr": "14a0b98a8",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b98af",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b98b2",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b98b6",
            "instruction": "mov edx, 70h ; 'p'"
          },
          {
            "addr": "14a0b98bb",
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
            "addr": "14a0b98c1",
            "instruction": "nop"
          },
          {
            "addr": "14a0b98c2",
            "instruction": "mov rbx, rax",
            "label": "loc_14A0B98C2"
          },
          {
            "addr": "14a0b98c5",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b98c8",
            "instruction": "jz loc_14A0BAD83",
            "refs": [
              {
                "addr": "0x14a0bad83",
                "name": "loc_14A0BAD83"
              }
            ]
          },
          {
            "addr": "14a0b98ce",
            "instruction": "mov r15, rbx",
            "label": "loc_14A0B98CE"
          },
          {
            "addr": "14a0b98d1",
            "instruction": "movzx eax, byte ptr [r14+10h]"
          },
          {
            "addr": "14a0b98d6",
            "instruction": "mov [rbx+18h], al"
          },
          {
            "addr": "14a0b98d9",
            "instruction": "movups xmm0, xmmword ptr [r14]"
          },
          {
            "addr": "14a0b98dd",
            "instruction": "movups xmmword ptr [rbx+8], xmm0"
          },
          {
            "addr": "14a0b98e1",
            "instruction": "lea rax, off_150286790",
            "refs": [
              {
                "addr": "0x150286790",
                "name": "off_150286790"
              }
            ]
          },
          {
            "addr": "14a0b98e8",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b98eb",
            "instruction": "add rbx, 20h ; ' '"
          },
          {
            "addr": "14a0b98ef",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "14a0b98f2",
            "instruction": "lea rdx, [rbp+2C0h+var_B0]"
          },
          {
            "addr": "14a0b98f9",
            "instruction": "call sub_140C40DB0",
            "refs": [
              {
                "addr": "0x140c40db0",
                "name": "sub_140C40DB0"
              }
            ]
          },
          {
            "addr": "14a0b98fe",
            "instruction": "movdqu xmm0, xmmword ptr [r13+0]"
          },
          {
            "addr": "14a0b9904",
            "instruction": "movdqu xmm1, xmmword ptr [r13+10h]"
          },
          {
            "addr": "14a0b990a",
            "instruction": "movdqu xmmword ptr [r15+48h], xmm0"
          },
          {
            "addr": "14a0b9910",
            "instruction": "movdqu xmmword ptr [r15+58h], xmm1"
          },
          {
            "addr": "14a0b9916",
            "instruction": "mov qword ptr [rbp+2C0h+var_78], 0"
          },
          {
            "addr": "14a0b9921",
            "instruction": "mov qword ptr [rbp+2C0h+var_78+8], 0Fh"
          },
          {
            "addr": "14a0b992c",
            "instruction": "mov byte ptr [rbp+2C0h+var_88], 0"
          },
          {
            "addr": "14a0b9933",
            "instruction": "mov rax, [rbp+2C0h+var_68]"
          },
          {
            "addr": "14a0b993a",
            "instruction": "mov [r15+68h], rax"
          },
          {
            "addr": "14a0b993e",
            "instruction": "mov rcx, [rdi+8]"
          },
          {
            "addr": "14a0b9942",
            "instruction": "mov [rdi+8], r15"
          },
          {
            "addr": "14a0b9946",
            "instruction": "test rcx, rcx",
            "label": "loc_14A0B9946"
          },
          {
            "addr": "14a0b9949",
            "instruction": "mov r15, r12"
          },
          {
            "addr": "14a0b994c",
            "instruction": "jz short loc_14A0B9960",
            "refs": [
              {
                "addr": "0x14a0b9960",
                "name": "loc_14A0B9960"
              }
            ]
          },
          {
            "addr": "14a0b994e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9951",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "14a0b9955",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b995a",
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
            "addr": "14a0b9960",
            "instruction": "lea rax, off_150286790",
            "label": "loc_14A0B9960",
            "refs": [
              {
                "addr": "0x150286790",
                "name": "off_150286790"
              }
            ]
          },
          {
            "addr": "14a0b9967",
            "instruction": "mov [rbp+2C0h+var_D0], rax"
          },
          {
            "addr": "14a0b996e",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_78+8]"
          },
          {
            "addr": "14a0b9975",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "14a0b9979",
            "instruction": "jb short loc_14A0B99B3",
            "refs": [
              {
                "addr": "0x14a0b99b3",
                "name": "loc_14A0B99B3"
              }
            ]
          },
          {
            "addr": "14a0b997b",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_88]"
          },
          {
            "addr": "14a0b9982",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "14a0b9986",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "14a0b998d",
            "instruction": "jb short loc_14A0B99AE",
            "refs": [
              {
                "addr": "0x14a0b99ae",
                "name": "loc_14A0B99AE"
              }
            ]
          },
          {
            "addr": "14a0b998f",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "14a0b9993",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "14a0b9997",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "14a0b999a",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "14a0b999e",
            "instruction": "jnb loc_14A0BAE89",
            "refs": [
              {
                "addr": "0x14a0bae89",
                "name": "loc_14A0BAE89"
              }
            ]
          },
          {
            "addr": "14a0b99a4",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "14a0b99a8",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "14a0b99ab",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "14a0b99ae",
            "instruction": "call sub_1500BAE10",
            "label": "loc_14A0B99AE",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14a0b99b3",
            "instruction": "mov qword ptr [rbp+2C0h+var_78], 0",
            "label": "loc_14A0B99B3"
          },
          {
            "addr": "14a0b99be",
            "instruction": "mov qword ptr [rbp+2C0h+var_78+8], 0Fh"
          },
          {
            "addr": "14a0b99c9",
            "instruction": "mov byte ptr [rbp+2C0h+var_88], 0"
          },
          {
            "addr": "14a0b99d0",
            "instruction": "mov rax, [rbp+2C0h+var_B0]"
          },
          {
            "addr": "14a0b99d7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b99da",
            "instruction": "jz short loc_14A0B9A25",
            "refs": [
              {
                "addr": "0x14a0b9a25",
                "name": "loc_14A0B9A25"
              }
            ]
          },
          {
            "addr": "14a0b99dc",
            "instruction": "lock dec dword ptr [rax+2Ch]"
          },
          {
            "addr": "14a0b99e0",
            "instruction": "setz al"
          },
          {
            "addr": "14a0b99e3",
            "instruction": "mov rcx, [rbp+2C0h+var_B0]"
          },
          {
            "addr": "14a0b99ea",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b99ed",
            "instruction": "setnz dl"
          },
          {
            "addr": "14a0b99f0",
            "instruction": "and dl, al"
          },
          {
            "addr": "14a0b99f2",
            "instruction": "cmp dl, 1"
          },
          {
            "addr": "14a0b99f5",
            "instruction": "jnz short loc_14A0B9A25",
            "refs": [
              {
                "addr": "0x14a0b9a25",
                "name": "loc_14A0B9A25"
              }
            ]
          },
          {
            "addr": "14a0b99f7",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "14a0b9a00",
            "instruction": "mov rax, [rcx]",
            "label": "loc_14A0B9A00"
          },
          {
            "addr": "14a0b9a03",
            "instruction": "mov rdi, [rcx+10h]"
          },
          {
            "addr": "14a0b9a07",
            "instruction": "mov qword ptr [rcx+10h], 0"
          },
          {
            "addr": "14a0b9a0f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14a0b9a12",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b9a17",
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
            "addr": "14a0b9a1d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14a0b9a20",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14a0b9a23",
            "instruction": "jnz short loc_14A0B9A00",
            "refs": [
              {
                "addr": "0x14a0b9a00",
                "name": "loc_14A0B9A00"
              }
            ]
          },
          {
            "addr": "14a0b9a25",
            "instruction": "mov [rbp+2C0h+var_B0], 0",
            "label": "loc_14A0B9A25"
          },
          {
            "addr": "14a0b9a30",
            "instruction": "mov rcx, [rbp+2C0h+var_90]"
          },
          {
            "addr": "14a0b9a37",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b9a3a",
            "instruction": "jz short loc_14A0B9A65",
            "refs": [
              {
                "addr": "0x14a0b9a65",
                "name": "loc_14A0B9A65"
              }
            ]
          },
          {
            "addr": "14a0b9a3c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9a3f",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14a0b9a43",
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
            "addr": "14a0b9a49",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b9a4c",
            "instruction": "jz short loc_14A0B9A65",
            "refs": [
              {
                "addr": "0x14a0b9a65",
                "name": "loc_14A0B9A65"
              }
            ]
          },
          {
            "addr": "14a0b9a4e",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "14a0b9a51",
            "instruction": "mov r8, [rcx]"
          },
          {
            "addr": "14a0b9a54",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "14a0b9a57",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b9a5c",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "14a0b9a5f",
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
            "addr": "14a0b9a65",
            "instruction": "lea rax, sub_14A0DF3F0",
            "label": "loc_14A0B9A65",
            "refs": [
              {
                "addr": "0x14a0df3f0",
                "name": "sub_14A0DF3F0"
              }
            ]
          },
          {
            "addr": "14a0b9a6c",
            "instruction": "mov r9d, eax"
          },
          {
            "addr": "14a0b9a6f",
            "instruction": "shr r9d, 8"
          },
          {
            "addr": "14a0b9a73",
            "instruction": "mov r10d, eax"
          },
          {
            "addr": "14a0b9a76",
            "instruction": "shr r10d, 10h"
          },
          {
            "addr": "14a0b9a7a",
            "instruction": "mov r8, rax"
          },
          {
            "addr": "14a0b9a7d",
            "instruction": "shr r8, 20h"
          },
          {
            "addr": "14a0b9a81",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "14a0b9a84",
            "instruction": "shr rdx, 28h"
          },
          {
            "addr": "14a0b9a88",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "14a0b9a8b",
            "instruction": "shr rcx, 30h"
          },
          {
            "addr": "14a0b9a8f",
            "instruction": "movsx r11d, al"
          },
          {
            "addr": "14a0b9a93",
            "instruction": "xor r11d, 811C9DC5h"
          },
          {
            "addr": "14a0b9a9a",
            "instruction": "imul r11d, 1000193h"
          },
          {
            "addr": "14a0b9aa1",
            "instruction": "movsx r9d, r9b"
          },
          {
            "addr": "14a0b9aa5",
            "instruction": "xor r9d, r11d"
          },
          {
            "addr": "14a0b9aa8",
            "instruction": "imul r9d, 1000193h"
          },
          {
            "addr": "14a0b9aaf",
            "instruction": "movsx r10d, r10b"
          },
          {
            "addr": "14a0b9ab3",
            "instruction": "xor r10d, r9d"
          },
          {
            "addr": "14a0b9ab6",
            "instruction": "imul r9d, r10d, 1000193h"
          },
          {
            "addr": "14a0b9abd",
            "instruction": "mov r10d, eax"
          },
          {
            "addr": "14a0b9ac0",
            "instruction": "sar r10d, 18h"
          },
          {
            "addr": "14a0b9ac4",
            "instruction": "xor r10d, r9d"
          },
          {
            "addr": "14a0b9ac7",
            "instruction": "imul r9d, r10d, 1000193h"
          },
          {
            "addr": "14a0b9ace",
            "instruction": "movsx r8d, r8b"
          },
          {
            "addr": "14a0b9ad2",
            "instruction": "xor r8d, r9d"
          },
          {
            "addr": "14a0b9ad5",
            "instruction": "imul r8d, 1000193h"
          },
          {
            "addr": "14a0b9adc",
            "instruction": "movsx edx, dl"
          },
          {
            "addr": "14a0b9adf",
            "instruction": "xor edx, r8d"
          },
          {
            "addr": "14a0b9ae2",
            "instruction": "imul edx, 1000193h"
          },
          {
            "addr": "14a0b9ae8",
            "instruction": "movsx ecx, cl"
          },
          {
            "addr": "14a0b9aeb",
            "instruction": "xor ecx, edx"
          },
          {
            "addr": "14a0b9aed",
            "instruction": "imul ecx, 1000193h"
          },
          {
            "addr": "14a0b9af3",
            "instruction": "sar rax, 38h"
          },
          {
            "addr": "14a0b9af7",
            "instruction": "xor eax, ecx"
          },
          {
            "addr": "14a0b9af9",
            "instruction": "imul r9d, eax, 1000193h"
          },
          {
            "addr": "14a0b9b00",
            "instruction": "lea rax, aLegacySetItemS+10h; \"Slots\""
          },
          {
            "addr": "14a0b9b07",
            "instruction": "mov [rbp+2C0h+var_310], rax"
          },
          {
            "addr": "14a0b9b0b",
            "instruction": "mov [rbp+2C0h+var_308], 5"
          },
          {
            "addr": "14a0b9b13",
            "instruction": "lea rcx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0b9b17",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b9b1b",
            "instruction": "lea r8, [rbp+2C0h+var_310]"
          },
          {
            "addr": "14a0b9b1f",
            "instruction": "call sub_14A0DE190",
            "refs": [
              {
                "addr": "0x14a0de190",
                "name": "sub_14A0DE190"
              }
            ]
          },
          {
            "addr": "14a0b9b24",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b9b2b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9b2e",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b9b32",
            "instruction": "mov edx, 20h ; ' '",
            "label": "loc_14A0B9B32"
          },
          {
            "addr": "14a0b9b37",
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
            "addr": "14a0b9b3d",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9b3e",
            "instruction": "mov rbx, rax",
            "label": "loc_14A0B9B3E"
          },
          {
            "addr": "14a0b9b41",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b9b44",
            "instruction": "jz loc_14A0BACF3",
            "refs": [
              {
                "addr": "0x14a0bacf3",
                "name": "loc_14A0BACF3"
              }
            ]
          },
          {
            "addr": "14a0b9b4a",
            "instruction": "mov qword ptr [rbx+8], 0",
            "label": "loc_14A0B9B4A"
          },
          {
            "addr": "14a0b9b52",
            "instruction": "lea rax, off_150480A10",
            "refs": [
              {
                "addr": "0x150480a10",
                "name": "off_150480A10"
              }
            ]
          },
          {
            "addr": "14a0b9b59",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b9b5c",
            "instruction": "mov qword ptr [rbx+18h], 0"
          },
          {
            "addr": "14a0b9b64",
            "instruction": "lea rax, off_150481760",
            "refs": [
              {
                "addr": "0x150481760",
                "name": "off_150481760"
              }
            ]
          },
          {
            "addr": "14a0b9b6b",
            "instruction": "mov [rbx+10h], rax"
          },
          {
            "addr": "14a0b9b6f",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_238]"
          },
          {
            "addr": "14a0b9b76",
            "instruction": "mov qword ptr [rbp+2C0h+var_238], rbx"
          },
          {
            "addr": "14a0b9b7d",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b9b80",
            "instruction": "jz short loc_14A0B9B93",
            "refs": [
              {
                "addr": "0x14a0b9b93",
                "name": "loc_14A0B9B93"
              }
            ]
          },
          {
            "addr": "14a0b9b82",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9b85",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14a0b9b88",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b9b8d",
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
            "addr": "14a0b9b93",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250+8]",
            "label": "loc_14A0B9B93"
          },
          {
            "addr": "14a0b9b97",
            "instruction": "mov eax, dword ptr [rbp+2C0h+var_240]"
          },
          {
            "addr": "14a0b9b9d",
            "instruction": "mov dword ptr [rbp+2C0h+var_300], eax"
          },
          {
            "addr": "14a0b9ba0",
            "instruction": "mov qword ptr [rbp+2C0h+var_300+8], 0"
          },
          {
            "addr": "14a0b9ba8",
            "instruction": "mov dword ptr [rbp+2C0h+var_2F0], 0"
          },
          {
            "addr": "14a0b9baf",
            "instruction": "mov qword ptr [rbp+2C0h+var_2F0+8], 1"
          },
          {
            "addr": "14a0b9bb7",
            "instruction": "mov [rbp+2C0h+var_2E0], 0"
          },
          {
            "addr": "14a0b9bbf",
            "instruction": "lea rax, sub_1444852E0",
            "refs": [
              {
                "addr": "0x1444852e0",
                "name": "sub_1444852E0"
              }
            ]
          },
          {
            "addr": "14a0b9bc6",
            "instruction": "mov [rbp+2C0h+var_2D8], rax"
          },
          {
            "addr": "14a0b9bca",
            "instruction": "lea rax, sub_1409B4F80",
            "refs": [
              {
                "addr": "0x1409b4f80",
                "name": "sub_1409B4F80"
              }
            ]
          },
          {
            "addr": "14a0b9bd1",
            "instruction": "mov [rbp+2C0h+var_2D0], rax"
          },
          {
            "addr": "14a0b9bd5",
            "instruction": "lea rax, sub_1444831C0",
            "refs": [
              {
                "addr": "0x1444831c0",
                "name": "sub_1444831C0"
              }
            ]
          },
          {
            "addr": "14a0b9bdc",
            "instruction": "mov [rbp+2C0h+var_2C8], rax"
          },
          {
            "addr": "14a0b9be0",
            "instruction": "lea rax, sub_14A0DF540",
            "refs": [
              {
                "addr": "0x14a0df540",
                "name": "sub_14A0DF540"
              }
            ]
          },
          {
            "addr": "14a0b9be7",
            "instruction": "mov [rbp+2C0h+var_2C0], rax"
          },
          {
            "addr": "14a0b9beb",
            "instruction": "lea rax, sub_14A0DF760",
            "refs": [
              {
                "addr": "0x14a0df760",
                "name": "sub_14A0DF760"
              }
            ]
          },
          {
            "addr": "14a0b9bf2",
            "instruction": "mov [rbp+2C0h+var_2B8], rax"
          },
          {
            "addr": "14a0b9bf6",
            "instruction": "mov [rbp+2C0h+var_2B0], 0"
          },
          {
            "addr": "14a0b9bfd",
            "instruction": "pxor xmm0, xmm0"
          },
          {
            "addr": "14a0b9c01",
            "instruction": "movdqu [rbp+2C0h+var_2A8], xmm0"
          },
          {
            "addr": "14a0b9c06",
            "instruction": "lea rdx, [rbp+2C0h+var_300]",
            "label": "loc_14A0B9C06"
          },
          {
            "addr": "14a0b9c0a",
            "instruction": "call sub_1409B4D90",
            "refs": [
              {
                "addr": "0x1409b4d90",
                "name": "sub_1409B4D90"
              }
            ]
          },
          {
            "addr": "14a0b9c0f",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9c10",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b9c14",
            "instruction": "movzx eax, byte ptr [rcx+1Ch]"
          },
          {
            "addr": "14a0b9c18",
            "instruction": "cmp eax, 2"
          },
          {
            "addr": "14a0b9c1b",
            "instruction": "jz short loc_14A0B9C62",
            "refs": [
              {
                "addr": "0x14a0b9c62",
                "name": "loc_14A0B9C62"
              }
            ]
          },
          {
            "addr": "14a0b9c1d",
            "instruction": "cmp eax, 1"
          },
          {
            "addr": "14a0b9c20",
            "instruction": "jz short loc_14A0B9C33",
            "refs": [
              {
                "addr": "0x14a0b9c33",
                "name": "loc_14A0B9C33"
              }
            ]
          },
          {
            "addr": "14a0b9c22",
            "instruction": "test eax, eax"
          },
          {
            "addr": "14a0b9c24",
            "instruction": "jnz short loc_14A0B9C9E",
            "refs": [
              {
                "addr": "0x14a0b9c9e",
                "name": "loc_14A0B9C9E"
              }
            ]
          },
          {
            "addr": "14a0b9c26",
            "instruction": "mov rax, [rcx+10h]"
          },
          {
            "addr": "14a0b9c2a",
            "instruction": "or dword ptr [rax+18h], 40000h"
          },
          {
            "addr": "14a0b9c31",
            "instruction": "jmp short loc_14A0B9C9E",
            "refs": [
              {
                "addr": "0x14a0b9c9e",
                "name": "loc_14A0B9C9E"
              }
            ]
          },
          {
            "addr": "14a0b9c33",
            "instruction": "mov edx, [rcx+18h]",
            "label": "loc_14A0B9C33"
          },
          {
            "addr": "14a0b9c36",
            "instruction": "mov rax, [rcx+10h]"
          },
          {
            "addr": "14a0b9c3a",
            "instruction": "mov rax, [rax+78h]"
          },
          {
            "addr": "14a0b9c3e",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "14a0b9c42",
            "instruction": "cmp [rax], edx"
          },
          {
            "addr": "14a0b9c44",
            "instruction": "jz short loc_14A0B9C5C",
            "refs": [
              {
                "addr": "0x14a0b9c5c",
                "name": "loc_14A0B9C5C"
              }
            ]
          },
          {
            "addr": "14a0b9c46",
            "instruction": "add rax, 68h ; 'h'"
          },
          {
            "addr": "14a0b9c4a",
            "instruction": "nop word ptr [rax+rax+00h]"
          },
          {
            "addr": "14a0b9c50",
            "instruction": "cmp [rax], edx",
            "label": "loc_14A0B9C50"
          },
          {
            "addr": "14a0b9c52",
            "instruction": "lea rax, [rax+68h]"
          },
          {
            "addr": "14a0b9c56",
            "instruction": "jnz short loc_14A0B9C50",
            "refs": [
              {
                "addr": "0x14a0b9c50",
                "name": "loc_14A0B9C50"
              }
            ]
          },
          {
            "addr": "14a0b9c58",
            "instruction": "add rax, 0FFFFFFFFFFFFFF98h"
          },
          {
            "addr": "14a0b9c5c",
            "instruction": "or byte ptr [rax+12h], 4",
            "label": "loc_14A0B9C5C"
          },
          {
            "addr": "14a0b9c60",
            "instruction": "jmp short loc_14A0B9C9E",
            "refs": [
              {
                "addr": "0x14a0b9c9e",
                "name": "loc_14A0B9C9E"
              }
            ]
          },
          {
            "addr": "14a0b9c62",
            "instruction": "mov rax, [rcx+8]",
            "label": "loc_14A0B9C62"
          },
          {
            "addr": "14a0b9c66",
            "instruction": "mov r8, [rcx+10h]"
          },
          {
            "addr": "14a0b9c6a",
            "instruction": "mov edx, [rcx+18h]"
          },
          {
            "addr": "14a0b9c6d",
            "instruction": "mov rcx, [r8+78h]"
          },
          {
            "addr": "14a0b9c71",
            "instruction": "mov rcx, [rcx+60h]"
          },
          {
            "addr": "14a0b9c75",
            "instruction": "cmp [rcx], edx"
          },
          {
            "addr": "14a0b9c77",
            "instruction": "jz short loc_14A0B9C94",
            "refs": [
              {
                "addr": "0x14a0b9c94",
                "name": "loc_14A0B9C94"
              }
            ]
          },
          {
            "addr": "14a0b9c79",
            "instruction": "add rcx, 58h ; 'X'"
          },
          {
            "addr": "14a0b9c7d",
            "instruction": "nop dword ptr [rax]"
          },
          {
            "addr": "14a0b9c80",
            "instruction": "cmp [rcx], edx",
            "label": "loc_14A0B9C80"
          },
          {
            "addr": "14a0b9c82",
            "instruction": "lea rcx, [rcx+58h]"
          },
          {
            "addr": "14a0b9c86",
            "instruction": "jnz short loc_14A0B9C80",
            "refs": [
              {
                "addr": "0x14a0b9c80",
                "name": "loc_14A0B9C80"
              }
            ]
          },
          {
            "addr": "14a0b9c88",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFA8h"
          },
          {
            "addr": "14a0b9c8c",
            "instruction": "jmp short loc_14A0B9C94",
            "refs": [
              {
                "addr": "0x14a0b9c94",
                "name": "loc_14A0B9C94"
              }
            ]
          },
          {
            "addr": "14a0b9c90",
            "instruction": "mov rcx, [rcx+38h]",
            "label": "loc_14A0B9C90"
          },
          {
            "addr": "14a0b9c94",
            "instruction": "cmp [rcx+30h], rax",
            "label": "loc_14A0B9C94"
          },
          {
            "addr": "14a0b9c98",
            "instruction": "jnz short loc_14A0B9C90",
            "refs": [
              {
                "addr": "0x14a0b9c90",
                "name": "loc_14A0B9C90"
              }
            ]
          },
          {
            "addr": "14a0b9c9a",
            "instruction": "or byte ptr [rcx+12h], 4"
          },
          {
            "addr": "14a0b9c9e",
            "instruction": "lea rcx, [rbp+2C0h+var_250]",
            "label": "loc_14A0B9C9E"
          },
          {
            "addr": "14a0b9ca2",
            "instruction": "call sub_1409AFFF0",
            "refs": [
              {
                "addr": "0x1409afff0",
                "name": "sub_1409AFFF0"
              }
            ]
          },
          {
            "addr": "14a0b9ca7",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9ca8",
            "instruction": "lea rcx, [rbp+2C0h+var_238]"
          },
          {
            "addr": "14a0b9caf",
            "instruction": "call sub_1409B5B60",
            "refs": [
              {
                "addr": "0x1409b5b60",
                "name": "sub_1409B5B60"
              }
            ]
          },
          {
            "addr": "14a0b9cb4",
            "instruction": "mov eax, [rbp+2C0h+var_260]"
          },
          {
            "addr": "14a0b9cb7",
            "instruction": "cmp eax, 4"
          },
          {
            "addr": "14a0b9cba",
            "instruction": "jz loc_14A0B9E9F",
            "refs": [
              {
                "addr": "0x14a0b9e9f",
                "name": "loc_14A0B9E9F"
              }
            ]
          },
          {
            "addr": "14a0b9cc0",
            "instruction": "cmp eax, 1"
          },
          {
            "addr": "14a0b9cc3",
            "instruction": "jnz loc_14A0B9D57",
            "refs": [
              {
                "addr": "0x14a0b9d57",
                "name": "loc_14A0B9D57"
              }
            ]
          },
          {
            "addr": "14a0b9cc9",
            "instruction": "lea rcx, [rbp+2C0h+var_290]",
            "label": "loc_14A0B9CC9"
          },
          {
            "addr": "14a0b9ccd",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b9cd1",
            "instruction": "call sub_14A0DE9A0",
            "refs": [
              {
                "addr": "0x14a0de9a0",
                "name": "sub_14A0DE9A0"
              }
            ]
          },
          {
            "addr": "14a0b9cd6",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9cd7",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b9cdb",
            "instruction": "mov rdi, [rax+58h]"
          },
          {
            "addr": "14a0b9cdf",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b9ce6",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9ce9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b9ced",
            "instruction": "mov edx, 40h ; '@'"
          },
          {
            "addr": "14a0b9cf2",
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
            "addr": "14a0b9cf8",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9cf9",
            "instruction": "mov rbx, rax",
            "label": "loc_14A0B9CF9"
          },
          {
            "addr": "14a0b9cfc",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b9cff",
            "instruction": "jz loc_14A0BAD93",
            "refs": [
              {
                "addr": "0x14a0bad93",
                "name": "loc_14A0BAD93"
              }
            ]
          },
          {
            "addr": "14a0b9d05",
            "instruction": "mov qword ptr [rbx+8], 36h ; '6'",
            "label": "loc_14A0B9D05"
          },
          {
            "addr": "14a0b9d0d",
            "instruction": "mov qword ptr [rbx+10h], 0"
          },
          {
            "addr": "14a0b9d15",
            "instruction": "mov byte ptr [rbx+18h], 0FFh"
          },
          {
            "addr": "14a0b9d19",
            "instruction": "lea rax, off_150367010",
            "refs": [
              {
                "addr": "0x150367010",
                "name": "off_150367010"
              }
            ]
          },
          {
            "addr": "14a0b9d20",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b9d23",
            "instruction": "mov qword ptr [rbx+20h], 1"
          },
          {
            "addr": "14a0b9d2b",
            "instruction": "pxor xmm0, xmm0"
          },
          {
            "addr": "14a0b9d2f",
            "instruction": "movdqu xmmword ptr [rbx+28h], xmm0"
          },
          {
            "addr": "14a0b9d34",
            "instruction": "mov byte ptr [rbx+38h], 0"
          },
          {
            "addr": "14a0b9d38",
            "instruction": "mov rcx, [rdi+18h]"
          },
          {
            "addr": "14a0b9d3c",
            "instruction": "mov [rdi+18h], rbx"
          },
          {
            "addr": "14a0b9d40",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b9d43",
            "instruction": "jz short loc_14A0B9D57",
            "refs": [
              {
                "addr": "0x14a0b9d57",
                "name": "loc_14A0B9D57"
              }
            ]
          },
          {
            "addr": "14a0b9d45",
            "instruction": "mov rax, [rcx]",
            "label": "loc_14A0B9D45"
          },
          {
            "addr": "14a0b9d48",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "14a0b9d4c",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b9d51",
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
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0xf78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_310",
            "offset": "0xf88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0xf90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0xf98",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0xfa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0xfb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0xfc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0xfc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0xfd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0xfd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0xfe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0xfe8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0xff0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_290",
            "offset": "0x1008",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x1038",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_258",
            "offset": "0x1040",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_257",
            "offset": "0x1041",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_250",
            "offset": "0x1048",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x1058",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x1060",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x1070",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x1078",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x1080",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x1088",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_208",
            "offset": "0x1090",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x1158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0x1168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_120",
            "offset": "0x1178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x1180",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_108",
            "offset": "0x1190",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Src",
            "offset": "0x11a0",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_E8",
            "offset": "0x11b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x11c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x11c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x11d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x11e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x11e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x11f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x11f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x1200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x1208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x1210",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1220",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_5C",
            "offset": "0x123c",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_58",
            "offset": "0x1240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x12a0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x12b0",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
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
      "addr": "0x14A0B8E40",
      "asm": {
        "name": "sub_14A0B8E40",
        "start_ea": "0x14a0b8e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "14a0b9d57",
            "instruction": "lea rax, off_150286790",
            "label": "loc_14A0B9D57",
            "refs": [
              {
                "addr": "0x150286790",
                "name": "off_150286790"
              }
            ]
          },
          {
            "addr": "14a0b9d5e",
            "instruction": "mov qword ptr [rbp+2C0h+var_140], rax"
          },
          {
            "addr": "14a0b9d65",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_E8+8]"
          },
          {
            "addr": "14a0b9d6c",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "14a0b9d70",
            "instruction": "jb short loc_14A0B9DAA",
            "refs": [
              {
                "addr": "0x14a0b9daa",
                "name": "loc_14A0B9DAA"
              }
            ]
          },
          {
            "addr": "14a0b9d72",
            "instruction": "mov rcx, [rbp+2C0h+Src]"
          },
          {
            "addr": "14a0b9d79",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "14a0b9d7d",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "14a0b9d84",
            "instruction": "jb short loc_14A0B9DA5",
            "refs": [
              {
                "addr": "0x14a0b9da5",
                "name": "loc_14A0B9DA5"
              }
            ]
          },
          {
            "addr": "14a0b9d86",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "14a0b9d8a",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "14a0b9d8e",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "14a0b9d91",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "14a0b9d95",
            "instruction": "jnb loc_14A0BAE89",
            "refs": [
              {
                "addr": "0x14a0bae89",
                "name": "loc_14A0BAE89"
              }
            ]
          },
          {
            "addr": "14a0b9d9b",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "14a0b9d9f",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "14a0b9da2",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "14a0b9da5",
            "instruction": "call sub_1500BAE10",
            "label": "loc_14A0B9DA5",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14a0b9daa",
            "instruction": "mov qword ptr [rbp+2C0h+var_E8], 0",
            "label": "loc_14A0B9DAA"
          },
          {
            "addr": "14a0b9db5",
            "instruction": "mov qword ptr [rbp+2C0h+var_E8+8], 0Fh"
          },
          {
            "addr": "14a0b9dc0",
            "instruction": "mov byte ptr [rbp+2C0h+Src], 0"
          },
          {
            "addr": "14a0b9dc7",
            "instruction": "mov rax, [rbp+2C0h+var_120]"
          },
          {
            "addr": "14a0b9dce",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b9dd1",
            "instruction": "jz short loc_14A0B9E15",
            "refs": [
              {
                "addr": "0x14a0b9e15",
                "name": "loc_14A0B9E15"
              }
            ]
          },
          {
            "addr": "14a0b9dd3",
            "instruction": "lock dec dword ptr [rax+2Ch]"
          },
          {
            "addr": "14a0b9dd7",
            "instruction": "setz al"
          },
          {
            "addr": "14a0b9dda",
            "instruction": "mov rcx, [rbp+2C0h+var_120]"
          },
          {
            "addr": "14a0b9de1",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b9de4",
            "instruction": "setnz dl"
          },
          {
            "addr": "14a0b9de7",
            "instruction": "and dl, al"
          },
          {
            "addr": "14a0b9de9",
            "instruction": "cmp dl, 1"
          },
          {
            "addr": "14a0b9dec",
            "instruction": "jnz short loc_14A0B9E15",
            "refs": [
              {
                "addr": "0x14a0b9e15",
                "name": "loc_14A0B9E15"
              }
            ]
          },
          {
            "addr": "14a0b9dee",
            "instruction": "xchg ax, ax"
          },
          {
            "addr": "14a0b9df0",
            "instruction": "mov rax, [rcx]",
            "label": "loc_14A0B9DF0"
          },
          {
            "addr": "14a0b9df3",
            "instruction": "mov rdi, [rcx+10h]"
          },
          {
            "addr": "14a0b9df7",
            "instruction": "mov qword ptr [rcx+10h], 0"
          },
          {
            "addr": "14a0b9dff",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14a0b9e02",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b9e07",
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
            "addr": "14a0b9e0d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14a0b9e10",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14a0b9e13",
            "instruction": "jnz short loc_14A0B9DF0",
            "refs": [
              {
                "addr": "0x14a0b9df0",
                "name": "loc_14A0B9DF0"
              }
            ]
          },
          {
            "addr": "14a0b9e15",
            "instruction": "mov [rbp+2C0h+var_120], 0",
            "label": "loc_14A0B9E15"
          },
          {
            "addr": "14a0b9e20",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_108+8]"
          },
          {
            "addr": "14a0b9e27",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b9e2a",
            "instruction": "jz short loc_14A0B9E55",
            "refs": [
              {
                "addr": "0x14a0b9e55",
                "name": "loc_14A0B9E55"
              }
            ]
          },
          {
            "addr": "14a0b9e2c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9e2f",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14a0b9e33",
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
            "addr": "14a0b9e39",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b9e3c",
            "instruction": "jz short loc_14A0B9E55",
            "refs": [
              {
                "addr": "0x14a0b9e55",
                "name": "loc_14A0B9E55"
              }
            ]
          },
          {
            "addr": "14a0b9e3e",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "14a0b9e41",
            "instruction": "mov r8, [rcx]"
          },
          {
            "addr": "14a0b9e44",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "14a0b9e47",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0b9e4c",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "14a0b9e4f",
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
            "addr": "14a0b9e55",
            "instruction": "mov rcx, r15",
            "label": "loc_14A0B9E55"
          },
          {
            "addr": "14a0b9e58",
            "instruction": "call sub_14A0DBE00",
            "refs": [
              {
                "addr": "0x14a0dbe00",
                "name": "sub_14A0DBE00"
              }
            ]
          },
          {
            "addr": "14a0b9e5d",
            "instruction": "cmp dword ptr [rax+60h], 0D4C25870h"
          },
          {
            "addr": "14a0b9e64",
            "instruction": "jnz short loc_14A0B9E87",
            "refs": [
              {
                "addr": "0x14a0b9e87",
                "name": "loc_14A0B9E87"
              }
            ]
          },
          {
            "addr": "14a0b9e66",
            "instruction": "mov rax, [rax+68h]"
          },
          {
            "addr": "14a0b9e6a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b9e6d",
            "instruction": "jz short loc_14A0B9E87",
            "refs": [
              {
                "addr": "0x14a0b9e87",
                "name": "loc_14A0B9E87"
              }
            ]
          },
          {
            "addr": "14a0b9e6f",
            "instruction": "mov rcx, [rax+28h]"
          },
          {
            "addr": "14a0b9e73",
            "instruction": "cmp qword ptr [rax+30h], 10h"
          },
          {
            "addr": "14a0b9e78",
            "instruction": "jb loc_14A0B9F24",
            "refs": [
              {
                "addr": "0x14a0b9f24",
                "name": "loc_14A0B9F24"
              }
            ]
          },
          {
            "addr": "14a0b9e7e",
            "instruction": "mov rax, [rax+18h]"
          },
          {
            "addr": "14a0b9e82",
            "instruction": "jmp loc_14A0B9F28",
            "refs": [
              {
                "addr": "0x14a0b9f28",
                "name": "loc_14A0B9F28"
              }
            ]
          },
          {
            "addr": "14a0b9e87",
            "instruction": "lea rax, byte_150817CF8",
            "label": "loc_14A0B9E87",
            "refs": [
              {
                "addr": "0x150817cf8",
                "name": "byte_150817CF8"
              }
            ]
          },
          {
            "addr": "14a0b9e8e",
            "instruction": "mov qword ptr [rbp+2C0h+var_250], rax"
          },
          {
            "addr": "14a0b9e92",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], 1Ah"
          },
          {
            "addr": "14a0b9e9a",
            "instruction": "jmp loc_14A0B9F30",
            "refs": [
              {
                "addr": "0x14a0b9f30",
                "name": "loc_14A0B9F30"
              }
            ]
          },
          {
            "addr": "14a0b9e9f",
            "instruction": "lea rcx, [rbp+2C0h+var_290]",
            "label": "loc_14A0B9E9F"
          },
          {
            "addr": "14a0b9ea3",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b9ea7",
            "instruction": "call sub_140C470D0",
            "refs": [
              {
                "addr": "0x140c470d0",
                "name": "sub_140C470D0"
              }
            ]
          },
          {
            "addr": "14a0b9eac",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9ead",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0b9eb1",
            "instruction": "mov rdi, [rax+48h]"
          },
          {
            "addr": "14a0b9eb5",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0b9ebc",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0b9ebf",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0b9ec3",
            "instruction": "mov edx, 40h ; '@'"
          },
          {
            "addr": "14a0b9ec8",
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
            "addr": "14a0b9ece",
            "instruction": "nop"
          },
          {
            "addr": "14a0b9ecf",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14a0b9ed2",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0b9ed5",
            "instruction": "jz loc_14A0BADA3",
            "refs": [
              {
                "addr": "0x14a0bada3",
                "name": "loc_14A0BADA3"
              }
            ]
          },
          {
            "addr": "14a0b9edb",
            "instruction": "mov qword ptr [rbx+8], 36h ; '6'",
            "label": "loc_14A0B9EDB"
          },
          {
            "addr": "14a0b9ee3",
            "instruction": "mov qword ptr [rbx+10h], 0"
          },
          {
            "addr": "14a0b9eeb",
            "instruction": "mov byte ptr [rbx+18h], 0FFh"
          },
          {
            "addr": "14a0b9eef",
            "instruction": "lea rax, off_150367010",
            "refs": [
              {
                "addr": "0x150367010",
                "name": "off_150367010"
              }
            ]
          },
          {
            "addr": "14a0b9ef6",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0b9ef9",
            "instruction": "mov qword ptr [rbx+20h], 1"
          },
          {
            "addr": "14a0b9f01",
            "instruction": "pxor xmm0, xmm0"
          },
          {
            "addr": "14a0b9f05",
            "instruction": "movdqu xmmword ptr [rbx+28h], xmm0"
          },
          {
            "addr": "14a0b9f0a",
            "instruction": "mov byte ptr [rbx+38h], 0"
          },
          {
            "addr": "14a0b9f0e",
            "instruction": "mov rcx, [rdi+8]"
          },
          {
            "addr": "14a0b9f12",
            "instruction": "mov [rdi+8], rbx"
          },
          {
            "addr": "14a0b9f16",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0b9f19",
            "instruction": "jnz loc_14A0B9D45",
            "refs": [
              {
                "addr": "0x14a0b9d45",
                "name": "loc_14A0B9D45"
              }
            ]
          },
          {
            "addr": "14a0b9f1f",
            "instruction": "jmp loc_14A0B9D57",
            "refs": [
              {
                "addr": "0x14a0b9d57",
                "name": "loc_14A0B9D57"
              }
            ]
          },
          {
            "addr": "14a0b9f24",
            "instruction": "add rax, 18h",
            "label": "loc_14A0B9F24"
          },
          {
            "addr": "14a0b9f28",
            "instruction": "mov qword ptr [rbp+2C0h+var_250], rax",
            "label": "loc_14A0B9F28"
          },
          {
            "addr": "14a0b9f2c",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], rcx"
          },
          {
            "addr": "14a0b9f30",
            "instruction": "lea rcx, [rbp+2C0h+var_D0]",
            "label": "loc_14A0B9F30"
          },
          {
            "addr": "14a0b9f37",
            "instruction": "lea r8, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0b9f3b",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "14a0b9f3e",
            "instruction": "call sub_14A0DC170",
            "refs": [
              {
                "addr": "0x14a0dc170",
                "name": "sub_14A0DC170"
              }
            ]
          },
          {
            "addr": "14a0b9f43",
            "instruction": "mov byte ptr [rbp+2C0h+var_98+1], 1"
          },
          {
            "addr": "14a0b9f4a",
            "instruction": "cmp byte ptr [rbp+2C0h+var_98], 0"
          },
          {
            "addr": "14a0b9f51",
            "instruction": "jnz loc_14A0BAC1B",
            "refs": [
              {
                "addr": "0x14a0bac1b",
                "name": "loc_14A0BAC1B"
              }
            ]
          },
          {
            "addr": "14a0b9f57",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_C8]"
          },
          {
            "addr": "14a0b9f5e",
            "instruction": "mov rcx, [rax+60h]"
          },
          {
            "addr": "14a0b9f62",
            "instruction": "mov rdx, [rax+68h]"
          },
          {
            "addr": "14a0b9f66",
            "instruction": "cmp rcx, rdx"
          },
          {
            "addr": "14a0b9f69",
            "instruction": "jz short loc_14A0B9FC4",
            "refs": [
              {
                "addr": "0x14a0b9fc4",
                "name": "loc_14A0B9FC4"
              }
            ]
          },
          {
            "addr": "14a0b9f6b",
            "instruction": "add rcx, 20h ; ' '"
          },
          {
            "addr": "14a0b9f6f",
            "instruction": "jmp short loc_14A0B9FAA",
            "refs": [
              {
                "addr": "0x14a0b9faa",
                "name": "loc_14A0B9FAA"
              }
            ]
          },
          {
            "addr": "14a0b9f80",
            "instruction": "mov r9, qword ptr cs:aCerealPacket; \"[cereal:packet]\"",
            "label": "loc_14A0B9F80",
            "refs": [
              {
                "addr": "0x15095282a",
                "name": "aCerealPacket",
                "string": "[cereal:packet]"
              }
            ]
          },
          {
            "addr": "14a0b9f87",
            "instruction": "xor r9, [r8]"
          },
          {
            "addr": "14a0b9f8a",
            "instruction": "mov r10, qword ptr cs:aCerealPacket+7; \":packet]\""
          },
          {
            "addr": "14a0b9f91",
            "instruction": "xor r10, [r8+7]"
          },
          {
            "addr": "14a0b9f95",
            "instruction": "or r10, r9"
          },
          {
            "addr": "14a0b9f98",
            "instruction": "jz short loc_14A0B9FC0",
            "refs": [
              {
                "addr": "0x14a0b9fc0",
                "name": "loc_14A0B9FC0"
              }
            ]
          },
          {
            "addr": "14a0b9f9a",
            "instruction": "lea r8, [rcx+40h]",
            "label": "loc_14A0B9F9A"
          },
          {
            "addr": "14a0b9f9e",
            "instruction": "add rcx, 20h ; ' '"
          },
          {
            "addr": "14a0b9fa2",
            "instruction": "cmp rcx, rdx"
          },
          {
            "addr": "14a0b9fa5",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "14a0b9fa8",
            "instruction": "jz short loc_14A0BA004",
            "refs": [
              {
                "addr": "0x14a0ba004",
                "name": "loc_14A0BA004"
              }
            ]
          },
          {
            "addr": "14a0b9faa",
            "instruction": "cmp qword ptr [rcx+10h], 0Fh",
            "label": "loc_14A0B9FAA"
          },
          {
            "addr": "14a0b9faf",
            "instruction": "jnz short loc_14A0B9F9A",
            "refs": [
              {
                "addr": "0x14a0b9f9a",
                "name": "loc_14A0B9F9A"
              }
            ]
          },
          {
            "addr": "14a0b9fb1",
            "instruction": "cmp qword ptr [rcx+18h], 10h"
          },
          {
            "addr": "14a0b9fb6",
            "instruction": "mov r8, rcx"
          },
          {
            "addr": "14a0b9fb9",
            "instruction": "jb short loc_14A0B9F80",
            "refs": [
              {
                "addr": "0x14a0b9f80",
                "name": "loc_14A0B9F80"
              }
            ]
          },
          {
            "addr": "14a0b9fbb",
            "instruction": "mov r8, [rcx]"
          },
          {
            "addr": "14a0b9fbe",
            "instruction": "jmp short loc_14A0B9F80",
            "refs": [
              {
                "addr": "0x14a0b9f80",
                "name": "loc_14A0B9F80"
              }
            ]
          },
          {
            "addr": "14a0b9fc0",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFE0h",
            "label": "loc_14A0B9FC0"
          },
          {
            "addr": "14a0b9fc4",
            "instruction": "cmp rcx, rdx",
            "label": "loc_14A0B9FC4"
          },
          {
            "addr": "14a0b9fc7",
            "instruction": "jz short loc_14A0BA004",
            "refs": [
              {
                "addr": "0x14a0ba004",
                "name": "loc_14A0BA004"
              }
            ]
          },
          {
            "addr": "14a0b9fc9",
            "instruction": "mov esi, [rcx+0Ch]"
          },
          {
            "addr": "14a0b9fcc",
            "instruction": "mov eax, cs:dword_15395A318",
            "refs": [
              {
                "addr": "0x15395a318",
                "name": "dword_15395A318"
              }
            ]
          },
          {
            "addr": "14a0b9fd2",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "14a0b9fd8",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "14a0b9fe1",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "14a0b9fe5",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "14a0b9feb",
            "instruction": "jg loc_14A0BAEA9",
            "refs": [
              {
                "addr": "0x14a0baea9",
                "name": "loc_14A0BAEA9"
              }
            ]
          },
          {
            "addr": "14a0b9ff1",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_C8]",
            "label": "loc_14A0B9FF1"
          },
          {
            "addr": "14a0b9ff8",
            "instruction": "cmp esi, cs:dword_15395A304",
            "refs": [
              {
                "addr": "0x15395a304",
                "name": "dword_15395A304"
              }
            ]
          },
          {
            "addr": "14a0b9ffe",
            "instruction": "jnz loc_14A0BA2FB",
            "refs": [
              {
                "addr": "0x14a0ba2fb",
                "name": "loc_14A0BA2FB"
              }
            ]
          },
          {
            "addr": "14a0ba004",
            "instruction": "mov ecx, dword ptr [rbp+2C0h+var_D0]",
            "label": "loc_14A0BA004"
          },
          {
            "addr": "14a0ba00a",
            "instruction": "mov rdx, [rax+18h]"
          },
          {
            "addr": "14a0ba00e",
            "instruction": "mov r8, [rax+20h]"
          },
          {
            "addr": "14a0ba012",
            "instruction": "sub r8, rdx"
          },
          {
            "addr": "14a0ba015",
            "instruction": "shr r8, 3"
          },
          {
            "addr": "14a0ba019",
            "instruction": "dec r8d"
          },
          {
            "addr": "14a0ba01c",
            "instruction": "and r8d, ecx"
          },
          {
            "addr": "14a0ba01f",
            "instruction": "cmp dword ptr [rbp+2C0h+var_A0], 0"
          },
          {
            "addr": "14a0ba026",
            "instruction": "lea rdx, [rdx+r8*8]"
          },
          {
            "addr": "14a0ba02a",
            "instruction": "mov r8, [rax+38h]"
          },
          {
            "addr": "14a0ba02e",
            "instruction": "jz short loc_14A0BA08F",
            "refs": [
              {
                "addr": "0x14a0ba08f",
                "name": "loc_14A0BA08F"
              }
            ]
          },
          {
            "addr": "14a0ba030",
            "instruction": "lea rsi, [rax+18h]"
          },
          {
            "addr": "14a0ba034",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "14a0ba040",
            "instruction": "mov rdx, [rdx]",
            "label": "loc_14A0BA040"
          },
          {
            "addr": "14a0ba043",
            "instruction": "cmp rdx, 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "14a0ba047",
            "instruction": "jz short loc_14A0BA09E",
            "refs": [
              {
                "addr": "0x14a0ba09e",
                "name": "loc_14A0BA09E"
              }
            ]
          },
          {
            "addr": "14a0ba049",
            "instruction": "lea r9, [rdx+rdx*2]"
          },
          {
            "addr": "14a0ba04d",
            "instruction": "lea rdx, [r8+r9*8]"
          },
          {
            "addr": "14a0ba051",
            "instruction": "cmp [r8+r9*8+8], ecx"
          },
          {
            "addr": "14a0ba056",
            "instruction": "jnz short loc_14A0BA040",
            "refs": [
              {
                "addr": "0x14a0ba040",
                "name": "loc_14A0BA040"
              }
            ]
          },
          {
            "addr": "14a0ba058",
            "instruction": "lea r9, [r8+r9*8]"
          },
          {
            "addr": "14a0ba05c",
            "instruction": "cmp [rax+40h], r9"
          },
          {
            "addr": "14a0ba060",
            "instruction": "jz short loc_14A0BA0B0",
            "refs": [
              {
                "addr": "0x14a0ba0b0",
                "name": "loc_14A0BA0B0"
              }
            ]
          },
          {
            "addr": "14a0ba062",
            "instruction": "mov rdx, [r9+10h]"
          },
          {
            "addr": "14a0ba066",
            "instruction": "mov edi, dword ptr [rbp+2C0h+var_A0+4]"
          },
          {
            "addr": "14a0ba06c",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "14a0ba06f",
            "instruction": "jnz loc_14A0BA126",
            "refs": [
              {
                "addr": "0x14a0ba126",
                "name": "loc_14A0BA126"
              }
            ]
          },
          {
            "addr": "14a0ba075",
            "instruction": "jmp short loc_14A0BA0E2",
            "refs": [
              {
                "addr": "0x14a0ba0e2",
                "name": "loc_14A0BA0E2"
              }
            ]
          },
          {
            "addr": "14a0ba080",
            "instruction": "lea r9, [rdx+rdx*2]",
            "label": "loc_14A0BA080"
          },
          {
            "addr": "14a0ba084",
            "instruction": "lea rdx, [r8+r9*8]"
          },
          {
            "addr": "14a0ba088",
            "instruction": "cmp [r8+r9*8+8], ecx"
          },
          {
            "addr": "14a0ba08d",
            "instruction": "jz short loc_14A0BA0EF",
            "refs": [
              {
                "addr": "0x14a0ba0ef",
                "name": "loc_14A0BA0EF"
              }
            ]
          },
          {
            "addr": "14a0ba08f",
            "instruction": "mov rdx, [rdx]",
            "label": "loc_14A0BA08F"
          },
          {
            "addr": "14a0ba092",
            "instruction": "cmp rdx, 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "14a0ba096",
            "instruction": "jnz short loc_14A0BA080",
            "refs": [
              {
                "addr": "0x14a0ba080",
                "name": "loc_14A0BA080"
              }
            ]
          },
          {
            "addr": "14a0ba098",
            "instruction": "mov rdx, [rax+40h]"
          },
          {
            "addr": "14a0ba09c",
            "instruction": "jmp short loc_14A0BA104",
            "refs": [
              {
                "addr": "0x14a0ba104",
                "name": "loc_14A0BA104"
              }
            ]
          },
          {
            "addr": "14a0ba09e",
            "instruction": "mov r9, [rax+40h]",
            "label": "loc_14A0BA09E"
          },
          {
            "addr": "14a0ba0a2",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "14a0ba0b0",
            "instruction": "cmp r8, r9",
            "label": "loc_14A0BA0B0"
          },
          {
            "addr": "14a0ba0b3",
            "instruction": "jz short loc_14A0BA0C7",
            "refs": [
              {
                "addr": "0x14a0ba0c7",
                "name": "loc_14A0BA0C7"
              }
            ]
          },
          {
            "addr": "14a0ba0b5",
            "instruction": "mov rdx, [r8+10h]",
            "label": "loc_14A0BA0B5"
          },
          {
            "addr": "14a0ba0b9",
            "instruction": "cmp [rdx+8], ecx"
          },
          {
            "addr": "14a0ba0bc",
            "instruction": "jz short loc_14A0BA120",
            "refs": [
              {
                "addr": "0x14a0ba120",
                "name": "loc_14A0BA120"
              }
            ]
          },
          {
            "addr": "14a0ba0be",
            "instruction": "add r8, 18h"
          },
          {
            "addr": "14a0ba0c2",
            "instruction": "cmp r8, r9"
          },
          {
            "addr": "14a0ba0c5",
            "instruction": "jnz short loc_14A0BA0B5",
            "refs": [
              {
                "addr": "0x14a0ba0b5",
                "name": "loc_14A0BA0B5"
              }
            ]
          },
          {
            "addr": "14a0ba0c7",
            "instruction": "mov rsi, cs:qword_153958688",
            "label": "loc_14A0BA0C7",
            "refs": [
              {
                "addr": "0x153958688",
                "name": "qword_153958688"
              }
            ]
          },
          {
            "addr": "14a0ba0ce",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "14a0ba0d1",
            "instruction": "jnz short loc_14A0BA0DC",
            "refs": [
              {
                "addr": "0x14a0ba0dc",
                "name": "loc_14A0BA0DC"
              }
            ]
          },
          {
            "addr": "14a0ba0d3",
            "instruction": "call sub_14092AC20",
            "label": "loc_14A0BA0D3",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "14a0ba0d8",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba0d9",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "14a0ba0dc",
            "instruction": "mov edi, dword ptr [rbp+2C0h+var_A0+4]",
            "label": "loc_14A0BA0DC"
          },
          {
            "addr": "14a0ba0e2",
            "instruction": "mov rcx, rsi",
            "label": "loc_14A0BA0E2"
          },
          {
            "addr": "14a0ba0e5",
            "instruction": "call sub_14092B250",
            "refs": [
              {
                "addr": "0x14092b250",
                "name": "sub_14092B250"
              }
            ]
          },
          {
            "addr": "14a0ba0ea",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "14a0ba0ed",
            "instruction": "jmp short loc_14A0BA126",
            "refs": [
              {
                "addr": "0x14a0ba126",
                "name": "loc_14A0BA126"
              }
            ]
          },
          {
            "addr": "14a0ba0ef",
            "instruction": "lea rdx, [r8+r9*8]",
            "label": "loc_14A0BA0EF"
          },
          {
            "addr": "14a0ba0f3",
            "instruction": "cmp [rax+40h], rdx"
          },
          {
            "addr": "14a0ba0f7",
            "instruction": "jz short loc_14A0BA104",
            "refs": [
              {
                "addr": "0x14a0ba104",
                "name": "loc_14A0BA104"
              }
            ]
          },
          {
            "addr": "14a0ba0f9",
            "instruction": "mov rax, [rdx+10h]"
          },
          {
            "addr": "14a0ba0fd",
            "instruction": "jmp short loc_14A0BA116",
            "refs": [
              {
                "addr": "0x14a0ba116",
                "name": "loc_14A0BA116"
              }
            ]
          },
          {
            "addr": "14a0ba100",
            "instruction": "add r8, 18h",
            "label": "loc_14A0BA100"
          },
          {
            "addr": "14a0ba104",
            "instruction": "cmp r8, rdx",
            "label": "loc_14A0BA104"
          },
          {
            "addr": "14a0ba107",
            "instruction": "jz loc_14A0BADD2",
            "refs": [
              {
                "addr": "0x14a0badd2",
                "name": "loc_14A0BADD2"
              }
            ]
          },
          {
            "addr": "14a0ba10d",
            "instruction": "mov rax, [r8+10h]"
          },
          {
            "addr": "14a0ba111",
            "instruction": "cmp [rax+8], ecx"
          },
          {
            "addr": "14a0ba114",
            "instruction": "jnz short loc_14A0BA100",
            "refs": [
              {
                "addr": "0x14a0ba100",
                "name": "loc_14A0BA100"
              }
            ]
          },
          {
            "addr": "14a0ba116",
            "instruction": "mov rcx, [rax+68h]",
            "label": "loc_14A0BA116"
          },
          {
            "addr": "14a0ba11a",
            "instruction": "add rcx, 50h ; 'P'"
          },
          {
            "addr": "14a0ba11e",
            "instruction": "jmp short loc_14A0BA146",
            "refs": [
              {
                "addr": "0x14a0ba146",
                "name": "loc_14A0BA146"
              }
            ]
          },
          {
            "addr": "14a0ba120",
            "instruction": "mov edi, dword ptr [rbp+2C0h+var_A0+4]",
            "label": "loc_14A0BA120"
          },
          {
            "addr": "14a0ba126",
            "instruction": "mov rcx, rsi",
            "label": "loc_14A0BA126"
          },
          {
            "addr": "14a0ba129",
            "instruction": "mov r8d, edi"
          },
          {
            "addr": "14a0ba12c",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "14a0ba12f",
            "instruction": "call sub_1409C3C50",
            "refs": [
              {
                "addr": "0x1409c3c50",
                "name": "sub_1409C3C50"
              }
            ]
          },
          {
            "addr": "14a0ba134",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba135",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba138",
            "instruction": "jz loc_14A0BAEA3",
            "refs": [
              {
                "addr": "0x14a0baea3",
                "name": "loc_14A0BAEA3"
              }
            ]
          },
          {
            "addr": "14a0ba13e",
            "instruction": "mov rcx, [rax+58h]"
          },
          {
            "addr": "14a0ba142",
            "instruction": "add rcx, 60h ; '`'"
          },
          {
            "addr": "14a0ba146",
            "instruction": "mov qword ptr [rbp+2C0h+var_140], 0",
            "label": "loc_14A0BA146"
          },
          {
            "addr": "14a0ba151",
            "instruction": "lea rax, sub_1409C4680",
            "refs": [
              {
                "addr": "0x1409c4680",
                "name": "sub_1409C4680"
              }
            ]
          },
          {
            "addr": "14a0ba158",
            "instruction": "mov qword ptr [rbp+2C0h+var_130], rax"
          },
          {
            "addr": "14a0ba15f",
            "instruction": "mov dword ptr [rbp+2C0h+var_120], 95E97E5Eh"
          },
          {
            "addr": "14a0ba169",
            "instruction": "mov qword ptr [rbp+2C0h+var_130+8], 0"
          },
          {
            "addr": "14a0ba174",
            "instruction": "mov byte ptr [rbp+2C0h+var_120+4], 2"
          },
          {
            "addr": "14a0ba17b",
            "instruction": "mov dword ptr [rbp+2C0h+var_140], 16Eh"
          },
          {
            "addr": "14a0ba185",
            "instruction": "lea rdx, sub_141F398A0",
            "refs": [
              {
                "addr": "0x141f398a0",
                "name": "sub_141F398A0"
              }
            ]
          },
          {
            "addr": "14a0ba18c",
            "instruction": "mov qword ptr [rbp+2C0h+var_250], rdx"
          },
          {
            "addr": "14a0ba190",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], 0"
          },
          {
            "addr": "14a0ba198",
            "instruction": "mov qword ptr [rbp+2C0h+var_238], rax"
          },
          {
            "addr": "14a0ba19f",
            "instruction": "mov qword ptr [rbp+2C0h+var_238+8], 0"
          },
          {
            "addr": "14a0ba1aa",
            "instruction": "mov dword ptr [rbp+2C0h+var_228], 95E97E5Eh"
          },
          {
            "addr": "14a0ba1b4",
            "instruction": "mov byte ptr [rbp+2C0h+var_228+4], 2"
          },
          {
            "addr": "14a0ba1bb",
            "instruction": "mov dword ptr [rbp+2C0h+var_250+8], 16Eh"
          },
          {
            "addr": "14a0ba1c2",
            "instruction": "mov qword ptr [rbp+2C0h+var_2F0], 0Fh"
          },
          {
            "addr": "14a0ba1ca",
            "instruction": "mov qword ptr [rbp+2C0h+var_2F0+8], 0Fh"
          },
          {
            "addr": "14a0ba1d2",
            "instruction": "mov rax, qword ptr cs:aCerealPacket; \"[cereal:packet]\"",
            "refs": [
              {
                "addr": "0x15095282a",
                "name": "aCerealPacket",
                "string": "[cereal:packet]"
              }
            ]
          },
          {
            "addr": "14a0ba1d9",
            "instruction": "mov qword ptr [rbp+2C0h+var_300], rax"
          },
          {
            "addr": "14a0ba1dd",
            "instruction": "mov rax, qword ptr cs:aCerealPacket+7; \":packet]\""
          },
          {
            "addr": "14a0ba1e4",
            "instruction": "mov qword ptr [rbp+2C0h+var_300+7], rax"
          },
          {
            "addr": "14a0ba1e8",
            "instruction": "mov byte ptr [rbp+2C0h+var_300+0Fh], 0"
          },
          {
            "addr": "14a0ba1ec",
            "instruction": "lea rdx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0ba1f0",
            "instruction": "lea r8, [rbp+2C0h+var_300]"
          },
          {
            "addr": "14a0ba1f4",
            "instruction": "call sub_141F398D0",
            "refs": [
              {
                "addr": "0x141f398d0",
                "name": "sub_141F398D0"
              }
            ]
          },
          {
            "addr": "14a0ba1f9",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba1fa",
            "instruction": "lea rsi, [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0ba1fe",
            "instruction": "mov rbx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0ba202",
            "instruction": "lea rax, [rbx+28h]"
          },
          {
            "addr": "14a0ba206",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba20a",
            "instruction": "mov [rbx+28h], rcx"
          },
          {
            "addr": "14a0ba20e",
            "instruction": "lea rcx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba212",
            "instruction": "cmp rax, rcx"
          },
          {
            "addr": "14a0ba215",
            "instruction": "jz short loc_14A0BA285",
            "refs": [
              {
                "addr": "0x14a0ba285",
                "name": "loc_14A0BA285"
              }
            ]
          },
          {
            "addr": "14a0ba217",
            "instruction": "lea rdi, [rbx+30h]"
          },
          {
            "addr": "14a0ba21b",
            "instruction": "mov rax, [rbx+48h]"
          },
          {
            "addr": "14a0ba21f",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba222",
            "instruction": "jz short loc_14A0BA22E",
            "refs": [
              {
                "addr": "0x14a0ba22e",
                "name": "loc_14A0BA22E"
              }
            ]
          },
          {
            "addr": "14a0ba224",
            "instruction": "mov rcx, rdi",
            "label": "loc_14A0BA224"
          },
          {
            "addr": "14a0ba227",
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
            "addr": "14a0ba22d",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba22e",
            "instruction": "movzx eax, byte ptr [rbp+2C0h+var_228+4]",
            "label": "loc_14A0BA22E"
          },
          {
            "addr": "14a0ba235",
            "instruction": "test eax, eax"
          },
          {
            "addr": "14a0ba237",
            "instruction": "jz short loc_14A0BA26C",
            "refs": [
              {
                "addr": "0x14a0ba26c",
                "name": "loc_14A0BA26C"
              }
            ]
          },
          {
            "addr": "14a0ba239",
            "instruction": "cmp eax, 2"
          },
          {
            "addr": "14a0ba23c",
            "instruction": "jnz short loc_14A0BA25D",
            "refs": [
              {
                "addr": "0x14a0ba25d",
                "name": "loc_14A0BA25D"
              }
            ]
          },
          {
            "addr": "14a0ba23e",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_238]"
          },
          {
            "addr": "14a0ba245",
            "instruction": "mov cl, 5"
          },
          {
            "addr": "14a0ba247",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "14a0ba24a",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "14a0ba24d",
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
            "addr": "14a0ba253",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba254",
            "instruction": "movzx eax, byte ptr [rbp+2C0h+var_228+4]"
          },
          {
            "addr": "14a0ba25b",
            "instruction": "jmp short loc_14A0BA26C",
            "refs": [
              {
                "addr": "0x14a0ba26c",
                "name": "loc_14A0BA26C"
              }
            ]
          },
          {
            "addr": "14a0ba25d",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250+8]",
            "label": "loc_14A0BA25D"
          },
          {
            "addr": "14a0ba261",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], 0"
          },
          {
            "addr": "14a0ba269",
            "instruction": "mov [rdi], rcx"
          },
          {
            "addr": "14a0ba26c",
            "instruction": "movdqu xmm0, [rbp+2C0h+var_238]",
            "label": "loc_14A0BA26C"
          },
          {
            "addr": "14a0ba274",
            "instruction": "movdqu xmmword ptr [rbx+40h], xmm0"
          },
          {
            "addr": "14a0ba279",
            "instruction": "mov ecx, dword ptr [rbp+2C0h+var_228]"
          },
          {
            "addr": "14a0ba27f",
            "instruction": "mov [rbx+50h], ecx"
          },
          {
            "addr": "14a0ba282",
            "instruction": "mov [rbx+54h], al"
          },
          {
            "addr": "14a0ba285",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_2F0+8]",
            "label": "loc_14A0BA285"
          },
          {
            "addr": "14a0ba289",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "14a0ba28d",
            "instruction": "jb short loc_14A0BA2C4",
            "refs": [
              {
                "addr": "0x14a0ba2c4",
                "name": "loc_14A0BA2C4"
              }
            ]
          },
          {
            "addr": "14a0ba28f",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_300]"
          },
          {
            "addr": "14a0ba293",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "14a0ba297",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "14a0ba29e",
            "instruction": "jb short loc_14A0BA2BF",
            "refs": [
              {
                "addr": "0x14a0ba2bf",
                "name": "loc_14A0BA2BF"
              }
            ]
          },
          {
            "addr": "14a0ba2a0",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "14a0ba2a4",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "14a0ba2a8",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "14a0ba2ab",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "14a0ba2af",
            "instruction": "jnb loc_14A0BAE89",
            "refs": [
              {
                "addr": "0x14a0bae89",
                "name": "loc_14A0BAE89"
              }
            ]
          },
          {
            "addr": "14a0ba2b5",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "14a0ba2b9",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "14a0ba2bc",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "14a0ba2bf",
            "instruction": "call sub_1500BAE10",
            "label": "loc_14A0BA2BF",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14a0ba2c4",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_238+8]",
            "label": "loc_14A0BA2C4"
          },
          {
            "addr": "14a0ba2cb",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba2ce",
            "instruction": "jz short loc_14A0BA2DA",
            "refs": [
              {
                "addr": "0x14a0ba2da",
                "name": "loc_14A0BA2DA"
              }
            ]
          },
          {
            "addr": "14a0ba2d0",
            "instruction": "mov rcx, rsi",
            "label": "loc_14A0BA2D0"
          },
          {
            "addr": "14a0ba2d3",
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
            "addr": "14a0ba2d9",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba2da",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_130+8]",
            "label": "loc_14A0BA2DA"
          },
          {
            "addr": "14a0ba2e1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba2e4",
            "instruction": "jz short loc_14A0BA2F4",
            "refs": [
              {
                "addr": "0x14a0ba2f4",
                "name": "loc_14A0BA2F4"
              }
            ]
          },
          {
            "addr": "14a0ba2e6",
            "instruction": "lea rcx, [rbp+2C0h+var_140]",
            "label": "loc_14A0BA2E6"
          },
          {
            "addr": "14a0ba2ed",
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
            "addr": "14a0ba2f3",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba2f4",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_C8]",
            "label": "loc_14A0BA2F4"
          },
          {
            "addr": "14a0ba2fb",
            "instruction": "mov rcx, [rax+60h]",
            "label": "loc_14A0BA2FB"
          },
          {
            "addr": "14a0ba2ff",
            "instruction": "mov rdx, [rax+68h]"
          },
          {
            "addr": "14a0ba303",
            "instruction": "cmp rcx, rdx"
          },
          {
            "addr": "14a0ba306",
            "instruction": "jz short loc_14A0BA36F",
            "refs": [
              {
                "addr": "0x14a0ba36f",
                "name": "loc_14A0BA36F"
              }
            ]
          },
          {
            "addr": "14a0ba308",
            "instruction": "add rcx, 20h ; ' '"
          },
          {
            "addr": "14a0ba30c",
            "instruction": "jmp short loc_14A0BA355",
            "refs": [
              {
                "addr": "0x14a0ba355",
                "name": "loc_14A0BA355"
              }
            ]
          },
          {
            "addr": "14a0ba310",
            "instruction": "movdqu xmm0, xmmword ptr cs:aCerealPacketDe; \"[cereal:packet_details]\"",
            "label": "loc_14A0BA310",
            "refs": [
              {
                "addr": "0x15095f4b2",
                "name": "aCerealPacketDe",
                "string": "[cereal:packet_details]"
              }
            ]
          },
          {
            "addr": "14a0ba318",
            "instruction": "movdqu xmm1, xmmword ptr cs:aCerealPacketDe+7; \":packet_details]\""
          },
          {
            "addr": "14a0ba320",
            "instruction": "movdqu xmm2, xmmword ptr [r8]"
          },
          {
            "addr": "14a0ba325",
            "instruction": "pcmpeqb xmm2, xmm0"
          },
          {
            "addr": "14a0ba329",
            "instruction": "movdqu xmm0, xmmword ptr [r8+7]"
          },
          {
            "addr": "14a0ba32f",
            "instruction": "pcmpeqb xmm0, xmm1"
          },
          {
            "addr": "14a0ba333",
            "instruction": "pand xmm0, xmm2"
          },
          {
            "addr": "14a0ba337",
            "instruction": "pmovmskb r8d, xmm0"
          },
          {
            "addr": "14a0ba33c",
            "instruction": "cmp r8d, 0FFFFh"
          },
          {
            "addr": "14a0ba343",
            "instruction": "jz short loc_14A0BA36B",
            "refs": [
              {
                "addr": "0x14a0ba36b",
                "name": "loc_14A0BA36B"
              }
            ]
          },
          {
            "addr": "14a0ba345",
            "instruction": "lea r8, [rcx+40h]",
            "label": "loc_14A0BA345"
          },
          {
            "addr": "14a0ba349",
            "instruction": "add rcx, 20h ; ' '"
          },
          {
            "addr": "14a0ba34d",
            "instruction": "cmp rcx, rdx"
          },
          {
            "addr": "14a0ba350",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "14a0ba353",
            "instruction": "jz short loc_14A0BA3AF",
            "refs": [
              {
                "addr": "0x14a0ba3af",
                "name": "loc_14A0BA3AF"
              }
            ]
          },
          {
            "addr": "14a0ba355",
            "instruction": "cmp qword ptr [rcx+10h], 17h",
            "label": "loc_14A0BA355"
          },
          {
            "addr": "14a0ba35a",
            "instruction": "jnz short loc_14A0BA345",
            "refs": [
              {
                "addr": "0x14a0ba345",
                "name": "loc_14A0BA345"
              }
            ]
          },
          {
            "addr": "14a0ba35c",
            "instruction": "cmp qword ptr [rcx+18h], 10h"
          },
          {
            "addr": "14a0ba361",
            "instruction": "mov r8, rcx"
          },
          {
            "addr": "14a0ba364",
            "instruction": "jb short loc_14A0BA310",
            "refs": [
              {
                "addr": "0x14a0ba310",
                "name": "loc_14A0BA310"
              }
            ]
          },
          {
            "addr": "14a0ba366",
            "instruction": "mov r8, [rcx]"
          },
          {
            "addr": "14a0ba369",
            "instruction": "jmp short loc_14A0BA310",
            "refs": [
              {
                "addr": "0x14a0ba310",
                "name": "loc_14A0BA310"
              }
            ]
          },
          {
            "addr": "14a0ba36b",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFE0h",
            "label": "loc_14A0BA36B"
          },
          {
            "addr": "14a0ba36f",
            "instruction": "cmp rcx, rdx",
            "label": "loc_14A0BA36F"
          },
          {
            "addr": "14a0ba372",
            "instruction": "jz short loc_14A0BA3AF",
            "refs": [
              {
                "addr": "0x14a0ba3af",
                "name": "loc_14A0BA3AF"
              }
            ]
          },
          {
            "addr": "14a0ba374",
            "instruction": "mov esi, [rcx+0Ch]"
          },
          {
            "addr": "14a0ba377",
            "instruction": "mov eax, cs:dword_153A12CF0",
            "refs": [
              {
                "addr": "0x153a12cf0",
                "name": "dword_153A12CF0"
              }
            ]
          },
          {
            "addr": "14a0ba37d",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "14a0ba383",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "14a0ba38c",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "14a0ba390",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "14a0ba396",
            "instruction": "jg loc_14A0BAEDF",
            "refs": [
              {
                "addr": "0x14a0baedf",
                "name": "loc_14A0BAEDF"
              }
            ]
          },
          {
            "addr": "14a0ba39c",
            "instruction": "cmp esi, cs:dword_153A12CDC",
            "label": "loc_14A0BA39C",
            "refs": [
              {
                "addr": "0x153a12cdc",
                "name": "dword_153A12CDC"
              }
            ]
          },
          {
            "addr": "14a0ba3a2",
            "instruction": "jnz loc_14A0BA712",
            "refs": [
              {
                "addr": "0x14a0ba712",
                "name": "loc_14A0BA712"
              }
            ]
          },
          {
            "addr": "14a0ba3a8",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_C8]"
          },
          {
            "addr": "14a0ba3af",
            "instruction": "mov ecx, dword ptr [rbp+2C0h+var_D0]",
            "label": "loc_14A0BA3AF"
          },
          {
            "addr": "14a0ba3b5",
            "instruction": "mov rdx, [rax+18h]"
          },
          {
            "addr": "14a0ba3b9",
            "instruction": "mov r8, [rax+20h]"
          },
          {
            "addr": "14a0ba3bd",
            "instruction": "sub r8, rdx"
          },
          {
            "addr": "14a0ba3c0",
            "instruction": "shr r8, 3"
          },
          {
            "addr": "14a0ba3c4",
            "instruction": "dec r8d"
          },
          {
            "addr": "14a0ba3c7",
            "instruction": "and r8d, ecx"
          },
          {
            "addr": "14a0ba3ca",
            "instruction": "cmp dword ptr [rbp+2C0h+var_A0], 0"
          },
          {
            "addr": "14a0ba3d1",
            "instruction": "lea rdx, [rdx+r8*8]"
          },
          {
            "addr": "14a0ba3d5",
            "instruction": "mov r8, [rax+38h]"
          },
          {
            "addr": "14a0ba3d9",
            "instruction": "jz short loc_14A0BA42F",
            "refs": [
              {
                "addr": "0x14a0ba42f",
                "name": "loc_14A0BA42F"
              }
            ]
          },
          {
            "addr": "14a0ba3db",
            "instruction": "lea rsi, [rax+18h]"
          },
          {
            "addr": "14a0ba3df",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba3e0",
            "instruction": "mov rdx, [rdx]",
            "label": "loc_14A0BA3E0"
          },
          {
            "addr": "14a0ba3e3",
            "instruction": "cmp rdx, 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "14a0ba3e7",
            "instruction": "jz short loc_14A0BA441",
            "refs": [
              {
                "addr": "0x14a0ba441",
                "name": "loc_14A0BA441"
              }
            ]
          },
          {
            "addr": "14a0ba3e9",
            "instruction": "lea r9, [rdx+rdx*2]"
          },
          {
            "addr": "14a0ba3ed",
            "instruction": "lea rdx, [r8+r9*8]"
          },
          {
            "addr": "14a0ba3f1",
            "instruction": "cmp [r8+r9*8+8], ecx"
          },
          {
            "addr": "14a0ba3f6",
            "instruction": "jnz short loc_14A0BA3E0",
            "refs": [
              {
                "addr": "0x14a0ba3e0",
                "name": "loc_14A0BA3E0"
              }
            ]
          },
          {
            "addr": "14a0ba3f8",
            "instruction": "lea r9, [r8+r9*8]"
          },
          {
            "addr": "14a0ba3fc",
            "instruction": "cmp [rax+40h], r9"
          },
          {
            "addr": "14a0ba400",
            "instruction": "jz short loc_14A0BA450",
            "refs": [
              {
                "addr": "0x14a0ba450",
                "name": "loc_14A0BA450"
              }
            ]
          },
          {
            "addr": "14a0ba402",
            "instruction": "mov rdx, [r9+10h]"
          },
          {
            "addr": "14a0ba406",
            "instruction": "mov edi, dword ptr [rbp+2C0h+var_A0+4]"
          },
          {
            "addr": "14a0ba40c",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "14a0ba40f",
            "instruction": "jnz loc_14A0BA4FC",
            "refs": [
              {
                "addr": "0x14a0ba4fc",
                "name": "loc_14A0BA4FC"
              }
            ]
          },
          {
            "addr": "14a0ba415",
            "instruction": "jmp short loc_14A0BA486",
            "refs": [
              {
                "addr": "0x14a0ba486",
                "name": "loc_14A0BA486"
              }
            ]
          },
          {
            "addr": "14a0ba420",
            "instruction": "lea r9, [rdx+rdx*2]",
            "label": "loc_14A0BA420"
          },
          {
            "addr": "14a0ba424",
            "instruction": "lea rdx, [r8+r9*8]"
          },
          {
            "addr": "14a0ba428",
            "instruction": "cmp [r8+r9*8+8], ecx"
          },
          {
            "addr": "14a0ba42d",
            "instruction": "jz short loc_14A0BA493",
            "refs": [
              {
                "addr": "0x14a0ba493",
                "name": "loc_14A0BA493"
              }
            ]
          },
          {
            "addr": "14a0ba42f",
            "instruction": "mov rdx, [rdx]",
            "label": "loc_14A0BA42F"
          },
          {
            "addr": "14a0ba432",
            "instruction": "cmp rdx, 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "14a0ba436",
            "instruction": "jnz short loc_14A0BA420",
            "refs": [
              {
                "addr": "0x14a0ba420",
                "name": "loc_14A0BA420"
              }
            ]
          },
          {
            "addr": "14a0ba438",
            "instruction": "mov rdx, [rax+40h]"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0xf78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_310",
            "offset": "0xf88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0xf90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0xf98",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0xfa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0xfb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0xfc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0xfc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0xfd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0xfd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0xfe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0xfe8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0xff0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_290",
            "offset": "0x1008",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x1038",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_258",
            "offset": "0x1040",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_257",
            "offset": "0x1041",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_250",
            "offset": "0x1048",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x1058",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x1060",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x1070",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x1078",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x1080",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x1088",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_208",
            "offset": "0x1090",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x1158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0x1168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_120",
            "offset": "0x1178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x1180",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_108",
            "offset": "0x1190",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Src",
            "offset": "0x11a0",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_E8",
            "offset": "0x11b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x11c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x11c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x11d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x11e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x11e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x11f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x11f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x1200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x1208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x1210",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1220",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_5C",
            "offset": "0x123c",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_58",
            "offset": "0x1240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x12a0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x12b0",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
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
      "addr": "0x14A0B8E40",
      "asm": {
        "name": "sub_14A0B8E40",
        "start_ea": "0x14a0b8e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "14a0ba43c",
            "instruction": "jmp loc_14A0BA4D0",
            "refs": [
              {
                "addr": "0x14a0ba4d0",
                "name": "loc_14A0BA4D0"
              }
            ]
          },
          {
            "addr": "14a0ba441",
            "instruction": "mov r9, [rax+40h]",
            "label": "loc_14A0BA441"
          },
          {
            "addr": "14a0ba445",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "14a0ba450",
            "instruction": "cmp r8, r9",
            "label": "loc_14A0BA450"
          },
          {
            "addr": "14a0ba453",
            "instruction": "jz short loc_14A0BA46B",
            "refs": [
              {
                "addr": "0x14a0ba46b",
                "name": "loc_14A0BA46B"
              }
            ]
          },
          {
            "addr": "14a0ba455",
            "instruction": "mov rdx, [r8+10h]",
            "label": "loc_14A0BA455"
          },
          {
            "addr": "14a0ba459",
            "instruction": "cmp [rdx+8], ecx"
          },
          {
            "addr": "14a0ba45c",
            "instruction": "jz loc_14A0BA4F6",
            "refs": [
              {
                "addr": "0x14a0ba4f6",
                "name": "loc_14A0BA4F6"
              }
            ]
          },
          {
            "addr": "14a0ba462",
            "instruction": "add r8, 18h"
          },
          {
            "addr": "14a0ba466",
            "instruction": "cmp r8, r9"
          },
          {
            "addr": "14a0ba469",
            "instruction": "jnz short loc_14A0BA455",
            "refs": [
              {
                "addr": "0x14a0ba455",
                "name": "loc_14A0BA455"
              }
            ]
          },
          {
            "addr": "14a0ba46b",
            "instruction": "mov rsi, cs:qword_153958688",
            "label": "loc_14A0BA46B",
            "refs": [
              {
                "addr": "0x153958688",
                "name": "qword_153958688"
              }
            ]
          },
          {
            "addr": "14a0ba472",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "14a0ba475",
            "instruction": "jnz short loc_14A0BA480",
            "refs": [
              {
                "addr": "0x14a0ba480",
                "name": "loc_14A0BA480"
              }
            ]
          },
          {
            "addr": "14a0ba477",
            "instruction": "call sub_14092AC20",
            "label": "loc_14A0BA477",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "14a0ba47c",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba47d",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "14a0ba480",
            "instruction": "mov edi, dword ptr [rbp+2C0h+var_A0+4]",
            "label": "loc_14A0BA480"
          },
          {
            "addr": "14a0ba486",
            "instruction": "mov rcx, rsi",
            "label": "loc_14A0BA486"
          },
          {
            "addr": "14a0ba489",
            "instruction": "call sub_14092B250",
            "refs": [
              {
                "addr": "0x14092b250",
                "name": "sub_14092B250"
              }
            ]
          },
          {
            "addr": "14a0ba48e",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "14a0ba491",
            "instruction": "jmp short loc_14A0BA4FC",
            "refs": [
              {
                "addr": "0x14a0ba4fc",
                "name": "loc_14A0BA4FC"
              }
            ]
          },
          {
            "addr": "14a0ba493",
            "instruction": "lea rdx, [r8+r9*8]",
            "label": "loc_14A0BA493"
          },
          {
            "addr": "14a0ba497",
            "instruction": "cmp [rax+40h], rdx"
          },
          {
            "addr": "14a0ba49b",
            "instruction": "jz short loc_14A0BA4D0",
            "refs": [
              {
                "addr": "0x14a0ba4d0",
                "name": "loc_14A0BA4D0"
              }
            ]
          },
          {
            "addr": "14a0ba49d",
            "instruction": "mov rax, [rdx+10h]"
          },
          {
            "addr": "14a0ba4a1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba4a4",
            "instruction": "jz loc_14A0BA538",
            "refs": [
              {
                "addr": "0x14a0ba538",
                "name": "loc_14A0BA538"
              }
            ]
          },
          {
            "addr": "14a0ba4aa",
            "instruction": "cmp dword ptr [rax+60h], 0D4C25870h",
            "label": "loc_14A0BA4AA"
          },
          {
            "addr": "14a0ba4b1",
            "instruction": "jnz loc_14A0BA538",
            "refs": [
              {
                "addr": "0x14a0ba538",
                "name": "loc_14A0BA538"
              }
            ]
          },
          {
            "addr": "14a0ba4b7",
            "instruction": "mov rsi, [rax+68h]"
          },
          {
            "addr": "14a0ba4bb",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "14a0ba4be",
            "instruction": "jz short loc_14A0BA538",
            "refs": [
              {
                "addr": "0x14a0ba538",
                "name": "loc_14A0BA538"
              }
            ]
          },
          {
            "addr": "14a0ba4c0",
            "instruction": "add rsi, 50h ; 'P'"
          },
          {
            "addr": "14a0ba4c4",
            "instruction": "jmp short loc_14A0BA53A",
            "refs": [
              {
                "addr": "0x14a0ba53a",
                "name": "loc_14A0BA53A"
              }
            ]
          },
          {
            "addr": "14a0ba4d0",
            "instruction": "cmp r8, rdx",
            "label": "loc_14A0BA4D0"
          },
          {
            "addr": "14a0ba4d3",
            "instruction": "jz short loc_14A0BA4E4",
            "refs": [
              {
                "addr": "0x14a0ba4e4",
                "name": "loc_14A0BA4E4"
              }
            ]
          },
          {
            "addr": "14a0ba4d5",
            "instruction": "mov rax, [r8+10h]"
          },
          {
            "addr": "14a0ba4d9",
            "instruction": "cmp [rax+8], ecx"
          },
          {
            "addr": "14a0ba4dc",
            "instruction": "jz short loc_14A0BA4AA",
            "refs": [
              {
                "addr": "0x14a0ba4aa",
                "name": "loc_14A0BA4AA"
              }
            ]
          },
          {
            "addr": "14a0ba4de",
            "instruction": "add r8, 18h"
          },
          {
            "addr": "14a0ba4e2",
            "instruction": "jmp short loc_14A0BA4D0",
            "refs": [
              {
                "addr": "0x14a0ba4d0",
                "name": "loc_14A0BA4D0"
              }
            ]
          },
          {
            "addr": "14a0ba4e4",
            "instruction": "cmp cs:qword_153958688, 0",
            "label": "loc_14A0BA4E4",
            "refs": [
              {
                "addr": "0x153958688",
                "name": "qword_153958688"
              }
            ]
          },
          {
            "addr": "14a0ba4ec",
            "instruction": "jnz short loc_14A0BA538",
            "refs": [
              {
                "addr": "0x14a0ba538",
                "name": "loc_14A0BA538"
              }
            ]
          },
          {
            "addr": "14a0ba4ee",
            "instruction": "call sub_14092AC20",
            "label": "loc_14A0BA4EE",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "14a0ba4f3",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba4f4",
            "instruction": "jmp short loc_14A0BA538",
            "refs": [
              {
                "addr": "0x14a0ba538",
                "name": "loc_14A0BA538"
              }
            ]
          },
          {
            "addr": "14a0ba4f6",
            "instruction": "mov edi, dword ptr [rbp+2C0h+var_A0+4]",
            "label": "loc_14A0BA4F6"
          },
          {
            "addr": "14a0ba4fc",
            "instruction": "mov rcx, rsi",
            "label": "loc_14A0BA4FC"
          },
          {
            "addr": "14a0ba4ff",
            "instruction": "mov r8d, edi"
          },
          {
            "addr": "14a0ba502",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "14a0ba505",
            "instruction": "call sub_1409C3C50",
            "refs": [
              {
                "addr": "0x1409c3c50",
                "name": "sub_1409C3C50"
              }
            ]
          },
          {
            "addr": "14a0ba50a",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba50b",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba50e",
            "instruction": "jz short loc_14A0BA528",
            "refs": [
              {
                "addr": "0x14a0ba528",
                "name": "loc_14A0BA528"
              }
            ]
          },
          {
            "addr": "14a0ba510",
            "instruction": "cmp dword ptr [rax+50h], 0BA234EDAh"
          },
          {
            "addr": "14a0ba517",
            "instruction": "jnz short loc_14A0BA538",
            "refs": [
              {
                "addr": "0x14a0ba538",
                "name": "loc_14A0BA538"
              }
            ]
          },
          {
            "addr": "14a0ba519",
            "instruction": "mov rsi, [rax+58h]"
          },
          {
            "addr": "14a0ba51d",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "14a0ba520",
            "instruction": "jz short loc_14A0BA538",
            "refs": [
              {
                "addr": "0x14a0ba538",
                "name": "loc_14A0BA538"
              }
            ]
          },
          {
            "addr": "14a0ba522",
            "instruction": "add rsi, 60h ; '`'"
          },
          {
            "addr": "14a0ba526",
            "instruction": "jmp short loc_14A0BA53A",
            "refs": [
              {
                "addr": "0x14a0ba53a",
                "name": "loc_14A0BA53A"
              }
            ]
          },
          {
            "addr": "14a0ba528",
            "instruction": "cmp cs:qword_153958688, 0",
            "label": "loc_14A0BA528",
            "refs": [
              {
                "addr": "0x153958688",
                "name": "qword_153958688"
              }
            ]
          },
          {
            "addr": "14a0ba530",
            "instruction": "jnz short loc_14A0BA538",
            "refs": [
              {
                "addr": "0x14a0ba538",
                "name": "loc_14A0BA538"
              }
            ]
          },
          {
            "addr": "14a0ba532",
            "instruction": "call sub_14092AC20",
            "label": "loc_14A0BA532",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "14a0ba537",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba538",
            "instruction": "xor esi, esi",
            "label": "loc_14A0BA538"
          },
          {
            "addr": "14a0ba53a",
            "instruction": "lea rax, sub_141F3A8E0",
            "label": "loc_14A0BA53A",
            "refs": [
              {
                "addr": "0x141f3a8e0",
                "name": "sub_141F3A8E0"
              }
            ]
          },
          {
            "addr": "14a0ba541",
            "instruction": "mov qword ptr [rbp+2C0h+var_130], rax"
          },
          {
            "addr": "14a0ba548",
            "instruction": "mov dword ptr [rbp+2C0h+var_120], 554BA3C6h"
          },
          {
            "addr": "14a0ba552",
            "instruction": "mov qword ptr [rbp+2C0h+var_130+8], 0"
          },
          {
            "addr": "14a0ba55d",
            "instruction": "mov byte ptr [rbp+2C0h+var_120+4], 2"
          },
          {
            "addr": "14a0ba564",
            "instruction": "lea rcx, aIncludesAllIni; \"Includes all initial slots and their se\"...",
            "refs": [
              {
                "addr": "0x150b64560",
                "name": "aIncludesAllIni",
                "string": "Includes all initial slots and their server net IDs. The number of slots determines the container size."
              }
            ]
          },
          {
            "addr": "14a0ba56b",
            "instruction": "mov qword ptr [rbp+2C0h+var_140], rcx"
          },
          {
            "addr": "14a0ba572",
            "instruction": "lea rdx, sub_141F3A3F0",
            "refs": [
              {
                "addr": "0x141f3a3f0",
                "name": "sub_141F3A3F0"
              }
            ]
          },
          {
            "addr": "14a0ba579",
            "instruction": "mov qword ptr [rbp+2C0h+var_250], rdx"
          },
          {
            "addr": "14a0ba57d",
            "instruction": "mov qword ptr [rbp+2C0h+var_238], rax"
          },
          {
            "addr": "14a0ba584",
            "instruction": "mov qword ptr [rbp+2C0h+var_238+8], 0"
          },
          {
            "addr": "14a0ba58f",
            "instruction": "mov dword ptr [rbp+2C0h+var_228], 554BA3C6h"
          },
          {
            "addr": "14a0ba599",
            "instruction": "mov byte ptr [rbp+2C0h+var_228+4], 2"
          },
          {
            "addr": "14a0ba5a0",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], rcx"
          },
          {
            "addr": "14a0ba5a4",
            "instruction": "pxor xmm0, xmm0"
          },
          {
            "addr": "14a0ba5a8",
            "instruction": "movdqa [rbp+2C0h+var_2F0], xmm0"
          },
          {
            "addr": "14a0ba5ad",
            "instruction": "movdqa [rbp+2C0h+var_300], xmm0"
          },
          {
            "addr": "14a0ba5b2",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0ba5b9",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0ba5bc",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0ba5c0",
            "instruction": "mov edx, 20h ; ' '",
            "label": "loc_14A0BA5C0"
          },
          {
            "addr": "14a0ba5c5",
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
            "addr": "14a0ba5cb",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba5cc",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14a0ba5cf",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba5d2",
            "instruction": "jz loc_14A0BAD43",
            "refs": [
              {
                "addr": "0x14a0bad43",
                "name": "loc_14A0BAD43"
              }
            ]
          },
          {
            "addr": "14a0ba5d8",
            "instruction": "mov qword ptr [rbp+2C0h+var_300], rdi",
            "label": "loc_14A0BA5D8"
          },
          {
            "addr": "14a0ba5dc",
            "instruction": "mov qword ptr [rbp+2C0h+var_2F0], 17h"
          },
          {
            "addr": "14a0ba5e4",
            "instruction": "mov qword ptr [rbp+2C0h+var_2F0+8], 1Fh"
          },
          {
            "addr": "14a0ba5ec",
            "instruction": "mov rax, qword ptr cs:aCerealPacketDe+0Fh; \"details]\""
          },
          {
            "addr": "14a0ba5f3",
            "instruction": "mov [rdi+0Fh], rax"
          },
          {
            "addr": "14a0ba5f7",
            "instruction": "movdqu xmm0, xmmword ptr cs:aCerealPacketDe; \"[cereal:packet_details]\"",
            "refs": [
              {
                "addr": "0x15095f4b2",
                "name": "aCerealPacketDe",
                "string": "[cereal:packet_details]"
              }
            ]
          },
          {
            "addr": "14a0ba5ff",
            "instruction": "movdqu xmmword ptr [rdi], xmm0"
          },
          {
            "addr": "14a0ba603",
            "instruction": "mov byte ptr [rdi+17h], 0"
          },
          {
            "addr": "14a0ba607",
            "instruction": "lea rdx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0ba60b",
            "instruction": "lea r8, [rbp+2C0h+var_300]"
          },
          {
            "addr": "14a0ba60f",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14a0ba612",
            "instruction": "call sub_141F398D0",
            "refs": [
              {
                "addr": "0x141f398d0",
                "name": "sub_141F398D0"
              }
            ]
          },
          {
            "addr": "14a0ba617",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba618",
            "instruction": "lea rsi, [rbp+2C0h+var_250+8]"
          },
          {
            "addr": "14a0ba61c",
            "instruction": "mov rbx, [rbp+2C0h+var_290]"
          },
          {
            "addr": "14a0ba620",
            "instruction": "lea rax, [rbx+28h]"
          },
          {
            "addr": "14a0ba624",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba628",
            "instruction": "mov [rbx+28h], rcx"
          },
          {
            "addr": "14a0ba62c",
            "instruction": "lea rcx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba630",
            "instruction": "cmp rax, rcx"
          },
          {
            "addr": "14a0ba633",
            "instruction": "jz short loc_14A0BA6A3",
            "refs": [
              {
                "addr": "0x14a0ba6a3",
                "name": "loc_14A0BA6A3"
              }
            ]
          },
          {
            "addr": "14a0ba635",
            "instruction": "lea rdi, [rbx+30h]"
          },
          {
            "addr": "14a0ba639",
            "instruction": "mov rax, [rbx+48h]"
          },
          {
            "addr": "14a0ba63d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba640",
            "instruction": "jz short loc_14A0BA64C",
            "refs": [
              {
                "addr": "0x14a0ba64c",
                "name": "loc_14A0BA64C"
              }
            ]
          },
          {
            "addr": "14a0ba642",
            "instruction": "mov rcx, rdi",
            "label": "loc_14A0BA642"
          },
          {
            "addr": "14a0ba645",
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
            "addr": "14a0ba64b",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba64c",
            "instruction": "movzx eax, byte ptr [rbp+2C0h+var_228+4]",
            "label": "loc_14A0BA64C"
          },
          {
            "addr": "14a0ba653",
            "instruction": "test eax, eax"
          },
          {
            "addr": "14a0ba655",
            "instruction": "jz short loc_14A0BA68A",
            "refs": [
              {
                "addr": "0x14a0ba68a",
                "name": "loc_14A0BA68A"
              }
            ]
          },
          {
            "addr": "14a0ba657",
            "instruction": "cmp eax, 2"
          },
          {
            "addr": "14a0ba65a",
            "instruction": "jnz short loc_14A0BA67B",
            "refs": [
              {
                "addr": "0x14a0ba67b",
                "name": "loc_14A0BA67B"
              }
            ]
          },
          {
            "addr": "14a0ba65c",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_238]"
          },
          {
            "addr": "14a0ba663",
            "instruction": "mov cl, 5"
          },
          {
            "addr": "14a0ba665",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "14a0ba668",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "14a0ba66b",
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
            "addr": "14a0ba671",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba672",
            "instruction": "movzx eax, byte ptr [rbp+2C0h+var_228+4]"
          },
          {
            "addr": "14a0ba679",
            "instruction": "jmp short loc_14A0BA68A",
            "refs": [
              {
                "addr": "0x14a0ba68a",
                "name": "loc_14A0BA68A"
              }
            ]
          },
          {
            "addr": "14a0ba67b",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_250+8]",
            "label": "loc_14A0BA67B"
          },
          {
            "addr": "14a0ba67f",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], 0"
          },
          {
            "addr": "14a0ba687",
            "instruction": "mov [rdi], rcx"
          },
          {
            "addr": "14a0ba68a",
            "instruction": "movdqu xmm0, [rbp+2C0h+var_238]",
            "label": "loc_14A0BA68A"
          },
          {
            "addr": "14a0ba692",
            "instruction": "movdqu xmmword ptr [rbx+40h], xmm0"
          },
          {
            "addr": "14a0ba697",
            "instruction": "mov ecx, dword ptr [rbp+2C0h+var_228]"
          },
          {
            "addr": "14a0ba69d",
            "instruction": "mov [rbx+50h], ecx"
          },
          {
            "addr": "14a0ba6a0",
            "instruction": "mov [rbx+54h], al"
          },
          {
            "addr": "14a0ba6a3",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_2F0+8]",
            "label": "loc_14A0BA6A3"
          },
          {
            "addr": "14a0ba6a7",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "14a0ba6ab",
            "instruction": "jb short loc_14A0BA6E2",
            "refs": [
              {
                "addr": "0x14a0ba6e2",
                "name": "loc_14A0BA6E2"
              }
            ]
          },
          {
            "addr": "14a0ba6ad",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_300]"
          },
          {
            "addr": "14a0ba6b1",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "14a0ba6b5",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "14a0ba6bc",
            "instruction": "jb short loc_14A0BA6DD",
            "refs": [
              {
                "addr": "0x14a0ba6dd",
                "name": "loc_14A0BA6DD"
              }
            ]
          },
          {
            "addr": "14a0ba6be",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "14a0ba6c2",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "14a0ba6c6",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "14a0ba6c9",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "14a0ba6cd",
            "instruction": "jnb loc_14A0BAE89",
            "refs": [
              {
                "addr": "0x14a0bae89",
                "name": "loc_14A0BAE89"
              }
            ]
          },
          {
            "addr": "14a0ba6d3",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "14a0ba6d7",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "14a0ba6da",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "14a0ba6dd",
            "instruction": "call sub_1500BAE10",
            "label": "loc_14A0BA6DD",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14a0ba6e2",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_238+8]",
            "label": "loc_14A0BA6E2"
          },
          {
            "addr": "14a0ba6e9",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba6ec",
            "instruction": "jz short loc_14A0BA6F8",
            "refs": [
              {
                "addr": "0x14a0ba6f8",
                "name": "loc_14A0BA6F8"
              }
            ]
          },
          {
            "addr": "14a0ba6ee",
            "instruction": "mov rcx, rsi",
            "label": "loc_14A0BA6EE"
          },
          {
            "addr": "14a0ba6f1",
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
            "addr": "14a0ba6f7",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba6f8",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_130+8]",
            "label": "loc_14A0BA6F8"
          },
          {
            "addr": "14a0ba6ff",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba702",
            "instruction": "jz short loc_14A0BA712",
            "refs": [
              {
                "addr": "0x14a0ba712",
                "name": "loc_14A0BA712"
              }
            ]
          },
          {
            "addr": "14a0ba704",
            "instruction": "lea rcx, [rbp+2C0h+var_140]",
            "label": "loc_14A0BA704"
          },
          {
            "addr": "14a0ba70b",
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
            "addr": "14a0ba711",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba712",
            "instruction": "lea rcx, [rbp+2C0h+var_D0]",
            "label": "loc_14A0BA712"
          },
          {
            "addr": "14a0ba719",
            "instruction": "call sub_14A0DCCB0",
            "refs": [
              {
                "addr": "0x14a0dccb0",
                "name": "sub_14A0DCCB0"
              }
            ]
          },
          {
            "addr": "14a0ba71e",
            "instruction": "mov ecx, cs:dword_1539C5630",
            "refs": [
              {
                "addr": "0x1539c5630",
                "name": "dword_1539C5630"
              }
            ]
          },
          {
            "addr": "14a0ba724",
            "instruction": "mov edx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "14a0ba72a",
            "instruction": "mov r8, gs:58h"
          },
          {
            "addr": "14a0ba733",
            "instruction": "mov rdx, [r8+rdx*8]"
          },
          {
            "addr": "14a0ba737",
            "instruction": "cmp ecx, [rdx+4]"
          },
          {
            "addr": "14a0ba73d",
            "instruction": "jg loc_14A0BADDE",
            "refs": [
              {
                "addr": "0x14a0badde",
                "name": "loc_14A0BADDE"
              }
            ]
          },
          {
            "addr": "14a0ba743",
            "instruction": "mov r8d, cs:dword_1539C561C",
            "label": "loc_14A0BA743",
            "refs": [
              {
                "addr": "0x1539c561c",
                "name": "dword_1539C561C"
              }
            ]
          },
          {
            "addr": "14a0ba74a",
            "instruction": "mov dword ptr [rbp+2C0h+var_250], r8d"
          },
          {
            "addr": "14a0ba74e",
            "instruction": "lea rcx, sub_141F3AB10",
            "refs": [
              {
                "addr": "0x141f3ab10",
                "name": "sub_141F3AB10"
              }
            ]
          },
          {
            "addr": "14a0ba755",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], rcx"
          },
          {
            "addr": "14a0ba759",
            "instruction": "lea rcx, sub_1400CA800",
            "refs": [
              {
                "addr": "0x1400ca800",
                "name": "sub_1400CA800"
              }
            ]
          },
          {
            "addr": "14a0ba760",
            "instruction": "mov [rbp+2C0h+var_240], rcx"
          },
          {
            "addr": "14a0ba767",
            "instruction": "mov byte ptr [rax+1Ch], 0"
          },
          {
            "addr": "14a0ba76b",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14a0ba76f",
            "instruction": "mov rcx, [rax+78h]"
          },
          {
            "addr": "14a0ba773",
            "instruction": "mov rax, [rcx+18h]"
          },
          {
            "addr": "14a0ba777",
            "instruction": "mov rdx, [rcx+20h]"
          },
          {
            "addr": "14a0ba77b",
            "instruction": "cmp rax, rdx"
          },
          {
            "addr": "14a0ba77e",
            "instruction": "jz short loc_14A0BA78E",
            "refs": [
              {
                "addr": "0x14a0ba78e",
                "name": "loc_14A0BA78E"
              }
            ]
          },
          {
            "addr": "14a0ba780",
            "instruction": "cmp [rax], r8d",
            "label": "loc_14A0BA780"
          },
          {
            "addr": "14a0ba783",
            "instruction": "jz short loc_14A0BA7AF",
            "refs": [
              {
                "addr": "0x14a0ba7af",
                "name": "loc_14A0BA7AF"
              }
            ]
          },
          {
            "addr": "14a0ba785",
            "instruction": "add rax, 18h"
          },
          {
            "addr": "14a0ba789",
            "instruction": "cmp rax, rdx"
          },
          {
            "addr": "14a0ba78c",
            "instruction": "jnz short loc_14A0BA780",
            "refs": [
              {
                "addr": "0x14a0ba780",
                "name": "loc_14A0BA780"
              }
            ]
          },
          {
            "addr": "14a0ba78e",
            "instruction": "cmp rdx, [rcx+28h]",
            "label": "loc_14A0BA78E"
          },
          {
            "addr": "14a0ba792",
            "instruction": "jz short loc_14A0BA7C5",
            "refs": [
              {
                "addr": "0x14a0ba7c5",
                "name": "loc_14A0BA7C5"
              }
            ]
          },
          {
            "addr": "14a0ba794",
            "instruction": "mov rax, [rbp+2C0h+var_240]"
          },
          {
            "addr": "14a0ba79b",
            "instruction": "mov [rdx+10h], rax"
          },
          {
            "addr": "14a0ba79f",
            "instruction": "movdqu xmm0, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba7a4",
            "instruction": "movdqu xmmword ptr [rdx], xmm0"
          },
          {
            "addr": "14a0ba7a8",
            "instruction": "add qword ptr [rcx+20h], 18h"
          },
          {
            "addr": "14a0ba7ad",
            "instruction": "jmp short loc_14A0BA7D3",
            "refs": [
              {
                "addr": "0x14a0ba7d3",
                "name": "loc_14A0BA7D3"
              }
            ]
          },
          {
            "addr": "14a0ba7af",
            "instruction": "mov rcx, [rbp+2C0h+var_240]",
            "label": "loc_14A0BA7AF"
          },
          {
            "addr": "14a0ba7b6",
            "instruction": "mov [rax+10h], rcx"
          },
          {
            "addr": "14a0ba7ba",
            "instruction": "movdqu xmm0, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba7bf",
            "instruction": "movdqu xmmword ptr [rax], xmm0"
          },
          {
            "addr": "14a0ba7c3",
            "instruction": "jmp short loc_14A0BA7D3",
            "refs": [
              {
                "addr": "0x14a0ba7d3",
                "name": "loc_14A0BA7D3"
              }
            ]
          },
          {
            "addr": "14a0ba7c5",
            "instruction": "add rcx, 18h",
            "label": "loc_14A0BA7C5"
          },
          {
            "addr": "14a0ba7c9",
            "instruction": "lea r8, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba7cd",
            "instruction": "call sub_141F3ABF0",
            "refs": [
              {
                "addr": "0x141f3abf0",
                "name": "sub_141F3ABF0"
              }
            ]
          },
          {
            "addr": "14a0ba7d2",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba7d3",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_C8]",
            "label": "loc_14A0BA7D3"
          },
          {
            "addr": "14a0ba7da",
            "instruction": "add rcx, 18h"
          },
          {
            "addr": "14a0ba7de",
            "instruction": "call sub_141F3AB10",
            "refs": [
              {
                "addr": "0x141f3ab10",
                "name": "sub_141F3AB10"
              }
            ]
          },
          {
            "addr": "14a0ba7e3",
            "instruction": "test byte ptr [rax+1Ah], 4"
          },
          {
            "addr": "14a0ba7e7",
            "instruction": "jnz loc_14A0BA9DE",
            "refs": [
              {
                "addr": "0x14a0ba9de",
                "name": "loc_14A0BA9DE"
              }
            ]
          },
          {
            "addr": "14a0ba7ed",
            "instruction": "mov rax, 1E1BC4D500000004h",
            "label": "loc_14A0BA7ED"
          },
          {
            "addr": "14a0ba7f7",
            "instruction": "mov [rbp+2C0h+var_A0], rax"
          },
          {
            "addr": "14a0ba7fe",
            "instruction": "lea rcx, [rbp+2C0h+var_D0]"
          },
          {
            "addr": "14a0ba805",
            "instruction": "call sub_14A0DCCB0",
            "refs": [
              {
                "addr": "0x14a0dccb0",
                "name": "sub_14A0DCCB0"
              }
            ]
          },
          {
            "addr": "14a0ba80a",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "14a0ba80d",
            "instruction": "mov eax, dword ptr [rbp+2C0h+var_A0+4]"
          },
          {
            "addr": "14a0ba813",
            "instruction": "mov dword ptr [rbp+2C0h+var_250], eax"
          },
          {
            "addr": "14a0ba816",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], 0"
          },
          {
            "addr": "14a0ba81e",
            "instruction": "mov dword ptr [rbp+2C0h+var_240], 0"
          },
          {
            "addr": "14a0ba828",
            "instruction": "mov qword ptr [rbp+2C0h+var_238], 1"
          },
          {
            "addr": "14a0ba833",
            "instruction": "lea rax, sub_14092B250",
            "refs": [
              {
                "addr": "0x14092b250",
                "name": "sub_14092B250"
              }
            ]
          },
          {
            "addr": "14a0ba83a",
            "instruction": "mov qword ptr [rbp+2C0h+var_238+8], rax"
          },
          {
            "addr": "14a0ba841",
            "instruction": "lea rax, sub_14A0DCD70",
            "refs": [
              {
                "addr": "0x14a0dcd70",
                "name": "sub_14A0DCD70"
              }
            ]
          },
          {
            "addr": "14a0ba848",
            "instruction": "mov [rbp+2C0h+var_228], rax"
          },
          {
            "addr": "14a0ba84f",
            "instruction": "lea rax, sub_14A0DCDA0",
            "refs": [
              {
                "addr": "0x14a0dcda0",
                "name": "sub_14A0DCDA0"
              }
            ]
          },
          {
            "addr": "14a0ba856",
            "instruction": "mov [rbp+2C0h+var_220], rax"
          },
          {
            "addr": "14a0ba85d",
            "instruction": "mov [rbp+2C0h+var_218], 0"
          },
          {
            "addr": "14a0ba868",
            "instruction": "mov [rbp+2C0h+var_210], 0"
          },
          {
            "addr": "14a0ba872",
            "instruction": "pxor xmm0, xmm0"
          },
          {
            "addr": "14a0ba876",
            "instruction": "movdqu [rbp+2C0h+var_208], xmm0"
          },
          {
            "addr": "14a0ba87e",
            "instruction": "lea rdx, [rbp+2C0h+var_250]",
            "label": "loc_14A0BA87E"
          },
          {
            "addr": "14a0ba882",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14a0ba885",
            "instruction": "call sub_1419653A0",
            "refs": [
              {
                "addr": "0x1419653a0",
                "name": "sub_1419653A0"
              }
            ]
          },
          {
            "addr": "14a0ba88a",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba88b",
            "instruction": "movups xmm0, xmmword ptr [rsi]"
          },
          {
            "addr": "14a0ba88e",
            "instruction": "movups xmm1, xmmword ptr [rsi+10h]"
          },
          {
            "addr": "14a0ba892",
            "instruction": "movaps [rbp+2C0h+var_130], xmm1"
          },
          {
            "addr": "14a0ba899",
            "instruction": "movaps [rbp+2C0h+var_140], xmm0"
          },
          {
            "addr": "14a0ba8a0",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0ba8a7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0ba8aa",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0ba8ae",
            "instruction": "mov edx, 10h",
            "label": "loc_14A0BA8AE"
          },
          {
            "addr": "14a0ba8b3",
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
            "addr": "14a0ba8b9",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba8ba",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "14a0ba8bd",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba8c0",
            "instruction": "jz loc_14A0BAD03",
            "refs": [
              {
                "addr": "0x14a0bad03",
                "name": "loc_14A0BAD03"
              }
            ]
          },
          {
            "addr": "14a0ba8c6",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_14A0BA8C6"
          },
          {
            "addr": "14a0ba8c9",
            "instruction": "movaps xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "14a0ba8cc",
            "instruction": "lea r14, off_150676340",
            "refs": [
              {
                "addr": "0x150676340",
                "name": "off_150676340"
              }
            ]
          },
          {
            "addr": "14a0ba8d3",
            "instruction": "mov [rsi], r14"
          },
          {
            "addr": "14a0ba8d6",
            "instruction": "mov rdi, cs:qword_153958688",
            "refs": [
              {
                "addr": "0x153958688",
                "name": "qword_153958688"
              }
            ]
          },
          {
            "addr": "14a0ba8dd",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "14a0ba8e0",
            "instruction": "jnz short loc_14A0BA8EB",
            "refs": [
              {
                "addr": "0x14a0ba8eb",
                "name": "loc_14A0BA8EB"
              }
            ]
          },
          {
            "addr": "14a0ba8e2",
            "instruction": "call sub_14092AC20",
            "label": "loc_14A0BA8E2",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "14a0ba8e7",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba8e8",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14a0ba8eb",
            "instruction": "mov eax, cs:dword_1539BBB00",
            "label": "loc_14A0BA8EB",
            "refs": [
              {
                "addr": "0x1539bbb00",
                "name": "dword_1539BBB00"
              }
            ]
          },
          {
            "addr": "14a0ba8f1",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "14a0ba8f7",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "14a0ba900",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "14a0ba904",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "14a0ba90a",
            "instruction": "jg loc_14A0BAE1D",
            "refs": [
              {
                "addr": "0x14a0bae1d",
                "name": "loc_14A0BAE1D"
              }
            ]
          },
          {
            "addr": "14a0ba910",
            "instruction": "mov eax, cs:dword_1539BBAEC",
            "label": "loc_14A0BA910",
            "refs": [
              {
                "addr": "0x1539bbaec",
                "name": "dword_1539BBAEC"
              }
            ]
          },
          {
            "addr": "14a0ba916",
            "instruction": "mov dword ptr [rbp+2C0h+var_250], eax"
          },
          {
            "addr": "14a0ba919",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0ba920",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0ba923",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0ba927",
            "instruction": "mov edx, 68h ; 'h'",
            "label": "loc_14A0BA927"
          },
          {
            "addr": "14a0ba92c",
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
            "addr": "14a0ba932",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba933",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14a0ba936",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0ba939",
            "instruction": "jz loc_14A0BAD13",
            "refs": [
              {
                "addr": "0x14a0bad13",
                "name": "loc_14A0BAD13"
              }
            ]
          },
          {
            "addr": "14a0ba93f",
            "instruction": "mov r15, 100000001h",
            "label": "loc_14A0BA93F"
          },
          {
            "addr": "14a0ba949",
            "instruction": "mov [rbx+8], r15"
          },
          {
            "addr": "14a0ba94d",
            "instruction": "lea rax, off_150361EE0",
            "refs": [
              {
                "addr": "0x150361ee0",
                "name": "off_150361EE0"
              }
            ]
          },
          {
            "addr": "14a0ba954",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "14a0ba957",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "14a0ba95a",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "14a0ba95e",
            "instruction": "mov [rbx+10h], rsi"
          },
          {
            "addr": "14a0ba962",
            "instruction": "mov qword ptr [rbx+18h], 0"
          },
          {
            "addr": "14a0ba96a",
            "instruction": "mov [rbx+20h], rdi"
          },
          {
            "addr": "14a0ba96e",
            "instruction": "mov qword ptr [rbx+28h], 0"
          },
          {
            "addr": "14a0ba976",
            "instruction": "mov byte ptr [rbx+30h], 0FFh"
          },
          {
            "addr": "14a0ba97a",
            "instruction": "mov byte ptr [rbx+58h], 0"
          },
          {
            "addr": "14a0ba97e",
            "instruction": "mov dword ptr [rbx+60h], 53E1C845h"
          },
          {
            "addr": "14a0ba985",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], rax"
          },
          {
            "addr": "14a0ba989",
            "instruction": "mov [rbp+2C0h+var_240], rbx"
          },
          {
            "addr": "14a0ba990",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14a0ba993",
            "instruction": "movaps [rbp+2C0h+var_300], xmm0"
          },
          {
            "addr": "14a0ba997",
            "instruction": "lea rcx, [rbp+2C0h+var_140]",
            "label": "loc_14A0BA997"
          },
          {
            "addr": "14a0ba99e",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba9a2",
            "instruction": "call sub_1409AF700",
            "refs": [
              {
                "addr": "0x1409af700",
                "name": "sub_1409AF700"
              }
            ]
          },
          {
            "addr": "14a0ba9a7",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba9a8",
            "instruction": "lea rcx, [rbp+2C0h+var_D0]"
          },
          {
            "addr": "14a0ba9af",
            "instruction": "call sub_14A0DCCB0",
            "refs": [
              {
                "addr": "0x14a0dccb0",
                "name": "sub_14A0DCCB0"
              }
            ]
          },
          {
            "addr": "14a0ba9b4",
            "instruction": "movzx ecx, byte ptr [rax+1Ch]"
          },
          {
            "addr": "14a0ba9b8",
            "instruction": "cmp ecx, 2"
          },
          {
            "addr": "14a0ba9bb",
            "instruction": "jz loc_14A0BAA6E",
            "refs": [
              {
                "addr": "0x14a0baa6e",
                "name": "loc_14A0BAA6E"
              }
            ]
          },
          {
            "addr": "14a0ba9c1",
            "instruction": "cmp ecx, 1"
          },
          {
            "addr": "14a0ba9c4",
            "instruction": "jz short loc_14A0BAA43",
            "refs": [
              {
                "addr": "0x14a0baa43",
                "name": "loc_14A0BAA43"
              }
            ]
          },
          {
            "addr": "14a0ba9c6",
            "instruction": "test ecx, ecx"
          },
          {
            "addr": "14a0ba9c8",
            "instruction": "jnz loc_14A0BAAAE",
            "refs": [
              {
                "addr": "0x14a0baaae",
                "name": "loc_14A0BAAAE"
              }
            ]
          },
          {
            "addr": "14a0ba9ce",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14a0ba9d2",
            "instruction": "or dword ptr [rax+18h], 20000h"
          },
          {
            "addr": "14a0ba9d9",
            "instruction": "jmp loc_14A0BAAAE",
            "refs": [
              {
                "addr": "0x14a0baaae",
                "name": "loc_14A0BAAAE"
              }
            ]
          },
          {
            "addr": "14a0ba9de",
            "instruction": "mov rsi, qword ptr [rbp+2C0h+var_C8]",
            "label": "loc_14A0BA9DE"
          },
          {
            "addr": "14a0ba9e5",
            "instruction": "add rsi, 18h"
          },
          {
            "addr": "14a0ba9e9",
            "instruction": "lea rdi, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0ba9ed",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14a0ba9f0",
            "instruction": "call sub_14A0DBEE0",
            "refs": [
              {
                "addr": "0x14a0dbee0",
                "name": "sub_14A0DBEE0"
              }
            ]
          },
          {
            "addr": "14a0ba9f5",
            "instruction": "nop"
          },
          {
            "addr": "14a0ba9f6",
            "instruction": "lea rcx, [rbp+2C0h+var_140]",
            "label": "loc_14A0BA9F6"
          },
          {
            "addr": "14a0ba9fd",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "14a0baa00",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "14a0baa03",
            "instruction": "mov r9d, 1CDBADFBh"
          },
          {
            "addr": "14a0baa09",
            "instruction": "call sub_1409AE380",
            "refs": [
              {
                "addr": "0x1409ae380",
                "name": "sub_1409AE380"
              }
            ]
          },
          {
            "addr": "14a0baa0e",
            "instruction": "nop"
          },
          {
            "addr": "14a0baa0f",
            "instruction": "movzx eax, byte ptr [rbp+2C0h+var_130+0Ch]"
          },
          {
            "addr": "14a0baa16",
            "instruction": "cmp eax, 2"
          },
          {
            "addr": "14a0baa19",
            "instruction": "jz loc_14A0BAC75",
            "refs": [
              {
                "addr": "0x14a0bac75",
                "name": "loc_14A0BAC75"
              }
            ]
          },
          {
            "addr": "14a0baa1f",
            "instruction": "cmp eax, 1"
          },
          {
            "addr": "14a0baa22",
            "instruction": "jz loc_14A0BAC36",
            "refs": [
              {
                "addr": "0x14a0bac36",
                "name": "loc_14A0BAC36"
              }
            ]
          },
          {
            "addr": "14a0baa28",
            "instruction": "test eax, eax"
          },
          {
            "addr": "14a0baa2a",
            "instruction": "jnz loc_14A0BA7ED",
            "refs": [
              {
                "addr": "0x14a0ba7ed",
                "name": "loc_14A0BA7ED"
              }
            ]
          },
          {
            "addr": "14a0baa30",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_130]"
          },
          {
            "addr": "14a0baa37",
            "instruction": "or dword ptr [rax+18h], 40000h"
          },
          {
            "addr": "14a0baa3e",
            "instruction": "jmp loc_14A0BA7ED",
            "refs": [
              {
                "addr": "0x14a0ba7ed",
                "name": "loc_14A0BA7ED"
              }
            ]
          },
          {
            "addr": "14a0baa43",
            "instruction": "mov ecx, [rax+18h]",
            "label": "loc_14A0BAA43"
          },
          {
            "addr": "14a0baa46",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14a0baa4a",
            "instruction": "mov rax, [rax+78h]"
          },
          {
            "addr": "14a0baa4e",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "14a0baa52",
            "instruction": "cmp [rax], ecx"
          },
          {
            "addr": "14a0baa54",
            "instruction": "jz short loc_14A0BAAAA",
            "refs": [
              {
                "addr": "0x14a0baaaa",
                "name": "loc_14A0BAAAA"
              }
            ]
          },
          {
            "addr": "14a0baa56",
            "instruction": "add rax, 68h ; 'h'"
          },
          {
            "addr": "14a0baa5a",
            "instruction": "nop word ptr [rax+rax+00h]"
          },
          {
            "addr": "14a0baa60",
            "instruction": "cmp [rax], ecx",
            "label": "loc_14A0BAA60"
          },
          {
            "addr": "14a0baa62",
            "instruction": "lea rax, [rax+68h]"
          },
          {
            "addr": "14a0baa66",
            "instruction": "jnz short loc_14A0BAA60",
            "refs": [
              {
                "addr": "0x14a0baa60",
                "name": "loc_14A0BAA60"
              }
            ]
          },
          {
            "addr": "14a0baa68",
            "instruction": "add rax, 0FFFFFFFFFFFFFF98h"
          },
          {
            "addr": "14a0baa6c",
            "instruction": "jmp short loc_14A0BAAAA",
            "refs": [
              {
                "addr": "0x14a0baaaa",
                "name": "loc_14A0BAAAA"
              }
            ]
          },
          {
            "addr": "14a0baa6e",
            "instruction": "mov rcx, [rax+8]",
            "label": "loc_14A0BAA6E"
          },
          {
            "addr": "14a0baa72",
            "instruction": "mov r8, [rax+10h]"
          },
          {
            "addr": "14a0baa76",
            "instruction": "mov edx, [rax+18h]"
          },
          {
            "addr": "14a0baa79",
            "instruction": "mov rax, [r8+78h]"
          },
          {
            "addr": "14a0baa7d",
            "instruction": "mov rax, [rax+60h]"
          },
          {
            "addr": "14a0baa81",
            "instruction": "cmp [rax], edx"
          },
          {
            "addr": "14a0baa83",
            "instruction": "jz short loc_14A0BAAA4",
            "refs": [
              {
                "addr": "0x14a0baaa4",
                "name": "loc_14A0BAAA4"
              }
            ]
          },
          {
            "addr": "14a0baa85",
            "instruction": "add rax, 58h ; 'X'"
          },
          {
            "addr": "14a0baa89",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "14a0baa90",
            "instruction": "cmp [rax], edx",
            "label": "loc_14A0BAA90"
          },
          {
            "addr": "14a0baa92",
            "instruction": "lea rax, [rax+58h]"
          },
          {
            "addr": "14a0baa96",
            "instruction": "jnz short loc_14A0BAA90",
            "refs": [
              {
                "addr": "0x14a0baa90",
                "name": "loc_14A0BAA90"
              }
            ]
          },
          {
            "addr": "14a0baa98",
            "instruction": "add rax, 0FFFFFFFFFFFFFFA8h"
          },
          {
            "addr": "14a0baa9c",
            "instruction": "jmp short loc_14A0BAAA4",
            "refs": [
              {
                "addr": "0x14a0baaa4",
                "name": "loc_14A0BAAA4"
              }
            ]
          },
          {
            "addr": "14a0baaa0",
            "instruction": "mov rax, [rax+38h]",
            "label": "loc_14A0BAAA0"
          },
          {
            "addr": "14a0baaa4",
            "instruction": "cmp [rax+30h], rcx",
            "label": "loc_14A0BAAA4"
          },
          {
            "addr": "14a0baaa8",
            "instruction": "jnz short loc_14A0BAAA0",
            "refs": [
              {
                "addr": "0x14a0baaa0",
                "name": "loc_14A0BAAA0"
              }
            ]
          },
          {
            "addr": "14a0baaaa",
            "instruction": "or byte ptr [rax+12h], 2",
            "label": "loc_14A0BAAAA"
          },
          {
            "addr": "14a0baaae",
            "instruction": "lea rcx, [rbp+2C0h+var_D0]",
            "label": "loc_14A0BAAAE"
          },
          {
            "addr": "14a0baab5",
            "instruction": "call sub_14A0DCCB0",
            "refs": [
              {
                "addr": "0x14a0dccb0",
                "name": "sub_14A0DCCB0"
              }
            ]
          },
          {
            "addr": "14a0baaba",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "14a0baabd",
            "instruction": "mov dword ptr [rbp+2C0h+var_250], 0BF75C8F8h"
          },
          {
            "addr": "14a0baac4",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], 0"
          },
          {
            "addr": "14a0baacc",
            "instruction": "mov dword ptr [rbp+2C0h+var_240], 0"
          },
          {
            "addr": "14a0baad6",
            "instruction": "mov qword ptr [rbp+2C0h+var_238], 0"
          },
          {
            "addr": "14a0baae1",
            "instruction": "lea rax, sub_14A0DB130",
            "refs": [
              {
                "addr": "0x14a0db130",
                "name": "sub_14A0DB130"
              }
            ]
          },
          {
            "addr": "14a0baae8",
            "instruction": "mov qword ptr [rbp+2C0h+var_238+8], rax"
          },
          {
            "addr": "14a0baaef",
            "instruction": "lea rax, sub_1409B4F80",
            "refs": [
              {
                "addr": "0x1409b4f80",
                "name": "sub_1409B4F80"
              }
            ]
          },
          {
            "addr": "14a0baaf6",
            "instruction": "mov [rbp+2C0h+var_228], rax"
          },
          {
            "addr": "14a0baafd",
            "instruction": "lea rax, sub_14A0DD350",
            "refs": [
              {
                "addr": "0x14a0dd350",
                "name": "sub_14A0DD350"
              }
            ]
          },
          {
            "addr": "14a0bab04",
            "instruction": "mov [rbp+2C0h+var_220], rax"
          },
          {
            "addr": "14a0bab0b",
            "instruction": "mov [rbp+2C0h+var_218], 0"
          },
          {
            "addr": "14a0bab16",
            "instruction": "mov [rbp+2C0h+var_210], 0"
          },
          {
            "addr": "14a0bab20",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14a0bab23",
            "instruction": "movups [rbp+2C0h+var_208], xmm0"
          },
          {
            "addr": "14a0bab2a",
            "instruction": "lea rdx, [rbp+2C0h+var_250]",
            "label": "loc_14A0BAB2A"
          },
          {
            "addr": "14a0bab2e",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14a0bab31",
            "instruction": "call sub_1419653A0",
            "refs": [
              {
                "addr": "0x1419653a0",
                "name": "sub_1419653A0"
              }
            ]
          },
          {
            "addr": "14a0bab36",
            "instruction": "nop"
          },
          {
            "addr": "14a0bab37",
            "instruction": "movdqu xmm0, xmmword ptr [rsi]"
          },
          {
            "addr": "14a0bab3b",
            "instruction": "movdqu xmm1, xmmword ptr [rsi+10h]"
          },
          {
            "addr": "14a0bab40",
            "instruction": "movdqa [rbp+2C0h+var_130], xmm1"
          },
          {
            "addr": "14a0bab48",
            "instruction": "movdqa [rbp+2C0h+var_140], xmm0"
          },
          {
            "addr": "14a0bab50",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0bab57",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0bab5a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0bab5e",
            "instruction": "mov edx, 10h",
            "label": "loc_14A0BAB5E"
          },
          {
            "addr": "14a0bab63",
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
            "addr": "14a0bab69",
            "instruction": "nop"
          },
          {
            "addr": "14a0bab6a",
            "instruction": "mov rsi, rax"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0xf78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_310",
            "offset": "0xf88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0xf90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0xf98",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0xfa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0xfb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0xfc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0xfc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0xfd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0xfd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0xfe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0xfe8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0xff0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_290",
            "offset": "0x1008",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x1038",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_258",
            "offset": "0x1040",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_257",
            "offset": "0x1041",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_250",
            "offset": "0x1048",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x1058",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x1060",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x1070",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x1078",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x1080",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x1088",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_208",
            "offset": "0x1090",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x1158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0x1168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_120",
            "offset": "0x1178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x1180",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_108",
            "offset": "0x1190",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Src",
            "offset": "0x11a0",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_E8",
            "offset": "0x11b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x11c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x11c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x11d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x11e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x11e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x11f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x11f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x1200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x1208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x1210",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1220",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_5C",
            "offset": "0x123c",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_58",
            "offset": "0x1240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x12a0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x12b0",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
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
      "addr": "0x14A0B8E40",
      "asm": {
        "name": "sub_14A0B8E40",
        "start_ea": "0x14a0b8e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "14a0bab6d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0bab70",
            "instruction": "jz loc_14A0BAD23",
            "refs": [
              {
                "addr": "0x14a0bad23",
                "name": "loc_14A0BAD23"
              }
            ]
          },
          {
            "addr": "14a0bab76",
            "instruction": "pxor xmm0, xmm0",
            "label": "loc_14A0BAB76"
          },
          {
            "addr": "14a0bab7a",
            "instruction": "movdqa xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "14a0bab7e",
            "instruction": "mov [rsi], r14"
          },
          {
            "addr": "14a0bab81",
            "instruction": "mov eax, cs:dword_1539BBAD8",
            "refs": [
              {
                "addr": "0x1539bbad8",
                "name": "dword_1539BBAD8"
              }
            ]
          },
          {
            "addr": "14a0bab87",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "14a0bab8d",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "14a0bab96",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "14a0bab9a",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "14a0baba0",
            "instruction": "jg loc_14A0BAE53",
            "refs": [
              {
                "addr": "0x14a0bae53",
                "name": "loc_14A0BAE53"
              }
            ]
          },
          {
            "addr": "14a0baba6",
            "instruction": "mov eax, cs:dword_1539BBAC4",
            "label": "loc_14A0BABA6",
            "refs": [
              {
                "addr": "0x1539bbac4",
                "name": "dword_1539BBAC4"
              }
            ]
          },
          {
            "addr": "14a0babac",
            "instruction": "mov dword ptr [rbp+2C0h+var_250], eax"
          },
          {
            "addr": "14a0babaf",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "14a0babb6",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0babb9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14a0babbd",
            "instruction": "mov edx, 48h ; 'H'"
          },
          {
            "addr": "14a0babc2",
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
            "addr": "14a0babc8",
            "instruction": "nop"
          },
          {
            "addr": "14a0babc9",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "14a0babcc",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0babcf",
            "instruction": "jz loc_14A0BAD33",
            "refs": [
              {
                "addr": "0x14a0bad33",
                "name": "loc_14A0BAD33"
              }
            ]
          },
          {
            "addr": "14a0babd5",
            "instruction": "mov [rdi+8], r15",
            "label": "loc_14A0BABD5"
          },
          {
            "addr": "14a0babd9",
            "instruction": "lea rax, off_150361EC0",
            "refs": [
              {
                "addr": "0x150361ec0",
                "name": "off_150361EC0"
              }
            ]
          },
          {
            "addr": "14a0babe0",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "14a0babe3",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "14a0babe6",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "14a0babea",
            "instruction": "mov [rdi+10h], rsi"
          },
          {
            "addr": "14a0babee",
            "instruction": "mov byte ptr [rdi+38h], 0"
          },
          {
            "addr": "14a0babf2",
            "instruction": "mov byte ptr [rdi+40h], 0FFh"
          },
          {
            "addr": "14a0babf6",
            "instruction": "mov qword ptr [rbp+2C0h+var_250+8], rax"
          },
          {
            "addr": "14a0babfa",
            "instruction": "mov [rbp+2C0h+var_240], rdi"
          },
          {
            "addr": "14a0bac01",
            "instruction": "pxor xmm0, xmm0"
          },
          {
            "addr": "14a0bac05",
            "instruction": "movdqa [rbp+2C0h+var_300], xmm0"
          },
          {
            "addr": "14a0bac0a",
            "instruction": "lea rcx, [rbp+2C0h+var_140]",
            "label": "loc_14A0BAC0A"
          },
          {
            "addr": "14a0bac11",
            "instruction": "lea rdx, [rbp+2C0h+var_250]"
          },
          {
            "addr": "14a0bac15",
            "instruction": "call sub_1409AF700",
            "refs": [
              {
                "addr": "0x1409af700",
                "name": "sub_1409AF700"
              }
            ]
          },
          {
            "addr": "14a0bac1a",
            "instruction": "nop"
          },
          {
            "addr": "14a0bac1b",
            "instruction": "movaps xmm6, [rbp+2C0h+var_50]",
            "label": "loc_14A0BAC1B"
          },
          {
            "addr": "14a0bac22",
            "instruction": "add rsp, 308h"
          },
          {
            "addr": "14a0bac29",
            "instruction": "pop rbx"
          },
          {
            "addr": "14a0bac2a",
            "instruction": "pop rdi"
          },
          {
            "addr": "14a0bac2b",
            "instruction": "pop rsi"
          },
          {
            "addr": "14a0bac2c",
            "instruction": "pop r12"
          },
          {
            "addr": "14a0bac2e",
            "instruction": "pop r13"
          },
          {
            "addr": "14a0bac30",
            "instruction": "pop r14"
          },
          {
            "addr": "14a0bac32",
            "instruction": "pop r15"
          },
          {
            "addr": "14a0bac34",
            "instruction": "pop rbp"
          },
          {
            "addr": "14a0bac35",
            "instruction": "retn"
          },
          {
            "addr": "14a0bac36",
            "instruction": "mov ecx, dword ptr [rbp+2C0h+var_130+8]",
            "label": "loc_14A0BAC36"
          },
          {
            "addr": "14a0bac3c",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_130]"
          },
          {
            "addr": "14a0bac43",
            "instruction": "mov rax, [rax+78h]"
          },
          {
            "addr": "14a0bac47",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "14a0bac4b",
            "instruction": "cmp [rax], ecx"
          },
          {
            "addr": "14a0bac4d",
            "instruction": "jz short loc_14A0BAC6C",
            "refs": [
              {
                "addr": "0x14a0bac6c",
                "name": "loc_14A0BAC6C"
              }
            ]
          },
          {
            "addr": "14a0bac4f",
            "instruction": "add rax, 68h ; 'h'"
          },
          {
            "addr": "14a0bac53",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "14a0bac60",
            "instruction": "cmp [rax], ecx",
            "label": "loc_14A0BAC60"
          },
          {
            "addr": "14a0bac62",
            "instruction": "lea rax, [rax+68h]"
          },
          {
            "addr": "14a0bac66",
            "instruction": "jnz short loc_14A0BAC60",
            "refs": [
              {
                "addr": "0x14a0bac60",
                "name": "loc_14A0BAC60"
              }
            ]
          },
          {
            "addr": "14a0bac68",
            "instruction": "add rax, 0FFFFFFFFFFFFFF98h"
          },
          {
            "addr": "14a0bac6c",
            "instruction": "or byte ptr [rax+12h], 4",
            "label": "loc_14A0BAC6C"
          },
          {
            "addr": "14a0bac70",
            "instruction": "jmp loc_14A0BA7ED",
            "refs": [
              {
                "addr": "0x14a0ba7ed",
                "name": "loc_14A0BA7ED"
              }
            ]
          },
          {
            "addr": "14a0bac75",
            "instruction": "mov rax, qword ptr [rbp+2C0h+var_140+8]",
            "label": "loc_14A0BAC75"
          },
          {
            "addr": "14a0bac7c",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_130]"
          },
          {
            "addr": "14a0bac83",
            "instruction": "mov edx, dword ptr [rbp+2C0h+var_130+8]"
          },
          {
            "addr": "14a0bac89",
            "instruction": "mov rcx, [rcx+78h]"
          },
          {
            "addr": "14a0bac8d",
            "instruction": "mov rcx, [rcx+60h]"
          },
          {
            "addr": "14a0bac91",
            "instruction": "cmp [rcx], edx"
          },
          {
            "addr": "14a0bac93",
            "instruction": "jz short loc_14A0BACB4",
            "refs": [
              {
                "addr": "0x14a0bacb4",
                "name": "loc_14A0BACB4"
              }
            ]
          },
          {
            "addr": "14a0bac95",
            "instruction": "add rcx, 58h ; 'X'"
          },
          {
            "addr": "14a0bac99",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "14a0baca0",
            "instruction": "cmp [rcx], edx",
            "label": "loc_14A0BACA0"
          },
          {
            "addr": "14a0baca2",
            "instruction": "lea rcx, [rcx+58h]"
          },
          {
            "addr": "14a0baca6",
            "instruction": "jnz short loc_14A0BACA0",
            "refs": [
              {
                "addr": "0x14a0baca0",
                "name": "loc_14A0BACA0"
              }
            ]
          },
          {
            "addr": "14a0baca8",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFA8h"
          },
          {
            "addr": "14a0bacac",
            "instruction": "jmp short loc_14A0BACB4",
            "refs": [
              {
                "addr": "0x14a0bacb4",
                "name": "loc_14A0BACB4"
              }
            ]
          },
          {
            "addr": "14a0bacb0",
            "instruction": "mov rcx, [rcx+38h]",
            "label": "loc_14A0BACB0"
          },
          {
            "addr": "14a0bacb4",
            "instruction": "cmp [rcx+30h], rax",
            "label": "loc_14A0BACB4"
          },
          {
            "addr": "14a0bacb8",
            "instruction": "jnz short loc_14A0BACB0",
            "refs": [
              {
                "addr": "0x14a0bacb0",
                "name": "loc_14A0BACB0"
              }
            ]
          },
          {
            "addr": "14a0bacba",
            "instruction": "or byte ptr [rcx+12h], 4"
          },
          {
            "addr": "14a0bacbe",
            "instruction": "jmp loc_14A0BA7ED",
            "refs": [
              {
                "addr": "0x14a0ba7ed",
                "name": "loc_14A0BA7ED"
              }
            ]
          },
          {
            "addr": "14a0bacc3",
            "instruction": "mov ecx, 10h",
            "label": "loc_14A0BACC3"
          },
          {
            "addr": "14a0bacc8",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0baccd",
            "instruction": "nop"
          },
          {
            "addr": "14a0bacce",
            "instruction": "jmp loc_14A0B8FD9",
            "refs": [
              {
                "addr": "0x14a0b8fd9",
                "name": "loc_14A0B8FD9"
              }
            ]
          },
          {
            "addr": "14a0bacd3",
            "instruction": "mov ecx, 10h",
            "label": "loc_14A0BACD3"
          },
          {
            "addr": "14a0bacd8",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bacdd",
            "instruction": "nop"
          },
          {
            "addr": "14a0bacde",
            "instruction": "jmp loc_14A0B91CB",
            "refs": [
              {
                "addr": "0x14a0b91cb",
                "name": "loc_14A0B91CB"
              }
            ]
          },
          {
            "addr": "14a0bace3",
            "instruction": "mov ecx, 10h",
            "label": "loc_14A0BACE3"
          },
          {
            "addr": "14a0bace8",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0baced",
            "instruction": "nop"
          },
          {
            "addr": "14a0bacee",
            "instruction": "jmp loc_14A0B93FC",
            "refs": [
              {
                "addr": "0x14a0b93fc",
                "name": "loc_14A0B93FC"
              }
            ]
          },
          {
            "addr": "14a0bacf3",
            "instruction": "mov ecx, 20h ; ' '",
            "label": "loc_14A0BACF3"
          },
          {
            "addr": "14a0bacf8",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bacfd",
            "instruction": "nop"
          },
          {
            "addr": "14a0bacfe",
            "instruction": "jmp loc_14A0B9B4A",
            "refs": [
              {
                "addr": "0x14a0b9b4a",
                "name": "loc_14A0B9B4A"
              }
            ]
          },
          {
            "addr": "14a0bad03",
            "instruction": "mov ecx, 10h",
            "label": "loc_14A0BAD03"
          },
          {
            "addr": "14a0bad08",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad0d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad0e",
            "instruction": "jmp loc_14A0BA8C6",
            "refs": [
              {
                "addr": "0x14a0ba8c6",
                "name": "loc_14A0BA8C6"
              }
            ]
          },
          {
            "addr": "14a0bad13",
            "instruction": "mov ecx, 68h ; 'h'",
            "label": "loc_14A0BAD13"
          },
          {
            "addr": "14a0bad18",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad1d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad1e",
            "instruction": "jmp loc_14A0BA93F",
            "refs": [
              {
                "addr": "0x14a0ba93f",
                "name": "loc_14A0BA93F"
              }
            ]
          },
          {
            "addr": "14a0bad23",
            "instruction": "mov ecx, 10h",
            "label": "loc_14A0BAD23"
          },
          {
            "addr": "14a0bad28",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad2d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad2e",
            "instruction": "jmp loc_14A0BAB76",
            "refs": [
              {
                "addr": "0x14a0bab76",
                "name": "loc_14A0BAB76"
              }
            ]
          },
          {
            "addr": "14a0bad33",
            "instruction": "mov ecx, 48h ; 'H'",
            "label": "loc_14A0BAD33"
          },
          {
            "addr": "14a0bad38",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad3d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad3e",
            "instruction": "jmp loc_14A0BABD5",
            "refs": [
              {
                "addr": "0x14a0babd5",
                "name": "loc_14A0BABD5"
              }
            ]
          },
          {
            "addr": "14a0bad43",
            "instruction": "mov ecx, 20h ; ' '",
            "label": "loc_14A0BAD43"
          },
          {
            "addr": "14a0bad48",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad4d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad4e",
            "instruction": "jmp loc_14A0BA5D8",
            "refs": [
              {
                "addr": "0x14a0ba5d8",
                "name": "loc_14A0BA5D8"
              }
            ]
          },
          {
            "addr": "14a0bad53",
            "instruction": "mov ecx, 40h ; '@'",
            "label": "loc_14A0BAD53"
          },
          {
            "addr": "14a0bad58",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad5d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad5e",
            "instruction": "jmp loc_14A0B9334",
            "refs": [
              {
                "addr": "0x14a0b9334",
                "name": "loc_14A0B9334"
              }
            ]
          },
          {
            "addr": "14a0bad63",
            "instruction": "mov ecx, 40h ; '@'",
            "label": "loc_14A0BAD63"
          },
          {
            "addr": "14a0bad68",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad6d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad6e",
            "instruction": "jmp loc_14A0B96FF",
            "refs": [
              {
                "addr": "0x14a0b96ff",
                "name": "loc_14A0B96FF"
              }
            ]
          },
          {
            "addr": "14a0bad73",
            "instruction": "mov ecx, 70h ; 'p'",
            "label": "loc_14A0BAD73"
          },
          {
            "addr": "14a0bad78",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad7d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad7e",
            "instruction": "jmp loc_14A0B9812",
            "refs": [
              {
                "addr": "0x14a0b9812",
                "name": "loc_14A0B9812"
              }
            ]
          },
          {
            "addr": "14a0bad83",
            "instruction": "mov ecx, 70h ; 'p'",
            "label": "loc_14A0BAD83"
          },
          {
            "addr": "14a0bad88",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad8d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad8e",
            "instruction": "jmp loc_14A0B98CE",
            "refs": [
              {
                "addr": "0x14a0b98ce",
                "name": "loc_14A0B98CE"
              }
            ]
          },
          {
            "addr": "14a0bad93",
            "instruction": "mov ecx, 40h ; '@'",
            "label": "loc_14A0BAD93"
          },
          {
            "addr": "14a0bad98",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0bad9d",
            "instruction": "nop"
          },
          {
            "addr": "14a0bad9e",
            "instruction": "jmp loc_14A0B9D05",
            "refs": [
              {
                "addr": "0x14a0b9d05",
                "name": "loc_14A0B9D05"
              }
            ]
          },
          {
            "addr": "14a0bada3",
            "instruction": "mov ecx, 40h ; '@'",
            "label": "loc_14A0BADA3"
          },
          {
            "addr": "14a0bada8",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0badad",
            "instruction": "nop"
          },
          {
            "addr": "14a0badae",
            "instruction": "jmp loc_14A0B9EDB",
            "refs": [
              {
                "addr": "0x14a0b9edb",
                "name": "loc_14A0B9EDB"
              }
            ]
          },
          {
            "addr": "14a0badb3",
            "instruction": "mov rcx, r12",
            "label": "loc_14A0BADB3"
          },
          {
            "addr": "14a0badb6",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0badbb",
            "instruction": "nop"
          },
          {
            "addr": "14a0badbc",
            "instruction": "jmp loc_14A0B96AF",
            "refs": [
              {
                "addr": "0x14a0b96af",
                "name": "loc_14A0B96AF"
              }
            ]
          },
          {
            "addr": "14a0badc1",
            "instruction": "mov rcx, r12",
            "label": "loc_14A0BADC1"
          },
          {
            "addr": "14a0badc4",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14a0badc9",
            "instruction": "nop"
          },
          {
            "addr": "14a0badca",
            "instruction": "xor r15d, r15d"
          },
          {
            "addr": "14a0badcd",
            "instruction": "jmp loc_14A0B977F",
            "refs": [
              {
                "addr": "0x14a0b977f",
                "name": "loc_14A0B977F"
              }
            ]
          },
          {
            "addr": "14a0badd2",
            "instruction": "call sub_14092AC20",
            "label": "loc_14A0BADD2",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "14a0badd7",
            "instruction": "nop"
          },
          {
            "addr": "14a0badd8",
            "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
            "label": "loc_14A0BADD8",
            "refs": [
              {
                "addr": "0x1408aa060",
                "name": "unknown_libname_5"
              }
            ]
          },
          {
            "addr": "14a0badde",
            "instruction": "lea rcx, dword_1539C5630",
            "label": "loc_14A0BADDE",
            "refs": [
              {
                "addr": "0x1539c5630",
                "name": "dword_1539C5630"
              }
            ]
          },
          {
            "addr": "14a0bade5",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "14a0bade8",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "14a0baded",
            "instruction": "mov rax, rsi"
          },
          {
            "addr": "14a0badf0",
            "instruction": "cmp cs:dword_1539C5630, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539c5630",
                "name": "dword_1539C5630"
              }
            ]
          },
          {
            "addr": "14a0badf7",
            "instruction": "jnz loc_14A0BA743",
            "refs": [
              {
                "addr": "0x14a0ba743",
                "name": "loc_14A0BA743"
              }
            ]
          },
          {
            "addr": "14a0badfd",
            "instruction": "lea rcx, byte_1539C5618",
            "refs": [
              {
                "addr": "0x1539c5618",
                "name": "byte_1539C5618"
              }
            ]
          },
          {
            "addr": "14a0bae04",
            "instruction": "call sub_141F3ADF0",
            "refs": [
              {
                "addr": "0x141f3adf0",
                "name": "sub_141F3ADF0"
              }
            ]
          },
          {
            "addr": "14a0bae09",
            "instruction": "lea rcx, dword_1539C5630",
            "refs": [
              {
                "addr": "0x1539c5630",
                "name": "dword_1539C5630"
              }
            ]
          },
          {
            "addr": "14a0bae10",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "14a0bae15",
            "instruction": "mov rax, rsi"
          },
          {
            "addr": "14a0bae18",
            "instruction": "jmp loc_14A0BA743",
            "refs": [
              {
                "addr": "0x14a0ba743",
                "name": "loc_14A0BA743"
              }
            ]
          },
          {
            "addr": "14a0bae1d",
            "instruction": "lea rcx, dword_1539BBB00",
            "label": "loc_14A0BAE1D",
            "refs": [
              {
                "addr": "0x1539bbb00",
                "name": "dword_1539BBB00"
              }
            ]
          },
          {
            "addr": "14a0bae24",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "14a0bae29",
            "instruction": "cmp cs:dword_1539BBB00, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539bbb00",
                "name": "dword_1539BBB00"
              }
            ]
          },
          {
            "addr": "14a0bae30",
            "instruction": "jnz loc_14A0BA910",
            "refs": [
              {
                "addr": "0x14a0ba910",
                "name": "loc_14A0BA910"
              }
            ]
          },
          {
            "addr": "14a0bae36",
            "instruction": "lea rcx, byte_1539BBAE8",
            "refs": [
              {
                "addr": "0x1539bbae8",
                "name": "byte_1539BBAE8"
              }
            ]
          },
          {
            "addr": "14a0bae3d",
            "instruction": "call sub_141967060",
            "refs": [
              {
                "addr": "0x141967060",
                "name": "sub_141967060"
              }
            ]
          },
          {
            "addr": "14a0bae42",
            "instruction": "lea rcx, dword_1539BBB00",
            "refs": [
              {
                "addr": "0x1539bbb00",
                "name": "dword_1539BBB00"
              }
            ]
          },
          {
            "addr": "14a0bae49",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "14a0bae4e",
            "instruction": "jmp loc_14A0BA910",
            "refs": [
              {
                "addr": "0x14a0ba910",
                "name": "loc_14A0BA910"
              }
            ]
          },
          {
            "addr": "14a0bae53",
            "instruction": "lea rcx, dword_1539BBAD8",
            "label": "loc_14A0BAE53",
            "refs": [
              {
                "addr": "0x1539bbad8",
                "name": "dword_1539BBAD8"
              }
            ]
          },
          {
            "addr": "14a0bae5a",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "14a0bae5f",
            "instruction": "cmp cs:dword_1539BBAD8, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539bbad8",
                "name": "dword_1539BBAD8"
              }
            ]
          },
          {
            "addr": "14a0bae66",
            "instruction": "jnz loc_14A0BABA6",
            "refs": [
              {
                "addr": "0x14a0baba6",
                "name": "loc_14A0BABA6"
              }
            ]
          },
          {
            "addr": "14a0bae6c",
            "instruction": "lea rcx, byte_1539BBAC0",
            "refs": [
              {
                "addr": "0x1539bbac0",
                "name": "byte_1539BBAC0"
              }
            ]
          },
          {
            "addr": "14a0bae73",
            "instruction": "call sub_141967400",
            "refs": [
              {
                "addr": "0x141967400",
                "name": "sub_141967400"
              }
            ]
          },
          {
            "addr": "14a0bae78",
            "instruction": "lea rcx, dword_1539BBAD8",
            "refs": [
              {
                "addr": "0x1539bbad8",
                "name": "dword_1539BBAD8"
              }
            ]
          },
          {
            "addr": "14a0bae7f",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "14a0bae84",
            "instruction": "jmp loc_14A0BABA6",
            "refs": [
              {
                "addr": "0x14a0baba6",
                "name": "loc_14A0BABA6"
              }
            ]
          },
          {
            "addr": "14a0bae89",
            "instruction": "mov [rsp+340h+Reserved], 0; Reserved",
            "label": "loc_14A0BAE89",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "14a0bae92",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "14a0bae94",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "14a0bae96",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "14a0bae99",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "14a0bae9c",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "14a0baea3",
            "instruction": "call sub_14092AC20",
            "label": "loc_14A0BAEA3",
            "refs": [
              {
                "addr": "0x14092ac20",
                "name": "sub_14092AC20"
              }
            ]
          },
          {
            "addr": "14a0baea8",
            "instruction": "nop"
          },
          {
            "addr": "14a0baea9",
            "instruction": "lea rcx, dword_15395A318",
            "label": "loc_14A0BAEA9",
            "refs": [
              {
                "addr": "0x15395a318",
                "name": "dword_15395A318"
              }
            ]
          },
          {
            "addr": "14a0baeb0",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "14a0baeb5",
            "instruction": "cmp cs:dword_15395A318, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x15395a318",
                "name": "dword_15395A318"
              }
            ]
          },
          {
            "addr": "14a0baebc",
            "instruction": "jnz loc_14A0B9FF1",
            "refs": [
              {
                "addr": "0x14a0b9ff1",
                "name": "loc_14A0B9FF1"
              }
            ]
          },
          {
            "addr": "14a0baec2",
            "instruction": "lea rcx, byte_15395A300",
            "refs": [
              {
                "addr": "0x15395a300",
                "name": "byte_15395A300"
              }
            ]
          },
          {
            "addr": "14a0baec9",
            "instruction": "call sub_1409C4760",
            "refs": [
              {
                "addr": "0x1409c4760",
                "name": "sub_1409C4760"
              }
            ]
          },
          {
            "addr": "14a0baece",
            "instruction": "lea rcx, dword_15395A318",
            "refs": [
              {
                "addr": "0x15395a318",
                "name": "dword_15395A318"
              }
            ]
          },
          {
            "addr": "14a0baed5",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "14a0baeda",
            "instruction": "jmp loc_14A0B9FF1",
            "refs": [
              {
                "addr": "0x14a0b9ff1",
                "name": "loc_14A0B9FF1"
              }
            ]
          },
          {
            "addr": "14a0baedf",
            "instruction": "lea rcx, dword_153A12CF0",
            "label": "loc_14A0BAEDF",
            "refs": [
              {
                "addr": "0x153a12cf0",
                "name": "dword_153A12CF0"
              }
            ]
          },
          {
            "addr": "14a0baee6",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "14a0baeeb",
            "instruction": "cmp cs:dword_153A12CF0, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x153a12cf0",
                "name": "dword_153A12CF0"
              }
            ]
          },
          {
            "addr": "14a0baef2",
            "instruction": "jnz loc_14A0BA39C",
            "refs": [
              {
                "addr": "0x14a0ba39c",
                "name": "loc_14A0BA39C"
              }
            ]
          },
          {
            "addr": "14a0baef8",
            "instruction": "lea rcx, byte_153A12CD8",
            "refs": [
              {
                "addr": "0x153a12cd8",
                "name": "byte_153A12CD8"
              }
            ]
          },
          {
            "addr": "14a0baeff",
            "instruction": "call sub_1444722A0",
            "refs": [
              {
                "addr": "0x1444722a0",
                "name": "sub_1444722A0"
              }
            ]
          },
          {
            "addr": "14a0baf04",
            "instruction": "lea rcx, dword_153A12CF0",
            "refs": [
              {
                "addr": "0x153a12cf0",
                "name": "dword_153A12CF0"
              }
            ]
          },
          {
            "addr": "14a0baf0b",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "14a0baf10",
            "instruction": "jmp loc_14A0BA39C",
            "refs": [
              {
                "addr": "0x14a0ba39c",
                "name": "loc_14A0BA39C"
              }
            ]
          },
          {
            "addr": "14a0baf20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BAF20"
          },
          {
            "addr": "14a0baf25",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0baf26",
            "instruction": "push r15"
          },
          {
            "addr": "14a0baf28",
            "instruction": "push r14"
          },
          {
            "addr": "14a0baf2a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0baf2c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0baf2e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0baf2f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0baf30",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0baf31",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0baf35",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0baf3c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0baf41",
            "instruction": "mov rcx, qword ptr [rbp+2C0h+var_108+8]"
          },
          {
            "addr": "14a0baf48",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "14a0baf4b",
            "instruction": "jz short loc_14A0BAF76",
            "refs": [
              {
                "addr": "0x14a0baf76",
                "name": "loc_14A0BAF76"
              }
            ]
          },
          {
            "addr": "14a0baf4d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14a0baf50",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14a0baf54",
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
            "addr": "14a0baf5a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14a0baf5d",
            "instruction": "jz short loc_14A0BAF76",
            "refs": [
              {
                "addr": "0x14a0baf76",
                "name": "loc_14A0BAF76"
              }
            ]
          },
          {
            "addr": "14a0baf5f",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "14a0baf62",
            "instruction": "mov r8, [rcx]"
          },
          {
            "addr": "14a0baf65",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "14a0baf68",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "14a0baf6d",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "14a0baf70",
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
            "addr": "14a0baf76",
            "instruction": "movaps xmm6, [rsp+70h+var_50]",
            "label": "loc_14A0BAF76"
          },
          {
            "addr": "14a0baf7b",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "14a0baf7f",
            "instruction": "pop rbx"
          },
          {
            "addr": "14a0baf80",
            "instruction": "pop rdi"
          },
          {
            "addr": "14a0baf81",
            "instruction": "pop rsi"
          },
          {
            "addr": "14a0baf82",
            "instruction": "pop r12"
          },
          {
            "addr": "14a0baf84",
            "instruction": "pop r13"
          },
          {
            "addr": "14a0baf86",
            "instruction": "pop r14"
          },
          {
            "addr": "14a0baf88",
            "instruction": "pop r15"
          },
          {
            "addr": "14a0baf8a",
            "instruction": "pop rbp"
          },
          {
            "addr": "14a0baf8b",
            "instruction": "retn"
          },
          {
            "addr": "14a0baf90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BAF90"
          },
          {
            "addr": "14a0baf95",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0baf96",
            "instruction": "push r15"
          },
          {
            "addr": "14a0baf98",
            "instruction": "push r14"
          },
          {
            "addr": "14a0baf9a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0baf9c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0baf9e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0baf9f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bafa0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bafa1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bafa5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bafac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bafb1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bafb6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bafc0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BAFC0"
          },
          {
            "addr": "14a0bafc5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bafc6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bafc8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bafca",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bafcc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bafce",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bafcf",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bafd0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bafd1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bafd5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bafdc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bafe1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bafe6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0baff0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BAFF0"
          },
          {
            "addr": "14a0baff5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0baff6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0baff8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0baffa",
            "instruction": "push r13"
          },
          {
            "addr": "14a0baffc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0baffe",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bafff",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb000",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb001",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb005",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb00c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb011",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb016",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb020",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB020"
          },
          {
            "addr": "14a0bb025",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb026",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb028",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb02a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb02c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb02e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb02f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb030",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb031",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb035",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb03c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb041",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb046",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb050",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB050"
          },
          {
            "addr": "14a0bb055",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb056",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb058",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb05a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb05c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb05e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb05f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb060",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb061",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb065",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb06c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb071",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb076",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb080",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB080"
          },
          {
            "addr": "14a0bb085",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb086",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb088",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb08a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb08c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb08e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb08f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb090",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb091",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb095",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb09c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb0a1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb0a6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb0b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB0B0"
          },
          {
            "addr": "14a0bb0b5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb0b6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb0b8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb0ba",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb0bc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb0be",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb0bf",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb0c0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb0c1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb0c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb0cc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb0d1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb0d6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb0e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB0E0"
          },
          {
            "addr": "14a0bb0e5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb0e6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb0e8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb0ea",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb0ec",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb0ee",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb0ef",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb0f0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb0f1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb0f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb0fc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb101",
            "instruction": "lea rcx, [rbp+2C0h+var_300]"
          },
          {
            "addr": "14a0bb105",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14a0bb10a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "14a0bb10f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "14a0bb113",
            "instruction": "pop rbx"
          },
          {
            "addr": "14a0bb114",
            "instruction": "pop rdi"
          },
          {
            "addr": "14a0bb115",
            "instruction": "pop rsi"
          },
          {
            "addr": "14a0bb116",
            "instruction": "pop r12"
          },
          {
            "addr": "14a0bb118",
            "instruction": "pop r13"
          },
          {
            "addr": "14a0bb11a",
            "instruction": "pop r14"
          },
          {
            "addr": "14a0bb11c",
            "instruction": "pop r15"
          },
          {
            "addr": "14a0bb11e",
            "instruction": "pop rbp"
          },
          {
            "addr": "14a0bb11f",
            "instruction": "retn"
          },
          {
            "addr": "14a0bb120",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB120"
          },
          {
            "addr": "14a0bb125",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb126",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb128",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb12a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb12c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb12e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb12f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb130",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb131",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb135",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb13c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb141",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb146",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb150",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB150"
          },
          {
            "addr": "14a0bb155",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb156",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb158",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb15a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb15c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb15e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb15f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb160",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb161",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb165",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb16c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb171",
            "instruction": "lea rcx, [rbp+2C0h+var_300]"
          },
          {
            "addr": "14a0bb175",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14a0bb17a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "14a0bb17f",
            "instruction": "add rsp, 38h"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0xf78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_310",
            "offset": "0xf88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0xf90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0xf98",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0xfa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0xfb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0xfc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0xfc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0xfd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0xfd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0xfe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0xfe8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0xff0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_290",
            "offset": "0x1008",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x1038",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_258",
            "offset": "0x1040",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_257",
            "offset": "0x1041",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_250",
            "offset": "0x1048",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x1058",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x1060",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x1070",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x1078",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x1080",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x1088",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_208",
            "offset": "0x1090",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x1158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0x1168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_120",
            "offset": "0x1178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x1180",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_108",
            "offset": "0x1190",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Src",
            "offset": "0x11a0",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_E8",
            "offset": "0x11b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x11c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x11c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x11d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x11e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x11e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x11f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x11f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x1200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x1208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x1210",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1220",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_5C",
            "offset": "0x123c",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_58",
            "offset": "0x1240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x12a0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x12b0",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 2000
      }
    },
    {
      "addr": "0x14A0B8E40",
      "asm": {
        "name": "sub_14A0B8E40",
        "start_ea": "0x14a0b8e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "14a0bb183",
            "instruction": "pop rbx"
          },
          {
            "addr": "14a0bb184",
            "instruction": "pop rdi"
          },
          {
            "addr": "14a0bb185",
            "instruction": "pop rsi"
          },
          {
            "addr": "14a0bb186",
            "instruction": "pop r12"
          },
          {
            "addr": "14a0bb188",
            "instruction": "pop r13"
          },
          {
            "addr": "14a0bb18a",
            "instruction": "pop r14"
          },
          {
            "addr": "14a0bb18c",
            "instruction": "pop r15"
          },
          {
            "addr": "14a0bb18e",
            "instruction": "pop rbp"
          },
          {
            "addr": "14a0bb18f",
            "instruction": "retn"
          },
          {
            "addr": "14a0bb190",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB190"
          },
          {
            "addr": "14a0bb195",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb196",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb198",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb19a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb19c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb19e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb19f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb1a0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb1a1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb1a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb1ac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb1b1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb1b6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb1c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB1C0"
          },
          {
            "addr": "14a0bb1c5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb1c6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb1c8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb1ca",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb1cc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb1ce",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb1cf",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb1d0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb1d1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb1d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb1dc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb1e1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb1e6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb1f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB1F0"
          },
          {
            "addr": "14a0bb1f5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb1f6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb1f8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb1fa",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb1fc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb1fe",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb1ff",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb200",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb201",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb205",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb20c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb211",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb216",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb220",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB220"
          },
          {
            "addr": "14a0bb225",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb226",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb228",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb22a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb22c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb22e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb22f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb230",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb231",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb235",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb23c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb241",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb246",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb250",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB250"
          },
          {
            "addr": "14a0bb255",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb256",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb258",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb25a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb25c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb25e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb25f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb260",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb261",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb265",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb26c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb271",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb276",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb280",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB280"
          },
          {
            "addr": "14a0bb285",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb286",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb288",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb28a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb28c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb28e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb28f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb290",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb291",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb295",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb29c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb2a1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb2a6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb2b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB2B0"
          },
          {
            "addr": "14a0bb2b5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb2b6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb2b8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb2ba",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb2bc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb2be",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb2bf",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb2c0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb2c1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb2c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb2cc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb2d1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb2d6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb2e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB2E0"
          },
          {
            "addr": "14a0bb2e5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb2e6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb2e8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb2ea",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb2ec",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb2ee",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb2ef",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb2f0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb2f1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb2f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb2fc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb301",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb306",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb310",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB310"
          },
          {
            "addr": "14a0bb315",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb316",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb318",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb31a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb31c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb31e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb31f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb320",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb321",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb325",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb32c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb331",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb336",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb340",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB340"
          },
          {
            "addr": "14a0bb345",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb346",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb348",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb34a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb34c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb34e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb34f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb350",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb351",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb355",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb35c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb361",
            "instruction": "lea rcx, [rbp+2C0h+var_B0]"
          },
          {
            "addr": "14a0bb368",
            "instruction": "call sub_14093FF80",
            "refs": [
              {
                "addr": "0x14093ff80",
                "name": "sub_14093FF80"
              }
            ]
          },
          {
            "addr": "14a0bb36d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "14a0bb372",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "14a0bb376",
            "instruction": "pop rbx"
          },
          {
            "addr": "14a0bb377",
            "instruction": "pop rdi"
          },
          {
            "addr": "14a0bb378",
            "instruction": "pop rsi"
          },
          {
            "addr": "14a0bb379",
            "instruction": "pop r12"
          },
          {
            "addr": "14a0bb37b",
            "instruction": "pop r13"
          },
          {
            "addr": "14a0bb37d",
            "instruction": "pop r14"
          },
          {
            "addr": "14a0bb37f",
            "instruction": "pop r15"
          },
          {
            "addr": "14a0bb381",
            "instruction": "pop rbp"
          },
          {
            "addr": "14a0bb382",
            "instruction": "retn"
          },
          {
            "addr": "14a0bb390",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB390"
          },
          {
            "addr": "14a0bb395",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb396",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb398",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb39a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb39c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb39e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb39f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb3a0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb3a1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb3a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb3ac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb3b1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb3b6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb3c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB3C0"
          },
          {
            "addr": "14a0bb3c5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb3c6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb3c8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb3ca",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb3cc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb3ce",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb3cf",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb3d0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb3d1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb3d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb3dc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb3e1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb3e6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb3f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB3F0"
          },
          {
            "addr": "14a0bb3f5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb3f6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb3f8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb3fa",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb3fc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb3fe",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb3ff",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb400",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb401",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb405",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb40c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb411",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb416",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb420",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB420"
          },
          {
            "addr": "14a0bb425",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb426",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb428",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb42a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb42c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb42e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb42f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb430",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb431",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb435",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb43c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb441",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb446",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb450",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB450"
          },
          {
            "addr": "14a0bb455",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb456",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb458",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb45a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb45c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb45e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb45f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb460",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb461",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb465",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb46c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb471",
            "instruction": "lea rcx, [rbp+2C0h+var_140]"
          },
          {
            "addr": "14a0bb478",
            "instruction": "call sub_140C27970",
            "refs": [
              {
                "addr": "0x140c27970",
                "name": "sub_140C27970"
              }
            ]
          },
          {
            "addr": "14a0bb47d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "14a0bb482",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "14a0bb486",
            "instruction": "pop rbx"
          },
          {
            "addr": "14a0bb487",
            "instruction": "pop rdi"
          },
          {
            "addr": "14a0bb488",
            "instruction": "pop rsi"
          },
          {
            "addr": "14a0bb489",
            "instruction": "pop r12"
          },
          {
            "addr": "14a0bb48b",
            "instruction": "pop r13"
          },
          {
            "addr": "14a0bb48d",
            "instruction": "pop r14"
          },
          {
            "addr": "14a0bb48f",
            "instruction": "pop r15"
          },
          {
            "addr": "14a0bb491",
            "instruction": "pop rbp"
          },
          {
            "addr": "14a0bb492",
            "instruction": "retn"
          },
          {
            "addr": "14a0bb4a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB4A0"
          },
          {
            "addr": "14a0bb4a5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb4a6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb4a8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb4aa",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb4ac",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb4ae",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb4af",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb4b0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb4b1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb4b5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb4bc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb4c1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb4c6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb4d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB4D0"
          },
          {
            "addr": "14a0bb4d5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb4d6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb4d8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb4da",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb4dc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb4de",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb4df",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb4e0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb4e1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb4e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb4ec",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb4f1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb4f6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb500",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB500"
          },
          {
            "addr": "14a0bb505",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb506",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb508",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb50a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb50c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb50e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb50f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb510",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb511",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb515",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb51c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb521",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb526",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb530",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB530"
          },
          {
            "addr": "14a0bb535",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb536",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb538",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb53a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb53c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb53e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb53f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb540",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb541",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb545",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb54c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb551",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb556",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb560",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB560"
          },
          {
            "addr": "14a0bb565",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb566",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb568",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb56a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb56c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb56e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb56f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb570",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb571",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb575",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb57c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb581",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb586",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb590",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB590"
          },
          {
            "addr": "14a0bb595",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb596",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb598",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb59a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb59c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb59e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb59f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb5a0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb5a1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb5a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb5ac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb5b1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb5b6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb5c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB5C0"
          },
          {
            "addr": "14a0bb5c5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb5c6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb5c8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb5ca",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb5cc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb5ce",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb5cf",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb5d0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb5d1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb5d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb5dc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb5e1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb5e6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb5f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB5F0"
          },
          {
            "addr": "14a0bb5f5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb5f6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb5f8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb5fa",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb5fc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb5fe",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb5ff",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb600",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb601",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb605",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb60c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb611",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb616",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb620",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB620"
          },
          {
            "addr": "14a0bb625",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb626",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb628",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb62a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb62c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb62e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb62f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb630",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb631",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb635",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb63c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb641",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb646",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb650",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB650"
          },
          {
            "addr": "14a0bb655",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb656",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb658",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb65a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb65c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb65e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb65f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb660",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb661",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb665",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb66c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb671",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb676",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb680",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB680"
          },
          {
            "addr": "14a0bb685",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb686",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb688",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb68a",
            "instruction": "push r13"
          },
          {
            "addr": "14a0bb68c",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb68e",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb68f",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb690",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb691",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb695",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb69c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb6a1",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "14a0bb6a6",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "14a0bb6b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_14A0BB6B0"
          },
          {
            "addr": "14a0bb6b5",
            "instruction": "push rbp"
          },
          {
            "addr": "14a0bb6b6",
            "instruction": "push r15"
          },
          {
            "addr": "14a0bb6b8",
            "instruction": "push r14"
          },
          {
            "addr": "14a0bb6ba",
            "instruction": "push r13"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0xf78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_310",
            "offset": "0xf88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0xf90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0xf98",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0xfa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0xfb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0xfc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0xfc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0xfd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0xfd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0xfe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0xfe8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0xff0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_290",
            "offset": "0x1008",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x1038",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_258",
            "offset": "0x1040",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_257",
            "offset": "0x1041",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_250",
            "offset": "0x1048",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x1058",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x1060",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x1070",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x1078",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x1080",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x1088",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_208",
            "offset": "0x1090",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x1158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0x1168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_120",
            "offset": "0x1178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x1180",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_108",
            "offset": "0x1190",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Src",
            "offset": "0x11a0",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_E8",
            "offset": "0x11b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x11c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x11c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x11d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x11e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x11e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x11f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x11f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x1200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x1208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x1210",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1220",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_5C",
            "offset": "0x123c",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_58",
            "offset": "0x1240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x12a0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x12b0",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 2400
      }
    },
    {
      "addr": "0x14A0B8E40",
      "asm": {
        "name": "sub_14A0B8E40",
        "start_ea": "0x14a0b8e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "14a0bb6bc",
            "instruction": "push r12"
          },
          {
            "addr": "14a0bb6be",
            "instruction": "push rsi"
          },
          {
            "addr": "14a0bb6bf",
            "instruction": "push rdi"
          },
          {
            "addr": "14a0bb6c0",
            "instruction": "push rbx"
          },
          {
            "addr": "14a0bb6c1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "14a0bb6c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14a0bb6cc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "14a0bb6d1",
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
            "offset": "0xf78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_310",
            "offset": "0xf88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_308",
            "offset": "0xf90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_300",
            "offset": "0xf98",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0xfa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0xfb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0xfc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0xfc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0xfd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0xfd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0xfe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0xfe8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0xff0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_290",
            "offset": "0x1008",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_260",
            "offset": "0x1038",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_258",
            "offset": "0x1040",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_257",
            "offset": "0x1041",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_250",
            "offset": "0x1048",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x1058",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_238",
            "offset": "0x1060",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x1070",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x1078",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x1080",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x1088",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_208",
            "offset": "0x1090",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x1158",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_130",
            "offset": "0x1168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_120",
            "offset": "0x1178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x1180",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_108",
            "offset": "0x1190",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Src",
            "offset": "0x11a0",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_E8",
            "offset": "0x11b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x11c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x11c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x11d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x11e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x11e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x11f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x11f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x1200",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x1208",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x1210",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1220",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1230",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1238",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_5C",
            "offset": "0x123c",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_58",
            "offset": "0x1240",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1248",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x1298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x12a0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x12b0",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 8,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
