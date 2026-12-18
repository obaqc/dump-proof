# Assembly evidence

Windows Client 26.70.i64; session ab1c78d6.

```json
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
  "instruction_count": 100,
  "total_instructions": null,
  "cursor": {
    "next": 100
  }
}
```
