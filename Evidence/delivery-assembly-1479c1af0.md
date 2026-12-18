# Complete paginated delivery-path assembly

Windows Client 26.70.i64; session ab1c78d6; AMD64. Each returned line-array length checked against instruction_count; advancing cursors and final done checked.

```json
{
  "addr": "0x1479C1AF0",
  "pages": [
    {
      "addr": "0x1479C1AF0",
      "asm": {
        "name": "sub_1479C1AF0",
        "start_ea": "0x1479c1af0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479c1af0",
            "instruction": "push rbp",
            "label": "sub_1479C1AF0"
          },
          {
            "addr": "1479c1af1",
            "instruction": "push r14"
          },
          {
            "addr": "1479c1af3",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c1af4",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c1af5",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c1af6",
            "instruction": "sub rsp, 1D0h"
          },
          {
            "addr": "1479c1afd",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "1479c1b05",
            "instruction": "movaps [rbp+170h+var_30], xmm6"
          },
          {
            "addr": "1479c1b0c",
            "instruction": "mov [rbp+170h+var_38], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "1479c1b17",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "1479c1b1a",
            "instruction": "mov r14, rcx"
          },
          {
            "addr": "1479c1b1d",
            "instruction": "lea rax, off_150270BF0",
            "refs": [
              {
                "addr": "0x150270bf0",
                "name": "off_150270BF0"
              }
            ]
          },
          {
            "addr": "1479c1b24",
            "instruction": "mov [rcx], rax"
          },
          {
            "addr": "1479c1b27",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c1b2e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c1b31",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c1b35",
            "instruction": "mov edx, 18h"
          },
          {
            "addr": "1479c1b3a",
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
            "addr": "1479c1b40",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c1b43",
            "instruction": "jz loc_1479C3169",
            "refs": [
              {
                "addr": "0x1479c3169",
                "name": "loc_1479C3169"
              }
            ]
          },
          {
            "addr": "1479c1b49",
            "instruction": "mov rbx, 100000001h",
            "label": "loc_1479C1B49"
          },
          {
            "addr": "1479c1b53",
            "instruction": "mov [rax+8], rbx"
          },
          {
            "addr": "1479c1b57",
            "instruction": "lea rcx, off_150270C00",
            "refs": [
              {
                "addr": "0x150270c00",
                "name": "off_150270C00"
              }
            ]
          },
          {
            "addr": "1479c1b5e",
            "instruction": "mov [rax], rcx"
          },
          {
            "addr": "1479c1b61",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "1479c1b64",
            "instruction": "add rcx, 10h"
          },
          {
            "addr": "1479c1b68",
            "instruction": "mov byte ptr [rax+10h], 1"
          },
          {
            "addr": "1479c1b6c",
            "instruction": "mov [r14+8], rcx"
          },
          {
            "addr": "1479c1b70",
            "instruction": "mov [r14+10h], rax"
          },
          {
            "addr": "1479c1b74",
            "instruction": "lea rax, off_1505B60C0",
            "refs": [
              {
                "addr": "0x1505b60c0",
                "name": "off_1505B60C0"
              }
            ]
          },
          {
            "addr": "1479c1b7b",
            "instruction": "mov [r14], rax"
          },
          {
            "addr": "1479c1b7e",
            "instruction": "lea rax, [r14+18h]"
          },
          {
            "addr": "1479c1b82",
            "instruction": "mov [rbp+170h+var_1B8], rax"
          },
          {
            "addr": "1479c1b86",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c1b89",
            "instruction": "movups xmmword ptr [r14+18h], xmm0"
          },
          {
            "addr": "1479c1b8e",
            "instruction": "mov rax, [rsi+58h]"
          },
          {
            "addr": "1479c1b92",
            "instruction": "mov [r14+18h], rax"
          },
          {
            "addr": "1479c1b96",
            "instruction": "mov rax, [rsi+60h]"
          },
          {
            "addr": "1479c1b9a",
            "instruction": "mov [rbp+170h+var_48], r14"
          },
          {
            "addr": "1479c1ba1",
            "instruction": "mov [r14+20h], rax"
          },
          {
            "addr": "1479c1ba5",
            "instruction": "movups xmmword ptr [rsi+58h], xmm0"
          },
          {
            "addr": "1479c1ba9",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c1bb0",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c1bb3",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c1bb7",
            "instruction": "mov edx, 278h",
            "label": "loc_1479C1BB7"
          },
          {
            "addr": "1479c1bbc",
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
            "addr": "1479c1bc2",
            "instruction": "nop"
          },
          {
            "addr": "1479c1bc3",
            "instruction": "mov rdi, rax",
            "label": "loc_1479C1BC3"
          },
          {
            "addr": "1479c1bc6",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c1bc9",
            "instruction": "jz loc_1479C317E",
            "refs": [
              {
                "addr": "0x1479c317e",
                "name": "loc_1479C317E"
              }
            ]
          },
          {
            "addr": "1479c1bcf",
            "instruction": "mov [rdi+8], rbx",
            "label": "loc_1479C1BCF"
          },
          {
            "addr": "1479c1bd3",
            "instruction": "lea r14, off_1505B69E0",
            "refs": [
              {
                "addr": "0x1505b69e0",
                "name": "off_1505B69E0"
              }
            ]
          },
          {
            "addr": "1479c1bda",
            "instruction": "mov [rdi], r14"
          },
          {
            "addr": "1479c1bdd",
            "instruction": "mov [rbp+170h+var_40], rdi"
          },
          {
            "addr": "1479c1be4",
            "instruction": "add rdi, 10h"
          },
          {
            "addr": "1479c1be8",
            "instruction": "mov r8d, 268h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "1479c1bee",
            "instruction": "mov rcx, rdi; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "1479c1bf1",
            "instruction": "xor edx, edx; Val",
            "comments": [
              "Val"
            ]
          },
          {
            "addr": "1479c1bf3",
            "instruction": "call memset",
            "refs": [
              {
                "addr": "0x1500cbf40",
                "name": "memset"
              }
            ]
          },
          {
            "addr": "1479c1bf8",
            "instruction": "nop"
          },
          {
            "addr": "1479c1bf9",
            "instruction": "mov rcx, rdi",
            "label": "loc_1479C1BF9"
          },
          {
            "addr": "1479c1bfc",
            "instruction": "call sub_1479FC740",
            "refs": [
              {
                "addr": "0x1479fc740",
                "name": "sub_1479FC740"
              }
            ]
          },
          {
            "addr": "1479c1c01",
            "instruction": "nop"
          },
          {
            "addr": "1479c1c02",
            "instruction": "mov rax, [rbp+170h+var_48]"
          },
          {
            "addr": "1479c1c09",
            "instruction": "lea rcx, [rax+28h]"
          },
          {
            "addr": "1479c1c0d",
            "instruction": "mov [rbp+170h+var_1B0], rcx"
          },
          {
            "addr": "1479c1c11",
            "instruction": "mov [rax+28h], rdi"
          },
          {
            "addr": "1479c1c15",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c1c1c",
            "instruction": "mov [rax+30h], rcx"
          },
          {
            "addr": "1479c1c20",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c1c27",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c1c2a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c1c2e",
            "instruction": "mov edx, 278h",
            "label": "loc_1479C1C2E"
          },
          {
            "addr": "1479c1c33",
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
            "addr": "1479c1c39",
            "instruction": "nop"
          },
          {
            "addr": "1479c1c3a",
            "instruction": "mov rdi, rax",
            "label": "loc_1479C1C3A"
          },
          {
            "addr": "1479c1c3d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c1c40",
            "instruction": "jz loc_1479C318E",
            "refs": [
              {
                "addr": "0x1479c318e",
                "name": "loc_1479C318E"
              }
            ]
          },
          {
            "addr": "1479c1c46",
            "instruction": "mov [rdi+8], rbx",
            "label": "loc_1479C1C46"
          },
          {
            "addr": "1479c1c4a",
            "instruction": "mov [rdi], r14"
          },
          {
            "addr": "1479c1c4d",
            "instruction": "mov [rbp+170h+var_40], rdi"
          },
          {
            "addr": "1479c1c54",
            "instruction": "add rdi, 10h"
          },
          {
            "addr": "1479c1c58",
            "instruction": "mov r8d, 268h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "1479c1c5e",
            "instruction": "mov rcx, rdi; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "1479c1c61",
            "instruction": "xor edx, edx; Val",
            "comments": [
              "Val"
            ]
          },
          {
            "addr": "1479c1c63",
            "instruction": "call memset",
            "refs": [
              {
                "addr": "0x1500cbf40",
                "name": "memset"
              }
            ]
          },
          {
            "addr": "1479c1c68",
            "instruction": "nop"
          },
          {
            "addr": "1479c1c69",
            "instruction": "mov rcx, rdi",
            "label": "loc_1479C1C69"
          },
          {
            "addr": "1479c1c6c",
            "instruction": "call sub_1479FC740",
            "refs": [
              {
                "addr": "0x1479fc740",
                "name": "sub_1479FC740"
              }
            ]
          },
          {
            "addr": "1479c1c71",
            "instruction": "nop"
          },
          {
            "addr": "1479c1c72",
            "instruction": "mov rdx, [rbp+170h+var_48]"
          },
          {
            "addr": "1479c1c79",
            "instruction": "mov [rdx+38h], rdi"
          },
          {
            "addr": "1479c1c7d",
            "instruction": "mov rax, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c1c84",
            "instruction": "mov [rdx+40h], rax"
          },
          {
            "addr": "1479c1c88",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c1c8b",
            "instruction": "movups xmmword ptr [rdx+48h], xmm0"
          },
          {
            "addr": "1479c1c8f",
            "instruction": "mov byte ptr [rdx+58h], 0"
          },
          {
            "addr": "1479c1c93",
            "instruction": "mov rax, [rsi+30h]"
          },
          {
            "addr": "1479c1c97",
            "instruction": "mov [rdx+60h], rax"
          },
          {
            "addr": "1479c1c9b",
            "instruction": "movups xmmword ptr [rdx+68h], xmm0"
          },
          {
            "addr": "1479c1c9f",
            "instruction": "mov rax, [rsi+40h]"
          },
          {
            "addr": "1479c1ca3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c1ca6",
            "instruction": "jz short loc_1479C1CB2",
            "refs": [
              {
                "addr": "0x1479c1cb2",
                "name": "loc_1479C1CB2"
              }
            ]
          },
          {
            "addr": "1479c1ca8",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1479c1cac",
            "instruction": "mov rax, [rsi+40h]"
          },
          {
            "addr": "1479c1cb0",
            "instruction": "jmp short loc_1479C1CB4",
            "refs": [
              {
                "addr": "0x1479c1cb4",
                "name": "loc_1479C1CB4"
              }
            ]
          },
          {
            "addr": "1479c1cb2",
            "instruction": "xor eax, eax",
            "label": "loc_1479C1CB2"
          },
          {
            "addr": "1479c1cb4",
            "instruction": "mov rcx, [rsi+38h]",
            "label": "loc_1479C1CB4"
          },
          {
            "addr": "1479c1cb8",
            "instruction": "mov [rdx+68h], rcx"
          },
          {
            "addr": "1479c1cbc",
            "instruction": "mov [rdx+70h], rax"
          },
          {
            "addr": "1479c1cc0",
            "instruction": "mov rax, [rsi+48h]"
          },
          {
            "addr": "1479c1cc4",
            "instruction": "mov [rdx+78h], rax"
          },
          {
            "addr": "1479c1cc8",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c1ccb",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c1cd1",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "1479c1cd4",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c1cda",
            "instruction": "mov rax, [rsi+20h]"
          },
          {
            "addr": "1479c1cde",
            "instruction": "mov [rdx+80h], rax"
          },
          {
            "addr": "1479c1ce5",
            "instruction": "movups xmmword ptr [rdx+88h], xmm0"
          },
          {
            "addr": "1479c1cec",
            "instruction": "cmp qword ptr [rsi+8], 0"
          },
          {
            "addr": "1479c1cf1",
            "instruction": "jz short loc_1479C1D0C",
            "refs": [
              {
                "addr": "0x1479c1d0c",
                "name": "loc_1479C1D0C"
              }
            ]
          },
          {
            "addr": "1479c1cf3",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1479c1cf6",
            "instruction": "mov [rdx+88h], rax"
          },
          {
            "addr": "1479c1cfd",
            "instruction": "mov rax, [rsi+8]"
          },
          {
            "addr": "1479c1d01",
            "instruction": "mov [rdx+90h], rax"
          },
          {
            "addr": "1479c1d08",
            "instruction": "lock inc dword ptr [rax+0Ch]"
          },
          {
            "addr": "1479c1d0c",
            "instruction": "lea rax, [rdx+38h]",
            "label": "loc_1479C1D0C"
          },
          {
            "addr": "1479c1d10",
            "instruction": "mov [rbp+170h+var_1A8], rax"
          },
          {
            "addr": "1479c1d14",
            "instruction": "lea rax, [rdx+48h]"
          },
          {
            "addr": "1479c1d18",
            "instruction": "mov [rbp+170h+var_1A0], rax"
          },
          {
            "addr": "1479c1d1c",
            "instruction": "lea rax, [rdx+50h]"
          },
          {
            "addr": "1479c1d20",
            "instruction": "mov [rbp+170h+var_198], rax"
          },
          {
            "addr": "1479c1d24",
            "instruction": "lea rax, [rdx+68h]"
          },
          {
            "addr": "1479c1d28",
            "instruction": "mov [rbp+170h+var_190], rax"
          },
          {
            "addr": "1479c1d2c",
            "instruction": "mov rax, [rsi+10h]"
          },
          {
            "addr": "1479c1d30",
            "instruction": "mov [rdx+98h], rax"
          },
          {
            "addr": "1479c1d37",
            "instruction": "mov rax, [rsi+18h]"
          },
          {
            "addr": "1479c1d3b",
            "instruction": "mov [rdx+0A0h], rax"
          },
          {
            "addr": "1479c1d42",
            "instruction": "mov rax, [rsi+28h]"
          },
          {
            "addr": "1479c1d46",
            "instruction": "mov [rdx+0A8h], rax"
          },
          {
            "addr": "1479c1d4d",
            "instruction": "mov rax, [rsi+50h]"
          },
          {
            "addr": "1479c1d51",
            "instruction": "mov [rdx+0B0h], rax"
          },
          {
            "addr": "1479c1d58",
            "instruction": "lea rax, [rdx+0B8h]"
          },
          {
            "addr": "1479c1d5f",
            "instruction": "mov [rbp+170h+var_188], rax"
          },
          {
            "addr": "1479c1d63",
            "instruction": "movups xmmword ptr [rdx+0B8h], xmm0"
          },
          {
            "addr": "1479c1d6a",
            "instruction": "movups xmmword ptr [rdx+0C1h], xmm0"
          },
          {
            "addr": "1479c1d71",
            "instruction": "mov word ptr [rdx+0D1h], 1"
          },
          {
            "addr": "1479c1d7a",
            "instruction": "mov qword ptr [rdx+0D8h], 0"
          },
          {
            "addr": "1479c1d85",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c1d8c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c1d8f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c1d93",
            "instruction": "mov edx, 18h",
            "label": "loc_1479C1D93"
          },
          {
            "addr": "1479c1d98",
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
            "addr": "1479c1d9e",
            "instruction": "nop"
          },
          {
            "addr": "1479c1d9f",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479c1da2",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c1da5",
            "instruction": "jz loc_1479C319E",
            "refs": [
              {
                "addr": "0x1479c319e",
                "name": "loc_1479C319E"
              }
            ]
          },
          {
            "addr": "1479c1dab",
            "instruction": "mov rcx, [rbp+170h+var_48]",
            "label": "loc_1479C1DAB"
          },
          {
            "addr": "1479c1db2",
            "instruction": "lea rax, [rcx+0E0h]"
          },
          {
            "addr": "1479c1db9",
            "instruction": "mov [rbp+170h+var_180], rax"
          },
          {
            "addr": "1479c1dbd",
            "instruction": "mov [rdi+8], rbx"
          },
          {
            "addr": "1479c1dc1",
            "instruction": "lea rax, off_150270C00",
            "refs": [
              {
                "addr": "0x150270c00",
                "name": "off_150270C00"
              }
            ]
          },
          {
            "addr": "1479c1dc8",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "1479c1dcb",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "1479c1dce",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "1479c1dd2",
            "instruction": "mov byte ptr [rdi+10h], 1"
          },
          {
            "addr": "1479c1dd6",
            "instruction": "mov [rcx+0E0h], rax"
          },
          {
            "addr": "1479c1ddd",
            "instruction": "mov [rcx+0E8h], rdi"
          },
          {
            "addr": "1479c1de4",
            "instruction": "mov byte ptr [rcx+0F0h], 0"
          },
          {
            "addr": "1479c1deb",
            "instruction": "mov dword ptr [rcx+0F8h], 0"
          },
          {
            "addr": "1479c1df5",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c1df8",
            "instruction": "movups xmmword ptr [rcx+100h], xmm0"
          },
          {
            "addr": "1479c1dff",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c1e06",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c1e09",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c1e0d",
            "instruction": "mov edx, 28h ; '('",
            "label": "loc_1479C1E0D"
          },
          {
            "addr": "1479c1e12",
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
            "addr": "1479c1e18",
            "instruction": "nop"
          },
          {
            "addr": "1479c1e19",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479c1e1c",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c1e1f",
            "instruction": "jz loc_1479C31AE",
            "refs": [
              {
                "addr": "0x1479c31ae",
                "name": "loc_1479C31AE"
              }
            ]
          },
          {
            "addr": "1479c1e25",
            "instruction": "mov rax, [rbp+170h+var_48]",
            "label": "loc_1479C1E25"
          },
          {
            "addr": "1479c1e2c",
            "instruction": "lea rcx, [rax+100h]"
          },
          {
            "addr": "1479c1e33",
            "instruction": "mov [rbp+170h+var_40], rcx"
          },
          {
            "addr": "1479c1e3a",
            "instruction": "mov [rdi], rdi"
          },
          {
            "addr": "1479c1e3d",
            "instruction": "mov [rdi+8], rdi"
          },
          {
            "addr": "1479c1e41",
            "instruction": "mov [rax+100h], rdi"
          },
          {
            "addr": "1479c1e48",
            "instruction": "lea rcx, [rax+110h]"
          },
          {
            "addr": "1479c1e4f",
            "instruction": "mov [rbp+170h+var_78], rcx"
          },
          {
            "addr": "1479c1e56",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c1e59",
            "instruction": "movups xmmword ptr [rax+110h], xmm0"
          },
          {
            "addr": "1479c1e60",
            "instruction": "mov qword ptr [rax+120h], 0"
          },
          {
            "addr": "1479c1e6b",
            "instruction": "mov qword ptr [rax+128h], 7"
          },
          {
            "addr": "1479c1e76",
            "instruction": "mov qword ptr [rax+130h], 8"
          },
          {
            "addr": "1479c1e81",
            "instruction": "mov dword ptr [rax+0F8h], 3F800000h"
          },
          {
            "addr": "1479c1e8b",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c1e92",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c1e95",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c1e99",
            "instruction": "mov edx, 80h",
            "label": "loc_1479C1E99"
          },
          {
            "addr": "1479c1e9e",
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
            "addr": "1479c1ea4",
            "instruction": "nop"
          },
          {
            "addr": "1479c1ea5",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "1479c1ea8",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c1eab",
            "instruction": "jz loc_1479C31BE",
            "refs": [
              {
                "addr": "0x1479c31be",
                "name": "loc_1479C31BE"
              }
            ]
          },
          {
            "addr": "1479c1eb1",
            "instruction": "mov r14, [rbp+170h+var_48]",
            "label": "loc_1479C1EB1"
          },
          {
            "addr": "1479c1eb8",
            "instruction": "mov rcx, [r14+110h]"
          },
          {
            "addr": "1479c1ebf",
            "instruction": "mov rdx, [r14+120h]"
          },
          {
            "addr": "1479c1ec6",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "1479c1ec9",
            "instruction": "jz short loc_1479C1EF5",
            "refs": [
              {
                "addr": "0x1479c1ef5",
                "name": "loc_1479C1EF5"
              }
            ]
          },
          {
            "addr": "1479c1ecb",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1479c1ed2",
            "instruction": "jb short loc_1479C1EF0",
            "refs": [
              {
                "addr": "0x1479c1ef0",
                "name": "loc_1479C1EF0"
              }
            ]
          },
          {
            "addr": "1479c1ed4",
            "instruction": "mov rax, [rcx-8]"
          },
          {
            "addr": "1479c1ed8",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1479c1edc",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "1479c1edf",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1479c1ee3",
            "instruction": "jnb loc_1479C32D4",
            "refs": [
              {
                "addr": "0x1479c32d4",
                "name": "loc_1479C32D4"
              }
            ]
          },
          {
            "addr": "1479c1ee9",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "1479c1eed",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "1479c1ef0",
            "instruction": "call sub_1500BAE10",
            "label": "loc_1479C1EF0",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c1ef5",
            "instruction": "lea rax, [r14+0F8h]",
            "label": "loc_1479C1EF5"
          },
          {
            "addr": "1479c1efc",
            "instruction": "mov [rbp+170h+var_178], rax"
          },
          {
            "addr": "1479c1f00",
            "instruction": "mov [r14+110h], rbx"
          },
          {
            "addr": "1479c1f07",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "1479c1f0a",
            "instruction": "sub rax, 0FFFFFFFFFFFFFF80h"
          },
          {
            "addr": "1479c1f0e",
            "instruction": "mov [r14+118h], rax"
          },
          {
            "addr": "1479c1f15",
            "instruction": "mov [r14+120h], rax"
          },
          {
            "addr": "1479c1f1c",
            "instruction": "mov [rbx], rdi"
          },
          {
            "addr": "1479c1f1f",
            "instruction": "mov [rbx+8], rdi"
          },
          {
            "addr": "1479c1f23",
            "instruction": "mov [rbx+10h], rdi"
          },
          {
            "addr": "1479c1f27",
            "instruction": "mov [rbx+18h], rdi"
          },
          {
            "addr": "1479c1f2b",
            "instruction": "mov [rbx+20h], rdi"
          },
          {
            "addr": "1479c1f2f",
            "instruction": "mov [rbx+28h], rdi"
          },
          {
            "addr": "1479c1f33",
            "instruction": "mov [rbx+30h], rdi"
          },
          {
            "addr": "1479c1f37",
            "instruction": "mov [rbx+38h], rdi"
          },
          {
            "addr": "1479c1f3b",
            "instruction": "mov [rbx+40h], rdi"
          },
          {
            "addr": "1479c1f3f",
            "instruction": "mov [rbx+48h], rdi"
          },
          {
            "addr": "1479c1f43",
            "instruction": "mov [rbx+50h], rdi"
          },
          {
            "addr": "1479c1f47",
            "instruction": "mov [rbx+58h], rdi"
          },
          {
            "addr": "1479c1f4b",
            "instruction": "mov [rbx+60h], rdi"
          },
          {
            "addr": "1479c1f4f",
            "instruction": "mov [rbx+68h], rdi"
          },
          {
            "addr": "1479c1f53",
            "instruction": "mov [rbx+70h], rdi"
          },
          {
            "addr": "1479c1f57",
            "instruction": "mov [rbx+78h], rdi"
          },
          {
            "addr": "1479c1f5b",
            "instruction": "mov dword ptr [r14+138h], 0"
          },
          {
            "addr": "1479c1f66",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c1f69",
            "instruction": "movups xmmword ptr [r14+140h], xmm0"
          },
          {
            "addr": "1479c1f71",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c1f78",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c1f7b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c1f7f",
            "instruction": "mov edx, 110h",
            "label": "loc_1479C1F7F"
          },
          {
            "addr": "1479c1f84",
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
            "addr": "1479c1f8a",
            "instruction": "nop"
          },
          {
            "addr": "1479c1f8b",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479c1f8e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c1f91",
            "instruction": "jz loc_1479C31CE",
            "refs": [
              {
                "addr": "0x1479c31ce",
                "name": "loc_1479C31CE"
              }
            ]
          },
          {
            "addr": "1479c1f97",
            "instruction": "mov rax, [rbp+170h+var_48]",
            "label": "loc_1479C1F97"
          },
          {
            "addr": "1479c1f9e",
            "instruction": "lea rcx, [rax+140h]"
          },
          {
            "addr": "1479c1fa5",
            "instruction": "mov [rbp+170h+var_40], rcx"
          },
          {
            "addr": "1479c1fac",
            "instruction": "mov [rdi], rdi"
          },
          {
            "addr": "1479c1faf",
            "instruction": "mov [rdi+8], rdi"
          },
          {
            "addr": "1479c1fb3",
            "instruction": "mov [rax+140h], rdi"
          },
          {
            "addr": "1479c1fba",
            "instruction": "lea rcx, [rax+150h]"
          },
          {
            "addr": "1479c1fc1",
            "instruction": "mov [rbp+170h+var_78], rcx"
          },
          {
            "addr": "1479c1fc8",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c1fcb",
            "instruction": "movups xmmword ptr [rax+150h], xmm0"
          },
          {
            "addr": "1479c1fd2",
            "instruction": "mov qword ptr [rax+160h], 0"
          },
          {
            "addr": "1479c1fdd",
            "instruction": "mov qword ptr [rax+168h], 7"
          },
          {
            "addr": "1479c1fe8",
            "instruction": "mov qword ptr [rax+170h], 8"
          },
          {
            "addr": "1479c1ff3",
            "instruction": "mov dword ptr [rax+138h], 3F800000h"
          },
          {
            "addr": "1479c1ffd",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c2004",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2007",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c200b",
            "instruction": "mov edx, 80h",
            "label": "loc_1479C200B"
          },
          {
            "addr": "1479c2010",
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
            "addr": "1479c2016",
            "instruction": "nop"
          },
          {
            "addr": "1479c2017",
            "instruction": "mov rbx, rax",
            "label": "loc_1479C2017"
          },
          {
            "addr": "1479c201a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c201d",
            "instruction": "jz loc_1479C31DE",
            "refs": [
              {
                "addr": "0x1479c31de",
                "name": "loc_1479C31DE"
              }
            ]
          },
          {
            "addr": "1479c2023",
            "instruction": "mov r14, [rbp+170h+var_48]",
            "label": "loc_1479C2023"
          },
          {
            "addr": "1479c202a",
            "instruction": "mov rcx, [r14+150h]"
          },
          {
            "addr": "1479c2031",
            "instruction": "mov rdx, [r14+160h]"
          },
          {
            "addr": "1479c2038",
            "instruction": "sub rdx, rcx"
          },
          {
            "addr": "1479c203b",
            "instruction": "jz short loc_1479C2067",
            "refs": [
              {
                "addr": "0x1479c2067",
                "name": "loc_1479C2067"
              }
            ]
          },
          {
            "addr": "1479c203d",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1479c2044",
            "instruction": "jb short loc_1479C2062",
            "refs": [
              {
                "addr": "0x1479c2062",
                "name": "loc_1479C2062"
              }
            ]
          },
          {
            "addr": "1479c2046",
            "instruction": "mov rax, [rcx-8]"
          },
          {
            "addr": "1479c204a",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1479c204e",
            "instruction": "sub rcx, rax"
          },
          {
            "addr": "1479c2051",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1479c2055",
            "instruction": "jnb loc_1479C32D4",
            "refs": [
              {
                "addr": "0x1479c32d4",
                "name": "loc_1479C32D4"
              }
            ]
          },
          {
            "addr": "1479c205b",
            "instruction": "add rdx, 27h ; '''"
          },
          {
            "addr": "1479c205f",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "1479c2062",
            "instruction": "call sub_1500BAE10",
            "label": "loc_1479C2062",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c2067",
            "instruction": "mov [r14+150h], rbx",
            "label": "loc_1479C2067"
          },
          {
            "addr": "1479c206e",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "1479c2071",
            "instruction": "sub rax, 0FFFFFFFFFFFFFF80h"
          },
          {
            "addr": "1479c2075",
            "instruction": "mov [r14+158h], rax"
          },
          {
            "addr": "1479c207c",
            "instruction": "mov [r14+160h], rax"
          },
          {
            "addr": "1479c2083",
            "instruction": "mov [rbx], rdi"
          },
          {
            "addr": "1479c2086",
            "instruction": "mov [rbx+8], rdi"
          },
          {
            "addr": "1479c208a",
            "instruction": "mov [rbx+10h], rdi"
          },
          {
            "addr": "1479c208e",
            "instruction": "mov [rbx+18h], rdi"
          },
          {
            "addr": "1479c2092",
            "instruction": "mov [rbx+20h], rdi"
          },
          {
            "addr": "1479c2096",
            "instruction": "mov [rbx+28h], rdi"
          },
          {
            "addr": "1479c209a",
            "instruction": "mov [rbx+30h], rdi"
          },
          {
            "addr": "1479c209e",
            "instruction": "mov [rbx+38h], rdi"
          },
          {
            "addr": "1479c20a2",
            "instruction": "mov [rbx+40h], rdi"
          },
          {
            "addr": "1479c20a6",
            "instruction": "mov [rbx+48h], rdi"
          },
          {
            "addr": "1479c20aa",
            "instruction": "mov [rbx+50h], rdi"
          },
          {
            "addr": "1479c20ae",
            "instruction": "mov [rbx+58h], rdi"
          },
          {
            "addr": "1479c20b2",
            "instruction": "mov [rbx+60h], rdi"
          },
          {
            "addr": "1479c20b6",
            "instruction": "mov [rbx+68h], rdi"
          },
          {
            "addr": "1479c20ba",
            "instruction": "mov [rbx+70h], rdi"
          },
          {
            "addr": "1479c20be",
            "instruction": "mov [rbx+78h], rdi"
          },
          {
            "addr": "1479c20c2",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c20c5",
            "instruction": "movups xmmword ptr [r14+178h], xmm0"
          },
          {
            "addr": "1479c20cd",
            "instruction": "mov qword ptr [r14+188h], 0"
          },
          {
            "addr": "1479c20d8",
            "instruction": "mov rax, [rsi+68h]"
          },
          {
            "addr": "1479c20dc",
            "instruction": "mov [r14+180h], rax"
          },
          {
            "addr": "1479c20e3",
            "instruction": "mov rax, [rsi+70h]"
          },
          {
            "addr": "1479c20e7",
            "instruction": "mov [r14+188h], rax"
          },
          {
            "addr": "1479c20ee",
            "instruction": "movups xmmword ptr [rsi+68h], xmm0"
          },
          {
            "addr": "1479c20f2",
            "instruction": "mov rax, [rsi+78h]"
          },
          {
            "addr": "1479c20f6",
            "instruction": "mov [r14+190h], rax"
          },
          {
            "addr": "1479c20fd",
            "instruction": "mov qword ptr [rsi+78h], 0"
          },
          {
            "addr": "1479c2105",
            "instruction": "movups xmmword ptr [r14+198h], xmm0"
          },
          {
            "addr": "1479c210d",
            "instruction": "mov rax, [rsi+168h]"
          },
          {
            "addr": "1479c2114",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2117",
            "instruction": "jz short loc_1479C2126",
            "refs": [
              {
                "addr": "0x1479c2126",
                "name": "loc_1479C2126"
              }
            ]
          },
          {
            "addr": "1479c2119",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1479c211d",
            "instruction": "mov rax, [rsi+168h]"
          },
          {
            "addr": "1479c2124",
            "instruction": "jmp short loc_1479C2128",
            "refs": [
              {
                "addr": "0x1479c2128",
                "name": "loc_1479C2128"
              }
            ]
          },
          {
            "addr": "1479c2126",
            "instruction": "xor eax, eax",
            "label": "loc_1479C2126"
          },
          {
            "addr": "1479c2128",
            "instruction": "mov rcx, [rsi+160h]",
            "label": "loc_1479C2128"
          },
          {
            "addr": "1479c212f",
            "instruction": "mov [r14+198h], rcx"
          },
          {
            "addr": "1479c2136",
            "instruction": "mov [r14+1A0h], rax"
          },
          {
            "addr": "1479c213d",
            "instruction": "mov rax, [rsi+170h]"
          },
          {
            "addr": "1479c2144",
            "instruction": "mov [r14+1A8h], rax"
          },
          {
            "addr": "1479c214b",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c214e",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c2154",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "1479c2157",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c215d",
            "instruction": "mov rax, [rsi+90h]"
          },
          {
            "addr": "1479c2164",
            "instruction": "mov [r14+1C0h], rax"
          },
          {
            "addr": "1479c216b",
            "instruction": "movups xmm0, xmmword ptr [rsi+80h]"
          },
          {
            "addr": "1479c2172",
            "instruction": "movups xmmword ptr [r14+1B0h], xmm0"
          },
          {
            "addr": "1479c217a",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c217d",
            "instruction": "movups xmmword ptr [r14+1C8h], xmm0"
          },
          {
            "addr": "1479c2185",
            "instruction": "mov rax, [rsi+0A0h]"
          },
          {
            "addr": "1479c218c",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c218f",
            "instruction": "jz short loc_1479C219E",
            "refs": [
              {
                "addr": "0x1479c219e",
                "name": "loc_1479C219E"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x58",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_1C8",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0x100",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x130",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x1b8",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_60",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0x1f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x230",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "unsigned __int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "unsigned __int64"
          },
          {
            "name": "arg1",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 350
      }
    },
    {
      "addr": "0x1479C1AF0",
      "asm": {
        "name": "sub_1479C1AF0",
        "start_ea": "0x1479c1af0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479c2191",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1479c2195",
            "instruction": "mov rax, [rsi+0A0h]"
          },
          {
            "addr": "1479c219c",
            "instruction": "jmp short loc_1479C21A0",
            "refs": [
              {
                "addr": "0x1479c21a0",
                "name": "loc_1479C21A0"
              }
            ]
          },
          {
            "addr": "1479c219e",
            "instruction": "xor eax, eax",
            "label": "loc_1479C219E"
          },
          {
            "addr": "1479c21a0",
            "instruction": "mov rcx, [rsi+98h]",
            "label": "loc_1479C21A0"
          },
          {
            "addr": "1479c21a7",
            "instruction": "mov [r14+1C8h], rcx"
          },
          {
            "addr": "1479c21ae",
            "instruction": "mov [r14+1D0h], rax"
          },
          {
            "addr": "1479c21b5",
            "instruction": "mov rax, [rsi+0A8h]"
          },
          {
            "addr": "1479c21bc",
            "instruction": "mov [r14+1D8h], rax"
          },
          {
            "addr": "1479c21c3",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c21c6",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c21cc",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "1479c21cf",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c21d5",
            "instruction": "mov rax, [rsi+0B0h]"
          },
          {
            "addr": "1479c21dc",
            "instruction": "mov [r14+1E0h], rax"
          },
          {
            "addr": "1479c21e3",
            "instruction": "mov rax, [rsi+0B8h]"
          },
          {
            "addr": "1479c21ea",
            "instruction": "mov qword ptr [rsi+0B8h], 0"
          },
          {
            "addr": "1479c21f5",
            "instruction": "mov [r14+1E8h], rax"
          },
          {
            "addr": "1479c21fc",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "1479c21ff",
            "instruction": "movups xmmword ptr [r14+1F0h], xmm6"
          },
          {
            "addr": "1479c2207",
            "instruction": "mov rax, [rsi+0C0h]"
          },
          {
            "addr": "1479c220e",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2211",
            "instruction": "jz short loc_1479C2232",
            "refs": [
              {
                "addr": "0x1479c2232",
                "name": "loc_1479C2232"
              }
            ]
          },
          {
            "addr": "1479c2213",
            "instruction": "lea rdx, [r14+1F0h]"
          },
          {
            "addr": "1479c221a",
            "instruction": "lea rdi, [rsi+0C0h]"
          },
          {
            "addr": "1479c2221",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2224",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2227",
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
            "addr": "1479c222d",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2230",
            "instruction": "jmp short loc_1479C2234",
            "refs": [
              {
                "addr": "0x1479c2234",
                "name": "loc_1479C2234"
              }
            ]
          },
          {
            "addr": "1479c2232",
            "instruction": "xor eax, eax",
            "label": "loc_1479C2232"
          },
          {
            "addr": "1479c2234",
            "instruction": "mov qword ptr [rsi+0C0h], 0",
            "label": "loc_1479C2234"
          },
          {
            "addr": "1479c223f",
            "instruction": "mov [r14+1F0h], rax"
          },
          {
            "addr": "1479c2246",
            "instruction": "movups xmmword ptr [r14+230h], xmm6"
          },
          {
            "addr": "1479c224e",
            "instruction": "mov rax, [rsi+100h]"
          },
          {
            "addr": "1479c2255",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2258",
            "instruction": "jz short loc_1479C2279",
            "refs": [
              {
                "addr": "0x1479c2279",
                "name": "loc_1479C2279"
              }
            ]
          },
          {
            "addr": "1479c225a",
            "instruction": "lea rdx, [r14+230h]"
          },
          {
            "addr": "1479c2261",
            "instruction": "lea rdi, [rsi+100h]"
          },
          {
            "addr": "1479c2268",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c226b",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c226e",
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
            "addr": "1479c2274",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2277",
            "instruction": "jmp short loc_1479C227B",
            "refs": [
              {
                "addr": "0x1479c227b",
                "name": "loc_1479C227B"
              }
            ]
          },
          {
            "addr": "1479c2279",
            "instruction": "xor eax, eax",
            "label": "loc_1479C2279"
          },
          {
            "addr": "1479c227b",
            "instruction": "lea rcx, [r14+138h]",
            "label": "loc_1479C227B"
          },
          {
            "addr": "1479c2282",
            "instruction": "mov [rbp+170h+var_170], rcx"
          },
          {
            "addr": "1479c2286",
            "instruction": "lea rcx, [r14+178h]"
          },
          {
            "addr": "1479c228d",
            "instruction": "mov [rbp+170h+var_78], rcx"
          },
          {
            "addr": "1479c2294",
            "instruction": "lea rcx, [r14+180h]"
          },
          {
            "addr": "1479c229b",
            "instruction": "mov [rbp+170h+var_168], rcx"
          },
          {
            "addr": "1479c229f",
            "instruction": "lea rcx, [r14+198h]"
          },
          {
            "addr": "1479c22a6",
            "instruction": "mov [rbp+170h+var_160], rcx"
          },
          {
            "addr": "1479c22aa",
            "instruction": "lea rcx, [r14+1B0h]"
          },
          {
            "addr": "1479c22b1",
            "instruction": "mov [rbp+170h+var_158], rcx"
          },
          {
            "addr": "1479c22b5",
            "instruction": "mov qword ptr [rsi+100h], 0"
          },
          {
            "addr": "1479c22c0",
            "instruction": "mov [r14+230h], rax"
          },
          {
            "addr": "1479c22c7",
            "instruction": "lea rax, [r14+270h]"
          },
          {
            "addr": "1479c22ce",
            "instruction": "mov [rbp+170h+var_150], rax"
          },
          {
            "addr": "1479c22d2",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c22d5",
            "instruction": "movups xmmword ptr [r14+270h], xmm0"
          },
          {
            "addr": "1479c22dd",
            "instruction": "mov rax, [rsi+140h]"
          },
          {
            "addr": "1479c22e4",
            "instruction": "mov [r14+270h], rax"
          },
          {
            "addr": "1479c22eb",
            "instruction": "mov rax, [rsi+148h]"
          },
          {
            "addr": "1479c22f2",
            "instruction": "mov [r14+278h], rax"
          },
          {
            "addr": "1479c22f9",
            "instruction": "movups xmmword ptr [rsi+140h], xmm0"
          },
          {
            "addr": "1479c2300",
            "instruction": "lea rax, [r14+280h]"
          },
          {
            "addr": "1479c2307",
            "instruction": "mov [rbp+170h+var_148], rax"
          },
          {
            "addr": "1479c230b",
            "instruction": "movups xmmword ptr [r14+280h], xmm0"
          },
          {
            "addr": "1479c2313",
            "instruction": "mov rax, [rsi+150h]"
          },
          {
            "addr": "1479c231a",
            "instruction": "mov [r14+280h], rax"
          },
          {
            "addr": "1479c2321",
            "instruction": "mov rax, [rsi+158h]"
          },
          {
            "addr": "1479c2328",
            "instruction": "mov [r14+288h], rax"
          },
          {
            "addr": "1479c232f",
            "instruction": "movups xmmword ptr [rsi+150h], xmm0"
          },
          {
            "addr": "1479c2336",
            "instruction": "mov eax, cs:dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c233c",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "1479c2342",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "1479c234b",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "1479c234f",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "1479c2355",
            "instruction": "jg loc_1479C324E",
            "refs": [
              {
                "addr": "0x1479c324e",
                "name": "loc_1479C324E"
              }
            ]
          },
          {
            "addr": "1479c235b",
            "instruction": "mov rcx, [rsi+30h]",
            "label": "loc_1479C235B"
          },
          {
            "addr": "1479c235f",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2362",
            "instruction": "mov rax, [rax+8F0h]"
          },
          {
            "addr": "1479c2369",
            "instruction": "lea rdx, [rbp+170h+var_110]",
            "label": "loc_1479C2369"
          },
          {
            "addr": "1479c236d",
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
            "addr": "1479c2373",
            "instruction": "nop"
          },
          {
            "addr": "1479c2374",
            "instruction": "lea rdi, stru_1539592E0",
            "refs": [
              {
                "addr": "0x1539592e0",
                "name": "stru_1539592E0"
              }
            ]
          },
          {
            "addr": "1479c237b",
            "instruction": "mov rcx, rdi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "1479c237e",
            "instruction": "call AcquireSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e08",
                "name": "AcquireSRWLockShared"
              }
            ]
          },
          {
            "addr": "1479c2383",
            "instruction": "lock inc cs:qword_153959340",
            "refs": [
              {
                "addr": "0x153959340",
                "name": "qword_153959340"
              }
            ]
          },
          {
            "addr": "1479c238b",
            "instruction": "mov rcx, rdi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "1479c238e",
            "instruction": "call ReleaseSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e2c",
                "name": "ReleaseSRWLockShared"
              }
            ]
          },
          {
            "addr": "1479c2393",
            "instruction": "mov rax, qword ptr cs:xmmword_153959348",
            "refs": [
              {
                "addr": "0x153959348",
                "name": "xmmword_153959348"
              }
            ]
          },
          {
            "addr": "1479c239a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c239d",
            "instruction": "jz short loc_1479C23CB",
            "refs": [
              {
                "addr": "0x1479c23cb",
                "name": "loc_1479C23CB"
              }
            ]
          },
          {
            "addr": "1479c239f",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "1479c23a2",
            "instruction": "jnz short loc_1479C23CB",
            "refs": [
              {
                "addr": "0x1479c23cb",
                "name": "loc_1479C23CB"
              }
            ]
          },
          {
            "addr": "1479c23a4",
            "instruction": "mov rcx, qword ptr cs:xmmword_153959348+8"
          },
          {
            "addr": "1479c23ab",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c23ae",
            "instruction": "jz loc_1479C2EB6",
            "refs": [
              {
                "addr": "0x1479c2eb6",
                "name": "loc_1479C2EB6"
              }
            ]
          },
          {
            "addr": "1479c23b4",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "1479c23b8",
            "instruction": "mov rax, qword ptr cs:xmmword_153959348",
            "refs": [
              {
                "addr": "0x153959348",
                "name": "xmmword_153959348"
              }
            ]
          },
          {
            "addr": "1479c23bf",
            "instruction": "mov rcx, qword ptr cs:xmmword_153959348+8"
          },
          {
            "addr": "1479c23c6",
            "instruction": "jmp loc_1479C2EB8",
            "refs": [
              {
                "addr": "0x1479c2eb8",
                "name": "loc_1479C2EB8"
              }
            ]
          },
          {
            "addr": "1479c23cb",
            "instruction": "mov [rbp+170h+SRWLock], 0",
            "label": "loc_1479C23CB"
          },
          {
            "addr": "1479c23d6",
            "instruction": "mov byte ptr [rbp+170h+SRWLock+8], 0"
          },
          {
            "addr": "1479c23dd",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c23e0",
            "instruction": "movups [rbp+170h+var_60], xmm0"
          },
          {
            "addr": "1479c23e7",
            "instruction": "mov [rbp+170h+var_50], 0"
          },
          {
            "addr": "1479c23f2",
            "instruction": "lea rcx, stru_1539592E0; SRWLock",
            "comments": [
              "SRWLock"
            ],
            "refs": [
              {
                "addr": "0x1539592e0",
                "name": "stru_1539592E0"
              }
            ]
          },
          {
            "addr": "1479c23f9",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "1479c23fe",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1479C23FE"
          },
          {
            "addr": "1479c2401",
            "instruction": "movaps [rbp+170h+var_E0], xmm0"
          },
          {
            "addr": "1479c2408",
            "instruction": "mov [rbp+170h+var_D0], 0"
          },
          {
            "addr": "1479c2413",
            "instruction": "mov rcx, [rsi+30h]",
            "label": "loc_1479C2413"
          },
          {
            "addr": "1479c2417",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c241a",
            "instruction": "mov rax, [rax+1D0h]"
          },
          {
            "addr": "1479c2421",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1479C2421",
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
            "addr": "1479c2427",
            "instruction": "nop"
          },
          {
            "addr": "1479c2428",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "1479c242b",
            "instruction": "mov r8, [rcx+10h]"
          },
          {
            "addr": "1479c242f",
            "instruction": "lea rdx, [rbp+170h+var_128]"
          },
          {
            "addr": "1479c2433",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "1479c2436",
            "instruction": "mov rax, r8"
          },
          {
            "addr": "1479c2439",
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
            "addr": "1479c243f",
            "instruction": "nop"
          },
          {
            "addr": "1479c2440",
            "instruction": "mov rax, qword ptr [rbp+170h+var_128]"
          },
          {
            "addr": "1479c2444",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2447",
            "instruction": "jz loc_1479C2525",
            "refs": [
              {
                "addr": "0x1479c2525",
                "name": "loc_1479C2525"
              }
            ]
          },
          {
            "addr": "1479c244d",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479c2450",
            "instruction": "jnz short loc_1479C245F",
            "refs": [
              {
                "addr": "0x1479c245f",
                "name": "loc_1479C245F"
              }
            ]
          },
          {
            "addr": "1479c2452",
            "instruction": "mov rax, cs:qword_153958A70",
            "label": "loc_1479C2452",
            "refs": [
              {
                "addr": "0x153958a70",
                "name": "qword_153958A70"
              }
            ]
          },
          {
            "addr": "1479c2459",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479c245f",
            "instruction": "mov rcx, [rbp+170h+var_118]",
            "label": "loc_1479C245F"
          },
          {
            "addr": "1479c2463",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2466",
            "instruction": "mov rax, [rax+468h]"
          },
          {
            "addr": "1479c246d",
            "instruction": "lea rdx, [rbp+170h+var_F8]",
            "label": "loc_1479C246D"
          },
          {
            "addr": "1479c2471",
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
            "addr": "1479c2477",
            "instruction": "nop"
          },
          {
            "addr": "1479c2478",
            "instruction": "mov rax, qword ptr [rbp+170h+var_F8]",
            "label": "loc_1479C2478"
          },
          {
            "addr": "1479c247c",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c247f",
            "instruction": "jz loc_1479C2544",
            "refs": [
              {
                "addr": "0x1479c2544",
                "name": "loc_1479C2544"
              }
            ]
          },
          {
            "addr": "1479c2485",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479c2488",
            "instruction": "jnz short loc_1479C2497",
            "refs": [
              {
                "addr": "0x1479c2497",
                "name": "loc_1479C2497"
              }
            ]
          },
          {
            "addr": "1479c248a",
            "instruction": "mov rax, cs:qword_153959370",
            "label": "loc_1479C248A",
            "refs": [
              {
                "addr": "0x153959370",
                "name": "qword_153959370"
              }
            ]
          },
          {
            "addr": "1479c2491",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479c2497",
            "instruction": "mov rax, [rbp+170h+var_E8]",
            "label": "loc_1479C2497"
          },
          {
            "addr": "1479c249e",
            "instruction": "mov rbx, [rax+78h]"
          },
          {
            "addr": "1479c24a2",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c24a5",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "1479c24a8",
            "instruction": "jz loc_1479C2563",
            "refs": [
              {
                "addr": "0x1479c2563",
                "name": "loc_1479C2563"
              }
            ]
          },
          {
            "addr": "1479c24ae",
            "instruction": "movaps [rbp+170h+var_C0], xmm0"
          },
          {
            "addr": "1479c24b5",
            "instruction": "mov [rbp+170h+var_B0], 0"
          },
          {
            "addr": "1479c24c0",
            "instruction": "mov rax, [rbx+10h]"
          },
          {
            "addr": "1479c24c4",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c24c7",
            "instruction": "jz loc_1479C2577",
            "refs": [
              {
                "addr": "0x1479c2577",
                "name": "loc_1479C2577"
              }
            ]
          },
          {
            "addr": "1479c24cd",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1479c24d1",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_C0+8]"
          },
          {
            "addr": "1479c24d8",
            "instruction": "movups xmm0, xmmword ptr [rbx+8]"
          },
          {
            "addr": "1479c24dc",
            "instruction": "mov rax, [rbx+8]"
          },
          {
            "addr": "1479c24e0",
            "instruction": "movaps [rbp+170h+var_C0], xmm0"
          },
          {
            "addr": "1479c24e7",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c24ea",
            "instruction": "jz short loc_1479C251E",
            "refs": [
              {
                "addr": "0x1479c251e",
                "name": "loc_1479C251E"
              }
            ]
          },
          {
            "addr": "1479c24ec",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c24f0",
            "instruction": "jnz short loc_1479C2517",
            "refs": [
              {
                "addr": "0x1479c2517",
                "name": "loc_1479C2517"
              }
            ]
          },
          {
            "addr": "1479c24f2",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c24f5",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c24f8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c24fb",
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
            "addr": "1479c2501",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2505",
            "instruction": "jnz short loc_1479C2517",
            "refs": [
              {
                "addr": "0x1479c2517",
                "name": "loc_1479C2517"
              }
            ]
          },
          {
            "addr": "1479c2507",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c250a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c250e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2511",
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
            "addr": "1479c2517",
            "instruction": "mov rax, qword ptr [rbp+170h+var_C0]",
            "label": "loc_1479C2517"
          },
          {
            "addr": "1479c251e",
            "instruction": "test rax, rax",
            "label": "loc_1479C251E"
          },
          {
            "addr": "1479c2521",
            "instruction": "jnz short loc_1479C2592",
            "refs": [
              {
                "addr": "0x1479c2592",
                "name": "loc_1479C2592"
              }
            ]
          },
          {
            "addr": "1479c2523",
            "instruction": "jmp short loc_1479C2599",
            "refs": [
              {
                "addr": "0x1479c2599",
                "name": "loc_1479C2599"
              }
            ]
          },
          {
            "addr": "1479c2525",
            "instruction": "mov rax, cs:qword_153958A68",
            "label": "loc_1479C2525",
            "refs": [
              {
                "addr": "0x153958a68",
                "name": "qword_153958A68"
              }
            ]
          },
          {
            "addr": "1479c252c",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479c2532",
            "instruction": "mov rax, qword ptr [rbp+170h+var_128]"
          },
          {
            "addr": "1479c2536",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479c2539",
            "instruction": "jz loc_1479C2452",
            "refs": [
              {
                "addr": "0x1479c2452",
                "name": "loc_1479C2452"
              }
            ]
          },
          {
            "addr": "1479c253f",
            "instruction": "jmp loc_1479C245F",
            "refs": [
              {
                "addr": "0x1479c245f",
                "name": "loc_1479C245F"
              }
            ]
          },
          {
            "addr": "1479c2544",
            "instruction": "mov rax, cs:qword_153959368",
            "label": "loc_1479C2544",
            "refs": [
              {
                "addr": "0x153959368",
                "name": "qword_153959368"
              }
            ]
          },
          {
            "addr": "1479c254b",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479c2551",
            "instruction": "mov rax, qword ptr [rbp+170h+var_F8]"
          },
          {
            "addr": "1479c2555",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479c2558",
            "instruction": "jz loc_1479C248A",
            "refs": [
              {
                "addr": "0x1479c248a",
                "name": "loc_1479C248A"
              }
            ]
          },
          {
            "addr": "1479c255e",
            "instruction": "jmp loc_1479C2497",
            "refs": [
              {
                "addr": "0x1479c2497",
                "name": "loc_1479C2497"
              }
            ]
          },
          {
            "addr": "1479c2563",
            "instruction": "movaps [rbp+170h+var_C0], xmm0",
            "label": "loc_1479C2563"
          },
          {
            "addr": "1479c256a",
            "instruction": "mov [rbp+170h+var_B0], 0"
          },
          {
            "addr": "1479c2575",
            "instruction": "jmp short loc_1479C2599",
            "refs": [
              {
                "addr": "0x1479c2599",
                "name": "loc_1479C2599"
              }
            ]
          },
          {
            "addr": "1479c2577",
            "instruction": "mov rax, [rbx+8]",
            "label": "loc_1479C2577"
          },
          {
            "addr": "1479c257b",
            "instruction": "mov qword ptr [rbp+170h+var_C0], rax"
          },
          {
            "addr": "1479c2582",
            "instruction": "mov qword ptr [rbp+170h+var_C0+8], 0"
          },
          {
            "addr": "1479c258d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2590",
            "instruction": "jz short loc_1479C2599",
            "refs": [
              {
                "addr": "0x1479c2599",
                "name": "loc_1479C2599"
              }
            ]
          },
          {
            "addr": "1479c2592",
            "instruction": "mov [rbp+170h+var_B0], rbx",
            "label": "loc_1479C2592"
          },
          {
            "addr": "1479c2599",
            "instruction": "lea rcx, [rbp+170h+var_A0]",
            "label": "loc_1479C2599"
          },
          {
            "addr": "1479c25a0",
            "instruction": "lea rdx, [rbp+170h+var_C0]"
          },
          {
            "addr": "1479c25a7",
            "instruction": "xor r8d, r8d"
          },
          {
            "addr": "1479c25aa",
            "instruction": "call sub_1431D72F0",
            "refs": [
              {
                "addr": "0x1431d72f0",
                "name": "sub_1431D72F0"
              }
            ]
          },
          {
            "addr": "1479c25af",
            "instruction": "nop"
          },
          {
            "addr": "1479c25b0",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c25b7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c25ba",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c25be",
            "instruction": "mov edx, 28h ; '('",
            "label": "loc_1479C25BE"
          },
          {
            "addr": "1479c25c3",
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
            "addr": "1479c25c9",
            "instruction": "nop"
          },
          {
            "addr": "1479c25ca",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479c25cd",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c25d0",
            "instruction": "jz loc_1479C31EE",
            "refs": [
              {
                "addr": "0x1479c31ee",
                "name": "loc_1479C31EE"
              }
            ]
          },
          {
            "addr": "1479c25d6",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1479C25D6"
          },
          {
            "addr": "1479c25d9",
            "instruction": "movaps [rbp+170h+var_90], xmm0"
          },
          {
            "addr": "1479c25e0",
            "instruction": "mov rax, qword ptr [rbp+170h+var_110+8]"
          },
          {
            "addr": "1479c25e4",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c25e7",
            "instruction": "jz short loc_1479C25F3",
            "refs": [
              {
                "addr": "0x1479c25f3",
                "name": "loc_1479C25F3"
              }
            ]
          },
          {
            "addr": "1479c25e9",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "1479c25ed",
            "instruction": "mov rax, qword ptr [rbp+170h+var_110+8]"
          },
          {
            "addr": "1479c25f1",
            "instruction": "jmp short loc_1479C25F5",
            "refs": [
              {
                "addr": "0x1479c25f5",
                "name": "loc_1479C25F5"
              }
            ]
          },
          {
            "addr": "1479c25f3",
            "instruction": "xor eax, eax",
            "label": "loc_1479C25F3"
          },
          {
            "addr": "1479c25f5",
            "instruction": "mov rcx, qword ptr [rbp+170h+var_110]",
            "label": "loc_1479C25F5"
          },
          {
            "addr": "1479c25f9",
            "instruction": "mov rdx, [rbp+170h+var_100]"
          },
          {
            "addr": "1479c25fd",
            "instruction": "mov qword ptr [rbp+170h+var_90], rcx"
          },
          {
            "addr": "1479c2604",
            "instruction": "mov qword ptr [rbp+170h+var_90+8], rax"
          },
          {
            "addr": "1479c260b",
            "instruction": "mov [rbp+170h+var_80], rdx"
          },
          {
            "addr": "1479c2612",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c2615",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c261b",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "1479c261e",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c2624",
            "instruction": "mov rax, [rbp+170h+var_A0]"
          },
          {
            "addr": "1479c262b",
            "instruction": "mov [rbp+170h+var_A0], 0"
          },
          {
            "addr": "1479c2636",
            "instruction": "mov [rbp+170h+var_1C0], rax"
          },
          {
            "addr": "1479c263a",
            "instruction": "lea r9, qword_1539A8038",
            "label": "loc_1479C263A",
            "refs": [
              {
                "addr": "0x1539a8038",
                "name": "qword_1539A8038"
              }
            ]
          },
          {
            "addr": "1479c2641",
            "instruction": "lea rdx, [rbp+170h+var_1C0]"
          },
          {
            "addr": "1479c2645",
            "instruction": "lea r8, [rbp+170h+var_90]"
          },
          {
            "addr": "1479c264c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c264f",
            "instruction": "mov [rbp+170h+var_40], rdi"
          },
          {
            "addr": "1479c2656",
            "instruction": "call sub_145C817B0",
            "refs": [
              {
                "addr": "0x145c817b0",
                "name": "sub_145C817B0"
              }
            ]
          },
          {
            "addr": "1479c265b",
            "instruction": "nop"
          },
          {
            "addr": "1479c265c",
            "instruction": "mov rbx, [rbp+170h+var_48]",
            "label": "loc_1479C265C"
          },
          {
            "addr": "1479c2663",
            "instruction": "lea rax, [rbx+290h]"
          },
          {
            "addr": "1479c266a",
            "instruction": "mov [rbp+170h+var_140], rax"
          },
          {
            "addr": "1479c266e",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c2675",
            "instruction": "mov [rax], rcx"
          },
          {
            "addr": "1479c2678",
            "instruction": "mov rcx, [rbp+170h+var_A0]"
          },
          {
            "addr": "1479c267f",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c2682",
            "instruction": "jz short loc_1479C2695",
            "refs": [
              {
                "addr": "0x1479c2695",
                "name": "loc_1479C2695"
              }
            ]
          },
          {
            "addr": "1479c2684",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2687",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c268a",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479c268f",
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
            "addr": "1479c2695",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1479C2695"
          },
          {
            "addr": "1479c2698",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_F8+8]"
          },
          {
            "addr": "1479c269f",
            "instruction": "movups [rbp+170h+var_F8], xmm0"
          },
          {
            "addr": "1479c26a3",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c26a6",
            "instruction": "jz short loc_1479C2717",
            "refs": [
              {
                "addr": "0x1479c2717",
                "name": "loc_1479C2717"
              }
            ]
          },
          {
            "addr": "1479c26a8",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c26ac",
            "instruction": "jnz short loc_1479C26D3",
            "refs": [
              {
                "addr": "0x1479c26d3",
                "name": "loc_1479C26D3"
              }
            ]
          },
          {
            "addr": "1479c26ae",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c26b1",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c26b4",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c26b7",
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
            "addr": "1479c26bd",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c26c1",
            "instruction": "jnz short loc_1479C26D3",
            "refs": [
              {
                "addr": "0x1479c26d3",
                "name": "loc_1479C26D3"
              }
            ]
          },
          {
            "addr": "1479c26c3",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c26c6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c26ca",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c26cd",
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
            "addr": "1479c26d3",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_F8+8]",
            "label": "loc_1479C26D3"
          },
          {
            "addr": "1479c26da",
            "instruction": "mov [rbp+170h+var_E8], 0"
          },
          {
            "addr": "1479c26e5",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c26e8",
            "instruction": "jz short loc_1479C2722",
            "refs": [
              {
                "addr": "0x1479c2722",
                "name": "loc_1479C2722"
              }
            ]
          },
          {
            "addr": "1479c26ea",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c26ee",
            "instruction": "jnz short loc_1479C2722",
            "refs": [
              {
                "addr": "0x1479c2722",
                "name": "loc_1479C2722"
              }
            ]
          },
          {
            "addr": "1479c26f0",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c26f3",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c26f6",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c26f9",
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
            "addr": "1479c26ff",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2703",
            "instruction": "jnz short loc_1479C2722",
            "refs": [
              {
                "addr": "0x1479c2722",
                "name": "loc_1479C2722"
              }
            ]
          },
          {
            "addr": "1479c2705",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2708",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c270c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c270f",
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
            "addr": "1479c2715",
            "instruction": "jmp short loc_1479C2722",
            "refs": [
              {
                "addr": "0x1479c2722",
                "name": "loc_1479C2722"
              }
            ]
          },
          {
            "addr": "1479c2717",
            "instruction": "mov [rbp+170h+var_E8], 0",
            "label": "loc_1479C2717"
          },
          {
            "addr": "1479c2722",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_128+8]",
            "label": "loc_1479C2722"
          },
          {
            "addr": "1479c2726",
            "instruction": "movups [rbp+170h+var_128], xmm6"
          },
          {
            "addr": "1479c272a",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c272d",
            "instruction": "jz short loc_1479C2796",
            "refs": [
              {
                "addr": "0x1479c2796",
                "name": "loc_1479C2796"
              }
            ]
          },
          {
            "addr": "1479c272f",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c2733",
            "instruction": "jnz short loc_1479C275A",
            "refs": [
              {
                "addr": "0x1479c275a",
                "name": "loc_1479C275A"
              }
            ]
          },
          {
            "addr": "1479c2735",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2738",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c273b",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c273e",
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
            "addr": "1479c2744",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2748",
            "instruction": "jnz short loc_1479C275A",
            "refs": [
              {
                "addr": "0x1479c275a",
                "name": "loc_1479C275A"
              }
            ]
          },
          {
            "addr": "1479c274a",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c274d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2751",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2754",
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
            "addr": "1479c275a",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_128+8]",
            "label": "loc_1479C275A"
          },
          {
            "addr": "1479c275e",
            "instruction": "mov [rbp+170h+var_118], 0"
          },
          {
            "addr": "1479c2766",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2769",
            "instruction": "jz short loc_1479C2796",
            "refs": [
              {
                "addr": "0x1479c2796",
                "name": "loc_1479C2796"
              }
            ]
          },
          {
            "addr": "1479c276b",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c276f",
            "instruction": "jnz short loc_1479C2796",
            "refs": [
              {
                "addr": "0x1479c2796",
                "name": "loc_1479C2796"
              }
            ]
          },
          {
            "addr": "1479c2771",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2774",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2777",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c277a",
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
            "addr": "1479c2780",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2784",
            "instruction": "jnz short loc_1479C2796",
            "refs": [
              {
                "addr": "0x1479c2796",
                "name": "loc_1479C2796"
              }
            ]
          },
          {
            "addr": "1479c2786",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2789",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c278d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2790",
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
            "addr": "1479c2796",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_E0+8]",
            "label": "loc_1479C2796"
          },
          {
            "addr": "1479c279d",
            "instruction": "movaps [rbp+170h+var_E0], xmm6"
          },
          {
            "addr": "1479c27a4",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c27a7",
            "instruction": "jz short loc_1479C2818",
            "refs": [
              {
                "addr": "0x1479c2818",
                "name": "loc_1479C2818"
              }
            ]
          },
          {
            "addr": "1479c27a9",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c27ad",
            "instruction": "jnz short loc_1479C27D4",
            "refs": [
              {
                "addr": "0x1479c27d4",
                "name": "loc_1479C27D4"
              }
            ]
          },
          {
            "addr": "1479c27af",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c27b2",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c27b5",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c27b8",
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
            "addr": "1479c27be",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c27c2",
            "instruction": "jnz short loc_1479C27D4",
            "refs": [
              {
                "addr": "0x1479c27d4",
                "name": "loc_1479C27D4"
              }
            ]
          },
          {
            "addr": "1479c27c4",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c27c7",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c27cb",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c27ce",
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
            "addr": "1479c27d4",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_E0+8]",
            "label": "loc_1479C27D4"
          },
          {
            "addr": "1479c27db",
            "instruction": "mov [rbp+170h+var_D0], 0"
          },
          {
            "addr": "1479c27e6",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c27e9",
            "instruction": "jz short loc_1479C2823",
            "refs": [
              {
                "addr": "0x1479c2823",
                "name": "loc_1479C2823"
              }
            ]
          },
          {
            "addr": "1479c27eb",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c27ef",
            "instruction": "jnz short loc_1479C2823",
            "refs": [
              {
                "addr": "0x1479c2823",
                "name": "loc_1479C2823"
              }
            ]
          },
          {
            "addr": "1479c27f1",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c27f4",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c27f7",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c27fa",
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
            "addr": "1479c2800",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2804",
            "instruction": "jnz short loc_1479C2823",
            "refs": [
              {
                "addr": "0x1479c2823",
                "name": "loc_1479C2823"
              }
            ]
          },
          {
            "addr": "1479c2806",
            "instruction": "mov rax, [rdi]"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x58",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_1C8",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0x100",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x130",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x1b8",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_60",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0x1f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x230",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "unsigned __int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "unsigned __int64"
          },
          {
            "name": "arg1",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 700
      }
    },
    {
      "addr": "0x1479C1AF0",
      "asm": {
        "name": "sub_1479C1AF0",
        "start_ea": "0x1479c1af0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479c2809",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c280d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2810",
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
            "addr": "1479c2816",
            "instruction": "jmp short loc_1479C2823",
            "refs": [
              {
                "addr": "0x1479c2823",
                "name": "loc_1479C2823"
              }
            ]
          },
          {
            "addr": "1479c2818",
            "instruction": "mov [rbp+170h+var_D0], 0",
            "label": "loc_1479C2818"
          },
          {
            "addr": "1479c2823",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1479C2823"
          },
          {
            "addr": "1479c2826",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_60+8]"
          },
          {
            "addr": "1479c282d",
            "instruction": "movups [rbp+170h+var_60], xmm0"
          },
          {
            "addr": "1479c2834",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2837",
            "instruction": "jz short loc_1479C28A6",
            "refs": [
              {
                "addr": "0x1479c28a6",
                "name": "loc_1479C28A6"
              }
            ]
          },
          {
            "addr": "1479c2839",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c283d",
            "instruction": "jnz short loc_1479C2864",
            "refs": [
              {
                "addr": "0x1479c2864",
                "name": "loc_1479C2864"
              }
            ]
          },
          {
            "addr": "1479c283f",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2842",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2845",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2848",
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
            "addr": "1479c284e",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2852",
            "instruction": "jnz short loc_1479C2864",
            "refs": [
              {
                "addr": "0x1479c2864",
                "name": "loc_1479C2864"
              }
            ]
          },
          {
            "addr": "1479c2854",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2857",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c285b",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c285e",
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
            "addr": "1479c2864",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_60+8]",
            "label": "loc_1479C2864"
          },
          {
            "addr": "1479c286b",
            "instruction": "mov [rbp+170h+var_50], 0"
          },
          {
            "addr": "1479c2876",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2879",
            "instruction": "jz short loc_1479C28A6",
            "refs": [
              {
                "addr": "0x1479c28a6",
                "name": "loc_1479C28A6"
              }
            ]
          },
          {
            "addr": "1479c287b",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c287f",
            "instruction": "jnz short loc_1479C28A6",
            "refs": [
              {
                "addr": "0x1479c28a6",
                "name": "loc_1479C28A6"
              }
            ]
          },
          {
            "addr": "1479c2881",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2884",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2887",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c288a",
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
            "addr": "1479c2890",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2894",
            "instruction": "jnz short loc_1479C28A6",
            "refs": [
              {
                "addr": "0x1479c28a6",
                "name": "loc_1479C28A6"
              }
            ]
          },
          {
            "addr": "1479c2896",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2899",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c289d",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c28a0",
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
            "addr": "1479c28a6",
            "instruction": "cmp byte ptr [rbp+170h+SRWLock+8], 1",
            "label": "loc_1479C28A6"
          },
          {
            "addr": "1479c28ad",
            "instruction": "jnz short loc_1479C28BB",
            "refs": [
              {
                "addr": "0x1479c28bb",
                "name": "loc_1479C28BB"
              }
            ]
          },
          {
            "addr": "1479c28af",
            "instruction": "mov rcx, [rbp+170h+SRWLock]; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "1479c28b6",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "1479c28bb",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_1479C28BB"
          },
          {
            "addr": "1479c28be",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_110+8]"
          },
          {
            "addr": "1479c28c2",
            "instruction": "movups [rbp+170h+var_110], xmm0"
          },
          {
            "addr": "1479c28c6",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c28c9",
            "instruction": "jz short loc_1479C2932",
            "refs": [
              {
                "addr": "0x1479c2932",
                "name": "loc_1479C2932"
              }
            ]
          },
          {
            "addr": "1479c28cb",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c28cf",
            "instruction": "jnz short loc_1479C28F6",
            "refs": [
              {
                "addr": "0x1479c28f6",
                "name": "loc_1479C28F6"
              }
            ]
          },
          {
            "addr": "1479c28d1",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c28d4",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c28d7",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c28da",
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
            "addr": "1479c28e0",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c28e4",
            "instruction": "jnz short loc_1479C28F6",
            "refs": [
              {
                "addr": "0x1479c28f6",
                "name": "loc_1479C28F6"
              }
            ]
          },
          {
            "addr": "1479c28e6",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c28e9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c28ed",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c28f0",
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
            "addr": "1479c28f6",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_110+8]",
            "label": "loc_1479C28F6"
          },
          {
            "addr": "1479c28fa",
            "instruction": "mov [rbp+170h+var_100], 0"
          },
          {
            "addr": "1479c2902",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2905",
            "instruction": "jz short loc_1479C2932",
            "refs": [
              {
                "addr": "0x1479c2932",
                "name": "loc_1479C2932"
              }
            ]
          },
          {
            "addr": "1479c2907",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c290b",
            "instruction": "jnz short loc_1479C2932",
            "refs": [
              {
                "addr": "0x1479c2932",
                "name": "loc_1479C2932"
              }
            ]
          },
          {
            "addr": "1479c290d",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2910",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2913",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2916",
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
            "addr": "1479c291c",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2920",
            "instruction": "jnz short loc_1479C2932",
            "refs": [
              {
                "addr": "0x1479c2932",
                "name": "loc_1479C2932"
              }
            ]
          },
          {
            "addr": "1479c2922",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2925",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2929",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c292c",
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
            "addr": "1479c2932",
            "instruction": "add rbx, 298h",
            "label": "loc_1479C2932"
          },
          {
            "addr": "1479c2939",
            "instruction": "cmp qword ptr [rsi+178h], 0"
          },
          {
            "addr": "1479c2941",
            "instruction": "mov [rbp+170h+var_138], rbx"
          },
          {
            "addr": "1479c2945",
            "instruction": "jz short loc_1479C297E",
            "refs": [
              {
                "addr": "0x1479c297e",
                "name": "loc_1479C297E"
              }
            ]
          },
          {
            "addr": "1479c2947",
            "instruction": "mov rcx, [rsi+30h]"
          },
          {
            "addr": "1479c294b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c294e",
            "instruction": "mov rax, [rax+440h]"
          },
          {
            "addr": "1479c2955",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1479C2955",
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
            "addr": "1479c295b",
            "instruction": "nop"
          },
          {
            "addr": "1479c295c",
            "instruction": "test al, al"
          },
          {
            "addr": "1479c295e",
            "instruction": "jz short loc_1479C297E",
            "refs": [
              {
                "addr": "0x1479c297e",
                "name": "loc_1479C297E"
              }
            ]
          },
          {
            "addr": "1479c2960",
            "instruction": "mov rax, [rsi+20h]"
          },
          {
            "addr": "1479c2964",
            "instruction": "mov rcx, [rax+10h]"
          },
          {
            "addr": "1479c2968",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c296b",
            "instruction": "jz loc_1479C2F53",
            "refs": [
              {
                "addr": "0x1479c2f53",
                "name": "loc_1479C2F53"
              }
            ]
          },
          {
            "addr": "1479c2971",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "1479c2975",
            "instruction": "mov rdi, [rax+10h]"
          },
          {
            "addr": "1479c2979",
            "instruction": "jmp loc_1479C2F55",
            "refs": [
              {
                "addr": "0x1479c2f55",
                "name": "loc_1479C2F55"
              }
            ]
          },
          {
            "addr": "1479c297e",
            "instruction": "mov qword ptr [rbx], 0",
            "label": "loc_1479C297E"
          },
          {
            "addr": "1479c2985",
            "instruction": "mov rcx, [rsi+30h]",
            "label": "loc_1479C2985"
          },
          {
            "addr": "1479c2989",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c298c",
            "instruction": "mov rax, [rax+440h]"
          },
          {
            "addr": "1479c2993",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1479C2993",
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
            "addr": "1479c2999",
            "instruction": "nop"
          },
          {
            "addr": "1479c299a",
            "instruction": "mov byte ptr [rbp+170h+var_40], al"
          },
          {
            "addr": "1479c29a0",
            "instruction": "test al, al"
          },
          {
            "addr": "1479c29a2",
            "instruction": "jz short loc_1479C29F2",
            "refs": [
              {
                "addr": "0x1479c29f2",
                "name": "loc_1479C29F2"
              }
            ]
          },
          {
            "addr": "1479c29a4",
            "instruction": "mov rcx, [rsi+30h]"
          },
          {
            "addr": "1479c29a8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c29ab",
            "instruction": "mov rax, [rax+8F0h]"
          },
          {
            "addr": "1479c29b2",
            "instruction": "lea rdx, [rbp+170h+var_90]",
            "label": "loc_1479C29B2"
          },
          {
            "addr": "1479c29b9",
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
            "addr": "1479c29bf",
            "instruction": "nop"
          },
          {
            "addr": "1479c29c0",
            "instruction": "mov rax, qword ptr [rbp+170h+var_90]"
          },
          {
            "addr": "1479c29c7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c29ca",
            "instruction": "jz loc_1479C2E94",
            "refs": [
              {
                "addr": "0x1479c2e94",
                "name": "loc_1479C2E94"
              }
            ]
          },
          {
            "addr": "1479c29d0",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479c29d3",
            "instruction": "jnz short loc_1479C29E2",
            "refs": [
              {
                "addr": "0x1479c29e2",
                "name": "loc_1479C29E2"
              }
            ]
          },
          {
            "addr": "1479c29d5",
            "instruction": "mov rax, cs:qword_1539B58C0",
            "label": "loc_1479C29D5",
            "refs": [
              {
                "addr": "0x1539b58c0",
                "name": "qword_1539B58C0"
              }
            ]
          },
          {
            "addr": "1479c29dc",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479c29e2",
            "instruction": "mov rax, [rbp+170h+var_80]",
            "label": "loc_1479C29E2"
          },
          {
            "addr": "1479c29e9",
            "instruction": "mov rbx, [rax+450h]"
          },
          {
            "addr": "1479c29f0",
            "instruction": "jmp short loc_1479C29F4",
            "refs": [
              {
                "addr": "0x1479c29f4",
                "name": "loc_1479C29F4"
              }
            ]
          },
          {
            "addr": "1479c29f2",
            "instruction": "xor ebx, ebx",
            "label": "loc_1479C29F2"
          },
          {
            "addr": "1479c29f4",
            "instruction": "mov rcx, [rsi+30h]",
            "label": "loc_1479C29F4"
          },
          {
            "addr": "1479c29f8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c29fb",
            "instruction": "mov rax, [rax+4A8h]"
          },
          {
            "addr": "1479c2a02",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1479C2A02",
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
            "addr": "1479c2a08",
            "instruction": "nop"
          },
          {
            "addr": "1479c2a09",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479c2a0c",
            "instruction": "mov eax, cs:dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c2a12",
            "instruction": "mov ecx, cs:TlsIndex",
            "refs": [
              {
                "addr": "0x153910ee8",
                "name": "TlsIndex"
              }
            ]
          },
          {
            "addr": "1479c2a18",
            "instruction": "mov rdx, gs:58h"
          },
          {
            "addr": "1479c2a21",
            "instruction": "mov rcx, [rdx+rcx*8]"
          },
          {
            "addr": "1479c2a25",
            "instruction": "cmp eax, [rcx+4]"
          },
          {
            "addr": "1479c2a2b",
            "instruction": "jg loc_1479C3291",
            "refs": [
              {
                "addr": "0x1479c3291",
                "name": "loc_1479C3291"
              }
            ]
          },
          {
            "addr": "1479c2a31",
            "instruction": "mov rcx, [rsi+30h]",
            "label": "loc_1479C2A31"
          },
          {
            "addr": "1479c2a35",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2a38",
            "instruction": "mov rax, [rax+5F0h]"
          },
          {
            "addr": "1479c2a3f",
            "instruction": "lea rdx, [rbp+170h+SRWLock]"
          },
          {
            "addr": "1479c2a46",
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
            "addr": "1479c2a4c",
            "instruction": "nop"
          },
          {
            "addr": "1479c2a4d",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c2a54",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2a57",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2a5b",
            "instruction": "mov edx, 50h ; 'P'",
            "label": "loc_1479C2A5B"
          },
          {
            "addr": "1479c2a60",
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
            "addr": "1479c2a66",
            "instruction": "nop"
          },
          {
            "addr": "1479c2a67",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "1479c2a6a",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2a6d",
            "instruction": "jz loc_1479C31FE",
            "refs": [
              {
                "addr": "0x1479c31fe",
                "name": "loc_1479C31FE"
              }
            ]
          },
          {
            "addr": "1479c2a73",
            "instruction": "lea r9, [rsi+198h]",
            "label": "loc_1479C2A73"
          },
          {
            "addr": "1479c2a7a",
            "instruction": "mov [rsp+1F0h+var_1C8], rbx",
            "label": "loc_1479C2A7A"
          },
          {
            "addr": "1479c2a7f",
            "instruction": "mov [rsp+1F0h+Reserved], rdi"
          },
          {
            "addr": "1479c2a84",
            "instruction": "lea r8, qword_1539A8038",
            "refs": [
              {
                "addr": "0x1539a8038",
                "name": "qword_1539A8038"
              }
            ]
          },
          {
            "addr": "1479c2a8b",
            "instruction": "lea rdx, [rbp+170h+SRWLock]"
          },
          {
            "addr": "1479c2a92",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "1479c2a95",
            "instruction": "mov [rbp+170h+var_98], r14"
          },
          {
            "addr": "1479c2a9c",
            "instruction": "call sub_145C7F7E0",
            "refs": [
              {
                "addr": "0x145c7f7e0",
                "name": "sub_145C7F7E0"
              }
            ]
          },
          {
            "addr": "1479c2aa1",
            "instruction": "nop"
          },
          {
            "addr": "1479c2aa2",
            "instruction": "mov rbx, [rbp+170h+var_48]",
            "label": "loc_1479C2AA2"
          },
          {
            "addr": "1479c2aa9",
            "instruction": "lea rax, [rbx+2A0h]"
          },
          {
            "addr": "1479c2ab0",
            "instruction": "mov [rbp+170h+var_130], rax"
          },
          {
            "addr": "1479c2ab4",
            "instruction": "mov rcx, [rbp+170h+var_98]"
          },
          {
            "addr": "1479c2abb",
            "instruction": "mov [rax], rcx"
          },
          {
            "addr": "1479c2abe",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c2ac1",
            "instruction": "mov rdi, [rbp+170h+SRWLock+8]"
          },
          {
            "addr": "1479c2ac8",
            "instruction": "movups xmmword ptr [rbp+170h+SRWLock], xmm0"
          },
          {
            "addr": "1479c2acf",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2ad2",
            "instruction": "jz short loc_1479C2B41",
            "refs": [
              {
                "addr": "0x1479c2b41",
                "name": "loc_1479C2B41"
              }
            ]
          },
          {
            "addr": "1479c2ad4",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c2ad8",
            "instruction": "jnz short loc_1479C2AFF",
            "refs": [
              {
                "addr": "0x1479c2aff",
                "name": "loc_1479C2AFF"
              }
            ]
          },
          {
            "addr": "1479c2ada",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2add",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2ae0",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2ae3",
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
            "addr": "1479c2ae9",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2aed",
            "instruction": "jnz short loc_1479C2AFF",
            "refs": [
              {
                "addr": "0x1479c2aff",
                "name": "loc_1479C2AFF"
              }
            ]
          },
          {
            "addr": "1479c2aef",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2af2",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2af6",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2af9",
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
            "addr": "1479c2aff",
            "instruction": "mov rdi, [rbp+170h+SRWLock+8]",
            "label": "loc_1479C2AFF"
          },
          {
            "addr": "1479c2b06",
            "instruction": "mov qword ptr [rbp+170h+var_60], 0"
          },
          {
            "addr": "1479c2b11",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2b14",
            "instruction": "jz short loc_1479C2B41",
            "refs": [
              {
                "addr": "0x1479c2b41",
                "name": "loc_1479C2B41"
              }
            ]
          },
          {
            "addr": "1479c2b16",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c2b1a",
            "instruction": "jnz short loc_1479C2B41",
            "refs": [
              {
                "addr": "0x1479c2b41",
                "name": "loc_1479C2B41"
              }
            ]
          },
          {
            "addr": "1479c2b1c",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2b1f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2b22",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2b25",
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
            "addr": "1479c2b2b",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2b2f",
            "instruction": "jnz short loc_1479C2B41",
            "refs": [
              {
                "addr": "0x1479c2b41",
                "name": "loc_1479C2B41"
              }
            ]
          },
          {
            "addr": "1479c2b31",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2b34",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2b38",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2b3b",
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
            "addr": "1479c2b41",
            "instruction": "cmp byte ptr [rbp+170h+var_40], 0",
            "label": "loc_1479C2B41"
          },
          {
            "addr": "1479c2b48",
            "instruction": "jz loc_1479C2BD1",
            "refs": [
              {
                "addr": "0x1479c2bd1",
                "name": "loc_1479C2BD1"
              }
            ]
          },
          {
            "addr": "1479c2b4e",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c2b51",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_90+8]"
          },
          {
            "addr": "1479c2b58",
            "instruction": "movups [rbp+170h+var_90], xmm0"
          },
          {
            "addr": "1479c2b5f",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2b62",
            "instruction": "jz short loc_1479C2BD1",
            "refs": [
              {
                "addr": "0x1479c2bd1",
                "name": "loc_1479C2BD1"
              }
            ]
          },
          {
            "addr": "1479c2b64",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c2b68",
            "instruction": "jnz short loc_1479C2B8F",
            "refs": [
              {
                "addr": "0x1479c2b8f",
                "name": "loc_1479C2B8F"
              }
            ]
          },
          {
            "addr": "1479c2b6a",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2b6d",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2b70",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2b73",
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
            "addr": "1479c2b79",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2b7d",
            "instruction": "jnz short loc_1479C2B8F",
            "refs": [
              {
                "addr": "0x1479c2b8f",
                "name": "loc_1479C2B8F"
              }
            ]
          },
          {
            "addr": "1479c2b7f",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2b82",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2b86",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2b89",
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
            "addr": "1479c2b8f",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_90+8]",
            "label": "loc_1479C2B8F"
          },
          {
            "addr": "1479c2b96",
            "instruction": "mov [rbp+170h+var_80], 0"
          },
          {
            "addr": "1479c2ba1",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2ba4",
            "instruction": "jz short loc_1479C2BD1",
            "refs": [
              {
                "addr": "0x1479c2bd1",
                "name": "loc_1479C2BD1"
              }
            ]
          },
          {
            "addr": "1479c2ba6",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c2baa",
            "instruction": "jnz short loc_1479C2BD1",
            "refs": [
              {
                "addr": "0x1479c2bd1",
                "name": "loc_1479C2BD1"
              }
            ]
          },
          {
            "addr": "1479c2bac",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2baf",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2bb2",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2bb5",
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
            "addr": "1479c2bbb",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2bbf",
            "instruction": "jnz short loc_1479C2BD1",
            "refs": [
              {
                "addr": "0x1479c2bd1",
                "name": "loc_1479C2BD1"
              }
            ]
          },
          {
            "addr": "1479c2bc1",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2bc4",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2bc8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2bcb",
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
            "addr": "1479c2bd1",
            "instruction": "lea rax, [rbx+2A8h]",
            "label": "loc_1479C2BD1"
          },
          {
            "addr": "1479c2bd8",
            "instruction": "mov [rbp+170h+var_98], rax"
          },
          {
            "addr": "1479c2bdf",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c2be2",
            "instruction": "movups xmmword ptr [rbx+2A8h], xmm0"
          },
          {
            "addr": "1479c2be9",
            "instruction": "mov rax, [rsi+180h]"
          },
          {
            "addr": "1479c2bf0",
            "instruction": "mov [rbx+2A8h], rax"
          },
          {
            "addr": "1479c2bf7",
            "instruction": "mov rax, [rsi+188h]"
          },
          {
            "addr": "1479c2bfe",
            "instruction": "mov [rbx+2B0h], rax"
          },
          {
            "addr": "1479c2c05",
            "instruction": "movups xmmword ptr [rsi+180h], xmm0"
          },
          {
            "addr": "1479c2c0c",
            "instruction": "mov rax, [rsi+190h]"
          },
          {
            "addr": "1479c2c13",
            "instruction": "mov [rbx+2B8h], rax"
          },
          {
            "addr": "1479c2c1a",
            "instruction": "mov qword ptr [rsi+190h], 0"
          },
          {
            "addr": "1479c2c25",
            "instruction": "mov rbx, cs:qword_1539AF3E0",
            "refs": [
              {
                "addr": "0x1539af3e0",
                "name": "qword_1539AF3E0"
              }
            ]
          },
          {
            "addr": "1479c2c2c",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "1479c2c2f",
            "instruction": "jnz loc_1479C2CC2",
            "refs": [
              {
                "addr": "0x1479c2cc2",
                "name": "loc_1479C2CC2"
              }
            ]
          },
          {
            "addr": "1479c2c35",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c2c3c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2c3f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2c43",
            "instruction": "mov edx, 70h ; 'p'",
            "label": "loc_1479C2C43"
          },
          {
            "addr": "1479c2c48",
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
            "addr": "1479c2c4e",
            "instruction": "nop"
          },
          {
            "addr": "1479c2c4f",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "1479c2c52",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2c55",
            "instruction": "jz loc_1479C322E",
            "refs": [
              {
                "addr": "0x1479c322e",
                "name": "loc_1479C322E"
              }
            ]
          },
          {
            "addr": "1479c2c5b",
            "instruction": "lea rax, aMainThread; \"Main Thread\"",
            "label": "loc_1479C2C5B",
            "refs": [
              {
                "addr": "0x1509091ca",
                "name": "aMainThread",
                "string": "Main Thread"
              }
            ]
          },
          {
            "addr": "1479c2c62",
            "instruction": "mov [rbp+170h+SRWLock], rax"
          },
          {
            "addr": "1479c2c69",
            "instruction": "mov [rbp+170h+SRWLock+8], 0Bh"
          },
          {
            "addr": "1479c2c74",
            "instruction": "lea rdx, [rbp+170h+SRWLock]",
            "label": "loc_1479C2C74"
          },
          {
            "addr": "1479c2c7b",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1479c2c7e",
            "instruction": "mov r8w, 3Ch ; '<'"
          },
          {
            "addr": "1479c2c83",
            "instruction": "mov [rbp+170h+var_40], rsi"
          },
          {
            "addr": "1479c2c8a",
            "instruction": "call sub_141108090",
            "refs": [
              {
                "addr": "0x141108090",
                "name": "sub_141108090"
              }
            ]
          },
          {
            "addr": "1479c2c8f",
            "instruction": "nop"
          },
          {
            "addr": "1479c2c90",
            "instruction": "mov rcx, cs:qword_1539AF3E0",
            "label": "loc_1479C2C90",
            "refs": [
              {
                "addr": "0x1539af3e0",
                "name": "qword_1539AF3E0"
              }
            ]
          },
          {
            "addr": "1479c2c97",
            "instruction": "mov rbx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c2c9e",
            "instruction": "mov cs:qword_1539AF3E0, rbx",
            "refs": [
              {
                "addr": "0x1539af3e0",
                "name": "qword_1539AF3E0"
              }
            ]
          },
          {
            "addr": "1479c2ca5",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c2ca8",
            "instruction": "jz short loc_1479C2CC2",
            "refs": [
              {
                "addr": "0x1479c2cc2",
                "name": "loc_1479C2CC2"
              }
            ]
          },
          {
            "addr": "1479c2caa",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2cad",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2cb0",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479c2cb5",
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
            "addr": "1479c2cbb",
            "instruction": "mov rbx, cs:qword_1539AF3E0",
            "refs": [
              {
                "addr": "0x1539af3e0",
                "name": "qword_1539AF3E0"
              }
            ]
          },
          {
            "addr": "1479c2cc2",
            "instruction": "mov rax, qword ptr cs:xmmword_1539AF410",
            "label": "loc_1479C2CC2",
            "refs": [
              {
                "addr": "0x1539af410",
                "name": "xmmword_1539AF410"
              }
            ]
          },
          {
            "addr": "1479c2cc9",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2ccc",
            "instruction": "jz loc_1479C2E72",
            "refs": [
              {
                "addr": "0x1479c2e72",
                "name": "loc_1479C2E72"
              }
            ]
          },
          {
            "addr": "1479c2cd2",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479c2cd5",
            "instruction": "jnz short loc_1479C2CE4",
            "refs": [
              {
                "addr": "0x1479c2ce4",
                "name": "loc_1479C2CE4"
              }
            ]
          },
          {
            "addr": "1479c2cd7",
            "instruction": "mov rax, cs:qword_153958D28",
            "label": "loc_1479C2CD7",
            "refs": [
              {
                "addr": "0x153958d28",
                "name": "qword_153958D28"
              }
            ]
          },
          {
            "addr": "1479c2cde",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479c2ce4",
            "instruction": "mov rsi, cs:qword_1539AF420",
            "label": "loc_1479C2CE4",
            "refs": [
              {
                "addr": "0x1539af420",
                "name": "qword_1539AF420"
              }
            ]
          },
          {
            "addr": "1479c2ceb",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c2cf2",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2cf5",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2cf9",
            "instruction": "mov edx, 150h",
            "label": "loc_1479C2CF9"
          },
          {
            "addr": "1479c2cfe",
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
            "addr": "1479c2d04",
            "instruction": "nop"
          },
          {
            "addr": "1479c2d05",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479c2d08",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2d0b",
            "instruction": "jz loc_1479C320E",
            "refs": [
              {
                "addr": "0x1479c320e",
                "name": "loc_1479C320E"
              }
            ]
          },
          {
            "addr": "1479c2d11",
            "instruction": "mov [rbp+170h+var_40], rdi",
            "label": "loc_1479C2D11"
          },
          {
            "addr": "1479c2d18",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c2d1b",
            "instruction": "movaps [rbp+170h+var_60], xmm0"
          },
          {
            "addr": "1479c2d22",
            "instruction": "movaps xmmword ptr [rbp+170h+SRWLock], xmm0"
          },
          {
            "addr": "1479c2d29",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c2d30",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2d33",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2d37",
            "instruction": "mov edx, 20h ; ' '",
            "label": "loc_1479C2D37"
          },
          {
            "addr": "1479c2d3c",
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
            "addr": "1479c2d42",
            "instruction": "nop"
          },
          {
            "addr": "1479c2d43",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479c2d46",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2d49",
            "instruction": "jz loc_1479C321E",
            "refs": [
              {
                "addr": "0x1479c321e",
                "name": "loc_1479C321E"
              }
            ]
          },
          {
            "addr": "1479c2d4f",
            "instruction": "mov [rbp+170h+SRWLock], rdi",
            "label": "loc_1479C2D4F"
          },
          {
            "addr": "1479c2d56",
            "instruction": "mov qword ptr [rbp+170h+var_60], 1Dh"
          },
          {
            "addr": "1479c2d61",
            "instruction": "mov qword ptr [rbp+170h+var_60+8], 1Fh"
          },
          {
            "addr": "1479c2d6c",
            "instruction": "movups xmm0, cs:xmmword_150859FC2+0Dh"
          },
          {
            "addr": "1479c2d73",
            "instruction": "movups xmmword ptr [rdi+0Dh], xmm0"
          },
          {
            "addr": "1479c2d77",
            "instruction": "movups xmm0, cs:xmmword_150859FC2",
            "refs": [
              {
                "addr": "0x150859fc2",
                "name": "xmmword_150859FC2"
              }
            ]
          },
          {
            "addr": "1479c2d7e",
            "instruction": "movups xmmword ptr [rdi], xmm0"
          },
          {
            "addr": "1479c2d81",
            "instruction": "mov byte ptr [rdi+1Dh], 0"
          },
          {
            "addr": "1479c2d85",
            "instruction": "lea r9, [rbp+170h+SRWLock]"
          },
          {
            "addr": "1479c2d8c",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c2d93",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "1479c2d96",
            "instruction": "mov r8, rbx"
          },
          {
            "addr": "1479c2d99",
            "instruction": "call sub_141109CE0",
            "refs": [
              {
                "addr": "0x141109ce0",
                "name": "sub_141109CE0"
              }
            ]
          },
          {
            "addr": "1479c2d9e",
            "instruction": "nop"
          },
          {
            "addr": "1479c2d9f",
            "instruction": "mov rax, [rbp+170h+var_78]",
            "label": "loc_1479C2D9F"
          },
          {
            "addr": "1479c2da6",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "1479c2da9",
            "instruction": "mov rdx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c2db0",
            "instruction": "mov [rax], rdx"
          },
          {
            "addr": "1479c2db3",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c2db6",
            "instruction": "jz short loc_1479C2DC9",
            "refs": [
              {
                "addr": "0x1479c2dc9",
                "name": "loc_1479C2DC9"
              }
            ]
          },
          {
            "addr": "1479c2db8",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2dbb",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2dbe",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479c2dc3",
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
            "addr": "1479c2dc9",
            "instruction": "lea rdi, stru_153959240",
            "label": "loc_1479C2DC9",
            "refs": [
              {
                "addr": "0x153959240",
                "name": "stru_153959240"
              }
            ]
          },
          {
            "addr": "1479c2dd0",
            "instruction": "mov rcx, rdi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "1479c2dd3",
            "instruction": "call AcquireSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e08",
                "name": "AcquireSRWLockShared"
              }
            ]
          },
          {
            "addr": "1479c2dd8",
            "instruction": "lock inc cs:qword_1539592A0",
            "refs": [
              {
                "addr": "0x1539592a0",
                "name": "qword_1539592A0"
              }
            ]
          },
          {
            "addr": "1479c2de0",
            "instruction": "mov rcx, rdi; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "1479c2de3",
            "instruction": "call ReleaseSRWLockShared",
            "refs": [
              {
                "addr": "0x1500c3e2c",
                "name": "ReleaseSRWLockShared"
              }
            ]
          },
          {
            "addr": "1479c2de8",
            "instruction": "mov rax, qword ptr cs:xmmword_1539592A8",
            "refs": [
              {
                "addr": "0x1539592a8",
                "name": "xmmword_1539592A8"
              }
            ]
          },
          {
            "addr": "1479c2def",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2df2",
            "instruction": "mov rbx, [rbp+170h+var_48]"
          },
          {
            "addr": "1479c2df9",
            "instruction": "jz short loc_1479C2E27",
            "refs": [
              {
                "addr": "0x1479c2e27",
                "name": "loc_1479C2E27"
              }
            ]
          },
          {
            "addr": "1479c2dfb",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "1479c2dfe",
            "instruction": "jnz short loc_1479C2E27",
            "refs": [
              {
                "addr": "0x1479c2e27",
                "name": "loc_1479C2E27"
              }
            ]
          },
          {
            "addr": "1479c2e00",
            "instruction": "mov rcx, qword ptr cs:xmmword_1539592A8+8"
          },
          {
            "addr": "1479c2e07",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c2e0a",
            "instruction": "jz loc_1479C307C",
            "refs": [
              {
                "addr": "0x1479c307c",
                "name": "loc_1479C307C"
              }
            ]
          },
          {
            "addr": "1479c2e10",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "1479c2e14",
            "instruction": "mov rax, qword ptr cs:xmmword_1539592A8",
            "refs": [
              {
                "addr": "0x1539592a8",
                "name": "xmmword_1539592A8"
              }
            ]
          },
          {
            "addr": "1479c2e1b",
            "instruction": "mov rsi, qword ptr cs:xmmword_1539592A8+8"
          },
          {
            "addr": "1479c2e22",
            "instruction": "jmp loc_1479C307E",
            "refs": [
              {
                "addr": "0x1479c307e",
                "name": "loc_1479C307E"
              }
            ]
          },
          {
            "addr": "1479c2e27",
            "instruction": "mov [rbp+170h+SRWLock], 0",
            "label": "loc_1479C2E27"
          },
          {
            "addr": "1479c2e32",
            "instruction": "mov byte ptr [rbp+170h+SRWLock+8], 0"
          },
          {
            "addr": "1479c2e39",
            "instruction": "lea rcx, stru_153959240; SRWLock",
            "comments": [
              "SRWLock"
            ],
            "refs": [
              {
                "addr": "0x153959240",
                "name": "stru_153959240"
              }
            ]
          },
          {
            "addr": "1479c2e40",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "1479c2e45",
            "instruction": "cmp byte ptr [rbp+170h+SRWLock+8], 1",
            "label": "loc_1479C2E45"
          },
          {
            "addr": "1479c2e4c",
            "instruction": "jnz short loc_1479C2E5A",
            "refs": [
              {
                "addr": "0x1479c2e5a",
                "name": "loc_1479C2E5A"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x58",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_1C8",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0x100",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x130",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x1b8",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_60",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0x1f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x230",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "unsigned __int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "unsigned __int64"
          },
          {
            "name": "arg1",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 1050
      }
    },
    {
      "addr": "0x1479C1AF0",
      "asm": {
        "name": "sub_1479C1AF0",
        "start_ea": "0x1479c1af0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479c2e4e",
            "instruction": "mov rcx, [rbp+170h+SRWLock]; SRWLock",
            "comments": [
              "SRWLock"
            ]
          },
          {
            "addr": "1479c2e55",
            "instruction": "call sub_140BA4320",
            "refs": [
              {
                "addr": "0x140ba4320",
                "name": "sub_140BA4320"
              }
            ]
          },
          {
            "addr": "1479c2e5a",
            "instruction": "mov rax, rbx",
            "label": "loc_1479C2E5A"
          },
          {
            "addr": "1479c2e5d",
            "instruction": "movaps xmm6, [rbp+170h+var_30]"
          },
          {
            "addr": "1479c2e64",
            "instruction": "add rsp, 1D0h"
          },
          {
            "addr": "1479c2e6b",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c2e6c",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c2e6d",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c2e6e",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c2e70",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c2e71",
            "instruction": "retn"
          },
          {
            "addr": "1479c2e72",
            "instruction": "mov rax, cs:qword_153958D20",
            "label": "loc_1479C2E72",
            "refs": [
              {
                "addr": "0x153958d20",
                "name": "qword_153958D20"
              }
            ]
          },
          {
            "addr": "1479c2e79",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479c2e7f",
            "instruction": "mov rax, qword ptr cs:xmmword_1539AF410",
            "refs": [
              {
                "addr": "0x1539af410",
                "name": "xmmword_1539AF410"
              }
            ]
          },
          {
            "addr": "1479c2e86",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479c2e89",
            "instruction": "jz loc_1479C2CD7",
            "refs": [
              {
                "addr": "0x1479c2cd7",
                "name": "loc_1479C2CD7"
              }
            ]
          },
          {
            "addr": "1479c2e8f",
            "instruction": "jmp loc_1479C2CE4",
            "refs": [
              {
                "addr": "0x1479c2ce4",
                "name": "loc_1479C2CE4"
              }
            ]
          },
          {
            "addr": "1479c2e94",
            "instruction": "mov rax, cs:qword_1539B58B8",
            "label": "loc_1479C2E94",
            "refs": [
              {
                "addr": "0x1539b58b8",
                "name": "qword_1539B58B8"
              }
            ]
          },
          {
            "addr": "1479c2e9b",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1479c2ea1",
            "instruction": "mov rax, qword ptr [rbp+170h+var_90]"
          },
          {
            "addr": "1479c2ea8",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "1479c2eab",
            "instruction": "jz loc_1479C29D5",
            "refs": [
              {
                "addr": "0x1479c29d5",
                "name": "loc_1479C29D5"
              }
            ]
          },
          {
            "addr": "1479c2eb1",
            "instruction": "jmp loc_1479C29E2",
            "refs": [
              {
                "addr": "0x1479c29e2",
                "name": "loc_1479C29E2"
              }
            ]
          },
          {
            "addr": "1479c2eb6",
            "instruction": "xor ecx, ecx",
            "label": "loc_1479C2EB6"
          },
          {
            "addr": "1479c2eb8",
            "instruction": "mov rdx, cs:qword_153959358",
            "label": "loc_1479C2EB8",
            "refs": [
              {
                "addr": "0x153959358",
                "name": "qword_153959358"
              }
            ]
          },
          {
            "addr": "1479c2ebf",
            "instruction": "mov [rbp+170h+SRWLock], rdi"
          },
          {
            "addr": "1479c2ec6",
            "instruction": "mov byte ptr [rbp+170h+SRWLock+8], 1"
          },
          {
            "addr": "1479c2ecd",
            "instruction": "mov qword ptr [rbp+170h+var_60], rax"
          },
          {
            "addr": "1479c2ed4",
            "instruction": "mov qword ptr [rbp+170h+var_60+8], rcx"
          },
          {
            "addr": "1479c2edb",
            "instruction": "mov [rbp+170h+var_50], rdx"
          },
          {
            "addr": "1479c2ee2",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c2ee5",
            "instruction": "movaps [rbp+170h+var_E0], xmm0"
          },
          {
            "addr": "1479c2eec",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c2eef",
            "instruction": "jz loc_1479C23FE",
            "refs": [
              {
                "addr": "0x1479c23fe",
                "name": "loc_1479C23FE"
              }
            ]
          },
          {
            "addr": "1479c2ef5",
            "instruction": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "1479c2ef9",
            "instruction": "mov rdi, qword ptr [rbp+170h+var_60+8]"
          },
          {
            "addr": "1479c2f00",
            "instruction": "movaps [rbp+170h+var_E0], xmm0"
          },
          {
            "addr": "1479c2f07",
            "instruction": "mov [rbp+170h+var_D0], 0"
          },
          {
            "addr": "1479c2f12",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2f15",
            "instruction": "jz loc_1479C2413",
            "refs": [
              {
                "addr": "0x1479c2413",
                "name": "loc_1479C2413"
              }
            ]
          },
          {
            "addr": "1479c2f1b",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c2f1f",
            "instruction": "jnz loc_1479C2413",
            "refs": [
              {
                "addr": "0x1479c2413",
                "name": "loc_1479C2413"
              }
            ]
          },
          {
            "addr": "1479c2f25",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2f28",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c2f2b",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2f2e",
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
            "addr": "1479c2f34",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c2f38",
            "instruction": "jnz loc_1479C2413",
            "refs": [
              {
                "addr": "0x1479c2413",
                "name": "loc_1479C2413"
              }
            ]
          },
          {
            "addr": "1479c2f3e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c2f41",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2f45",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c2f48",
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
            "addr": "1479c2f4e",
            "instruction": "jmp loc_1479C2413",
            "refs": [
              {
                "addr": "0x1479c2413",
                "name": "loc_1479C2413"
              }
            ]
          },
          {
            "addr": "1479c2f53",
            "instruction": "xor edi, edi",
            "label": "loc_1479C2F53"
          },
          {
            "addr": "1479c2f55",
            "instruction": "mov rcx, [rax+8]",
            "label": "loc_1479C2F55"
          },
          {
            "addr": "1479c2f59",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c2f5c",
            "instruction": "cmovz rax, rcx"
          },
          {
            "addr": "1479c2f60",
            "instruction": "mov [rbp+170h+SRWLock], rcx"
          },
          {
            "addr": "1479c2f67",
            "instruction": "mov [rbp+170h+SRWLock+8], rdi"
          },
          {
            "addr": "1479c2f6e",
            "instruction": "mov qword ptr [rbp+170h+var_60], rax"
          },
          {
            "addr": "1479c2f75",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c2f7b",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "1479c2f7e",
            "instruction": "jz loc_1479C3164",
            "refs": [
              {
                "addr": "0x1479c3164",
                "name": "loc_1479C3164"
              }
            ]
          },
          {
            "addr": "1479c2f84",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1479c2f8b",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c2f8e",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c2f92",
            "instruction": "mov edx, 60h ; '`'",
            "label": "loc_1479C2F92"
          },
          {
            "addr": "1479c2f97",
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
            "addr": "1479c2f9d",
            "instruction": "nop"
          },
          {
            "addr": "1479c2f9e",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "1479c2fa1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c2fa4",
            "instruction": "jz loc_1479C323E",
            "refs": [
              {
                "addr": "0x1479c323e",
                "name": "loc_1479C323E"
              }
            ]
          },
          {
            "addr": "1479c2faa",
            "instruction": "mov rax, [rsi+178h]",
            "label": "loc_1479C2FAA"
          },
          {
            "addr": "1479c2fb1",
            "instruction": "mov qword ptr [rsi+178h], 0"
          },
          {
            "addr": "1479c2fbc",
            "instruction": "mov qword ptr [rbp+170h+var_90], rax"
          },
          {
            "addr": "1479c2fc3",
            "instruction": "lea rdx, [rbp+170h+var_90]",
            "label": "loc_1479C2FC3"
          },
          {
            "addr": "1479c2fca",
            "instruction": "lea r8, [rbp+170h+SRWLock]"
          },
          {
            "addr": "1479c2fd1",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "1479c2fd4",
            "instruction": "mov [rbp+170h+var_40], r14"
          },
          {
            "addr": "1479c2fdb",
            "instruction": "call sub_145C83470",
            "refs": [
              {
                "addr": "0x145c83470",
                "name": "sub_145C83470"
              }
            ]
          },
          {
            "addr": "1479c2fe0",
            "instruction": "nop"
          },
          {
            "addr": "1479c2fe1",
            "instruction": "mov rax, [rbp+170h+var_40]",
            "label": "loc_1479C2FE1"
          },
          {
            "addr": "1479c2fe8",
            "instruction": "mov [rbx], rax"
          },
          {
            "addr": "1479c2feb",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c2fee",
            "instruction": "movaps xmmword ptr [rbp+170h+SRWLock], xmm0"
          },
          {
            "addr": "1479c2ff5",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c2ff8",
            "instruction": "jz loc_1479C2985",
            "refs": [
              {
                "addr": "0x1479c2985",
                "name": "loc_1479C2985"
              }
            ]
          },
          {
            "addr": "1479c2ffe",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c3002",
            "instruction": "jnz short loc_1479C3029",
            "refs": [
              {
                "addr": "0x1479c3029",
                "name": "loc_1479C3029"
              }
            ]
          },
          {
            "addr": "1479c3004",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c3007",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c300a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c300d",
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
            "addr": "1479c3013",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c3017",
            "instruction": "jnz short loc_1479C3029",
            "refs": [
              {
                "addr": "0x1479c3029",
                "name": "loc_1479C3029"
              }
            ]
          },
          {
            "addr": "1479c3019",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c301c",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c3020",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c3023",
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
            "addr": "1479c3029",
            "instruction": "mov rdi, [rbp+170h+SRWLock+8]",
            "label": "loc_1479C3029"
          },
          {
            "addr": "1479c3030",
            "instruction": "mov qword ptr [rbp+170h+var_60], 0"
          },
          {
            "addr": "1479c303b",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "1479c303e",
            "instruction": "jz loc_1479C2985",
            "refs": [
              {
                "addr": "0x1479c2985",
                "name": "loc_1479C2985"
              }
            ]
          },
          {
            "addr": "1479c3044",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "1479c3048",
            "instruction": "jnz loc_1479C2985",
            "refs": [
              {
                "addr": "0x1479c2985",
                "name": "loc_1479C2985"
              }
            ]
          },
          {
            "addr": "1479c304e",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c3051",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c3054",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c3057",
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
            "addr": "1479c305d",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "1479c3061",
            "instruction": "jnz loc_1479C2985",
            "refs": [
              {
                "addr": "0x1479c2985",
                "name": "loc_1479C2985"
              }
            ]
          },
          {
            "addr": "1479c3067",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "1479c306a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c306e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "1479c3071",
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
            "addr": "1479c3077",
            "instruction": "jmp loc_1479C2985",
            "refs": [
              {
                "addr": "0x1479c2985",
                "name": "loc_1479C2985"
              }
            ]
          },
          {
            "addr": "1479c307c",
            "instruction": "xor esi, esi",
            "label": "loc_1479C307C"
          },
          {
            "addr": "1479c307e",
            "instruction": "mov rcx, cs:qword_1539592B8",
            "label": "loc_1479C307E",
            "refs": [
              {
                "addr": "0x1539592b8",
                "name": "qword_1539592B8"
              }
            ]
          },
          {
            "addr": "1479c3085",
            "instruction": "mov [rbp+170h+SRWLock], rdi"
          },
          {
            "addr": "1479c308c",
            "instruction": "mov byte ptr [rbp+170h+SRWLock+8], 1"
          },
          {
            "addr": "1479c3093",
            "instruction": "mov qword ptr [rbp+170h+var_60], rax"
          },
          {
            "addr": "1479c309a",
            "instruction": "mov qword ptr [rbp+170h+var_60+8], rsi"
          },
          {
            "addr": "1479c30a1",
            "instruction": "mov [rbp+170h+var_50], rcx"
          },
          {
            "addr": "1479c30a8",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1479c30ab",
            "instruction": "jz short loc_1479C30D0",
            "refs": [
              {
                "addr": "0x1479c30d0",
                "name": "loc_1479C30D0"
              }
            ]
          },
          {
            "addr": "1479c30ad",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "1479c30b0",
            "instruction": "jnz short loc_1479C30D0",
            "refs": [
              {
                "addr": "0x1479c30d0",
                "name": "loc_1479C30D0"
              }
            ]
          },
          {
            "addr": "1479c30b2",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c30b5",
            "instruction": "mov rax, [rax+0D0h]"
          },
          {
            "addr": "1479c30bc",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1479C30BC",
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
            "addr": "1479c30c2",
            "instruction": "nop"
          },
          {
            "addr": "1479c30c3",
            "instruction": "mov rbx, [rbp+170h+var_48]",
            "label": "loc_1479C30C3"
          },
          {
            "addr": "1479c30ca",
            "instruction": "mov [rbx+0F0h], al"
          },
          {
            "addr": "1479c30d0",
            "instruction": "lea rax, [rbp+170h+var_60]",
            "label": "loc_1479C30D0"
          },
          {
            "addr": "1479c30d7",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1479c30da",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "1479c30dd",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "1479c30e0",
            "instruction": "jz loc_1479C2E45",
            "refs": [
              {
                "addr": "0x1479c2e45",
                "name": "loc_1479C2E45"
              }
            ]
          },
          {
            "addr": "1479c30e6",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "1479c30ea",
            "instruction": "jnz short loc_1479C3111",
            "refs": [
              {
                "addr": "0x1479c3111",
                "name": "loc_1479C3111"
              }
            ]
          },
          {
            "addr": "1479c30ec",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1479c30ef",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c30f2",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1479c30f5",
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
            "addr": "1479c30fb",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "1479c30ff",
            "instruction": "jnz short loc_1479C3111",
            "refs": [
              {
                "addr": "0x1479c3111",
                "name": "loc_1479C3111"
              }
            ]
          },
          {
            "addr": "1479c3101",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1479c3104",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c3108",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1479c310b",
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
            "addr": "1479c3111",
            "instruction": "mov rsi, qword ptr [rbp+170h+var_60+8]",
            "label": "loc_1479C3111"
          },
          {
            "addr": "1479c3118",
            "instruction": "mov [rbp+170h+var_50], 0"
          },
          {
            "addr": "1479c3123",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "1479c3126",
            "instruction": "jz loc_1479C2E45",
            "refs": [
              {
                "addr": "0x1479c2e45",
                "name": "loc_1479C2E45"
              }
            ]
          },
          {
            "addr": "1479c312c",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "1479c3130",
            "instruction": "jnz loc_1479C2E45",
            "refs": [
              {
                "addr": "0x1479c2e45",
                "name": "loc_1479C2E45"
              }
            ]
          },
          {
            "addr": "1479c3136",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1479c3139",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c313c",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1479c313f",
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
            "addr": "1479c3145",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "1479c3149",
            "instruction": "jnz loc_1479C2E45",
            "refs": [
              {
                "addr": "0x1479c2e45",
                "name": "loc_1479C2E45"
              }
            ]
          },
          {
            "addr": "1479c314f",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "1479c3152",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c3156",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1479c3159",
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
            "addr": "1479c315f",
            "instruction": "jmp loc_1479C2E45",
            "refs": [
              {
                "addr": "0x1479c2e45",
                "name": "loc_1479C2E45"
              }
            ]
          },
          {
            "addr": "1479c3164",
            "instruction": "call sub_1408ADBD0",
            "label": "loc_1479C3164",
            "refs": [
              {
                "addr": "0x1408adbd0",
                "name": "sub_1408ADBD0"
              }
            ]
          },
          {
            "addr": "1479c3169",
            "instruction": "mov ecx, 18h",
            "label": "loc_1479C3169"
          },
          {
            "addr": "1479c316e",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "1479c3171",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c3176",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "1479c3179",
            "instruction": "jmp loc_1479C1B49",
            "refs": [
              {
                "addr": "0x1479c1b49",
                "name": "loc_1479C1B49"
              }
            ]
          },
          {
            "addr": "1479c317e",
            "instruction": "mov ecx, 278h",
            "label": "loc_1479C317E"
          },
          {
            "addr": "1479c3183",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c3188",
            "instruction": "nop"
          },
          {
            "addr": "1479c3189",
            "instruction": "jmp loc_1479C1BCF",
            "refs": [
              {
                "addr": "0x1479c1bcf",
                "name": "loc_1479C1BCF"
              }
            ]
          },
          {
            "addr": "1479c318e",
            "instruction": "mov ecx, 278h",
            "label": "loc_1479C318E"
          },
          {
            "addr": "1479c3193",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c3198",
            "instruction": "nop"
          },
          {
            "addr": "1479c3199",
            "instruction": "jmp loc_1479C1C46",
            "refs": [
              {
                "addr": "0x1479c1c46",
                "name": "loc_1479C1C46"
              }
            ]
          },
          {
            "addr": "1479c319e",
            "instruction": "mov ecx, 18h",
            "label": "loc_1479C319E"
          },
          {
            "addr": "1479c31a3",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c31a8",
            "instruction": "nop"
          },
          {
            "addr": "1479c31a9",
            "instruction": "jmp loc_1479C1DAB",
            "refs": [
              {
                "addr": "0x1479c1dab",
                "name": "loc_1479C1DAB"
              }
            ]
          },
          {
            "addr": "1479c31ae",
            "instruction": "mov ecx, 28h ; '('",
            "label": "loc_1479C31AE"
          },
          {
            "addr": "1479c31b3",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c31b8",
            "instruction": "nop"
          },
          {
            "addr": "1479c31b9",
            "instruction": "jmp loc_1479C1E25",
            "refs": [
              {
                "addr": "0x1479c1e25",
                "name": "loc_1479C1E25"
              }
            ]
          },
          {
            "addr": "1479c31be",
            "instruction": "mov ecx, 80h",
            "label": "loc_1479C31BE"
          },
          {
            "addr": "1479c31c3",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c31c8",
            "instruction": "nop"
          },
          {
            "addr": "1479c31c9",
            "instruction": "jmp loc_1479C1EB1",
            "refs": [
              {
                "addr": "0x1479c1eb1",
                "name": "loc_1479C1EB1"
              }
            ]
          },
          {
            "addr": "1479c31ce",
            "instruction": "mov ecx, 110h",
            "label": "loc_1479C31CE"
          },
          {
            "addr": "1479c31d3",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c31d8",
            "instruction": "nop"
          },
          {
            "addr": "1479c31d9",
            "instruction": "jmp loc_1479C1F97",
            "refs": [
              {
                "addr": "0x1479c1f97",
                "name": "loc_1479C1F97"
              }
            ]
          },
          {
            "addr": "1479c31de",
            "instruction": "mov ecx, 80h",
            "label": "loc_1479C31DE"
          },
          {
            "addr": "1479c31e3",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c31e8",
            "instruction": "nop"
          },
          {
            "addr": "1479c31e9",
            "instruction": "jmp loc_1479C2023",
            "refs": [
              {
                "addr": "0x1479c2023",
                "name": "loc_1479C2023"
              }
            ]
          },
          {
            "addr": "1479c31ee",
            "instruction": "mov ecx, 28h ; '('",
            "label": "loc_1479C31EE"
          },
          {
            "addr": "1479c31f3",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c31f8",
            "instruction": "nop"
          },
          {
            "addr": "1479c31f9",
            "instruction": "jmp loc_1479C25D6",
            "refs": [
              {
                "addr": "0x1479c25d6",
                "name": "loc_1479C25D6"
              }
            ]
          },
          {
            "addr": "1479c31fe",
            "instruction": "mov ecx, 50h ; 'P'",
            "label": "loc_1479C31FE"
          },
          {
            "addr": "1479c3203",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c3208",
            "instruction": "nop"
          },
          {
            "addr": "1479c3209",
            "instruction": "jmp loc_1479C2A73",
            "refs": [
              {
                "addr": "0x1479c2a73",
                "name": "loc_1479C2A73"
              }
            ]
          },
          {
            "addr": "1479c320e",
            "instruction": "mov ecx, 150h",
            "label": "loc_1479C320E"
          },
          {
            "addr": "1479c3213",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c3218",
            "instruction": "nop"
          },
          {
            "addr": "1479c3219",
            "instruction": "jmp loc_1479C2D11",
            "refs": [
              {
                "addr": "0x1479c2d11",
                "name": "loc_1479C2D11"
              }
            ]
          },
          {
            "addr": "1479c321e",
            "instruction": "mov ecx, 20h ; ' '",
            "label": "loc_1479C321E"
          },
          {
            "addr": "1479c3223",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c3228",
            "instruction": "nop"
          },
          {
            "addr": "1479c3229",
            "instruction": "jmp loc_1479C2D4F",
            "refs": [
              {
                "addr": "0x1479c2d4f",
                "name": "loc_1479C2D4F"
              }
            ]
          },
          {
            "addr": "1479c322e",
            "instruction": "mov ecx, 70h ; 'p'",
            "label": "loc_1479C322E"
          },
          {
            "addr": "1479c3233",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c3238",
            "instruction": "nop"
          },
          {
            "addr": "1479c3239",
            "instruction": "jmp loc_1479C2C5B",
            "refs": [
              {
                "addr": "0x1479c2c5b",
                "name": "loc_1479C2C5B"
              }
            ]
          },
          {
            "addr": "1479c323e",
            "instruction": "mov ecx, 60h ; '`'",
            "label": "loc_1479C323E"
          },
          {
            "addr": "1479c3243",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "1479c3248",
            "instruction": "nop"
          },
          {
            "addr": "1479c3249",
            "instruction": "jmp loc_1479C2FAA",
            "refs": [
              {
                "addr": "0x1479c2faa",
                "name": "loc_1479C2FAA"
              }
            ]
          },
          {
            "addr": "1479c324e",
            "instruction": "lea rcx, dword_1539A81C0",
            "label": "loc_1479C324E",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c3255",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "1479c325a",
            "instruction": "cmp cs:dword_1539A81C0, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c3261",
            "instruction": "jnz loc_1479C235B",
            "refs": [
              {
                "addr": "0x1479c235b",
                "name": "loc_1479C235B"
              }
            ]
          },
          {
            "addr": "1479c3267",
            "instruction": "lea rcx, qword_1539A8038",
            "label": "loc_1479C3267",
            "refs": [
              {
                "addr": "0x1539a8038",
                "name": "qword_1539A8038"
              }
            ]
          },
          {
            "addr": "1479c326e",
            "instruction": "call sub_140DEC650",
            "refs": [
              {
                "addr": "0x140dec650",
                "name": "sub_140DEC650"
              }
            ]
          },
          {
            "addr": "1479c3273",
            "instruction": "nop"
          },
          {
            "addr": "1479c3274",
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
            "addr": "1479c327b",
            "instruction": "call atexit",
            "refs": [
              {
                "addr": "0x1500bae50",
                "name": "atexit"
              }
            ]
          },
          {
            "addr": "1479c3280",
            "instruction": "lea rcx, dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c3287",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "1479c328c",
            "instruction": "jmp loc_1479C235B",
            "refs": [
              {
                "addr": "0x1479c235b",
                "name": "loc_1479C235B"
              }
            ]
          },
          {
            "addr": "1479c3291",
            "instruction": "lea rcx, dword_1539A81C0",
            "label": "loc_1479C3291",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c3298",
            "instruction": "call sub_1500BE3C0",
            "refs": [
              {
                "addr": "0x1500be3c0",
                "name": "sub_1500BE3C0"
              }
            ]
          },
          {
            "addr": "1479c329d",
            "instruction": "cmp cs:dword_1539A81C0, 0FFFFFFFFh",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c32a4",
            "instruction": "jnz loc_1479C2A31",
            "refs": [
              {
                "addr": "0x1479c2a31",
                "name": "loc_1479C2A31"
              }
            ]
          },
          {
            "addr": "1479c32aa",
            "instruction": "lea rcx, qword_1539A8038",
            "label": "loc_1479C32AA",
            "refs": [
              {
                "addr": "0x1539a8038",
                "name": "qword_1539A8038"
              }
            ]
          },
          {
            "addr": "1479c32b1",
            "instruction": "call sub_140DEC650",
            "refs": [
              {
                "addr": "0x140dec650",
                "name": "sub_140DEC650"
              }
            ]
          },
          {
            "addr": "1479c32b6",
            "instruction": "nop"
          },
          {
            "addr": "1479c32b7",
            "instruction": "lea rcx, sub_140DED0E0; void (__cdecl *)()",
            "label": "loc_1479C32B7",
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
            "addr": "1479c32be",
            "instruction": "call atexit",
            "refs": [
              {
                "addr": "0x1500bae50",
                "name": "atexit"
              }
            ]
          },
          {
            "addr": "1479c32c3",
            "instruction": "lea rcx, dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c32ca",
            "instruction": "call _Init_thread_footer",
            "refs": [
              {
                "addr": "0x1500be480",
                "name": "_Init_thread_footer"
              }
            ]
          },
          {
            "addr": "1479c32cf",
            "instruction": "jmp loc_1479C2A31",
            "refs": [
              {
                "addr": "0x1479c2a31",
                "name": "loc_1479C2A31"
              }
            ]
          },
          {
            "addr": "1479c32d4",
            "instruction": "mov [rsp+1F0h+Reserved], 0; Reserved",
            "label": "loc_1479C32D4",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "1479c32dd",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "1479c32df",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "1479c32e1",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "1479c32e4",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "1479c32e7",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "1479c32f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C32F0"
          },
          {
            "addr": "1479c32f5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c32f6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c32f8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c32f9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c32fa",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c32fb",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c32ff",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3306",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c330b",
            "instruction": "mov edx, 60h ; '`'"
          },
          {
            "addr": "1479c3310",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c3317",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c331c",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3321",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3325",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3326",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3327",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3328",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c332a",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c332b",
            "instruction": "retn"
          },
          {
            "addr": "1479c3330",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3330"
          },
          {
            "addr": "1479c3335",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3336",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3338",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3339",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c333a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c333b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c333f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3346",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c334b",
            "instruction": "mov rcx, [rbp+170h+var_A0]"
          },
          {
            "addr": "1479c3352",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c3355",
            "instruction": "jz short loc_1479C3368",
            "refs": [
              {
                "addr": "0x1479c3368",
                "name": "loc_1479C3368"
              }
            ]
          },
          {
            "addr": "1479c3357",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c335a",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c335d",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479c3362",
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
            "addr": "1479c3368",
            "instruction": "movaps xmm6, [rsp+60h+var_30]",
            "label": "loc_1479C3368"
          },
          {
            "addr": "1479c336d",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3371",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3372",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3373",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3374",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3376",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3377",
            "instruction": "retn"
          },
          {
            "addr": "1479c3380",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3380"
          },
          {
            "addr": "1479c3385",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3386",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3388",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3389",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c338a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c338b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c338f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3396",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c339b",
            "instruction": "lea rcx, [rbp+170h+var_F8]"
          },
          {
            "addr": "1479c339f",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c33a4",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c33a9",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c33ad",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c33ae",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c33af",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c33b0",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c33b2",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c33b3",
            "instruction": "retn"
          },
          {
            "addr": "1479c33c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C33C0"
          },
          {
            "addr": "1479c33c5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c33c6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c33c8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c33c9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c33ca",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c33cb",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c33cf",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c33d6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c33db",
            "instruction": "lea rcx, [rbp+170h+var_128]"
          },
          {
            "addr": "1479c33df",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c33e4",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c33e9",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c33ed",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c33ee",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c33ef",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c33f0",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c33f2",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c33f3",
            "instruction": "retn"
          },
          {
            "addr": "1479c3400",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3400"
          },
          {
            "addr": "1479c3405",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3406",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3408",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3409",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c340a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c340b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c340f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3416",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c341b",
            "instruction": "lea rcx, [rbp+170h+var_E0]"
          },
          {
            "addr": "1479c3422",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c3427",
            "instruction": "lea rcx, [rbp+170h+SRWLock]"
          },
          {
            "addr": "1479c342e",
            "instruction": "call sub_1408ADF50",
            "refs": [
              {
                "addr": "0x1408adf50",
                "name": "sub_1408ADF50"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x58",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_1C8",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0x100",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x130",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x1b8",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_60",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0x1f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x230",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "unsigned __int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "unsigned __int64"
          },
          {
            "name": "arg1",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 1400
      }
    },
    {
      "addr": "0x1479C1AF0",
      "asm": {
        "name": "sub_1479C1AF0",
        "start_ea": "0x1479c1af0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479c3433",
            "instruction": "lea rcx, [rbp+170h+var_110]"
          },
          {
            "addr": "1479c3437",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c343c",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3441",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3445",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3446",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3447",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3448",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c344a",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c344b",
            "instruction": "retn"
          },
          {
            "addr": "1479c3450",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3450"
          },
          {
            "addr": "1479c3455",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3456",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3458",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3459",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c345a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c345b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c345f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3466",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c346b",
            "instruction": "lea rcx, [rbp+170h+SRWLock]"
          },
          {
            "addr": "1479c3472",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c3477",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c347c",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3480",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3481",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3482",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3483",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3485",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3486",
            "instruction": "retn"
          },
          {
            "addr": "1479c3490",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3490"
          },
          {
            "addr": "1479c3495",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3496",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3498",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3499",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c349a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c349b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c349f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c34a6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c34ab",
            "instruction": "lea rcx, [rbp+170h+SRWLock]"
          },
          {
            "addr": "1479c34b2",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c34b7",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c34bc",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c34c0",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c34c1",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c34c2",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c34c3",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c34c5",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c34c6",
            "instruction": "retn"
          },
          {
            "addr": "1479c34d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C34D0"
          },
          {
            "addr": "1479c34d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c34d6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c34d8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c34d9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c34da",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c34db",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c34df",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c34e6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c34eb",
            "instruction": "cmp byte ptr [rbp+170h+var_40], 0"
          },
          {
            "addr": "1479c34f2",
            "instruction": "jz short loc_1479C3500",
            "refs": [
              {
                "addr": "0x1479c3500",
                "name": "loc_1479C3500"
              }
            ]
          },
          {
            "addr": "1479c34f4",
            "instruction": "lea rcx, [rbp+170h+var_90]"
          },
          {
            "addr": "1479c34fb",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c3500",
            "instruction": "movaps xmm6, [rsp+60h+var_30]",
            "label": "loc_1479C3500"
          },
          {
            "addr": "1479c3505",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3509",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c350a",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c350b",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c350c",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c350e",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c350f",
            "instruction": "retn"
          },
          {
            "addr": "1479c3510",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3510"
          },
          {
            "addr": "1479c3515",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3516",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3518",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3519",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c351a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c351b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c351f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3526",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c352b",
            "instruction": "cmp byte ptr [rbp+170h+var_40], 0"
          },
          {
            "addr": "1479c3532",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3537",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c353b",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c353c",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c353d",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c353e",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3540",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3541",
            "instruction": "retn"
          },
          {
            "addr": "1479c3550",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3550"
          },
          {
            "addr": "1479c3555",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3556",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3558",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3559",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c355a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c355b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c355f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3566",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c356b",
            "instruction": "lea rcx, [rbp+170h+SRWLock]"
          },
          {
            "addr": "1479c3572",
            "instruction": "call sub_1408ADF50",
            "refs": [
              {
                "addr": "0x1408adf50",
                "name": "sub_1408ADF50"
              }
            ]
          },
          {
            "addr": "1479c3577",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c357c",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3580",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3581",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3582",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3583",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3585",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3586",
            "instruction": "retn"
          },
          {
            "addr": "1479c3590",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3590"
          },
          {
            "addr": "1479c3595",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3596",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3598",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3599",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c359a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c359b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c359f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c35a6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c35ab",
            "instruction": "mov rcx, [rbp+170h+var_98]"
          },
          {
            "addr": "1479c35b2",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c35b7",
            "instruction": "mov rcx, [rbp+170h+var_130]"
          },
          {
            "addr": "1479c35bb",
            "instruction": "call sub_1479C3B00",
            "refs": [
              {
                "addr": "0x1479c3b00",
                "name": "sub_1479C3B00"
              }
            ]
          },
          {
            "addr": "1479c35c0",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c35c5",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c35c9",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c35ca",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c35cb",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c35cc",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c35ce",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c35cf",
            "instruction": "retn"
          },
          {
            "addr": "1479c35d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C35D0"
          },
          {
            "addr": "1479c35d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c35d6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c35d8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c35d9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c35da",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c35db",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c35df",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c35e6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c35eb",
            "instruction": "mov rcx, [rbp+170h+var_138]"
          },
          {
            "addr": "1479c35ef",
            "instruction": "call sub_1479C3B30",
            "refs": [
              {
                "addr": "0x1479c3b30",
                "name": "sub_1479C3B30"
              }
            ]
          },
          {
            "addr": "1479c35f4",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c35f9",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c35fd",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c35fe",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c35ff",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3600",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3602",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3603",
            "instruction": "retn"
          },
          {
            "addr": "1479c3610",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3610"
          },
          {
            "addr": "1479c3615",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3616",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3618",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3619",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c361a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c361b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c361f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3626",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c362b",
            "instruction": "mov rcx, [rbp+170h+var_140]"
          },
          {
            "addr": "1479c362f",
            "instruction": "call sub_1479C3B60",
            "refs": [
              {
                "addr": "0x1479c3b60",
                "name": "sub_1479C3B60"
              }
            ]
          },
          {
            "addr": "1479c3634",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3639",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c363d",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c363e",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c363f",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3640",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3642",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3643",
            "instruction": "retn"
          },
          {
            "addr": "1479c3650",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3650"
          },
          {
            "addr": "1479c3655",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3656",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3658",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3659",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c365a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c365b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c365f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3666",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c366b",
            "instruction": "mov rcx, [rbp+170h+var_148]"
          },
          {
            "addr": "1479c366f",
            "instruction": "call sub_140960960",
            "refs": [
              {
                "addr": "0x140960960",
                "name": "sub_140960960"
              }
            ]
          },
          {
            "addr": "1479c3674",
            "instruction": "mov rcx, [rbp+170h+var_150]"
          },
          {
            "addr": "1479c3678",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1479c367d",
            "instruction": "mov rcx, [rbp+170h+var_158]"
          },
          {
            "addr": "1479c3681",
            "instruction": "call sub_141289D70",
            "refs": [
              {
                "addr": "0x141289d70",
                "name": "sub_141289D70"
              }
            ]
          },
          {
            "addr": "1479c3686",
            "instruction": "mov rcx, [rbp+170h+var_160]"
          },
          {
            "addr": "1479c368a",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c368f",
            "instruction": "mov rcx, [rbp+170h+var_168]"
          },
          {
            "addr": "1479c3693",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c3698",
            "instruction": "mov rax, [rbp+170h+var_78]"
          },
          {
            "addr": "1479c369f",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "1479c36a2",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c36a5",
            "instruction": "jz short loc_1479C36B8",
            "refs": [
              {
                "addr": "0x1479c36b8",
                "name": "loc_1479C36B8"
              }
            ]
          },
          {
            "addr": "1479c36a7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c36aa",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1479c36ad",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "1479c36b2",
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
            "addr": "1479c36b8",
            "instruction": "mov rcx, [rbp+170h+var_170]",
            "label": "loc_1479C36B8"
          },
          {
            "addr": "1479c36bc",
            "instruction": "call sub_1479C3B90",
            "refs": [
              {
                "addr": "0x1479c3b90",
                "name": "sub_1479C3B90"
              }
            ]
          },
          {
            "addr": "1479c36c1",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c36c6",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c36ca",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c36cb",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c36cc",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c36cd",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c36cf",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c36d0",
            "instruction": "retn"
          },
          {
            "addr": "1479c36e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C36E0"
          },
          {
            "addr": "1479c36e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c36e6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c36e8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c36e9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c36ea",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c36eb",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c36ef",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c36f6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c36fb",
            "instruction": "mov rcx, [rbp+170h+var_178]"
          },
          {
            "addr": "1479c36ff",
            "instruction": "call sub_140C35930",
            "refs": [
              {
                "addr": "0x140c35930",
                "name": "sub_140C35930"
              }
            ]
          },
          {
            "addr": "1479c3704",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3709",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c370d",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c370e",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c370f",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3710",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3712",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3713",
            "instruction": "retn"
          },
          {
            "addr": "1479c3720",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3720"
          },
          {
            "addr": "1479c3725",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3726",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3728",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3729",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c372a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c372b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c372f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3736",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c373b",
            "instruction": "mov rcx, [rbp+170h+var_180]"
          },
          {
            "addr": "1479c373f",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1479c3744",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3749",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c374d",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c374e",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c374f",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3750",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3752",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3753",
            "instruction": "retn"
          },
          {
            "addr": "1479c3760",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3760"
          },
          {
            "addr": "1479c3765",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3766",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3768",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3769",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c376a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c376b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c376f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3776",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c377b",
            "instruction": "mov rcx, [rbp+170h+var_188]"
          },
          {
            "addr": "1479c377f",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c3784",
            "instruction": "mov rax, [rbp+170h+var_48]"
          },
          {
            "addr": "1479c378b",
            "instruction": "mov rcx, [rax+90h]"
          },
          {
            "addr": "1479c3792",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "1479c3795",
            "instruction": "jz short loc_1479C37AA",
            "refs": [
              {
                "addr": "0x1479c37aa",
                "name": "loc_1479C37AA"
              }
            ]
          },
          {
            "addr": "1479c3797",
            "instruction": "lock dec dword ptr [rcx+0Ch]"
          },
          {
            "addr": "1479c379b",
            "instruction": "jnz short loc_1479C37AA",
            "refs": [
              {
                "addr": "0x1479c37aa",
                "name": "loc_1479C37AA"
              }
            ]
          },
          {
            "addr": "1479c379d",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1479c37a0",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1479c37a4",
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
            "addr": "1479c37aa",
            "instruction": "mov rcx, [rbp+170h+var_190]",
            "label": "loc_1479C37AA"
          },
          {
            "addr": "1479c37ae",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "1479c37b3",
            "instruction": "mov rcx, [rbp+170h+var_198]"
          },
          {
            "addr": "1479c37b7",
            "instruction": "call sub_14128CCA0",
            "refs": [
              {
                "addr": "0x14128cca0",
                "name": "sub_14128CCA0"
              }
            ]
          },
          {
            "addr": "1479c37bc",
            "instruction": "mov rcx, [rbp+170h+var_1A0]"
          },
          {
            "addr": "1479c37c0",
            "instruction": "call sub_141332EA0",
            "refs": [
              {
                "addr": "0x141332ea0",
                "name": "sub_141332EA0"
              }
            ]
          },
          {
            "addr": "1479c37c5",
            "instruction": "mov rcx, [rbp+170h+var_1A8]"
          },
          {
            "addr": "1479c37c9",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1479c37ce",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c37d3",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c37d7",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c37d8",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c37d9",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c37da",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c37dc",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c37dd",
            "instruction": "retn"
          },
          {
            "addr": "1479c37e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C37E0"
          },
          {
            "addr": "1479c37e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c37e6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c37e8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c37e9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c37ea",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c37eb",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c37ef",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c37f6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c37fb",
            "instruction": "mov rcx, [rbp+170h+var_1B0]"
          },
          {
            "addr": "1479c37ff",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1479c3804",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3809",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c380d",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c380e",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c380f",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3810",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3812",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3813",
            "instruction": "retn"
          },
          {
            "addr": "1479c3820",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3820"
          },
          {
            "addr": "1479c3825",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3826",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3828",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3829",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c382a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c382b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c382f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3836",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c383b",
            "instruction": "mov rcx, [rbp+170h+var_1B8]"
          },
          {
            "addr": "1479c383f",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "1479c3844",
            "instruction": "mov rcx, [rbp+170h+var_48]"
          },
          {
            "addr": "1479c384b",
            "instruction": "call sub_140D55880",
            "refs": [
              {
                "addr": "0x140d55880",
                "name": "sub_140D55880"
              }
            ]
          },
          {
            "addr": "1479c3850",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3855",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3859",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c385a",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c385b",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c385c",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c385e",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c385f",
            "instruction": "retn"
          },
          {
            "addr": "1479c3860",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3860"
          },
          {
            "addr": "1479c3865",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3866",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3868",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3869",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c386a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c386b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c386f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3876",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c387b",
            "instruction": "mov edx, 278h"
          },
          {
            "addr": "1479c3880",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c3887",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c388c",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3891",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3895",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3896",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3897",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3898",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c389a",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c389b",
            "instruction": "retn"
          },
          {
            "addr": "1479c38a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C38A0"
          },
          {
            "addr": "1479c38a5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c38a6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c38a8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c38a9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c38aa",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c38ab",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c38af",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c38b6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c38bb",
            "instruction": "mov edx, 278h"
          },
          {
            "addr": "1479c38c0",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c38c7",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c38cc",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c38d1",
            "instruction": "add rsp, 40h"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x58",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_1C8",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0x100",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x130",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x1b8",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_60",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0x1f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x230",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "unsigned __int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "unsigned __int64"
          },
          {
            "name": "arg1",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 1750
      }
    },
    {
      "addr": "0x1479C1AF0",
      "asm": {
        "name": "sub_1479C1AF0",
        "start_ea": "0x1479c1af0",
        "segment": ".text",
        "lines": [
          {
            "addr": "1479c38d5",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c38d6",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c38d7",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c38d8",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c38da",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c38db",
            "instruction": "retn"
          },
          {
            "addr": "1479c38e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C38E0"
          },
          {
            "addr": "1479c38e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c38e6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c38e8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c38e9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c38ea",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c38eb",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c38ef",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c38f6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c38fb",
            "instruction": "mov rcx, [rbp+170h+var_78]"
          },
          {
            "addr": "1479c3902",
            "instruction": "call sub_140079400",
            "refs": [
              {
                "addr": "0x140079400",
                "name": "sub_140079400"
              }
            ]
          },
          {
            "addr": "1479c3907",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c390e",
            "instruction": "call sub_140C3C720",
            "refs": [
              {
                "addr": "0x140c3c720",
                "name": "sub_140C3C720"
              }
            ]
          },
          {
            "addr": "1479c3913",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3918",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c391c",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c391d",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c391e",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c391f",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3921",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3922",
            "instruction": "retn"
          },
          {
            "addr": "1479c3930",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3930"
          },
          {
            "addr": "1479c3935",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3936",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3938",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3939",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c393a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c393b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c393f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3946",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c394b",
            "instruction": "mov rcx, [rbp+170h+var_78]"
          },
          {
            "addr": "1479c3952",
            "instruction": "call sub_140079400",
            "refs": [
              {
                "addr": "0x140079400",
                "name": "sub_140079400"
              }
            ]
          },
          {
            "addr": "1479c3957",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c395e",
            "instruction": "call sub_1479FAE70",
            "refs": [
              {
                "addr": "0x1479fae70",
                "name": "sub_1479FAE70"
              }
            ]
          },
          {
            "addr": "1479c3963",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3968",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c396c",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c396d",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c396e",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c396f",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3971",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3972",
            "instruction": "retn"
          },
          {
            "addr": "1479c3980",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3980"
          },
          {
            "addr": "1479c3985",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3986",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3988",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3989",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c398a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c398b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c398f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3996",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c399b",
            "instruction": "lea rcx, dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c39a2",
            "instruction": "call sub_1500BE440",
            "refs": [
              {
                "addr": "0x1500be440",
                "name": "sub_1500BE440"
              }
            ]
          },
          {
            "addr": "1479c39a7",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c39ac",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c39b0",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c39b1",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c39b2",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c39b3",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c39b5",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c39b6",
            "instruction": "retn"
          },
          {
            "addr": "1479c39c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C39C0"
          },
          {
            "addr": "1479c39c5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c39c6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c39c8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c39c9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c39ca",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c39cb",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c39cf",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c39d6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c39db",
            "instruction": "mov edx, 28h ; '('"
          },
          {
            "addr": "1479c39e0",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c39e7",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c39ec",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c39f1",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c39f5",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c39f6",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c39f7",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c39f8",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c39fa",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c39fb",
            "instruction": "retn"
          },
          {
            "addr": "1479c3a00",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3A00"
          },
          {
            "addr": "1479c3a05",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3a06",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3a08",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3a09",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c3a0a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c3a0b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c3a0f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3a16",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c3a1b",
            "instruction": "lea rcx, dword_1539A81C0",
            "refs": [
              {
                "addr": "0x1539a81c0",
                "name": "dword_1539A81C0"
              }
            ]
          },
          {
            "addr": "1479c3a22",
            "instruction": "call sub_1500BE440",
            "refs": [
              {
                "addr": "0x1500be440",
                "name": "sub_1500BE440"
              }
            ]
          },
          {
            "addr": "1479c3a27",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3a2c",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3a30",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3a31",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3a32",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3a33",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3a35",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3a36",
            "instruction": "retn"
          },
          {
            "addr": "1479c3a40",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3A40"
          },
          {
            "addr": "1479c3a45",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3a46",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3a48",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3a49",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c3a4a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c3a4b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c3a4f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3a56",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c3a5b",
            "instruction": "mov edx, 50h ; 'P'"
          },
          {
            "addr": "1479c3a60",
            "instruction": "mov rcx, [rbp+170h+var_98]"
          },
          {
            "addr": "1479c3a67",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c3a6c",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3a71",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3a75",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3a76",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3a77",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3a78",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3a7a",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3a7b",
            "instruction": "retn"
          },
          {
            "addr": "1479c3a80",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3A80"
          },
          {
            "addr": "1479c3a85",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3a86",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3a88",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3a89",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c3a8a",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c3a8b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c3a8f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3a96",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c3a9b",
            "instruction": "mov edx, 70h ; 'p'"
          },
          {
            "addr": "1479c3aa0",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c3aa7",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c3aac",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3ab1",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3ab5",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3ab6",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3ab7",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3ab8",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3aba",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3abb",
            "instruction": "retn"
          },
          {
            "addr": "1479c3ac0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1479C3AC0"
          },
          {
            "addr": "1479c3ac5",
            "instruction": "push rbp"
          },
          {
            "addr": "1479c3ac6",
            "instruction": "push r14"
          },
          {
            "addr": "1479c3ac8",
            "instruction": "push rsi"
          },
          {
            "addr": "1479c3ac9",
            "instruction": "push rdi"
          },
          {
            "addr": "1479c3aca",
            "instruction": "push rbx"
          },
          {
            "addr": "1479c3acb",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "1479c3acf",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1479c3ad6",
            "instruction": "movaps [rsp+60h+var_30], xmm6"
          },
          {
            "addr": "1479c3adb",
            "instruction": "mov edx, 150h"
          },
          {
            "addr": "1479c3ae0",
            "instruction": "mov rcx, [rbp+170h+var_40]"
          },
          {
            "addr": "1479c3ae7",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1479c3aec",
            "instruction": "movaps xmm6, [rsp+60h+var_30]"
          },
          {
            "addr": "1479c3af1",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "1479c3af5",
            "instruction": "pop rbx"
          },
          {
            "addr": "1479c3af6",
            "instruction": "pop rdi"
          },
          {
            "addr": "1479c3af7",
            "instruction": "pop rsi"
          },
          {
            "addr": "1479c3af8",
            "instruction": "pop r14"
          },
          {
            "addr": "1479c3afa",
            "instruction": "pop rbp"
          },
          {
            "addr": "1479c3afb",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x58",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_1C8",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A8",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_160",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_158",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_140",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_138",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0x100",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_118",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x130",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x140",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x148",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "SRWLock",
            "offset": "0x1b8",
            "size": "0x10",
            "type": "PSRWLOCK[2]"
          },
          {
            "name": "var_60",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0x1e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0x1e8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0x1f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0x1f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x228",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x230",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x240",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "unsigned __int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "unsigned __int64"
          },
          {
            "name": "arg1",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 166,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
