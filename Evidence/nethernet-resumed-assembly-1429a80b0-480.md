# NetherNet assembly 0x1429A80B0 offset 480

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
        "addr": "1429a890f",
        "instruction": "lea rbx, [rbp+130h+var_168]"
      },
      {
        "addr": "1429a8913",
        "instruction": "lea rsi, aLanReliableRet; \"[LAN] reliable retry send failed: {}\"",
        "refs": [
          {
            "addr": "0x1507e05f8",
            "name": "aLanReliableRet",
            "string": "[LAN] reliable retry send failed: {}"
          }
        ]
      },
      {
        "addr": "1429a891a",
        "instruction": "lea r14, [rbp+130h+var_178]"
      },
      {
        "addr": "1429a891e",
        "instruction": "lea r15, [rbp+130h+var_140]"
      },
      {
        "addr": "1429a8922",
        "instruction": "jmp short loc_1429A8937",
        "refs": [
          {
            "addr": "0x1429a8937",
            "name": "loc_1429A8937"
          }
        ]
      },
      {
        "addr": "1429a8924",
        "instruction": "add rax, 28h ; '('",
        "label": "loc_1429A8924"
      },
      {
        "addr": "1429a8928",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429a892b",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1429a892e",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429A892E",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429a8933",
        "instruction": "add r12, 70h ; 'p'",
        "label": "loc_1429A8933"
      },
      {
        "addr": "1429a8937",
        "instruction": "cmp r12, r13",
        "label": "loc_1429A8937"
      },
      {
        "addr": "1429a893a",
        "instruction": "jz loc_1429A8A3B",
        "refs": [
          {
            "addr": "0x1429a8a3b",
            "name": "loc_1429A8A3B"
          }
        ]
      },
      {
        "addr": "1429a8940",
        "instruction": "cmp qword ptr [r12+18h], 10h"
      },
      {
        "addr": "1429a8946",
        "instruction": "mov r9, r12"
      },
      {
        "addr": "1429a8949",
        "instruction": "jb short loc_1429A894F",
        "refs": [
          {
            "addr": "0x1429a894f",
            "name": "loc_1429A894F"
          }
        ]
      },
      {
        "addr": "1429a894b",
        "instruction": "mov r9, [r12]"
      },
      {
        "addr": "1429a894f",
        "instruction": "lea rax, [r12+20h]",
        "label": "loc_1429A894F"
      },
      {
        "addr": "1429a8954",
        "instruction": "mov rcx, [r12+10h]"
      },
      {
        "addr": "1429a8959",
        "instruction": "mov [rsp+1B0h+var_188], rax",
        "label": "loc_1429A8959"
      },
      {
        "addr": "1429a895e",
        "instruction": "mov [rsp+1B0h+Reserved], rcx"
      },
      {
        "addr": "1429a8963",
        "instruction": "mov rcx, [rbp+130h+var_70]"
      },
      {
        "addr": "1429a896a",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "1429a896d",
        "instruction": "mov r8, rdi"
      },
      {
        "addr": "1429a8970",
        "instruction": "call sub_14296F1C0",
        "refs": [
          {
            "addr": "0x14296f1c0",
            "name": "sub_14296F1C0"
          }
        ]
      },
      {
        "addr": "1429a8975",
        "instruction": "nop"
      },
      {
        "addr": "1429a8976",
        "instruction": "mov r8d, [rbp+130h+var_168]"
      },
      {
        "addr": "1429a897a",
        "instruction": "test r8d, r8d"
      },
      {
        "addr": "1429a897d",
        "instruction": "jz short loc_1429A8933",
        "refs": [
          {
            "addr": "0x1429a8933",
            "name": "loc_1429A8933"
          }
        ]
      },
      {
        "addr": "1429a897f",
        "instruction": "mov rcx, [rbp+130h+var_160]"
      },
      {
        "addr": "1429a8983",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a8986",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "1429a898a",
        "instruction": "mov rdx, rbp"
      },
      {
        "addr": "1429a898d",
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
        "addr": "1429a8993",
        "instruction": "nop"
      },
      {
        "addr": "1429a8994",
        "instruction": "cmp qword ptr [rbp+130h+var_120+8], 10h"
      },
      {
        "addr": "1429a8999",
        "instruction": "mov rax, rbp"
      },
      {
        "addr": "1429a899c",
        "instruction": "jb short loc_1429A89A2",
        "refs": [
          {
            "addr": "0x1429a89a2",
            "name": "loc_1429A89A2"
          }
        ]
      },
      {
        "addr": "1429a899e",
        "instruction": "mov rax, qword ptr [rbp+130h+var_130]"
      },
      {
        "addr": "1429a89a2",
        "instruction": "mov rcx, qword ptr [rbp+130h+var_120]",
        "label": "loc_1429A89A2"
      },
      {
        "addr": "1429a89a6",
        "instruction": "mov [rbp+130h+var_158], rax"
      },
      {
        "addr": "1429a89aa",
        "instruction": "mov [rbp+130h+var_150], rcx"
      },
      {
        "addr": "1429a89ae",
        "instruction": "mov [rbp+130h+var_140], 0Dh"
      },
      {
        "addr": "1429a89b6",
        "instruction": "lea rax, [rbp+130h+var_158]"
      },
      {
        "addr": "1429a89ba",
        "instruction": "mov [rbp+130h+var_138], rax"
      },
      {
        "addr": "1429a89be",
        "instruction": "mov [rbp+130h+var_178], rsi"
      },
      {
        "addr": "1429a89c2",
        "instruction": "mov [rbp+130h+var_170], 24h ; '$'"
      },
      {
        "addr": "1429a89ca",
        "instruction": "mov rcx, [rbp+130h+var_70]"
      },
      {
        "addr": "1429a89d1",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a89d4",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429a89d8",
        "instruction": "mov edx, 3",
        "label": "loc_1429A89D8"
      },
      {
        "addr": "1429a89dd",
        "instruction": "mov r8, r14"
      },
      {
        "addr": "1429a89e0",
        "instruction": "mov r9, r15"
      },
      {
        "addr": "1429a89e3",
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
        "addr": "1429a89e9",
        "instruction": "nop"
      },
      {
        "addr": "1429a89ea",
        "instruction": "mov rax, qword ptr [rbp+130h+var_120+8]"
      },
      {
        "addr": "1429a89ee",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429a89f2",
        "instruction": "jb loc_1429A8933",
        "refs": [
          {
            "addr": "0x1429a8933",
            "name": "loc_1429A8933"
          }
        ]
      },
      {
        "addr": "1429a89f8",
        "instruction": "mov rcx, qword ptr [rbp+130h+var_130]"
      },
      {
        "addr": "1429a89fc",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1429a8a00",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429a8a07",
        "instruction": "jb loc_1429A892E",
        "refs": [
          {
            "addr": "0x1429a892e",
            "name": "loc_1429A892E"
          }
        ]
      },
      {
        "addr": "1429a8a0d",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "1429a8a11",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429a8a15",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "1429a8a18",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429a8a1c",
        "instruction": "jb loc_1429A8924",
        "refs": [
          {
            "addr": "0x1429a8924",
            "name": "loc_1429A8924"
          }
        ]
      },
      {
        "addr": "1429a8a22",
        "instruction": "mov [rsp+1B0h+Reserved], 0; Reserved",
        "label": "loc_1429A8A22",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "1429a8a2b",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "1429a8a2d",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "1429a8a2f",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "1429a8a32",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "1429a8a35",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "1429a8a3b",
        "instruction": "mov rdi, qword ptr [rbp+130h+var_A0+8]",
        "label": "loc_1429A8A3B"
      },
      {
        "addr": "1429a8a42",
        "instruction": "mov rsi, qword ptr [rbp+130h+var_90]"
      },
      {
        "addr": "1429a8a49",
        "instruction": "nop dword ptr [rax+00000000h]"
      },
      {
        "addr": "1429a8a50",
        "instruction": "cmp rdi, rsi",
        "label": "loc_1429A8A50"
      },
      {
        "addr": "1429a8a53",
        "instruction": "mov rcx, [rbp+130h+var_70]"
      },
      {
        "addr": "1429a8a5a",
        "instruction": "jz short loc_1429A8A6B",
        "refs": [
          {
            "addr": "0x1429a8a6b",
            "name": "loc_1429A8A6B"
          }
        ]
      },
      {
        "addr": "1429a8a5c",
        "instruction": "mov rdx, rdi",
        "label": "loc_1429A8A5C"
      },
      {
        "addr": "1429a8a5f",
        "instruction": "call sub_14296C840",
        "refs": [
          {
            "addr": "0x14296c840",
            "name": "sub_14296C840"
          }
        ]
      },
      {
        "addr": "1429a8a64",
        "instruction": "nop"
      },
      {
        "addr": "1429a8a65",
        "instruction": "add rdi, 60h ; '`'"
      },
      {
        "addr": "1429a8a69",
        "instruction": "jmp short loc_1429A8A50",
        "refs": [
          {
            "addr": "0x1429a8a50",
            "name": "loc_1429A8A50"
          }
        ]
      },
      {
        "addr": "1429a8a6b",
        "instruction": "cmp byte ptr [rcx+350h], 0",
        "label": "loc_1429A8A6B"
      },
      {
        "addr": "1429a8a72",
        "instruction": "jnz short loc_1429A8AD3",
        "refs": [
          {
            "addr": "0x1429a8ad3",
            "name": "loc_1429A8AD3"
          }
        ]
      },
      {
        "addr": "1429a8a74",
        "instruction": "cmp qword ptr [rcx+320h], 0"
      },
      {
        "addr": "1429a8a7c",
        "instruction": "jz short loc_1429A8AD3",
        "refs": [
          {
            "addr": "0x1429a8ad3",
            "name": "loc_1429A8AD3"
          }
        ]
      },
      {
        "addr": "1429a8a7e",
        "instruction": "mov byte ptr [rcx+350h], 1"
      },
      {
        "addr": "1429a8a85",
        "instruction": "mov rdx, rcx"
      },
      {
        "addr": "1429a8a88",
        "instruction": "add rcx, 30h ; '0'"
      },
      {
        "addr": "1429a8a8c",
        "instruction": "mov byte ptr [rbp+130h+var_140], 0"
      },
      {
        "addr": "1429a8a90",
        "instruction": "mov qword ptr [rbp+130h+var_130], rdx"
      },
      {
        "addr": "1429a8a94",
        "instruction": "lea rax, sub_1429A61F0",
        "refs": [
          {
            "addr": "0x1429a61f0",
            "name": "sub_1429A61F0"
          }
        ]
      },
      {
        "addr": "1429a8a9b",
        "instruction": "mov qword ptr [rbp+130h+var_120], rax"
      },
      {
        "addr": "1429a8a9f",
        "instruction": "lea rax, sub_1429A80B0",
        "refs": [
          {
            "addr": "0x1429a80b0",
            "name": "sub_1429A80B0"
          }
        ]
      },
      {
        "addr": "1429a8aa6",
        "instruction": "mov qword ptr [rbp+130h+var_120+8], rax"
      },
      {
        "addr": "1429a8aaa",
        "instruction": "mov rax, [rdx+30h]"
      },
      {
        "addr": "1429a8aae",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "1429a8ab2",
        "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "1429a8ab9",
        "instruction": "lea rdx, [rbp+130h+var_158]"
      },
      {
        "addr": "1429a8abd",
        "instruction": "mov [rsp+1B0h+Reserved], rdx"
      },
      {
        "addr": "1429a8ac2",
        "instruction": "mov rdx, rbp"
      },
      {
        "addr": "1429a8ac5",
        "instruction": "lea r9, [rbp+130h+var_140]"
      },
      {
        "addr": "1429a8ac9",
        "instruction": "mov r8d, 186A0h"
      },
      {
        "addr": "1429a8acf",
        "instruction": "call r10 ; _guard_dispatch_icall_nop",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          }
        ]
      },
      {
        "addr": "1429a8ad2",
        "instruction": "nop"
      },
      {
        "addr": "1429a8ad3",
        "instruction": "lea rcx, [rbp+130h+var_A0+8]",
        "label": "loc_1429A8AD3"
      },
      {
        "addr": "1429a8ada",
        "instruction": "call sub_14299FA80",
        "refs": [
          {
            "addr": "0x14299fa80",
            "name": "sub_14299FA80"
          }
        ]
      },
      {
        "addr": "1429a8adf",
        "instruction": "mov rsi, qword ptr [rbp+130h+var_B0]"
      },
      {
        "addr": "1429a8ae6",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "1429a8ae9",
        "instruction": "jz short loc_1429A8B4F",
        "refs": [
          {
            "addr": "0x1429a8b4f",
            "name": "loc_1429A8B4F"
          }
        ]
      },
      {
        "addr": "1429a8aeb",
        "instruction": "mov rdi, qword ptr [rbp+130h+var_B0+8]"
      },
      {
        "addr": "1429a8af2",
        "instruction": "cmp rsi, rdi"
      },
      {
        "addr": "1429a8af5",
        "instruction": "jz short loc_1429A8B18",
        "refs": [
          {
            "addr": "0x1429a8b18",
            "name": "loc_1429A8B18"
          }
        ]
      },
      {
        "addr": "1429a8af7",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429a8b00",
        "instruction": "mov rcx, rsi",
        "label": "loc_1429A8B00"
      },
      {
        "addr": "1429a8b03",
        "instruction": "call sub_14020EFF0",
        "refs": [
          {
            "addr": "0x14020eff0",
            "name": "sub_14020EFF0"
          }
        ]
      },
      {
        "addr": "1429a8b08",
        "instruction": "add rsi, 70h ; 'p'"
      },
      {
        "addr": "1429a8b0c",
        "instruction": "cmp rsi, rdi"
      },
      {
        "addr": "1429a8b0f",
        "instruction": "jnz short loc_1429A8B00",
        "refs": [
          {
            "addr": "0x1429a8b00",
            "name": "loc_1429A8B00"
          }
        ]
      },
      {
        "addr": "1429a8b11",
        "instruction": "mov rsi, qword ptr [rbp+130h+var_B0]"
      },
      {
        "addr": "1429a8b18",
        "instruction": "mov rdx, qword ptr [rbp+130h+var_A0]",
        "label": "loc_1429A8B18"
      },
      {
        "addr": "1429a8b1f",
        "instruction": "sub rdx, rsi"
      },
      {
        "addr": "1429a8b22",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429a8b29",
        "instruction": "jb short loc_1429A8B47",
        "refs": [
          {
            "addr": "0x1429a8b47",
            "name": "loc_1429A8B47"
          }
        ]
      },
      {
        "addr": "1429a8b2b",
        "instruction": "mov rax, [rsi-8]"
      },
      {
        "addr": "1429a8b2f",
        "instruction": "add rsi, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429a8b33",
        "instruction": "sub rsi, rax"
      },
      {
        "addr": "1429a8b36",
        "instruction": "cmp rsi, 20h ; ' '"
      },
      {
        "addr": "1429a8b3a",
        "instruction": "jnb loc_1429A8A22",
        "refs": [
          {
            "addr": "0x1429a8a22",
            "name": "loc_1429A8A22"
          }
        ]
      },
      {
        "addr": "1429a8b40",
        "instruction": "add rdx, 27h ; '''"
      },
      {
        "addr": "1429a8b44",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "1429a8b47",
        "instruction": "mov rcx, rsi",
        "label": "loc_1429A8B47"
      },
      {
        "addr": "1429a8b4a",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429a8b4f",
        "instruction": "movaps xmm6, [rbp+130h+var_50]",
        "label": "loc_1429A8B4F"
      },
      {
        "addr": "1429a8b56",
        "instruction": "add rsp, 178h"
      },
      {
        "addr": "1429a8b5d",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8b5e",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8b5f",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8b60",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8b62",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8b64",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8b66",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8b68",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8b69",
        "instruction": "retn"
      },
      {
        "addr": "1429a8b6a",
        "instruction": "mov rcx, rsi",
        "label": "loc_1429A8B6A"
      },
      {
        "addr": "1429a8b6d",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429a8b72",
        "instruction": "nop"
      },
      {
        "addr": "1429a8b73",
        "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
        "label": "loc_1429A8B73",
        "refs": [
          {
            "addr": "0x1408aa060",
            "name": "unknown_libname_5"
          }
        ]
      },
      {
        "addr": "1429a8b79",
        "instruction": "call sub_1408AA080",
        "label": "loc_1429A8B79",
        "refs": [
          {
            "addr": "0x1408aa080",
            "name": "sub_1408AA080"
          }
        ]
      },
      {
        "addr": "1429a8b7f",
        "instruction": "call sub_1408AA080",
        "label": "loc_1429A8B7F",
        "refs": [
          {
            "addr": "0x1408aa080",
            "name": "sub_1408AA080"
          }
        ]
      },
      {
        "addr": "1429a8b90",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8B90"
      },
      {
        "addr": "1429a8b95",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8b96",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8b98",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8b9a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8b9c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a8b9e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8b9f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8ba0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8ba1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8ba5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8bac",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8bb1",
        "instruction": "mov rcx, rbp"
      },
      {
        "addr": "1429a8bb4",
        "instruction": "call sub_141727BF0",
        "refs": [
          {
            "addr": "0x141727bf0",
            "name": "sub_141727BF0"
          }
        ]
      },
      {
        "addr": "1429a8bb9",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a8bbe",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8bc2",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8bc3",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8bc4",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8bc5",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8bc7",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8bc9",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8bcb",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8bcd",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8bce",
        "instruction": "retn"
      },
      {
        "addr": "1429a8bd0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8BD0"
      },
      {
        "addr": "1429a8bd5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8bd6",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8bd8",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8bda",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8bdc",
        "instruction": "push r12"
      },
      {
        "addr": "1429a8bde",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8bdf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8be0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8be1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8be5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8bec",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8bf1",
        "instruction": "mov rcx, [rbp+130h+var_60]"
      },
      {
        "addr": "1429a8bf8",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a8bfd",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a8c02",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8c06",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8c07",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8c08",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8c09",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8c0b",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8c0d",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8c0f",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8c11",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8c12",
        "instruction": "retn"
      },
      {
        "addr": "1429a8c20",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8C20"
      },
      {
        "addr": "1429a8c25",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8c26",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8c28",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8c2a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8c2c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a8c2e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8c2f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8c30",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8c31",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8c35",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8c3c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8c41",
        "instruction": "mov rsi, [rbp+130h+var_68]"
      },
      {
        "addr": "1429a8c48",
        "instruction": "cmp rsi, [rbp+130h+var_60]"
      },
      {
        "addr": "1429a8c4f",
        "instruction": "mov rdi, [rbp+130h+var_78]"
      },
      {
        "addr": "1429a8c56",
        "instruction": "jz short loc_1429A8C72",
        "refs": [
          {
            "addr": "0x1429a8c72",
            "name": "loc_1429A8C72"
          }
        ]
      },
      {
        "addr": "1429a8c58",
        "instruction": "nop dword ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429a8c60",
        "instruction": "mov rcx, rsi",
        "label": "loc_1429A8C60"
      },
      {
        "addr": "1429a8c63",
        "instruction": "call sub_14020EFF0",
        "refs": [
          {
            "addr": "0x14020eff0",
            "name": "sub_14020EFF0"
          }
        ]
      },
      {
        "addr": "1429a8c68",
        "instruction": "add rsi, 70h ; 'p'"
      },
      {
        "addr": "1429a8c6c",
        "instruction": "add rdi, 0FFFFFFFFFFFFFF90h"
      },
      {
        "addr": "1429a8c70",
        "instruction": "jnz short loc_1429A8C60",
        "refs": [
          {
            "addr": "0x1429a8c60",
            "name": "loc_1429A8C60"
          }
        ]
      },
      {
        "addr": "1429a8c72",
        "instruction": "movaps xmm6, [rsp+80h+var_50]",
        "label": "loc_1429A8C72"
      },
      {
        "addr": "1429a8c77",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8c7b",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8c7c",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8c7d",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8c7e",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8c80",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8c82",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8c84",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8c86",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8c87",
        "instruction": "retn"
      },
      {
        "addr": "1429a8c90",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8C90"
      },
      {
        "addr": "1429a8c95",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8c96",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8c98",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8c9a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8c9c",
        "instruction": "push r12"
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
    "next": 720
  }
}
```
