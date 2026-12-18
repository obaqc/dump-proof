# NetherNet assembly 0x1429A6370 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x1429A6370",
  "asm": {
    "name": "sub_1429A6370",
    "start_ea": "0x1429a6370",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429a6370",
        "instruction": "push rbp",
        "label": "sub_1429A6370"
      },
      {
        "addr": "1429a6371",
        "instruction": "push r15"
      },
      {
        "addr": "1429a6373",
        "instruction": "push r14"
      },
      {
        "addr": "1429a6375",
        "instruction": "push r13"
      },
      {
        "addr": "1429a6377",
        "instruction": "push r12"
      },
      {
        "addr": "1429a6379",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a637a",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a637b",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a637c",
        "instruction": "sub rsp, 308h"
      },
      {
        "addr": "1429a6383",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "1429a638b",
        "instruction": "movaps [rbp+2C0h+var_50], xmm6"
      },
      {
        "addr": "1429a6392",
        "instruction": "mov [rbp+2C0h+var_58], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "1429a639d",
        "instruction": "mov rbx, [r8+8]"
      },
      {
        "addr": "1429a63a1",
        "instruction": "cmp rbx, 14h"
      },
      {
        "addr": "1429a63a5",
        "instruction": "jb loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
          }
        ]
      },
      {
        "addr": "1429a63ab",
        "instruction": "mov r13, [r8]"
      },
      {
        "addr": "1429a63ae",
        "instruction": "movzx eax, word ptr [r13+0]"
      },
      {
        "addr": "1429a63b3",
        "instruction": "cmp rbx, rax"
      },
      {
        "addr": "1429a63b6",
        "instruction": "jb loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
          }
        ]
      },
      {
        "addr": "1429a63bc",
        "instruction": "mov rsi, [rcx]"
      },
      {
        "addr": "1429a63bf",
        "instruction": "mov rax, [r13+0Ch]"
      },
      {
        "addr": "1429a63c3",
        "instruction": "cmp rax, 2"
      },
      {
        "addr": "1429a63c7",
        "instruction": "jb short loc_1429A642A",
        "refs": [
          {
            "addr": "0x1429a642a",
            "name": "loc_1429A642A"
          }
        ]
      },
      {
        "addr": "1429a63c9",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0], rax"
      },
      {
        "addr": "1429a63d0",
        "instruction": "mov qword ptr [rbp+2C0h+var_1E0], 4"
      },
      {
        "addr": "1429a63db",
        "instruction": "lea rax, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a63e2",
        "instruction": "mov qword ptr [rbp+2C0h+var_1E0+8], rax"
      },
      {
        "addr": "1429a63e9",
        "instruction": "lea rax, aLanRejectingUn; \"[LAN] rejecting unsupported protocol ve\"...",
        "refs": [
          {
            "addr": "0x1507dd6e8",
            "name": "aLanRejectingUn",
            "string": "[LAN] rejecting unsupported protocol version {}"
          }
        ]
      },
      {
        "addr": "1429a63f0",
        "instruction": "mov [rbp+2C0h+var_218], rax"
      },
      {
        "addr": "1429a63f7",
        "instruction": "mov [rbp+2C0h+var_210], 2Fh ; '/'"
      },
      {
        "addr": "1429a6402",
        "instruction": "mov rax, [rsi]",
        "label": "loc_1429A6402"
      },
      {
        "addr": "1429a6405",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429a6409",
        "instruction": "lea r8, [rbp+2C0h+var_218]"
      },
      {
        "addr": "1429a6410",
        "instruction": "lea r9, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a6417",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429a641a",
        "instruction": "mov edx, 3"
      },
      {
        "addr": "1429a641f",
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
        "addr": "1429a6425",
        "instruction": "jmp loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
          }
        ]
      },
      {
        "addr": "1429a642a",
        "instruction": "movzx eax, word ptr [r13+2]",
        "label": "loc_1429A642A"
      },
      {
        "addr": "1429a642f",
        "instruction": "cmp rax, 4; switch 5 cases",
        "comments": [
          "switch 5 cases"
        ]
      },
      {
        "addr": "1429a6433",
        "instruction": "ja def_1429A644B; jumptable 00000001429A644B default case",
        "refs": [
          {
            "addr": "0x1429a688d",
            "name": "def_1429A644B"
          }
        ]
      },
      {
        "addr": "1429a6439",
        "instruction": "mov rdi, [r8+20h]"
      },
      {
        "addr": "1429a643d",
        "instruction": "lea rcx, jpt_1429A644B",
        "refs": [
          {
            "addr": "0x1503b4a74",
            "name": "jpt_1429A644B"
          }
        ]
      },
      {
        "addr": "1429a6444",
        "instruction": "movsxd rax, ds:(jpt_1429A644B - 1503B4A74h)[rcx+rax*4]",
        "refs": [
          {
            "addr": "0x1503b4a74",
            "name": "jpt_1429A644B"
          }
        ]
      },
      {
        "addr": "1429a6448",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "1429a644b",
        "instruction": "jmp rax; switch jump",
        "comments": [
          "switch jump"
        ],
        "refs": [
          {
            "addr": "0x1429a644d",
            "name": "loc_1429A644D"
          },
          {
            "addr": "0x1429a647d",
            "name": "loc_1429A647D"
          },
          {
            "addr": "0x1429a65fa",
            "name": "loc_1429A65FA"
          },
          {
            "addr": "0x1429a66bc",
            "name": "loc_1429A66BC"
          }
        ]
      },
      {
        "addr": "1429a644d",
        "instruction": "call _Query_perf_frequency; jumptable 00000001429A644B cases 3,4",
        "label": "loc_1429A644D",
        "comments": [
          "jumptable 00000001429A644B cases 3,4"
        ],
        "refs": [
          {
            "addr": "0x1500ca9b0",
            "name": "_Query_perf_frequency"
          }
        ]
      },
      {
        "addr": "1429a6452",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "1429a6455",
        "instruction": "call _Query_perf_counter",
        "refs": [
          {
            "addr": "0x1500ca9c0",
            "name": "_Query_perf_counter"
          }
        ]
      },
      {
        "addr": "1429a645a",
        "instruction": "cmp r14, 16E3600h"
      },
      {
        "addr": "1429a6461",
        "instruction": "jz loc_1429A68C4",
        "refs": [
          {
            "addr": "0x1429a68c4",
            "name": "loc_1429A68C4"
          }
        ]
      },
      {
        "addr": "1429a6467",
        "instruction": "cmp r14, 989680h"
      },
      {
        "addr": "1429a646e",
        "instruction": "jnz loc_1429A691F",
        "refs": [
          {
            "addr": "0x1429a691f",
            "name": "loc_1429A691F"
          }
        ]
      },
      {
        "addr": "1429a6474",
        "instruction": "imul rax, 64h ; 'd'"
      },
      {
        "addr": "1429a6478",
        "instruction": "jmp loc_1429A6960",
        "refs": [
          {
            "addr": "0x1429a6960",
            "name": "loc_1429A6960"
          }
        ]
      },
      {
        "addr": "1429a647d",
        "instruction": "cmp rbx, 20h ; ' '; jumptable 00000001429A644B case 2",
        "label": "loc_1429A647D",
        "comments": [
          "jumptable 00000001429A644B case 2"
        ]
      },
      {
        "addr": "1429a6481",
        "instruction": "jb loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
          }
        ]
      },
      {
        "addr": "1429a6487",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429a648a",
        "instruction": "movups [rbp+2C0h+var_B0], xmm0"
      },
      {
        "addr": "1429a6491",
        "instruction": "mov qword ptr [rbp+2C0h+var_A0], 0"
      },
      {
        "addr": "1429a649c",
        "instruction": "mov qword ptr [rbp+2C0h+var_A0+8], 0Fh"
      },
      {
        "addr": "1429a64a7",
        "instruction": "movups [rbp+2C0h+var_90], xmm0"
      },
      {
        "addr": "1429a64ae",
        "instruction": "mov [rbp+2C0h+var_80], 0"
      },
      {
        "addr": "1429a64b9",
        "instruction": "mov rax, [r13+4]"
      },
      {
        "addr": "1429a64bd",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0], rax"
      },
      {
        "addr": "1429a64c4",
        "instruction": "mov byte ptr [rbp+2C0h+var_D0], 1"
      },
      {
        "addr": "1429a64cb",
        "instruction": "mov rax, [r13+14h]"
      },
      {
        "addr": "1429a64cf",
        "instruction": "mov qword ptr [rbp+2C0h+var_D0+8], rax"
      },
      {
        "addr": "1429a64d6",
        "instruction": "mov byte ptr [rbp+2C0h+var_C0+8], 1"
      },
      {
        "addr": "1429a64dd",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]; void *",
        "label": "loc_1429A64DD",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429a64e4",
        "instruction": "mov rcx, rdi; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429a64e7",
        "instruction": "call sub_14006FCF0",
        "refs": [
          {
            "addr": "0x14006fcf0",
            "name": "sub_14006FCF0"
          }
        ]
      },
      {
        "addr": "1429a64ec",
        "instruction": "nop"
      },
      {
        "addr": "1429a64ed",
        "instruction": "lea r14, [rbp+2C0h+var_B0]"
      },
      {
        "addr": "1429a64f4",
        "instruction": "lea r15, [rbp+2C0h+var_90]"
      },
      {
        "addr": "1429a64fb",
        "instruction": "lea r12, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a6502",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "1429a6505",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "1429a6508",
        "instruction": "call sub_1408B1D90",
        "refs": [
          {
            "addr": "0x1408b1d90",
            "name": "sub_1408B1D90"
          }
        ]
      },
      {
        "addr": "1429a650d",
        "instruction": "mov rcx, r12"
      },
      {
        "addr": "1429a6510",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a6515",
        "instruction": "add rbx, r13"
      },
      {
        "addr": "1429a6518",
        "instruction": "lea rdx, [r13+20h]"
      },
      {
        "addr": "1429a651c",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "1429a651f",
        "instruction": "mov r8, rbx"
      },
      {
        "addr": "1429a6522",
        "instruction": "call sub_142968AF0",
        "refs": [
          {
            "addr": "0x142968af0",
            "name": "sub_142968AF0"
          }
        ]
      },
      {
        "addr": "1429a6527",
        "instruction": "nop"
      },
      {
        "addr": "1429a6528",
        "instruction": "lea rcx, [rsi+1F8h]"
      },
      {
        "addr": "1429a652f",
        "instruction": "movups xmm0, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a6536",
        "instruction": "movups xmm1, [rbp+2C0h+var_D0]"
      },
      {
        "addr": "1429a653d",
        "instruction": "movups xmm2, [rbp+2C0h+var_C0]"
      },
      {
        "addr": "1429a6544",
        "instruction": "movups xmm3, [rbp+2C0h+var_90]"
      },
      {
        "addr": "1429a654b",
        "instruction": "movaps [rbp+2C0h+var_1C0], xmm2"
      },
      {
        "addr": "1429a6552",
        "instruction": "movaps [rbp+2C0h+var_1D0], xmm1"
      },
      {
        "addr": "1429a6559",
        "instruction": "movaps [rbp+2C0h+var_1E0], xmm0"
      },
      {
        "addr": "1429a6560",
        "instruction": "movups xmm0, xmmword ptr [r14]"
      },
      {
        "addr": "1429a6564",
        "instruction": "movups xmm1, xmmword ptr [r14+10h]"
      },
      {
        "addr": "1429a6569",
        "instruction": "movaps [rbp+2C0h+var_1B0], xmm0"
      },
      {
        "addr": "1429a6570",
        "instruction": "movaps [rbp+2C0h+var_1A0], xmm1"
      },
      {
        "addr": "1429a6577",
        "instruction": "mov qword ptr [rbp+2C0h+var_A0], 0"
      },
      {
        "addr": "1429a6582",
        "instruction": "mov qword ptr [rbp+2C0h+var_A0+8], 0Fh"
      },
      {
        "addr": "1429a658d",
        "instruction": "mov byte ptr [rbp+2C0h+var_B0], 0"
      },
      {
        "addr": "1429a6594",
        "instruction": "mov rax, [rbp+2C0h+var_80]"
      },
      {
        "addr": "1429a659b",
        "instruction": "mov [rbp+2C0h+var_80], 0"
      },
      {
        "addr": "1429a65a6",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429a65a9",
        "instruction": "movups [rbp+2C0h+var_90], xmm0"
      },
      {
        "addr": "1429a65b0",
        "instruction": "movaps [rbp+2C0h+var_190], xmm3"
      },
      {
        "addr": "1429a65b7",
        "instruction": "mov [rbp+2C0h+var_180], rax"
      },
      {
        "addr": "1429a65be",
        "instruction": "mov [rbp+2C0h+var_178], 1"
      },
      {
        "addr": "1429a65c5",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]",
        "label": "loc_1429A65C5"
      },
      {
        "addr": "1429a65cc",
        "instruction": "call sub_1409151A0",
        "refs": [
          {
            "addr": "0x1409151a0",
            "name": "sub_1409151A0"
          }
        ]
      },
      {
        "addr": "1429a65d1",
        "instruction": "nop"
      },
      {
        "addr": "1429a65d2",
        "instruction": "movsx rcx, [rbp+2C0h+var_178]"
      },
      {
        "addr": "1429a65da",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429a65dd",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a65e4",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "1429a65e9",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a65f0",
        "instruction": "call sub_142968D50",
        "refs": [
          {
            "addr": "0x142968d50",
            "name": "sub_142968D50"
          }
        ]
      },
      {
        "addr": "1429a65f5",
        "instruction": "jmp loc_1429A67B5",
        "refs": [
          {
            "addr": "0x1429a67b5",
            "name": "loc_1429A67B5"
          }
        ]
      },
      {
        "addr": "1429a65fa",
        "instruction": "mov qword ptr [rbp+2C0h+var_D0+8], 0; jumptable 00000001429A644B case 0",
        "label": "loc_1429A65FA",
        "comments": [
          "jumptable 00000001429A644B case 0"
        ]
      },
      {
        "addr": "1429a6605",
        "instruction": "mov rax, [r13+4]"
      },
      {
        "addr": "1429a6609",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0], rax"
      },
      {
        "addr": "1429a6610",
        "instruction": "mov byte ptr [rbp+2C0h+var_D0], 1"
      },
      {
        "addr": "1429a6617",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429a661e",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a6621",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429a6625",
        "instruction": "mov edx, 50h ; 'P'",
        "label": "loc_1429A6625"
      },
      {
        "addr": "1429a662a",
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
        "addr": "1429a6630",
        "instruction": "nop"
      },
      {
        "addr": "1429a6631",
        "instruction": "mov rbx, rax"
      },
      {
        "addr": "1429a6634",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429a6637",
        "instruction": "jz loc_1429A7822",
        "refs": [
          {
            "addr": "0x1429a7822",
            "name": "loc_1429A7822"
          }
        ]
      },
      {
        "addr": "1429a663d",
        "instruction": "mov rcx, rbx",
        "label": "loc_1429A663D"
      },
      {
        "addr": "1429a6640",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "1429a6643",
        "instruction": "mov [rbp+2C0h+var_60], rbx"
      },
      {
        "addr": "1429a664a",
        "instruction": "call sub_14006F440",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "1429a664f",
        "instruction": "nop"
      },
      {
        "addr": "1429a6650",
        "instruction": "lea rcx, [rsi+1F8h]"
      },
      {
        "addr": "1429a6657",
        "instruction": "mov rax, qword ptr [rbp+2C0h+var_D0]"
      },
      {
        "addr": "1429a665e",
        "instruction": "mov qword ptr [rbp+2C0h+var_1D0], rax"
      },
      {
        "addr": "1429a6665",
        "instruction": "movups xmm0, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a666c",
        "instruction": "movaps [rbp+2C0h+var_1E0], xmm0"
      },
      {
        "addr": "1429a6673",
        "instruction": "mov qword ptr [rbp+2C0h+var_D0+8], 0"
      },
      {
        "addr": "1429a667e",
        "instruction": "mov rax, [rbp+2C0h+var_60]"
      },
      {
        "addr": "1429a6685",
        "instruction": "mov qword ptr [rbp+2C0h+var_1D0+8], rax"
      },
      {
        "addr": "1429a668c",
        "instruction": "mov [rbp+2C0h+var_178], 3"
      },
      {
        "addr": "1429a6693",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]",
        "label": "loc_1429A6693"
      },
      {
        "addr": "1429a669a",
        "instruction": "call sub_1409151A0",
        "refs": [
          {
            "addr": "0x1409151a0",
            "name": "sub_1409151A0"
          }
        ]
      },
      {
        "addr": "1429a669f",
        "instruction": "nop"
      },
      {
        "addr": "1429a66a0",
        "instruction": "movsx rcx, [rbp+2C0h+var_178]"
      },
      {
        "addr": "1429a66a8",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429a66ab",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a66b2",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "1429a66b7",
        "instruction": "jmp loc_1429A67B5",
        "refs": [
          {
            "addr": "0x1429a67b5",
            "name": "loc_1429A67B5"
          }
        ]
      },
      {
        "addr": "1429a66bc",
        "instruction": "cmp rbx, 18h; jumptable 00000001429A644B case 1",
        "label": "loc_1429A66BC",
        "comments": [
          "jumptable 00000001429A644B case 1"
        ]
      },
      {
        "addr": "1429a66c0",
        "instruction": "jb loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
          }
        ]
      },
      {
        "addr": "1429a66c6",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429a66c9",
        "instruction": "movups [rbp+2C0h+var_C0+8], xmm0"
      },
      {
        "addr": "1429a66d0",
        "instruction": "movups [rbp+2C0h+var_D0+8], xmm0"
      },
      {
        "addr": "1429a66d7",
        "instruction": "mov rax, [r13+4]"
      },
      {
        "addr": "1429a66db",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0], rax"
      },
      {
        "addr": "1429a66e2",
        "instruction": "mov byte ptr [rbp+2C0h+var_D0], 1"
      },
      {
        "addr": "1429a66e9",
        "instruction": "lea rcx, [rbp+2C0h+var_1E0]",
        "label": "loc_1429A66E9"
      },
      {
        "addr": "1429a66f0",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "1429a66f3",
        "instruction": "call sub_14296F580",
        "refs": [
          {
            "addr": "0x14296f580",
            "name": "sub_14296F580"
          }
        ]
      },
      {
        "addr": "1429a66f8",
        "instruction": "nop"
      },
      {
        "addr": "1429a66f9",
        "instruction": "lea rcx, [rbp+2C0h+var_D0+8]"
      },
      {
        "addr": "1429a6700",
        "instruction": "lea r14, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a6707",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "1429a670a",
        "instruction": "call sub_14296F620",
        "refs": [
          {
            "addr": "0x14296f620",
            "name": "sub_14296F620"
          }
        ]
      },
      {
        "addr": "1429a670f",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "1429a6712",
        "instruction": "call sub_14296F6B0",
        "refs": [
          {
            "addr": "0x14296f6b0",
            "name": "sub_14296F6B0"
          }
        ]
      },
      {
        "addr": "1429a6717",
        "instruction": "lea rcx, [rbp+2C0h+var_C0]"
      },
      {
        "addr": "1429a671e",
        "instruction": "add rbx, r13"
      },
      {
        "addr": "1429a6721",
        "instruction": "lea rdx, [r13+18h]"
      },
      {
        "addr": "1429a6725",
        "instruction": "mov r8, rbx"
      },
      {
        "addr": "1429a6728",
        "instruction": "call sub_142968AF0",
        "refs": [
          {
            "addr": "0x142968af0",
            "name": "sub_142968AF0"
          }
        ]
      },
      {
        "addr": "1429a672d",
        "instruction": "nop"
      },
      {
        "addr": "1429a672e",
        "instruction": "lea rcx, [rsi+1F8h]"
      },
      {
        "addr": "1429a6735",
        "instruction": "mov rax, qword ptr [rbp+2C0h+var_D0]"
      },
      {
        "addr": "1429a673c",
        "instruction": "mov qword ptr [rbp+2C0h+var_1D0], rax"
      },
      {
        "addr": "1429a6743",
        "instruction": "movups xmm0, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a674a",
        "instruction": "movaps [rbp+2C0h+var_1E0], xmm0"
      },
      {
        "addr": "1429a6751",
        "instruction": "movups xmm0, [rbp+2C0h+var_D0+8]"
      },
      {
        "addr": "1429a6758",
        "instruction": "movups [rbp+2C0h+var_1D0+8], xmm0"
      },
      {
        "addr": "1429a675f",
        "instruction": "movups xmm0, [rbp+2C0h+var_C0+8]"
      },
      {
        "addr": "1429a6766",
        "instruction": "xorps xmm1, xmm1"
      },
      {
        "addr": "1429a6769",
        "instruction": "movups [rbp+2C0h+var_D0+8], xmm1"
      },
      {
        "addr": "1429a6770",
        "instruction": "movups [rbp+2C0h+var_C0+8], xmm1"
      },
      {
        "addr": "1429a6777",
        "instruction": "movups [rbp+2C0h+var_1C0+8], xmm0"
      },
      {
        "addr": "1429a677e",
        "instruction": "mov [rbp+2C0h+var_178], 4"
      },
      {
        "addr": "1429a6785",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]",
        "label": "loc_1429A6785"
      },
      {
        "addr": "1429a678c",
        "instruction": "call sub_1409151A0",
        "refs": [
          {
            "addr": "0x1409151a0",
            "name": "sub_1409151A0"
          }
        ]
      },
      {
        "addr": "1429a6791",
        "instruction": "nop"
      },
      {
        "addr": "1429a6792",
        "instruction": "movsx rcx, [rbp+2C0h+var_178]",
        "label": "loc_1429A6792"
      },
      {
        "addr": "1429a679a",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429a679d",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a67a4",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "1429a67a9",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a67b0",
        "instruction": "call sub_14296F7B0",
        "refs": [
          {
            "addr": "0x14296f7b0",
            "name": "sub_14296F7B0"
          }
        ]
      },
      {
        "addr": "1429a67b5",
        "instruction": "cmp qword ptr [r13+4], 0",
        "label": "loc_1429A67B5"
      },
      {
        "addr": "1429a67ba",
        "instruction": "jz loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
          }
        ]
      },
      {
        "addr": "1429a67c0",
        "instruction": "cmp word ptr [r13+2], 0"
      },
      {
        "addr": "1429a67c6",
        "instruction": "jz loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
          }
        ]
      },
      {
        "addr": "1429a67cc",
        "instruction": "lea rbx, [rsi+150h]"
      },
      {
        "addr": "1429a67d3",
        "instruction": "lea rcx, [rbp+2C0h+var_218]"
      },
      {
        "addr": "1429a67da",
        "instruction": "call sub_1408B8460",
        "refs": [
          {
            "addr": "0x1408b8460",
            "name": "sub_1408B8460"
          }
        ]
      },
      {
        "addr": "1429a67df",
        "instruction": "mov rax, [r13+4]"
      },
      {
        "addr": "1429a67e3",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0], rax"
      },
      {
        "addr": "1429a67ea",
        "instruction": "mov byte ptr [rbp+2C0h+var_D0], 1"
      },
      {
        "addr": "1429a67f1",
        "instruction": "mov r9, [rbp+2C0h+var_218]"
      },
      {
        "addr": "1429a67f8",
        "instruction": "lea rdx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a67ff",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1429a6802",
        "instruction": "mov r8, rdi"
      },
      {
        "addr": "1429a6805",
        "instruction": "call sub_14296B250",
        "refs": [
          {
            "addr": "0x14296b250",
            "name": "sub_14296B250"
          }
        ]
      },
      {
        "addr": "1429a680a",
        "instruction": "test al, al"
      },
      {
        "addr": "1429a680c",
        "instruction": "jz loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
          }
        ]
      },
      {
        "addr": "1429a6812",
        "instruction": "lea rdi, [rsi+30h]"
      },
      {
        "addr": "1429a6816",
        "instruction": "mov rbx, [r13+4]"
      },
      {
        "addr": "1429a681a",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429a6821",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a6824",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429a6828",
        "instruction": "mov edx, 20h ; ' '"
      },
      {
        "addr": "1429a682d",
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
        "addr": "1429a6833",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429a6836",
        "instruction": "jz loc_1429A7832",
        "refs": [
          {
            "addr": "0x1429a7832",
            "name": "loc_1429A7832"
          }
        ]
      },
      {
        "addr": "1429a683c",
        "instruction": "mov [rax], rsi",
        "label": "loc_1429A683C"
      },
      {
        "addr": "1429a683f",
        "instruction": "mov [rax+8], rbx"
      },
      {
        "addr": "1429a6843",
        "instruction": "mov byte ptr [rax+18h], 1"
      },
      {
        "addr": "1429a6847",
        "instruction": "mov qword ptr [rbp+2C0h+var_1E0], rax"
      },
      {
        "addr": "1429a684e",
        "instruction": "mov qword ptr [rbp+2C0h+var_1E0+8], 20h ; ' '"
      },
      {
        "addr": "1429a6859",
        "instruction": "lea rax, sub_1429A6270",
        "refs": [
          {
            "addr": "0x1429a6270",
            "name": "sub_1429A6270"
          }
        ]
      },
      {
        "addr": "1429a6860",
        "instruction": "mov qword ptr [rbp+2C0h+var_1D0], rax"
      },
      {
        "addr": "1429a6867",
        "instruction": "lea rax, sub_1429A7CC0",
        "refs": [
          {
            "addr": "0x1429a7cc0",
            "name": "sub_1429A7CC0"
          }
        ]
      },
      {
        "addr": "1429a686e",
        "instruction": "mov qword ptr [rbp+2C0h+var_1D0+8], rax"
      },
      {
        "addr": "1429a6875",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a687c",
        "instruction": "lea r8, [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a6880",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "1429a6883",
        "instruction": "call sub_1429637E0",
        "refs": [
          {
            "addr": "0x1429637e0",
            "name": "sub_1429637E0"
          }
        ]
      },
      {
        "addr": "1429a6888",
        "instruction": "jmp loc_1429A6D0B",
        "refs": [
          {
            "addr": "0x1429a6d0b",
            "name": "loc_1429A6D0B"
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
    "next": 240
  }
}
```
