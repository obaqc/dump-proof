# LAN dispatcher assembly 0x1429A6370 offset 1440

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429a6370",
  "asm": {
    "name": "sub_1429A6370",
    "start_ea": "0x1429a6370",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429a7bfd",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7c02",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7c06",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7c07",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7c08",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7c09",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7c0b",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7c0d",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7c0f",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7c11",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7c12",
        "instruction": "retn"
      },
      {
        "addr": "1429a7c20",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7C20"
      },
      {
        "addr": "1429a7c25",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7c26",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7c28",
        "instruction": "push r14"
      },
      {
        "addr": "1429a7c2a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a7c2c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a7c2e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a7c2f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7c30",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7c31",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7c35",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7c3c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7c41",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a7c48",
        "instruction": "call sub_14296F730",
        "refs": [
          {
            "addr": "0x14296f730",
            "name": "sub_14296F730"
          }
        ]
      },
      {
        "addr": "1429a7c4d",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7c52",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7c56",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7c57",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7c58",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7c59",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7c5b",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7c5d",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7c5f",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7c61",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7c62",
        "instruction": "retn"
      },
      {
        "addr": "1429a7c70",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7C70"
      },
      {
        "addr": "1429a7c75",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7c76",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7c78",
        "instruction": "push r14"
      },
      {
        "addr": "1429a7c7a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a7c7c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a7c7e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a7c7f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7c80",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7c81",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7c85",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7c8c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7c91",
        "instruction": "lea rcx, [rbp+2C0h+var_168]"
      },
      {
        "addr": "1429a7c98",
        "instruction": "call sub_14299F2D0",
        "refs": [
          {
            "addr": "0x14299f2d0",
            "name": "sub_14299F2D0"
          }
        ]
      },
      {
        "addr": "1429a7c9d",
        "instruction": "lea rcx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a7ca4",
        "instruction": "call sub_14299F3A0",
        "refs": [
          {
            "addr": "0x14299f3a0",
            "name": "sub_14299F3A0"
          }
        ]
      },
      {
        "addr": "1429a7ca9",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7cae",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7cb2",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7cb3",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7cb4",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7cb5",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7cb7",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7cb9",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7cbb",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7cbd",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7cbe",
        "instruction": "retn"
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
  "instruction_count": 63,
  "total_instructions": 1503,
  "cursor": {
    "done": true
  }
}
```
