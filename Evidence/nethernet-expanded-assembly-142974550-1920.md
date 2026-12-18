# NetherNet assembly 0x142974550 offset 1920

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 24; declared 24.

```json
{
  "addr": "0x142974550",
  "asm": {
    "name": "sub_142974550",
    "start_ea": "0x142974550",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429765fd",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142976602",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976606",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976607",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976608",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976609",
        "instruction": "pop r12"
      },
      {
        "addr": "14297660b",
        "instruction": "pop r13"
      },
      {
        "addr": "14297660d",
        "instruction": "pop r14"
      },
      {
        "addr": "14297660f",
        "instruction": "pop r15"
      },
      {
        "addr": "142976611",
        "instruction": "pop rbp"
      },
      {
        "addr": "142976612",
        "instruction": "retn"
      },
      {
        "addr": "142976620",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976620"
      },
      {
        "addr": "142976625",
        "instruction": "push rbp"
      },
      {
        "addr": "142976626",
        "instruction": "push r15"
      },
      {
        "addr": "142976628",
        "instruction": "push r14"
      },
      {
        "addr": "14297662a",
        "instruction": "push r13"
      },
      {
        "addr": "14297662c",
        "instruction": "push r12"
      },
      {
        "addr": "14297662e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297662f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976630",
        "instruction": "push rbx"
      },
      {
        "addr": "142976631",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976635",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297663c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976641",
        "instruction": "call __std_terminate",
        "refs": [
          {
            "addr": "0x1500cbed0",
            "name": "__std_terminate"
          }
        ]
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
        "name": "var_3F8",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3F0",
        "offset": "0x88",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_3E8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3E0",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D0",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3C8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xc0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_380",
        "offset": "0xf8",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_270",
        "offset": "0x208",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_26C",
        "offset": "0x20c",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_266",
        "offset": "0x212",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_250",
        "offset": "0x228",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_248",
        "offset": "0x230",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_240",
        "offset": "0x238",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_238",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_230",
        "offset": "0x248",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_228",
        "offset": "0x250",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_220",
        "offset": "0x258",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x268",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0x278",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x280",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1D8",
        "offset": "0x2a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1B8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x2d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x2d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x338",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_130",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x370",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x390",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x398",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x3a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x3c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x3d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x3f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x400",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x408",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x410",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x420",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x428",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x478",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x480",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x490",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD *"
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
  "instruction_count": 24,
  "total_instructions": 1944,
  "cursor": {
    "done": true
  }
}
```
