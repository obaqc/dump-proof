# RequestNetworkSettings reader assembly capture

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Offset 0; inspect cursor for completeness.

```json
{
  "assembly": {
    "addr": "0x146C7D720",
    "asm": {
      "name": "sub_146C7D720",
      "start_ea": "0x146c7d720",
      "segment": ".text",
      "lines": [
        {
          "addr": "146c7d720",
          "instruction": "push rbp",
          "label": "sub_146C7D720"
        },
        {
          "addr": "146c7d721",
          "instruction": "push r15"
        },
        {
          "addr": "146c7d723",
          "instruction": "push r14"
        },
        {
          "addr": "146c7d725",
          "instruction": "push r12"
        },
        {
          "addr": "146c7d727",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7d728",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7d729",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7d72a",
          "instruction": "sub rsp, 250h"
        },
        {
          "addr": "146c7d731",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "146c7d739",
          "instruction": "movaps [rbp+200h+var_40], xmm9"
        },
        {
          "addr": "146c7d741",
          "instruction": "movaps [rbp+200h+var_50], xmm8"
        },
        {
          "addr": "146c7d749",
          "instruction": "movaps [rbp+200h+var_60], xmm7"
        },
        {
          "addr": "146c7d750",
          "instruction": "movaps [rbp+200h+var_70], xmm6"
        },
        {
          "addr": "146c7d757",
          "instruction": "mov [rbp+200h+var_78], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "146c7d762",
          "instruction": "mov r14, r9"
        },
        {
          "addr": "146c7d765",
          "instruction": "mov rbx, r8"
        },
        {
          "addr": "146c7d768",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "146c7d76b",
          "instruction": "mov r12, rcx"
        },
        {
          "addr": "146c7d76e",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "146c7d771",
          "instruction": "mov rax, [rax+60h]"
        },
        {
          "addr": "146c7d775",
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
          "addr": "146c7d77b",
          "instruction": "mov r15d, eax"
        },
        {
          "addr": "146c7d77e",
          "instruction": "lea rdi, [r12+30h]"
        },
        {
          "addr": "146c7d783",
          "instruction": "mov rax, [r12]"
        },
        {
          "addr": "146c7d787",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "146c7d78b",
          "instruction": "mov rcx, r12"
        },
        {
          "addr": "146c7d78e",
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
          "addr": "146c7d794",
          "instruction": "lea eax, [r15-3]"
        },
        {
          "addr": "146c7d798",
          "instruction": "cmp eax, 2"
        },
        {
          "addr": "146c7d79b",
          "instruction": "jb short loc_146C7D7A3",
          "refs": [
            {
              "addr": "0x146c7d7a3",
              "name": "loc_146C7D7A3"
            }
          ]
        },
        {
          "addr": "146c7d79d",
          "instruction": "cmp r15d, 5"
        },
        {
          "addr": "146c7d7a1",
          "instruction": "jnz short loc_146C7D7E7",
          "refs": [
            {
              "addr": "0x146c7d7e7",
              "name": "loc_146C7D7E7"
            }
          ]
        },
        {
          "addr": "146c7d7a3",
          "instruction": "mov rcx, rsi",
          "label": "loc_146C7D7A3"
        },
        {
          "addr": "146c7d7a6",
          "instruction": "mov rdx, r14"
        },
        {
          "addr": "146c7d7a9",
          "instruction": "mov r8, rbx"
        },
        {
          "addr": "146c7d7ac",
          "instruction": "mov r9, rdi"
        },
        {
          "addr": "146c7d7af",
          "instruction": "call sub_146D515F0",
          "refs": [
            {
              "addr": "0x146d515f0",
              "name": "sub_146D515F0"
            }
          ]
        },
        {
          "addr": "146c7d7b4",
          "instruction": "mov rax, rsi",
          "label": "loc_146C7D7B4"
        },
        {
          "addr": "146c7d7b7",
          "instruction": "movaps xmm6, [rbp+200h+var_70]"
        },
        {
          "addr": "146c7d7be",
          "instruction": "movaps xmm7, [rbp+200h+var_60]"
        },
        {
          "addr": "146c7d7c5",
          "instruction": "movaps xmm8, [rbp+200h+var_50]"
        },
        {
          "addr": "146c7d7cd",
          "instruction": "movaps xmm9, [rbp+200h+var_40]"
        },
        {
          "addr": "146c7d7d5",
          "instruction": "add rsp, 250h"
        },
        {
          "addr": "146c7d7dc",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7d7dd",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7d7de",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7d7df",
          "instruction": "pop r12"
        },
        {
          "addr": "146c7d7e1",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7d7e3",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7d7e5",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7d7e6",
          "instruction": "retn"
        },
        {
          "addr": "146c7d7e7",
          "instruction": "lea rdx, [rbp+200h+var_120]",
          "label": "loc_146C7D7E7"
        },
        {
          "addr": "146c7d7ee",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "146c7d7f1",
          "instruction": "call sub_141110730",
          "refs": [
            {
              "addr": "0x141110730",
              "name": "sub_141110730"
            }
          ]
        },
        {
          "addr": "146c7d7f6",
          "instruction": "movzx eax, [rbp+200h+var_E0]"
        },
        {
          "addr": "146c7d7fd",
          "instruction": "mov [rbp+200h+var_80], al"
        },
        {
          "addr": "146c7d803",
          "instruction": "test al, al"
        },
        {
          "addr": "146c7d805",
          "instruction": "jz short loc_146C7D82E",
          "refs": [
            {
              "addr": "0x146c7d82e",
              "name": "loc_146C7D82E"
            }
          ]
        },
        {
          "addr": "146c7d807",
          "instruction": "mov eax, dword ptr [rbp+200h+var_120]"
        },
        {
          "addr": "146c7d80d",
          "instruction": "cmp eax, 8D3h"
        },
        {
          "addr": "146c7d812",
          "instruction": "jz short loc_146C7D81C",
          "refs": [
            {
              "addr": "0x146c7d81c",
              "name": "loc_146C7D81C"
            }
          ]
        },
        {
          "addr": "146c7d814",
          "instruction": "mov rcx, [rbx+30h]"
        },
        {
          "addr": "146c7d818",
          "instruction": "mov [rbx+38h], rcx"
        },
        {
          "addr": "146c7d81c",
          "instruction": "mov [rbp+200h+var_130], 1",
          "label": "loc_146C7D81C"
        },
        {
          "addr": "146c7d823",
          "instruction": "mov dword ptr [rbp+200h+var_170], eax"
        },
        {
          "addr": "146c7d829",
          "instruction": "jmp loc_146C7DAE9",
          "refs": [
            {
              "addr": "0x146c7dae9",
              "name": "loc_146C7DAE9"
            }
          ]
        },
        {
          "addr": "146c7d82e",
          "instruction": "movups xmm0, [rbp+200h+var_120]",
          "label": "loc_146C7D82E"
        },
        {
          "addr": "146c7d835",
          "instruction": "movups xmm1, [rbp+200h+var_110]"
        },
        {
          "addr": "146c7d83c",
          "instruction": "movups xmm2, [rbp+200h+var_100]"
        },
        {
          "addr": "146c7d843",
          "instruction": "movups xmm3, [rbp+200h+var_F0]"
        },
        {
          "addr": "146c7d84a",
          "instruction": "movaps [rbp+200h+var_C0], xmm0"
        },
        {
          "addr": "146c7d851",
          "instruction": "lea rbx, [rbp+200h+var_B0]"
        },
        {
          "addr": "146c7d858",
          "instruction": "lea rcx, [rbp+200h+var_110]"
        },
        {
          "addr": "146c7d85f",
          "instruction": "movaps [rbp+200h+var_B0], xmm1"
        },
        {
          "addr": "146c7d866",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7d869",
          "instruction": "movups [rbp+200h+var_110], xmm0"
        },
        {
          "addr": "146c7d870",
          "instruction": "movups [rbp+200h+var_100], xmm0"
        },
        {
          "addr": "146c7d877",
          "instruction": "movaps [rbp+200h+var_A0], xmm2"
        },
        {
          "addr": "146c7d87e",
          "instruction": "movups [rbp+200h+var_F0], xmm0"
        },
        {
          "addr": "146c7d885",
          "instruction": "movaps [rbp+200h+var_90], xmm3"
        },
        {
          "addr": "146c7d88c",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7d891",
          "instruction": "movups xmm0, cs:xmmword_150568890",
          "refs": [
            {
              "addr": "0x150568890",
              "name": "xmmword_150568890"
            }
          ]
        },
        {
          "addr": "146c7d898",
          "instruction": "movaps [rbp+200h+var_110], xmm0"
        },
        {
          "addr": "146c7d89f",
          "instruction": "movups xmm1, xmmword ptr cs:byte_150568880",
          "refs": [
            {
              "addr": "0x150568880",
              "name": "byte_150568880"
            }
          ]
        },
        {
          "addr": "146c7d8a6",
          "instruction": "movaps [rbp+200h+var_120], xmm1"
        },
        {
          "addr": "146c7d8ad",
          "instruction": "mov [rbp+200h+var_D0], 0"
        },
        {
          "addr": "146c7d8b4",
          "instruction": "mov rdx, qword ptr [rbp+200h+var_B0+8]"
        },
        {
          "addr": "146c7d8bb",
          "instruction": "cmp rdx, qword ptr [rbp+200h+var_A0]"
        },
        {
          "addr": "146c7d8c2",
          "instruction": "jz short loc_146C7D8D9",
          "refs": [
            {
              "addr": "0x146c7d8d9",
              "name": "loc_146C7D8D9"
            }
          ]
        },
        {
          "addr": "146c7d8c4",
          "instruction": "movups xmmword ptr [rdx+10h], xmm0"
        },
        {
          "addr": "146c7d8c8",
          "instruction": "movups xmmword ptr [rdx], xmm1"
        },
        {
          "addr": "146c7d8cb",
          "instruction": "mov byte ptr [rdx+50h], 0"
        },
        {
          "addr": "146c7d8cf",
          "instruction": "add qword ptr [rbp+200h+var_B0+8], 58h ; 'X'"
        },
        {
          "addr": "146c7d8d7",
          "instruction": "jmp short loc_146C7D937",
          "refs": [
            {
              "addr": "0x146c7d937",
              "name": "loc_146C7D937"
            }
          ]
        },
        {
          "addr": "146c7d8d9",
          "instruction": "lea r8, [rbp+200h+var_120]",
          "label": "loc_146C7D8D9"
        },
        {
          "addr": "146c7d8e0",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "146c7d8e3",
          "instruction": "call sub_1408E9DB0",
          "refs": [
            {
              "addr": "0x1408e9db0",
              "name": "sub_1408E9DB0"
            }
          ]
        },
        {
          "addr": "146c7d8e8",
          "instruction": "nop"
        },
        {
          "addr": "146c7d8e9",
          "instruction": "cmp [rbp+200h+var_D0], 1"
        },
        {
          "addr": "146c7d8f0",
          "instruction": "jnz short loc_146C7D937",
          "refs": [
            {
              "addr": "0x146c7d937",
              "name": "loc_146C7D937"
            }
          ]
        },
        {
          "addr": "146c7d8f2",
          "instruction": "mov rax, qword ptr [rbp+200h+var_F0+8]"
        },
        {
          "addr": "146c7d8f9",
          "instruction": "cmp rax, 10h"
        },
        {
          "addr": "146c7d8fd",
          "instruction": "jb short loc_146C7D937",
          "refs": [
            {
              "addr": "0x146c7d937",
              "name": "loc_146C7D937"
            }
          ]
        },
        {
          "addr": "146c7d8ff",
          "instruction": "mov rcx, qword ptr [rbp+200h+var_100]"
        },
        {
          "addr": "146c7d906",
          "instruction": "lea rdx, [rax+1]"
        },
        {
          "addr": "146c7d90a",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7d911",
          "instruction": "jb short loc_146C7D932",
          "refs": [
            {
              "addr": "0x146c7d932",
              "name": "loc_146C7D932"
            }
          ]
        },
        {
          "addr": "146c7d913",
          "instruction": "mov r8, [rcx-8]"
        },
        {
          "addr": "146c7d917",
          "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7d91b",
          "instruction": "sub rcx, r8"
        },
        {
          "addr": "146c7d91e",
          "instruction": "cmp rcx, 20h ; ' '"
        },
        {
          "addr": "146c7d922",
          "instruction": "jnb loc_146C7DFB9",
          "refs": [
            {
              "addr": "0x146c7dfb9",
              "name": "loc_146C7DFB9"
            }
          ]
        },
        {
          "addr": "146c7d928",
          "instruction": "add rax, 28h ; '('"
        },
        {
          "addr": "146c7d92c",
          "instruction": "mov rdx, rax"
        },
        {
          "addr": "146c7d92f",
          "instruction": "mov rcx, r8"
        },
        {
          "addr": "146c7d932",
          "instruction": "call sub_1500BAE10",
          "label": "loc_146C7D932",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7d937",
          "instruction": "movaps xmm0, [rbp+200h+var_C0]",
          "label": "loc_146C7D937"
        },
        {
          "addr": "146c7d93e",
          "instruction": "movaps xmm1, [rbp+200h+var_B0]"
        },
        {
          "addr": "146c7d945",
          "instruction": "movaps xmm2, [rbp+200h+var_A0]"
        },
        {
          "addr": "146c7d94c",
          "instruction": "movaps [rbp+200h+var_200], xmm0"
        },
        {
          "addr": "146c7d950",
          "instruction": "movaps [rbp+200h+var_120], xmm0"
        },
        {
          "addr": "146c7d957",
          "instruction": "lea rcx, [rbp+200h+var_110]"
        },
        {
          "addr": "146c7d95e",
          "instruction": "xorps xmm3, xmm3"
        },
        {
          "addr": "146c7d961",
          "instruction": "movaps [rbp+200h+var_1F0], xmm3"
        },
        {
          "addr": "146c7d965",
          "instruction": "movaps [rbp+200h+var_1E0], xmm3"
        },
        {
          "addr": "146c7d969",
          "instruction": "movaps [rbp+200h+var_1D0], xmm3"
        },
        {
          "addr": "146c7d96d",
          "instruction": "mov [rbp+200h+var_130], 0"
        },
        {
          "addr": "146c7d974",
          "instruction": "movaps [rbp+200h+var_170], xmm0"
        },
        {
          "addr": "146c7d97b",
          "instruction": "movaps [rbp+200h+var_110], xmm3"
        },
        {
          "addr": "146c7d982",
          "instruction": "mov qword ptr [rbp+200h+var_100], 0"
        },
        {
          "addr": "146c7d98d",
          "instruction": "movaps [rbp+200h+var_160], xmm1"
        },
        {
          "addr": "146c7d994",
          "instruction": "movups [rbp+200h+var_100+8], xmm3"
        },
        {
          "addr": "146c7d99b",
          "instruction": "mov qword ptr [rbp+200h+var_F0+8], 0"
        },
        {
          "addr": "146c7d9a6",
          "instruction": "movaps [rbp+200h+var_B0], xmm3"
        },
        {
          "addr": "146c7d9ad",
          "instruction": "movaps [rbp+200h+var_A0], xmm3"
        },
        {
          "addr": "146c7d9b4",
          "instruction": "movaps [rbp+200h+var_150], xmm2"
        },
        {
          "addr": "146c7d9bb",
          "instruction": "movaps xmm0, [rbp+200h+var_90]"
        },
        {
          "addr": "146c7d9c2",
          "instruction": "movaps [rbp+200h+var_90], xmm3"
        },
        {
          "addr": "146c7d9c9",
          "instruction": "movaps [rbp+200h+var_140], xmm0"
        },
        {
          "addr": "146c7d9d0",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7d9d5",
          "instruction": "mov r15, qword ptr [rbp+200h+var_1E0+8]"
        },
        {
          "addr": "146c7d9d9",
          "instruction": "test r15, r15"
        },
        {
          "addr": "146c7d9dc",
          "instruction": "jz short loc_146C7DA4B",
          "refs": [
            {
              "addr": "0x146c7da4b",
              "name": "loc_146C7DA4B"
            }
          ]
        },
        {
          "addr": "146c7d9de",
          "instruction": "lea r14, [rbp+200h+var_1E0+8]"
        },
        {
          "addr": "146c7d9e2",
          "instruction": "mov r12, qword ptr [rbp+200h+var_1D0]"
        },
        {
          "addr": "146c7d9e6",
          "instruction": "cmp r15, r12"
        },
        {
          "addr": "146c7d9e9",
          "instruction": "jz short loc_146C7DA08",
          "refs": [
            {
              "addr": "0x146c7da08",
              "name": "loc_146C7DA08"
            }
          ]
        },
        {
          "addr": "146c7d9eb",
          "instruction": "nop dword ptr [rax+rax+00h]"
        },
        {
          "addr": "146c7d9f0",
          "instruction": "mov rcx, r14",
          "label": "loc_146C7D9F0"
        },
        {
          "addr": "146c7d9f3",
          "instruction": "mov rdx, r15"
        },
        {
          "addr": "146c7d9f6",
          "instruction": "call sub_1408D8380",
          "refs": [
            {
              "addr": "0x1408d8380",
              "name": "sub_1408D8380"
            }
          ]
        },
        {
          "addr": "146c7d9fb",
          "instruction": "add r15, 40h ; '@'"
        },
        {
          "addr": "146c7d9ff",
          "instruction": "cmp r15, r12"
        },
        {
          "addr": "146c7da02",
          "instruction": "jnz short loc_146C7D9F0",
          "refs": [
            {
              "addr": "0x146c7d9f0",
              "name": "loc_146C7D9F0"
            }
          ]
        },
        {
          "addr": "146c7da04",
          "instruction": "mov r15, qword ptr [rbp+200h+var_1E0+8]"
        },
        {
          "addr": "146c7da08",
          "instruction": "mov rdx, qword ptr [rbp+200h+var_1D0+8]",
          "label": "loc_146C7DA08"
        },
        {
          "addr": "146c7da0c",
          "instruction": "sub rdx, r15"
        },
        {
          "addr": "146c7da0f",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7da16",
          "instruction": "jb short loc_146C7DA34",
          "refs": [
            {
              "addr": "0x146c7da34",
              "name": "loc_146C7DA34"
            }
          ]
        },
        {
          "addr": "146c7da18",
          "instruction": "mov rax, [r15-8]"
        },
        {
          "addr": "146c7da1c",
          "instruction": "add r15, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7da20",
          "instruction": "sub r15, rax"
        },
        {
          "addr": "146c7da23",
          "instruction": "cmp r15, 20h ; ' '"
        },
        {
          "addr": "146c7da27",
          "instruction": "jnb loc_146C7DFB9",
          "refs": [
            {
              "addr": "0x146c7dfb9",
              "name": "loc_146C7DFB9"
            }
          ]
        },
        {
          "addr": "146c7da2d",
          "instruction": "or rdx, 27h"
        },
        {
          "addr": "146c7da31",
          "instruction": "mov r15, rax"
        },
        {
          "addr": "146c7da34",
          "instruction": "mov rcx, r15",
          "label": "loc_146C7DA34"
        },
        {
          "addr": "146c7da37",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7da3c",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7da3f",
          "instruction": "movups xmmword ptr [r14], xmm0"
        },
        {
          "addr": "146c7da43",
          "instruction": "mov qword ptr [r14+10h], 0"
        },
        {
          "addr": "146c7da4b",
          "instruction": "lea rcx, [rbp+200h+var_1F0]",
          "label": "loc_146C7DA4B"
        },
        {
          "addr": "146c7da4f",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7da54",
          "instruction": "test [rbp+200h+var_80], 1"
        },
        {
          "addr": "146c7da5b",
          "instruction": "jnz loc_146C7DAE9",
          "refs": [
            {
              "addr": "0x146c7dae9",
              "name": "loc_146C7DAE9"
            }
          ]
        },
        {
          "addr": "146c7da61",
          "instruction": "mov r15, qword ptr [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7da68",
          "instruction": "test r15, r15"
        },
        {
          "addr": "146c7da6b",
          "instruction": "jz short loc_146C7DAE1",
          "refs": [
            {
              "addr": "0x146c7dae1",
              "name": "loc_146C7DAE1"
            }
          ]
        },
        {
          "addr": "146c7da6d",
          "instruction": "lea r14, [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7da74",
          "instruction": "mov r12, qword ptr [rbp+200h+var_90]"
        },
        {
          "addr": "146c7da7b",
          "instruction": "cmp r15, r12"
        },
        {
          "addr": "146c7da7e",
          "instruction": "jz short loc_146C7DA9B",
          "refs": [
            {
              "addr": "0x146c7da9b",
              "name": "loc_146C7DA9B"
            }
          ]
        },
        {
          "addr": "146c7da80",
          "instruction": "mov rcx, r14",
          "label": "loc_146C7DA80"
        },
        {
          "addr": "146c7da83",
          "instruction": "mov rdx, r15"
        },
        {
          "addr": "146c7da86",
          "instruction": "call sub_1408D8380",
          "refs": [
            {
              "addr": "0x1408d8380",
              "name": "sub_1408D8380"
            }
          ]
        },
        {
          "addr": "146c7da8b",
          "instruction": "add r15, 40h ; '@'"
        },
        {
          "addr": "146c7da8f",
          "instruction": "cmp r15, r12"
        },
        {
          "addr": "146c7da92",
          "instruction": "jnz short loc_146C7DA80",
          "refs": [
            {
              "addr": "0x146c7da80",
              "name": "loc_146C7DA80"
            }
          ]
        },
        {
          "addr": "146c7da94",
          "instruction": "mov r15, qword ptr [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7da9b",
          "instruction": "mov rdx, qword ptr [rbp+200h+var_90+8]",
          "label": "loc_146C7DA9B"
        },
        {
          "addr": "146c7daa2",
          "instruction": "sub rdx, r15"
        },
        {
          "addr": "146c7daa5",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7daac",
          "instruction": "jb short loc_146C7DACA",
          "refs": [
            {
              "addr": "0x146c7daca",
              "name": "loc_146C7DACA"
            }
          ]
        },
        {
          "addr": "146c7daae",
          "instruction": "mov rax, [r15-8]"
        },
        {
          "addr": "146c7dab2",
          "instruction": "add r15, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7dab6",
          "instruction": "sub r15, rax"
        },
        {
          "addr": "146c7dab9",
          "instruction": "cmp r15, 20h ; ' '"
        },
        {
          "addr": "146c7dabd",
          "instruction": "jnb loc_146C7DFB9",
          "refs": [
            {
              "addr": "0x146c7dfb9",
              "name": "loc_146C7DFB9"
            }
          ]
        },
        {
          "addr": "146c7dac3",
          "instruction": "or rdx, 27h"
        },
        {
          "addr": "146c7dac7",
          "instruction": "mov r15, rax"
        },
        {
          "addr": "146c7daca",
          "instruction": "mov rcx, r15",
          "label": "loc_146C7DACA"
        },
        {
          "addr": "146c7dacd",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7dad2",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7dad5",
          "instruction": "movups xmmword ptr [r14], xmm0"
        },
        {
          "addr": "146c7dad9",
          "instruction": "mov qword ptr [r14+10h], 0"
        },
        {
          "addr": "146c7dae1",
          "instruction": "mov rcx, rbx",
          "label": "loc_146C7DAE1"
        },
        {
          "addr": "146c7dae4",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7dae9",
          "instruction": "movzx eax, [rbp+200h+var_130]",
          "label": "loc_146C7DAE9"
        },
        {
          "addr": "146c7daf0",
          "instruction": "mov [rbp+200h+var_210], al"
        },
        {
          "addr": "146c7daf3",
          "instruction": "test al, 1"
        },
        {
          "addr": "146c7daf5",
          "instruction": "jz short loc_146C7DB29",
          "refs": [
            {
              "addr": "0x146c7db29",
              "name": "loc_146C7DB29"
            }
          ]
        },
        {
          "addr": "146c7daf7",
          "instruction": "mov eax, dword ptr [rbp+200h+var_170]"
        },
        {
          "addr": "146c7dafd",
          "instruction": "mov [rdi], eax"
        },
        {
          "addr": "146c7daff",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7db02",
          "instruction": "movaps [rbp+200h+var_190], xmm0"
        },
        {
          "addr": "146c7db06",
          "instruction": "movaps [rbp+200h+var_1A0], xmm0"
        },
        {
          "addr": "146c7db0a",
          "instruction": "movaps [rbp+200h+var_1B0], xmm0"
        },
        {
          "addr": "146c7db0e",
          "instruction": "movaps [rbp+200h+var_1C0], xmm0"
        },
        {
          "addr": "146c7db12",
          "instruction": "mov [rbp+200h+var_180], 0"
        },
        {
          "addr": "146c7db1d",
          "instruction": "mov byte ptr [rbp+200h+var_180], 1"
        },
        {
          "addr": "146c7db24",
          "instruction": "jmp loc_146C7DD88",
          "refs": [
            {
              "addr": "0x146c7dd88",
              "name": "loc_146C7DD88"
            }
          ]
        },
        {
          "addr": "146c7db29",
          "instruction": "movaps xmm0, [rbp+200h+var_170]",
          "label": "loc_146C7DB29"
        },
        {
          "addr": "146c7db30",
          "instruction": "movaps xmm6, [rbp+200h+var_160]"
        },
        {
          "addr": "146c7db37",
          "instruction": "movaps [rbp+200h+var_250], xmm0"
        },
        {
          "addr": "146c7db3b",
          "instruction": "lea rcx, [rbp+200h+var_160]"
        },
        {
          "addr": "146c7db42",
          "instruction": "lea rdi, [rbp+200h+var_240]"
        },
        {
          "addr": "146c7db46",
          "instruction": "mov rbx, qword ptr [rbp+200h+var_160+8]"
        },
        {
          "addr": "146c7db4d",
          "instruction": "movaps xmm7, [rbp+200h+var_150]"
        },
        {
          "addr": "146c7db54",
          "instruction": "xorps xmm8, xmm8"
        },
        {
          "addr": "146c7db58",
          "instruction": "movaps [rbp+200h+var_160], xmm8"
        },
        {
          "addr": "146c7db60",
          "instruction": "mov r14, qword ptr [rbp+200h+var_150]"
        },
        {
          "addr": "146c7db67",
          "instruction": "movaps [rbp+200h+var_150], xmm8"
        },
        {
          "addr": "146c7db6f",
          "instruction": "movaps xmm9, [rbp+200h+var_140]"
        },
        {
          "addr": "146c7db77",
          "instruction": "movaps [rbp+200h+var_140], xmm8"
        },
        {
          "addr": "146c7db7f",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7db84",
          "instruction": "mov [rbp+200h+var_80], 0"
        },
        {
          "addr": "146c7db8b",
          "instruction": "movaps xmm0, [rbp+200h+var_250]"
        },
        {
          "addr": "146c7db8f",
          "instruction": "movaps [rbp+200h+var_C0], xmm0"
        },
        {
          "addr": "146c7db96",
          "instruction": "movaps [rbp+200h+var_240], xmm8"
        },
        {
          "addr": "146c7db9b",
          "instruction": "mov [rbp+200h+var_230], 0"
        },
        {
          "addr": "146c7dba3",
          "instruction": "movaps [rbp+200h+var_B0], xmm6"
        },
        {
          "addr": "146c7dbaa",
          "instruction": "movups [rbp+200h+var_228], xmm8"
        },
        {
          "addr": "146c7dbaf",
          "instruction": "mov [rbp+200h+var_218], 0"
        },
        {
          "addr": "146c7dbb7",
          "instruction": "movaps [rbp+200h+var_A0], xmm7"
        },
        {
          "addr": "146c7dbbe",
          "instruction": "movaps [rbp+200h+var_90], xmm9"
        },
        {
          "addr": "146c7dbc6",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "146c7dbc9",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7dbce",
          "instruction": "lea rdi, [rbp+200h+var_B0]"
        },
        {
          "addr": "146c7dbd5",
          "instruction": "movups xmm0, cs:xmmword_1503631E0",
          "refs": [
            {
              "addr": "0x1503631e0",
              "name": "xmmword_1503631E0"
            }
          ]
        },
        {
          "addr": "146c7dbdc",
          "instruction": "movaps [rbp+200h+var_110], xmm0"
        },
        {
          "addr": "146c7dbe3",
          "instruction": "movups xmm1, xmmword ptr cs:byte_1503631D0",
          "refs": [
            {
              "addr": "0x1503631d0",
              "name": "byte_1503631D0"
            }
          ]
        },
        {
          "addr": "146c7dbea",
          "instruction": "movaps [rbp+200h+var_120], xmm1"
        },
        {
          "addr": "146c7dbf1",
          "instruction": "mov [rbp+200h+var_D0], 0"
        },
        {
          "addr": "146c7dbf8",
          "instruction": "cmp rbx, r14"
        },
        {
          "addr": "146c7dbfb",
          "instruction": "jz short loc_146C7DC15",
          "refs": [
            {
              "addr": "0x146c7dc15",
              "name": "loc_146C7DC15"
            }
          ]
        },
        {
          "addr": "146c7dbfd",
          "instruction": "movups xmmword ptr [rbx+10h], xmm0"
        },
        {
          "addr": "146c7dc01",
          "instruction": "movups xmmword ptr [rbx], xmm1"
        },
        {
          "addr": "146c7dc04",
          "instruction": "mov byte ptr [rbx+50h], 0"
        },
        {
          "addr": "146c7dc08",
          "instruction": "add rbx, 58h ; 'X'"
        },
        {
          "addr": "146c7dc0c",
          "instruction": "mov qword ptr [rbp+200h+var_B0+8], rbx"
        },
        {
          "addr": "146c7dc13",
          "instruction": "jmp short loc_146C7DC76",
          "refs": [
            {
              "addr": "0x146c7dc76",
              "name": "loc_146C7DC76"
            }
          ]
        },
        {
          "addr": "146c7dc15",
          "instruction": "lea r8, [rbp+200h+var_120]",
          "label": "loc_146C7DC15"
        },
        {
          "addr": "146c7dc1c",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "146c7dc1f",
          "instruction": "mov rdx, rbx"
        },
        {
          "addr": "146c7dc22",
          "instruction": "call sub_1408E9DB0",
          "refs": [
            {
              "addr": "0x1408e9db0",
              "name": "sub_1408E9DB0"
            }
          ]
        },
        {
          "addr": "146c7dc27",
          "instruction": "nop"
        },
        {
          "addr": "146c7dc28",
          "instruction": "cmp [rbp+200h+var_D0], 1"
        },
        {
          "addr": "146c7dc2f",
          "instruction": "jnz short loc_146C7DC76",
          "refs": [
            {
              "addr": "0x146c7dc76",
              "name": "loc_146C7DC76"
            }
          ]
        },
        {
          "addr": "146c7dc31",
          "instruction": "mov rax, qword ptr [rbp+200h+var_F0+8]"
        },
        {
          "addr": "146c7dc38",
          "instruction": "cmp rax, 10h"
        },
        {
          "addr": "146c7dc3c",
          "instruction": "jb short loc_146C7DC76",
          "refs": [
            {
              "addr": "0x146c7dc76",
              "name": "loc_146C7DC76"
            }
          ]
        },
        {
          "addr": "146c7dc3e",
          "instruction": "mov rcx, qword ptr [rbp+200h+var_100]"
        },
        {
          "addr": "146c7dc45",
          "instruction": "lea rdx, [rax+1]"
        },
        {
          "addr": "146c7dc49",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7dc50",
          "instruction": "jb short loc_146C7DC71",
          "refs": [
            {
              "addr": "0x146c7dc71",
              "name": "loc_146C7DC71"
            }
          ]
        },
        {
          "addr": "146c7dc52",
          "instruction": "mov r8, [rcx-8]"
        },
        {
          "addr": "146c7dc56",
          "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7dc5a",
          "instruction": "sub rcx, r8"
        },
        {
          "addr": "146c7dc5d",
          "instruction": "cmp rcx, 20h ; ' '"
        },
        {
          "addr": "146c7dc61",
          "instruction": "jnb loc_146C7DFB9",
          "refs": [
            {
              "addr": "0x146c7dfb9",
              "name": "loc_146C7DFB9"
            }
          ]
        },
        {
          "addr": "146c7dc67",
          "instruction": "add rax, 28h ; '('"
        },
        {
          "addr": "146c7dc6b",
          "instruction": "mov rdx, rax"
        },
        {
          "addr": "146c7dc6e",
          "instruction": "mov rcx, r8"
        },
        {
          "addr": "146c7dc71",
          "instruction": "call sub_1500BAE10",
          "label": "loc_146C7DC71",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7dc76",
          "instruction": "movaps xmm0, [rbp+200h+var_C0]",
          "label": "loc_146C7DC76"
        },
        {
          "addr": "146c7dc7d",
          "instruction": "mov rax, qword ptr [rbp+200h+var_B0]"
        },
        {
          "addr": "146c7dc84",
          "instruction": "mov rcx, qword ptr [rbp+200h+var_B0+8]"
        },
        {
          "addr": "146c7dc8b",
          "instruction": "movaps xmm1, [rbp+200h+var_A0]"
        },
        {
          "addr": "146c7dc92",
          "instruction": "movaps xmm2, [rbp+200h+var_90]"
        },
        {
          "addr": "146c7dc99",
          "instruction": "movaps [rbp+200h+var_120], xmm0"
        },
        {
          "addr": "146c7dca0",
          "instruction": "mov qword ptr [rbp+200h+var_110], rax"
        },
        {
          "addr": "146c7dca7",
          "instruction": "mov qword ptr [rbp+200h+var_110+8], rcx"
        },
        {
          "addr": "146c7dcae",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7dcb1",
          "instruction": "movaps [rbp+200h+var_B0], xmm0"
        },
        {
          "addr": "146c7dcb8",
          "instruction": "movaps [rbp+200h+var_A0], xmm0"
        },
        {
          "addr": "146c7dcbf",
          "instruction": "movaps [rbp+200h+var_100], xmm1"
        },
        {
          "addr": "146c7dcc6",
          "instruction": "movaps [rbp+200h+var_90], xmm0"
        },
        {
          "addr": "146c7dccd",
          "instruction": "movaps [rbp+200h+var_F0], xmm2"
        },
        {
          "addr": "146c7dcd4",
          "instruction": "lea rcx, [rbp+200h+var_1C0]",
          "label": "loc_146C7DCD4"
        },
        {
          "addr": "146c7dcd8",
          "instruction": "lea rdx, [rbp+200h+var_120]"
        }
      ],
      "stack_frame": [
        {
          "name": "Reserved",
          "offset": "0xa8",
          "size": "0x8",
          "type": "uintptr_t"
        },
        {
          "name": "var_250",
          "offset": "0xb8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_240",
          "offset": "0xc8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_230",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_228",
          "offset": "0xe0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_218",
          "offset": "0xf0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_210",
          "offset": "0xf8",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_200",
          "offset": "0x108",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1F0",
          "offset": "0x118",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1E0",
          "offset": "0x128",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1D0",
          "offset": "0x138",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1C0",
          "offset": "0x148",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1B0",
          "offset": "0x158",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1A0",
          "offset": "0x168",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_190",
          "offset": "0x178",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_180",
          "offset": "0x188",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_170",
          "offset": "0x198",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_160",
          "offset": "0x1a8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_150",
          "offset": "0x1b8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_140",
          "offset": "0x1c8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_130",
          "offset": "0x1d8",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_120",
          "offset": "0x1e8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_110",
          "offset": "0x1f8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_100",
          "offset": "0x208",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_F0",
          "offset": "0x218",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_E0",
          "offset": "0x228",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_D0",
          "offset": "0x238",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_C0",
          "offset": "0x248",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_B0",
          "offset": "0x258",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_A0",
          "offset": "0x268",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_90",
          "offset": "0x278",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_80",
          "offset": "0x288",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_78",
          "offset": "0x290",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_70",
          "offset": "0x298",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_60",
          "offset": "0x2a8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_50",
          "offset": "0x2b8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_40",
          "offset": "0x2c8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x308",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x310",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x320",
          "size": "0x8",
          "type": "_QWORD"
        }
      ],
      "return_type": "__int64",
      "arguments": [
        {
          "name": "arg0",
          "type": "_DWORD *"
        },
        {
          "name": "arg1",
          "type": "__int64"
        },
        {
          "name": "arg2",
          "type": "__int64"
        },
        {
          "name": "arg3",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 300,
    "total_instructions": null,
    "cursor": {
      "next": 300
    }
  }
}
```
