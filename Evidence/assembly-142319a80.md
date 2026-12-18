# Assembly evidence

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x142319A80",
  "asm": {
    "name": "sub_142319A80",
    "start_ea": "0x142319a80",
    "segment": ".text",
    "lines": [
      {
        "addr": "142319a80",
        "instruction": "push rbp",
        "label": "sub_142319A80"
      },
      {
        "addr": "142319a81",
        "instruction": "push rsi"
      },
      {
        "addr": "142319a82",
        "instruction": "push rdi"
      },
      {
        "addr": "142319a83",
        "instruction": "sub rsp, 50h"
      },
      {
        "addr": "142319a87",
        "instruction": "lea rbp, [rsp+50h]"
      },
      {
        "addr": "142319a8c",
        "instruction": "mov [rbp+10h+var_18], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142319a94",
        "instruction": "mov [rbp+10h+var_28], r8"
      },
      {
        "addr": "142319a98",
        "instruction": "mov qword ptr [rcx+10h], 3"
      },
      {
        "addr": "142319aa0",
        "instruction": "mov qword ptr [rcx+18h], 0Fh"
      },
      {
        "addr": "142319aa8",
        "instruction": "movups xmm0, cs:xmmword_150391BC0",
        "refs": [
          {
            "addr": "0x150391bc0",
            "name": "xmmword_150391BC0"
          }
        ]
      },
      {
        "addr": "142319aaf",
        "instruction": "movups xmmword ptr [rcx], xmm0"
      },
      {
        "addr": "142319ab2",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "142319ab5",
        "instruction": "movups xmmword ptr [rcx+20h], xmm0"
      },
      {
        "addr": "142319ab9",
        "instruction": "mov qword ptr [rcx+30h], 0"
      },
      {
        "addr": "142319ac1",
        "instruction": "mov qword ptr [rcx+38h], 0Fh"
      },
      {
        "addr": "142319ac9",
        "instruction": "lea rax, [rcx+40h]"
      },
      {
        "addr": "142319acd",
        "instruction": "movups xmmword ptr [rcx+40h], xmm0"
      },
      {
        "addr": "142319ad1",
        "instruction": "mov qword ptr [rcx+50h], 0"
      },
      {
        "addr": "142319ad9",
        "instruction": "mov qword ptr [rcx+58h], 0Fh"
      },
      {
        "addr": "142319ae1",
        "instruction": "movups xmmword ptr [rcx+60h], xmm0"
      },
      {
        "addr": "142319ae5",
        "instruction": "mov qword ptr [rcx+70h], 0"
      },
      {
        "addr": "142319aed",
        "instruction": "mov [rbp+10h+var_20], rcx"
      },
      {
        "addr": "142319af1",
        "instruction": "mov qword ptr [rcx+78h], 0Fh"
      },
      {
        "addr": "142319af9",
        "instruction": "mov [rbp+10h+Src], rdx"
      },
      {
        "addr": "142319afd",
        "instruction": "mov [rbp+10h+var_30], rax"
      },
      {
        "addr": "142319b01",
        "instruction": "cmp rax, rdx"
      },
      {
        "addr": "142319b04",
        "instruction": "jz short loc_142319B4C",
        "refs": [
          {
            "addr": "0x142319b4c",
            "name": "loc_142319B4C"
          }
        ]
      },
      {
        "addr": "142319b06",
        "instruction": "mov rax, [rbp+10h+Src]"
      },
      {
        "addr": "142319b0a",
        "instruction": "mov rsi, [rax+10h]"
      },
      {
        "addr": "142319b0e",
        "instruction": "cmp qword ptr [rax+18h], 10h"
      },
      {
        "addr": "142319b13",
        "instruction": "mov r9, rax"
      },
      {
        "addr": "142319b16",
        "instruction": "jb short loc_142319B1B",
        "refs": [
          {
            "addr": "0x142319b1b",
            "name": "loc_142319B1B"
          }
        ]
      },
      {
        "addr": "142319b18",
        "instruction": "mov r9, [rax]"
      },
      {
        "addr": "142319b1b",
        "instruction": "cmp rsi, 0Fh",
        "label": "loc_142319B1B"
      },
      {
        "addr": "142319b1f",
        "instruction": "jbe short loc_142319B30",
        "refs": [
          {
            "addr": "0x142319b30",
            "name": "loc_142319B30"
          }
        ]
      },
      {
        "addr": "142319b21",
        "instruction": "mov rcx, [rbp+10h+var_30]",
        "label": "loc_142319B21"
      },
      {
        "addr": "142319b25",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "142319b28",
        "instruction": "call sub_1408D3000",
        "refs": [
          {
            "addr": "0x1408d3000",
            "name": "sub_1408D3000"
          }
        ]
      },
      {
        "addr": "142319b2d",
        "instruction": "nop"
      },
      {
        "addr": "142319b2e",
        "instruction": "jmp short loc_142319B4C",
        "label": "loc_142319B2E",
        "refs": [
          {
            "addr": "0x142319b4c",
            "name": "loc_142319B4C"
          }
        ]
      },
      {
        "addr": "142319b30",
        "instruction": "mov rdi, [rbp+10h+var_20]",
        "label": "loc_142319B30"
      },
      {
        "addr": "142319b34",
        "instruction": "mov [rdi+50h], rsi"
      },
      {
        "addr": "142319b38",
        "instruction": "mov rcx, [rbp+10h+var_30]; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142319b3c",
        "instruction": "mov rdx, r9; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142319b3f",
        "instruction": "mov r8, rsi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142319b42",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "142319b47",
        "instruction": "mov byte ptr [rdi+rsi+40h], 0"
      },
      {
        "addr": "142319b4c",
        "instruction": "mov rax, [rbp+10h+var_20]",
        "label": "loc_142319B4C"
      },
      {
        "addr": "142319b50",
        "instruction": "lea rsi, [rax+60h]"
      },
      {
        "addr": "142319b54",
        "instruction": "cmp rsi, [rbp+10h+var_28]"
      },
      {
        "addr": "142319b58",
        "instruction": "jz short loc_142319BAA",
        "refs": [
          {
            "addr": "0x142319baa",
            "name": "loc_142319BAA"
          }
        ]
      },
      {
        "addr": "142319b5a",
        "instruction": "mov rax, [rbp+10h+var_28]"
      },
      {
        "addr": "142319b5e",
        "instruction": "mov rdi, [rax+10h]"
      },
      {
        "addr": "142319b62",
        "instruction": "cmp qword ptr [rax+18h], 10h"
      },
      {
        "addr": "142319b67",
        "instruction": "mov r9, rax"
      },
      {
        "addr": "142319b6a",
        "instruction": "jb short loc_142319B6F",
        "refs": [
          {
            "addr": "0x142319b6f",
            "name": "loc_142319B6F"
          }
        ]
      },
      {
        "addr": "142319b6c",
        "instruction": "mov r9, [rax]"
      },
      {
        "addr": "142319b6f",
        "instruction": "mov rcx, [rbp+10h+var_20]",
        "label": "loc_142319B6F"
      },
      {
        "addr": "142319b73",
        "instruction": "mov rax, [rcx+78h]"
      },
      {
        "addr": "142319b77",
        "instruction": "cmp rdi, rax"
      },
      {
        "addr": "142319b7a",
        "instruction": "jbe short loc_142319B8A",
        "refs": [
          {
            "addr": "0x142319b8a",
            "name": "loc_142319B8A"
          }
        ]
      },
      {
        "addr": "142319b7c",
        "instruction": "mov rcx, rsi",
        "label": "loc_142319B7C"
      },
      {
        "addr": "142319b7f",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "142319b82",
        "instruction": "call sub_1408D3000",
        "refs": [
          {
            "addr": "0x1408d3000",
            "name": "sub_1408D3000"
          }
        ]
      },
      {
        "addr": "142319b87",
        "instruction": "nop"
      },
      {
        "addr": "142319b88",
        "instruction": "jmp short loc_142319BAA",
        "label": "loc_142319B88",
        "refs": [
          {
            "addr": "0x142319baa",
            "name": "loc_142319BAA"
          }
        ]
      },
      {
        "addr": "142319b8a",
        "instruction": "cmp rax, 10h",
        "label": "loc_142319B8A"
      },
      {
        "addr": "142319b8e",
        "instruction": "jb short loc_142319B94",
        "refs": [
          {
            "addr": "0x142319b94",
            "name": "loc_142319B94"
          }
        ]
      },
      {
        "addr": "142319b90",
        "instruction": "mov rsi, [rcx+60h]"
      },
      {
        "addr": "142319b94",
        "instruction": "mov [rcx+70h], rdi",
        "label": "loc_142319B94"
      },
      {
        "addr": "142319b98",
        "instruction": "mov rcx, rsi; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142319b9b",
        "instruction": "mov rdx, r9; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142319b9e",
        "instruction": "mov r8, rdi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142319ba1",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "142319ba6",
        "instruction": "mov byte ptr [rsi+rdi], 0"
      },
      {
        "addr": "142319baa",
        "instruction": "mov rcx, [rbp+10h+var_20]",
        "label": "loc_142319BAA"
      },
      {
        "addr": "142319bae",
        "instruction": "cmp qword ptr [rcx+38h], 15h"
      },
      {
        "addr": "142319bb3",
        "instruction": "jnb short loc_142319BCD",
        "refs": [
          {
            "addr": "0x142319bcd",
            "name": "loc_142319BCD"
          }
        ]
      },
      {
        "addr": "142319bb5",
        "instruction": "add rcx, 20h ; ' '",
        "label": "loc_142319BB5"
      },
      {
        "addr": "142319bb9",
        "instruction": "lea r9, aSignalingWebrt; \"Signaling_WebRtc_v1_0\"",
        "refs": [
          {
            "addr": "0x150b414e9",
            "name": "aSignalingWebrt",
            "string": "Signaling_WebRtc_v1_0"
          }
        ]
      },
      {
        "addr": "142319bc0",
        "instruction": "mov edx, 15h"
      },
      {
        "addr": "142319bc5",
        "instruction": "call sub_1408D3000",
        "refs": [
          {
            "addr": "0x1408d3000",
            "name": "sub_1408D3000"
          }
        ]
      },
      {
        "addr": "142319bca",
        "instruction": "nop"
      },
      {
        "addr": "142319bcb",
        "instruction": "jmp short loc_142319BF5",
        "label": "loc_142319BCB",
        "refs": [
          {
            "addr": "0x142319bf5",
            "name": "loc_142319BF5"
          }
        ]
      },
      {
        "addr": "142319bcd",
        "instruction": "mov rax, [rcx+20h]",
        "label": "loc_142319BCD"
      },
      {
        "addr": "142319bd1",
        "instruction": "mov qword ptr [rcx+30h], 15h"
      },
      {
        "addr": "142319bd9",
        "instruction": "movups xmm0, xmmword ptr cs:aSignalingWebrt; \"Signaling_WebRtc_v1_0\"",
        "refs": [
          {
            "addr": "0x150b414e9",
            "name": "aSignalingWebrt",
            "string": "Signaling_WebRtc_v1_0"
          }
        ]
      },
      {
        "addr": "142319be0",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "142319be3",
        "instruction": "mov rcx, 305F31765F637452h"
      },
      {
        "addr": "142319bed",
        "instruction": "mov [rax+0Dh], rcx"
      },
      {
        "addr": "142319bf1",
        "instruction": "mov byte ptr [rax+15h], 0"
      },
      {
        "addr": "142319bf5",
        "instruction": "mov rdi, [rbp+10h+Src]",
        "label": "loc_142319BF5"
      },
      {
        "addr": "142319bf9",
        "instruction": "mov rax, [rdi+18h]"
      },
      {
        "addr": "142319bfd",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142319c01",
        "instruction": "mov rsi, [rbp+10h+var_20]"
      },
      {
        "addr": "142319c05",
        "instruction": "jb short loc_142319C37",
        "refs": [
          {
            "addr": "0x142319c37",
            "name": "loc_142319C37"
          }
        ]
      },
      {
        "addr": "142319c07",
        "instruction": "mov rcx, [rdi]"
      },
      {
        "addr": "142319c0a",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142319c0e",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142319c15",
        "instruction": "jb short loc_142319C32",
        "refs": [
          {
            "addr": "0x142319c32",
            "name": "loc_142319C32"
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
        "name": "Src",
        "offset": "0x28",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_30",
        "offset": "0x30",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_28",
        "offset": "0x38",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_20",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_18",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x68",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x78",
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
        "type": "size_t *"
      },
      {
        "name": "arg2",
        "type": "size_t *"
      }
    ]
  },
  "instruction_count": 100,
  "total_instructions": null,
  "cursor": {
    "next": 100
  }
}
```
