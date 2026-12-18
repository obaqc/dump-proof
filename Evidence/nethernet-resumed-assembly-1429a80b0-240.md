# NetherNet assembly 0x1429A80B0 offset 240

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
        "addr": "1429a84c7",
        "instruction": "mov rdx, [rbp+130h+var_B8]"
      },
      {
        "addr": "1429a84cb",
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
        "addr": "1429a84d1",
        "instruction": "nop"
      },
      {
        "addr": "1429a84d2",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "1429a84d5",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429a84d8",
        "instruction": "jnz short loc_1429A84E7",
        "refs": [
          {
            "addr": "0x1429a84e7",
            "name": "loc_1429A84E7"
          }
        ]
      },
      {
        "addr": "1429a84da",
        "instruction": "mov rcx, [rbp+130h+var_B8]"
      },
      {
        "addr": "1429a84de",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429a84e3",
        "instruction": "nop"
      },
      {
        "addr": "1429a84e4",
        "instruction": "xor r14d, r14d",
        "label": "loc_1429A84E4"
      },
      {
        "addr": "1429a84e7",
        "instruction": "lea rdx, [r14+rsi]",
        "label": "loc_1429A84E7"
      },
      {
        "addr": "1429a84eb",
        "instruction": "lea rcx, [r14+rsi]"
      },
      {
        "addr": "1429a84ef",
        "instruction": "add rcx, 70h ; 'p'"
      },
      {
        "addr": "1429a84f3",
        "instruction": "lea rax, [rbp+130h+var_B0]"
      },
      {
        "addr": "1429a84fa",
        "instruction": "mov qword ptr [rbp+130h+var_130], rax"
      },
      {
        "addr": "1429a84fe",
        "instruction": "mov [rbp+130h+var_68], r14"
      },
      {
        "addr": "1429a8505",
        "instruction": "mov qword ptr [rbp+130h+var_130+8], r14"
      },
      {
        "addr": "1429a8509",
        "instruction": "mov r14, rdx"
      },
      {
        "addr": "1429a850c",
        "instruction": "mov qword ptr [rbp+130h+var_120], r15"
      },
      {
        "addr": "1429a8510",
        "instruction": "mov qword ptr [rbp+130h+var_120+8], rcx"
      },
      {
        "addr": "1429a8514",
        "instruction": "mov [rbp+130h+Src], rcx"
      },
      {
        "addr": "1429a8518",
        "instruction": "mov qword ptr [rbp+130h+var_110], rcx"
      },
      {
        "addr": "1429a851c",
        "instruction": "mov rcx, rdx",
        "label": "loc_1429A851C"
      },
      {
        "addr": "1429a851f",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "1429a8522",
        "instruction": "call sub_14299F890",
        "refs": [
          {
            "addr": "0x14299f890",
            "name": "sub_14299F890"
          }
        ]
      },
      {
        "addr": "1429a8527",
        "instruction": "nop"
      },
      {
        "addr": "1429a8528",
        "instruction": "mov qword ptr [rbp+130h+var_120+8], r14"
      },
      {
        "addr": "1429a852c",
        "instruction": "mov rbx, qword ptr [rbp+130h+var_B0]"
      },
      {
        "addr": "1429a8533",
        "instruction": "mov rsi, qword ptr [rbp+130h+var_B0+8]"
      },
      {
        "addr": "1429a853a",
        "instruction": "cmp rdi, rsi"
      },
      {
        "addr": "1429a853d",
        "instruction": "jz loc_1429A8791",
        "refs": [
          {
            "addr": "0x1429a8791",
            "name": "loc_1429A8791"
          }
        ]
      },
      {
        "addr": "1429a8543",
        "instruction": "cmp rbx, rdi"
      },
      {
        "addr": "1429a8546",
        "instruction": "jz loc_1429A85D2",
        "refs": [
          {
            "addr": "0x1429a85d2",
            "name": "loc_1429A85D2"
          }
        ]
      },
      {
        "addr": "1429a854c",
        "instruction": "lea rsi, [rbx+20h]"
      },
      {
        "addr": "1429a8550",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "1429a8552",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429a8560",
        "instruction": "mov [rbp+130h+var_60], rdx",
        "label": "loc_1429A8560"
      },
      {
        "addr": "1429a8567",
        "instruction": "mov rax, [rbp+130h+var_68]"
      },
      {
        "addr": "1429a856e",
        "instruction": "movups xmmword ptr [rax+rdx+10h], xmm6"
      },
      {
        "addr": "1429a8573",
        "instruction": "movups xmmword ptr [rax+rdx], xmm6"
      },
      {
        "addr": "1429a8577",
        "instruction": "movups xmm0, xmmword ptr [rbx+rdx]"
      },
      {
        "addr": "1429a857b",
        "instruction": "movups xmm1, xmmword ptr [rbx+rdx+10h]"
      },
      {
        "addr": "1429a8580",
        "instruction": "movups xmmword ptr [rax+rdx+10h], xmm1"
      },
      {
        "addr": "1429a8585",
        "instruction": "movups xmmword ptr [rax+rdx], xmm0"
      },
      {
        "addr": "1429a8589",
        "instruction": "mov qword ptr [rbx+rdx+10h], 0"
      },
      {
        "addr": "1429a8592",
        "instruction": "mov qword ptr [rbx+rdx+18h], 0Fh"
      },
      {
        "addr": "1429a859b",
        "instruction": "mov byte ptr [rbx+rdx], 0"
      },
      {
        "addr": "1429a859f",
        "instruction": "lea rcx, [rax+rdx]"
      },
      {
        "addr": "1429a85a3",
        "instruction": "add rcx, 20h ; ' '"
      },
      {
        "addr": "1429a85a7",
        "instruction": "add rdx, rsi"
      },
      {
        "addr": "1429a85aa",
        "instruction": "call sub_14006F440",
        "label": "loc_1429A85AA",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "1429a85af",
        "instruction": "nop"
      },
      {
        "addr": "1429a85b0",
        "instruction": "mov rcx, [rbp+130h+var_60]"
      },
      {
        "addr": "1429a85b7",
        "instruction": "lea rax, [rbx+rcx]"
      },
      {
        "addr": "1429a85bb",
        "instruction": "add rcx, 70h ; 'p'"
      },
      {
        "addr": "1429a85bf",
        "instruction": "add rax, 70h ; 'p'"
      },
      {
        "addr": "1429a85c3",
        "instruction": "cmp rax, rdi"
      },
      {
        "addr": "1429a85c6",
        "instruction": "mov rdx, rcx"
      },
      {
        "addr": "1429a85c9",
        "instruction": "jnz short loc_1429A8560",
        "refs": [
          {
            "addr": "0x1429a8560",
            "name": "loc_1429A8560"
          }
        ]
      },
      {
        "addr": "1429a85cb",
        "instruction": "mov rsi, qword ptr [rbp+130h+var_B0+8]"
      },
      {
        "addr": "1429a85d2",
        "instruction": "mov rax, [rbp+130h+var_68]",
        "label": "loc_1429A85D2"
      },
      {
        "addr": "1429a85d9",
        "instruction": "mov qword ptr [rbp+130h+var_120+8], rax"
      },
      {
        "addr": "1429a85dd",
        "instruction": "cmp rdi, rsi"
      },
      {
        "addr": "1429a85e0",
        "instruction": "jz loc_1429A866E",
        "refs": [
          {
            "addr": "0x1429a866e",
            "name": "loc_1429A866E"
          }
        ]
      },
      {
        "addr": "1429a85e6",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "1429a85e8",
        "instruction": "mov [rbp+130h+var_78], r14"
      },
      {
        "addr": "1429a85ef",
        "instruction": "nop"
      },
      {
        "addr": "1429a85f0",
        "instruction": "mov [rbp+130h+var_60], rdx",
        "label": "loc_1429A85F0"
      },
      {
        "addr": "1429a85f7",
        "instruction": "movups xmmword ptr [r14+rdx+80h], xmm6"
      },
      {
        "addr": "1429a8600",
        "instruction": "movups xmmword ptr [r14+rdx+70h], xmm6"
      },
      {
        "addr": "1429a8606",
        "instruction": "movups xmm0, xmmword ptr [rdi+rdx]"
      },
      {
        "addr": "1429a860a",
        "instruction": "movups xmm1, xmmword ptr [rdi+rdx+10h]"
      },
      {
        "addr": "1429a860f",
        "instruction": "movups xmmword ptr [r14+rdx+80h], xmm1"
      },
      {
        "addr": "1429a8618",
        "instruction": "movups xmmword ptr [r14+rdx+70h], xmm0"
      },
      {
        "addr": "1429a861e",
        "instruction": "mov qword ptr [rdi+rdx+10h], 0"
      },
      {
        "addr": "1429a8627",
        "instruction": "mov qword ptr [rdi+rdx+18h], 0Fh"
      },
      {
        "addr": "1429a8630",
        "instruction": "mov byte ptr [rdi+rdx], 0"
      },
      {
        "addr": "1429a8634",
        "instruction": "lea rcx, [r14+rdx]"
      },
      {
        "addr": "1429a8638",
        "instruction": "add rcx, 90h"
      },
      {
        "addr": "1429a863f",
        "instruction": "add rdx, rdi"
      },
      {
        "addr": "1429a8642",
        "instruction": "add rdx, 20h ; ' '"
      },
      {
        "addr": "1429a8646",
        "instruction": "call sub_14006F440",
        "label": "loc_1429A8646",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "1429a864b",
        "instruction": "nop"
      },
      {
        "addr": "1429a864c",
        "instruction": "mov rcx, [rbp+130h+var_60]"
      },
      {
        "addr": "1429a8653",
        "instruction": "lea rax, [rdi+rcx]"
      },
      {
        "addr": "1429a8657",
        "instruction": "add rcx, 70h ; 'p'"
      },
      {
        "addr": "1429a865b",
        "instruction": "add rax, 70h ; 'p'"
      },
      {
        "addr": "1429a865f",
        "instruction": "cmp rax, rsi"
      },
      {
        "addr": "1429a8662",
        "instruction": "mov r14, [rbp+130h+var_78]"
      },
      {
        "addr": "1429a8669",
        "instruction": "mov rdx, rcx"
      },
      {
        "addr": "1429a866c",
        "instruction": "jnz short loc_1429A85F0",
        "refs": [
          {
            "addr": "0x1429a85f0",
            "name": "loc_1429A85F0"
          }
        ]
      },
      {
        "addr": "1429a866e",
        "instruction": "mov rbx, qword ptr [rbp+130h+var_B0]",
        "label": "loc_1429A866E"
      },
      {
        "addr": "1429a8675",
        "instruction": "mov qword ptr [rbp+130h+var_130+8], 0",
        "label": "loc_1429A8675"
      },
      {
        "addr": "1429a867d",
        "instruction": "test rbx, rbx"
      },
      {
        "addr": "1429a8680",
        "instruction": "jz short loc_1429A86DF",
        "refs": [
          {
            "addr": "0x1429a86df",
            "name": "loc_1429A86DF"
          }
        ]
      },
      {
        "addr": "1429a8682",
        "instruction": "mov rsi, qword ptr [rbp+130h+var_B0+8]"
      },
      {
        "addr": "1429a8689",
        "instruction": "cmp rbx, rsi"
      },
      {
        "addr": "1429a868c",
        "instruction": "jz short loc_1429A86A8",
        "refs": [
          {
            "addr": "0x1429a86a8",
            "name": "loc_1429A86A8"
          }
        ]
      },
      {
        "addr": "1429a868e",
        "instruction": "xchg ax, ax"
      },
      {
        "addr": "1429a8690",
        "instruction": "mov rcx, rbx",
        "label": "loc_1429A8690"
      },
      {
        "addr": "1429a8693",
        "instruction": "call sub_14020EFF0",
        "refs": [
          {
            "addr": "0x14020eff0",
            "name": "sub_14020EFF0"
          }
        ]
      },
      {
        "addr": "1429a8698",
        "instruction": "add rbx, 70h ; 'p'"
      },
      {
        "addr": "1429a869c",
        "instruction": "cmp rbx, rsi"
      },
      {
        "addr": "1429a869f",
        "instruction": "jnz short loc_1429A8690",
        "refs": [
          {
            "addr": "0x1429a8690",
            "name": "loc_1429A8690"
          }
        ]
      },
      {
        "addr": "1429a86a1",
        "instruction": "mov rbx, qword ptr [rbp+130h+var_B0]"
      },
      {
        "addr": "1429a86a8",
        "instruction": "mov rdx, qword ptr [rbp+130h+var_A0]",
        "label": "loc_1429A86A8"
      },
      {
        "addr": "1429a86af",
        "instruction": "sub rdx, rbx"
      },
      {
        "addr": "1429a86b2",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429a86b9",
        "instruction": "jb short loc_1429A86D7",
        "refs": [
          {
            "addr": "0x1429a86d7",
            "name": "loc_1429A86D7"
          }
        ]
      },
      {
        "addr": "1429a86bb",
        "instruction": "mov rax, [rbx-8]"
      },
      {
        "addr": "1429a86bf",
        "instruction": "add rbx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429a86c3",
        "instruction": "sub rbx, rax"
      },
      {
        "addr": "1429a86c6",
        "instruction": "cmp rbx, 20h ; ' '"
      },
      {
        "addr": "1429a86ca",
        "instruction": "jnb loc_1429A8A22",
        "refs": [
          {
            "addr": "0x1429a8a22",
            "name": "loc_1429A8A22"
          }
        ]
      },
      {
        "addr": "1429a86d0",
        "instruction": "add rdx, 27h ; '''"
      },
      {
        "addr": "1429a86d4",
        "instruction": "mov rbx, rax"
      },
      {
        "addr": "1429a86d7",
        "instruction": "mov rcx, rbx",
        "label": "loc_1429A86D7"
      },
      {
        "addr": "1429a86da",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429a86df",
        "instruction": "mov rcx, [rbp+130h+var_68]",
        "label": "loc_1429A86DF"
      },
      {
        "addr": "1429a86e6",
        "instruction": "mov qword ptr [rbp+130h+var_B0], rcx"
      },
      {
        "addr": "1429a86ed",
        "instruction": "imul rax, [rbp+130h+var_148], 70h ; 'p'"
      },
      {
        "addr": "1429a86f2",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "1429a86f5",
        "instruction": "mov qword ptr [rbp+130h+var_B0+8], rax"
      },
      {
        "addr": "1429a86fc",
        "instruction": "mov rax, [rbp+130h+var_B8]"
      },
      {
        "addr": "1429a8700",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "1429a8703",
        "instruction": "mov qword ptr [rbp+130h+var_A0], rax"
      },
      {
        "addr": "1429a870a",
        "instruction": "mov rax, [r12+0F8h]",
        "label": "loc_1429A870A"
      },
      {
        "addr": "1429a8712",
        "instruction": "add rax, rax"
      },
      {
        "addr": "1429a8715",
        "instruction": "cmp rax, 1F4h"
      },
      {
        "addr": "1429a871b",
        "instruction": "mov ecx, 1F4h"
      },
      {
        "addr": "1429a8720",
        "instruction": "cmovge rax, rcx"
      },
      {
        "addr": "1429a8724",
        "instruction": "mov [r12+0F8h], rax"
      },
      {
        "addr": "1429a872c",
        "instruction": "imul rax, 0F4240h"
      },
      {
        "addr": "1429a8733",
        "instruction": "add rax, [rbp+130h+var_C0]"
      },
      {
        "addr": "1429a8737",
        "instruction": "mov [r12+0F0h], rax"
      },
      {
        "addr": "1429a873f",
        "instruction": "mov rax, [r12+10h]",
        "label": "loc_1429A873F"
      },
      {
        "addr": "1429a8744",
        "instruction": "cmp byte ptr [rax+19h], 0"
      },
      {
        "addr": "1429a8748",
        "instruction": "jz short loc_1429A8780",
        "refs": [
          {
            "addr": "0x1429a8780",
            "name": "loc_1429A8780"
          }
        ]
      },
      {
        "addr": "1429a874a",
        "instruction": "nop word ptr [rax+rax+00h]"
      },
      {
        "addr": "1429a8750",
        "instruction": "mov rdi, [r12+8]",
        "label": "loc_1429A8750"
      },
      {
        "addr": "1429a8755",
        "instruction": "cmp byte ptr [rdi+19h], 0"
      },
      {
        "addr": "1429a8759",
        "instruction": "jnz loc_1429A8215",
        "refs": [
          {
            "addr": "0x1429a8215",
            "name": "loc_1429A8215"
          }
        ]
      },
      {
        "addr": "1429a875f",
        "instruction": "mov rax, r12"
      },
      {
        "addr": "1429a8762",
        "instruction": "mov r12, rdi"
      },
      {
        "addr": "1429a8765",
        "instruction": "cmp rax, [rdi+10h]"
      },
      {
        "addr": "1429a8769",
        "instruction": "jz short loc_1429A8750",
        "refs": [
          {
            "addr": "0x1429a8750",
            "name": "loc_1429A8750"
          }
        ]
      },
      {
        "addr": "1429a876b",
        "instruction": "mov rdi, r12"
      },
      {
        "addr": "1429a876e",
        "instruction": "jmp loc_1429A8215",
        "refs": [
          {
            "addr": "0x1429a8215",
            "name": "loc_1429A8215"
          }
        ]
      },
      {
        "addr": "1429a8780",
        "instruction": "mov rdi, rax",
        "label": "loc_1429A8780"
      },
      {
        "addr": "1429a8783",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "1429a8786",
        "instruction": "cmp byte ptr [rax+19h], 0"
      },
      {
        "addr": "1429a878a",
        "instruction": "jz short loc_1429A8780",
        "refs": [
          {
            "addr": "0x1429a8780",
            "name": "loc_1429A8780"
          }
        ]
      },
      {
        "addr": "1429a878c",
        "instruction": "jmp loc_1429A8215",
        "refs": [
          {
            "addr": "0x1429a8215",
            "name": "loc_1429A8215"
          }
        ]
      },
      {
        "addr": "1429a8791",
        "instruction": "cmp rbx, rdi",
        "label": "loc_1429A8791"
      },
      {
        "addr": "1429a8794",
        "instruction": "jz loc_1429A8675",
        "refs": [
          {
            "addr": "0x1429a8675",
            "name": "loc_1429A8675"
          }
        ]
      },
      {
        "addr": "1429a879a",
        "instruction": "xor eax, eax"
      },
      {
        "addr": "1429a879c",
        "instruction": "mov rsi, [rbp+130h+var_68]"
      },
      {
        "addr": "1429a87a3",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429a87b0",
        "instruction": "movups xmmword ptr [rsi+10h], xmm6",
        "label": "loc_1429A87B0"
      },
      {
        "addr": "1429a87b4",
        "instruction": "movups xmmword ptr [rsi], xmm6"
      },
      {
        "addr": "1429a87b7",
        "instruction": "cmp qword ptr [rbx+18h], 10h"
      },
      {
        "addr": "1429a87bc",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1429a87bf",
        "instruction": "jb short loc_1429A87C4",
        "refs": [
          {
            "addr": "0x1429a87c4",
            "name": "loc_1429A87C4"
          }
        ]
      },
      {
        "addr": "1429a87c1",
        "instruction": "mov rcx, [rbx]"
      },
      {
        "addr": "1429a87c4",
        "instruction": "mov r15, [rbx+10h]",
        "label": "loc_1429A87C4"
      },
      {
        "addr": "1429a87c8",
        "instruction": "test r15, r15"
      },
      {
        "addr": "1429a87cb",
        "instruction": "mov [rbp+130h+var_78], rax"
      },
      {
        "addr": "1429a87d2",
        "instruction": "mov [rbp+130h+var_60], rsi"
      },
      {
        "addr": "1429a87d9",
        "instruction": "js loc_1429A8B73",
        "refs": [
          {
            "addr": "0x1429a8b73",
            "name": "loc_1429A8B73"
          }
        ]
      },
      {
        "addr": "1429a87df",
        "instruction": "cmp r15, 0Fh"
      },
      {
        "addr": "1429a87e3",
        "instruction": "ja short loc_1429A8800",
        "refs": [
          {
            "addr": "0x1429a8800",
            "name": "loc_1429A8800"
          }
        ]
      },
      {
        "addr": "1429a87e5",
        "instruction": "mov [rsi+10h], r15"
      },
      {
        "addr": "1429a87e9",
        "instruction": "mov qword ptr [rsi+18h], 0Fh"
      },
      {
        "addr": "1429a87f1",
        "instruction": "movups xmm0, xmmword ptr [rcx]"
      },
      {
        "addr": "1429a87f4",
        "instruction": "movups xmmword ptr [rsi], xmm0"
      },
      {
        "addr": "1429a87f7",
        "instruction": "jmp loc_1429A889E",
        "refs": [
          {
            "addr": "0x1429a889e",
            "name": "loc_1429A889E"
          }
        ]
      },
      {
        "addr": "1429a8800",
        "instruction": "mov [rbp+130h+Src], rcx",
        "label": "loc_1429A8800"
      },
      {
        "addr": "1429a8804",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "1429a8807",
        "instruction": "or rdx, 0Fh"
      },
      {
        "addr": "1429a880b",
        "instruction": "cmp rdx, 17h"
      },
      {
        "addr": "1429a880f",
        "instruction": "mov r13d, 16h"
      },
      {
        "addr": "1429a8815",
        "instruction": "cmovnb r13, rdx"
      },
      {
        "addr": "1429a8819",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429a8820",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a8823",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429a8827",
        "instruction": "cmp rdx, 0FFFh"
      },
      {
        "addr": "1429a882e",
        "instruction": "jb short loc_1429A8860",
        "refs": [
          {
            "addr": "0x1429a8860",
            "name": "loc_1429A8860"
          }
        ]
      },
      {
        "addr": "1429a8830",
        "instruction": "lea rsi, [r13+28h]"
      },
      {
        "addr": "1429a8834",
        "instruction": "mov rdx, rsi",
        "label": "loc_1429A8834"
      },
      {
        "addr": "1429a8837",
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
        "addr": "1429a883d",
        "instruction": "nop"
      },
      {
        "addr": "1429a883e",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "1429a8841",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429a8844",
        "instruction": "jz loc_1429A88D7",
        "refs": [
          {
            "addr": "0x1429a88d7",
            "name": "loc_1429A88D7"
          }
        ]
      },
      {
        "addr": "1429a884a",
        "instruction": "mov rax, r14",
        "label": "loc_1429A884A"
      },
      {
        "addr": "1429a884d",
        "instruction": "add r14, 27h ; '''"
      },
      {
        "addr": "1429a8851",
        "instruction": "and r14, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "1429a8855",
        "instruction": "mov [r14-8], rax"
      },
      {
        "addr": "1429a8859",
        "instruction": "jmp short loc_1429A887A",
        "refs": [
          {
            "addr": "0x1429a887a",
            "name": "loc_1429A887A"
          }
        ]
      },
      {
        "addr": "1429a8860",
        "instruction": "lea rsi, [r13+1]",
        "label": "loc_1429A8860"
      },
      {
        "addr": "1429a8864",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "1429a8867",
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
        "addr": "1429a886d",
        "instruction": "nop"
      },
      {
        "addr": "1429a886e",
        "instruction": "mov r14, rax",
        "label": "loc_1429A886E"
      },
      {
        "addr": "1429a8871",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429a8874",
        "instruction": "jz loc_1429A8B6A",
        "refs": [
          {
            "addr": "0x1429a8b6a",
            "name": "loc_1429A8B6A"
          }
        ]
      },
      {
        "addr": "1429a887a",
        "instruction": "mov rsi, [rbp+130h+var_60]",
        "label": "loc_1429A887A"
      },
      {
        "addr": "1429a8881",
        "instruction": "mov [rsi], r14"
      },
      {
        "addr": "1429a8884",
        "instruction": "mov [rsi+10h], r15"
      },
      {
        "addr": "1429a8888",
        "instruction": "mov [rsi+18h], r13"
      },
      {
        "addr": "1429a888c",
        "instruction": "inc r15"
      },
      {
        "addr": "1429a888f",
        "instruction": "mov rcx, r14; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429a8892",
        "instruction": "mov rdx, [rbp+130h+Src]; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429a8896",
        "instruction": "mov r8, r15; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "1429a8899",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "1429a889e",
        "instruction": "lea rcx, [rsi+20h]",
        "label": "loc_1429A889E"
      },
      {
        "addr": "1429a88a2",
        "instruction": "lea rdx, [rbx+20h]"
      },
      {
        "addr": "1429a88a6",
        "instruction": "call sub_14006F440",
        "label": "loc_1429A88A6",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "1429a88ab",
        "instruction": "nop"
      },
      {
        "addr": "1429a88ac",
        "instruction": "mov rcx, [rbp+130h+var_60]"
      },
      {
        "addr": "1429a88b3",
        "instruction": "add rcx, 70h ; 'p'"
      },
      {
        "addr": "1429a88b7",
        "instruction": "add rbx, 70h ; 'p'"
      },
      {
        "addr": "1429a88bb",
        "instruction": "mov rax, [rbp+130h+var_78]"
      },
      {
        "addr": "1429a88c2",
        "instruction": "add rax, 70h ; 'p'"
      },
      {
        "addr": "1429a88c6",
        "instruction": "cmp rbx, rdi"
      },
      {
        "addr": "1429a88c9",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "1429a88cc",
        "instruction": "jnz loc_1429A87B0",
        "refs": [
          {
            "addr": "0x1429a87b0",
            "name": "loc_1429A87B0"
          }
        ]
      },
      {
        "addr": "1429a88d2",
        "instruction": "jmp loc_1429A866E",
        "refs": [
          {
            "addr": "0x1429a866e",
            "name": "loc_1429A866E"
          }
        ]
      },
      {
        "addr": "1429a88d7",
        "instruction": "mov rcx, rsi",
        "label": "loc_1429A88D7"
      },
      {
        "addr": "1429a88da",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429a88df",
        "instruction": "nop"
      },
      {
        "addr": "1429a88e0",
        "instruction": "jmp loc_1429A884A",
        "refs": [
          {
            "addr": "0x1429a884a",
            "name": "loc_1429A884A"
          }
        ]
      },
      {
        "addr": "1429a88e5",
        "instruction": "mov rcx, r13",
        "label": "loc_1429A88E5"
      },
      {
        "addr": "1429a88e8",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429a88ed",
        "instruction": "nop"
      },
      {
        "addr": "1429a88ee",
        "instruction": "jmp loc_1429A84A8",
        "refs": [
          {
            "addr": "0x1429a84a8",
            "name": "loc_1429A84A8"
          }
        ]
      },
      {
        "addr": "1429a88f3",
        "instruction": "mov r12, qword ptr [rbp+130h+var_B0]",
        "label": "loc_1429A88F3"
      },
      {
        "addr": "1429a88fa",
        "instruction": "mov r13, qword ptr [rbp+130h+var_B0+8]"
      },
      {
        "addr": "1429a8901",
        "instruction": "mov rax, [rbp+130h+var_70]"
      },
      {
        "addr": "1429a8908",
        "instruction": "lea rdi, [rax+278h]"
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
    "next": 480
  }
}
```
