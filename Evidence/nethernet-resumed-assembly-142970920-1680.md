# NetherNet assembly 0x142970920 offset 1680

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x142970920",
  "asm": {
    "name": "sub_142970920",
    "start_ea": "0x142970920",
    "segment": ".text",
    "lines": [
      {
        "addr": "142972626",
        "instruction": "pop r12"
      },
      {
        "addr": "142972628",
        "instruction": "pop r13"
      },
      {
        "addr": "14297262a",
        "instruction": "pop r14"
      },
      {
        "addr": "14297262c",
        "instruction": "pop r15"
      },
      {
        "addr": "14297262e",
        "instruction": "pop rbp"
      },
      {
        "addr": "14297262f",
        "instruction": "retn"
      },
      {
        "addr": "142972630",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972630"
      },
      {
        "addr": "142972635",
        "instruction": "push rbp"
      },
      {
        "addr": "142972636",
        "instruction": "push r15"
      },
      {
        "addr": "142972638",
        "instruction": "push r14"
      },
      {
        "addr": "14297263a",
        "instruction": "push r13"
      },
      {
        "addr": "14297263c",
        "instruction": "push r12"
      },
      {
        "addr": "14297263e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297263f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972640",
        "instruction": "push rbx"
      },
      {
        "addr": "142972641",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972645",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297264c",
        "instruction": "mov rcx, [rbp+370h+var_90]"
      },
      {
        "addr": "142972653",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142972658",
        "instruction": "mov rcx, [rbp+370h+var_78]"
      },
      {
        "addr": "14297265f",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142972664",
        "instruction": "mov edx, 100h"
      },
      {
        "addr": "142972669",
        "instruction": "mov rcx, [rbp+370h+var_50]"
      },
      {
        "addr": "142972670",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142972675",
        "instruction": "nop"
      },
      {
        "addr": "142972676",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "14297267a",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297267b",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297267c",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297267d",
        "instruction": "pop r12"
      },
      {
        "addr": "14297267f",
        "instruction": "pop r13"
      },
      {
        "addr": "142972681",
        "instruction": "pop r14"
      },
      {
        "addr": "142972683",
        "instruction": "pop r15"
      },
      {
        "addr": "142972685",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972686",
        "instruction": "retn"
      },
      {
        "addr": "142972690",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972690"
      },
      {
        "addr": "142972695",
        "instruction": "push rbp"
      },
      {
        "addr": "142972696",
        "instruction": "push r15"
      },
      {
        "addr": "142972698",
        "instruction": "push r14"
      },
      {
        "addr": "14297269a",
        "instruction": "push r13"
      },
      {
        "addr": "14297269c",
        "instruction": "push r12"
      },
      {
        "addr": "14297269e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297269f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429726a0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429726a1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429726a5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429726ac",
        "instruction": "lea rcx, [rbp+370h+var_260]"
      },
      {
        "addr": "1429726b3",
        "instruction": "call sub_14114B030",
        "refs": [
          {
            "addr": "0x14114b030",
            "name": "sub_14114B030"
          }
        ]
      },
      {
        "addr": "1429726b8",
        "instruction": "nop"
      },
      {
        "addr": "1429726b9",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429726bd",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429726be",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429726bf",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429726c0",
        "instruction": "pop r12"
      },
      {
        "addr": "1429726c2",
        "instruction": "pop r13"
      },
      {
        "addr": "1429726c4",
        "instruction": "pop r14"
      },
      {
        "addr": "1429726c6",
        "instruction": "pop r15"
      },
      {
        "addr": "1429726c8",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429726c9",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x88",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_3C8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3A0",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_368",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_360",
        "offset": "0xf8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_350",
        "offset": "0x108",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_348",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_340",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_338",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_330",
        "offset": "0x128",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_32F",
        "offset": "0x129",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_328",
        "offset": "0x130",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_320",
        "offset": "0x138",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_310",
        "offset": "0x148",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_300",
        "offset": "0x158",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F8",
        "offset": "0x160",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F0",
        "offset": "0x168",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2E8",
        "offset": "0x170",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E7",
        "offset": "0x171",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_2E0",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D0",
        "offset": "0x188",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0x198",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2B0",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2A0",
        "offset": "0x1b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_280",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_270",
        "offset": "0x1e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_268",
        "offset": "0x1f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_260",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_250",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_240",
        "offset": "0x218",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x238",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_210",
        "offset": "0x248",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0x268",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1A0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_198",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x2c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_180",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_160",
        "offset": "0x2f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0x300",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_148",
        "offset": "0x310",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Src",
        "offset": "0x320",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x330",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_110",
        "offset": "0x348",
        "size": "0x10",
        "type": "void *[2]"
      },
      {
        "name": "var_100",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x368",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x390",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x3b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_A0",
        "offset": "0x3b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3d0",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_80",
        "offset": "0x3d8",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_78",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x3e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_60",
        "offset": "0x3f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x408",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_42",
        "offset": "0x416",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_41",
        "offset": "0x417",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_40",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x458",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x460",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x470",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "unsigned __int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "__int128 *"
      },
      {
        "name": "arg2",
        "type": "__int128 *"
      },
      {
        "name": "arg3",
        "type": "_OWORD *"
      }
    ]
  },
  "instruction_count": 59,
  "total_instructions": 1739,
  "cursor": {
    "done": true
  }
}
```
