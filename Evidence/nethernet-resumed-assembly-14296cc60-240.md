# NetherNet resumed assembly-14296cc60-240

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x14296cc60",
  "asm": {
    "name": "sub_14296CC60",
    "start_ea": "0x14296cc60",
    "segment": ".text",
    "lines": [
      {
        "addr": "14296d014",
        "instruction": "nop"
      },
      {
        "addr": "14296d015",
        "instruction": "add rsp, 28h",
        "label": "loc_14296D015"
      },
      {
        "addr": "14296d019",
        "instruction": "pop rbx"
      },
      {
        "addr": "14296d01a",
        "instruction": "pop rdi"
      },
      {
        "addr": "14296d01b",
        "instruction": "pop rsi"
      },
      {
        "addr": "14296d01c",
        "instruction": "pop rbp"
      },
      {
        "addr": "14296d01d",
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
        "name": "var_E8",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x48",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x58",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "Src",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0xc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0xd0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_21",
        "offset": "0xef",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_20",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x118",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x128",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 7,
  "total_instructions": 247,
  "cursor": {
    "done": true
  }
}
```
