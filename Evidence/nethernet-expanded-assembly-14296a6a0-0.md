# NetherNet assembly 0x14296A6A0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 118; declared 118.

```json
{
  "addr": "0x14296A6A0",
  "asm": {
    "name": "sub_14296A6A0",
    "start_ea": "0x14296a6a0",
    "segment": ".text",
    "lines": [
      {
        "addr": "14296a6a0",
        "instruction": "push r14",
        "label": "sub_14296A6A0"
      },
      {
        "addr": "14296a6a2",
        "instruction": "push rsi"
      },
      {
        "addr": "14296a6a3",
        "instruction": "push rdi"
      },
      {
        "addr": "14296a6a4",
        "instruction": "push rbx"
      },
      {
        "addr": "14296a6a5",
        "instruction": "sub rsp, 0B8h"
      },
      {
        "addr": "14296a6ac",
        "instruction": "mov rsi, rdx"
      },
      {
        "addr": "14296a6af",
        "instruction": "movzx eax, byte ptr [rcx+10h]"
      },
      {
        "addr": "14296a6b3",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "14296a6b6",
        "instruction": "jg short loc_14296A6DB",
        "refs": [
          {
            "addr": "0x14296a6db",
            "name": "loc_14296A6DB"
          }
        ]
      },
      {
        "addr": "14296a6b8",
        "instruction": "test eax, eax"
      },
      {
        "addr": "14296a6ba",
        "instruction": "jnz loc_14296A76B",
        "refs": [
          {
            "addr": "0x14296a76b",
            "name": "loc_14296A76B"
          }
        ]
      },
      {
        "addr": "14296a6c0",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14296a6c3",
        "instruction": "movups xmmword ptr [rsi], xmm0"
      },
      {
        "addr": "14296a6c6",
        "instruction": "mov qword ptr [rsi+10h], 0"
      },
      {
        "addr": "14296a6ce",
        "instruction": "mov qword ptr [rsi+18h], 0Fh"
      },
      {
        "addr": "14296a6d6",
        "instruction": "jmp loc_14296A853",
        "refs": [
          {
            "addr": "0x14296a853",
            "name": "loc_14296A853"
          }
        ]
      },
      {
        "addr": "14296a6db",
        "instruction": "cmp eax, 2",
        "label": "loc_14296A6DB"
      },
      {
        "addr": "14296a6de",
        "instruction": "jnz loc_14296A86F",
        "refs": [
          {
            "addr": "0x14296a86f",
            "name": "loc_14296A86F"
          }
        ]
      },
      {
        "addr": "14296a6e4",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14296a6e7",
        "instruction": "mov rcx, [rcx+8]"
      },
      {
        "addr": "14296a6eb",
        "instruction": "movzx edx, cx"
      },
      {
        "addr": "14296a6ee",
        "instruction": "mov r8, rcx"
      },
      {
        "addr": "14296a6f1",
        "instruction": "shr r8, 10h"
      },
      {
        "addr": "14296a6f5",
        "instruction": "shr rcx, 30h"
      },
      {
        "addr": "14296a6f9",
        "instruction": "movzx r9d, ax"
      },
      {
        "addr": "14296a6fd",
        "instruction": "mov r10d, eax"
      },
      {
        "addr": "14296a700",
        "instruction": "shr r10d, 10h"
      },
      {
        "addr": "14296a704",
        "instruction": "shr rax, 20h"
      },
      {
        "addr": "14296a708",
        "instruction": "mov [rsp+0D8h+var_88], eax"
      },
      {
        "addr": "14296a70c",
        "instruction": "mov [rsp+0D8h+var_78], r10d"
      },
      {
        "addr": "14296a711",
        "instruction": "mov [rsp+0D8h+var_68], r9d"
      },
      {
        "addr": "14296a716",
        "instruction": "mov [rsp+0D8h+var_58], ecx"
      },
      {
        "addr": "14296a71d",
        "instruction": "mov [rsp+0D8h+var_48], r8d"
      },
      {
        "addr": "14296a725",
        "instruction": "mov [rsp+0D8h+var_38], edx"
      },
      {
        "addr": "14296a72c",
        "instruction": "mov [rsp+0D8h+var_B0], 122112h"
      },
      {
        "addr": "14296a735",
        "instruction": "lea rax, [rsp+0D8h+var_88]"
      },
      {
        "addr": "14296a73a",
        "instruction": "mov [rsp+0D8h+var_A8], rax"
      },
      {
        "addr": "14296a73f",
        "instruction": "lea rax, a08x04x04x04x08; \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x\"...",
        "refs": [
          {
            "addr": "0x1507e11d0",
            "name": "a08x04x04x04x08",
            "string": "{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}"
          }
        ]
      },
      {
        "addr": "14296a746",
        "instruction": "mov [rsp+0D8h+var_98], rax"
      },
      {
        "addr": "14296a74b",
        "instruction": "mov [rsp+0D8h+var_90], 28h ; '('"
      },
      {
        "addr": "14296a754",
        "instruction": "lea rdx, [rsp+0D8h+var_98]"
      },
      {
        "addr": "14296a759",
        "instruction": "lea r8, [rsp+0D8h+var_B0]"
      },
      {
        "addr": "14296a75e",
        "instruction": "mov rcx, rsi; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296a761",
        "instruction": "call sub_140005C70",
        "refs": [
          {
            "addr": "0x140005c70",
            "name": "sub_140005C70"
          }
        ]
      },
      {
        "addr": "14296a766",
        "instruction": "jmp loc_14296A853",
        "refs": [
          {
            "addr": "0x14296a853",
            "name": "loc_14296A853"
          }
        ]
      },
      {
        "addr": "14296a76b",
        "instruction": "mov rcx, [rcx]",
        "label": "loc_14296A76B"
      },
      {
        "addr": "14296a76e",
        "instruction": "lea r8, [rsp+0D8h+var_48]"
      },
      {
        "addr": "14296a776",
        "instruction": "xor r9d, r9d"
      },
      {
        "addr": "14296a779",
        "instruction": "mov r10, 0CCCCCCCCCCCCCCCDh"
      },
      {
        "addr": "14296a783",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "14296a790",
        "instruction": "mov rax, rcx",
        "label": "loc_14296A790"
      },
      {
        "addr": "14296a793",
        "instruction": "mul r10"
      },
      {
        "addr": "14296a796",
        "instruction": "shr rdx, 3"
      },
      {
        "addr": "14296a79a",
        "instruction": "lea eax, [rdx+rdx]"
      },
      {
        "addr": "14296a79d",
        "instruction": "lea eax, [rax+rax*4]"
      },
      {
        "addr": "14296a7a0",
        "instruction": "mov r11d, ecx"
      },
      {
        "addr": "14296a7a3",
        "instruction": "sub r11d, eax"
      },
      {
        "addr": "14296a7a6",
        "instruction": "or r11b, 30h"
      },
      {
        "addr": "14296a7aa",
        "instruction": "mov [rsp+r9+0D8h+var_49], r11b"
      },
      {
        "addr": "14296a7b2",
        "instruction": "dec r9"
      },
      {
        "addr": "14296a7b5",
        "instruction": "cmp rcx, 9"
      },
      {
        "addr": "14296a7b9",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "14296a7bc",
        "instruction": "ja short loc_14296A790",
        "refs": [
          {
            "addr": "0x14296a790",
            "name": "loc_14296A790"
          }
        ]
      },
      {
        "addr": "14296a7be",
        "instruction": "mov rdi, r9"
      },
      {
        "addr": "14296a7c1",
        "instruction": "neg rdi"
      },
      {
        "addr": "14296a7c4",
        "instruction": "cmp rdi, 15h"
      },
      {
        "addr": "14296a7c8",
        "instruction": "jl short loc_14296A7DE",
        "refs": [
          {
            "addr": "0x14296a7de",
            "name": "loc_14296A7DE"
          }
        ]
      },
      {
        "addr": "14296a7ca",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14296a7cd",
        "instruction": "movups xmmword ptr [rsi], xmm0"
      },
      {
        "addr": "14296a7d0",
        "instruction": "mov eax, 0Fh"
      },
      {
        "addr": "14296a7d5",
        "instruction": "xor edi, edi"
      },
      {
        "addr": "14296a7d7",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "14296a7d9",
        "instruction": "mov r14, rsi"
      },
      {
        "addr": "14296a7dc",
        "instruction": "jmp short loc_14296A838",
        "refs": [
          {
            "addr": "0x14296a838",
            "name": "loc_14296A838"
          }
        ]
      },
      {
        "addr": "14296a7de",
        "instruction": "add r8, r9",
        "label": "loc_14296A7DE"
      },
      {
        "addr": "14296a7e1",
        "instruction": "lea rbx, [rsp+0D8h+var_B0]"
      },
      {
        "addr": "14296a7e6",
        "instruction": "mov rcx, rbx; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296a7e9",
        "instruction": "mov rdx, r8; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14296a7ec",
        "instruction": "mov r8, rdi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "14296a7ef",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "14296a7f4",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14296a7f7",
        "instruction": "movups xmmword ptr [rsi], xmm0"
      },
      {
        "addr": "14296a7fa",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "14296a7fd",
        "instruction": "js short loc_14296A874",
        "refs": [
          {
            "addr": "0x14296a874",
            "name": "loc_14296A874"
          }
        ]
      },
      {
        "addr": "14296a7ff",
        "instruction": "cmp rdi, 10h"
      },
      {
        "addr": "14296a803",
        "instruction": "jnb short loc_14296A80F",
        "refs": [
          {
            "addr": "0x14296a80f",
            "name": "loc_14296A80F"
          }
        ]
      },
      {
        "addr": "14296a805",
        "instruction": "mov eax, 0Fh"
      },
      {
        "addr": "14296a80a",
        "instruction": "mov r14, rsi"
      },
      {
        "addr": "14296a80d",
        "instruction": "jmp short loc_14296A838",
        "refs": [
          {
            "addr": "0x14296a838",
            "name": "loc_14296A838"
          }
        ]
      },
      {
        "addr": "14296a80f",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "label": "loc_14296A80F",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "14296a816",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14296a819",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14296a81d",
        "instruction": "mov edx, 20h ; ' '"
      },
      {
        "addr": "14296a822",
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
        "addr": "14296a828",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "14296a82b",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14296a82e",
        "instruction": "jz short loc_14296A863",
        "refs": [
          {
            "addr": "0x14296a863",
            "name": "loc_14296A863"
          }
        ]
      },
      {
        "addr": "14296a830",
        "instruction": "mov [rsi], r14",
        "label": "loc_14296A830"
      },
      {
        "addr": "14296a833",
        "instruction": "mov eax, 1Fh"
      },
      {
        "addr": "14296a838",
        "instruction": "mov [rsi+10h], rdi",
        "label": "loc_14296A838"
      },
      {
        "addr": "14296a83c",
        "instruction": "mov [rsi+18h], rax"
      },
      {
        "addr": "14296a840",
        "instruction": "mov rcx, r14; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296a843",
        "instruction": "mov rdx, rbx; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14296a846",
        "instruction": "mov r8, rdi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "14296a849",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "14296a84e",
        "instruction": "mov byte ptr [r14+rdi], 0"
      },
      {
        "addr": "14296a853",
        "instruction": "mov rax, rsi",
        "label": "loc_14296A853"
      },
      {
        "addr": "14296a856",
        "instruction": "add rsp, 0B8h"
      },
      {
        "addr": "14296a85d",
        "instruction": "pop rbx"
      },
      {
        "addr": "14296a85e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14296a85f",
        "instruction": "pop rsi"
      },
      {
        "addr": "14296a860",
        "instruction": "pop r14"
      },
      {
        "addr": "14296a862",
        "instruction": "retn"
      },
      {
        "addr": "14296a863",
        "instruction": "mov ecx, 20h ; ' '",
        "label": "loc_14296A863"
      },
      {
        "addr": "14296a868",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14296a86d",
        "instruction": "jmp short loc_14296A830",
        "refs": [
          {
            "addr": "0x14296a830",
            "name": "loc_14296A830"
          }
        ]
      },
      {
        "addr": "14296a86f",
        "instruction": "call sub_1408D2AB0",
        "label": "loc_14296A86F",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      },
      {
        "addr": "14296a874",
        "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
        "label": "loc_14296A874",
        "refs": [
          {
            "addr": "0x1408aa060",
            "name": "unknown_libname_5"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "var_B0",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x50",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_78",
        "offset": "0x60",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_68",
        "offset": "0x70",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_58",
        "offset": "0x80",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_49",
        "offset": "0x8f",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_48",
        "offset": "0x90",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_38",
        "offset": "0xa0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_UNKNOWN *"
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
      }
    ]
  },
  "instruction_count": 118,
  "total_instructions": 118,
  "cursor": {
    "done": true
  }
}
```
