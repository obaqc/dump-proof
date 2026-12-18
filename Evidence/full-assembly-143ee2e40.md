# Full assembly capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Returned page lengths checked against instruction_count.

```json
{
  "addr": "0x143EE2E40",
  "pages": [
    {
      "addr": "0x143EE2E40",
      "asm": {
        "name": "sub_143EE2E40",
        "start_ea": "0x143ee2e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "143ee2e40",
            "instruction": "push rbp",
            "label": "sub_143EE2E40"
          },
          {
            "addr": "143ee2e41",
            "instruction": "push r15"
          },
          {
            "addr": "143ee2e43",
            "instruction": "push r14"
          },
          {
            "addr": "143ee2e45",
            "instruction": "push r13"
          },
          {
            "addr": "143ee2e47",
            "instruction": "push r12"
          },
          {
            "addr": "143ee2e49",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee2e4a",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee2e4b",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee2e4c",
            "instruction": "sub rsp, 4E8h"
          },
          {
            "addr": "143ee2e53",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "143ee2e5b",
            "instruction": "movaps [rbp+4A0h+var_50], xmm6"
          },
          {
            "addr": "143ee2e62",
            "instruction": "mov [rbp+4A0h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "143ee2e6d",
            "instruction": "mov rdi, r8"
          },
          {
            "addr": "143ee2e70",
            "instruction": "mov rbx, rdx"
          },
          {
            "addr": "143ee2e73",
            "instruction": "mov rsi, rcx"
          },
          {
            "addr": "143ee2e76",
            "instruction": "mov byte ptr [r8+11h], 1"
          },
          {
            "addr": "143ee2e7b",
            "instruction": "mov rcx, [rcx+0A0h]"
          },
          {
            "addr": "143ee2e82",
            "instruction": "movzx edx, byte ptr [r8+3Ch]"
          },
          {
            "addr": "143ee2e87",
            "instruction": "call sub_140E11C10",
            "refs": [
              {
                "addr": "0x140e11c10",
                "name": "sub_140E11C10"
              }
            ]
          },
          {
            "addr": "143ee2e8c",
            "instruction": "mov r14, [rsi+0A0h]"
          },
          {
            "addr": "143ee2e93",
            "instruction": "mov rax, [r14+0E0h]"
          },
          {
            "addr": "143ee2e9a",
            "instruction": "mov rdx, [r14+0E8h]"
          },
          {
            "addr": "143ee2ea1",
            "instruction": "cmp rdx, rax"
          },
          {
            "addr": "143ee2ea4",
            "instruction": "jz loc_143EE2FE9",
            "refs": [
              {
                "addr": "0x143ee2fe9",
                "name": "loc_143EE2FE9"
              }
            ]
          },
          {
            "addr": "143ee2eaa",
            "instruction": "xor r15d, r15d"
          },
          {
            "addr": "143ee2ead",
            "instruction": "jmp short loc_143EE2ED4",
            "refs": [
              {
                "addr": "0x143ee2ed4",
                "name": "loc_143EE2ED4"
              }
            ]
          },
          {
            "addr": "143ee2eb0",
            "instruction": "mov rax, [r14+0E0h]",
            "label": "loc_143EE2EB0"
          },
          {
            "addr": "143ee2eb7",
            "instruction": "mov rdx, [r14+0E8h]"
          },
          {
            "addr": "143ee2ebe",
            "instruction": "inc r15",
            "label": "loc_143EE2EBE"
          },
          {
            "addr": "143ee2ec1",
            "instruction": "mov rcx, rdx"
          },
          {
            "addr": "143ee2ec4",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "143ee2ec7",
            "instruction": "sar rcx, 3"
          },
          {
            "addr": "143ee2ecb",
            "instruction": "cmp r15, rcx"
          },
          {
            "addr": "143ee2ece",
            "instruction": "jnb loc_143EE2FE9",
            "refs": [
              {
                "addr": "0x143ee2fe9",
                "name": "loc_143EE2FE9"
              }
            ]
          },
          {
            "addr": "143ee2ed4",
            "instruction": "mov rcx, [rax+r15*8]",
            "label": "loc_143EE2ED4"
          },
          {
            "addr": "143ee2ed8",
            "instruction": "mov r8d, [rcx+0A8h]"
          },
          {
            "addr": "143ee2edf",
            "instruction": "cmp r8d, [rbx+0A8h]"
          },
          {
            "addr": "143ee2ee6",
            "instruction": "jnz short loc_143EE2EBE",
            "refs": [
              {
                "addr": "0x143ee2ebe",
                "name": "loc_143EE2EBE"
              }
            ]
          },
          {
            "addr": "143ee2ee8",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "143ee2eeb",
            "instruction": "call sub_142B644A0",
            "refs": [
              {
                "addr": "0x142b644a0",
                "name": "sub_142B644A0"
              }
            ]
          },
          {
            "addr": "143ee2ef0",
            "instruction": "test al, al"
          },
          {
            "addr": "143ee2ef2",
            "instruction": "jz short loc_143EE2EB0",
            "refs": [
              {
                "addr": "0x143ee2eb0",
                "name": "loc_143EE2EB0"
              }
            ]
          },
          {
            "addr": "143ee2ef4",
            "instruction": "mov rax, [r14+0E0h]"
          },
          {
            "addr": "143ee2efb",
            "instruction": "mov rax, [rax+r15*8]"
          },
          {
            "addr": "143ee2eff",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee2f02",
            "instruction": "jz loc_143EE2FE9",
            "refs": [
              {
                "addr": "0x143ee2fe9",
                "name": "loc_143EE2FE9"
              }
            ]
          },
          {
            "addr": "143ee2f08",
            "instruction": "cmp byte ptr [rax+199h], 0"
          },
          {
            "addr": "143ee2f0f",
            "instruction": "jnz loc_143EE2FE9",
            "refs": [
              {
                "addr": "0x143ee2fe9",
                "name": "loc_143EE2FE9"
              }
            ]
          },
          {
            "addr": "143ee2f15",
            "instruction": "mov rcx, [rax+0E0h]"
          },
          {
            "addr": "143ee2f1c",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee2f1f",
            "instruction": "jz loc_143EE2FE9",
            "refs": [
              {
                "addr": "0x143ee2fe9",
                "name": "loc_143EE2FE9"
              }
            ]
          },
          {
            "addr": "143ee2f25",
            "instruction": "mov r14, [rax+0D8h]"
          },
          {
            "addr": "143ee2f2c",
            "instruction": "lock inc dword ptr [rcx+0Ch]"
          },
          {
            "addr": "143ee2f30",
            "instruction": "lea rdx, [rcx+0Ch]"
          },
          {
            "addr": "143ee2f34",
            "instruction": "mov eax, [rcx+8]"
          },
          {
            "addr": "143ee2f37",
            "instruction": "xor ebx, ebx"
          },
          {
            "addr": "143ee2f39",
            "instruction": "nop dword ptr [rax+00000000h]"
          },
          {
            "addr": "143ee2f40",
            "instruction": "test eax, eax",
            "label": "loc_143EE2F40"
          },
          {
            "addr": "143ee2f42",
            "instruction": "jz short loc_143EE2F55",
            "refs": [
              {
                "addr": "0x143ee2f55",
                "name": "loc_143EE2F55"
              }
            ]
          },
          {
            "addr": "143ee2f44",
            "instruction": "lea r8d, [rax+1]"
          },
          {
            "addr": "143ee2f48",
            "instruction": "lock cmpxchg [rcx+8], r8d"
          },
          {
            "addr": "143ee2f4e",
            "instruction": "jnz short loc_143EE2F40",
            "refs": [
              {
                "addr": "0x143ee2f40",
                "name": "loc_143EE2F40"
              }
            ]
          },
          {
            "addr": "143ee2f50",
            "instruction": "mov rbx, rcx"
          },
          {
            "addr": "143ee2f53",
            "instruction": "jmp short loc_143EE2F58",
            "refs": [
              {
                "addr": "0x143ee2f58",
                "name": "loc_143EE2F58"
              }
            ]
          },
          {
            "addr": "143ee2f55",
            "instruction": "xor r14d, r14d",
            "label": "loc_143EE2F55"
          },
          {
            "addr": "143ee2f58",
            "instruction": "lock dec dword ptr [rdx]",
            "label": "loc_143EE2F58"
          },
          {
            "addr": "143ee2f5b",
            "instruction": "jnz short loc_143EE2F6A",
            "refs": [
              {
                "addr": "0x143ee2f6a",
                "name": "loc_143EE2F6A"
              }
            ]
          },
          {
            "addr": "143ee2f5d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee2f60",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee2f64",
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
            "addr": "143ee2f6a",
            "instruction": "test r14, r14",
            "label": "loc_143EE2F6A"
          },
          {
            "addr": "143ee2f6d",
            "instruction": "jz short loc_143EE2FB9",
            "refs": [
              {
                "addr": "0x143ee2fb9",
                "name": "loc_143EE2FB9"
              }
            ]
          },
          {
            "addr": "143ee2f6f",
            "instruction": "mov [rbp+4A0h+var_19D], 0"
          },
          {
            "addr": "143ee2f79",
            "instruction": "mov dword ptr [rbp+300h], 0"
          },
          {
            "addr": "143ee2f83",
            "instruction": "cmp word ptr [rdi+32h], 0FFFFh"
          },
          {
            "addr": "143ee2f88",
            "instruction": "mov eax, [rdi+30h]"
          },
          {
            "addr": "143ee2f8b",
            "instruction": "setnz byte ptr [r14+58h]"
          },
          {
            "addr": "143ee2f90",
            "instruction": "mov [r14+68h], eax"
          },
          {
            "addr": "143ee2f94",
            "instruction": "mov word ptr [r14+6Ch], 0"
          },
          {
            "addr": "143ee2f9b",
            "instruction": "mov rax, [rbp+2FEh]"
          },
          {
            "addr": "143ee2fa2",
            "instruction": "mov [r14+6Eh], rax"
          },
          {
            "addr": "143ee2fa6",
            "instruction": "movzx eax, byte ptr [rbp+4A0h+var_19D+3]"
          },
          {
            "addr": "143ee2fad",
            "instruction": "mov [r14+76h], al"
          },
          {
            "addr": "143ee2fb1",
            "instruction": "mov dword ptr [r14+78h], 0"
          },
          {
            "addr": "143ee2fb9",
            "instruction": "test rbx, rbx",
            "label": "loc_143EE2FB9"
          },
          {
            "addr": "143ee2fbc",
            "instruction": "jz short loc_143EE2FE9",
            "refs": [
              {
                "addr": "0x143ee2fe9",
                "name": "loc_143EE2FE9"
              }
            ]
          },
          {
            "addr": "143ee2fbe",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "143ee2fc2",
            "instruction": "jnz short loc_143EE2FE9",
            "refs": [
              {
                "addr": "0x143ee2fe9",
                "name": "loc_143EE2FE9"
              }
            ]
          },
          {
            "addr": "143ee2fc4",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee2fc7",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee2fca",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee2fcd",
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
            "addr": "143ee2fd3",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "143ee2fd7",
            "instruction": "jnz short loc_143EE2FE9",
            "refs": [
              {
                "addr": "0x143ee2fe9",
                "name": "loc_143EE2FE9"
              }
            ]
          },
          {
            "addr": "143ee2fd9",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee2fdc",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee2fe0",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee2fe3",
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
            "addr": "143ee2fe9",
            "instruction": "mov rcx, [rsi+60h]",
            "label": "loc_143EE2FE9"
          },
          {
            "addr": "143ee2fed",
            "instruction": "cmp byte ptr [rdi+34h], 1"
          },
          {
            "addr": "143ee2ff1",
            "instruction": "jnz short loc_143EE300B",
            "refs": [
              {
                "addr": "0x143ee300b",
                "name": "loc_143EE300B"
              }
            ]
          },
          {
            "addr": "143ee2ff3",
            "instruction": "movss xmm3, dword ptr [rdi+38h]"
          },
          {
            "addr": "143ee2ff8",
            "instruction": "movzx r8d, byte ptr [rdi+35h]"
          },
          {
            "addr": "143ee2ffd",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3000",
            "instruction": "mov rax, [rax+0B78h]"
          },
          {
            "addr": "143ee3007",
            "instruction": "mov dl, 1"
          },
          {
            "addr": "143ee3009",
            "instruction": "jmp short loc_143EE301D",
            "refs": [
              {
                "addr": "0x143ee301d",
                "name": "loc_143EE301D"
              }
            ]
          },
          {
            "addr": "143ee300b",
            "instruction": "mov rax, [rcx]",
            "label": "loc_143EE300B"
          },
          {
            "addr": "143ee300e",
            "instruction": "mov rax, [rax+0B78h]"
          },
          {
            "addr": "143ee3015",
            "instruction": "xorps xmm3, xmm3"
          },
          {
            "addr": "143ee3018",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "143ee301a",
            "instruction": "xor r8d, r8d"
          },
          {
            "addr": "143ee301d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE301D",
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
            "addr": "143ee3023",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee3027",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee302a",
            "instruction": "mov rax, [rax+270h]"
          },
          {
            "addr": "143ee3031",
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
            "addr": "143ee3037",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "143ee303a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee303e",
            "instruction": "mov rcx, [rbx+18h]"
          },
          {
            "addr": "143ee3042",
            "instruction": "lea rdx, off_1504F0480",
            "refs": [
              {
                "addr": "0x1504f0480",
                "name": "off_1504F0480"
              }
            ]
          },
          {
            "addr": "143ee3049",
            "instruction": "mov qword ptr [rbp+4A0h+var_150], rdx"
          },
          {
            "addr": "143ee3050",
            "instruction": "mov qword ptr [rbp+4A0h+var_150+8], rcx"
          },
          {
            "addr": "143ee3057",
            "instruction": "mov [rbp+4A0h+var_140], rax"
          },
          {
            "addr": "143ee305e",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3061",
            "instruction": "mov dl, 6"
          },
          {
            "addr": "143ee3063",
            "instruction": "call sub_145BEE840",
            "refs": [
              {
                "addr": "0x145bee840",
                "name": "sub_145BEE840"
              }
            ]
          },
          {
            "addr": "143ee3068",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "143ee306b",
            "instruction": "lea rdx, [rbx+128h]"
          },
          {
            "addr": "143ee3072",
            "instruction": "lea r15, [rbx+138h]"
          },
          {
            "addr": "143ee3079",
            "instruction": "mov rcx, [rbx+8]"
          },
          {
            "addr": "143ee307d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3080",
            "instruction": "mov rax, [rax+0D8h]"
          },
          {
            "addr": "143ee3087",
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
            "addr": "143ee308d",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee3094",
            "instruction": "mov [rbp+4A0h+var_90], rcx"
          },
          {
            "addr": "143ee309b",
            "instruction": "mov [rsp+520h+Reserved], rcx"
          },
          {
            "addr": "143ee30a0",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "143ee30a3",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "143ee30a6",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "143ee30a9",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "143ee30ac",
            "instruction": "call sub_145BF6DF0",
            "refs": [
              {
                "addr": "0x145bf6df0",
                "name": "sub_145BF6DF0"
              }
            ]
          },
          {
            "addr": "143ee30b1",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "143ee30b4",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee30b8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee30bb",
            "instruction": "mov rax, [rax+850h]"
          },
          {
            "addr": "143ee30c2",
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
            "addr": "143ee30c8",
            "instruction": "mov rcx, [rax+120h]"
          },
          {
            "addr": "143ee30cf",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee30d2",
            "instruction": "jz loc_143EE4909",
            "refs": [
              {
                "addr": "0x143ee4909",
                "name": "loc_143EE4909"
              }
            ]
          },
          {
            "addr": "143ee30d8",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee30db",
            "instruction": "movaps [rbp+4A0h+var_150], xmm0"
          },
          {
            "addr": "143ee30e2",
            "instruction": "mov [rbp+4A0h+var_140], 0"
          },
          {
            "addr": "143ee30ed",
            "instruction": "mov rax, [rcx+70h]"
          },
          {
            "addr": "143ee30f1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee30f4",
            "instruction": "jz short loc_143EE3154",
            "refs": [
              {
                "addr": "0x143ee3154",
                "name": "loc_143EE3154"
              }
            ]
          },
          {
            "addr": "143ee30f6",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "143ee30fa",
            "instruction": "mov r15, qword ptr [rbp+4A0h+var_150+8]"
          },
          {
            "addr": "143ee3101",
            "instruction": "movups xmm0, xmmword ptr [rcx+68h]"
          },
          {
            "addr": "143ee3105",
            "instruction": "mov rax, [rcx+68h]"
          },
          {
            "addr": "143ee3109",
            "instruction": "movaps [rbp+4A0h+var_150], xmm0"
          },
          {
            "addr": "143ee3110",
            "instruction": "test r15, r15"
          },
          {
            "addr": "143ee3113",
            "instruction": "jz short loc_143EE316A",
            "refs": [
              {
                "addr": "0x143ee316a",
                "name": "loc_143EE316A"
              }
            ]
          },
          {
            "addr": "143ee3115",
            "instruction": "lock dec dword ptr [r15+8]"
          },
          {
            "addr": "143ee311a",
            "instruction": "jnz short loc_143EE314B",
            "refs": [
              {
                "addr": "0x143ee314b",
                "name": "loc_143EE314B"
              }
            ]
          },
          {
            "addr": "143ee311c",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "143ee311f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee3122",
            "instruction": "mov rdi, rcx"
          },
          {
            "addr": "143ee3125",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "143ee3128",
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
            "addr": "143ee312e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee3131",
            "instruction": "lock dec dword ptr [r15+0Ch]"
          },
          {
            "addr": "143ee3136",
            "instruction": "jnz short loc_143EE314B",
            "refs": [
              {
                "addr": "0x143ee314b",
                "name": "loc_143EE314B"
              }
            ]
          },
          {
            "addr": "143ee3138",
            "instruction": "mov rax, [r15]"
          },
          {
            "addr": "143ee313b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee313f",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "143ee3142",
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
            "addr": "143ee3148",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee314b",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_150]",
            "label": "loc_143EE314B"
          },
          {
            "addr": "143ee3152",
            "instruction": "jmp short loc_143EE316A",
            "refs": [
              {
                "addr": "0x143ee316a",
                "name": "loc_143EE316A"
              }
            ]
          },
          {
            "addr": "143ee3154",
            "instruction": "mov rax, [rcx+68h]",
            "label": "loc_143EE3154"
          },
          {
            "addr": "143ee3158",
            "instruction": "mov qword ptr [rbp+4A0h+var_150], rax"
          },
          {
            "addr": "143ee315f",
            "instruction": "mov qword ptr [rbp+4A0h+var_150+8], 0"
          },
          {
            "addr": "143ee316a",
            "instruction": "test rax, rax",
            "label": "loc_143EE316A"
          },
          {
            "addr": "143ee316d",
            "instruction": "jz loc_143EE4909",
            "refs": [
              {
                "addr": "0x143ee4909",
                "name": "loc_143EE4909"
              }
            ]
          },
          {
            "addr": "143ee3173",
            "instruction": "mov [rbp+4A0h+var_140], rcx"
          },
          {
            "addr": "143ee317a",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "143ee317d",
            "instruction": "jz loc_143EE4909",
            "refs": [
              {
                "addr": "0x143ee4909",
                "name": "loc_143EE4909"
              }
            ]
          },
          {
            "addr": "143ee3183",
            "instruction": "mov [rbp+4A0h+var_88], r14"
          },
          {
            "addr": "143ee318a",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee318d",
            "instruction": "mov rax, [rax+18h]"
          },
          {
            "addr": "143ee3191",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE3191",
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
            "addr": "143ee3197",
            "instruction": "nop"
          },
          {
            "addr": "143ee3198",
            "instruction": "mov r15, rax",
            "label": "loc_143EE3198"
          },
          {
            "addr": "143ee319b",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "143ee319e",
            "instruction": "mov r12, qword ptr [rbp+4A0h+var_150+8]"
          },
          {
            "addr": "143ee31a5",
            "instruction": "movaps [rbp+4A0h+var_150], xmm6"
          },
          {
            "addr": "143ee31ac",
            "instruction": "test r12, r12"
          },
          {
            "addr": "143ee31af",
            "instruction": "jz short loc_143EE322A",
            "refs": [
              {
                "addr": "0x143ee322a",
                "name": "loc_143EE322A"
              }
            ]
          },
          {
            "addr": "143ee31b1",
            "instruction": "lock dec dword ptr [r12+8]"
          },
          {
            "addr": "143ee31b7",
            "instruction": "jnz short loc_143EE31E2",
            "refs": [
              {
                "addr": "0x143ee31e2",
                "name": "loc_143EE31E2"
              }
            ]
          },
          {
            "addr": "143ee31b9",
            "instruction": "mov rax, [r12]"
          },
          {
            "addr": "143ee31bd",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee31c0",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "143ee31c3",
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
            "addr": "143ee31c9",
            "instruction": "lock dec dword ptr [r12+0Ch]"
          },
          {
            "addr": "143ee31cf",
            "instruction": "jnz short loc_143EE31E2",
            "refs": [
              {
                "addr": "0x143ee31e2",
                "name": "loc_143EE31E2"
              }
            ]
          },
          {
            "addr": "143ee31d1",
            "instruction": "mov rax, [r12]"
          },
          {
            "addr": "143ee31d5",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee31d9",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "143ee31dc",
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
            "addr": "143ee31e2",
            "instruction": "mov r12, qword ptr [rbp+4A0h+var_150+8]",
            "label": "loc_143EE31E2"
          },
          {
            "addr": "143ee31e9",
            "instruction": "mov [rbp+4A0h+var_140], 0"
          },
          {
            "addr": "143ee31f4",
            "instruction": "test r12, r12"
          },
          {
            "addr": "143ee31f7",
            "instruction": "jz short loc_143EE322A",
            "refs": [
              {
                "addr": "0x143ee322a",
                "name": "loc_143EE322A"
              }
            ]
          },
          {
            "addr": "143ee31f9",
            "instruction": "lock dec dword ptr [r12+8]"
          },
          {
            "addr": "143ee31ff",
            "instruction": "jnz short loc_143EE322A",
            "refs": [
              {
                "addr": "0x143ee322a",
                "name": "loc_143EE322A"
              }
            ]
          },
          {
            "addr": "143ee3201",
            "instruction": "mov rax, [r12]"
          },
          {
            "addr": "143ee3205",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee3208",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "143ee320b",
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
            "addr": "143ee3211",
            "instruction": "lock dec dword ptr [r12+0Ch]"
          },
          {
            "addr": "143ee3217",
            "instruction": "jnz short loc_143EE322A",
            "refs": [
              {
                "addr": "0x143ee322a",
                "name": "loc_143EE322A"
              }
            ]
          },
          {
            "addr": "143ee3219",
            "instruction": "mov rax, [r12]"
          },
          {
            "addr": "143ee321d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3221",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "143ee3224",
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
            "addr": "143ee322a",
            "instruction": "movaps xmmword ptr [rbp+4A0h+Size], xmm6",
            "label": "loc_143EE322A"
          },
          {
            "addr": "143ee3231",
            "instruction": "movaps [rbp+4A0h+var_80], xmm6"
          },
          {
            "addr": "143ee3238",
            "instruction": "mov r12, [r15+50h]"
          },
          {
            "addr": "143ee323c",
            "instruction": "cmp qword ptr [r15+58h], 10h"
          },
          {
            "addr": "143ee3241",
            "instruction": "jb short loc_143EE3249",
            "refs": [
              {
                "addr": "0x143ee3249",
                "name": "loc_143EE3249"
              }
            ]
          },
          {
            "addr": "143ee3243",
            "instruction": "mov r13, [r15+40h]"
          },
          {
            "addr": "143ee3247",
            "instruction": "jmp short loc_143EE324D",
            "refs": [
              {
                "addr": "0x143ee324d",
                "name": "loc_143EE324D"
              }
            ]
          },
          {
            "addr": "143ee3249",
            "instruction": "lea r13, [r15+40h]",
            "label": "loc_143EE3249"
          },
          {
            "addr": "143ee324d",
            "instruction": "test r12, r12",
            "label": "loc_143EE324D"
          },
          {
            "addr": "143ee3250",
            "instruction": "js loc_143EE49AC",
            "refs": [
              {
                "addr": "0x143ee49ac",
                "name": "loc_143EE49AC"
              }
            ]
          },
          {
            "addr": "143ee3256",
            "instruction": "cmp r12, 0Fh"
          },
          {
            "addr": "143ee325a",
            "instruction": "ja short loc_143EE3288",
            "refs": [
              {
                "addr": "0x143ee3288",
                "name": "loc_143EE3288"
              }
            ]
          },
          {
            "addr": "143ee325c",
            "instruction": "mov [rbp+4A0h+Size], r12"
          },
          {
            "addr": "143ee3263",
            "instruction": "mov [rbp+4A0h+Size+8], 0Fh"
          },
          {
            "addr": "143ee326e",
            "instruction": "movups xmm0, xmmword ptr [r13+0]"
          },
          {
            "addr": "143ee3273",
            "instruction": "movaps [rbp+4A0h+var_80], xmm0"
          },
          {
            "addr": "143ee327a",
            "instruction": "test r12, r12"
          },
          {
            "addr": "143ee327d",
            "instruction": "jnz loc_143EE35DB",
            "refs": [
              {
                "addr": "0x143ee35db",
                "name": "loc_143EE35DB"
              }
            ]
          },
          {
            "addr": "143ee3283",
            "instruction": "jmp loc_143EE3327",
            "refs": [
              {
                "addr": "0x143ee3327",
                "name": "loc_143EE3327"
              }
            ]
          },
          {
            "addr": "143ee3288",
            "instruction": "mov rdx, r12",
            "label": "loc_143EE3288"
          },
          {
            "addr": "143ee328b",
            "instruction": "or rdx, 0Fh"
          },
          {
            "addr": "143ee328f",
            "instruction": "cmp rdx, 17h"
          },
          {
            "addr": "143ee3293",
            "instruction": "mov r14d, 16h"
          },
          {
            "addr": "143ee3299",
            "instruction": "cmovnb r14, rdx"
          },
          {
            "addr": "143ee329d",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee32a4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee32a7",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee32ab",
            "instruction": "cmp rdx, 0FFFh"
          },
          {
            "addr": "143ee32b2",
            "instruction": "jb short loc_143EE32DB",
            "refs": [
              {
                "addr": "0x143ee32db",
                "name": "loc_143EE32DB"
              }
            ]
          },
          {
            "addr": "143ee32b4",
            "instruction": "lea rdi, [r14+28h]"
          },
          {
            "addr": "143ee32b8",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "143ee32bb",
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
            "addr": "143ee32c1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee32c4",
            "instruction": "jz loc_143EE491F",
            "refs": [
              {
                "addr": "0x143ee491f",
                "name": "loc_143EE491F"
              }
            ]
          },
          {
            "addr": "143ee32ca",
            "instruction": "mov rcx, rax",
            "label": "loc_143EE32CA"
          },
          {
            "addr": "143ee32cd",
            "instruction": "add rcx, 27h ; '''"
          },
          {
            "addr": "143ee32d1",
            "instruction": "and rcx, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "143ee32d5",
            "instruction": "mov [rcx-8], rax"
          },
          {
            "addr": "143ee32d9",
            "instruction": "jmp short loc_143EE32F4",
            "refs": [
              {
                "addr": "0x143ee32f4",
                "name": "loc_143EE32F4"
              }
            ]
          },
          {
            "addr": "143ee32db",
            "instruction": "lea rdi, [r14+1]",
            "label": "loc_143EE32DB"
          },
          {
            "addr": "143ee32df",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "143ee32e2",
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
            "addr": "143ee32e8",
            "instruction": "mov rcx, rax; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "143ee32eb",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee32ee",
            "instruction": "jz loc_143EE4A06",
            "refs": [
              {
                "addr": "0x143ee4a06",
                "name": "loc_143EE4A06"
              }
            ]
          },
          {
            "addr": "143ee32f4",
            "instruction": "mov qword ptr [rbp+4A0h+var_80], rcx",
            "label": "loc_143EE32F4"
          },
          {
            "addr": "143ee32fb",
            "instruction": "mov [rbp+4A0h+Size], r12"
          },
          {
            "addr": "143ee3302",
            "instruction": "mov [rbp+4A0h+Size+8], r14"
          },
          {
            "addr": "143ee3309",
            "instruction": "inc r12"
          },
          {
            "addr": "143ee330c",
            "instruction": "mov rdx, r13; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee330f",
            "instruction": "mov r8, r12; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee3312",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "143ee3317",
            "instruction": "mov r12, [rbp+4A0h+Size]"
          },
          {
            "addr": "143ee331e",
            "instruction": "test r12, r12"
          },
          {
            "addr": "143ee3321",
            "instruction": "jnz loc_143EE35DB",
            "refs": [
              {
                "addr": "0x143ee35db",
                "name": "loc_143EE35DB"
              }
            ]
          },
          {
            "addr": "143ee3327",
            "instruction": "mov r9, r15",
            "label": "loc_143EE3327"
          },
          {
            "addr": "143ee332a",
            "instruction": "add r9, 20h ; ' '"
          },
          {
            "addr": "143ee332e",
            "instruction": "lea r13, [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee3335",
            "instruction": "cmp r13, r9"
          },
          {
            "addr": "143ee3338",
            "instruction": "jz short loc_143EE338F",
            "refs": [
              {
                "addr": "0x143ee338f",
                "name": "loc_143EE338F"
              }
            ]
          },
          {
            "addr": "143ee333a",
            "instruction": "mov r12, [r15+30h]"
          },
          {
            "addr": "143ee333e",
            "instruction": "cmp qword ptr [r15+38h], 10h"
          },
          {
            "addr": "143ee3343",
            "instruction": "jb short loc_143EE3349",
            "refs": [
              {
                "addr": "0x143ee3349",
                "name": "loc_143EE3349"
              }
            ]
          },
          {
            "addr": "143ee3345",
            "instruction": "mov r9, [r15+20h]"
          },
          {
            "addr": "143ee3349",
            "instruction": "mov rax, [rbp+4A0h+Size+8]",
            "label": "loc_143EE3349"
          },
          {
            "addr": "143ee3350",
            "instruction": "cmp r12, rax"
          },
          {
            "addr": "143ee3353",
            "instruction": "jbe short loc_143EE3367",
            "refs": [
              {
                "addr": "0x143ee3367",
                "name": "loc_143EE3367"
              }
            ]
          },
          {
            "addr": "143ee3355",
            "instruction": "lea rcx, [rbp+4A0h+var_80]",
            "label": "loc_143EE3355"
          },
          {
            "addr": "143ee335c",
            "instruction": "mov rdx, r12"
          },
          {
            "addr": "143ee335f",
            "instruction": "call sub_1408D3000",
            "refs": [
              {
                "addr": "0x1408d3000",
                "name": "sub_1408D3000"
              }
            ]
          },
          {
            "addr": "143ee3364",
            "instruction": "nop"
          },
          {
            "addr": "143ee3365",
            "instruction": "jmp short loc_143EE338F",
            "label": "loc_143EE3365",
            "refs": [
              {
                "addr": "0x143ee338f",
                "name": "loc_143EE338F"
              }
            ]
          },
          {
            "addr": "143ee3367",
            "instruction": "cmp rax, 10h",
            "label": "loc_143EE3367"
          },
          {
            "addr": "143ee336b",
            "instruction": "jb short loc_143EE3374",
            "refs": [
              {
                "addr": "0x143ee3374",
                "name": "loc_143EE3374"
              }
            ]
          },
          {
            "addr": "143ee336d",
            "instruction": "mov r13, qword ptr [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee3374",
            "instruction": "mov [rbp+4A0h+Size], r12",
            "label": "loc_143EE3374"
          },
          {
            "addr": "143ee337b",
            "instruction": "mov rcx, r13; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "143ee337e",
            "instruction": "mov rdx, r9; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee3381",
            "instruction": "mov r8, r12; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee3384",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "143ee3389",
            "instruction": "mov byte ptr [r13+r12+0], 0"
          },
          {
            "addr": "143ee338f",
            "instruction": "cmp word ptr [r15], 2",
            "label": "loc_143EE338F"
          },
          {
            "addr": "143ee3394",
            "instruction": "mov r12, [rbp+4A0h+Size]"
          },
          {
            "addr": "143ee339b",
            "instruction": "jnz loc_143EE35DB",
            "refs": [
              {
                "addr": "0x143ee35db",
                "name": "loc_143EE35DB"
              }
            ]
          },
          {
            "addr": "143ee33a1",
            "instruction": "mov rdi, 7FFFFFFFFFFFFFFFh"
          },
          {
            "addr": "143ee33ab",
            "instruction": "cmp r12, rdi"
          },
          {
            "addr": "143ee33ae",
            "instruction": "jz loc_143EE4A00",
            "refs": [
              {
                "addr": "0x143ee4a00",
                "name": "loc_143EE4A00"
              }
            ]
          },
          {
            "addr": "143ee33b4",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee33bb",
            "instruction": "mov [rbp+4A0h+Src], rax"
          },
          {
            "addr": "143ee33c2",
            "instruction": "mov rax, [rbp+4A0h+Size+8]"
          },
          {
            "addr": "143ee33c9",
            "instruction": "mov [rbp+4A0h+var_218], rax"
          },
          {
            "addr": "143ee33d0",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee33d3",
            "instruction": "movaps [rbp+4A0h+var_150], xmm0"
          },
          {
            "addr": "143ee33da",
            "instruction": "lea r14, [r12+1]"
          },
          {
            "addr": "143ee33df",
            "instruction": "cmp r14, 10h"
          },
          {
            "addr": "143ee33e3",
            "instruction": "jb short loc_143EE343D",
            "refs": [
              {
                "addr": "0x143ee343d",
                "name": "loc_143EE343D"
              }
            ]
          },
          {
            "addr": "143ee33e5",
            "instruction": "cmp r12, 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "143ee33e9",
            "instruction": "jl short loc_143EE3407",
            "refs": [
              {
                "addr": "0x143ee3407",
                "name": "loc_143EE3407"
              }
            ]
          },
          {
            "addr": "143ee33eb",
            "instruction": "mov rax, r14"
          },
          {
            "addr": "143ee33ee",
            "instruction": "or rax, 0Fh"
          },
          {
            "addr": "143ee33f2",
            "instruction": "cmp rax, 17h"
          },
          {
            "addr": "143ee33f6",
            "instruction": "mov edi, 16h"
          },
          {
            "addr": "143ee33fb",
            "instruction": "cmovnb rdi, rax"
          },
          {
            "addr": "143ee33ff",
            "instruction": "cmp rax, 0FFFh"
          },
          {
            "addr": "143ee3405",
            "instruction": "jb short loc_143EE344B",
            "refs": [
              {
                "addr": "0x143ee344b",
                "name": "loc_143EE344B"
              }
            ]
          },
          {
            "addr": "143ee3407",
            "instruction": "lea rdx, [rdi+28h]",
            "label": "loc_143EE3407"
          },
          {
            "addr": "143ee340b",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee3412",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3415",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3419",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE3419",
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
            "addr": "143ee341f",
            "instruction": "nop"
          },
          {
            "addr": "143ee3420",
            "instruction": "mov r13, rax"
          },
          {
            "addr": "143ee3423",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee3426",
            "instruction": "jz loc_143EE4972",
            "refs": [
              {
                "addr": "0x143ee4972",
                "name": "loc_143EE4972"
              }
            ]
          },
          {
            "addr": "143ee342c",
            "instruction": "mov rax, r13",
            "label": "loc_143EE342C"
          },
          {
            "addr": "143ee342f",
            "instruction": "add r13, 27h ; '''"
          },
          {
            "addr": "143ee3433",
            "instruction": "and r13, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "143ee3437",
            "instruction": "mov [r13-8], rax"
          },
          {
            "addr": "143ee343b",
            "instruction": "jmp short loc_143EE3470",
            "refs": [
              {
                "addr": "0x143ee3470",
                "name": "loc_143EE3470"
              }
            ]
          },
          {
            "addr": "143ee343d",
            "instruction": "lea r13, [rbp+4A0h+var_150]",
            "label": "loc_143EE343D"
          },
          {
            "addr": "143ee3444",
            "instruction": "mov edi, 0Fh"
          },
          {
            "addr": "143ee3449",
            "instruction": "jmp short loc_143EE3477",
            "refs": [
              {
                "addr": "0x143ee3477",
                "name": "loc_143EE3477"
              }
            ]
          },
          {
            "addr": "143ee344b",
            "instruction": "lea rdx, [rdi+1]",
            "label": "loc_143EE344B"
          },
          {
            "addr": "143ee344f",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee3456",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3459",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee345d",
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
            "addr": "143ee3463",
            "instruction": "nop"
          },
          {
            "addr": "143ee3464",
            "instruction": "mov r13, rax",
            "label": "loc_143EE3464"
          },
          {
            "addr": "143ee3467",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee346a",
            "instruction": "jz loc_143EE4981",
            "refs": [
              {
                "addr": "0x143ee4981",
                "name": "loc_143EE4981"
              }
            ]
          },
          {
            "addr": "143ee3470",
            "instruction": "mov qword ptr [rbp+4A0h+var_150], r13",
            "label": "loc_143EE3470"
          },
          {
            "addr": "143ee3477",
            "instruction": "cmp [rbp+4A0h+var_218], 10h",
            "label": "loc_143EE3477"
          },
          {
            "addr": "143ee347f",
            "instruction": "lea rdx, [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee3486",
            "instruction": "cmovnb rdx, [rbp+4A0h+Src]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee348e",
            "instruction": "mov [rbp+4A0h+var_140], r14"
          },
          {
            "addr": "143ee3495",
            "instruction": "mov [rbp+4A0h+var_138], rdi"
          },
          {
            "addr": "143ee349c",
            "instruction": "mov byte ptr [r13+0], 5Bh ; '['"
          },
          {
            "addr": "143ee34a1",
            "instruction": "lea rcx, [r13+1]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "143ee34a5",
            "instruction": "mov r8, r12; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee34a8",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "143ee34ad",
            "instruction": "mov byte ptr [r13+r12+1], 0"
          },
          {
            "addr": "143ee34b3",
            "instruction": "mov rcx, [rbp+4A0h+var_140]"
          },
          {
            "addr": "143ee34ba",
            "instruction": "mov rdx, [rbp+4A0h+var_138]"
          },
          {
            "addr": "143ee34c1",
            "instruction": "cmp rdx, rcx"
          },
          {
            "addr": "143ee34c4",
            "instruction": "jnz short loc_143EE34EA",
            "refs": [
              {
                "addr": "0x143ee34ea",
                "name": "loc_143EE34EA"
              }
            ]
          },
          {
            "addr": "143ee34c6",
            "instruction": "mov [rsp+520h+Reserved], 1; Size",
            "label": "loc_143EE34C6",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee34cf",
            "instruction": "lea r9, asc_150B15863+5; \"]\""
          },
          {
            "addr": "143ee34d6",
            "instruction": "lea rcx, [rbp+4A0h+var_150]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee34dd",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "143ee34e2",
            "instruction": "call sub_1408D6BE0",
            "refs": [
              {
                "addr": "0x1408d6be0",
                "name": "sub_1408D6BE0"
              }
            ]
          },
          {
            "addr": "143ee34e7",
            "instruction": "nop"
          },
          {
            "addr": "143ee34e8",
            "instruction": "jmp short loc_143EE3513",
            "refs": [
              {
                "addr": "0x143ee3513",
                "name": "loc_143EE3513"
              }
            ]
          },
          {
            "addr": "143ee34ea",
            "instruction": "lea rax, [rcx+1]",
            "label": "loc_143EE34EA"
          },
          {
            "addr": "143ee34ee",
            "instruction": "mov [rbp+4A0h+var_140], rax"
          },
          {
            "addr": "143ee34f5",
            "instruction": "lea rax, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee34fc",
            "instruction": "mov r8, rax"
          },
          {
            "addr": "143ee34ff",
            "instruction": "cmp rdx, 10h"
          },
          {
            "addr": "143ee3503",
            "instruction": "jb short loc_143EE350C",
            "refs": [
              {
                "addr": "0x143ee350c",
                "name": "loc_143EE350C"
              }
            ]
          },
          {
            "addr": "143ee3505",
            "instruction": "mov r8, qword ptr [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee350c",
            "instruction": "mov word ptr [r8+rcx], 5Dh ; ']'",
            "label": "loc_143EE350C"
          },
          {
            "addr": "143ee3513",
            "instruction": "mov rdi, [rax]",
            "label": "loc_143EE3513"
          },
          {
            "addr": "143ee3516",
            "instruction": "mov r12, [rax+10h]"
          },
          {
            "addr": "143ee351a",
            "instruction": "movups xmm6, xmmword ptr [rax+8]"
          },
          {
            "addr": "143ee351e",
            "instruction": "mov r14, [rax+18h]"
          },
          {
            "addr": "143ee3522",
            "instruction": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "143ee352a",
            "instruction": "mov qword ptr [rax+18h], 0Fh"
          },
          {
            "addr": "143ee3532",
            "instruction": "mov byte ptr [rax], 0"
          },
          {
            "addr": "143ee3535",
            "instruction": "mov rax, [rbp+4A0h+Size+8]"
          },
          {
            "addr": "143ee353c",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee3540",
            "instruction": "jb short loc_143EE357A",
            "refs": [
              {
                "addr": "0x143ee357a",
                "name": "loc_143EE357A"
              }
            ]
          },
          {
            "addr": "143ee3542",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee3549",
            "instruction": "lea rdx, [rax+1]"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_4F8",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x2e8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x300",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4C0",
            "offset": "0x308",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4B8",
            "offset": "0x310",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x328",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_498",
            "offset": "0x330",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_490",
            "offset": "0x338",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x340",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x348",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_468",
            "offset": "0x360",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_460",
            "offset": "0x368",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x378",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3D0",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x428",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_398",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_380",
            "offset": "0x448",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x450",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x458",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x478",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_338",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x498",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_318",
            "offset": "0x4b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x4d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x4f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x508",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x510",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x518",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_298",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x538",
            "size": "0x18",
            "type": "__int64[3]"
          },
          {
            "name": "var_278",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x558",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x568",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_258",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x578",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x588",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_218",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5e8",
            "size": "0x14",
            "type": "_BYTE[20]"
          },
          {
            "name": "var_1CC",
            "offset": "0x5fc",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x600",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C7",
            "offset": "0x601",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_1C5",
            "offset": "0x603",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C0",
            "offset": "0x608",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_19D",
            "offset": "0x62b",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_198",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x658",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_168",
            "offset": "0x660",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_160",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x670",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_150",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x688",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_138",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0x698",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_128",
            "offset": "0x6a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C8",
            "offset": "0x700",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C0",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x738",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_88",
            "offset": "0x740",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_80",
            "offset": "0x748",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Size",
            "offset": "0x758",
            "size": "0x10",
            "type": "size_t[2]"
          },
          {
            "name": "var_5A",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e0",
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
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 400
      }
    },
    {
      "addr": "0x143EE2E40",
      "asm": {
        "name": "sub_143EE2E40",
        "start_ea": "0x143ee2e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "143ee354d",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee3554",
            "instruction": "jb short loc_143EE3575",
            "refs": [
              {
                "addr": "0x143ee3575",
                "name": "loc_143EE3575"
              }
            ]
          },
          {
            "addr": "143ee3556",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee355a",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee355e",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee3561",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee3565",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee356b",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee356f",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee3572",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee3575",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE3575",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee357a",
            "instruction": "mov qword ptr [rbp+4A0h+var_80], rdi",
            "label": "loc_143EE357A"
          },
          {
            "addr": "143ee3581",
            "instruction": "movups [rbp+4A0h+var_80+8], xmm6"
          },
          {
            "addr": "143ee3588",
            "instruction": "mov [rbp+4A0h+Size+8], r14"
          },
          {
            "addr": "143ee358f",
            "instruction": "mov rax, [rbp+4A0h+var_138]"
          },
          {
            "addr": "143ee3596",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee359a",
            "instruction": "jb short loc_143EE35DB",
            "refs": [
              {
                "addr": "0x143ee35db",
                "name": "loc_143EE35DB"
              }
            ]
          },
          {
            "addr": "143ee359c",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee35a3",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee35a7",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee35ae",
            "instruction": "jb short loc_143EE35CF",
            "refs": [
              {
                "addr": "0x143ee35cf",
                "name": "loc_143EE35CF"
              }
            ]
          },
          {
            "addr": "143ee35b0",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee35b4",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee35b8",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee35bb",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee35bf",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee35c5",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee35c9",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee35cc",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee35cf",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE35CF",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee35d4",
            "instruction": "mov r12, [rbp+4A0h+Size]"
          },
          {
            "addr": "143ee35db",
            "instruction": "mov rax, [rbp+4A0h+Size+8]",
            "label": "loc_143EE35DB"
          },
          {
            "addr": "143ee35e2",
            "instruction": "cmp rax, r12"
          },
          {
            "addr": "143ee35e5",
            "instruction": "jnz short loc_143EE360B",
            "refs": [
              {
                "addr": "0x143ee360b",
                "name": "loc_143EE360B"
              }
            ]
          },
          {
            "addr": "143ee35e7",
            "instruction": "mov [rsp+520h+Reserved], 1; Size",
            "label": "loc_143EE35E7",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee35f0",
            "instruction": "lea r9, aDeclaredsize+10h; \":\""
          },
          {
            "addr": "143ee35f7",
            "instruction": "lea rcx, [rbp+4A0h+var_80]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee35fe",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "143ee3603",
            "instruction": "call sub_1408D6BE0",
            "refs": [
              {
                "addr": "0x1408d6be0",
                "name": "sub_1408D6BE0"
              }
            ]
          },
          {
            "addr": "143ee3608",
            "instruction": "nop"
          },
          {
            "addr": "143ee3609",
            "instruction": "jmp short loc_143EE3634",
            "label": "loc_143EE3609",
            "refs": [
              {
                "addr": "0x143ee3634",
                "name": "loc_143EE3634"
              }
            ]
          },
          {
            "addr": "143ee360b",
            "instruction": "lea rcx, [r12+1]",
            "label": "loc_143EE360B"
          },
          {
            "addr": "143ee3610",
            "instruction": "mov [rbp+4A0h+Size], rcx"
          },
          {
            "addr": "143ee3617",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee361b",
            "instruction": "jb short loc_143EE3626",
            "refs": [
              {
                "addr": "0x143ee3626",
                "name": "loc_143EE3626"
              }
            ]
          },
          {
            "addr": "143ee361d",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee3624",
            "instruction": "jmp short loc_143EE362D",
            "refs": [
              {
                "addr": "0x143ee362d",
                "name": "loc_143EE362D"
              }
            ]
          },
          {
            "addr": "143ee3626",
            "instruction": "lea rax, [rbp+4A0h+var_80]",
            "label": "loc_143EE3626"
          },
          {
            "addr": "143ee362d",
            "instruction": "mov word ptr [rax+r12], 3Ah ; ':'",
            "label": "loc_143EE362D"
          },
          {
            "addr": "143ee3634",
            "instruction": "mov eax, [r15+0A4h]",
            "label": "loc_143EE3634"
          },
          {
            "addr": "143ee363b",
            "instruction": "test eax, eax"
          },
          {
            "addr": "143ee363d",
            "instruction": "js short loc_143EE3648",
            "refs": [
              {
                "addr": "0x143ee3648",
                "name": "loc_143EE3648"
              }
            ]
          },
          {
            "addr": "143ee363f",
            "instruction": "lea r15, [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee3646",
            "instruction": "jmp short loc_143EE3658",
            "refs": [
              {
                "addr": "0x143ee3658",
                "name": "loc_143EE3658"
              }
            ]
          },
          {
            "addr": "143ee3648",
            "instruction": "lea r15, [rbp+4A0h+var_198+1]",
            "label": "loc_143EE3648"
          },
          {
            "addr": "143ee364f",
            "instruction": "mov byte ptr [rbp+4A0h+var_198], 2Dh ; '-'"
          },
          {
            "addr": "143ee3656",
            "instruction": "neg eax"
          },
          {
            "addr": "143ee3658",
            "instruction": "lea rcx, [rbp+4A0h+var_188+4]",
            "label": "loc_143EE3658"
          },
          {
            "addr": "143ee365f",
            "instruction": "lea rdx, [rbp+4A0h+var_130]"
          },
          {
            "addr": "143ee3666",
            "instruction": "xor edi, edi"
          },
          {
            "addr": "143ee3668",
            "instruction": "mov r8d, 0CCCCCCCDh"
          },
          {
            "addr": "143ee366e",
            "instruction": "xchg ax, ax"
          },
          {
            "addr": "143ee3670",
            "instruction": "mov r9d, eax",
            "label": "loc_143EE3670"
          },
          {
            "addr": "143ee3673",
            "instruction": "imul r9, r8"
          },
          {
            "addr": "143ee3677",
            "instruction": "shr r9, 23h"
          },
          {
            "addr": "143ee367b",
            "instruction": "lea r10d, [r9+r9]"
          },
          {
            "addr": "143ee367f",
            "instruction": "lea r10d, [r10+r10*4]"
          },
          {
            "addr": "143ee3683",
            "instruction": "mov r11d, eax"
          },
          {
            "addr": "143ee3686",
            "instruction": "sub r11d, r10d"
          },
          {
            "addr": "143ee3689",
            "instruction": "or r11b, 30h"
          },
          {
            "addr": "143ee368d",
            "instruction": "mov byte ptr [rbp+rdi+4A0h+var_138+7], r11b"
          },
          {
            "addr": "143ee3695",
            "instruction": "dec rdi"
          },
          {
            "addr": "143ee3698",
            "instruction": "cmp eax, 9"
          },
          {
            "addr": "143ee369b",
            "instruction": "mov eax, r9d"
          },
          {
            "addr": "143ee369e",
            "instruction": "ja short loc_143EE3670",
            "refs": [
              {
                "addr": "0x143ee3670",
                "name": "loc_143EE3670"
              }
            ]
          },
          {
            "addr": "143ee36a0",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "143ee36a3",
            "instruction": "neg r8; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee36a6",
            "instruction": "sub rcx, r15"
          },
          {
            "addr": "143ee36a9",
            "instruction": "cmp rcx, r8"
          },
          {
            "addr": "143ee36ac",
            "instruction": "jge short loc_143EE36CF",
            "refs": [
              {
                "addr": "0x143ee36cf",
                "name": "loc_143EE36CF"
              }
            ]
          },
          {
            "addr": "143ee36ae",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee36b1",
            "instruction": "movaps [rbp+4A0h+var_150], xmm0"
          },
          {
            "addr": "143ee36b8",
            "instruction": "mov edi, 0Fh"
          },
          {
            "addr": "143ee36bd",
            "instruction": "xor r15d, r15d"
          },
          {
            "addr": "143ee36c0",
            "instruction": "xor r12d, r12d"
          },
          {
            "addr": "143ee36c3",
            "instruction": "lea r13, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee36ca",
            "instruction": "jmp loc_143EE3782",
            "refs": [
              {
                "addr": "0x143ee3782",
                "name": "loc_143EE3782"
              }
            ]
          },
          {
            "addr": "143ee36cf",
            "instruction": "add rdx, rdi; Src",
            "label": "loc_143EE36CF",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee36d2",
            "instruction": "mov rcx, r15; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "143ee36d5",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "143ee36da",
            "instruction": "lea r12, [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee36e1",
            "instruction": "sub r15, r12"
          },
          {
            "addr": "143ee36e4",
            "instruction": "sub r15, rdi"
          },
          {
            "addr": "143ee36e7",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee36ea",
            "instruction": "movaps [rbp+4A0h+var_150], xmm0"
          },
          {
            "addr": "143ee36f1",
            "instruction": "js loc_143EE49FA",
            "refs": [
              {
                "addr": "0x143ee49fa",
                "name": "loc_143EE49FA"
              }
            ]
          },
          {
            "addr": "143ee36f7",
            "instruction": "cmp r15, 10h"
          },
          {
            "addr": "143ee36fb",
            "instruction": "jnb short loc_143EE370B",
            "refs": [
              {
                "addr": "0x143ee370b",
                "name": "loc_143EE370B"
              }
            ]
          },
          {
            "addr": "143ee36fd",
            "instruction": "mov edi, 0Fh"
          },
          {
            "addr": "143ee3702",
            "instruction": "lea r13, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee3709",
            "instruction": "jmp short loc_143EE3782",
            "refs": [
              {
                "addr": "0x143ee3782",
                "name": "loc_143EE3782"
              }
            ]
          },
          {
            "addr": "143ee370b",
            "instruction": "mov rdx, r15",
            "label": "loc_143EE370B"
          },
          {
            "addr": "143ee370e",
            "instruction": "or rdx, 0Fh"
          },
          {
            "addr": "143ee3712",
            "instruction": "cmp rdx, 17h"
          },
          {
            "addr": "143ee3716",
            "instruction": "mov edi, 16h"
          },
          {
            "addr": "143ee371b",
            "instruction": "cmovnb rdi, rdx"
          },
          {
            "addr": "143ee371f",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee3726",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3729",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee372d",
            "instruction": "cmp rdx, 0FFFh"
          },
          {
            "addr": "143ee3734",
            "instruction": "jb short loc_143EE3761",
            "refs": [
              {
                "addr": "0x143ee3761",
                "name": "loc_143EE3761"
              }
            ]
          },
          {
            "addr": "143ee3736",
            "instruction": "lea r14, [rdi+28h]"
          },
          {
            "addr": "143ee373a",
            "instruction": "mov rdx, r14",
            "label": "loc_143EE373A"
          },
          {
            "addr": "143ee373d",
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
            "addr": "143ee3743",
            "instruction": "nop"
          },
          {
            "addr": "143ee3744",
            "instruction": "mov r13, rax"
          },
          {
            "addr": "143ee3747",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee374a",
            "instruction": "jz loc_143EE4953",
            "refs": [
              {
                "addr": "0x143ee4953",
                "name": "loc_143EE4953"
              }
            ]
          },
          {
            "addr": "143ee3750",
            "instruction": "mov rax, r13",
            "label": "loc_143EE3750"
          },
          {
            "addr": "143ee3753",
            "instruction": "add r13, 27h ; '''"
          },
          {
            "addr": "143ee3757",
            "instruction": "and r13, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "143ee375b",
            "instruction": "mov [r13-8], rax"
          },
          {
            "addr": "143ee375f",
            "instruction": "jmp short loc_143EE377B",
            "refs": [
              {
                "addr": "0x143ee377b",
                "name": "loc_143EE377B"
              }
            ]
          },
          {
            "addr": "143ee3761",
            "instruction": "lea r14, [rdi+1]",
            "label": "loc_143EE3761"
          },
          {
            "addr": "143ee3765",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "143ee3768",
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
            "addr": "143ee376e",
            "instruction": "nop"
          },
          {
            "addr": "143ee376f",
            "instruction": "mov r13, rax",
            "label": "loc_143EE376F"
          },
          {
            "addr": "143ee3772",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee3775",
            "instruction": "jz loc_143EE4961",
            "refs": [
              {
                "addr": "0x143ee4961",
                "name": "loc_143EE4961"
              }
            ]
          },
          {
            "addr": "143ee377b",
            "instruction": "mov qword ptr [rbp+4A0h+var_150], r13",
            "label": "loc_143EE377B"
          },
          {
            "addr": "143ee3782",
            "instruction": "mov [rbp+4A0h+var_140], r15",
            "label": "loc_143EE3782"
          },
          {
            "addr": "143ee3789",
            "instruction": "mov [rbp+4A0h+var_138], rdi"
          },
          {
            "addr": "143ee3790",
            "instruction": "mov rcx, r13; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "143ee3793",
            "instruction": "mov rdx, r12; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee3796",
            "instruction": "mov r8, r15; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee3799",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "143ee379e",
            "instruction": "mov byte ptr [r13+r15+0], 0"
          },
          {
            "addr": "143ee37a4",
            "instruction": "mov r8, [rbp+4A0h+var_140]; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee37ab",
            "instruction": "cmp [rbp+4A0h+var_138], 10h"
          },
          {
            "addr": "143ee37b3",
            "instruction": "jb short loc_143EE37C3",
            "refs": [
              {
                "addr": "0x143ee37c3",
                "name": "loc_143EE37C3"
              }
            ]
          },
          {
            "addr": "143ee37b5",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee37bc",
            "instruction": "mov [rbp+4A0h+var_90], rax"
          },
          {
            "addr": "143ee37c3",
            "instruction": "mov rcx, [rbp+4A0h+Size]",
            "label": "loc_143EE37C3"
          },
          {
            "addr": "143ee37ca",
            "instruction": "mov rax, [rbp+4A0h+Size+8]"
          },
          {
            "addr": "143ee37d1",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee37d4",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "143ee37d7",
            "instruction": "cmp r8, rdx"
          },
          {
            "addr": "143ee37da",
            "instruction": "mov r15, [rbp+4A0h+var_88]"
          },
          {
            "addr": "143ee37e1",
            "instruction": "jbe short loc_143EE3801",
            "refs": [
              {
                "addr": "0x143ee3801",
                "name": "loc_143EE3801"
              }
            ]
          },
          {
            "addr": "143ee37e3",
            "instruction": "mov [rsp+520h+Reserved], r8; Size",
            "label": "loc_143EE37E3",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee37e8",
            "instruction": "lea rcx, [rbp+4A0h+var_80]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee37ef",
            "instruction": "mov rdx, r8"
          },
          {
            "addr": "143ee37f2",
            "instruction": "mov r9, [rbp+4A0h+var_90]"
          },
          {
            "addr": "143ee37f9",
            "instruction": "call sub_1408D6BE0",
            "refs": [
              {
                "addr": "0x1408d6be0",
                "name": "sub_1408D6BE0"
              }
            ]
          },
          {
            "addr": "143ee37fe",
            "instruction": "nop"
          },
          {
            "addr": "143ee37ff",
            "instruction": "jmp short loc_143EE3836",
            "label": "loc_143EE37FF",
            "refs": [
              {
                "addr": "0x143ee3836",
                "name": "loc_143EE3836"
              }
            ]
          },
          {
            "addr": "143ee3801",
            "instruction": "lea rdi, [rcx+r8]",
            "label": "loc_143EE3801"
          },
          {
            "addr": "143ee3805",
            "instruction": "mov [rbp+4A0h+Size], rdi"
          },
          {
            "addr": "143ee380c",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee3810",
            "instruction": "jb short loc_143EE381B",
            "refs": [
              {
                "addr": "0x143ee381b",
                "name": "loc_143EE381B"
              }
            ]
          },
          {
            "addr": "143ee3812",
            "instruction": "mov r14, qword ptr [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee3819",
            "instruction": "jmp short loc_143EE3822",
            "refs": [
              {
                "addr": "0x143ee3822",
                "name": "loc_143EE3822"
              }
            ]
          },
          {
            "addr": "143ee381b",
            "instruction": "lea r14, [rbp+4A0h+var_80]",
            "label": "loc_143EE381B"
          },
          {
            "addr": "143ee3822",
            "instruction": "add rcx, r14; void *",
            "label": "loc_143EE3822",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "143ee3825",
            "instruction": "mov rdx, [rbp+4A0h+var_90]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee382c",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "143ee3831",
            "instruction": "mov byte ptr [r14+rdi], 0"
          },
          {
            "addr": "143ee3836",
            "instruction": "mov rax, [rbp+4A0h+var_138]",
            "label": "loc_143EE3836"
          },
          {
            "addr": "143ee383d",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee3841",
            "instruction": "jb short loc_143EE387B",
            "refs": [
              {
                "addr": "0x143ee387b",
                "name": "loc_143EE387B"
              }
            ]
          },
          {
            "addr": "143ee3843",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee384a",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee384e",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee3855",
            "instruction": "jb short loc_143EE3876",
            "refs": [
              {
                "addr": "0x143ee3876",
                "name": "loc_143EE3876"
              }
            ]
          },
          {
            "addr": "143ee3857",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee385b",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee385f",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee3862",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee3866",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee386c",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee3870",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee3873",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee3876",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE3876",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee387b",
            "instruction": "xorps xmm6, xmm6",
            "label": "loc_143EE387B"
          },
          {
            "addr": "143ee387e",
            "instruction": "movaps [rbp+4A0h+var_270], xmm6"
          },
          {
            "addr": "143ee3885",
            "instruction": "mov [rbp+4A0h+var_260], 0"
          },
          {
            "addr": "143ee388e",
            "instruction": "lea rax, sub_140CFD180",
            "refs": [
              {
                "addr": "0x140cfd180",
                "name": "sub_140CFD180"
              }
            ]
          },
          {
            "addr": "143ee3895",
            "instruction": "mov [rbp+4A0h+var_258], rax"
          },
          {
            "addr": "143ee389c",
            "instruction": "movaps [rbp+4A0h+var_250], xmm6"
          },
          {
            "addr": "143ee38a3",
            "instruction": "mov rcx, rbx",
            "label": "loc_143EE38A3"
          },
          {
            "addr": "143ee38a6",
            "instruction": "call sub_145BF7680",
            "refs": [
              {
                "addr": "0x145bf7680",
                "name": "sub_145BF7680"
              }
            ]
          },
          {
            "addr": "143ee38ab",
            "instruction": "nop"
          },
          {
            "addr": "143ee38ac",
            "instruction": "movaps [rbp+4A0h+var_1C0], xmm6"
          },
          {
            "addr": "143ee38b3",
            "instruction": "mov rcx, [r15+220h]"
          },
          {
            "addr": "143ee38ba",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee38bd",
            "instruction": "jz short loc_143EE38CC",
            "refs": [
              {
                "addr": "0x143ee38cc",
                "name": "loc_143EE38CC"
              }
            ]
          },
          {
            "addr": "143ee38bf",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "143ee38c3",
            "instruction": "mov rdx, [r15+220h]"
          },
          {
            "addr": "143ee38ca",
            "instruction": "jmp short loc_143EE38CE",
            "refs": [
              {
                "addr": "0x143ee38ce",
                "name": "loc_143EE38CE"
              }
            ]
          },
          {
            "addr": "143ee38cc",
            "instruction": "xor edx, edx",
            "label": "loc_143EE38CC"
          },
          {
            "addr": "143ee38ce",
            "instruction": "mov rcx, [r15+218h]",
            "label": "loc_143EE38CE"
          },
          {
            "addr": "143ee38d5",
            "instruction": "mov qword ptr [rbp+4A0h+var_1C0], rcx"
          },
          {
            "addr": "143ee38dc",
            "instruction": "mov qword ptr [rbp+4A0h+var_1C0+8], rdx"
          },
          {
            "addr": "143ee38e3",
            "instruction": "lea rbx, [rcx+1F0h]"
          },
          {
            "addr": "143ee38ea",
            "instruction": "cmp rbx, rax"
          },
          {
            "addr": "143ee38ed",
            "instruction": "jz short loc_143EE3941",
            "refs": [
              {
                "addr": "0x143ee3941",
                "name": "loc_143EE3941"
              }
            ]
          },
          {
            "addr": "143ee38ef",
            "instruction": "mov r14, [rax+10h]"
          },
          {
            "addr": "143ee38f3",
            "instruction": "cmp qword ptr [rax+18h], 10h"
          },
          {
            "addr": "143ee38f8",
            "instruction": "jb short loc_143EE38FD",
            "refs": [
              {
                "addr": "0x143ee38fd",
                "name": "loc_143EE38FD"
              }
            ]
          },
          {
            "addr": "143ee38fa",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee38fd",
            "instruction": "mov rdx, [rcx+208h]",
            "label": "loc_143EE38FD"
          },
          {
            "addr": "143ee3904",
            "instruction": "cmp r14, rdx"
          },
          {
            "addr": "143ee3907",
            "instruction": "jbe short loc_143EE391A",
            "refs": [
              {
                "addr": "0x143ee391a",
                "name": "loc_143EE391A"
              }
            ]
          },
          {
            "addr": "143ee3909",
            "instruction": "mov rcx, rbx",
            "label": "loc_143EE3909"
          },
          {
            "addr": "143ee390c",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "143ee390f",
            "instruction": "mov r9, rax"
          },
          {
            "addr": "143ee3912",
            "instruction": "call sub_1408D3000",
            "refs": [
              {
                "addr": "0x1408d3000",
                "name": "sub_1408D3000"
              }
            ]
          },
          {
            "addr": "143ee3917",
            "instruction": "nop"
          },
          {
            "addr": "143ee3918",
            "instruction": "jmp short loc_143EE3941",
            "label": "loc_143EE3918",
            "refs": [
              {
                "addr": "0x143ee3941",
                "name": "loc_143EE3941"
              }
            ]
          },
          {
            "addr": "143ee391a",
            "instruction": "cmp rdx, 10h",
            "label": "loc_143EE391A"
          },
          {
            "addr": "143ee391e",
            "instruction": "jb short loc_143EE3927",
            "refs": [
              {
                "addr": "0x143ee3927",
                "name": "loc_143EE3927"
              }
            ]
          },
          {
            "addr": "143ee3920",
            "instruction": "mov rbx, [rcx+1F0h]"
          },
          {
            "addr": "143ee3927",
            "instruction": "mov [rcx+200h], r14",
            "label": "loc_143EE3927"
          },
          {
            "addr": "143ee392e",
            "instruction": "mov rcx, rbx; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "143ee3931",
            "instruction": "mov rdx, rax; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee3934",
            "instruction": "mov r8, r14; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee3937",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "143ee393c",
            "instruction": "mov byte ptr [rbx+r14], 0"
          },
          {
            "addr": "143ee3941",
            "instruction": "mov rcx, [rsi+60h]",
            "label": "loc_143EE3941"
          },
          {
            "addr": "143ee3945",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3948",
            "instruction": "mov rax, [rax+270h]"
          },
          {
            "addr": "143ee394f",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE394F",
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
            "addr": "143ee3955",
            "instruction": "nop"
          },
          {
            "addr": "143ee3956",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "143ee3959",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee395d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3960",
            "instruction": "mov rax, [rax+2A0h]"
          },
          {
            "addr": "143ee3967",
            "instruction": "lea rdx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee396e",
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
            "addr": "143ee3974",
            "instruction": "nop"
          },
          {
            "addr": "143ee3975",
            "instruction": "add rbx, 20h ; ' '",
            "label": "loc_143EE3975"
          },
          {
            "addr": "143ee3979",
            "instruction": "lea rdx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee3980",
            "instruction": "mov rcx, [rbp+4A0h+var_88]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee3987",
            "instruction": "mov r8, rbx"
          },
          {
            "addr": "143ee398a",
            "instruction": "call sub_145BEE9C0",
            "refs": [
              {
                "addr": "0x145bee9c0",
                "name": "sub_145BEE9C0"
              }
            ]
          },
          {
            "addr": "143ee398f",
            "instruction": "nop"
          },
          {
            "addr": "143ee3990",
            "instruction": "mov r15, rax",
            "label": "loc_143EE3990"
          },
          {
            "addr": "143ee3993",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee3996",
            "instruction": "mov r14, qword ptr [rbp+4A0h+var_150+8]"
          },
          {
            "addr": "143ee399d",
            "instruction": "movups [rbp+4A0h+var_150], xmm0"
          },
          {
            "addr": "143ee39a4",
            "instruction": "test r14, r14"
          },
          {
            "addr": "143ee39a7",
            "instruction": "jz short loc_143EE3A1A",
            "refs": [
              {
                "addr": "0x143ee3a1a",
                "name": "loc_143EE3A1A"
              }
            ]
          },
          {
            "addr": "143ee39a9",
            "instruction": "lock dec dword ptr [r14+8]"
          },
          {
            "addr": "143ee39ae",
            "instruction": "jnz short loc_143EE39D6",
            "refs": [
              {
                "addr": "0x143ee39d6",
                "name": "loc_143EE39D6"
              }
            ]
          },
          {
            "addr": "143ee39b0",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "143ee39b3",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee39b6",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "143ee39b9",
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
            "addr": "143ee39bf",
            "instruction": "lock dec dword ptr [r14+0Ch]"
          },
          {
            "addr": "143ee39c4",
            "instruction": "jnz short loc_143EE39D6",
            "refs": [
              {
                "addr": "0x143ee39d6",
                "name": "loc_143EE39D6"
              }
            ]
          },
          {
            "addr": "143ee39c6",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "143ee39c9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee39cd",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "143ee39d0",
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
            "addr": "143ee39d6",
            "instruction": "mov r14, qword ptr [rbp+4A0h+var_150+8]",
            "label": "loc_143EE39D6"
          },
          {
            "addr": "143ee39dd",
            "instruction": "mov [rbp+4A0h+var_140], 0"
          },
          {
            "addr": "143ee39e8",
            "instruction": "test r14, r14"
          },
          {
            "addr": "143ee39eb",
            "instruction": "jz short loc_143EE3A1A",
            "refs": [
              {
                "addr": "0x143ee3a1a",
                "name": "loc_143EE3A1A"
              }
            ]
          },
          {
            "addr": "143ee39ed",
            "instruction": "lock dec dword ptr [r14+8]"
          },
          {
            "addr": "143ee39f2",
            "instruction": "jnz short loc_143EE3A1A",
            "refs": [
              {
                "addr": "0x143ee3a1a",
                "name": "loc_143EE3A1A"
              }
            ]
          },
          {
            "addr": "143ee39f4",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "143ee39f7",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee39fa",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "143ee39fd",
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
            "addr": "143ee3a03",
            "instruction": "lock dec dword ptr [r14+0Ch]"
          },
          {
            "addr": "143ee3a08",
            "instruction": "jnz short loc_143EE3A1A",
            "refs": [
              {
                "addr": "0x143ee3a1a",
                "name": "loc_143EE3A1A"
              }
            ]
          },
          {
            "addr": "143ee3a0a",
            "instruction": "mov rax, [r14]"
          },
          {
            "addr": "143ee3a0d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3a11",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "143ee3a14",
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
            "addr": "143ee3a1a",
            "instruction": "mov rcx, [rsi+60h]",
            "label": "loc_143EE3A1A"
          },
          {
            "addr": "143ee3a1e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3a21",
            "instruction": "mov rax, [rax+2A0h]"
          },
          {
            "addr": "143ee3a28",
            "instruction": "lea rdx, [rbp+4A0h+var_150]",
            "label": "loc_143EE3A28"
          },
          {
            "addr": "143ee3a2f",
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
            "addr": "143ee3a35",
            "instruction": "nop"
          },
          {
            "addr": "143ee3a36",
            "instruction": "lea rdx, [rbp+4A0h+var_150]",
            "label": "loc_143EE3A36"
          },
          {
            "addr": "143ee3a3d",
            "instruction": "mov rcx, [rbp+4A0h+var_88]"
          },
          {
            "addr": "143ee3a44",
            "instruction": "mov r8, rbx"
          },
          {
            "addr": "143ee3a47",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "143ee3a4a",
            "instruction": "call sub_145C1A350",
            "refs": [
              {
                "addr": "0x145c1a350",
                "name": "sub_145C1A350"
              }
            ]
          },
          {
            "addr": "143ee3a4f",
            "instruction": "nop"
          },
          {
            "addr": "143ee3a50",
            "instruction": "mov r12, rax",
            "label": "loc_143EE3A50"
          },
          {
            "addr": "143ee3a53",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee3a56",
            "instruction": "mov rbx, qword ptr [rbp+4A0h+var_150+8]"
          },
          {
            "addr": "143ee3a5d",
            "instruction": "movups [rbp+4A0h+var_150], xmm0"
          },
          {
            "addr": "143ee3a64",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "143ee3a67",
            "instruction": "jz short loc_143EE3AD6",
            "refs": [
              {
                "addr": "0x143ee3ad6",
                "name": "loc_143EE3AD6"
              }
            ]
          },
          {
            "addr": "143ee3a69",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "143ee3a6d",
            "instruction": "jnz short loc_143EE3A94",
            "refs": [
              {
                "addr": "0x143ee3a94",
                "name": "loc_143EE3A94"
              }
            ]
          },
          {
            "addr": "143ee3a6f",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3a72",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee3a75",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3a78",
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
            "addr": "143ee3a7e",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "143ee3a82",
            "instruction": "jnz short loc_143EE3A94",
            "refs": [
              {
                "addr": "0x143ee3a94",
                "name": "loc_143EE3A94"
              }
            ]
          },
          {
            "addr": "143ee3a84",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3a87",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3a8b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3a8e",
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
            "addr": "143ee3a94",
            "instruction": "mov rbx, qword ptr [rbp+4A0h+var_150+8]",
            "label": "loc_143EE3A94"
          },
          {
            "addr": "143ee3a9b",
            "instruction": "mov [rbp+4A0h+var_140], 0"
          },
          {
            "addr": "143ee3aa6",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "143ee3aa9",
            "instruction": "jz short loc_143EE3AD6",
            "refs": [
              {
                "addr": "0x143ee3ad6",
                "name": "loc_143EE3AD6"
              }
            ]
          },
          {
            "addr": "143ee3aab",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "143ee3aaf",
            "instruction": "jnz short loc_143EE3AD6",
            "refs": [
              {
                "addr": "0x143ee3ad6",
                "name": "loc_143EE3AD6"
              }
            ]
          },
          {
            "addr": "143ee3ab1",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3ab4",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee3ab7",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3aba",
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
            "addr": "143ee3ac0",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "143ee3ac4",
            "instruction": "jnz short loc_143EE3AD6",
            "refs": [
              {
                "addr": "0x143ee3ad6",
                "name": "loc_143EE3AD6"
              }
            ]
          },
          {
            "addr": "143ee3ac6",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3ac9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3acd",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3ad0",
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
            "addr": "143ee3ad6",
            "instruction": "test r15, r15",
            "label": "loc_143EE3AD6"
          },
          {
            "addr": "143ee3ad9",
            "instruction": "lea rax, [rbp+4A0h+var_270]"
          },
          {
            "addr": "143ee3ae0",
            "instruction": "cmovz r15, rax"
          },
          {
            "addr": "143ee3ae4",
            "instruction": "test r12, r12"
          },
          {
            "addr": "143ee3ae7",
            "instruction": "cmovz r12, rax"
          },
          {
            "addr": "143ee3aeb",
            "instruction": "mov eax, cs:dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "143ee3af1",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "143ee3af7",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "143ee3b00",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "143ee3b04",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "143ee3b0a",
            "instruction": "jg loc_143EE49B1",
            "refs": [
              {
                "addr": "0x143ee49b1",
                "name": "loc_143EE49B1"
              }
            ]
          },
          {
            "addr": "143ee3b10",
            "instruction": "lea rcx, qword_1539A8038",
            "label": "loc_143EE3B10",
            "refs": [
              {
                "addr": "0x1539a8038",
                "name": "qword_1539A8038"
              }
            ]
          },
          {
            "addr": "143ee3b17",
            "instruction": "mov rax, cs:qword_1539A8038",
            "refs": [
              {
                "addr": "0x1539a8038",
                "name": "qword_1539A8038"
              }
            ]
          },
          {
            "addr": "143ee3b1e",
            "instruction": "mov rax, [rax+0C8h]"
          },
          {
            "addr": "143ee3b25",
            "instruction": "lea rdx, [rbp+4A0h+var_150]",
            "label": "loc_143EE3B25"
          },
          {
            "addr": "143ee3b2c",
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
            "addr": "143ee3b32",
            "instruction": "nop"
          },
          {
            "addr": "143ee3b33",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee3b3a",
            "instruction": "lea rdx, [rbp+4A0h+var_2B0]",
            "label": "loc_143EE3B3A"
          },
          {
            "addr": "143ee3b41",
            "instruction": "call sub_1409F65A0",
            "refs": [
              {
                "addr": "0x1409f65a0",
                "name": "sub_1409F65A0"
              }
            ]
          },
          {
            "addr": "143ee3b46",
            "instruction": "nop"
          },
          {
            "addr": "143ee3b47",
            "instruction": "mov rbx, qword ptr [rbp+4A0h+var_150+8]",
            "label": "loc_143EE3B47"
          },
          {
            "addr": "143ee3b4e",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "143ee3b51",
            "instruction": "jz short loc_143EE3B7E",
            "refs": [
              {
                "addr": "0x143ee3b7e",
                "name": "loc_143EE3B7E"
              }
            ]
          },
          {
            "addr": "143ee3b53",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "143ee3b57",
            "instruction": "jnz short loc_143EE3B7E",
            "refs": [
              {
                "addr": "0x143ee3b7e",
                "name": "loc_143EE3B7E"
              }
            ]
          },
          {
            "addr": "143ee3b59",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3b5c",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee3b5f",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3b62",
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
            "addr": "143ee3b68",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "143ee3b6c",
            "instruction": "jnz short loc_143EE3B7E",
            "refs": [
              {
                "addr": "0x143ee3b7e",
                "name": "loc_143EE3B7E"
              }
            ]
          },
          {
            "addr": "143ee3b6e",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3b71",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3b75",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3b78",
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
            "addr": "143ee3b7e",
            "instruction": "mov rcx, [rsi+60h]",
            "label": "loc_143EE3B7E"
          },
          {
            "addr": "143ee3b82",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3b85",
            "instruction": "mov rax, [rax+4A8h]"
          },
          {
            "addr": "143ee3b8c",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE3B8C",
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
            "addr": "143ee3b92",
            "instruction": "nop"
          },
          {
            "addr": "143ee3b93",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "143ee3b96",
            "instruction": "mov rdx, [rcx+60h]"
          },
          {
            "addr": "143ee3b9a",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "143ee3b9d",
            "instruction": "mov rax, rdx"
          },
          {
            "addr": "143ee3ba0",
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
            "addr": "143ee3ba6",
            "instruction": "mov dword ptr [rbp+4A0h+var_90], eax"
          },
          {
            "addr": "143ee3bac",
            "instruction": "lea rdx, [rbp+4A0h+var_370]"
          },
          {
            "addr": "143ee3bb3",
            "instruction": "mov rcx, [rbp+4A0h+var_88]"
          },
          {
            "addr": "143ee3bba",
            "instruction": "call sub_145C03C80",
            "refs": [
              {
                "addr": "0x145c03c80",
                "name": "sub_145C03C80"
              }
            ]
          },
          {
            "addr": "143ee3bbf",
            "instruction": "nop"
          },
          {
            "addr": "143ee3bc0",
            "instruction": "mov dword ptr [rbp+4A0h+var_1E0+0Ch], 0"
          },
          {
            "addr": "143ee3bca",
            "instruction": "mov byte ptr [rbp+4A0h+var_1CC], 0"
          },
          {
            "addr": "143ee3bd1",
            "instruction": "mov qword ptr [rbp+4A0h+var_1E0], 0"
          },
          {
            "addr": "143ee3bdc",
            "instruction": "mov [rbp+4A0h+var_1E0+8], 0"
          },
          {
            "addr": "143ee3be3",
            "instruction": "mov [rbp+4A0h+var_1C8], 1"
          },
          {
            "addr": "143ee3bea",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee3bee",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3bf1",
            "instruction": "mov rax, [rax+4A8h]"
          },
          {
            "addr": "143ee3bf8",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE3BF8",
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
            "addr": "143ee3bfe",
            "instruction": "nop"
          },
          {
            "addr": "143ee3bff",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "143ee3c02",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee3c05",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "143ee3c09",
            "instruction": "lea rdx, [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee3c10",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3c13",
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
            "addr": "143ee3c19",
            "instruction": "nop"
          },
          {
            "addr": "143ee3c1a",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee3c21",
            "instruction": "bt rax, 20h ; ' '"
          },
          {
            "addr": "143ee3c26",
            "instruction": "jb short loc_143EE3C2E",
            "refs": [
              {
                "addr": "0x143ee3c2e",
                "name": "loc_143EE3C2E"
              }
            ]
          },
          {
            "addr": "143ee3c28",
            "instruction": "call sub_148DE3A20",
            "refs": [
              {
                "addr": "0x148de3a20",
                "name": "sub_148DE3A20"
              }
            ]
          },
          {
            "addr": "143ee3c2d",
            "instruction": "nop"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_4F8",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x2e8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x300",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4C0",
            "offset": "0x308",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4B8",
            "offset": "0x310",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x328",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_498",
            "offset": "0x330",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_490",
            "offset": "0x338",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x340",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x348",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_468",
            "offset": "0x360",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_460",
            "offset": "0x368",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x378",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3D0",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x428",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_398",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_380",
            "offset": "0x448",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x450",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x458",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x478",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_338",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x498",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_318",
            "offset": "0x4b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x4d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x4f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x508",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x510",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x518",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_298",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x538",
            "size": "0x18",
            "type": "__int64[3]"
          },
          {
            "name": "var_278",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x558",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x568",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_258",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x578",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x588",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_218",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5e8",
            "size": "0x14",
            "type": "_BYTE[20]"
          },
          {
            "name": "var_1CC",
            "offset": "0x5fc",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x600",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C7",
            "offset": "0x601",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_1C5",
            "offset": "0x603",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C0",
            "offset": "0x608",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_19D",
            "offset": "0x62b",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_198",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x658",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_168",
            "offset": "0x660",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_160",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x670",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_150",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x688",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_138",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0x698",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_128",
            "offset": "0x6a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C8",
            "offset": "0x700",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C0",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x738",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_88",
            "offset": "0x740",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_80",
            "offset": "0x748",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Size",
            "offset": "0x758",
            "size": "0x10",
            "type": "size_t[2]"
          },
          {
            "name": "var_5A",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e0",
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
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 800
      }
    },
    {
      "addr": "0x143EE2E40",
      "asm": {
        "name": "sub_143EE2E40",
        "start_ea": "0x143ee2e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "143ee3c2e",
            "instruction": "mov dword ptr [rbp+4A0h+var_150], eax",
            "label": "loc_143EE3C2E"
          },
          {
            "addr": "143ee3c34",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3c37",
            "instruction": "mov rax, [rax+60h]"
          },
          {
            "addr": "143ee3c3b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3c3e",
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
            "addr": "143ee3c44",
            "instruction": "nop"
          },
          {
            "addr": "143ee3c45",
            "instruction": "mov dword ptr [rbp+4A0h+var_150+4], eax"
          },
          {
            "addr": "143ee3c4b",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3c4e",
            "instruction": "mov rax, [rax+68h]"
          },
          {
            "addr": "143ee3c52",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3c55",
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
            "addr": "143ee3c5b",
            "instruction": "nop"
          },
          {
            "addr": "143ee3c5c",
            "instruction": "mov byte ptr [rbp+4A0h+var_150+8], al"
          },
          {
            "addr": "143ee3c62",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3c65",
            "instruction": "mov rax, [rax+70h]"
          },
          {
            "addr": "143ee3c69",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3c6c",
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
            "addr": "143ee3c72",
            "instruction": "nop"
          },
          {
            "addr": "143ee3c73",
            "instruction": "mov dword ptr [rbp+4A0h+var_150+0Ch], eax"
          },
          {
            "addr": "143ee3c79",
            "instruction": "lea rdx, [rbp+4A0h+var_140]"
          },
          {
            "addr": "143ee3c80",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3c83",
            "instruction": "mov rax, [rax+50h]"
          },
          {
            "addr": "143ee3c87",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3c8a",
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
            "addr": "143ee3c90",
            "instruction": "nop"
          },
          {
            "addr": "143ee3c91",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3c94",
            "instruction": "mov rax, [rax+58h]"
          },
          {
            "addr": "143ee3c98",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3c9b",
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
            "addr": "143ee3ca1",
            "instruction": "nop"
          },
          {
            "addr": "143ee3ca2",
            "instruction": "mov byte ptr [rbp+4A0h+var_138], al"
          },
          {
            "addr": "143ee3ca8",
            "instruction": "movups xmm0, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee3caf",
            "instruction": "movaps xmmword ptr [rbp+4A0h+var_1E0], xmm0"
          },
          {
            "addr": "143ee3cb6",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_150+0Ch]"
          },
          {
            "addr": "143ee3cbd",
            "instruction": "mov qword ptr [rbp+4A0h+var_1E0+0Ch], rax"
          },
          {
            "addr": "143ee3cc4",
            "instruction": "mov eax, dword ptr [rbp+4A0h+var_140+4]"
          },
          {
            "addr": "143ee3cca",
            "instruction": "mov [rbp+4A0h+var_1CC], eax"
          },
          {
            "addr": "143ee3cd0",
            "instruction": "movzx eax, byte ptr [rbp+4A0h+var_138]"
          },
          {
            "addr": "143ee3cd7",
            "instruction": "mov [rbp+4A0h+var_1C8], al"
          },
          {
            "addr": "143ee3cdd",
            "instruction": "movzx eax, word ptr [rbp+4A0h+var_138+1]"
          },
          {
            "addr": "143ee3ce4",
            "instruction": "mov [rbp+4A0h+var_1C7], ax"
          },
          {
            "addr": "143ee3ceb",
            "instruction": "movzx eax, byte ptr [rbp+4A0h+var_138+3]"
          },
          {
            "addr": "143ee3cf2",
            "instruction": "mov [rbp+4A0h+var_1C5], al"
          },
          {
            "addr": "143ee3cf8",
            "instruction": "mov [rbp+4A0h+var_3A0], 0"
          },
          {
            "addr": "143ee3cff",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee3d03",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3d06",
            "instruction": "mov rax, [rax+1C8h]"
          },
          {
            "addr": "143ee3d0d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE3D0D",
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
            "addr": "143ee3d13",
            "instruction": "nop"
          },
          {
            "addr": "143ee3d14",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "143ee3d17",
            "instruction": "mov r8, [rcx+4D8h]"
          },
          {
            "addr": "143ee3d1e",
            "instruction": "lea rdx, [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee3d25",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "143ee3d28",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "143ee3d2b",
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
            "addr": "143ee3d31",
            "instruction": "nop"
          },
          {
            "addr": "143ee3d32",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee3d39",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee3d3c",
            "instruction": "jz loc_143EE3DC4",
            "refs": [
              {
                "addr": "0x143ee3dc4",
                "name": "loc_143EE3DC4"
              }
            ]
          },
          {
            "addr": "143ee3d42",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "143ee3d45",
            "instruction": "jnz short loc_143EE3DC4",
            "refs": [
              {
                "addr": "0x143ee3dc4",
                "name": "loc_143EE3DC4"
              }
            ]
          },
          {
            "addr": "143ee3d47",
            "instruction": "mov rcx, [rbp+4A0h+var_188]"
          },
          {
            "addr": "143ee3d4e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3d51",
            "instruction": "mov rax, [rax+28h]"
          },
          {
            "addr": "143ee3d55",
            "instruction": "lea rdx, [rbp+4A0h+var_150]",
            "label": "loc_143EE3D55"
          },
          {
            "addr": "143ee3d5c",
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
            "addr": "143ee3d62",
            "instruction": "nop"
          },
          {
            "addr": "143ee3d63",
            "instruction": "lea rcx, [rbp+4A0h+var_3C8]",
            "label": "loc_143EE3D63"
          },
          {
            "addr": "143ee3d6a",
            "instruction": "lea rdx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee3d71",
            "instruction": "call sub_14207A4F0",
            "refs": [
              {
                "addr": "0x14207a4f0",
                "name": "sub_14207A4F0"
              }
            ]
          },
          {
            "addr": "143ee3d76",
            "instruction": "cmp [rbp+4A0h+var_128], 1"
          },
          {
            "addr": "143ee3d7d",
            "instruction": "jnz short loc_143EE3DC4",
            "refs": [
              {
                "addr": "0x143ee3dc4",
                "name": "loc_143EE3DC4"
              }
            ]
          },
          {
            "addr": "143ee3d7f",
            "instruction": "mov rax, [rbp+4A0h+var_138]"
          },
          {
            "addr": "143ee3d86",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee3d8a",
            "instruction": "jb short loc_143EE3DC4",
            "refs": [
              {
                "addr": "0x143ee3dc4",
                "name": "loc_143EE3DC4"
              }
            ]
          },
          {
            "addr": "143ee3d8c",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee3d93",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee3d97",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee3d9e",
            "instruction": "jb short loc_143EE3DBF",
            "refs": [
              {
                "addr": "0x143ee3dbf",
                "name": "loc_143EE3DBF"
              }
            ]
          },
          {
            "addr": "143ee3da0",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee3da4",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee3da8",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee3dab",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee3daf",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee3db5",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee3db9",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee3dbc",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee3dbf",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE3DBF",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee3dc4",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_143EE3DC4"
          },
          {
            "addr": "143ee3dc7",
            "instruction": "mov rbx, qword ptr [rbp+4A0h+var_198+8]"
          },
          {
            "addr": "143ee3dce",
            "instruction": "movups [rbp+4A0h+var_198], xmm0"
          },
          {
            "addr": "143ee3dd5",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "143ee3dd8",
            "instruction": "jz short loc_143EE3E47",
            "refs": [
              {
                "addr": "0x143ee3e47",
                "name": "loc_143EE3E47"
              }
            ]
          },
          {
            "addr": "143ee3dda",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "143ee3dde",
            "instruction": "jnz short loc_143EE3E05",
            "refs": [
              {
                "addr": "0x143ee3e05",
                "name": "loc_143EE3E05"
              }
            ]
          },
          {
            "addr": "143ee3de0",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3de3",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee3de6",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3de9",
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
            "addr": "143ee3def",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "143ee3df3",
            "instruction": "jnz short loc_143EE3E05",
            "refs": [
              {
                "addr": "0x143ee3e05",
                "name": "loc_143EE3E05"
              }
            ]
          },
          {
            "addr": "143ee3df5",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3df8",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3dfc",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3dff",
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
            "addr": "143ee3e05",
            "instruction": "mov rbx, qword ptr [rbp+4A0h+var_198+8]",
            "label": "loc_143EE3E05"
          },
          {
            "addr": "143ee3e0c",
            "instruction": "mov [rbp+4A0h+var_188], 0"
          },
          {
            "addr": "143ee3e17",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "143ee3e1a",
            "instruction": "jz short loc_143EE3E47",
            "refs": [
              {
                "addr": "0x143ee3e47",
                "name": "loc_143EE3E47"
              }
            ]
          },
          {
            "addr": "143ee3e1c",
            "instruction": "lock dec dword ptr [rbx+8]"
          },
          {
            "addr": "143ee3e20",
            "instruction": "jnz short loc_143EE3E47",
            "refs": [
              {
                "addr": "0x143ee3e47",
                "name": "loc_143EE3E47"
              }
            ]
          },
          {
            "addr": "143ee3e22",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3e25",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee3e28",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3e2b",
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
            "addr": "143ee3e31",
            "instruction": "lock dec dword ptr [rbx+0Ch]"
          },
          {
            "addr": "143ee3e35",
            "instruction": "jnz short loc_143EE3E47",
            "refs": [
              {
                "addr": "0x143ee3e47",
                "name": "loc_143EE3E47"
              }
            ]
          },
          {
            "addr": "143ee3e37",
            "instruction": "mov rax, [rbx]"
          },
          {
            "addr": "143ee3e3a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3e3e",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "143ee3e41",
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
            "addr": "143ee3e47",
            "instruction": "mov rcx, [rsi+60h]",
            "label": "loc_143EE3E47"
          },
          {
            "addr": "143ee3e4b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3e4e",
            "instruction": "mov rax, [rax+3A8h]"
          },
          {
            "addr": "143ee3e55",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE3E55",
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
            "addr": "143ee3e5b",
            "instruction": "nop"
          },
          {
            "addr": "143ee3e5c",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "143ee3e60",
            "instruction": "mov [rbp+4A0h+var_210], rax"
          },
          {
            "addr": "143ee3e67",
            "instruction": "mov eax, [rsi+3D0h]"
          },
          {
            "addr": "143ee3e6d",
            "instruction": "mov [rbp+4A0h+var_208], eax"
          },
          {
            "addr": "143ee3e73",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee3e76",
            "instruction": "movups [rbp+4A0h+var_200], xmm0"
          },
          {
            "addr": "143ee3e7d",
            "instruction": "movups [rbp+4A0h+var_1F0], xmm0"
          },
          {
            "addr": "143ee3e84",
            "instruction": "mov rbx, [rsi+3E8h]"
          },
          {
            "addr": "143ee3e8b",
            "instruction": "cmp qword ptr [rsi+3F0h], 10h"
          },
          {
            "addr": "143ee3e93",
            "instruction": "jb short loc_143EE3E9E",
            "refs": [
              {
                "addr": "0x143ee3e9e",
                "name": "loc_143EE3E9E"
              }
            ]
          },
          {
            "addr": "143ee3e95",
            "instruction": "mov r14, [rsi+3D8h]"
          },
          {
            "addr": "143ee3e9c",
            "instruction": "jmp short loc_143EE3EA5",
            "refs": [
              {
                "addr": "0x143ee3ea5",
                "name": "loc_143EE3EA5"
              }
            ]
          },
          {
            "addr": "143ee3e9e",
            "instruction": "lea r14, [rsi+3D8h]",
            "label": "loc_143EE3E9E"
          },
          {
            "addr": "143ee3ea5",
            "instruction": "test rbx, rbx",
            "label": "loc_143EE3EA5"
          },
          {
            "addr": "143ee3ea8",
            "instruction": "js loc_143EE49F4",
            "refs": [
              {
                "addr": "0x143ee49f4",
                "name": "loc_143EE49F4"
              }
            ]
          },
          {
            "addr": "143ee3eae",
            "instruction": "cmp rbx, 0Fh"
          },
          {
            "addr": "143ee3eb2",
            "instruction": "ja short loc_143EE3ED9",
            "refs": [
              {
                "addr": "0x143ee3ed9",
                "name": "loc_143EE3ED9"
              }
            ]
          },
          {
            "addr": "143ee3eb4",
            "instruction": "lea rax, [rbp+4A0h+var_200]"
          },
          {
            "addr": "143ee3ebb",
            "instruction": "mov qword ptr [rbp+4A0h+var_1F0], rbx"
          },
          {
            "addr": "143ee3ec2",
            "instruction": "mov qword ptr [rbp+4A0h+var_1F0+8], 0Fh"
          },
          {
            "addr": "143ee3ecd",
            "instruction": "movups xmm0, xmmword ptr [r14]"
          },
          {
            "addr": "143ee3ed1",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "143ee3ed4",
            "instruction": "jmp loc_143EE3F69",
            "refs": [
              {
                "addr": "0x143ee3f69",
                "name": "loc_143EE3F69"
              }
            ]
          },
          {
            "addr": "143ee3ed9",
            "instruction": "mov rdx, rbx",
            "label": "loc_143EE3ED9"
          },
          {
            "addr": "143ee3edc",
            "instruction": "or rdx, 0Fh"
          },
          {
            "addr": "143ee3ee0",
            "instruction": "cmp rdx, 17h"
          },
          {
            "addr": "143ee3ee4",
            "instruction": "mov edi, 16h"
          },
          {
            "addr": "143ee3ee9",
            "instruction": "cmovnb rdi, rdx"
          },
          {
            "addr": "143ee3eed",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee3ef4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3ef7",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee3efb",
            "instruction": "cmp rdx, 0FFFh"
          },
          {
            "addr": "143ee3f02",
            "instruction": "jb short loc_143EE3F2C",
            "refs": [
              {
                "addr": "0x143ee3f2c",
                "name": "loc_143EE3F2C"
              }
            ]
          },
          {
            "addr": "143ee3f04",
            "instruction": "lea rdx, [rdi+28h]"
          },
          {
            "addr": "143ee3f08",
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
            "addr": "143ee3f0e",
            "instruction": "nop"
          },
          {
            "addr": "143ee3f0f",
            "instruction": "mov r13, rax"
          },
          {
            "addr": "143ee3f12",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee3f15",
            "instruction": "jz loc_143EE4932",
            "refs": [
              {
                "addr": "0x143ee4932",
                "name": "loc_143EE4932"
              }
            ]
          },
          {
            "addr": "143ee3f1b",
            "instruction": "mov rax, r13",
            "label": "loc_143EE3F1B"
          },
          {
            "addr": "143ee3f1e",
            "instruction": "add r13, 27h ; '''"
          },
          {
            "addr": "143ee3f22",
            "instruction": "and r13, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "143ee3f26",
            "instruction": "mov [r13-8], rax"
          },
          {
            "addr": "143ee3f2a",
            "instruction": "jmp short loc_143EE3F43",
            "refs": [
              {
                "addr": "0x143ee3f43",
                "name": "loc_143EE3F43"
              }
            ]
          },
          {
            "addr": "143ee3f2c",
            "instruction": "lea rdx, [rdi+1]",
            "label": "loc_143EE3F2C"
          },
          {
            "addr": "143ee3f30",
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
            "addr": "143ee3f36",
            "instruction": "nop"
          },
          {
            "addr": "143ee3f37",
            "instruction": "mov r13, rax",
            "label": "loc_143EE3F37"
          },
          {
            "addr": "143ee3f3a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee3f3d",
            "instruction": "jz loc_143EE4941",
            "refs": [
              {
                "addr": "0x143ee4941",
                "name": "loc_143EE4941"
              }
            ]
          },
          {
            "addr": "143ee3f43",
            "instruction": "mov qword ptr [rbp+4A0h+var_200], r13",
            "label": "loc_143EE3F43"
          },
          {
            "addr": "143ee3f4a",
            "instruction": "mov qword ptr [rbp+4A0h+var_1F0], rbx"
          },
          {
            "addr": "143ee3f51",
            "instruction": "mov qword ptr [rbp+4A0h+var_1F0+8], rdi"
          },
          {
            "addr": "143ee3f58",
            "instruction": "inc rbx"
          },
          {
            "addr": "143ee3f5b",
            "instruction": "mov rcx, r13; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "143ee3f5e",
            "instruction": "mov rdx, r14; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "143ee3f61",
            "instruction": "mov r8, rbx; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "143ee3f64",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "143ee3f69",
            "instruction": "lea rax, [rbp+4A0h+var_370]",
            "label": "loc_143EE3F69"
          },
          {
            "addr": "143ee3f70",
            "instruction": "mov [rbp+4A0h+var_398], rax"
          },
          {
            "addr": "143ee3f77",
            "instruction": "mov [rbp+4A0h+var_390], r15"
          },
          {
            "addr": "143ee3f7e",
            "instruction": "mov rax, [rbp+4A0h+var_88]"
          },
          {
            "addr": "143ee3f85",
            "instruction": "add rax, 1F8h"
          },
          {
            "addr": "143ee3f8b",
            "instruction": "mov [rbp+4A0h+var_388], rax"
          },
          {
            "addr": "143ee3f92",
            "instruction": "mov [rbp+4A0h+var_380], r12"
          },
          {
            "addr": "143ee3f99",
            "instruction": "lea rax, [rbp+4A0h+var_1C0]"
          },
          {
            "addr": "143ee3fa0",
            "instruction": "mov [rbp+4A0h+var_378], rax"
          },
          {
            "addr": "143ee3fa7",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee3fab",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3fae",
            "instruction": "mov rax, [rax+78h]"
          },
          {
            "addr": "143ee3fb2",
            "instruction": "lea rdx, [rbp+4A0h+var_150]",
            "label": "loc_143EE3FB2"
          },
          {
            "addr": "143ee3fb9",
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
            "addr": "143ee3fbf",
            "instruction": "nop"
          },
          {
            "addr": "143ee3fc0",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee3fc7",
            "instruction": "xor r14d, r14d"
          },
          {
            "addr": "143ee3fca",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee3fcd",
            "instruction": "jz short loc_143EE4030",
            "refs": [
              {
                "addr": "0x143ee4030",
                "name": "loc_143EE4030"
              }
            ]
          },
          {
            "addr": "143ee3fcf",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "143ee3fd2",
            "instruction": "jnz short loc_143EE4030",
            "refs": [
              {
                "addr": "0x143ee4030",
                "name": "loc_143EE4030"
              }
            ]
          },
          {
            "addr": "143ee3fd4",
            "instruction": "mov rcx, [rbp+4A0h+var_140]"
          },
          {
            "addr": "143ee3fdb",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee3fde",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "143ee3fe2",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE3FE2",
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
            "addr": "143ee3fe8",
            "instruction": "nop"
          },
          {
            "addr": "143ee3fe9",
            "instruction": "test al, al"
          },
          {
            "addr": "143ee3feb",
            "instruction": "jnz short loc_143EE3FFA",
            "refs": [
              {
                "addr": "0x143ee3ffa",
                "name": "loc_143EE3FFA"
              }
            ]
          },
          {
            "addr": "143ee3fed",
            "instruction": "mov rax, cs:qword_153A07C00",
            "refs": [
              {
                "addr": "0x153a07c00",
                "name": "qword_153A07C00"
              }
            ]
          },
          {
            "addr": "143ee3ff4",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "143ee3ffa",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_150]",
            "label": "loc_143EE3FFA"
          },
          {
            "addr": "143ee4001",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee4004",
            "instruction": "jz short loc_143EE4018",
            "refs": [
              {
                "addr": "0x143ee4018",
                "name": "loc_143EE4018"
              }
            ]
          },
          {
            "addr": "143ee4006",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "143ee4009",
            "instruction": "jnz short loc_143EE4018",
            "refs": [
              {
                "addr": "0x143ee4018",
                "name": "loc_143EE4018"
              }
            ]
          },
          {
            "addr": "143ee400b",
            "instruction": "mov rax, cs:qword_1539B5228",
            "refs": [
              {
                "addr": "0x1539b5228",
                "name": "qword_1539B5228"
              }
            ]
          },
          {
            "addr": "143ee4012",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "143ee4018",
            "instruction": "mov rcx, [rbp+4A0h+var_140]",
            "label": "loc_143EE4018"
          },
          {
            "addr": "143ee401f",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee4022",
            "instruction": "mov rax, [rax+68h]"
          },
          {
            "addr": "143ee4026",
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
            "addr": "143ee402c",
            "instruction": "nop"
          },
          {
            "addr": "143ee402d",
            "instruction": "mov r14d, eax",
            "label": "loc_143EE402D"
          },
          {
            "addr": "143ee4030",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_143EE4030"
          },
          {
            "addr": "143ee4033",
            "instruction": "mov rdi, qword ptr [rbp+4A0h+var_150+8]"
          },
          {
            "addr": "143ee403a",
            "instruction": "movups [rbp+4A0h+var_150], xmm0"
          },
          {
            "addr": "143ee4041",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "143ee4044",
            "instruction": "jz short loc_143EE40B3",
            "refs": [
              {
                "addr": "0x143ee40b3",
                "name": "loc_143EE40B3"
              }
            ]
          },
          {
            "addr": "143ee4046",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "143ee404a",
            "instruction": "jnz short loc_143EE4071",
            "refs": [
              {
                "addr": "0x143ee4071",
                "name": "loc_143EE4071"
              }
            ]
          },
          {
            "addr": "143ee404c",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "143ee404f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee4052",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee4055",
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
            "addr": "143ee405b",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "143ee405f",
            "instruction": "jnz short loc_143EE4071",
            "refs": [
              {
                "addr": "0x143ee4071",
                "name": "loc_143EE4071"
              }
            ]
          },
          {
            "addr": "143ee4061",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "143ee4064",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee4068",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee406b",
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
            "addr": "143ee4071",
            "instruction": "mov rdi, qword ptr [rbp+4A0h+var_150+8]",
            "label": "loc_143EE4071"
          },
          {
            "addr": "143ee4078",
            "instruction": "mov [rbp+4A0h+var_140], 0"
          },
          {
            "addr": "143ee4083",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "143ee4086",
            "instruction": "jz short loc_143EE40B3",
            "refs": [
              {
                "addr": "0x143ee40b3",
                "name": "loc_143EE40B3"
              }
            ]
          },
          {
            "addr": "143ee4088",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "143ee408c",
            "instruction": "jnz short loc_143EE40B3",
            "refs": [
              {
                "addr": "0x143ee40b3",
                "name": "loc_143EE40B3"
              }
            ]
          },
          {
            "addr": "143ee408e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "143ee4091",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee4094",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee4097",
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
            "addr": "143ee409d",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "143ee40a1",
            "instruction": "jnz short loc_143EE40B3",
            "refs": [
              {
                "addr": "0x143ee40b3",
                "name": "loc_143EE40B3"
              }
            ]
          },
          {
            "addr": "143ee40a3",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "143ee40a6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee40aa",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee40ad",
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
            "addr": "143ee40b3",
            "instruction": "mov rcx, [rsi+60h]",
            "label": "loc_143EE40B3"
          },
          {
            "addr": "143ee40b7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee40ba",
            "instruction": "mov rax, [rax+850h]"
          },
          {
            "addr": "143ee40c1",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE40C1",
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
            "addr": "143ee40c7",
            "instruction": "nop"
          },
          {
            "addr": "143ee40c8",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "143ee40cb",
            "instruction": "mov rdx, [rcx+8]"
          },
          {
            "addr": "143ee40cf",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "143ee40d2",
            "instruction": "mov rax, rdx"
          },
          {
            "addr": "143ee40d5",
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
            "addr": "143ee40db",
            "instruction": "nop"
          },
          {
            "addr": "143ee40dc",
            "instruction": "mov r15, rax"
          },
          {
            "addr": "143ee40df",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee40e3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee40e6",
            "instruction": "mov rax, [rax+4C8h]"
          },
          {
            "addr": "143ee40ed",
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
            "addr": "143ee40f3",
            "instruction": "nop"
          },
          {
            "addr": "143ee40f4",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "143ee40f7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee40fa",
            "instruction": "mov rax, [rax+290h]"
          },
          {
            "addr": "143ee4101",
            "instruction": "lea rdx, [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee4108",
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
            "addr": "143ee410e",
            "instruction": "nop"
          },
          {
            "addr": "143ee410f",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee4113",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee4116",
            "instruction": "mov rax, [rax+4C8h]"
          },
          {
            "addr": "143ee411d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE411D",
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
            "addr": "143ee4123",
            "instruction": "nop"
          },
          {
            "addr": "143ee4124",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "143ee4127",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee412a",
            "instruction": "mov rax, [rax+298h]"
          },
          {
            "addr": "143ee4131",
            "instruction": "lea rdx, [rbp+4A0h+var_350]"
          },
          {
            "addr": "143ee4138",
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
            "addr": "143ee413e",
            "instruction": "nop"
          },
          {
            "addr": "143ee413f",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee4143",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee4146",
            "instruction": "mov rax, [rax+4C8h]"
          },
          {
            "addr": "143ee414d",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE414D",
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
            "addr": "143ee4153",
            "instruction": "nop"
          },
          {
            "addr": "143ee4154",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "143ee4157",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee415a",
            "instruction": "mov rax, [rax+158h]"
          },
          {
            "addr": "143ee4161",
            "instruction": "lea rdx, [rbp+4A0h+var_330]"
          },
          {
            "addr": "143ee4168",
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
            "addr": "143ee416e",
            "instruction": "nop"
          },
          {
            "addr": "143ee416f",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee4173",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee4176",
            "instruction": "mov rax, [rax+3B0h]"
          },
          {
            "addr": "143ee417d",
            "instruction": "lea rdx, [rbp+4A0h+var_310]",
            "label": "loc_143EE417D"
          },
          {
            "addr": "143ee4184",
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
            "addr": "143ee418a",
            "instruction": "nop"
          },
          {
            "addr": "143ee418b",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee418e",
            "instruction": "movaps [rbp+4A0h+var_2F0], xmm0"
          },
          {
            "addr": "143ee4195",
            "instruction": "mov [rbp+4A0h+var_2E0], 0"
          },
          {
            "addr": "143ee41a0",
            "instruction": "mov [rbp+4A0h+var_2D8], 0Fh"
          },
          {
            "addr": "143ee41ab",
            "instruction": "movaps [rbp+4A0h+var_2D0], xmm0"
          },
          {
            "addr": "143ee41b2",
            "instruction": "mov [rbp+4A0h+var_2C0], 0"
          },
          {
            "addr": "143ee41bd",
            "instruction": "mov [rbp+4A0h+var_2B8], 0Fh"
          },
          {
            "addr": "143ee41c8",
            "instruction": "mov [rbp+4A0h+var_3D0], 0"
          },
          {
            "addr": "143ee41cf",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee41d3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee41d6",
            "instruction": "mov rax, [rax+1C8h]"
          },
          {
            "addr": "143ee41dd",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "143ee41e4",
            "instruction": "mov [rbp+4A0h+var_59], 1"
          },
          {
            "addr": "143ee41eb",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "label": "loc_143EE41EB",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "143ee41ed",
            "instruction": "nop"
          },
          {
            "addr": "143ee41ee",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "143ee41f1",
            "instruction": "add rax, 18h"
          },
          {
            "addr": "143ee41f5",
            "instruction": "mov rcx, [rcx+18h]"
          },
          {
            "addr": "143ee41f9",
            "instruction": "mov rdx, [rcx+38h]"
          },
          {
            "addr": "143ee41fd",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "143ee4204",
            "instruction": "mov [rbp+4A0h+var_59], 1"
          },
          {
            "addr": "143ee420b",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "143ee420e",
            "instruction": "mov rax, rdx"
          },
          {
            "addr": "143ee4211",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "143ee4214",
            "instruction": "nop"
          },
          {
            "addr": "143ee4215",
            "instruction": "mov bl, al"
          },
          {
            "addr": "143ee4217",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee421b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee421e",
            "instruction": "mov rax, [rax+5D8h]"
          },
          {
            "addr": "143ee4225",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "143ee422c",
            "instruction": "mov [rbp+4A0h+var_59], 1"
          },
          {
            "addr": "143ee4233",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "143ee4235",
            "instruction": "nop"
          },
          {
            "addr": "143ee4236",
            "instruction": "mov edi, eax"
          },
          {
            "addr": "143ee4238",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee423c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee423f",
            "instruction": "mov rax, [rax+760h]"
          },
          {
            "addr": "143ee4246",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "143ee424d",
            "instruction": "mov [rbp+4A0h+var_59], 1"
          },
          {
            "addr": "143ee4254",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "143ee4256",
            "instruction": "nop"
          },
          {
            "addr": "143ee4257",
            "instruction": "mov r13d, eax"
          },
          {
            "addr": "143ee425a",
            "instruction": "mov rax, [rsi+498h]"
          },
          {
            "addr": "143ee4261",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee4264",
            "instruction": "jz loc_143EE431C",
            "refs": [
              {
                "addr": "0x143ee431c",
                "name": "loc_143EE431C"
              }
            ]
          },
          {
            "addr": "143ee426a",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "143ee426d",
            "instruction": "jnz short loc_143EE427C",
            "refs": [
              {
                "addr": "0x143ee427c",
                "name": "loc_143EE427C"
              }
            ]
          },
          {
            "addr": "143ee426f",
            "instruction": "mov rax, cs:qword_1539592D8",
            "label": "loc_143EE426F",
            "refs": [
              {
                "addr": "0x1539592d8",
                "name": "qword_1539592D8"
              }
            ]
          },
          {
            "addr": "143ee4276",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "143ee427c",
            "instruction": "mov rcx, [rsi+4A8h]",
            "label": "loc_143EE427C"
          },
          {
            "addr": "143ee4283",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee4286",
            "instruction": "mov rax, [rax+0D8h]"
          },
          {
            "addr": "143ee428d",
            "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "143ee4294",
            "instruction": "mov [rbp+4A0h+var_59], 1"
          },
          {
            "addr": "143ee429b",
            "instruction": "lea rdx, [rbp+4A0h+var_290]"
          },
          {
            "addr": "143ee42a2",
            "instruction": "call r8 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "143ee42a5",
            "instruction": "nop"
          },
          {
            "addr": "143ee42a6",
            "instruction": "mov r12d, r14d"
          },
          {
            "addr": "143ee42a9",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee42ad",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee42b0",
            "instruction": "mov rax, [rax+3A8h]"
          },
          {
            "addr": "143ee42b7",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "143ee42be",
            "instruction": "mov [rbp+4A0h+var_5A], 1"
          },
          {
            "addr": "143ee42c5",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "label": "loc_143EE42C5",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "143ee42c7",
            "instruction": "nop"
          },
          {
            "addr": "143ee42c8",
            "instruction": "mov r14, [rax+90h]"
          },
          {
            "addr": "143ee42cf",
            "instruction": "mov rcx, [rsi+60h]"
          },
          {
            "addr": "143ee42d3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee42d6",
            "instruction": "mov rax, [rax+3A8h]"
          },
          {
            "addr": "143ee42dd",
            "instruction": "mov rdx, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "143ee42e4",
            "instruction": "mov [rbp+4A0h+var_5A], 1"
          },
          {
            "addr": "143ee42eb",
            "instruction": "call rdx ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "143ee42ed",
            "instruction": "nop"
          },
          {
            "addr": "143ee42ee",
            "instruction": "add r15, 2D0h"
          },
          {
            "addr": "143ee42f5",
            "instruction": "add rax, 60h ; '`'"
          },
          {
            "addr": "143ee42f9",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee42fc",
            "instruction": "movaps [rbp+4A0h+var_240], xmm0"
          },
          {
            "addr": "143ee4303",
            "instruction": "mov rcx, [rsi+4A0h]"
          },
          {
            "addr": "143ee430a",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee430d",
            "instruction": "jz short loc_143EE433E",
            "refs": [
              {
                "addr": "0x143ee433e",
                "name": "loc_143EE433E"
              }
            ]
          },
          {
            "addr": "143ee430f",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "143ee4313",
            "instruction": "mov rcx, [rsi+4A0h]"
          },
          {
            "addr": "143ee431a",
            "instruction": "jmp short loc_143EE4340",
            "refs": [
              {
                "addr": "0x143ee4340",
                "name": "loc_143EE4340"
              }
            ]
          },
          {
            "addr": "143ee431c",
            "instruction": "mov rax, cs:qword_1539592D0",
            "label": "loc_143EE431C",
            "refs": [
              {
                "addr": "0x1539592d0",
                "name": "qword_1539592D0"
              }
            ]
          },
          {
            "addr": "143ee4323",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "143ee4329",
            "instruction": "mov rax, [rsi+498h]"
          },
          {
            "addr": "143ee4330",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "143ee4333",
            "instruction": "jz loc_143EE426F",
            "refs": [
              {
                "addr": "0x143ee426f",
                "name": "loc_143EE426F"
              }
            ]
          },
          {
            "addr": "143ee4339",
            "instruction": "jmp loc_143EE427C",
            "refs": [
              {
                "addr": "0x143ee427c",
                "name": "loc_143EE427C"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_4F8",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x2e8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x300",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4C0",
            "offset": "0x308",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4B8",
            "offset": "0x310",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x328",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_498",
            "offset": "0x330",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_490",
            "offset": "0x338",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x340",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x348",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_468",
            "offset": "0x360",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_460",
            "offset": "0x368",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x378",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3D0",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x428",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_398",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_380",
            "offset": "0x448",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x450",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x458",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x478",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_338",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x498",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_318",
            "offset": "0x4b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x4d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x4f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x508",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x510",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x518",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_298",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x538",
            "size": "0x18",
            "type": "__int64[3]"
          },
          {
            "name": "var_278",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x558",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x568",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_258",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x578",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x588",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_218",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5e8",
            "size": "0x14",
            "type": "_BYTE[20]"
          },
          {
            "name": "var_1CC",
            "offset": "0x5fc",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x600",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C7",
            "offset": "0x601",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_1C5",
            "offset": "0x603",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C0",
            "offset": "0x608",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_19D",
            "offset": "0x62b",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_198",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x658",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_168",
            "offset": "0x660",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_160",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x670",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_150",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x688",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_138",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0x698",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_128",
            "offset": "0x6a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C8",
            "offset": "0x700",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C0",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x738",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_88",
            "offset": "0x740",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_80",
            "offset": "0x748",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Size",
            "offset": "0x758",
            "size": "0x10",
            "type": "size_t[2]"
          },
          {
            "name": "var_5A",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e0",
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
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 1200
      }
    },
    {
      "addr": "0x143EE2E40",
      "asm": {
        "name": "sub_143EE2E40",
        "start_ea": "0x143ee2e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "143ee433e",
            "instruction": "xor ecx, ecx",
            "label": "loc_143EE433E"
          },
          {
            "addr": "143ee4340",
            "instruction": "lea r8, [rbp+4A0h+var_2B0]",
            "label": "loc_143EE4340"
          },
          {
            "addr": "143ee4347",
            "instruction": "lea r9, [rbp+4A0h+var_290]"
          },
          {
            "addr": "143ee434e",
            "instruction": "mov rdx, [rsi+498h]"
          },
          {
            "addr": "143ee4355",
            "instruction": "mov qword ptr [rbp+4A0h+var_240], rdx"
          },
          {
            "addr": "143ee435c",
            "instruction": "mov qword ptr [rbp+4A0h+var_240+8], rcx"
          },
          {
            "addr": "143ee4363",
            "instruction": "mov rcx, [rsi+4A8h]"
          },
          {
            "addr": "143ee436a",
            "instruction": "mov [rbp+4A0h+var_230], rcx"
          },
          {
            "addr": "143ee4371",
            "instruction": "mov [rbp+4A0h+var_5A], 0"
          },
          {
            "addr": "143ee4378",
            "instruction": "cmp byte ptr [rbp+4A0h+var_90], 9"
          },
          {
            "addr": "143ee437f",
            "instruction": "mov [rsp+520h+var_458], r15"
          },
          {
            "addr": "143ee4387",
            "instruction": "lea rcx, [rbp+4A0h+var_1E0]"
          },
          {
            "addr": "143ee438e",
            "instruction": "mov [rsp+520h+var_460], rcx"
          },
          {
            "addr": "143ee4396",
            "instruction": "lea rcx, [rbp+4A0h+var_3C8]"
          },
          {
            "addr": "143ee439d",
            "instruction": "mov [rsp+520h+var_470], rcx"
          },
          {
            "addr": "143ee43a5",
            "instruction": "lea rcx, [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee43ac",
            "instruction": "mov [rsp+520h+var_478], rcx"
          },
          {
            "addr": "143ee43b4",
            "instruction": "lea rcx, [rbp+4A0h+var_350]"
          },
          {
            "addr": "143ee43bb",
            "instruction": "mov [rsp+520h+var_480], rcx"
          },
          {
            "addr": "143ee43c3",
            "instruction": "lea rcx, [rbp+4A0h+var_330]"
          },
          {
            "addr": "143ee43ca",
            "instruction": "mov [rsp+520h+var_488], rcx"
          },
          {
            "addr": "143ee43d2",
            "instruction": "lea rcx, [rbp+4A0h+var_310]"
          },
          {
            "addr": "143ee43d9",
            "instruction": "mov [rsp+520h+var_490], rcx"
          },
          {
            "addr": "143ee43e1",
            "instruction": "lea rcx, [rbp+4A0h+var_2F0]"
          },
          {
            "addr": "143ee43e8",
            "instruction": "mov [rsp+520h+var_4A0], rcx"
          },
          {
            "addr": "143ee43f0",
            "instruction": "lea rcx, [rbp+4A0h+var_2D0]"
          },
          {
            "addr": "143ee43f7",
            "instruction": "mov [rsp+520h+var_4A8], rcx"
          },
          {
            "addr": "143ee43fc",
            "instruction": "lea rcx, [rbp+4A0h+var_450]"
          },
          {
            "addr": "143ee4400",
            "instruction": "mov [rsp+520h+var_4B0], rcx"
          },
          {
            "addr": "143ee4405",
            "instruction": "mov [rsp+520h+var_4C0], r12d"
          },
          {
            "addr": "143ee440a",
            "instruction": "mov [rsp+520h+var_4D0], r8"
          },
          {
            "addr": "143ee440f",
            "instruction": "mov [rsp+520h+var_4D8], edi"
          },
          {
            "addr": "143ee4413",
            "instruction": "mov [rsp+520h+var_4B8], bl"
          },
          {
            "addr": "143ee4417",
            "instruction": "setnb [rsp+520h+var_468]"
          },
          {
            "addr": "143ee441f",
            "instruction": "mov [rsp+520h+var_4E0], r13d"
          },
          {
            "addr": "143ee4424",
            "instruction": "mov [rsp+520h+var_4E8], r9"
          },
          {
            "addr": "143ee4429",
            "instruction": "lea rcx, [rbp+4A0h+var_398]"
          },
          {
            "addr": "143ee4430",
            "instruction": "mov [rsp+520h+var_4F0], rcx"
          },
          {
            "addr": "143ee4435",
            "instruction": "mov [rsp+520h+var_4F8], r14"
          },
          {
            "addr": "143ee443a",
            "instruction": "lea rcx, [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee4441",
            "instruction": "mov [rsp+520h+Reserved], rcx"
          },
          {
            "addr": "143ee4446",
            "instruction": "mov [rsp+520h+var_498], 3"
          },
          {
            "addr": "143ee444e",
            "instruction": "mov [rsp+520h+var_4C8], 1"
          },
          {
            "addr": "143ee4453",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee445a",
            "instruction": "lea rdx, [rbp+4A0h+var_240]"
          },
          {
            "addr": "143ee4461",
            "instruction": "lea r8, [rbp+4A0h+var_210]"
          },
          {
            "addr": "143ee4468",
            "instruction": "mov r9, rax"
          },
          {
            "addr": "143ee446b",
            "instruction": "call sub_140E16830",
            "refs": [
              {
                "addr": "0x140e16830",
                "name": "sub_140E16830"
              }
            ]
          },
          {
            "addr": "143ee4470",
            "instruction": "nop"
          },
          {
            "addr": "143ee4471",
            "instruction": "mov rax, [rbp+4A0h+var_278]"
          },
          {
            "addr": "143ee4478",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee447c",
            "instruction": "jb short loc_143EE44B6",
            "refs": [
              {
                "addr": "0x143ee44b6",
                "name": "loc_143EE44B6"
              }
            ]
          },
          {
            "addr": "143ee447e",
            "instruction": "mov rcx, [rbp+4A0h+var_290]"
          },
          {
            "addr": "143ee4485",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee4489",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee4490",
            "instruction": "jb short loc_143EE44B1",
            "refs": [
              {
                "addr": "0x143ee44b1",
                "name": "loc_143EE44B1"
              }
            ]
          },
          {
            "addr": "143ee4492",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee4496",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee449a",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee449d",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee44a1",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee44a7",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee44ab",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee44ae",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee44b1",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE44B1",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee44b6",
            "instruction": "mov rax, [rbp+4A0h+var_2F8]",
            "label": "loc_143EE44B6"
          },
          {
            "addr": "143ee44bd",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee44c1",
            "instruction": "jb short loc_143EE44FB",
            "refs": [
              {
                "addr": "0x143ee44fb",
                "name": "loc_143EE44FB"
              }
            ]
          },
          {
            "addr": "143ee44c3",
            "instruction": "mov rcx, [rbp+4A0h+var_310]"
          },
          {
            "addr": "143ee44ca",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee44ce",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee44d5",
            "instruction": "jb short loc_143EE44F6",
            "refs": [
              {
                "addr": "0x143ee44f6",
                "name": "loc_143EE44F6"
              }
            ]
          },
          {
            "addr": "143ee44d7",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee44db",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee44df",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee44e2",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee44e6",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee44ec",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee44f0",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee44f3",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee44f6",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE44F6",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee44fb",
            "instruction": "mov rax, [rbp+4A0h+var_318]",
            "label": "loc_143EE44FB"
          },
          {
            "addr": "143ee4502",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee4506",
            "instruction": "jb short loc_143EE4540",
            "refs": [
              {
                "addr": "0x143ee4540",
                "name": "loc_143EE4540"
              }
            ]
          },
          {
            "addr": "143ee4508",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_330]"
          },
          {
            "addr": "143ee450f",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee4513",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee451a",
            "instruction": "jb short loc_143EE453B",
            "refs": [
              {
                "addr": "0x143ee453b",
                "name": "loc_143EE453B"
              }
            ]
          },
          {
            "addr": "143ee451c",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee4520",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee4524",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee4527",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee452b",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee4531",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee4535",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee4538",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee453b",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE453B",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee4540",
            "instruction": "mov rax, [rbp+4A0h+var_338]",
            "label": "loc_143EE4540"
          },
          {
            "addr": "143ee4547",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee454b",
            "instruction": "jb short loc_143EE4585",
            "refs": [
              {
                "addr": "0x143ee4585",
                "name": "loc_143EE4585"
              }
            ]
          },
          {
            "addr": "143ee454d",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_350]"
          },
          {
            "addr": "143ee4554",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee4558",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee455f",
            "instruction": "jb short loc_143EE4580",
            "refs": [
              {
                "addr": "0x143ee4580",
                "name": "loc_143EE4580"
              }
            ]
          },
          {
            "addr": "143ee4561",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee4565",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee4569",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee456c",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee4570",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee4576",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee457a",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee457d",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee4580",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE4580",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee4585",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_180]",
            "label": "loc_143EE4585"
          },
          {
            "addr": "143ee458c",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee4590",
            "instruction": "jb short loc_143EE45CA",
            "refs": [
              {
                "addr": "0x143ee45ca",
                "name": "loc_143EE45CA"
              }
            ]
          },
          {
            "addr": "143ee4592",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee4599",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee459d",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee45a4",
            "instruction": "jb short loc_143EE45C5",
            "refs": [
              {
                "addr": "0x143ee45c5",
                "name": "loc_143EE45C5"
              }
            ]
          },
          {
            "addr": "143ee45a6",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee45aa",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee45ae",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee45b1",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee45b5",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee45bb",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee45bf",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee45c2",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee45c5",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE45C5",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee45ca",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "label": "loc_143EE45CA",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee45d1",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee45d4",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee45d8",
            "instruction": "mov edx, 0B8h",
            "label": "loc_143EE45D8"
          },
          {
            "addr": "143ee45dd",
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
            "addr": "143ee45e3",
            "instruction": "nop"
          },
          {
            "addr": "143ee45e4",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "143ee45e7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee45ea",
            "instruction": "jz loc_143EE490F",
            "refs": [
              {
                "addr": "0x143ee490f",
                "name": "loc_143EE490F"
              }
            ]
          },
          {
            "addr": "143ee45f0",
            "instruction": "lea rdx, [rbp+4A0h+var_150]",
            "label": "loc_143EE45F0"
          },
          {
            "addr": "143ee45f7",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee45fa",
            "instruction": "mov [rbp+4A0h+var_88], rdi"
          },
          {
            "addr": "143ee4601",
            "instruction": "call sub_140E01200",
            "refs": [
              {
                "addr": "0x140e01200",
                "name": "sub_140E01200"
              }
            ]
          },
          {
            "addr": "143ee4606",
            "instruction": "nop"
          },
          {
            "addr": "143ee4607",
            "instruction": "lea rax, off_15030D4A8",
            "refs": [
              {
                "addr": "0x15030d4a8",
                "name": "off_15030D4A8"
              }
            ]
          },
          {
            "addr": "143ee460e",
            "instruction": "mov rcx, [rbp+4A0h+var_88]"
          },
          {
            "addr": "143ee4615",
            "instruction": "mov [rcx], rax"
          },
          {
            "addr": "143ee4618",
            "instruction": "mov rax, 100000002h"
          },
          {
            "addr": "143ee4622",
            "instruction": "mov qword ptr [rbp+4A0h+var_198+8], rax"
          },
          {
            "addr": "143ee4629",
            "instruction": "mov word ptr [rbp+4A0h+var_188], 0"
          },
          {
            "addr": "143ee4632",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee4635",
            "instruction": "movups [rbp+4A0h+var_180], xmm0"
          },
          {
            "addr": "143ee463c",
            "instruction": "mov [rbp+4A0h+var_170], 0"
          },
          {
            "addr": "143ee4646",
            "instruction": "lea rax, off_1503BD700",
            "refs": [
              {
                "addr": "0x1503bd700",
                "name": "off_1503BD700"
              }
            ]
          },
          {
            "addr": "143ee464d",
            "instruction": "mov qword ptr [rbp+4A0h+var_198], rax"
          },
          {
            "addr": "143ee4654",
            "instruction": "mov [rbp+4A0h+var_168], 8D3h"
          },
          {
            "addr": "143ee465e",
            "instruction": "mov [rbp+4A0h+var_160], rcx"
          },
          {
            "addr": "143ee4665",
            "instruction": "mov [rbp+4A0h+var_158], 1"
          },
          {
            "addr": "143ee466f",
            "instruction": "mov rcx, [rsi+80h]"
          },
          {
            "addr": "143ee4676",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee4679",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "143ee467d",
            "instruction": "lea rdx, [rbp+4A0h+var_198]",
            "label": "loc_143EE467D"
          },
          {
            "addr": "143ee4684",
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
            "addr": "143ee468a",
            "instruction": "nop"
          },
          {
            "addr": "143ee468b",
            "instruction": "lea rax, off_1503BD700",
            "label": "loc_143EE468B",
            "refs": [
              {
                "addr": "0x1503bd700",
                "name": "off_1503BD700"
              }
            ]
          },
          {
            "addr": "143ee4692",
            "instruction": "mov qword ptr [rbp+4A0h+var_198], rax"
          },
          {
            "addr": "143ee4699",
            "instruction": "mov rcx, [rbp+4A0h+var_160]"
          },
          {
            "addr": "143ee46a0",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee46a3",
            "instruction": "jz short loc_143EE46B6",
            "refs": [
              {
                "addr": "0x143ee46b6",
                "name": "loc_143EE46B6"
              }
            ]
          },
          {
            "addr": "143ee46a5",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee46a8",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee46ab",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "143ee46b0",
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
            "addr": "143ee46b6",
            "instruction": "lea rax, off_1502867F0",
            "label": "loc_143EE46B6",
            "refs": [
              {
                "addr": "0x1502867f0",
                "name": "off_1502867F0"
              }
            ]
          },
          {
            "addr": "143ee46bd",
            "instruction": "mov qword ptr [rbp+4A0h+var_150], rax"
          },
          {
            "addr": "143ee46c4",
            "instruction": "mov rax, [rbp+4A0h+var_A8]"
          },
          {
            "addr": "143ee46cb",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee46cf",
            "instruction": "jb short loc_143EE4709",
            "refs": [
              {
                "addr": "0x143ee4709",
                "name": "loc_143EE4709"
              }
            ]
          },
          {
            "addr": "143ee46d1",
            "instruction": "mov rcx, [rbp+4A0h+var_C0]"
          },
          {
            "addr": "143ee46d8",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee46dc",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee46e3",
            "instruction": "jb short loc_143EE4704",
            "refs": [
              {
                "addr": "0x143ee4704",
                "name": "loc_143EE4704"
              }
            ]
          },
          {
            "addr": "143ee46e5",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee46e9",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee46ed",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee46f0",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee46f4",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee46fa",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee46fe",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee4701",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee4704",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE4704",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee4709",
            "instruction": "mov [rbp+4A0h+var_B0], 0",
            "label": "loc_143EE4709"
          },
          {
            "addr": "143ee4714",
            "instruction": "mov [rbp+4A0h+var_A8], 0Fh"
          },
          {
            "addr": "143ee471f",
            "instruction": "mov byte ptr [rbp+4A0h+var_C0], 0"
          },
          {
            "addr": "143ee4726",
            "instruction": "cmp [rbp+4A0h+var_C8], 1"
          },
          {
            "addr": "143ee472d",
            "instruction": "jnz short loc_143EE473B",
            "refs": [
              {
                "addr": "0x143ee473b",
                "name": "loc_143EE473B"
              }
            ]
          },
          {
            "addr": "143ee472f",
            "instruction": "lea rcx, [rbp+4A0h+var_150+8]"
          },
          {
            "addr": "143ee4736",
            "instruction": "call sub_140E48E90",
            "refs": [
              {
                "addr": "0x140e48e90",
                "name": "sub_140E48E90"
              }
            ]
          },
          {
            "addr": "143ee473b",
            "instruction": "mov rax, qword ptr [rbp+4A0h+var_1F0+8]",
            "label": "loc_143EE473B"
          },
          {
            "addr": "143ee4742",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee4746",
            "instruction": "jb short loc_143EE4780",
            "refs": [
              {
                "addr": "0x143ee4780",
                "name": "loc_143EE4780"
              }
            ]
          },
          {
            "addr": "143ee4748",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_200]"
          },
          {
            "addr": "143ee474f",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee4753",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee475a",
            "instruction": "jb short loc_143EE477B",
            "refs": [
              {
                "addr": "0x143ee477b",
                "name": "loc_143EE477B"
              }
            ]
          },
          {
            "addr": "143ee475c",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee4760",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee4764",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee4767",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee476b",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee4771",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee4775",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee4778",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee477b",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE477B",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee4780",
            "instruction": "cmp [rbp+4A0h+var_3A0], 1",
            "label": "loc_143EE4780"
          },
          {
            "addr": "143ee4787",
            "instruction": "jnz short loc_143EE47CE",
            "refs": [
              {
                "addr": "0x143ee47ce",
                "name": "loc_143EE47CE"
              }
            ]
          },
          {
            "addr": "143ee4789",
            "instruction": "mov rax, [rbp+4A0h+var_3B0]"
          },
          {
            "addr": "143ee4790",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee4794",
            "instruction": "jb short loc_143EE47CE",
            "refs": [
              {
                "addr": "0x143ee47ce",
                "name": "loc_143EE47CE"
              }
            ]
          },
          {
            "addr": "143ee4796",
            "instruction": "mov rcx, [rbp+4A0h+var_3C8]"
          },
          {
            "addr": "143ee479d",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee47a1",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee47a8",
            "instruction": "jb short loc_143EE47C9",
            "refs": [
              {
                "addr": "0x143ee47c9",
                "name": "loc_143EE47C9"
              }
            ]
          },
          {
            "addr": "143ee47aa",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee47ae",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee47b2",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee47b5",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee47b9",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee47bf",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee47c3",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee47c6",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee47c9",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE47C9",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee47ce",
            "instruction": "mov rax, [rbp+4A0h+var_358]",
            "label": "loc_143EE47CE"
          },
          {
            "addr": "143ee47d5",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee47d9",
            "instruction": "jb short loc_143EE4813",
            "refs": [
              {
                "addr": "0x143ee4813",
                "name": "loc_143EE4813"
              }
            ]
          },
          {
            "addr": "143ee47db",
            "instruction": "mov rcx, [rbp+4A0h+var_370]"
          },
          {
            "addr": "143ee47e2",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee47e6",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee47ed",
            "instruction": "jb short loc_143EE480E",
            "refs": [
              {
                "addr": "0x143ee480e",
                "name": "loc_143EE480E"
              }
            ]
          },
          {
            "addr": "143ee47ef",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee47f3",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee47f7",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee47fa",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee47fe",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee4804",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee4808",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee480b",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee480e",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE480E",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee4813",
            "instruction": "mov rax, [rbp+4A0h+var_298]",
            "label": "loc_143EE4813"
          },
          {
            "addr": "143ee481a",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee481e",
            "instruction": "jb short loc_143EE4858",
            "refs": [
              {
                "addr": "0x143ee4858",
                "name": "loc_143EE4858"
              }
            ]
          },
          {
            "addr": "143ee4820",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_2B0]"
          },
          {
            "addr": "143ee4827",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee482b",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee4832",
            "instruction": "jb short loc_143EE4853",
            "refs": [
              {
                "addr": "0x143ee4853",
                "name": "loc_143EE4853"
              }
            ]
          },
          {
            "addr": "143ee4834",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee4838",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee483c",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee483f",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee4843",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee4849",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee484d",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee4850",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee4853",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE4853",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee4858",
            "instruction": "mov rsi, qword ptr [rbp+4A0h+var_1C0+8]",
            "label": "loc_143EE4858"
          },
          {
            "addr": "143ee485f",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "143ee4862",
            "instruction": "jz short loc_143EE488F",
            "refs": [
              {
                "addr": "0x143ee488f",
                "name": "loc_143EE488F"
              }
            ]
          },
          {
            "addr": "143ee4864",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "143ee4868",
            "instruction": "jnz short loc_143EE488F",
            "refs": [
              {
                "addr": "0x143ee488f",
                "name": "loc_143EE488F"
              }
            ]
          },
          {
            "addr": "143ee486a",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "143ee486d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee4870",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "143ee4873",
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
            "addr": "143ee4879",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "143ee487d",
            "instruction": "jnz short loc_143EE488F",
            "refs": [
              {
                "addr": "0x143ee488f",
                "name": "loc_143EE488F"
              }
            ]
          },
          {
            "addr": "143ee487f",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "143ee4882",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee4886",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "143ee4889",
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
            "addr": "143ee488f",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_250]",
            "label": "loc_143EE488F"
          },
          {
            "addr": "143ee4896",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee4899",
            "instruction": "jz short loc_143EE48A9",
            "refs": [
              {
                "addr": "0x143ee48a9",
                "name": "loc_143EE48A9"
              }
            ]
          },
          {
            "addr": "143ee489b",
            "instruction": "mov rax, [rbp+4A0h+var_258]"
          },
          {
            "addr": "143ee48a2",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_143EE48A2",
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
            "addr": "143ee48a8",
            "instruction": "nop"
          },
          {
            "addr": "143ee48a9",
            "instruction": "mov rax, [rbp+4A0h+Size+8]",
            "label": "loc_143EE48A9"
          },
          {
            "addr": "143ee48b0",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "143ee48b4",
            "instruction": "jb short loc_143EE48EE",
            "refs": [
              {
                "addr": "0x143ee48ee",
                "name": "loc_143EE48EE"
              }
            ]
          },
          {
            "addr": "143ee48b6",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee48bd",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "143ee48c1",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "143ee48c8",
            "instruction": "jb short loc_143EE48E9",
            "refs": [
              {
                "addr": "0x143ee48e9",
                "name": "loc_143EE48E9"
              }
            ]
          },
          {
            "addr": "143ee48ca",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "143ee48ce",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "143ee48d2",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "143ee48d5",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "143ee48d9",
            "instruction": "jnb loc_143EE4993",
            "refs": [
              {
                "addr": "0x143ee4993",
                "name": "loc_143EE4993"
              }
            ]
          },
          {
            "addr": "143ee48df",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "143ee48e3",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "143ee48e6",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "143ee48e9",
            "instruction": "call sub_1500BAE10",
            "label": "loc_143EE48E9",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee48ee",
            "instruction": "movaps xmm6, [rbp+4A0h+var_50]",
            "label": "loc_143EE48EE"
          },
          {
            "addr": "143ee48f5",
            "instruction": "add rsp, 4E8h"
          },
          {
            "addr": "143ee48fc",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee48fd",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee48fe",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee48ff",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4901",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4903",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4905",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4907",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4908",
            "instruction": "retn"
          },
          {
            "addr": "143ee4909",
            "instruction": "call sub_1408ADBD0",
            "label": "loc_143EE4909",
            "refs": [
              {
                "addr": "0x1408adbd0",
                "name": "sub_1408ADBD0"
              }
            ]
          },
          {
            "addr": "143ee490f",
            "instruction": "mov ecx, 0B8h",
            "label": "loc_143EE490F"
          },
          {
            "addr": "143ee4914",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee4919",
            "instruction": "nop"
          },
          {
            "addr": "143ee491a",
            "instruction": "jmp loc_143EE45F0",
            "label": "loc_143EE491A",
            "refs": [
              {
                "addr": "0x143ee45f0",
                "name": "loc_143EE45F0"
              }
            ]
          },
          {
            "addr": "143ee491f",
            "instruction": "mov rcx, rdi",
            "label": "loc_143EE491F"
          },
          {
            "addr": "143ee4922",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "143ee4925",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee492a",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "143ee492d",
            "instruction": "jmp loc_143EE32CA",
            "refs": [
              {
                "addr": "0x143ee32ca",
                "name": "loc_143EE32CA"
              }
            ]
          },
          {
            "addr": "143ee4932",
            "instruction": "lea rcx, [rdi+28h]",
            "label": "loc_143EE4932"
          },
          {
            "addr": "143ee4936",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee493b",
            "instruction": "nop"
          },
          {
            "addr": "143ee493c",
            "instruction": "jmp loc_143EE3F1B",
            "refs": [
              {
                "addr": "0x143ee3f1b",
                "name": "loc_143EE3F1B"
              }
            ]
          },
          {
            "addr": "143ee4941",
            "instruction": "lea rcx, [rdi+1]",
            "label": "loc_143EE4941"
          },
          {
            "addr": "143ee4945",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee494a",
            "instruction": "nop"
          },
          {
            "addr": "143ee494b",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "143ee494e",
            "instruction": "jmp loc_143EE3F43",
            "refs": [
              {
                "addr": "0x143ee3f43",
                "name": "loc_143EE3F43"
              }
            ]
          },
          {
            "addr": "143ee4953",
            "instruction": "mov rcx, r14",
            "label": "loc_143EE4953"
          },
          {
            "addr": "143ee4956",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee495b",
            "instruction": "nop"
          },
          {
            "addr": "143ee495c",
            "instruction": "jmp loc_143EE3750",
            "refs": [
              {
                "addr": "0x143ee3750",
                "name": "loc_143EE3750"
              }
            ]
          },
          {
            "addr": "143ee4961",
            "instruction": "mov rcx, r14",
            "label": "loc_143EE4961"
          },
          {
            "addr": "143ee4964",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee4969",
            "instruction": "nop"
          },
          {
            "addr": "143ee496a",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "143ee496d",
            "instruction": "jmp loc_143EE377B",
            "refs": [
              {
                "addr": "0x143ee377b",
                "name": "loc_143EE377B"
              }
            ]
          },
          {
            "addr": "143ee4972",
            "instruction": "lea rcx, [rdi+28h]",
            "label": "loc_143EE4972"
          },
          {
            "addr": "143ee4976",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee497b",
            "instruction": "nop"
          },
          {
            "addr": "143ee497c",
            "instruction": "jmp loc_143EE342C",
            "refs": [
              {
                "addr": "0x143ee342c",
                "name": "loc_143EE342C"
              }
            ]
          },
          {
            "addr": "143ee4981",
            "instruction": "lea rcx, [rdi+1]",
            "label": "loc_143EE4981"
          },
          {
            "addr": "143ee4985",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee498a",
            "instruction": "nop"
          },
          {
            "addr": "143ee498b",
            "instruction": "xor r13d, r13d",
            "label": "loc_143EE498B"
          },
          {
            "addr": "143ee498e",
            "instruction": "jmp loc_143EE3470",
            "refs": [
              {
                "addr": "0x143ee3470",
                "name": "loc_143EE3470"
              }
            ]
          },
          {
            "addr": "143ee4993",
            "instruction": "mov [rsp+520h+Reserved], 0; Reserved",
            "label": "loc_143EE4993",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "143ee499c",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "143ee499e",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "143ee49a0",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "143ee49a3",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "143ee49a6",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "143ee49ac",
            "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
            "label": "loc_143EE49AC",
            "refs": [
              {
                "addr": "0x1408aa060",
                "name": "unknown_libname_5"
              }
            ]
          },
          {
            "addr": "143ee49b1",
            "instruction": "lea rcx, dword_1539A81C0",
            "label": "loc_143EE49B1",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "143ee49b8",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "143ee49bd",
            "instruction": "cmp cs:dword_1539A81C0, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "143ee49c4",
            "instruction": "jnz loc_143EE3B10",
            "refs": [
              {
                "addr": "0x143ee3b10",
                "name": "loc_143EE3B10"
              }
            ]
          },
          {
            "addr": "143ee49ca",
            "instruction": "lea rcx, qword_1539A8038",
            "label": "loc_143EE49CA",
            "refs": [
              {
                "addr": "0x1539a8038",
                "name": "qword_1539A8038"
              }
            ]
          },
          {
            "addr": "143ee49d1",
            "instruction": "call sub_140DEC650",
            "refs": [
              {
                "addr": "0x140dec650",
                "name": "sub_140DEC650"
              }
            ]
          },
          {
            "addr": "143ee49d6",
            "instruction": "nop"
          },
          {
            "addr": "143ee49d7",
            "instruction": "lea rcx, sub_140DED0E0; void (__cdecl *)()",
            "comments": [
              "void (__cdecl *)()"
            ],
            "refs": [
              {
                "addr": "0x140ded0e0",
                "name": "sub_140DED0E0"
              }
            ]
          },
          {
            "addr": "143ee49de",
            "instruction": "call atexit",
            "refs": [
              {
                "addr": "0x1500bae50",
                "name": "atexit"
              }
            ]
          },
          {
            "addr": "143ee49e3",
            "instruction": "lea rcx, dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "143ee49ea",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "143ee49ef",
            "instruction": "jmp loc_143EE3B10",
            "refs": [
              {
                "addr": "0x143ee3b10",
                "name": "loc_143EE3B10"
              }
            ]
          },
          {
            "addr": "143ee49f4",
            "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
            "label": "loc_143EE49F4",
            "refs": [
              {
                "addr": "0x1408aa060",
                "name": "unknown_libname_5"
              }
            ]
          },
          {
            "addr": "143ee49fa",
            "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
            "label": "loc_143EE49FA",
            "refs": [
              {
                "addr": "0x1408aa060",
                "name": "unknown_libname_5"
              }
            ]
          },
          {
            "addr": "143ee4a00",
            "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
            "label": "loc_143EE4A00",
            "refs": [
              {
                "addr": "0x1408aa060",
                "name": "unknown_libname_5"
              }
            ]
          },
          {
            "addr": "143ee4a06",
            "instruction": "mov rcx, rdi",
            "label": "loc_143EE4A06"
          },
          {
            "addr": "143ee4a09",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee4a0e",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "143ee4a10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4A10"
          },
          {
            "addr": "143ee4a15",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4a16",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4a18",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4a1a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4a1c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4a1e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4a1f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4a20",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4a21",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4a28",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4a2f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4a37",
            "instruction": "lea rcx, dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "143ee4a3e",
            "instruction": "call sub_1500BE440",
            "refs": [
              {
                "addr": "0x1500be440",
                "name": "sub_1500BE440"
              }
            ]
          },
          {
            "addr": "143ee4a43",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4a4b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4a52",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4a53",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4a54",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4a55",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4a57",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4a59",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4a5b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4a5d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4a5e",
            "instruction": "retn"
          },
          {
            "addr": "143ee4a60",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4A60"
          },
          {
            "addr": "143ee4a65",
            "instruction": "push rbp"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_4F8",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x2e8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x300",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4C0",
            "offset": "0x308",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4B8",
            "offset": "0x310",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x328",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_498",
            "offset": "0x330",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_490",
            "offset": "0x338",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x340",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x348",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_468",
            "offset": "0x360",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_460",
            "offset": "0x368",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x378",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3D0",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x428",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_398",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_380",
            "offset": "0x448",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x450",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x458",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x478",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_338",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x498",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_318",
            "offset": "0x4b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x4d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x4f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x508",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x510",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x518",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_298",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x538",
            "size": "0x18",
            "type": "__int64[3]"
          },
          {
            "name": "var_278",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x558",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x568",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_258",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x578",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x588",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_218",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5e8",
            "size": "0x14",
            "type": "_BYTE[20]"
          },
          {
            "name": "var_1CC",
            "offset": "0x5fc",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x600",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C7",
            "offset": "0x601",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_1C5",
            "offset": "0x603",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C0",
            "offset": "0x608",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_19D",
            "offset": "0x62b",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_198",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x658",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_168",
            "offset": "0x660",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_160",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x670",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_150",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x688",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_138",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0x698",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_128",
            "offset": "0x6a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C8",
            "offset": "0x700",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C0",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x738",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_88",
            "offset": "0x740",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_80",
            "offset": "0x748",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Size",
            "offset": "0x758",
            "size": "0x10",
            "type": "size_t[2]"
          },
          {
            "name": "var_5A",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e0",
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
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 1600
      }
    },
    {
      "addr": "0x143EE2E40",
      "asm": {
        "name": "sub_143EE2E40",
        "start_ea": "0x143ee2e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "143ee4a66",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4a68",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4a6a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4a6c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4a6e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4a6f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4a70",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4a71",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4a78",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4a7f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4a87",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee4a8e",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee4a93",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4a9b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4aa2",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4aa3",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4aa4",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4aa5",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4aa7",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4aa9",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4aab",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4aad",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4aae",
            "instruction": "retn"
          },
          {
            "addr": "143ee4ab0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4AB0"
          },
          {
            "addr": "143ee4ab5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4ab6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4ab8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4aba",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4abc",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4abe",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4abf",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4ac0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4ac1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4ac8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4acf",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4ad7",
            "instruction": "lea rcx, [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee4ade",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "143ee4ae3",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4aeb",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4af2",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4af3",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4af4",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4af5",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4af7",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4af9",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4afb",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4afd",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4afe",
            "instruction": "retn"
          },
          {
            "addr": "143ee4b00",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4B00"
          },
          {
            "addr": "143ee4b05",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4b06",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4b08",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4b0a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4b0c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4b0e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4b0f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4b10",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4b11",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4b18",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4b1f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4b27",
            "instruction": "lea rcx, [rbp+4A0h+var_1C0]"
          },
          {
            "addr": "143ee4b2e",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "143ee4b33",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4b3b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4b42",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4b43",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4b44",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4b45",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4b47",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4b49",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4b4b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4b4d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4b4e",
            "instruction": "retn"
          },
          {
            "addr": "143ee4b50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4B50"
          },
          {
            "addr": "143ee4b55",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4b56",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4b58",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4b5a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4b5c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4b5e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4b5f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4b60",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4b61",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4b68",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4b6f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4b77",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee4b7e",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee4b83",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4b8b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4b92",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4b93",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4b94",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4b95",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4b97",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4b99",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4b9b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4b9d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4b9e",
            "instruction": "retn"
          },
          {
            "addr": "143ee4ba0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4BA0"
          },
          {
            "addr": "143ee4ba5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4ba6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4ba8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4baa",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4bac",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4bae",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4baf",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4bb0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4bb1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4bb8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4bbf",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4bc7",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "143ee4bcc",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "143ee4bd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4BD0"
          },
          {
            "addr": "143ee4bd5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4bd6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4bd8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4bda",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4bdc",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4bde",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4bdf",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4be0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4be1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4be8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4bef",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4bf7",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee4bfe",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "143ee4c03",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4c0b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4c12",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4c13",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4c14",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4c15",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4c17",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4c19",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4c1b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4c1d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4c1e",
            "instruction": "retn"
          },
          {
            "addr": "143ee4c20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4C20"
          },
          {
            "addr": "143ee4c25",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4c26",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4c28",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4c2a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4c2c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4c2e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4c2f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4c30",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4c31",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4c38",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4c3f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4c47",
            "instruction": "lea rax, off_1503BD700",
            "refs": [
              {
                "addr": "0x1503bd700",
                "name": "off_1503BD700"
              }
            ]
          },
          {
            "addr": "143ee4c4e",
            "instruction": "mov qword ptr [rbp+4A0h+var_198], rax"
          },
          {
            "addr": "143ee4c55",
            "instruction": "mov rcx, [rbp+4A0h+var_160]"
          },
          {
            "addr": "143ee4c5c",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee4c5f",
            "instruction": "jz short loc_143EE4C72",
            "refs": [
              {
                "addr": "0x143ee4c72",
                "name": "loc_143EE4C72"
              }
            ]
          },
          {
            "addr": "143ee4c61",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee4c64",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee4c67",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "143ee4c6c",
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
            "addr": "143ee4c72",
            "instruction": "lea rcx, [rbp+4A0h+var_150]",
            "label": "loc_143EE4C72"
          },
          {
            "addr": "143ee4c79",
            "instruction": "call sub_140E01420",
            "refs": [
              {
                "addr": "0x140e01420",
                "name": "sub_140E01420"
              }
            ]
          },
          {
            "addr": "143ee4c7e",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4c86",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4c8d",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4c8e",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4c8f",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4c90",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4c92",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4c94",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4c96",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4c98",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4c99",
            "instruction": "retn"
          },
          {
            "addr": "143ee4ca0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4CA0"
          },
          {
            "addr": "143ee4ca5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4ca6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4ca8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4caa",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4cac",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4cae",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4caf",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4cb0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4cb1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4cb8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4cbf",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4cc7",
            "instruction": "mov edx, 0B8h"
          },
          {
            "addr": "143ee4ccc",
            "instruction": "mov rcx, [rbp+4A0h+var_88]"
          },
          {
            "addr": "143ee4cd3",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee4cd8",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4ce0",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4ce7",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4ce8",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4ce9",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4cea",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4cec",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4cee",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4cf0",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4cf2",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4cf3",
            "instruction": "retn"
          },
          {
            "addr": "143ee4d00",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4D00"
          },
          {
            "addr": "143ee4d05",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4d06",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4d08",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4d0a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4d0c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4d0e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4d0f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4d10",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4d11",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4d18",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4d1f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4d27",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee4d2e",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "143ee4d33",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4d3b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4d42",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4d43",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4d44",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4d45",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4d47",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4d49",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4d4b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4d4d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4d4e",
            "instruction": "retn"
          },
          {
            "addr": "143ee4d50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4D50"
          },
          {
            "addr": "143ee4d55",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4d56",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4d58",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4d5a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4d5c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4d5e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4d5f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4d60",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4d61",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4d68",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4d6f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4d77",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee4d7e",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "143ee4d83",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4d8b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4d92",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4d93",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4d94",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4d95",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4d97",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4d99",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4d9b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4d9d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4d9e",
            "instruction": "retn"
          },
          {
            "addr": "143ee4da0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4DA0"
          },
          {
            "addr": "143ee4da5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4da6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4da8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4daa",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4dac",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4dae",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4daf",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4db0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4db1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4db8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4dbf",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4dc7",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee4dce",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "143ee4dd3",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4ddb",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4de2",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4de3",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4de4",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4de5",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4de7",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4de9",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4deb",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4ded",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4dee",
            "instruction": "retn"
          },
          {
            "addr": "143ee4df0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4DF0"
          },
          {
            "addr": "143ee4df5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4df6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4df8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4dfa",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4dfc",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4dfe",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4dff",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4e00",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4e01",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4e08",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4e0f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4e17",
            "instruction": "lea rcx, [rbp+4A0h+var_150]"
          },
          {
            "addr": "143ee4e1e",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "143ee4e23",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4e2b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4e32",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4e33",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4e34",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4e35",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4e37",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4e39",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4e3b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4e3d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4e3e",
            "instruction": "retn"
          },
          {
            "addr": "143ee4e40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4E40"
          },
          {
            "addr": "143ee4e45",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4e46",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4e48",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4e4a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4e4c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4e4e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4e4f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4e50",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4e51",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4e58",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4e5f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4e67",
            "instruction": "call __std_terminate",
            "refs": [
              {
                "addr": "0x1500cbed0",
                "name": "__std_terminate"
              }
            ]
          },
          {
            "addr": "143ee4e6c",
            "instruction": "int 3; Trap to Debugger",
            "comments": [
              "Trap to Debugger"
            ]
          },
          {
            "addr": "143ee4e70",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4E70"
          },
          {
            "addr": "143ee4e75",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4e76",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4e78",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4e7a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4e7c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4e7e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4e7f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4e80",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4e81",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4e88",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4e8f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4e97",
            "instruction": "movzx ebx, [rbp+4A0h+var_5A]"
          },
          {
            "addr": "143ee4e9e",
            "instruction": "lea rcx, [rbp+4A0h+var_290]"
          },
          {
            "addr": "143ee4ea5",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee4eaa",
            "instruction": "mov [rbp+4A0h+var_59], bl"
          },
          {
            "addr": "143ee4eb0",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4eb8",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4ebf",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4ec0",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4ec1",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4ec2",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4ec4",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4ec6",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4ec8",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4eca",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4ecb",
            "instruction": "retn"
          },
          {
            "addr": "143ee4ed0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4ED0"
          },
          {
            "addr": "143ee4ed5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4ed6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4ed8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4eda",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4edc",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4ede",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4edf",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4ee0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4ee1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4ee8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4eef",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4ef7",
            "instruction": "cmp [rbp+4A0h+var_59], 1"
          },
          {
            "addr": "143ee4efe",
            "instruction": "jnz short loc_143EE4F2A",
            "refs": [
              {
                "addr": "0x143ee4f2a",
                "name": "loc_143EE4F2A"
              }
            ]
          },
          {
            "addr": "143ee4f00",
            "instruction": "cmp [rbp+4A0h+var_3D0], 1"
          },
          {
            "addr": "143ee4f07",
            "instruction": "jnz short loc_143EE4F12",
            "refs": [
              {
                "addr": "0x143ee4f12",
                "name": "loc_143EE4F12"
              }
            ]
          },
          {
            "addr": "143ee4f09",
            "instruction": "lea rcx, [rbp+4A0h+var_450]"
          },
          {
            "addr": "143ee4f0d",
            "instruction": "call sub_140E48E90",
            "refs": [
              {
                "addr": "0x140e48e90",
                "name": "sub_140E48E90"
              }
            ]
          },
          {
            "addr": "143ee4f12",
            "instruction": "lea rcx, [rbp+4A0h+var_2D0]",
            "label": "loc_143EE4F12"
          },
          {
            "addr": "143ee4f19",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee4f1e",
            "instruction": "lea rcx, [rbp+4A0h+var_2F0]"
          },
          {
            "addr": "143ee4f25",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee4f2a",
            "instruction": "lea rcx, [rbp+4A0h+var_310]",
            "label": "loc_143EE4F2A"
          },
          {
            "addr": "143ee4f31",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee4f36",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4f3e",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4f45",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4f46",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4f47",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4f48",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4f4a",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4f4c",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4f4e",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4f50",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4f51",
            "instruction": "retn"
          },
          {
            "addr": "143ee4f60",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4F60"
          },
          {
            "addr": "143ee4f65",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee4f66",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4f68",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4f6a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4f6c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4f6e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4f6f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4f70",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4f71",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4f78",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4f7f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4f87",
            "instruction": "lea rcx, [rbp+4A0h+var_330]"
          },
          {
            "addr": "143ee4f8e",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee4f93",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4f9b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4fa2",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4fa3",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4fa4",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4fa5",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4fa7",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4fa9",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4fab",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4fad",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4fae",
            "instruction": "retn"
          },
          {
            "addr": "143ee4fb0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE4FB0"
          },
          {
            "addr": "143ee4fb5",
            "instruction": "push rbp"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_4F8",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x2e8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x300",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4C0",
            "offset": "0x308",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4B8",
            "offset": "0x310",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x328",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_498",
            "offset": "0x330",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_490",
            "offset": "0x338",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x340",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x348",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_468",
            "offset": "0x360",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_460",
            "offset": "0x368",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x378",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3D0",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x428",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_398",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_380",
            "offset": "0x448",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x450",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x458",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x478",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_338",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x498",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_318",
            "offset": "0x4b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x4d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x4f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x508",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x510",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x518",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_298",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x538",
            "size": "0x18",
            "type": "__int64[3]"
          },
          {
            "name": "var_278",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x558",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x568",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_258",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x578",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x588",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_218",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5e8",
            "size": "0x14",
            "type": "_BYTE[20]"
          },
          {
            "name": "var_1CC",
            "offset": "0x5fc",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x600",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C7",
            "offset": "0x601",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_1C5",
            "offset": "0x603",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C0",
            "offset": "0x608",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_19D",
            "offset": "0x62b",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_198",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x658",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_168",
            "offset": "0x660",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_160",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x670",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_150",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x688",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_138",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0x698",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_128",
            "offset": "0x6a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C8",
            "offset": "0x700",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C0",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x738",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_88",
            "offset": "0x740",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_80",
            "offset": "0x748",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Size",
            "offset": "0x758",
            "size": "0x10",
            "type": "size_t[2]"
          },
          {
            "name": "var_5A",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e0",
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
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "next": 2000
      }
    },
    {
      "addr": "0x143EE2E40",
      "asm": {
        "name": "sub_143EE2E40",
        "start_ea": "0x143ee2e40",
        "segment": ".text",
        "lines": [
          {
            "addr": "143ee4fb6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee4fb8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee4fba",
            "instruction": "push r13"
          },
          {
            "addr": "143ee4fbc",
            "instruction": "push r12"
          },
          {
            "addr": "143ee4fbe",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee4fbf",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee4fc0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee4fc1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee4fc8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee4fcf",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee4fd7",
            "instruction": "lea rcx, [rbp+4A0h+var_350]"
          },
          {
            "addr": "143ee4fde",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee4fe3",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee4feb",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee4ff2",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee4ff3",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee4ff4",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee4ff5",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee4ff7",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee4ff9",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee4ffb",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee4ffd",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee4ffe",
            "instruction": "retn"
          },
          {
            "addr": "143ee5000",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE5000"
          },
          {
            "addr": "143ee5005",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee5006",
            "instruction": "push r15"
          },
          {
            "addr": "143ee5008",
            "instruction": "push r14"
          },
          {
            "addr": "143ee500a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee500c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee500e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee500f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee5010",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee5011",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee5018",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee501f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee5027",
            "instruction": "lea rcx, [rbp+4A0h+var_198]"
          },
          {
            "addr": "143ee502e",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee5033",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee503b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee5042",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee5043",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee5044",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee5045",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee5047",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee5049",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee504b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee504d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee504e",
            "instruction": "retn"
          },
          {
            "addr": "143ee5050",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE5050"
          },
          {
            "addr": "143ee5055",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee5056",
            "instruction": "push r15"
          },
          {
            "addr": "143ee5058",
            "instruction": "push r14"
          },
          {
            "addr": "143ee505a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee505c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee505e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee505f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee5060",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee5061",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee5068",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee506f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee5077",
            "instruction": "lea rcx, [rbp+4A0h+var_210]"
          },
          {
            "addr": "143ee507e",
            "instruction": "call sub_140087070",
            "refs": [
              {
                "addr": "0x140087070",
                "name": "sub_140087070"
              }
            ]
          },
          {
            "addr": "143ee5083",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee508b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee5092",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee5093",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee5094",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee5095",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee5097",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee5099",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee509b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee509d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee509e",
            "instruction": "retn"
          },
          {
            "addr": "143ee50a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE50A0"
          },
          {
            "addr": "143ee50a5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee50a6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee50a8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee50aa",
            "instruction": "push r13"
          },
          {
            "addr": "143ee50ac",
            "instruction": "push r12"
          },
          {
            "addr": "143ee50ae",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee50af",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee50b0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee50b1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee50b8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee50bf",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee50c7",
            "instruction": "lea rcx, [rbp+4A0h+var_3C8]"
          },
          {
            "addr": "143ee50ce",
            "instruction": "call sub_140B713E0",
            "refs": [
              {
                "addr": "0x140b713e0",
                "name": "sub_140B713E0"
              }
            ]
          },
          {
            "addr": "143ee50d3",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee50db",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee50e2",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee50e3",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee50e4",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee50e5",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee50e7",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee50e9",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee50eb",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee50ed",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee50ee",
            "instruction": "retn"
          },
          {
            "addr": "143ee50f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE50F0"
          },
          {
            "addr": "143ee50f5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee50f6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee50f8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee50fa",
            "instruction": "push r13"
          },
          {
            "addr": "143ee50fc",
            "instruction": "push r12"
          },
          {
            "addr": "143ee50fe",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee50ff",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee5100",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee5101",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee5108",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee510f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee5117",
            "instruction": "lea rcx, [rbp+4A0h+var_370]"
          },
          {
            "addr": "143ee511e",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee5123",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee512b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee5132",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee5133",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee5134",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee5135",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee5137",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee5139",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee513b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee513d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee513e",
            "instruction": "retn"
          },
          {
            "addr": "143ee5140",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE5140"
          },
          {
            "addr": "143ee5145",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee5146",
            "instruction": "push r15"
          },
          {
            "addr": "143ee5148",
            "instruction": "push r14"
          },
          {
            "addr": "143ee514a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee514c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee514e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee514f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee5150",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee5151",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee5158",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee515f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee5167",
            "instruction": "lea rcx, [rbp+4A0h+var_2B0]"
          },
          {
            "addr": "143ee516e",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee5173",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee517b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee5182",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee5183",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee5184",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee5185",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee5187",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee5189",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee518b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee518d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee518e",
            "instruction": "retn"
          },
          {
            "addr": "143ee5190",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE5190"
          },
          {
            "addr": "143ee5195",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee5196",
            "instruction": "push r15"
          },
          {
            "addr": "143ee5198",
            "instruction": "push r14"
          },
          {
            "addr": "143ee519a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee519c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee519e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee519f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee51a0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee51a1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee51a8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee51af",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee51b7",
            "instruction": "lea rcx, [rbp+4A0h+var_1C0]"
          },
          {
            "addr": "143ee51be",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "143ee51c3",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee51cb",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee51d2",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee51d3",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee51d4",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee51d5",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee51d7",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee51d9",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee51db",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee51dd",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee51de",
            "instruction": "retn"
          },
          {
            "addr": "143ee51e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE51E0"
          },
          {
            "addr": "143ee51e5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee51e6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee51e8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee51ea",
            "instruction": "push r13"
          },
          {
            "addr": "143ee51ec",
            "instruction": "push r12"
          },
          {
            "addr": "143ee51ee",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee51ef",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee51f0",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee51f1",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee51f8",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee51ff",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee5207",
            "instruction": "mov rcx, qword ptr [rbp+4A0h+var_250]"
          },
          {
            "addr": "143ee520e",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee5211",
            "instruction": "jz short loc_143EE5220",
            "refs": [
              {
                "addr": "0x143ee5220",
                "name": "loc_143EE5220"
              }
            ]
          },
          {
            "addr": "143ee5213",
            "instruction": "mov rax, [rbp+4A0h+var_258]"
          },
          {
            "addr": "143ee521a",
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
            "addr": "143ee5220",
            "instruction": "movaps xmm6, [rsp+120h+var_50]",
            "label": "loc_143EE5220"
          },
          {
            "addr": "143ee5228",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee522f",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee5230",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee5231",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee5232",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee5234",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee5236",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee5238",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee523a",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee523b",
            "instruction": "retn"
          },
          {
            "addr": "143ee5240",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE5240"
          },
          {
            "addr": "143ee5245",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee5246",
            "instruction": "push r15"
          },
          {
            "addr": "143ee5248",
            "instruction": "push r14"
          },
          {
            "addr": "143ee524a",
            "instruction": "push r13"
          },
          {
            "addr": "143ee524c",
            "instruction": "push r12"
          },
          {
            "addr": "143ee524e",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee524f",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee5250",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee5251",
            "instruction": "sub rsp, 0E8h"
          },
          {
            "addr": "143ee5258",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee525f",
            "instruction": "movaps [rsp+120h+var_50], xmm6"
          },
          {
            "addr": "143ee5267",
            "instruction": "lea rcx, [rbp+4A0h+var_80]"
          },
          {
            "addr": "143ee526e",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee5273",
            "instruction": "movaps xmm6, [rsp+120h+var_50]"
          },
          {
            "addr": "143ee527b",
            "instruction": "add rsp, 0E8h"
          },
          {
            "addr": "143ee5282",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee5283",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee5284",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee5285",
            "instruction": "pop r12"
          },
          {
            "addr": "143ee5287",
            "instruction": "pop r13"
          },
          {
            "addr": "143ee5289",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee528b",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee528d",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee528e",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_4F8",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x2d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E8",
            "offset": "0x2e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x2e8",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D8",
            "offset": "0x2f0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x2f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4C8",
            "offset": "0x300",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4C0",
            "offset": "0x308",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4B8",
            "offset": "0x310",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_4B0",
            "offset": "0x318",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A8",
            "offset": "0x320",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x328",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_498",
            "offset": "0x330",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_490",
            "offset": "0x338",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_488",
            "offset": "0x340",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_480",
            "offset": "0x348",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x350",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x358",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_468",
            "offset": "0x360",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_460",
            "offset": "0x368",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_458",
            "offset": "0x370",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_450",
            "offset": "0x378",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3D0",
            "offset": "0x3f8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x400",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3B0",
            "offset": "0x418",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x428",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_398",
            "offset": "0x430",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_390",
            "offset": "0x438",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_388",
            "offset": "0x440",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_380",
            "offset": "0x448",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_378",
            "offset": "0x450",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_370",
            "offset": "0x458",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_358",
            "offset": "0x470",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_350",
            "offset": "0x478",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_338",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_330",
            "offset": "0x498",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_318",
            "offset": "0x4b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_310",
            "offset": "0x4b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x4d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2F0",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E0",
            "offset": "0x4e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x4f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2D0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C0",
            "offset": "0x508",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x510",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_2B0",
            "offset": "0x518",
            "size": "0x18",
            "type": "char[24]"
          },
          {
            "name": "var_298",
            "offset": "0x530",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_290",
            "offset": "0x538",
            "size": "0x18",
            "type": "__int64[3]"
          },
          {
            "name": "var_278",
            "offset": "0x550",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x558",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x568",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_258",
            "offset": "0x570",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_250",
            "offset": "0x578",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x588",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_230",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Src",
            "offset": "0x5a8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_218",
            "offset": "0x5b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_210",
            "offset": "0x5b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_208",
            "offset": "0x5c0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_200",
            "offset": "0x5c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F0",
            "offset": "0x5d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x5e8",
            "size": "0x14",
            "type": "_BYTE[20]"
          },
          {
            "name": "var_1CC",
            "offset": "0x5fc",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x600",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C7",
            "offset": "0x601",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_1C5",
            "offset": "0x603",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1C0",
            "offset": "0x608",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_19D",
            "offset": "0x62b",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_198",
            "offset": "0x630",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_188",
            "offset": "0x640",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x648",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_170",
            "offset": "0x658",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_168",
            "offset": "0x660",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_160",
            "offset": "0x668",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0x670",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_150",
            "offset": "0x678",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_140",
            "offset": "0x688",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_138",
            "offset": "0x690",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0x698",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_128",
            "offset": "0x6a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C8",
            "offset": "0x700",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_C0",
            "offset": "0x708",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x718",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x720",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x738",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_88",
            "offset": "0x740",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_80",
            "offset": "0x748",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Size",
            "offset": "0x758",
            "size": "0x10",
            "type": "size_t[2]"
          },
          {
            "name": "var_5A",
            "offset": "0x76e",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_59",
            "offset": "0x76f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_58",
            "offset": "0x770",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x7c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x7d0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x7e0",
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
      "instruction_count": 226,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
