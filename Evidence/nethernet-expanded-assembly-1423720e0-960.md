# NetherNet assembly 0x1423720E0 offset 960

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 26; declared 26.

```json
{
  "addr": "0x1423720E0",
  "asm": {
    "name": "sub_1423720E0",
    "start_ea": "0x1423720e0",
    "segment": ".text",
    "lines": [
      {
        "addr": "142372fe5",
        "instruction": "push rbp"
      },
      {
        "addr": "142372fe6",
        "instruction": "push r15"
      },
      {
        "addr": "142372fe8",
        "instruction": "push r14"
      },
      {
        "addr": "142372fea",
        "instruction": "push r13"
      },
      {
        "addr": "142372fec",
        "instruction": "push r12"
      },
      {
        "addr": "142372fee",
        "instruction": "push rsi"
      },
      {
        "addr": "142372fef",
        "instruction": "push rdi"
      },
      {
        "addr": "142372ff0",
        "instruction": "push rbx"
      },
      {
        "addr": "142372ff1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142372ff5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142372ffc",
        "instruction": "movaps [rsp+90h+var_60], xmm7"
      },
      {
        "addr": "142373001",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142373006",
        "instruction": "lea rcx, [rbp+1C0h+var_180]"
      },
      {
        "addr": "14237300a",
        "instruction": "call sub_1408AF1B0",
        "refs": [
          {
            "addr": "0x1408af1b0",
            "name": "sub_1408AF1B0"
          }
        ]
      },
      {
        "addr": "14237300f",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142373014",
        "instruction": "movaps xmm7, [rsp+90h+var_60]"
      },
      {
        "addr": "142373019",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "14237301d",
        "instruction": "pop rbx"
      },
      {
        "addr": "14237301e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14237301f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142373020",
        "instruction": "pop r12"
      },
      {
        "addr": "142373022",
        "instruction": "pop r13"
      },
      {
        "addr": "142373024",
        "instruction": "pop r14"
      },
      {
        "addr": "142373026",
        "instruction": "pop r15"
      },
      {
        "addr": "142373028",
        "instruction": "pop rbp"
      },
      {
        "addr": "142373029",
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
        "name": "var_218",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x98",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0xa8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0xc0",
        "size": "0x18",
        "type": "_BYTE[24]"
      },
      {
        "name": "var_1D0",
        "offset": "0xd8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x100",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x108",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_198",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x118",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_180",
        "offset": "0x128",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0x138",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_168",
        "offset": "0x140",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_160",
        "offset": "0x148",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0x150",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_150",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_140",
        "offset": "0x168",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_138",
        "offset": "0x170",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_130",
        "offset": "0x178",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x188",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_118",
        "offset": "0x190",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_100",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x1c8",
        "size": "0x18",
        "type": "_BYTE[24]"
      },
      {
        "name": "var_C8",
        "offset": "0x1e0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_98",
        "offset": "0x210",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x218",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x220",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_68",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x248",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x258",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x2a8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "_OWORD *",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "_OWORD *"
      },
      {
        "name": "arg2",
        "type": "_QWORD *"
      },
      {
        "name": "arg3",
        "type": "__int128 *"
      }
    ]
  },
  "instruction_count": 26,
  "total_instructions": 986,
  "cursor": {
    "done": true
  }
}
```
