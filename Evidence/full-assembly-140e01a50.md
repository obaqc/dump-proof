# Full assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6. AMD64 instructions. Pages follow IDA cursor until done.

```json
{
  "addr": "0x140E01A50",
  "pages": [
    {
      "addr": "0x140E01A50",
      "asm": {
        "name": "sub_140E01A50",
        "start_ea": "0x140e01a50",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e01a50",
            "instruction": "push rbp",
            "label": "sub_140E01A50"
          },
          {
            "addr": "140e01a51",
            "instruction": "push r15"
          },
          {
            "addr": "140e01a53",
            "instruction": "push r14"
          },
          {
            "addr": "140e01a55",
            "instruction": "push rsi"
          },
          {
            "addr": "140e01a56",
            "instruction": "push rdi"
          },
          {
            "addr": "140e01a57",
            "instruction": "push rbx"
          },
          {
            "addr": "140e01a58",
            "instruction": "sub rsp, 0F8h"
          },
          {
            "addr": "140e01a5f",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "140e01a67",
            "instruction": "mov [rbp+0A0h+var_30], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "140e01a6f",
            "instruction": "mov rsi, rcx"
          },
          {
            "addr": "140e01a72",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "140e01a75",
            "instruction": "movups xmmword ptr [rdx], xmm0"
          },
          {
            "addr": "140e01a78",
            "instruction": "mov qword ptr [rdx+10h], 0"
          },
          {
            "addr": "140e01a80",
            "instruction": "mov qword ptr [rdx+18h], 0Fh"
          },
          {
            "addr": "140e01a88",
            "instruction": "lea rax, off_1503102E0",
            "refs": [
              {
                "addr": "0x1503102e0",
                "name": "off_1503102E0"
              }
            ]
          },
          {
            "addr": "140e01a8f",
            "instruction": "mov [rbp+0A0h+var_40], rax"
          },
          {
            "addr": "140e01a93",
            "instruction": "mov [rbp+0A0h+var_78], rdx"
          },
          {
            "addr": "140e01a97",
            "instruction": "mov [rbp+0A0h+var_38], rdx"
          },
          {
            "addr": "140e01a9b",
            "instruction": "lea rcx, [rbp+0A0h+var_88]",
            "label": "loc_140E01A9B"
          },
          {
            "addr": "140e01a9f",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e01aa1",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e01aa6",
            "instruction": "nop"
          },
          {
            "addr": "140e01aa7",
            "instruction": "lea rdx, [rsi+90h]"
          },
          {
            "addr": "140e01aae",
            "instruction": "lea rcx, [rbp+0A0h+var_70]",
            "label": "loc_140E01AAE"
          },
          {
            "addr": "140e01ab2",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e01ab7",
            "instruction": "nop"
          },
          {
            "addr": "140e01ab8",
            "instruction": "lea rdx, aToken; \"Token\"",
            "label": "loc_140E01AB8",
            "refs": [
              {
                "addr": "0x150881efd",
                "name": "aToken",
                "string": "Token"
              }
            ]
          },
          {
            "addr": "140e01abf",
            "instruction": "lea rcx, [rbp+0A0h+var_88]"
          },
          {
            "addr": "140e01ac3",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e01ac8",
            "instruction": "nop"
          },
          {
            "addr": "140e01ac9",
            "instruction": "lea rdi, [rbp+0A0h+var_70]"
          },
          {
            "addr": "140e01acd",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e01ad0",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e01ad3",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e01ad8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e01adb",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e01ae0",
            "instruction": "mov edx, [rsi+0B0h]"
          },
          {
            "addr": "140e01ae6",
            "instruction": "lea rcx, [rbp+0A0h+var_70]",
            "label": "loc_140E01AE6"
          },
          {
            "addr": "140e01aea",
            "instruction": "call sub_1400014B0",
            "refs": [
              {
                "addr": "0x1400014b0",
                "name": "sub_1400014B0"
              }
            ]
          },
          {
            "addr": "140e01aef",
            "instruction": "nop"
          },
          {
            "addr": "140e01af0",
            "instruction": "lea rdx, aAuthentication; \"AuthenticationType\"",
            "label": "loc_140E01AF0",
            "refs": [
              {
                "addr": "0x1508c5665",
                "name": "aAuthentication",
                "string": "AuthenticationType"
              }
            ]
          },
          {
            "addr": "140e01af7",
            "instruction": "lea rcx, [rbp+0A0h+var_88]"
          },
          {
            "addr": "140e01afb",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e01b00",
            "instruction": "nop"
          },
          {
            "addr": "140e01b01",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e01b04",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e01b07",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e01b0c",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e01b0f",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e01b14",
            "instruction": "nop"
          },
          {
            "addr": "140e01b15",
            "instruction": "lea rcx, [rbp+0A0h+var_D8]",
            "label": "loc_140E01B15"
          },
          {
            "addr": "140e01b19",
            "instruction": "call sub_140008FD0",
            "refs": [
              {
                "addr": "0x140008fd0",
                "name": "sub_140008FD0"
              }
            ]
          },
          {
            "addr": "140e01b1e",
            "instruction": "nop"
          },
          {
            "addr": "140e01b1f",
            "instruction": "lea rcx, [rbp+0A0h+var_D8]",
            "label": "loc_140E01B1F"
          },
          {
            "addr": "140e01b23",
            "instruction": "lea r8, [rbp+0A0h+var_88]"
          },
          {
            "addr": "140e01b27",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e01b2a",
            "instruction": "call sub_140009010",
            "refs": [
              {
                "addr": "0x140009010",
                "name": "sub_140009010"
              }
            ]
          },
          {
            "addr": "140e01b2f",
            "instruction": "nop"
          },
          {
            "addr": "140e01b30",
            "instruction": "mov r15, [rbp+0A0h+var_58]"
          },
          {
            "addr": "140e01b34",
            "instruction": "mov r14, [rbp+0A0h+var_70]"
          },
          {
            "addr": "140e01b38",
            "instruction": "mov rbx, [rbp+0A0h+var_60]"
          },
          {
            "addr": "140e01b3c",
            "instruction": "mov rax, [rbp+0A0h+var_40]"
          },
          {
            "addr": "140e01b40",
            "instruction": "mov rax, [rax+38h]"
          },
          {
            "addr": "140e01b44",
            "instruction": "lea rcx, [rbp+0A0h+var_40]",
            "label": "loc_140E01B44"
          },
          {
            "addr": "140e01b48",
            "instruction": "mov edx, ebx"
          },
          {
            "addr": "140e01b4a",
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
            "addr": "140e01b50",
            "instruction": "nop"
          },
          {
            "addr": "140e01b51",
            "instruction": "cmp r15, 10h"
          },
          {
            "addr": "140e01b55",
            "instruction": "cmovb r14, rdi"
          },
          {
            "addr": "140e01b59",
            "instruction": "mov rax, [rbp+0A0h+var_40]"
          },
          {
            "addr": "140e01b5d",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "140e01b61",
            "instruction": "lea rcx, [rbp+0A0h+var_40]"
          },
          {
            "addr": "140e01b65",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e01b68",
            "instruction": "mov r8, rbx"
          },
          {
            "addr": "140e01b6b",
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
            "addr": "140e01b71",
            "instruction": "nop"
          },
          {
            "addr": "140e01b72",
            "instruction": "mov rax, [rbp+0A0h+var_58]"
          },
          {
            "addr": "140e01b76",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e01b7a",
            "instruction": "jb short loc_140E01BB1",
            "refs": [
              {
                "addr": "0x140e01bb1",
                "name": "loc_140E01BB1"
              }
            ]
          },
          {
            "addr": "140e01b7c",
            "instruction": "mov rcx, [rbp+0A0h+var_70]"
          },
          {
            "addr": "140e01b80",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e01b84",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e01b8b",
            "instruction": "jb short loc_140E01BAC",
            "refs": [
              {
                "addr": "0x140e01bac",
                "name": "loc_140E01BAC"
              }
            ]
          },
          {
            "addr": "140e01b8d",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e01b91",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e01b95",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e01b98",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e01b9c",
            "instruction": "jnb loc_140E01D80",
            "refs": [
              {
                "addr": "0x140e01d80",
                "name": "loc_140E01D80"
              }
            ]
          },
          {
            "addr": "140e01ba2",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e01ba6",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e01ba9",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e01bac",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E01BAC",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e01bb1",
            "instruction": "cmp byte ptr [rsi+88h], 1",
            "label": "loc_140E01BB1"
          },
          {
            "addr": "140e01bb8",
            "instruction": "jnz short loc_140E01BCB",
            "refs": [
              {
                "addr": "0x140e01bcb",
                "name": "loc_140E01BCB"
              }
            ]
          },
          {
            "addr": "140e01bba",
            "instruction": "mov rax, [rsi+18h]"
          },
          {
            "addr": "140e01bbe",
            "instruction": "cmp qword ptr [rsi+20h], 10h"
          },
          {
            "addr": "140e01bc3",
            "instruction": "jb short loc_140E01C02",
            "refs": [
              {
                "addr": "0x140e01c02",
                "name": "loc_140E01C02"
              }
            ]
          },
          {
            "addr": "140e01bc5",
            "instruction": "mov rcx, [rsi+8]"
          },
          {
            "addr": "140e01bc9",
            "instruction": "jmp short loc_140E01C06",
            "refs": [
              {
                "addr": "0x140e01c06",
                "name": "loc_140E01C06"
              }
            ]
          },
          {
            "addr": "140e01bcb",
            "instruction": "mov rax, [rbp+0A0h+var_40]",
            "label": "loc_140E01BCB"
          },
          {
            "addr": "140e01bcf",
            "instruction": "mov rax, [rax+38h]"
          },
          {
            "addr": "140e01bd3",
            "instruction": "lea rcx, [rbp+0A0h+var_40]",
            "label": "loc_140E01BD3"
          },
          {
            "addr": "140e01bd7",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e01bd9",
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
            "addr": "140e01bdf",
            "instruction": "nop"
          },
          {
            "addr": "140e01be0",
            "instruction": "mov rax, [rbp+0A0h+var_40]"
          },
          {
            "addr": "140e01be4",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "140e01be8",
            "instruction": "lea rdx, Src",
            "refs": [
              {
                "addr": "0x150bbc481",
                "name": "Src"
              }
            ]
          },
          {
            "addr": "140e01bef",
            "instruction": "lea rcx, [rbp+0A0h+var_40]"
          },
          {
            "addr": "140e01bf3",
            "instruction": "xor r8d, r8d"
          },
          {
            "addr": "140e01bf6",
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
            "addr": "140e01bfc",
            "instruction": "nop"
          },
          {
            "addr": "140e01bfd",
            "instruction": "jmp loc_140E01D00",
            "refs": [
              {
                "addr": "0x140e01d00",
                "name": "loc_140E01D00"
              }
            ]
          },
          {
            "addr": "140e01c02",
            "instruction": "lea rcx, [rsi+8]",
            "label": "loc_140E01C02"
          },
          {
            "addr": "140e01c06",
            "instruction": "mov [rbp+0A0h+var_70], rcx",
            "label": "loc_140E01C06"
          },
          {
            "addr": "140e01c0a",
            "instruction": "mov [rbp+0A0h+var_68], rax"
          },
          {
            "addr": "140e01c0e",
            "instruction": "mov rax, [rsi+48h]"
          },
          {
            "addr": "140e01c12",
            "instruction": "cmp qword ptr [rsi+50h], 10h"
          },
          {
            "addr": "140e01c17",
            "instruction": "jb short loc_140E01C1F",
            "refs": [
              {
                "addr": "0x140e01c1f",
                "name": "loc_140E01C1F"
              }
            ]
          },
          {
            "addr": "140e01c19",
            "instruction": "mov rcx, [rsi+38h]"
          },
          {
            "addr": "140e01c1d",
            "instruction": "jmp short loc_140E01C23",
            "refs": [
              {
                "addr": "0x140e01c23",
                "name": "loc_140E01C23"
              }
            ]
          },
          {
            "addr": "140e01c1f",
            "instruction": "lea rcx, [rsi+38h]",
            "label": "loc_140E01C1F"
          },
          {
            "addr": "140e01c23",
            "instruction": "mov [rbp+0A0h+var_60], rcx",
            "label": "loc_140E01C23"
          },
          {
            "addr": "140e01c27",
            "instruction": "mov [rbp+0A0h+var_58], rax"
          },
          {
            "addr": "140e01c2b",
            "instruction": "mov rax, [rsi+78h]"
          },
          {
            "addr": "140e01c2f",
            "instruction": "cmp qword ptr [rsi+80h], 10h"
          },
          {
            "addr": "140e01c37",
            "instruction": "jb short loc_140E01C3F",
            "refs": [
              {
                "addr": "0x140e01c3f",
                "name": "loc_140E01C3F"
              }
            ]
          },
          {
            "addr": "140e01c39",
            "instruction": "mov rsi, [rsi+68h]"
          },
          {
            "addr": "140e01c3d",
            "instruction": "jmp short loc_140E01C43",
            "refs": [
              {
                "addr": "0x140e01c43",
                "name": "loc_140E01C43"
              }
            ]
          },
          {
            "addr": "140e01c3f",
            "instruction": "add rsi, 68h ; 'h'",
            "label": "loc_140E01C3F"
          },
          {
            "addr": "140e01c43",
            "instruction": "mov [rbp+0A0h+var_50], rsi",
            "label": "loc_140E01C43"
          },
          {
            "addr": "140e01c47",
            "instruction": "mov [rbp+0A0h+var_48], rax"
          },
          {
            "addr": "140e01c4b",
            "instruction": "mov [rbp+0A0h+var_F8], 0DDDh"
          },
          {
            "addr": "140e01c53",
            "instruction": "mov [rbp+0A0h+var_F0], rdi"
          },
          {
            "addr": "140e01c57",
            "instruction": "lea rax, asc_1507DCA3D+3; \"{}.{}.{}\""
          },
          {
            "addr": "140e01c5e",
            "instruction": "mov [rbp+0A0h+var_E8], rax"
          },
          {
            "addr": "140e01c62",
            "instruction": "mov [rbp+0A0h+var_E0], 8"
          },
          {
            "addr": "140e01c6a",
            "instruction": "lea rsi, [rbp+0A0h+var_A8]"
          },
          {
            "addr": "140e01c6e",
            "instruction": "lea rdx, [rbp+0A0h+var_E8]"
          },
          {
            "addr": "140e01c72",
            "instruction": "lea r8, [rbp+0A0h+var_F8]"
          },
          {
            "addr": "140e01c76",
            "instruction": "mov rcx, rsi; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "140e01c79",
            "instruction": "call sub_140005C70",
            "refs": [
              {
                "addr": "0x140005c70",
                "name": "sub_140005C70"
              }
            ]
          },
          {
            "addr": "140e01c7e",
            "instruction": "nop"
          },
          {
            "addr": "140e01c7f",
            "instruction": "mov r14, [rbp+0A0h+var_90]"
          },
          {
            "addr": "140e01c83",
            "instruction": "mov rbx, [rbp+0A0h+var_A8]"
          },
          {
            "addr": "140e01c87",
            "instruction": "mov rdi, [rbp+0A0h+var_98]"
          },
          {
            "addr": "140e01c8b",
            "instruction": "mov rax, [rbp+0A0h+var_40]"
          },
          {
            "addr": "140e01c8f",
            "instruction": "mov rax, [rax+38h]"
          },
          {
            "addr": "140e01c93",
            "instruction": "lea rcx, [rbp+0A0h+var_40]",
            "label": "loc_140E01C93"
          },
          {
            "addr": "140e01c97",
            "instruction": "mov edx, edi"
          },
          {
            "addr": "140e01c99",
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
            "addr": "140e01c9f",
            "instruction": "nop"
          },
          {
            "addr": "140e01ca0",
            "instruction": "cmp r14, 10h"
          },
          {
            "addr": "140e01ca4",
            "instruction": "cmovnb rsi, rbx"
          },
          {
            "addr": "140e01ca8",
            "instruction": "mov rax, [rbp+0A0h+var_40]"
          },
          {
            "addr": "140e01cac",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "140e01cb0",
            "instruction": "lea rcx, [rbp+0A0h+var_40]"
          },
          {
            "addr": "140e01cb4",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e01cb7",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "140e01cba",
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
            "addr": "140e01cc0",
            "instruction": "nop"
          },
          {
            "addr": "140e01cc1",
            "instruction": "mov rax, [rbp+0A0h+var_90]",
            "label": "loc_140E01CC1"
          },
          {
            "addr": "140e01cc5",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e01cc9",
            "instruction": "jb short loc_140E01D00",
            "refs": [
              {
                "addr": "0x140e01d00",
                "name": "loc_140E01D00"
              }
            ]
          },
          {
            "addr": "140e01ccb",
            "instruction": "mov rcx, [rbp+0A0h+var_A8]"
          },
          {
            "addr": "140e01ccf",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e01cd3",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e01cda",
            "instruction": "jb short loc_140E01CFB",
            "refs": [
              {
                "addr": "0x140e01cfb",
                "name": "loc_140E01CFB"
              }
            ]
          },
          {
            "addr": "140e01cdc",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e01ce0",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e01ce4",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e01ce7",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e01ceb",
            "instruction": "jnb loc_140E01D80",
            "refs": [
              {
                "addr": "0x140e01d80",
                "name": "loc_140E01D80"
              }
            ]
          },
          {
            "addr": "140e01cf1",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e01cf5",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e01cf8",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e01cfb",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E01CFB",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e01d00",
            "instruction": "lea rax, off_150274BD8",
            "label": "loc_140E01D00",
            "refs": [
              {
                "addr": "0x150274bd8",
                "name": "off_150274BD8"
              }
            ]
          },
          {
            "addr": "140e01d07",
            "instruction": "mov [rbp+0A0h+var_D8], rax"
          },
          {
            "addr": "140e01d0b",
            "instruction": "mov rax, [rbp+0A0h+var_B8]"
          },
          {
            "addr": "140e01d0f",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e01d13",
            "instruction": "jb short loc_140E01D46",
            "refs": [
              {
                "addr": "0x140e01d46",
                "name": "loc_140E01D46"
              }
            ]
          },
          {
            "addr": "140e01d15",
            "instruction": "mov rcx, [rbp+0A0h+var_D0]"
          },
          {
            "addr": "140e01d19",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e01d1d",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e01d24",
            "instruction": "jb short loc_140E01D41",
            "refs": [
              {
                "addr": "0x140e01d41",
                "name": "loc_140E01D41"
              }
            ]
          },
          {
            "addr": "140e01d26",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e01d2a",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e01d2e",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e01d31",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e01d35",
            "instruction": "jnb short loc_140E01D80",
            "refs": [
              {
                "addr": "0x140e01d80",
                "name": "loc_140E01D80"
              }
            ]
          },
          {
            "addr": "140e01d37",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e01d3b",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e01d3e",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e01d41",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E01D41",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e01d46",
            "instruction": "mov [rbp+0A0h+var_C0], 0",
            "label": "loc_140E01D46"
          },
          {
            "addr": "140e01d4e",
            "instruction": "mov [rbp+0A0h+var_B8], 0Fh"
          },
          {
            "addr": "140e01d56",
            "instruction": "mov byte ptr [rbp+0A0h+var_D0], 0"
          },
          {
            "addr": "140e01d5a",
            "instruction": "lea rcx, [rbp+0A0h+var_D8]"
          },
          {
            "addr": "140e01d5e",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e01d63",
            "instruction": "lea rcx, [rbp+0A0h+var_88]"
          },
          {
            "addr": "140e01d67",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e01d6c",
            "instruction": "mov rax, [rbp+0A0h+var_78]"
          },
          {
            "addr": "140e01d70",
            "instruction": "add rsp, 0F8h"
          },
          {
            "addr": "140e01d77",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e01d78",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e01d79",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e01d7a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e01d7c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e01d7e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e01d7f",
            "instruction": "retn"
          },
          {
            "addr": "140e01d80",
            "instruction": "mov [rsp+120h+Reserved], 0; Reserved",
            "label": "loc_140E01D80",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "140e01d89",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "140e01d8b",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "140e01d8d",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "140e01d90",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "140e01d93",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "140e01da0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E01DA0"
          },
          {
            "addr": "140e01da5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e01da6",
            "instruction": "push r15"
          },
          {
            "addr": "140e01da8",
            "instruction": "push r14"
          },
          {
            "addr": "140e01daa",
            "instruction": "push rsi"
          },
          {
            "addr": "140e01dab",
            "instruction": "push rdi"
          },
          {
            "addr": "140e01dac",
            "instruction": "push rbx"
          },
          {
            "addr": "140e01dad",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e01db1",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e01db8",
            "instruction": "lea rcx, [rbp+0A0h+var_70]"
          },
          {
            "addr": "140e01dbc",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e01dc1",
            "instruction": "nop"
          },
          {
            "addr": "140e01dc2",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e01dc6",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e01dc7",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e01dc8",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e01dc9",
            "instruction": "pop r14"
          },
          {
            "addr": "140e01dcb",
            "instruction": "pop r15"
          },
          {
            "addr": "140e01dcd",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e01dce",
            "instruction": "retn"
          },
          {
            "addr": "140e01dd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E01DD0"
          },
          {
            "addr": "140e01dd5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e01dd6",
            "instruction": "push r15"
          },
          {
            "addr": "140e01dd8",
            "instruction": "push r14"
          },
          {
            "addr": "140e01dda",
            "instruction": "push rsi"
          },
          {
            "addr": "140e01ddb",
            "instruction": "push rdi"
          },
          {
            "addr": "140e01ddc",
            "instruction": "push rbx"
          },
          {
            "addr": "140e01ddd",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e01de1",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e01de8",
            "instruction": "lea rcx, [rbp+0A0h+var_70]"
          },
          {
            "addr": "140e01dec",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e01df1",
            "instruction": "nop"
          },
          {
            "addr": "140e01df2",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e01df6",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e01df7",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e01df8",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e01df9",
            "instruction": "pop r14"
          },
          {
            "addr": "140e01dfb",
            "instruction": "pop r15"
          },
          {
            "addr": "140e01dfd",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e01dfe",
            "instruction": "retn"
          },
          {
            "addr": "140e01e00",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E01E00"
          },
          {
            "addr": "140e01e05",
            "instruction": "push rbp"
          },
          {
            "addr": "140e01e06",
            "instruction": "push r15"
          },
          {
            "addr": "140e01e08",
            "instruction": "push r14"
          },
          {
            "addr": "140e01e0a",
            "instruction": "push rsi"
          },
          {
            "addr": "140e01e0b",
            "instruction": "push rdi"
          },
          {
            "addr": "140e01e0c",
            "instruction": "push rbx"
          },
          {
            "addr": "140e01e0d",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e01e11",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e01e18",
            "instruction": "lea rcx, [rbp+0A0h+var_70]"
          },
          {
            "addr": "140e01e1c",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e01e21",
            "instruction": "nop"
          },
          {
            "addr": "140e01e22",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e01e26",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e01e27",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e01e28",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e01e29",
            "instruction": "pop r14"
          },
          {
            "addr": "140e01e2b",
            "instruction": "pop r15"
          },
          {
            "addr": "140e01e2d",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e01e2e",
            "instruction": "retn"
          },
          {
            "addr": "140e01e30",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E01E30"
          },
          {
            "addr": "140e01e35",
            "instruction": "push rbp"
          },
          {
            "addr": "140e01e36",
            "instruction": "push r15"
          },
          {
            "addr": "140e01e38",
            "instruction": "push r14"
          },
          {
            "addr": "140e01e3a",
            "instruction": "push rsi"
          },
          {
            "addr": "140e01e3b",
            "instruction": "push rdi"
          },
          {
            "addr": "140e01e3c",
            "instruction": "push rbx"
          },
          {
            "addr": "140e01e3d",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e01e41",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e01e48",
            "instruction": "lea rcx, [rbp+0A0h+var_A8]"
          },
          {
            "addr": "140e01e4c",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e01e51",
            "instruction": "nop"
          },
          {
            "addr": "140e01e52",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e01e56",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e01e57",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e01e58",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e01e59",
            "instruction": "pop r14"
          },
          {
            "addr": "140e01e5b",
            "instruction": "pop r15"
          },
          {
            "addr": "140e01e5d",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e01e5e",
            "instruction": "retn"
          },
          {
            "addr": "140e01e60",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E01E60"
          },
          {
            "addr": "140e01e65",
            "instruction": "push rbp"
          },
          {
            "addr": "140e01e66",
            "instruction": "push r15"
          },
          {
            "addr": "140e01e68",
            "instruction": "push r14"
          },
          {
            "addr": "140e01e6a",
            "instruction": "push rsi"
          },
          {
            "addr": "140e01e6b",
            "instruction": "push rdi"
          },
          {
            "addr": "140e01e6c",
            "instruction": "push rbx"
          },
          {
            "addr": "140e01e6d",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e01e71",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e01e78",
            "instruction": "lea rcx, [rbp+0A0h+var_D8]"
          },
          {
            "addr": "140e01e7c",
            "instruction": "call sub_140971580",
            "refs": [
              {
                "addr": "0x140971580",
                "name": "sub_140971580"
              }
            ]
          },
          {
            "addr": "140e01e81",
            "instruction": "nop"
          },
          {
            "addr": "140e01e82",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e01e86",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e01e87",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e01e88",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e01e89",
            "instruction": "pop r14"
          },
          {
            "addr": "140e01e8b",
            "instruction": "pop r15"
          },
          {
            "addr": "140e01e8d",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e01e8e",
            "instruction": "retn"
          },
          {
            "addr": "140e01e90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E01E90"
          },
          {
            "addr": "140e01e95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e01e96",
            "instruction": "push r15"
          },
          {
            "addr": "140e01e98",
            "instruction": "push r14"
          },
          {
            "addr": "140e01e9a",
            "instruction": "push rsi"
          },
          {
            "addr": "140e01e9b",
            "instruction": "push rdi"
          },
          {
            "addr": "140e01e9c",
            "instruction": "push rbx"
          },
          {
            "addr": "140e01e9d",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e01ea1",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e01ea8",
            "instruction": "lea rcx, [rbp+0A0h+var_88]"
          },
          {
            "addr": "140e01eac",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e01eb1",
            "instruction": "nop"
          },
          {
            "addr": "140e01eb2",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e01eb6",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e01eb7",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e01eb8",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e01eb9",
            "instruction": "pop r14"
          },
          {
            "addr": "140e01ebb",
            "instruction": "pop r15"
          },
          {
            "addr": "140e01ebd",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e01ebe",
            "instruction": "retn"
          },
          {
            "addr": "140e01ec0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E01EC0"
          },
          {
            "addr": "140e01ec5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e01ec6",
            "instruction": "push r15"
          },
          {
            "addr": "140e01ec8",
            "instruction": "push r14"
          },
          {
            "addr": "140e01eca",
            "instruction": "push rsi"
          },
          {
            "addr": "140e01ecb",
            "instruction": "push rdi"
          },
          {
            "addr": "140e01ecc",
            "instruction": "push rbx"
          },
          {
            "addr": "140e01ecd",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e01ed1",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e01ed8",
            "instruction": "mov rcx, [rbp+0A0h+var_78]"
          },
          {
            "addr": "140e01edc",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e01ee1",
            "instruction": "nop"
          },
          {
            "addr": "140e01ee2",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e01ee6",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e01ee7",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e01ee8",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e01ee9",
            "instruction": "pop r14"
          },
          {
            "addr": "140e01eeb",
            "instruction": "pop r15"
          },
          {
            "addr": "140e01eed",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e01eee",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x20",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_F8",
            "offset": "0x28",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x30",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x38",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x40",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x48",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x50",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B8",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x98",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_78",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0xd8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_38",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x128",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x138",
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
          }
        ]
      },
      "instruction_count": 357,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
