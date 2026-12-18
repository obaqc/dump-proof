# Full assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6. AMD64 instructions. Pages follow IDA cursor until done.

```json
{
  "addr": "0x140E07AC0",
  "pages": [
    {
      "addr": "0x140E07AC0",
      "asm": {
        "name": "sub_140E07AC0",
        "start_ea": "0x140e07ac0",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e07ac0",
            "instruction": "push rbp",
            "label": "sub_140E07AC0"
          },
          {
            "addr": "140e07ac1",
            "instruction": "push r15"
          },
          {
            "addr": "140e07ac3",
            "instruction": "push r14"
          },
          {
            "addr": "140e07ac5",
            "instruction": "push r13"
          },
          {
            "addr": "140e07ac7",
            "instruction": "push r12"
          },
          {
            "addr": "140e07ac9",
            "instruction": "push rsi"
          },
          {
            "addr": "140e07aca",
            "instruction": "push rdi"
          },
          {
            "addr": "140e07acb",
            "instruction": "push rbx"
          },
          {
            "addr": "140e07acc",
            "instruction": "sub rsp, 0F8h"
          },
          {
            "addr": "140e07ad3",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "140e07adb",
            "instruction": "mov [rbp+0B0h+var_40], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "140e07ae3",
            "instruction": "mov r14, rdx"
          },
          {
            "addr": "140e07ae6",
            "instruction": "mov rbx, rcx"
          },
          {
            "addr": "140e07ae9",
            "instruction": "mov rdx, [rdx]"
          },
          {
            "addr": "140e07aec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07af0",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e07af5",
            "instruction": "nop"
          },
          {
            "addr": "140e07af6",
            "instruction": "lea rdx, aSkinid; \"SkinId\"",
            "label": "loc_140E07AF6",
            "refs": [
              {
                "addr": "0x15090a6d0",
                "name": "aSkinid",
                "string": "SkinId"
              }
            ]
          },
          {
            "addr": "140e07afd",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07b00",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07b05",
            "instruction": "nop"
          },
          {
            "addr": "140e07b06",
            "instruction": "lea rsi, [rbp+0B0h+var_C0]",
            "label": "loc_140E07B06"
          },
          {
            "addr": "140e07b0a",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07b0d",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07b10",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07b15",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07b18",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07b1d",
            "instruction": "mov rax, [r14+8]"
          },
          {
            "addr": "140e07b21",
            "instruction": "mov rdx, [rax+20h]"
          },
          {
            "addr": "140e07b25",
            "instruction": "mov r8, [rax+28h]"
          },
          {
            "addr": "140e07b29",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07b2c",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e07b2f",
            "instruction": "call sub_141DC6360",
            "refs": [
              {
                "addr": "0x141dc6360",
                "name": "sub_141DC6360"
              }
            ]
          },
          {
            "addr": "140e07b34",
            "instruction": "nop"
          },
          {
            "addr": "140e07b35",
            "instruction": "lea rcx, [rbp+0B0h+var_60]",
            "label": "loc_140E07B35"
          },
          {
            "addr": "140e07b39",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07b3c",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e07b41",
            "instruction": "nop"
          },
          {
            "addr": "140e07b42",
            "instruction": "lea rdx, aSkindata; \"SkinData\"",
            "label": "loc_140E07B42",
            "refs": [
              {
                "addr": "0x15091e5a4",
                "name": "aSkindata",
                "string": "SkinData"
              }
            ]
          },
          {
            "addr": "140e07b49",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07b4c",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07b51",
            "instruction": "nop"
          },
          {
            "addr": "140e07b52",
            "instruction": "lea rsi, [rbp+0B0h+var_60]",
            "label": "loc_140E07B52"
          },
          {
            "addr": "140e07b56",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07b59",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07b5c",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07b61",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07b64",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07b69",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e07b6d",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e07b71",
            "instruction": "jb short loc_140E07BA8",
            "refs": [
              {
                "addr": "0x140e07ba8",
                "name": "loc_140E07BA8"
              }
            ]
          },
          {
            "addr": "140e07b73",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07b77",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e07b7b",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e07b82",
            "instruction": "jb short loc_140E07BA3",
            "refs": [
              {
                "addr": "0x140e07ba3",
                "name": "loc_140E07BA3"
              }
            ]
          },
          {
            "addr": "140e07b84",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e07b88",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e07b8c",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e07b8f",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e07b93",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e07b99",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e07b9d",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e07ba0",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e07ba3",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E07BA3",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e07ba8",
            "instruction": "mov rax, [r14+8]",
            "label": "loc_140E07BA8"
          },
          {
            "addr": "140e07bac",
            "instruction": "mov edx, [rax+4]"
          },
          {
            "addr": "140e07baf",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07bb3",
            "instruction": "call sub_1400014A0",
            "refs": [
              {
                "addr": "0x1400014a0",
                "name": "sub_1400014A0"
              }
            ]
          },
          {
            "addr": "140e07bb8",
            "instruction": "nop"
          },
          {
            "addr": "140e07bb9",
            "instruction": "lea rdx, aSkinimagewidth; \"SkinImageWidth\"",
            "label": "loc_140E07BB9",
            "refs": [
              {
                "addr": "0x1508a03e5",
                "name": "aSkinimagewidth",
                "string": "SkinImageWidth"
              }
            ]
          },
          {
            "addr": "140e07bc0",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07bc3",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07bc8",
            "instruction": "nop"
          },
          {
            "addr": "140e07bc9",
            "instruction": "lea rsi, [rbp+0B0h+var_C0]",
            "label": "loc_140E07BC9"
          },
          {
            "addr": "140e07bcd",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07bd0",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07bd3",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07bd8",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07bdb",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07be0",
            "instruction": "mov rax, [r14+8]"
          },
          {
            "addr": "140e07be4",
            "instruction": "mov edx, [rax+8]"
          },
          {
            "addr": "140e07be7",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07beb",
            "instruction": "call sub_1400014A0",
            "refs": [
              {
                "addr": "0x1400014a0",
                "name": "sub_1400014A0"
              }
            ]
          },
          {
            "addr": "140e07bf0",
            "instruction": "nop"
          },
          {
            "addr": "140e07bf1",
            "instruction": "lea rdx, aSkinimageheigh; \"SkinImageHeight\"",
            "label": "loc_140E07BF1",
            "refs": [
              {
                "addr": "0x150814072",
                "name": "aSkinimageheigh",
                "string": "SkinImageHeight"
              }
            ]
          },
          {
            "addr": "140e07bf8",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07bfb",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07c00",
            "instruction": "nop"
          },
          {
            "addr": "140e07c01",
            "instruction": "mov rcx, rax",
            "label": "loc_140E07C01"
          },
          {
            "addr": "140e07c04",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07c07",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07c0c",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07c0f",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07c14",
            "instruction": "mov rax, [r14+18h]"
          },
          {
            "addr": "140e07c18",
            "instruction": "mov rdx, [rax+20h]"
          },
          {
            "addr": "140e07c1c",
            "instruction": "mov r8, [rax+28h]"
          },
          {
            "addr": "140e07c20",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07c23",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e07c26",
            "instruction": "call sub_141DC6360",
            "refs": [
              {
                "addr": "0x141dc6360",
                "name": "sub_141DC6360"
              }
            ]
          },
          {
            "addr": "140e07c2b",
            "instruction": "nop"
          },
          {
            "addr": "140e07c2c",
            "instruction": "lea rcx, [rbp+0B0h+var_60]",
            "label": "loc_140E07C2C"
          },
          {
            "addr": "140e07c30",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07c33",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e07c38",
            "instruction": "nop"
          },
          {
            "addr": "140e07c39",
            "instruction": "lea rdx, aCapedata; \"CapeData\"",
            "label": "loc_140E07C39",
            "refs": [
              {
                "addr": "0x15091ef5e",
                "name": "aCapedata",
                "string": "CapeData"
              }
            ]
          },
          {
            "addr": "140e07c40",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07c43",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07c48",
            "instruction": "nop"
          },
          {
            "addr": "140e07c49",
            "instruction": "lea rsi, [rbp+0B0h+var_60]",
            "label": "loc_140E07C49"
          },
          {
            "addr": "140e07c4d",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07c50",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07c53",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07c58",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07c5b",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07c60",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e07c64",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e07c68",
            "instruction": "jb short loc_140E07C9F",
            "refs": [
              {
                "addr": "0x140e07c9f",
                "name": "loc_140E07C9F"
              }
            ]
          },
          {
            "addr": "140e07c6a",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07c6e",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e07c72",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e07c79",
            "instruction": "jb short loc_140E07C9A",
            "refs": [
              {
                "addr": "0x140e07c9a",
                "name": "loc_140E07C9A"
              }
            ]
          },
          {
            "addr": "140e07c7b",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e07c7f",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e07c83",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e07c86",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e07c8a",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e07c90",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e07c94",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e07c97",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e07c9a",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E07C9A",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e07c9f",
            "instruction": "mov rax, [r14+18h]",
            "label": "loc_140E07C9F"
          },
          {
            "addr": "140e07ca3",
            "instruction": "mov edx, [rax+4]"
          },
          {
            "addr": "140e07ca6",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07caa",
            "instruction": "call sub_1400014A0",
            "refs": [
              {
                "addr": "0x1400014a0",
                "name": "sub_1400014A0"
              }
            ]
          },
          {
            "addr": "140e07caf",
            "instruction": "nop"
          },
          {
            "addr": "140e07cb0",
            "instruction": "lea rdx, dword_1508A03F4",
            "label": "loc_140E07CB0",
            "refs": [
              {
                "addr": "0x1508a03f4",
                "name": "dword_1508A03F4"
              }
            ]
          },
          {
            "addr": "140e07cb7",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07cba",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07cbf",
            "instruction": "nop"
          },
          {
            "addr": "140e07cc0",
            "instruction": "lea rsi, [rbp+0B0h+var_C0]",
            "label": "loc_140E07CC0"
          },
          {
            "addr": "140e07cc4",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07cc7",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07cca",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07ccf",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07cd2",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07cd7",
            "instruction": "mov rax, [r14+18h]"
          },
          {
            "addr": "140e07cdb",
            "instruction": "mov edx, [rax+8]"
          },
          {
            "addr": "140e07cde",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07ce2",
            "instruction": "call sub_1400014A0",
            "refs": [
              {
                "addr": "0x1400014a0",
                "name": "sub_1400014A0"
              }
            ]
          },
          {
            "addr": "140e07ce7",
            "instruction": "nop"
          },
          {
            "addr": "140e07ce8",
            "instruction": "lea rdx, word_150814082",
            "label": "loc_140E07CE8",
            "refs": [
              {
                "addr": "0x150814082",
                "name": "word_150814082"
              }
            ]
          },
          {
            "addr": "140e07cef",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07cf2",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07cf7",
            "instruction": "nop"
          },
          {
            "addr": "140e07cf8",
            "instruction": "mov rcx, rax",
            "label": "loc_140E07CF8"
          },
          {
            "addr": "140e07cfb",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07cfe",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07d03",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07d06",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07d0b",
            "instruction": "mov rax, [r14+20h]"
          },
          {
            "addr": "140e07d0f",
            "instruction": "mov rdx, [rax]"
          },
          {
            "addr": "140e07d12",
            "instruction": "mov r8d, [rdx+50h]"
          },
          {
            "addr": "140e07d16",
            "instruction": "cmp qword ptr [rdx+58h], 10h"
          },
          {
            "addr": "140e07d1b",
            "instruction": "jb short loc_140E07D23",
            "refs": [
              {
                "addr": "0x140e07d23",
                "name": "loc_140E07D23"
              }
            ]
          },
          {
            "addr": "140e07d1d",
            "instruction": "mov rdx, [rdx+40h]"
          },
          {
            "addr": "140e07d21",
            "instruction": "jmp short loc_140E07D27",
            "refs": [
              {
                "addr": "0x140e07d27",
                "name": "loc_140E07D27"
              }
            ]
          },
          {
            "addr": "140e07d23",
            "instruction": "add rdx, 40h ; '@'",
            "label": "loc_140E07D23"
          },
          {
            "addr": "140e07d27",
            "instruction": "mov rcx, rsi",
            "label": "loc_140E07D27"
          },
          {
            "addr": "140e07d2a",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e07d2d",
            "instruction": "call sub_141DC6360",
            "refs": [
              {
                "addr": "0x141dc6360",
                "name": "sub_141DC6360"
              }
            ]
          },
          {
            "addr": "140e07d32",
            "instruction": "nop"
          },
          {
            "addr": "140e07d33",
            "instruction": "lea rcx, [rbp+0B0h+var_60]",
            "label": "loc_140E07D33"
          },
          {
            "addr": "140e07d37",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07d3a",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e07d3f",
            "instruction": "nop"
          },
          {
            "addr": "140e07d40",
            "instruction": "lea rdx, xmmword_1508A2D7F",
            "label": "loc_140E07D40",
            "refs": [
              {
                "addr": "0x1508a2d7f",
                "name": "xmmword_1508A2D7F"
              }
            ]
          },
          {
            "addr": "140e07d47",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07d4a",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07d4f",
            "instruction": "nop"
          },
          {
            "addr": "140e07d50",
            "instruction": "lea rdi, [rbp+0B0h+var_60]",
            "label": "loc_140E07D50"
          },
          {
            "addr": "140e07d54",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07d57",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e07d5a",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07d5f",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e07d62",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07d67",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e07d6b",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e07d6f",
            "instruction": "jb short loc_140E07DA6",
            "refs": [
              {
                "addr": "0x140e07da6",
                "name": "loc_140E07DA6"
              }
            ]
          },
          {
            "addr": "140e07d71",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07d75",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e07d79",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e07d80",
            "instruction": "jb short loc_140E07DA1",
            "refs": [
              {
                "addr": "0x140e07da1",
                "name": "loc_140E07DA1"
              }
            ]
          },
          {
            "addr": "140e07d82",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e07d86",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e07d8a",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e07d8d",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e07d91",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e07d97",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e07d9b",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e07d9e",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e07da1",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E07DA1",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e07da6",
            "instruction": "mov rax, [r14+20h]",
            "label": "loc_140E07DA6"
          },
          {
            "addr": "140e07daa",
            "instruction": "mov ecx, 0F8h"
          },
          {
            "addr": "140e07daf",
            "instruction": "add rcx, [rax]"
          },
          {
            "addr": "140e07db2",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e07db5",
            "instruction": "call sub_1400036A0",
            "refs": [
              {
                "addr": "0x1400036a0",
                "name": "sub_1400036A0"
              }
            ]
          },
          {
            "addr": "140e07dba",
            "instruction": "mov r8d, [rbp+0B0h+var_50]"
          },
          {
            "addr": "140e07dbe",
            "instruction": "cmp [rbp+0B0h+var_48], 10h"
          },
          {
            "addr": "140e07dc3",
            "instruction": "jb short loc_140E07DC9",
            "refs": [
              {
                "addr": "0x140e07dc9",
                "name": "loc_140E07DC9"
              }
            ]
          },
          {
            "addr": "140e07dc5",
            "instruction": "mov rdi, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e07dc9",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]",
            "label": "loc_140E07DC9"
          },
          {
            "addr": "140e07dcd",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e07dd0",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e07dd3",
            "instruction": "call sub_141DC6360",
            "refs": [
              {
                "addr": "0x141dc6360",
                "name": "sub_141DC6360"
              }
            ]
          },
          {
            "addr": "140e07dd8",
            "instruction": "nop"
          },
          {
            "addr": "140e07dd9",
            "instruction": "lea rcx, [rbp+0B0h+var_D8]",
            "label": "loc_140E07DD9"
          },
          {
            "addr": "140e07ddd",
            "instruction": "lea rdx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07de1",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e07de6",
            "instruction": "nop"
          },
          {
            "addr": "140e07de7",
            "instruction": "lea rdx, xmmword_15091D77E",
            "label": "loc_140E07DE7",
            "refs": [
              {
                "addr": "0x15091d77e",
                "name": "xmmword_15091D77E"
              }
            ]
          },
          {
            "addr": "140e07dee",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07df1",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07df6",
            "instruction": "nop"
          },
          {
            "addr": "140e07df7",
            "instruction": "lea rsi, [rbp+0B0h+var_D8]",
            "label": "loc_140E07DF7"
          },
          {
            "addr": "140e07dfb",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07dfe",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07e01",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07e06",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07e09",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07e0e",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e07e12",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e07e16",
            "instruction": "jb short loc_140E07E4D",
            "refs": [
              {
                "addr": "0x140e07e4d",
                "name": "loc_140E07E4D"
              }
            ]
          },
          {
            "addr": "140e07e18",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07e1c",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e07e20",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e07e27",
            "instruction": "jb short loc_140E07E48",
            "refs": [
              {
                "addr": "0x140e07e48",
                "name": "loc_140E07E48"
              }
            ]
          },
          {
            "addr": "140e07e29",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e07e2d",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e07e31",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e07e34",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e07e38",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e07e3e",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e07e42",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e07e45",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e07e48",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E07E48",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e07e4d",
            "instruction": "mov [rbp+0B0h+var_B0], 0",
            "label": "loc_140E07E4D"
          },
          {
            "addr": "140e07e55",
            "instruction": "mov [rbp+0B0h+var_A8], 0Fh"
          },
          {
            "addr": "140e07e5d",
            "instruction": "mov byte ptr [rbp+0B0h+var_C0], 0"
          },
          {
            "addr": "140e07e61",
            "instruction": "mov rax, [rbp+0B0h+var_48]"
          },
          {
            "addr": "140e07e65",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e07e69",
            "instruction": "jb short loc_140E07EA0",
            "refs": [
              {
                "addr": "0x140e07ea0",
                "name": "loc_140E07EA0"
              }
            ]
          },
          {
            "addr": "140e07e6b",
            "instruction": "mov rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e07e6f",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e07e73",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e07e7a",
            "instruction": "jb short loc_140E07E9B",
            "refs": [
              {
                "addr": "0x140e07e9b",
                "name": "loc_140E07E9B"
              }
            ]
          },
          {
            "addr": "140e07e7c",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e07e80",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e07e84",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e07e87",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e07e8b",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e07e91",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e07e95",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e07e98",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e07e9b",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E07E9B",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e07ea0",
            "instruction": "mov rax, [r14+20h]",
            "label": "loc_140E07EA0"
          },
          {
            "addr": "140e07ea4",
            "instruction": "mov ecx, 108h"
          },
          {
            "addr": "140e07ea9",
            "instruction": "add rcx, [rax]"
          },
          {
            "addr": "140e07eac",
            "instruction": "lea rsi, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e07eb0",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07eb3",
            "instruction": "call sub_140FE6960",
            "refs": [
              {
                "addr": "0x140fe6960",
                "name": "sub_140FE6960"
              }
            ]
          },
          {
            "addr": "140e07eb8",
            "instruction": "mov r8d, [rbp+0B0h+var_50]"
          },
          {
            "addr": "140e07ebc",
            "instruction": "cmp [rbp+0B0h+var_48], 10h"
          },
          {
            "addr": "140e07ec1",
            "instruction": "jb short loc_140E07EC7",
            "refs": [
              {
                "addr": "0x140e07ec7",
                "name": "loc_140E07EC7"
              }
            ]
          },
          {
            "addr": "140e07ec3",
            "instruction": "mov rsi, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e07ec7",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]",
            "label": "loc_140E07EC7"
          },
          {
            "addr": "140e07ecb",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07ece",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e07ed1",
            "instruction": "call sub_141DC6360",
            "refs": [
              {
                "addr": "0x141dc6360",
                "name": "sub_141DC6360"
              }
            ]
          },
          {
            "addr": "140e07ed6",
            "instruction": "nop"
          },
          {
            "addr": "140e07ed7",
            "instruction": "lea rcx, [rbp+0B0h+var_D8]",
            "label": "loc_140E07ED7"
          },
          {
            "addr": "140e07edb",
            "instruction": "lea rdx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07edf",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e07ee4",
            "instruction": "nop"
          },
          {
            "addr": "140e07ee5",
            "instruction": "lea rdx, xmmword_15087CA41",
            "label": "loc_140E07EE5",
            "refs": [
              {
                "addr": "0x15087ca41",
                "name": "xmmword_15087CA41"
              }
            ]
          },
          {
            "addr": "140e07eec",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07eef",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07ef4",
            "instruction": "nop"
          },
          {
            "addr": "140e07ef5",
            "instruction": "lea rsi, [rbp+0B0h+var_D8]",
            "label": "loc_140E07EF5"
          },
          {
            "addr": "140e07ef9",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07efc",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07eff",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e07f04",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07f07",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e07f0c",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e07f10",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e07f14",
            "instruction": "jb short loc_140E07F4B",
            "refs": [
              {
                "addr": "0x140e07f4b",
                "name": "loc_140E07F4B"
              }
            ]
          },
          {
            "addr": "140e07f16",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e07f1a",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e07f1e",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e07f25",
            "instruction": "jb short loc_140E07F46",
            "refs": [
              {
                "addr": "0x140e07f46",
                "name": "loc_140E07F46"
              }
            ]
          },
          {
            "addr": "140e07f27",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e07f2b",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e07f2f",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e07f32",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e07f36",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e07f3c",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e07f40",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e07f43",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e07f46",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E07F46",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e07f4b",
            "instruction": "mov [rbp+0B0h+var_B0], 0",
            "label": "loc_140E07F4B"
          },
          {
            "addr": "140e07f53",
            "instruction": "mov [rbp+0B0h+var_A8], 0Fh"
          },
          {
            "addr": "140e07f5b",
            "instruction": "mov byte ptr [rbp+0B0h+var_C0], 0"
          },
          {
            "addr": "140e07f5f",
            "instruction": "mov rax, [rbp+0B0h+var_48]"
          },
          {
            "addr": "140e07f63",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e07f67",
            "instruction": "jb short loc_140E07F9E",
            "refs": [
              {
                "addr": "0x140e07f9e",
                "name": "loc_140E07F9E"
              }
            ]
          },
          {
            "addr": "140e07f69",
            "instruction": "mov rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e07f6d",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e07f71",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e07f78",
            "instruction": "jb short loc_140E07F99",
            "refs": [
              {
                "addr": "0x140e07f99",
                "name": "loc_140E07F99"
              }
            ]
          },
          {
            "addr": "140e07f7a",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e07f7e",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e07f82",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e07f85",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e07f89",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e07f8f",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e07f93",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e07f96",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e07f99",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E07F99",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e07f9e",
            "instruction": "mov rax, [r14+20h]",
            "label": "loc_140E07F9E"
          },
          {
            "addr": "140e07fa2",
            "instruction": "mov rdx, [rax]"
          },
          {
            "addr": "140e07fa5",
            "instruction": "mov r8d, [rdx+148h]"
          },
          {
            "addr": "140e07fac",
            "instruction": "cmp qword ptr [rdx+150h], 10h"
          },
          {
            "addr": "140e07fb4",
            "instruction": "jb short loc_140E07FBF",
            "refs": [
              {
                "addr": "0x140e07fbf",
                "name": "loc_140E07FBF"
              }
            ]
          },
          {
            "addr": "140e07fb6",
            "instruction": "mov rdx, [rdx+138h]"
          },
          {
            "addr": "140e07fbd",
            "instruction": "jmp short loc_140E07FC6",
            "refs": [
              {
                "addr": "0x140e07fc6",
                "name": "loc_140E07FC6"
              }
            ]
          },
          {
            "addr": "140e07fbf",
            "instruction": "add rdx, 138h",
            "label": "loc_140E07FBF"
          },
          {
            "addr": "140e07fc6",
            "instruction": "lea rsi, [rbp+0B0h+var_C0]",
            "label": "loc_140E07FC6"
          },
          {
            "addr": "140e07fca",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e07fcd",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e07fd0",
            "instruction": "call sub_141DC6360",
            "refs": [
              {
                "addr": "0x141dc6360",
                "name": "sub_141DC6360"
              }
            ]
          },
          {
            "addr": "140e07fd5",
            "instruction": "nop"
          },
          {
            "addr": "140e07fd6",
            "instruction": "lea rcx, [rbp+0B0h+var_60]",
            "label": "loc_140E07FD6"
          },
          {
            "addr": "140e07fda",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07fdd",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e07fe2",
            "instruction": "nop"
          },
          {
            "addr": "140e07fe3",
            "instruction": "lea rdx, xmmword_15091E558",
            "label": "loc_140E07FE3",
            "refs": [
              {
                "addr": "0x15091e558",
                "name": "xmmword_15091E558"
              }
            ]
          },
          {
            "addr": "140e07fea",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e07fed",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e07ff2",
            "instruction": "nop"
          },
          {
            "addr": "140e07ff3",
            "instruction": "lea rsi, [rbp+0B0h+var_60]",
            "label": "loc_140E07FF3"
          },
          {
            "addr": "140e07ff7",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e07ffa",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e07ffd",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08002",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e08005",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0800a",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e0800e",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e08012",
            "instruction": "jb short loc_140E08049",
            "refs": [
              {
                "addr": "0x140e08049",
                "name": "loc_140E08049"
              }
            ]
          },
          {
            "addr": "140e08014",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08018",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0801c",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e08023",
            "instruction": "jb short loc_140E08044",
            "refs": [
              {
                "addr": "0x140e08044",
                "name": "loc_140E08044"
              }
            ]
          },
          {
            "addr": "140e08025",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e08029",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0802d",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e08030",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e08034",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e0803a",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0803e",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e08041",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e08044",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E08044",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e08049",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]",
            "label": "loc_140E08049"
          },
          {
            "addr": "140e0804d",
            "instruction": "mov dl, 6"
          },
          {
            "addr": "140e0804f",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e08054",
            "instruction": "nop"
          },
          {
            "addr": "140e08055",
            "instruction": "lea rdx, xmmword_15091F014",
            "label": "loc_140E08055",
            "refs": [
              {
                "addr": "0x15091f014",
                "name": "xmmword_15091F014"
              }
            ]
          },
          {
            "addr": "140e0805c",
            "instruction": "mov [rbp+0B0h+var_C8], rbx"
          },
          {
            "addr": "140e08060",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e08063",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08068",
            "instruction": "nop"
          },
          {
            "addr": "140e08069",
            "instruction": "lea rbx, [rbp+0B0h+var_C0]",
            "label": "loc_140E08069"
          },
          {
            "addr": "140e0806d",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e08070",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e08073",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08078",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e0807b",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08080",
            "instruction": "mov [rbp+0B0h+var_E0], r14"
          },
          {
            "addr": "140e08084",
            "instruction": "mov rax, [r14+20h]"
          },
          {
            "addr": "140e08088",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e0808b",
            "instruction": "mov rsi, [rax+0E0h]"
          },
          {
            "addr": "140e08092",
            "instruction": "mov r12, [rax+0E8h]"
          },
          {
            "addr": "140e08099",
            "instruction": "lea r14, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e0809d",
            "instruction": "lea rdi, [rbp+0B0h+var_D8]"
          },
          {
            "addr": "140e080a1",
            "instruction": "lea r13, aAnimationexpre; \"AnimationExpression\"",
            "refs": [
              {
                "addr": "0x15087b94b",
                "name": "aAnimationexpre",
                "string": "AnimationExpression"
              }
            ]
          },
          {
            "addr": "140e080a8",
            "instruction": "lea r15, xmmword_15091F014",
            "refs": [
              {
                "addr": "0x15091f014",
                "name": "xmmword_15091F014"
              }
            ]
          },
          {
            "addr": "140e080af",
            "instruction": "cmp rsi, r12"
          },
          {
            "addr": "140e080b2",
            "instruction": "jz loc_140E08267",
            "refs": [
              {
                "addr": "0x140e08267",
                "name": "loc_140E08267"
              }
            ]
          },
          {
            "addr": "140e080b8",
            "instruction": "nop dword ptr [rax+rax+00000000h]"
          },
          {
            "addr": "140e080c0",
            "instruction": "mov rcx, r14",
            "label": "loc_140E080C0"
          },
          {
            "addr": "140e080c3",
            "instruction": "mov dl, 7"
          },
          {
            "addr": "140e080c5",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e080ca",
            "instruction": "mov edx, [rsi]"
          },
          {
            "addr": "140e080cc",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E080CC"
          },
          {
            "addr": "140e080cf",
            "instruction": "call sub_1400014A0",
            "refs": [
              {
                "addr": "0x1400014a0",
                "name": "sub_1400014A0"
              }
            ]
          },
          {
            "addr": "140e080d4",
            "instruction": "nop"
          },
          {
            "addr": "140e080d5",
            "instruction": "mov rcx, r14",
            "label": "loc_140E080D5"
          },
          {
            "addr": "140e080d8",
            "instruction": "lea rdx, aType_3; \"Type\"",
            "refs": [
              {
                "addr": "0x1508c6608",
                "name": "aType_3",
                "string": "Type"
              }
            ]
          },
          {
            "addr": "140e080df",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e080e4",
            "instruction": "nop"
          },
          {
            "addr": "140e080e5",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e080e8",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e080eb",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e080f0",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e080f3",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e080f8",
            "instruction": "mov rdx, [rsi+28h]"
          },
          {
            "addr": "140e080fc",
            "instruction": "mov r8, [rsi+30h]"
          },
          {
            "addr": "140e08100",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E08100"
          },
          {
            "addr": "140e08103",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e08106",
            "instruction": "call sub_141DC6360",
            "refs": [
              {
                "addr": "0x141dc6360",
                "name": "sub_141DC6360"
              }
            ]
          },
          {
            "addr": "140e0810b",
            "instruction": "nop"
          },
          {
            "addr": "140e0810c",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E0810C"
          },
          {
            "addr": "140e0810f",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e08112",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e08117",
            "instruction": "nop"
          },
          {
            "addr": "140e08118",
            "instruction": "mov rcx, r14",
            "label": "loc_140E08118"
          },
          {
            "addr": "140e0811b",
            "instruction": "lea rdx, aImage; \"Image\"",
            "refs": [
              {
                "addr": "0x1508e0401",
                "name": "aImage",
                "string": "Image"
              }
            ]
          },
          {
            "addr": "140e08122",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08127",
            "instruction": "nop"
          },
          {
            "addr": "140e08128",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0812b",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e0812e",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08133",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e08136",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0813b",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e0813f",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e08143",
            "instruction": "jb short loc_140E0817A",
            "refs": [
              {
                "addr": "0x140e0817a",
                "name": "loc_140E0817A"
              }
            ]
          },
          {
            "addr": "140e08145",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08149",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0814d",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e08154",
            "instruction": "jb short loc_140E08175",
            "refs": [
              {
                "addr": "0x140e08175",
                "name": "loc_140E08175"
              }
            ]
          },
          {
            "addr": "140e08156",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e0815a",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0815e",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e08161",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e08165",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e0816b",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0816f",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e08172",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e08175",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E08175",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e0817a",
            "instruction": "mov edx, [rsi+0Ch]",
            "label": "loc_140E0817A"
          },
          {
            "addr": "140e0817d",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E0817D"
          },
          {
            "addr": "140e08180",
            "instruction": "call sub_1400014A0",
            "refs": [
              {
                "addr": "0x1400014a0",
                "name": "sub_1400014A0"
              }
            ]
          },
          {
            "addr": "140e08185",
            "instruction": "nop"
          },
          {
            "addr": "140e08186",
            "instruction": "mov rcx, r14",
            "label": "loc_140E08186"
          },
          {
            "addr": "140e08189",
            "instruction": "lea rdx, aImagewidth; \"ImageWidth\"",
            "refs": [
              {
                "addr": "0x1508a03f8",
                "name": "aImagewidth",
                "string": "ImageWidth"
              }
            ]
          },
          {
            "addr": "140e08190",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08195",
            "instruction": "nop"
          },
          {
            "addr": "140e08196",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e08199",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e0819c",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e081a1",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e081a4",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e081a9",
            "instruction": "mov edx, [rsi+10h]"
          },
          {
            "addr": "140e081ac",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E081AC"
          },
          {
            "addr": "140e081af",
            "instruction": "call sub_1400014A0",
            "refs": [
              {
                "addr": "0x1400014a0",
                "name": "sub_1400014A0"
              }
            ]
          },
          {
            "addr": "140e081b4",
            "instruction": "nop"
          },
          {
            "addr": "140e081b5",
            "instruction": "mov rcx, r14",
            "label": "loc_140E081B5"
          },
          {
            "addr": "140e081b8",
            "instruction": "lea rdx, aImageheight; \"ImageHeight\"",
            "refs": [
              {
                "addr": "0x150814086",
                "name": "aImageheight",
                "string": "ImageHeight"
              }
            ]
          },
          {
            "addr": "140e081bf",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e081c4",
            "instruction": "nop"
          },
          {
            "addr": "140e081c5",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e081c8",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e081cb",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e081d0",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e081d3",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e081d8",
            "instruction": "movss xmm0, dword ptr [rsi+38h]"
          },
          {
            "addr": "140e081dd",
            "instruction": "cvtss2sd xmm1, xmm0"
          },
          {
            "addr": "140e081e1",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E081E1"
          },
          {
            "addr": "140e081e4",
            "instruction": "call sub_1400014E0",
            "refs": [
              {
                "addr": "0x1400014e0",
                "name": "sub_1400014E0"
              }
            ]
          },
          {
            "addr": "140e081e9",
            "instruction": "nop"
          },
          {
            "addr": "140e081ea",
            "instruction": "mov rcx, r14",
            "label": "loc_140E081EA"
          },
          {
            "addr": "140e081ed",
            "instruction": "lea rdx, aFrames_0; \"Frames\"",
            "refs": [
              {
                "addr": "0x15083805c",
                "name": "aFrames_0",
                "string": "Frames"
              }
            ]
          },
          {
            "addr": "140e081f4",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e081f9",
            "instruction": "nop"
          },
          {
            "addr": "140e081fa",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e081fd",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e08200",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08205",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e08208",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0820d",
            "instruction": "mov edx, [rsi+4]"
          },
          {
            "addr": "140e08210",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E08210"
          },
          {
            "addr": "140e08213",
            "instruction": "call sub_1400014A0",
            "refs": [
              {
                "addr": "0x1400014a0",
                "name": "sub_1400014A0"
              }
            ]
          },
          {
            "addr": "140e08218",
            "instruction": "nop"
          },
          {
            "addr": "140e08219",
            "instruction": "mov rcx, r14",
            "label": "loc_140E08219"
          },
          {
            "addr": "140e0821c",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "140e0821f",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08224",
            "instruction": "nop"
          },
          {
            "addr": "140e08225",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e08228",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e0822b",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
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
            "name": "var_108",
            "offset": "0x28",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F8",
            "offset": "0x38",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x40",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x48",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x50",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x58",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x90",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_90",
            "offset": "0xa0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0xb0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_70",
            "offset": "0xc0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_60",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xe0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_48",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x138",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x148",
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
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 500
      }
    },
    {
      "addr": "0x140E07AC0",
      "asm": {
        "name": "sub_140E07AC0",
        "start_ea": "0x140e07ac0",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e08230",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e08233",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08238",
            "instruction": "nop"
          },
          {
            "addr": "140e08239",
            "instruction": "mov rcx, [rbp+0B0h+var_C8]",
            "label": "loc_140E08239"
          },
          {
            "addr": "140e0823d",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "140e08240",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08245",
            "instruction": "nop"
          },
          {
            "addr": "140e08246",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e08249",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e0824c",
            "instruction": "call sub_140002DE0",
            "refs": [
              {
                "addr": "0x140002de0",
                "name": "sub_140002DE0"
              }
            ]
          },
          {
            "addr": "140e08251",
            "instruction": "nop"
          },
          {
            "addr": "140e08252",
            "instruction": "mov rcx, r14",
            "label": "loc_140E08252"
          },
          {
            "addr": "140e08255",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0825a",
            "instruction": "add rsi, 40h ; '@'"
          },
          {
            "addr": "140e0825e",
            "instruction": "cmp rsi, r12"
          },
          {
            "addr": "140e08261",
            "instruction": "jnz loc_140E080C0",
            "refs": [
              {
                "addr": "0x140e080c0",
                "name": "loc_140E080C0"
              }
            ]
          },
          {
            "addr": "140e08267",
            "instruction": "mov r14, [rbp+0B0h+var_E0]",
            "label": "loc_140E08267"
          },
          {
            "addr": "140e0826b",
            "instruction": "mov rax, [r14+20h]"
          },
          {
            "addr": "140e0826f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e08272",
            "instruction": "movzx edx, byte ptr [rax+190h]"
          },
          {
            "addr": "140e08279",
            "instruction": "lea rsi, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e0827d",
            "instruction": "mov rcx, rsi; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "140e08280",
            "instruction": "call sub_143556290",
            "refs": [
              {
                "addr": "0x143556290",
                "name": "sub_143556290"
              }
            ]
          },
          {
            "addr": "140e08285",
            "instruction": "nop"
          },
          {
            "addr": "140e08286",
            "instruction": "lea rcx, [rbp+0B0h+var_60]",
            "label": "loc_140E08286"
          },
          {
            "addr": "140e0828a",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e0828d",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e08292",
            "instruction": "nop"
          },
          {
            "addr": "140e08293",
            "instruction": "lea rdx, aArmsize; \"ArmSize\"",
            "label": "loc_140E08293",
            "refs": [
              {
                "addr": "0x1508b0bfe",
                "name": "aArmsize",
                "string": "ArmSize"
              }
            ]
          },
          {
            "addr": "140e0829a",
            "instruction": "mov rdi, [rbp+0B0h+var_C8]"
          },
          {
            "addr": "140e0829e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e082a1",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e082a6",
            "instruction": "nop"
          },
          {
            "addr": "140e082a7",
            "instruction": "lea rsi, [rbp+0B0h+var_60]",
            "label": "loc_140E082A7"
          },
          {
            "addr": "140e082ab",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e082ae",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e082b1",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e082b6",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e082b9",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e082be",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e082c2",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e082c6",
            "instruction": "jb short loc_140E082FD",
            "refs": [
              {
                "addr": "0x140e082fd",
                "name": "loc_140E082FD"
              }
            ]
          },
          {
            "addr": "140e082c8",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e082cc",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e082d0",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e082d7",
            "instruction": "jb short loc_140E082F8",
            "refs": [
              {
                "addr": "0x140e082f8",
                "name": "loc_140E082F8"
              }
            ]
          },
          {
            "addr": "140e082d9",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e082dd",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e082e1",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e082e4",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e082e8",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e082ee",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e082f2",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e082f5",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e082f8",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E082F8",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e082fd",
            "instruction": "mov rax, [r14+20h]",
            "label": "loc_140E082FD"
          },
          {
            "addr": "140e08301",
            "instruction": "mov ecx, 1D8h"
          },
          {
            "addr": "140e08306",
            "instruction": "add rcx, [rax]"
          },
          {
            "addr": "140e08309",
            "instruction": "lea rsi, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e0830d",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e08310",
            "instruction": "call sub_140B9AE60",
            "refs": [
              {
                "addr": "0x140b9ae60",
                "name": "sub_140B9AE60"
              }
            ]
          },
          {
            "addr": "140e08315",
            "instruction": "nop"
          },
          {
            "addr": "140e08316",
            "instruction": "lea rcx, [rbp+0B0h+var_60]",
            "label": "loc_140E08316"
          },
          {
            "addr": "140e0831a",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e0831d",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e08322",
            "instruction": "nop"
          },
          {
            "addr": "140e08323",
            "instruction": "lea rdx, aSkincolor; \"SkinColor\"",
            "label": "loc_140E08323",
            "refs": [
              {
                "addr": "0x150846feb",
                "name": "aSkincolor",
                "string": "SkinColor"
              }
            ]
          },
          {
            "addr": "140e0832a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e0832d",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08332",
            "instruction": "nop"
          },
          {
            "addr": "140e08333",
            "instruction": "lea rsi, [rbp+0B0h+var_60]",
            "label": "loc_140E08333"
          },
          {
            "addr": "140e08337",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0833a",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e0833d",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08342",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e08345",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0834a",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e0834e",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e08352",
            "instruction": "jb short loc_140E08389",
            "refs": [
              {
                "addr": "0x140e08389",
                "name": "loc_140E08389"
              }
            ]
          },
          {
            "addr": "140e08354",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08358",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0835c",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e08363",
            "instruction": "jb short loc_140E08384",
            "refs": [
              {
                "addr": "0x140e08384",
                "name": "loc_140E08384"
              }
            ]
          },
          {
            "addr": "140e08365",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e08369",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0836d",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e08370",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e08374",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e0837a",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0837e",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e08381",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e08384",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E08384",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e08389",
            "instruction": "lea rbx, [rbp+0B0h+var_C0]",
            "label": "loc_140E08389"
          },
          {
            "addr": "140e0838d",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e08390",
            "instruction": "mov dl, 6"
          },
          {
            "addr": "140e08392",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e08397",
            "instruction": "nop"
          },
          {
            "addr": "140e08398",
            "instruction": "lea rdx, aPersonapieces; \"PersonaPieces\"",
            "label": "loc_140E08398",
            "refs": [
              {
                "addr": "0x15083b578",
                "name": "aPersonapieces",
                "string": "PersonaPieces"
              }
            ]
          },
          {
            "addr": "140e0839f",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e083a2",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e083a7",
            "instruction": "nop"
          },
          {
            "addr": "140e083a8",
            "instruction": "mov rcx, rax",
            "label": "loc_140E083A8"
          },
          {
            "addr": "140e083ab",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e083ae",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e083b3",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e083b6",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e083bb",
            "instruction": "mov rax, [r14+20h]"
          },
          {
            "addr": "140e083bf",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e083c2",
            "instruction": "mov r14, [rax+178h]"
          },
          {
            "addr": "140e083c9",
            "instruction": "mov rsi, [rax+180h]"
          },
          {
            "addr": "140e083d0",
            "instruction": "lea r15, [rbp+0B0h+var_108]"
          },
          {
            "addr": "140e083d4",
            "instruction": "lea r12, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e083d8",
            "instruction": "lea r13, aProductid; \"ProductId\"",
            "refs": [
              {
                "addr": "0x150909e30",
                "name": "aProductid",
                "string": "ProductId"
              }
            ]
          },
          {
            "addr": "140e083df",
            "instruction": "lea rdi, aPersonapieces; \"PersonaPieces\"",
            "refs": [
              {
                "addr": "0x15083b578",
                "name": "aPersonapieces",
                "string": "PersonaPieces"
              }
            ]
          },
          {
            "addr": "140e083e6",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "140e083e9",
            "instruction": "jz loc_140E085C9",
            "refs": [
              {
                "addr": "0x140e085c9",
                "name": "loc_140E085C9"
              }
            ]
          },
          {
            "addr": "140e083ef",
            "instruction": "nop"
          },
          {
            "addr": "140e083f0",
            "instruction": "mov rcx, r15",
            "label": "loc_140E083F0"
          },
          {
            "addr": "140e083f3",
            "instruction": "mov dl, 7"
          },
          {
            "addr": "140e083f5",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e083fa",
            "instruction": "mov rax, [r14+28h]"
          },
          {
            "addr": "140e083fe",
            "instruction": "mov rcx, [r14+30h]"
          },
          {
            "addr": "140e08402",
            "instruction": "movzx edx, cx"
          },
          {
            "addr": "140e08405",
            "instruction": "mov r8, rcx"
          },
          {
            "addr": "140e08408",
            "instruction": "shr r8, 10h"
          },
          {
            "addr": "140e0840c",
            "instruction": "shr rcx, 30h"
          },
          {
            "addr": "140e08410",
            "instruction": "movzx r9d, ax"
          },
          {
            "addr": "140e08414",
            "instruction": "mov r10d, eax"
          },
          {
            "addr": "140e08417",
            "instruction": "shr r10d, 10h"
          },
          {
            "addr": "140e0841b",
            "instruction": "shr rax, 20h"
          },
          {
            "addr": "140e0841f",
            "instruction": "mov dword ptr [rbp+0B0h+var_C0], eax"
          },
          {
            "addr": "140e08422",
            "instruction": "mov dword ptr [rbp+0B0h+var_B0], r10d"
          },
          {
            "addr": "140e08426",
            "instruction": "mov [rbp+0B0h+var_A0], r9d"
          },
          {
            "addr": "140e0842a",
            "instruction": "mov [rbp+0B0h+var_90], ecx"
          },
          {
            "addr": "140e0842d",
            "instruction": "mov [rbp+0B0h+var_80], r8d"
          },
          {
            "addr": "140e08431",
            "instruction": "mov [rbp+0B0h+var_70], edx"
          },
          {
            "addr": "140e08434",
            "instruction": "mov [rbp+0B0h+var_D8], 122112h"
          },
          {
            "addr": "140e0843c",
            "instruction": "mov [rbp+0B0h+var_D0], rbx"
          },
          {
            "addr": "140e08440",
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
            "addr": "140e08447",
            "instruction": "mov [rbp+0B0h+var_F8], rax"
          },
          {
            "addr": "140e0844b",
            "instruction": "mov [rbp+0B0h+var_F0], 28h ; '('"
          },
          {
            "addr": "140e08453",
            "instruction": "mov rcx, r12; void *",
            "label": "loc_140E08453",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "140e08456",
            "instruction": "lea rdx, [rbp+0B0h+var_F8]"
          },
          {
            "addr": "140e0845a",
            "instruction": "lea r8, [rbp+0B0h+var_D8]"
          },
          {
            "addr": "140e0845e",
            "instruction": "call sub_140005C70",
            "refs": [
              {
                "addr": "0x140005c70",
                "name": "sub_140005C70"
              }
            ]
          },
          {
            "addr": "140e08463",
            "instruction": "nop"
          },
          {
            "addr": "140e08464",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E08464"
          },
          {
            "addr": "140e08467",
            "instruction": "mov rdx, r12"
          },
          {
            "addr": "140e0846a",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e0846f",
            "instruction": "nop"
          },
          {
            "addr": "140e08470",
            "instruction": "mov rcx, r15",
            "label": "loc_140E08470"
          },
          {
            "addr": "140e08473",
            "instruction": "lea rdx, aPackid; \"PackId\"",
            "refs": [
              {
                "addr": "0x15090a951",
                "name": "aPackid",
                "string": "PackId"
              }
            ]
          },
          {
            "addr": "140e0847a",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e0847f",
            "instruction": "nop"
          },
          {
            "addr": "140e08480",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e08483",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e08486",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e0848b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e0848e",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08493",
            "instruction": "mov rax, [rbp+0B0h+var_48]"
          },
          {
            "addr": "140e08497",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0849b",
            "instruction": "jb short loc_140E084D3",
            "refs": [
              {
                "addr": "0x140e084d3",
                "name": "loc_140E084D3"
              }
            ]
          },
          {
            "addr": "140e0849d",
            "instruction": "mov rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e084a1",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e084a5",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e084ac",
            "instruction": "jb short loc_140E084CD",
            "refs": [
              {
                "addr": "0x140e084cd",
                "name": "loc_140E084CD"
              }
            ]
          },
          {
            "addr": "140e084ae",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e084b2",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e084b6",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e084b9",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e084bd",
            "instruction": "jnb loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e084c3",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e084c7",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e084ca",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e084cd",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E084CD",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e084d2",
            "instruction": "nop"
          },
          {
            "addr": "140e084d3",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E084D3"
          },
          {
            "addr": "140e084d6",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e084d9",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e084de",
            "instruction": "nop"
          },
          {
            "addr": "140e084df",
            "instruction": "mov rcx, r15",
            "label": "loc_140E084DF"
          },
          {
            "addr": "140e084e2",
            "instruction": "lea rdx, aPieceid; \"PieceId\"",
            "refs": [
              {
                "addr": "0x15090b816",
                "name": "aPieceid",
                "string": "PieceId"
              }
            ]
          },
          {
            "addr": "140e084e9",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e084ee",
            "instruction": "nop"
          },
          {
            "addr": "140e084ef",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e084f2",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e084f5",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e084fa",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e084fd",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08502",
            "instruction": "movzx edx, byte ptr [r14+38h]"
          },
          {
            "addr": "140e08507",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E08507"
          },
          {
            "addr": "140e0850a",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e0850f",
            "instruction": "nop"
          },
          {
            "addr": "140e08510",
            "instruction": "mov rcx, r15",
            "label": "loc_140E08510"
          },
          {
            "addr": "140e08513",
            "instruction": "lea rdx, aIsdefault; \"IsDefault\"",
            "refs": [
              {
                "addr": "0x150810f47",
                "name": "aIsdefault",
                "string": "IsDefault"
              }
            ]
          },
          {
            "addr": "140e0851a",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e0851f",
            "instruction": "nop"
          },
          {
            "addr": "140e08520",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e08523",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e08526",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e0852b",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e0852e",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08533",
            "instruction": "mov ecx, [r14+20h]"
          },
          {
            "addr": "140e08537",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e08539",
            "instruction": "call sub_143557770",
            "refs": [
              {
                "addr": "0x143557770",
                "name": "sub_143557770"
              }
            ]
          },
          {
            "addr": "140e0853e",
            "instruction": "nop"
          },
          {
            "addr": "140e0853f",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E0853F"
          },
          {
            "addr": "140e08542",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e08545",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e0854a",
            "instruction": "nop"
          },
          {
            "addr": "140e0854b",
            "instruction": "mov rcx, r15",
            "label": "loc_140E0854B"
          },
          {
            "addr": "140e0854e",
            "instruction": "lea rdx, aPiecetype; \"PieceType\"",
            "refs": [
              {
                "addr": "0x1508c5f21",
                "name": "aPiecetype",
                "string": "PieceType"
              }
            ]
          },
          {
            "addr": "140e08555",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e0855a",
            "instruction": "nop"
          },
          {
            "addr": "140e0855b",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0855e",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e08561",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08566",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e08569",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0856e",
            "instruction": "lea rdx, [r14+40h]"
          },
          {
            "addr": "140e08572",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E08572"
          },
          {
            "addr": "140e08575",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e0857a",
            "instruction": "nop"
          },
          {
            "addr": "140e0857b",
            "instruction": "mov rcx, r15",
            "label": "loc_140E0857B"
          },
          {
            "addr": "140e0857e",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "140e08581",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08586",
            "instruction": "nop"
          },
          {
            "addr": "140e08587",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0858a",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e0858d",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08592",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e08595",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0859a",
            "instruction": "nop"
          },
          {
            "addr": "140e0859b",
            "instruction": "mov rcx, [rbp+0B0h+var_C8]",
            "label": "loc_140E0859B"
          },
          {
            "addr": "140e0859f",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e085a2",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e085a7",
            "instruction": "nop"
          },
          {
            "addr": "140e085a8",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e085ab",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "140e085ae",
            "instruction": "call sub_140002DE0",
            "refs": [
              {
                "addr": "0x140002de0",
                "name": "sub_140002DE0"
              }
            ]
          },
          {
            "addr": "140e085b3",
            "instruction": "nop"
          },
          {
            "addr": "140e085b4",
            "instruction": "mov rcx, r15",
            "label": "loc_140E085B4"
          },
          {
            "addr": "140e085b7",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e085bc",
            "instruction": "add r14, 60h ; '`'"
          },
          {
            "addr": "140e085c0",
            "instruction": "cmp r14, rsi"
          },
          {
            "addr": "140e085c3",
            "instruction": "jnz loc_140E083F0",
            "refs": [
              {
                "addr": "0x140e083f0",
                "name": "loc_140E083F0"
              }
            ]
          },
          {
            "addr": "140e085c9",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]",
            "label": "loc_140E085C9"
          },
          {
            "addr": "140e085cd",
            "instruction": "mov dl, 6"
          },
          {
            "addr": "140e085cf",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e085d4",
            "instruction": "nop"
          },
          {
            "addr": "140e085d5",
            "instruction": "lea rdx, aPiecetintcolor; \"PieceTintColors\"",
            "label": "loc_140E085D5",
            "refs": [
              {
                "addr": "0x150825ef7",
                "name": "aPiecetintcolor",
                "string": "PieceTintColors"
              }
            ]
          },
          {
            "addr": "140e085dc",
            "instruction": "mov rcx, [rbp+0B0h+var_C8]"
          },
          {
            "addr": "140e085e0",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e085e5",
            "instruction": "nop"
          },
          {
            "addr": "140e085e6",
            "instruction": "lea rdi, [rbp+0B0h+var_C0]",
            "label": "loc_140E085E6"
          },
          {
            "addr": "140e085ea",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e085ed",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e085f0",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e085f5",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e085f8",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e085fd",
            "instruction": "mov rax, [rbp+0B0h+var_E0]"
          },
          {
            "addr": "140e08601",
            "instruction": "mov rax, [rax+20h]"
          },
          {
            "addr": "140e08605",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e08608",
            "instruction": "mov r14, [rax+1A0h]"
          },
          {
            "addr": "140e0860f",
            "instruction": "lea rbx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e08613",
            "instruction": "lea r15, aColors; \"Colors\"",
            "refs": [
              {
                "addr": "0x150825f29",
                "name": "aColors",
                "string": "Colors"
              }
            ]
          },
          {
            "addr": "140e0861a",
            "instruction": "lea r13, [rbp+0B0h+var_D8]"
          },
          {
            "addr": "140e0861e",
            "instruction": "mov [rbp+0B0h+var_E8], r14"
          },
          {
            "addr": "140e08622",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "140e08630",
            "instruction": "mov r14, [r14]",
            "label": "loc_140E08630"
          },
          {
            "addr": "140e08633",
            "instruction": "cmp r14, [rbp+0B0h+var_E8]"
          },
          {
            "addr": "140e08637",
            "instruction": "jz loc_140E0877A",
            "refs": [
              {
                "addr": "0x140e0877a",
                "name": "loc_140E0877A"
              }
            ]
          },
          {
            "addr": "140e0863d",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e08640",
            "instruction": "mov dl, 7"
          },
          {
            "addr": "140e08642",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e08647",
            "instruction": "mov ecx, [r14+10h]"
          },
          {
            "addr": "140e0864b",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e0864d",
            "instruction": "call sub_143557770",
            "refs": [
              {
                "addr": "0x143557770",
                "name": "sub_143557770"
              }
            ]
          },
          {
            "addr": "140e08652",
            "instruction": "nop"
          },
          {
            "addr": "140e08653",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E08653"
          },
          {
            "addr": "140e08656",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e08659",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e0865e",
            "instruction": "nop"
          },
          {
            "addr": "140e0865f",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E0865F"
          },
          {
            "addr": "140e08662",
            "instruction": "lea rdx, aPiecetype; \"PieceType\"",
            "refs": [
              {
                "addr": "0x1508c5f21",
                "name": "aPiecetype",
                "string": "PieceType"
              }
            ]
          },
          {
            "addr": "140e08669",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e0866e",
            "instruction": "nop"
          },
          {
            "addr": "140e0866f",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e08672",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e08675",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e0867a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e0867d",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08682",
            "instruction": "nop"
          },
          {
            "addr": "140e08683",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E08683"
          },
          {
            "addr": "140e08686",
            "instruction": "mov dl, 6"
          },
          {
            "addr": "140e08688",
            "instruction": "call sub_140001000",
            "refs": [
              {
                "addr": "0x140001000",
                "name": "sub_140001000"
              }
            ]
          },
          {
            "addr": "140e0868d",
            "instruction": "nop"
          },
          {
            "addr": "140e0868e",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E0868E"
          },
          {
            "addr": "140e08691",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "140e08694",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08699",
            "instruction": "nop"
          },
          {
            "addr": "140e0869a",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0869d",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e086a0",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e086a5",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e086a8",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e086ad",
            "instruction": "mov r12d, 14h"
          },
          {
            "addr": "140e086b3",
            "instruction": "jmp short loc_140E086D3",
            "refs": [
              {
                "addr": "0x140e086d3",
                "name": "loc_140E086D3"
              }
            ]
          },
          {
            "addr": "140e086c0",
            "instruction": "add rax, 28h ; '('",
            "label": "loc_140E086C0"
          },
          {
            "addr": "140e086c4",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e086c7",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e086ca",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E086CA",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e086cf",
            "instruction": "add r12, 10h",
            "label": "loc_140E086CF"
          },
          {
            "addr": "140e086d3",
            "instruction": "cmp r12, 54h ; 'T'",
            "label": "loc_140E086D3"
          },
          {
            "addr": "140e086d7",
            "instruction": "jz short loc_140E08750",
            "refs": [
              {
                "addr": "0x140e08750",
                "name": "loc_140E08750"
              }
            ]
          },
          {
            "addr": "140e086d9",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E086D9"
          },
          {
            "addr": "140e086dc",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "140e086df",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e086e4",
            "instruction": "nop"
          },
          {
            "addr": "140e086e5",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "140e086e8",
            "instruction": "lea rcx, [r14+r12]"
          },
          {
            "addr": "140e086ec",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e086ef",
            "instruction": "call sub_140B9AE60",
            "refs": [
              {
                "addr": "0x140b9ae60",
                "name": "sub_140B9AE60"
              }
            ]
          },
          {
            "addr": "140e086f4",
            "instruction": "nop"
          },
          {
            "addr": "140e086f5",
            "instruction": "mov rcx, r13",
            "label": "loc_140E086F5"
          },
          {
            "addr": "140e086f8",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e086fb",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e08700",
            "instruction": "nop"
          },
          {
            "addr": "140e08701",
            "instruction": "mov rcx, rsi",
            "label": "loc_140E08701"
          },
          {
            "addr": "140e08704",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "140e08707",
            "instruction": "call sub_140002DE0",
            "refs": [
              {
                "addr": "0x140002de0",
                "name": "sub_140002DE0"
              }
            ]
          },
          {
            "addr": "140e0870c",
            "instruction": "nop"
          },
          {
            "addr": "140e0870d",
            "instruction": "mov rcx, r13"
          },
          {
            "addr": "140e08710",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08715",
            "instruction": "mov rax, [rbp+0B0h+var_A8]"
          },
          {
            "addr": "140e08719",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0871d",
            "instruction": "jb short loc_140E086CF",
            "refs": [
              {
                "addr": "0x140e086cf",
                "name": "loc_140E086CF"
              }
            ]
          },
          {
            "addr": "140e0871f",
            "instruction": "mov rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08723",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e08727",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e0872e",
            "instruction": "jb short loc_140E086CA",
            "refs": [
              {
                "addr": "0x140e086ca",
                "name": "loc_140E086CA"
              }
            ]
          },
          {
            "addr": "140e08730",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e08734",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e08738",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e0873b",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e0873f",
            "instruction": "jb loc_140E086C0",
            "refs": [
              {
                "addr": "0x140e086c0",
                "name": "loc_140E086C0"
              }
            ]
          },
          {
            "addr": "140e08745",
            "instruction": "jmp loc_140E0892F",
            "refs": [
              {
                "addr": "0x140e0892f",
                "name": "loc_140E0892F"
              }
            ]
          },
          {
            "addr": "140e08750",
            "instruction": "mov rcx, [rbp+0B0h+var_C8]",
            "label": "loc_140E08750"
          },
          {
            "addr": "140e08754",
            "instruction": "lea rdx, aPiecetintcolor; \"PieceTintColors\"",
            "refs": [
              {
                "addr": "0x150825ef7",
                "name": "aPiecetintcolor",
                "string": "PieceTintColors"
              }
            ]
          },
          {
            "addr": "140e0875b",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08760",
            "instruction": "nop"
          },
          {
            "addr": "140e08761",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e08764",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e08767",
            "instruction": "call sub_140002DE0",
            "refs": [
              {
                "addr": "0x140002de0",
                "name": "sub_140002DE0"
              }
            ]
          },
          {
            "addr": "140e0876c",
            "instruction": "nop"
          },
          {
            "addr": "140e0876d",
            "instruction": "mov rcx, rbx",
            "label": "loc_140E0876D"
          },
          {
            "addr": "140e08770",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08775",
            "instruction": "jmp loc_140E08630",
            "refs": [
              {
                "addr": "0x140e08630",
                "name": "loc_140E08630"
              }
            ]
          },
          {
            "addr": "140e0877a",
            "instruction": "mov rbx, [rbp+0B0h+var_E0]",
            "label": "loc_140E0877A"
          },
          {
            "addr": "140e0877e",
            "instruction": "mov rax, [rbx+20h]"
          },
          {
            "addr": "140e08782",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e08785",
            "instruction": "cmp byte ptr [rax+1E8h], 2"
          },
          {
            "addr": "140e0878c",
            "instruction": "setz dl"
          },
          {
            "addr": "140e0878f",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08793",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e08798",
            "instruction": "nop"
          },
          {
            "addr": "140e08799",
            "instruction": "lea rdx, aTrustedskin; \"TrustedSkin\"",
            "label": "loc_140E08799",
            "refs": [
              {
                "addr": "0x15087f07e",
                "name": "aTrustedskin",
                "string": "TrustedSkin"
              }
            ]
          },
          {
            "addr": "140e087a0",
            "instruction": "mov rdi, [rbp+0B0h+var_C8]"
          },
          {
            "addr": "140e087a4",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e087a7",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e087ac",
            "instruction": "nop"
          },
          {
            "addr": "140e087ad",
            "instruction": "lea rsi, [rbp+0B0h+var_C0]",
            "label": "loc_140E087AD"
          },
          {
            "addr": "140e087b1",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e087b4",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e087b7",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e087bc",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e087bf",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e087c4",
            "instruction": "mov rax, [rbx+20h]"
          },
          {
            "addr": "140e087c8",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e087cb",
            "instruction": "movzx edx, byte ptr [rax+1E9h]"
          },
          {
            "addr": "140e087d2",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e087d6",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e087db",
            "instruction": "nop"
          },
          {
            "addr": "140e087dc",
            "instruction": "lea rdx, aPremiumskin; \"PremiumSkin\"",
            "label": "loc_140E087DC",
            "refs": [
              {
                "addr": "0x15087f005",
                "name": "aPremiumskin",
                "string": "PremiumSkin"
              }
            ]
          },
          {
            "addr": "140e087e3",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e087e6",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e087eb",
            "instruction": "nop"
          },
          {
            "addr": "140e087ec",
            "instruction": "mov rcx, rax",
            "label": "loc_140E087EC"
          },
          {
            "addr": "140e087ef",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e087f2",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e087f7",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e087fa",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e087ff",
            "instruction": "mov rax, [rbx+20h]"
          },
          {
            "addr": "140e08803",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e08806",
            "instruction": "movzx edx, byte ptr [rax+1EAh]"
          },
          {
            "addr": "140e0880d",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08811",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e08816",
            "instruction": "nop"
          },
          {
            "addr": "140e08817",
            "instruction": "lea rdx, aPersonaskin; \"PersonaSkin\"",
            "label": "loc_140E08817",
            "refs": [
              {
                "addr": "0x15087f13f",
                "name": "aPersonaskin",
                "string": "PersonaSkin"
              }
            ]
          },
          {
            "addr": "140e0881e",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e08821",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08826",
            "instruction": "nop"
          },
          {
            "addr": "140e08827",
            "instruction": "mov rcx, rax",
            "label": "loc_140E08827"
          },
          {
            "addr": "140e0882a",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e0882d",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08832",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e08835",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0883a",
            "instruction": "mov rax, [rbx+20h]"
          },
          {
            "addr": "140e0883e",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e08841",
            "instruction": "movzx edx, byte ptr [rax+1EDh]"
          },
          {
            "addr": "140e08848",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e0884c",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e08851",
            "instruction": "nop"
          },
          {
            "addr": "140e08852",
            "instruction": "lea rdx, aOverrideskin; \"OverrideSkin\"",
            "label": "loc_140E08852",
            "refs": [
              {
                "addr": "0x15087f040",
                "name": "aOverrideskin",
                "string": "OverrideSkin"
              }
            ]
          },
          {
            "addr": "140e08859",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e0885c",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08861",
            "instruction": "nop"
          },
          {
            "addr": "140e08862",
            "instruction": "mov rcx, rax",
            "label": "loc_140E08862"
          },
          {
            "addr": "140e08865",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e08868",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e0886d",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e08870",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08875",
            "instruction": "mov rax, [rbx+20h]"
          },
          {
            "addr": "140e08879",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "140e0887c",
            "instruction": "movzx edx, byte ptr [rax+1EBh]"
          },
          {
            "addr": "140e08883",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08887",
            "instruction": "call sub_1400015F0",
            "refs": [
              {
                "addr": "0x1400015f0",
                "name": "sub_1400015F0"
              }
            ]
          },
          {
            "addr": "140e0888c",
            "instruction": "nop"
          },
          {
            "addr": "140e0888d",
            "instruction": "lea rdx, xmmword_15087F12D",
            "label": "loc_140E0888D",
            "refs": [
              {
                "addr": "0x15087f12d",
                "name": "xmmword_15087F12D"
              }
            ]
          },
          {
            "addr": "140e08894",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e08897",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e0889c",
            "instruction": "nop"
          },
          {
            "addr": "140e0889d",
            "instruction": "mov rcx, rax",
            "label": "loc_140E0889D"
          },
          {
            "addr": "140e088a0",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e088a3",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e088a8",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e088ab",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e088b0",
            "instruction": "mov rdx, [rbx+10h]"
          },
          {
            "addr": "140e088b4",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e088b8",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e088bd",
            "instruction": "nop"
          },
          {
            "addr": "140e088be",
            "instruction": "lea rdx, aCapeid; \"CapeId\"",
            "label": "loc_140E088BE",
            "refs": [
              {
                "addr": "0x15090b564",
                "name": "aCapeid",
                "string": "CapeId"
              }
            ]
          },
          {
            "addr": "140e088c5",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e088c8",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e088cd",
            "instruction": "nop"
          },
          {
            "addr": "140e088ce",
            "instruction": "mov rcx, rax",
            "label": "loc_140E088CE"
          },
          {
            "addr": "140e088d1",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e088d4",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e088d9",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e088dc",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e088e1",
            "instruction": "mov rax, [rbx+20h]"
          },
          {
            "addr": "140e088e5",
            "instruction": "mov edx, 1F0h"
          },
          {
            "addr": "140e088ea",
            "instruction": "add rdx, [rax]"
          },
          {
            "addr": "140e088ed",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e088f1",
            "instruction": "call sub_140001560",
            "refs": [
              {
                "addr": "0x140001560",
                "name": "sub_140001560"
              }
            ]
          },
          {
            "addr": "140e088f6",
            "instruction": "nop"
          },
          {
            "addr": "140e088f7",
            "instruction": "lea rdx, aProfilehash; \"ProfileHash\"",
            "label": "loc_140E088F7",
            "refs": [
              {
                "addr": "0x1508a16de",
                "name": "aProfilehash",
                "string": "ProfileHash"
              }
            ]
          },
          {
            "addr": "140e088fe",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e08901",
            "instruction": "call sub_140002820",
            "refs": [
              {
                "addr": "0x140002820",
                "name": "sub_140002820"
              }
            ]
          },
          {
            "addr": "140e08906",
            "instruction": "nop"
          },
          {
            "addr": "140e08907",
            "instruction": "mov rcx, rax",
            "label": "loc_140E08907"
          },
          {
            "addr": "140e0890a",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e0890d",
            "instruction": "call sub_1400019B0",
            "refs": [
              {
                "addr": "0x1400019b0",
                "name": "sub_1400019B0"
              }
            ]
          },
          {
            "addr": "140e08912",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e08915",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0891a",
            "instruction": "nop"
          },
          {
            "addr": "140e0891b",
            "instruction": "add rsp, 0F8h"
          },
          {
            "addr": "140e08922",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08923",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08924",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08925",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08927",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08929",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0892b",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0892d",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0892e",
            "instruction": "retn"
          },
          {
            "addr": "140e0892f",
            "instruction": "mov [rsp+130h+Reserved], 0; Reserved",
            "label": "loc_140E0892F",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "140e08938",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "140e0893a",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "140e0893c",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "140e0893f",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "140e08942",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "140e08950",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08950"
          },
          {
            "addr": "140e08955",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08956",
            "instruction": "push r15"
          },
          {
            "addr": "140e08958",
            "instruction": "push r14"
          },
          {
            "addr": "140e0895a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0895c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0895e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0895f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08960",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08961",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08965",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0896c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08970",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08975",
            "instruction": "nop"
          },
          {
            "addr": "140e08976",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0897a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0897b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0897c",
            "instruction": "pop rsi"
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
            "name": "var_108",
            "offset": "0x28",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F8",
            "offset": "0x38",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x40",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x48",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x50",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x58",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x90",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_90",
            "offset": "0xa0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0xb0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_70",
            "offset": "0xc0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_60",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xe0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_48",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x138",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x148",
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
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 1000
      }
    },
    {
      "addr": "0x140E07AC0",
      "asm": {
        "name": "sub_140E07AC0",
        "start_ea": "0x140e07ac0",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e0897d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0897f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08981",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08983",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08985",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08986",
            "instruction": "retn"
          },
          {
            "addr": "140e08990",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08990"
          },
          {
            "addr": "140e08995",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08996",
            "instruction": "push r15"
          },
          {
            "addr": "140e08998",
            "instruction": "push r14"
          },
          {
            "addr": "140e0899a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0899c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0899e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0899f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e089a0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e089a1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e089a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e089ac",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e089b0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e089b5",
            "instruction": "nop"
          },
          {
            "addr": "140e089b6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e089ba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e089bb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e089bc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e089bd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e089bf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e089c1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e089c3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e089c5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e089c6",
            "instruction": "retn"
          },
          {
            "addr": "140e089d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E089D0"
          },
          {
            "addr": "140e089d5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e089d6",
            "instruction": "push r15"
          },
          {
            "addr": "140e089d8",
            "instruction": "push r14"
          },
          {
            "addr": "140e089da",
            "instruction": "push r13"
          },
          {
            "addr": "140e089dc",
            "instruction": "push r12"
          },
          {
            "addr": "140e089de",
            "instruction": "push rsi"
          },
          {
            "addr": "140e089df",
            "instruction": "push rdi"
          },
          {
            "addr": "140e089e0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e089e1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e089e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e089ec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e089f0",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e089f5",
            "instruction": "nop"
          },
          {
            "addr": "140e089f6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e089fa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e089fb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e089fc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e089fd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e089ff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08a01",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08a03",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08a05",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08a06",
            "instruction": "retn"
          },
          {
            "addr": "140e08a10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08A10"
          },
          {
            "addr": "140e08a15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08a16",
            "instruction": "push r15"
          },
          {
            "addr": "140e08a18",
            "instruction": "push r14"
          },
          {
            "addr": "140e08a1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08a1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08a1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08a1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08a20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08a21",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08a25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08a2c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08a30",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08a35",
            "instruction": "nop"
          },
          {
            "addr": "140e08a36",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08a3a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08a3b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08a3c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08a3d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08a3f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08a41",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08a43",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08a45",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08a46",
            "instruction": "retn"
          },
          {
            "addr": "140e08a50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08A50"
          },
          {
            "addr": "140e08a55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08a56",
            "instruction": "push r15"
          },
          {
            "addr": "140e08a58",
            "instruction": "push r14"
          },
          {
            "addr": "140e08a5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08a5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08a5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08a5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08a60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08a61",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08a65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08a6c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08a70",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08a75",
            "instruction": "nop"
          },
          {
            "addr": "140e08a76",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08a7a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08a7b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08a7c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08a7d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08a7f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08a81",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08a83",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08a85",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08a86",
            "instruction": "retn"
          },
          {
            "addr": "140e08a90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08A90"
          },
          {
            "addr": "140e08a95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08a96",
            "instruction": "push r15"
          },
          {
            "addr": "140e08a98",
            "instruction": "push r14"
          },
          {
            "addr": "140e08a9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08a9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08a9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08a9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08aa0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08aa1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08aa5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08aac",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e08ab0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08ab5",
            "instruction": "nop"
          },
          {
            "addr": "140e08ab6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08aba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08abb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08abc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08abd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08abf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08ac1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08ac3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08ac5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08ac6",
            "instruction": "retn"
          },
          {
            "addr": "140e08ad0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08AD0"
          },
          {
            "addr": "140e08ad5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08ad6",
            "instruction": "push r15"
          },
          {
            "addr": "140e08ad8",
            "instruction": "push r14"
          },
          {
            "addr": "140e08ada",
            "instruction": "push r13"
          },
          {
            "addr": "140e08adc",
            "instruction": "push r12"
          },
          {
            "addr": "140e08ade",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08adf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08ae0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08ae1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08ae5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08aec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08af0",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e08af5",
            "instruction": "nop"
          },
          {
            "addr": "140e08af6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08afa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08afb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08afc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08afd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08aff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08b01",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08b03",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08b05",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08b06",
            "instruction": "retn"
          },
          {
            "addr": "140e08b10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08B10"
          },
          {
            "addr": "140e08b15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08b16",
            "instruction": "push r15"
          },
          {
            "addr": "140e08b18",
            "instruction": "push r14"
          },
          {
            "addr": "140e08b1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08b1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08b1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08b1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08b20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08b21",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08b25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08b2c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08b30",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08b35",
            "instruction": "nop"
          },
          {
            "addr": "140e08b36",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08b3a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08b3b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08b3c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08b3d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08b3f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08b41",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08b43",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08b45",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08b46",
            "instruction": "retn"
          },
          {
            "addr": "140e08b50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08B50"
          },
          {
            "addr": "140e08b55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08b56",
            "instruction": "push r15"
          },
          {
            "addr": "140e08b58",
            "instruction": "push r14"
          },
          {
            "addr": "140e08b5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08b5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08b5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08b5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08b60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08b61",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08b65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08b6c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08b70",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08b75",
            "instruction": "nop"
          },
          {
            "addr": "140e08b76",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08b7a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08b7b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08b7c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08b7d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08b7f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08b81",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08b83",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08b85",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08b86",
            "instruction": "retn"
          },
          {
            "addr": "140e08b90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08B90"
          },
          {
            "addr": "140e08b95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08b96",
            "instruction": "push r15"
          },
          {
            "addr": "140e08b98",
            "instruction": "push r14"
          },
          {
            "addr": "140e08b9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08b9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08b9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08b9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08ba0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08ba1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08ba5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08bac",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e08bb0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08bb5",
            "instruction": "nop"
          },
          {
            "addr": "140e08bb6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08bba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08bbb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08bbc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08bbd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08bbf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08bc1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08bc3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08bc5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08bc6",
            "instruction": "retn"
          },
          {
            "addr": "140e08bd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08BD0"
          },
          {
            "addr": "140e08bd5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08bd6",
            "instruction": "push r15"
          },
          {
            "addr": "140e08bd8",
            "instruction": "push r14"
          },
          {
            "addr": "140e08bda",
            "instruction": "push r13"
          },
          {
            "addr": "140e08bdc",
            "instruction": "push r12"
          },
          {
            "addr": "140e08bde",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08bdf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08be0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08be1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08be5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08bec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08bf0",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e08bf5",
            "instruction": "nop"
          },
          {
            "addr": "140e08bf6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08bfa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08bfb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08bfc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08bfd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08bff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08c01",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08c03",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08c05",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08c06",
            "instruction": "retn"
          },
          {
            "addr": "140e08c10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08C10"
          },
          {
            "addr": "140e08c15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08c16",
            "instruction": "push r15"
          },
          {
            "addr": "140e08c18",
            "instruction": "push r14"
          },
          {
            "addr": "140e08c1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08c1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08c1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08c1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08c20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08c21",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08c25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08c2c",
            "instruction": "lea rcx, [rbp+0B0h+var_D8]"
          },
          {
            "addr": "140e08c30",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08c35",
            "instruction": "nop"
          },
          {
            "addr": "140e08c36",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08c3a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08c3b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08c3c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08c3d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08c3f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08c41",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08c43",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08c45",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08c46",
            "instruction": "retn"
          },
          {
            "addr": "140e08c50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08C50"
          },
          {
            "addr": "140e08c55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08c56",
            "instruction": "push r15"
          },
          {
            "addr": "140e08c58",
            "instruction": "push r14"
          },
          {
            "addr": "140e08c5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08c5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08c5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08c5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08c60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08c61",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08c65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08c6c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08c70",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e08c75",
            "instruction": "nop"
          },
          {
            "addr": "140e08c76",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08c7a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08c7b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08c7c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08c7d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08c7f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08c81",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08c83",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08c85",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08c86",
            "instruction": "retn"
          },
          {
            "addr": "140e08c90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08C90"
          },
          {
            "addr": "140e08c95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08c96",
            "instruction": "push r15"
          },
          {
            "addr": "140e08c98",
            "instruction": "push r14"
          },
          {
            "addr": "140e08c9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08c9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08c9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08c9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08ca0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08ca1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08ca5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08cac",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e08cb0",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e08cb5",
            "instruction": "nop"
          },
          {
            "addr": "140e08cb6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08cba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08cbb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08cbc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08cbd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08cbf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08cc1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08cc3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08cc5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08cc6",
            "instruction": "retn"
          },
          {
            "addr": "140e08cd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08CD0"
          },
          {
            "addr": "140e08cd5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08cd6",
            "instruction": "push r15"
          },
          {
            "addr": "140e08cd8",
            "instruction": "push r14"
          },
          {
            "addr": "140e08cda",
            "instruction": "push r13"
          },
          {
            "addr": "140e08cdc",
            "instruction": "push r12"
          },
          {
            "addr": "140e08cde",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08cdf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08ce0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08ce1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08ce5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08cec",
            "instruction": "lea rcx, [rbp+0B0h+var_D8]"
          },
          {
            "addr": "140e08cf0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08cf5",
            "instruction": "nop"
          },
          {
            "addr": "140e08cf6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08cfa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08cfb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08cfc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08cfd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08cff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08d01",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08d03",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08d05",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08d06",
            "instruction": "retn"
          },
          {
            "addr": "140e08d10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08D10"
          },
          {
            "addr": "140e08d15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08d16",
            "instruction": "push r15"
          },
          {
            "addr": "140e08d18",
            "instruction": "push r14"
          },
          {
            "addr": "140e08d1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08d1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08d1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08d1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08d20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08d21",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08d25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08d2c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08d30",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e08d35",
            "instruction": "nop"
          },
          {
            "addr": "140e08d36",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08d3a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08d3b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08d3c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08d3d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08d3f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08d41",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08d43",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08d45",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08d46",
            "instruction": "retn"
          },
          {
            "addr": "140e08d50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08D50"
          },
          {
            "addr": "140e08d55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08d56",
            "instruction": "push r15"
          },
          {
            "addr": "140e08d58",
            "instruction": "push r14"
          },
          {
            "addr": "140e08d5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08d5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08d5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08d5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08d60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08d61",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08d65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08d6c",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e08d70",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e08d75",
            "instruction": "nop"
          },
          {
            "addr": "140e08d76",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08d7a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08d7b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08d7c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08d7d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08d7f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08d81",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08d83",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08d85",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08d86",
            "instruction": "retn"
          },
          {
            "addr": "140e08d90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08D90"
          },
          {
            "addr": "140e08d95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08d96",
            "instruction": "push r15"
          },
          {
            "addr": "140e08d98",
            "instruction": "push r14"
          },
          {
            "addr": "140e08d9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08d9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08d9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08d9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08da0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08da1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08da5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08dac",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e08db0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08db5",
            "instruction": "nop"
          },
          {
            "addr": "140e08db6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08dba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08dbb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08dbc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08dbd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08dbf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08dc1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08dc3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08dc5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08dc6",
            "instruction": "retn"
          },
          {
            "addr": "140e08dd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08DD0"
          },
          {
            "addr": "140e08dd5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08dd6",
            "instruction": "push r15"
          },
          {
            "addr": "140e08dd8",
            "instruction": "push r14"
          },
          {
            "addr": "140e08dda",
            "instruction": "push r13"
          },
          {
            "addr": "140e08ddc",
            "instruction": "push r12"
          },
          {
            "addr": "140e08dde",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08ddf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08de0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08de1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08de5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08dec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08df0",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e08df5",
            "instruction": "nop"
          },
          {
            "addr": "140e08df6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08dfa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08dfb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08dfc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08dfd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08dff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08e01",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08e03",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08e05",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08e06",
            "instruction": "retn"
          },
          {
            "addr": "140e08e10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08E10"
          },
          {
            "addr": "140e08e15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08e16",
            "instruction": "push r15"
          },
          {
            "addr": "140e08e18",
            "instruction": "push r14"
          },
          {
            "addr": "140e08e1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08e1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08e1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08e1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08e20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08e21",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08e25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08e2c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08e30",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08e35",
            "instruction": "nop"
          },
          {
            "addr": "140e08e36",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08e3a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08e3b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08e3c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08e3d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08e3f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08e41",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08e43",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08e45",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08e46",
            "instruction": "retn"
          },
          {
            "addr": "140e08e50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08E50"
          },
          {
            "addr": "140e08e55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08e56",
            "instruction": "push r15"
          },
          {
            "addr": "140e08e58",
            "instruction": "push r14"
          },
          {
            "addr": "140e08e5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08e5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08e5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08e5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08e60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08e61",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08e65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08e6c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08e70",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08e75",
            "instruction": "nop"
          },
          {
            "addr": "140e08e76",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08e7a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08e7b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08e7c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08e7d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08e7f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08e81",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08e83",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08e85",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08e86",
            "instruction": "retn"
          },
          {
            "addr": "140e08e90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08E90"
          },
          {
            "addr": "140e08e95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08e96",
            "instruction": "push r15"
          },
          {
            "addr": "140e08e98",
            "instruction": "push r14"
          },
          {
            "addr": "140e08e9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08e9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08e9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08e9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08ea0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08ea1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08ea5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08eac",
            "instruction": "lea rcx, [rbp+0B0h+var_D8]"
          },
          {
            "addr": "140e08eb0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08eb5",
            "instruction": "nop"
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
            "name": "var_108",
            "offset": "0x28",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F8",
            "offset": "0x38",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x40",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x48",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x50",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x58",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x90",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_90",
            "offset": "0xa0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0xb0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_70",
            "offset": "0xc0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_60",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xe0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_48",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x138",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x148",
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
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 1500
      }
    },
    {
      "addr": "0x140E07AC0",
      "asm": {
        "name": "sub_140E07AC0",
        "start_ea": "0x140e07ac0",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e08eb6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08eba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08ebb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08ebc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08ebd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08ebf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08ec1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08ec3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08ec5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08ec6",
            "instruction": "retn"
          },
          {
            "addr": "140e08ed0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08ED0"
          },
          {
            "addr": "140e08ed5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08ed6",
            "instruction": "push r15"
          },
          {
            "addr": "140e08ed8",
            "instruction": "push r14"
          },
          {
            "addr": "140e08eda",
            "instruction": "push r13"
          },
          {
            "addr": "140e08edc",
            "instruction": "push r12"
          },
          {
            "addr": "140e08ede",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08edf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08ee0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08ee1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08ee5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08eec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08ef0",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e08ef5",
            "instruction": "nop"
          },
          {
            "addr": "140e08ef6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08efa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08efb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08efc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08efd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08eff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08f01",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08f03",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08f05",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08f06",
            "instruction": "retn"
          },
          {
            "addr": "140e08f10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08F10"
          },
          {
            "addr": "140e08f15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08f16",
            "instruction": "push r15"
          },
          {
            "addr": "140e08f18",
            "instruction": "push r14"
          },
          {
            "addr": "140e08f1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08f1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08f1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08f1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08f20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08f21",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08f25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08f2c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08f30",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08f35",
            "instruction": "nop"
          },
          {
            "addr": "140e08f36",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08f3a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08f3b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08f3c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08f3d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08f3f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08f41",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08f43",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08f45",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08f46",
            "instruction": "retn"
          },
          {
            "addr": "140e08f50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08F50"
          },
          {
            "addr": "140e08f55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08f56",
            "instruction": "push r15"
          },
          {
            "addr": "140e08f58",
            "instruction": "push r14"
          },
          {
            "addr": "140e08f5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08f5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08f5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08f5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08f60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08f61",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08f65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08f6c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08f70",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08f75",
            "instruction": "nop"
          },
          {
            "addr": "140e08f76",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08f7a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08f7b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08f7c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08f7d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08f7f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08f81",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08f83",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08f85",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08f86",
            "instruction": "retn"
          },
          {
            "addr": "140e08f90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08F90"
          },
          {
            "addr": "140e08f95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08f96",
            "instruction": "push r15"
          },
          {
            "addr": "140e08f98",
            "instruction": "push r14"
          },
          {
            "addr": "140e08f9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e08f9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e08f9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08f9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08fa0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08fa1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08fa5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08fac",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08fb0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08fb5",
            "instruction": "nop"
          },
          {
            "addr": "140e08fb6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08fba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08fbb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08fbc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08fbd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08fbf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e08fc1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e08fc3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e08fc5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e08fc6",
            "instruction": "retn"
          },
          {
            "addr": "140e08fd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E08FD0"
          },
          {
            "addr": "140e08fd5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e08fd6",
            "instruction": "push r15"
          },
          {
            "addr": "140e08fd8",
            "instruction": "push r14"
          },
          {
            "addr": "140e08fda",
            "instruction": "push r13"
          },
          {
            "addr": "140e08fdc",
            "instruction": "push r12"
          },
          {
            "addr": "140e08fde",
            "instruction": "push rsi"
          },
          {
            "addr": "140e08fdf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e08fe0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e08fe1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e08fe5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e08fec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e08ff0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e08ff5",
            "instruction": "nop"
          },
          {
            "addr": "140e08ff6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e08ffa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e08ffb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e08ffc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e08ffd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e08fff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09001",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09003",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09005",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09006",
            "instruction": "retn"
          },
          {
            "addr": "140e09010",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09010"
          },
          {
            "addr": "140e09015",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09016",
            "instruction": "push r15"
          },
          {
            "addr": "140e09018",
            "instruction": "push r14"
          },
          {
            "addr": "140e0901a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0901c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0901e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0901f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09020",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09021",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09025",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0902c",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e09030",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09035",
            "instruction": "nop"
          },
          {
            "addr": "140e09036",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0903a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0903b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0903c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0903d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0903f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09041",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09043",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09045",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09046",
            "instruction": "retn"
          },
          {
            "addr": "140e09050",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09050"
          },
          {
            "addr": "140e09055",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09056",
            "instruction": "push r15"
          },
          {
            "addr": "140e09058",
            "instruction": "push r14"
          },
          {
            "addr": "140e0905a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0905c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0905e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0905f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09060",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09061",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09065",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0906c",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e09070",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09075",
            "instruction": "nop"
          },
          {
            "addr": "140e09076",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0907a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0907b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0907c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0907d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0907f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09081",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09083",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09085",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09086",
            "instruction": "retn"
          },
          {
            "addr": "140e09090",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09090"
          },
          {
            "addr": "140e09095",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09096",
            "instruction": "push r15"
          },
          {
            "addr": "140e09098",
            "instruction": "push r14"
          },
          {
            "addr": "140e0909a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0909c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0909e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0909f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e090a0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e090a1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e090a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e090ac",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e090b0",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e090b5",
            "instruction": "nop"
          },
          {
            "addr": "140e090b6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e090ba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e090bb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e090bc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e090bd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e090bf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e090c1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e090c3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e090c5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e090c6",
            "instruction": "retn"
          },
          {
            "addr": "140e090d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E090D0"
          },
          {
            "addr": "140e090d5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e090d6",
            "instruction": "push r15"
          },
          {
            "addr": "140e090d8",
            "instruction": "push r14"
          },
          {
            "addr": "140e090da",
            "instruction": "push r13"
          },
          {
            "addr": "140e090dc",
            "instruction": "push r12"
          },
          {
            "addr": "140e090de",
            "instruction": "push rsi"
          },
          {
            "addr": "140e090df",
            "instruction": "push rdi"
          },
          {
            "addr": "140e090e0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e090e1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e090e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e090ec",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e090f0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e090f5",
            "instruction": "nop"
          },
          {
            "addr": "140e090f6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e090fa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e090fb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e090fc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e090fd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e090ff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09101",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09103",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09105",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09106",
            "instruction": "retn"
          },
          {
            "addr": "140e09110",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09110"
          },
          {
            "addr": "140e09115",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09116",
            "instruction": "push r15"
          },
          {
            "addr": "140e09118",
            "instruction": "push r14"
          },
          {
            "addr": "140e0911a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0911c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0911e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0911f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09120",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09121",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09125",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0912c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09130",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e09135",
            "instruction": "nop"
          },
          {
            "addr": "140e09136",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0913a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0913b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0913c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0913d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0913f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09141",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09143",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09145",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09146",
            "instruction": "retn"
          },
          {
            "addr": "140e09150",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09150"
          },
          {
            "addr": "140e09155",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09156",
            "instruction": "push r15"
          },
          {
            "addr": "140e09158",
            "instruction": "push r14"
          },
          {
            "addr": "140e0915a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0915c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0915e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0915f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09160",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09161",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09165",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0916c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09170",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09175",
            "instruction": "nop"
          },
          {
            "addr": "140e09176",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0917a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0917b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0917c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0917d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0917f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09181",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09183",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09185",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09186",
            "instruction": "retn"
          },
          {
            "addr": "140e09190",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09190"
          },
          {
            "addr": "140e09195",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09196",
            "instruction": "push r15"
          },
          {
            "addr": "140e09198",
            "instruction": "push r14"
          },
          {
            "addr": "140e0919a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0919c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0919e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0919f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e091a0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e091a1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e091a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e091ac",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e091b0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e091b5",
            "instruction": "nop"
          },
          {
            "addr": "140e091b6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e091ba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e091bb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e091bc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e091bd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e091bf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e091c1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e091c3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e091c5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e091c6",
            "instruction": "retn"
          },
          {
            "addr": "140e091d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E091D0"
          },
          {
            "addr": "140e091d5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e091d6",
            "instruction": "push r15"
          },
          {
            "addr": "140e091d8",
            "instruction": "push r14"
          },
          {
            "addr": "140e091da",
            "instruction": "push r13"
          },
          {
            "addr": "140e091dc",
            "instruction": "push r12"
          },
          {
            "addr": "140e091de",
            "instruction": "push rsi"
          },
          {
            "addr": "140e091df",
            "instruction": "push rdi"
          },
          {
            "addr": "140e091e0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e091e1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e091e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e091ec",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e091f0",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e091f5",
            "instruction": "nop"
          },
          {
            "addr": "140e091f6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e091fa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e091fb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e091fc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e091fd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e091ff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09201",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09203",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09205",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09206",
            "instruction": "retn"
          },
          {
            "addr": "140e09210",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09210"
          },
          {
            "addr": "140e09215",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09216",
            "instruction": "push r15"
          },
          {
            "addr": "140e09218",
            "instruction": "push r14"
          },
          {
            "addr": "140e0921a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0921c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0921e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0921f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09220",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09221",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09225",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0922c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09230",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09235",
            "instruction": "nop"
          },
          {
            "addr": "140e09236",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0923a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0923b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0923c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0923d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0923f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09241",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09243",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09245",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09246",
            "instruction": "retn"
          },
          {
            "addr": "140e09250",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09250"
          },
          {
            "addr": "140e09255",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09256",
            "instruction": "push r15"
          },
          {
            "addr": "140e09258",
            "instruction": "push r14"
          },
          {
            "addr": "140e0925a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0925c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0925e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0925f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09260",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09261",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09265",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0926c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09270",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09275",
            "instruction": "nop"
          },
          {
            "addr": "140e09276",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0927a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0927b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0927c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0927d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0927f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09281",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09283",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09285",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09286",
            "instruction": "retn"
          },
          {
            "addr": "140e09290",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09290"
          },
          {
            "addr": "140e09295",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09296",
            "instruction": "push r15"
          },
          {
            "addr": "140e09298",
            "instruction": "push r14"
          },
          {
            "addr": "140e0929a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0929c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0929e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0929f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e092a0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e092a1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e092a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e092ac",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e092b0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e092b5",
            "instruction": "nop"
          },
          {
            "addr": "140e092b6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e092ba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e092bb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e092bc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e092bd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e092bf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e092c1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e092c3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e092c5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e092c6",
            "instruction": "retn"
          },
          {
            "addr": "140e092d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E092D0"
          },
          {
            "addr": "140e092d5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e092d6",
            "instruction": "push r15"
          },
          {
            "addr": "140e092d8",
            "instruction": "push r14"
          },
          {
            "addr": "140e092da",
            "instruction": "push r13"
          },
          {
            "addr": "140e092dc",
            "instruction": "push r12"
          },
          {
            "addr": "140e092de",
            "instruction": "push rsi"
          },
          {
            "addr": "140e092df",
            "instruction": "push rdi"
          },
          {
            "addr": "140e092e0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e092e1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e092e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e092ec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e092f0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e092f5",
            "instruction": "nop"
          },
          {
            "addr": "140e092f6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e092fa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e092fb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e092fc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e092fd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e092ff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09301",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09303",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09305",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09306",
            "instruction": "retn"
          },
          {
            "addr": "140e09310",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09310"
          },
          {
            "addr": "140e09315",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09316",
            "instruction": "push r15"
          },
          {
            "addr": "140e09318",
            "instruction": "push r14"
          },
          {
            "addr": "140e0931a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0931c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0931e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0931f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09320",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09321",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09325",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0932c",
            "instruction": "lea rcx, [rbp+0B0h+var_108]"
          },
          {
            "addr": "140e09330",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09335",
            "instruction": "nop"
          },
          {
            "addr": "140e09336",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0933a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0933b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0933c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0933d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0933f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09341",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09343",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09345",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09346",
            "instruction": "retn"
          },
          {
            "addr": "140e09350",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09350"
          },
          {
            "addr": "140e09355",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09356",
            "instruction": "push r15"
          },
          {
            "addr": "140e09358",
            "instruction": "push r14"
          },
          {
            "addr": "140e0935a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0935c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0935e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0935f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09360",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09361",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09365",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0936c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09370",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09375",
            "instruction": "nop"
          },
          {
            "addr": "140e09376",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0937a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0937b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0937c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0937d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0937f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09381",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09383",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09385",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09386",
            "instruction": "retn"
          },
          {
            "addr": "140e09390",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09390"
          },
          {
            "addr": "140e09395",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09396",
            "instruction": "push r15"
          },
          {
            "addr": "140e09398",
            "instruction": "push r14"
          },
          {
            "addr": "140e0939a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0939c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0939e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0939f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e093a0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e093a1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e093a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e093ac",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e093b0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e093b5",
            "instruction": "nop"
          },
          {
            "addr": "140e093b6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e093ba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e093bb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e093bc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e093bd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e093bf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e093c1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e093c3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e093c5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e093c6",
            "instruction": "retn"
          },
          {
            "addr": "140e093d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E093D0"
          },
          {
            "addr": "140e093d5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e093d6",
            "instruction": "push r15"
          },
          {
            "addr": "140e093d8",
            "instruction": "push r14"
          },
          {
            "addr": "140e093da",
            "instruction": "push r13"
          },
          {
            "addr": "140e093dc",
            "instruction": "push r12"
          },
          {
            "addr": "140e093de",
            "instruction": "push rsi"
          },
          {
            "addr": "140e093df",
            "instruction": "push rdi"
          },
          {
            "addr": "140e093e0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e093e1",
            "instruction": "sub rsp, 28h"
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
            "name": "var_108",
            "offset": "0x28",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F8",
            "offset": "0x38",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x40",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x48",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x50",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x58",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x90",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_90",
            "offset": "0xa0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0xb0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_70",
            "offset": "0xc0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_60",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xe0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_48",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x138",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x148",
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
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 2000
      }
    },
    {
      "addr": "0x140E07AC0",
      "asm": {
        "name": "sub_140E07AC0",
        "start_ea": "0x140e07ac0",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e093e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e093ec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e093f0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e093f5",
            "instruction": "nop"
          },
          {
            "addr": "140e093f6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e093fa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e093fb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e093fc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e093fd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e093ff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09401",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09403",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09405",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09406",
            "instruction": "retn"
          },
          {
            "addr": "140e09410",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09410"
          },
          {
            "addr": "140e09415",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09416",
            "instruction": "push r15"
          },
          {
            "addr": "140e09418",
            "instruction": "push r14"
          },
          {
            "addr": "140e0941a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0941c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0941e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0941f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09420",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09421",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09425",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0942c",
            "instruction": "lea rcx, [rbp+0B0h+var_D8]"
          },
          {
            "addr": "140e09430",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09435",
            "instruction": "nop"
          },
          {
            "addr": "140e09436",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0943a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0943b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0943c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0943d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0943f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09441",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09443",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09445",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09446",
            "instruction": "retn"
          },
          {
            "addr": "140e09450",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09450"
          },
          {
            "addr": "140e09455",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09456",
            "instruction": "push r15"
          },
          {
            "addr": "140e09458",
            "instruction": "push r14"
          },
          {
            "addr": "140e0945a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0945c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0945e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0945f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09460",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09461",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09465",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0946c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09470",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e09475",
            "instruction": "nop"
          },
          {
            "addr": "140e09476",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0947a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0947b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0947c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0947d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0947f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09481",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09483",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09485",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09486",
            "instruction": "retn"
          },
          {
            "addr": "140e09490",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09490"
          },
          {
            "addr": "140e09495",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09496",
            "instruction": "push r15"
          },
          {
            "addr": "140e09498",
            "instruction": "push r14"
          },
          {
            "addr": "140e0949a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0949c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0949e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0949f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e094a0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e094a1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e094a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e094ac",
            "instruction": "lea rcx, [rbp+0B0h+var_60]"
          },
          {
            "addr": "140e094b0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e094b5",
            "instruction": "nop"
          },
          {
            "addr": "140e094b6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e094ba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e094bb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e094bc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e094bd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e094bf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e094c1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e094c3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e094c5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e094c6",
            "instruction": "retn"
          },
          {
            "addr": "140e094d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E094D0"
          },
          {
            "addr": "140e094d5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e094d6",
            "instruction": "push r15"
          },
          {
            "addr": "140e094d8",
            "instruction": "push r14"
          },
          {
            "addr": "140e094da",
            "instruction": "push r13"
          },
          {
            "addr": "140e094dc",
            "instruction": "push r12"
          },
          {
            "addr": "140e094de",
            "instruction": "push rsi"
          },
          {
            "addr": "140e094df",
            "instruction": "push rdi"
          },
          {
            "addr": "140e094e0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e094e1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e094e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e094ec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e094f0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e094f5",
            "instruction": "nop"
          },
          {
            "addr": "140e094f6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e094fa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e094fb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e094fc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e094fd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e094ff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09501",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09503",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09505",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09506",
            "instruction": "retn"
          },
          {
            "addr": "140e09510",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09510"
          },
          {
            "addr": "140e09515",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09516",
            "instruction": "push r15"
          },
          {
            "addr": "140e09518",
            "instruction": "push r14"
          },
          {
            "addr": "140e0951a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0951c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0951e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0951f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09520",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09521",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09525",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0952c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09530",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09535",
            "instruction": "nop"
          },
          {
            "addr": "140e09536",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0953a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0953b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0953c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0953d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0953f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09541",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09543",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09545",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09546",
            "instruction": "retn"
          },
          {
            "addr": "140e09550",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09550"
          },
          {
            "addr": "140e09555",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09556",
            "instruction": "push r15"
          },
          {
            "addr": "140e09558",
            "instruction": "push r14"
          },
          {
            "addr": "140e0955a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0955c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0955e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0955f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09560",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09561",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09565",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0956c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09570",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09575",
            "instruction": "nop"
          },
          {
            "addr": "140e09576",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0957a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0957b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0957c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0957d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0957f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09581",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09583",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09585",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09586",
            "instruction": "retn"
          },
          {
            "addr": "140e09590",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09590"
          },
          {
            "addr": "140e09595",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09596",
            "instruction": "push r15"
          },
          {
            "addr": "140e09598",
            "instruction": "push r14"
          },
          {
            "addr": "140e0959a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0959c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0959e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0959f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e095a0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e095a1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e095a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e095ac",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e095b0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e095b5",
            "instruction": "nop"
          },
          {
            "addr": "140e095b6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e095ba",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e095bb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e095bc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e095bd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e095bf",
            "instruction": "pop r13"
          },
          {
            "addr": "140e095c1",
            "instruction": "pop r14"
          },
          {
            "addr": "140e095c3",
            "instruction": "pop r15"
          },
          {
            "addr": "140e095c5",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e095c6",
            "instruction": "retn"
          },
          {
            "addr": "140e095d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E095D0"
          },
          {
            "addr": "140e095d5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e095d6",
            "instruction": "push r15"
          },
          {
            "addr": "140e095d8",
            "instruction": "push r14"
          },
          {
            "addr": "140e095da",
            "instruction": "push r13"
          },
          {
            "addr": "140e095dc",
            "instruction": "push r12"
          },
          {
            "addr": "140e095de",
            "instruction": "push rsi"
          },
          {
            "addr": "140e095df",
            "instruction": "push rdi"
          },
          {
            "addr": "140e095e0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e095e1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e095e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e095ec",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e095f0",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e095f5",
            "instruction": "nop"
          },
          {
            "addr": "140e095f6",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e095fa",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e095fb",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e095fc",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e095fd",
            "instruction": "pop r12"
          },
          {
            "addr": "140e095ff",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09601",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09603",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09605",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09606",
            "instruction": "retn"
          },
          {
            "addr": "140e09610",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09610"
          },
          {
            "addr": "140e09615",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09616",
            "instruction": "push r15"
          },
          {
            "addr": "140e09618",
            "instruction": "push r14"
          },
          {
            "addr": "140e0961a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0961c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0961e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0961f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09620",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09621",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09625",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0962c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09630",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09635",
            "instruction": "nop"
          },
          {
            "addr": "140e09636",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0963a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0963b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0963c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0963d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0963f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09641",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09643",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09645",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09646",
            "instruction": "retn"
          },
          {
            "addr": "140e09650",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E09650"
          },
          {
            "addr": "140e09655",
            "instruction": "push rbp"
          },
          {
            "addr": "140e09656",
            "instruction": "push r15"
          },
          {
            "addr": "140e09658",
            "instruction": "push r14"
          },
          {
            "addr": "140e0965a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0965c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0965e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0965f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e09660",
            "instruction": "push rbx"
          },
          {
            "addr": "140e09661",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "140e09665",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0966c",
            "instruction": "lea rcx, [rbp+0B0h+var_C0]"
          },
          {
            "addr": "140e09670",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e09675",
            "instruction": "nop"
          },
          {
            "addr": "140e09676",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "140e0967a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0967b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0967c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0967d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0967f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e09681",
            "instruction": "pop r14"
          },
          {
            "addr": "140e09683",
            "instruction": "pop r15"
          },
          {
            "addr": "140e09685",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e09686",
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
            "name": "var_108",
            "offset": "0x28",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F8",
            "offset": "0x38",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x40",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x48",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x50",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D8",
            "offset": "0x58",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x60",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x90",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_90",
            "offset": "0xa0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0xb0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_70",
            "offset": "0xc0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_60",
            "offset": "0xd0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xe0",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_48",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x138",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x148",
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
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 254,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
