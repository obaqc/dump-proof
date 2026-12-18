# IDA assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64. Inspect cursor for completeness.

```json
{
  "addr": "0x146F0D860",
  "asm": {
    "name": "sub_146F0D860",
    "start_ea": "0x146f0d860",
    "segment": ".text",
    "lines": [
      {
        "addr": "146f0d860",
        "instruction": "push rsi",
        "label": "sub_146F0D860"
      },
      {
        "addr": "146f0d861",
        "instruction": "sub rsp, 0A0h"
      },
      {
        "addr": "146f0d868",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "146f0d86b",
        "instruction": "call sub_146F0F070",
        "refs": [
          {
            "addr": "0x146f0f070",
            "name": "sub_146F0F070"
          }
        ]
      },
      {
        "addr": "146f0d870",
        "instruction": "lea rcx, [rsi+18h]"
      },
      {
        "addr": "146f0d874",
        "instruction": "call sub_146FC2620",
        "refs": [
          {
            "addr": "0x146fc2620",
            "name": "sub_146FC2620"
          }
        ]
      },
      {
        "addr": "146f0d879",
        "instruction": "cmp dword ptr [rax+60h], 0D4C25870h"
      },
      {
        "addr": "146f0d880",
        "instruction": "jnz short loc_146F0D89C",
        "refs": [
          {
            "addr": "0x146f0d89c",
            "name": "loc_146F0D89C"
          }
        ]
      },
      {
        "addr": "146f0d882",
        "instruction": "mov rax, [rax+68h]"
      },
      {
        "addr": "146f0d886",
        "instruction": "test rax, rax"
      },
      {
        "addr": "146f0d889",
        "instruction": "jz short loc_146F0D89C",
        "refs": [
          {
            "addr": "0x146f0d89c",
            "name": "loc_146F0D89C"
          }
        ]
      },
      {
        "addr": "146f0d88b",
        "instruction": "mov rcx, [rax+28h]"
      },
      {
        "addr": "146f0d88f",
        "instruction": "cmp qword ptr [rax+30h], 10h"
      },
      {
        "addr": "146f0d894",
        "instruction": "jb short loc_146F0D8B3",
        "refs": [
          {
            "addr": "0x146f0d8b3",
            "name": "loc_146F0D8B3"
          }
        ]
      },
      {
        "addr": "146f0d896",
        "instruction": "mov rax, [rax+18h]"
      },
      {
        "addr": "146f0d89a",
        "instruction": "jmp short loc_146F0D8B7",
        "refs": [
          {
            "addr": "0x146f0d8b7",
            "name": "loc_146F0D8B7"
          }
        ]
      },
      {
        "addr": "146f0d89c",
        "instruction": "lea rax, byte_150817093",
        "label": "loc_146F0D89C",
        "refs": [
          {
            "addr": "0x150817093",
            "name": "byte_150817093"
          }
        ]
      },
      {
        "addr": "146f0d8a3",
        "instruction": "mov [rsp+0A8h+var_78], rax"
      },
      {
        "addr": "146f0d8a8",
        "instruction": "mov [rsp+0A8h+var_70], 1Bh"
      },
      {
        "addr": "146f0d8b1",
        "instruction": "jmp short loc_146F0D8C1",
        "refs": [
          {
            "addr": "0x146f0d8c1",
            "name": "loc_146F0D8C1"
          }
        ]
      },
      {
        "addr": "146f0d8b3",
        "instruction": "add rax, 18h",
        "label": "loc_146F0D8B3"
      },
      {
        "addr": "146f0d8b7",
        "instruction": "mov [rsp+0A8h+var_78], rax",
        "label": "loc_146F0D8B7"
      },
      {
        "addr": "146f0d8bc",
        "instruction": "mov [rsp+0A8h+var_70], rcx"
      },
      {
        "addr": "146f0d8c1",
        "instruction": "mov [rsp+0A8h+var_80], 0",
        "label": "loc_146F0D8C1"
      },
      {
        "addr": "146f0d8c6",
        "instruction": "mov [rsp+0A8h+var_88], 0"
      },
      {
        "addr": "146f0d8ce",
        "instruction": "lea rcx, [rsp+0A8h+var_48]"
      },
      {
        "addr": "146f0d8d3",
        "instruction": "lea r9, [rsp+0A8h+var_78]"
      },
      {
        "addr": "146f0d8d8",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "146f0d8db",
        "instruction": "mov r8d, 86DF5B2Dh"
      },
      {
        "addr": "146f0d8e1",
        "instruction": "call sub_146FC2A20",
        "refs": [
          {
            "addr": "0x146fc2a20",
            "name": "sub_146FC2A20"
          }
        ]
      },
      {
        "addr": "146f0d8e6",
        "instruction": "mov [rsp+0A8h+var_F], 1"
      },
      {
        "addr": "146f0d8ee",
        "instruction": "cmp [rsp+0A8h+var_10], 0"
      },
      {
        "addr": "146f0d8f6",
        "instruction": "jnz short loc_146F0D963",
        "refs": [
          {
            "addr": "0x146f0d963",
            "name": "loc_146F0D963"
          }
        ]
      },
      {
        "addr": "146f0d8f8",
        "instruction": "mov dword ptr [rsp+0A8h+var_78], 141h"
      },
      {
        "addr": "146f0d900",
        "instruction": "lea rax, aCerealPacket; \"[cereal:packet]\"",
        "refs": [
          {
            "addr": "0x15095282a",
            "name": "aCerealPacket",
            "string": "[cereal:packet]"
          }
        ]
      },
      {
        "addr": "146f0d907",
        "instruction": "mov [rsp+0A8h+var_58], rax"
      },
      {
        "addr": "146f0d90c",
        "instruction": "mov [rsp+0A8h+var_50], 0Fh"
      },
      {
        "addr": "146f0d915",
        "instruction": "lea rcx, [rsp+0A8h+var_48]"
      },
      {
        "addr": "146f0d91a",
        "instruction": "lea rdx, [rsp+0A8h+var_58]"
      },
      {
        "addr": "146f0d91f",
        "instruction": "lea r8, [rsp+0A8h+var_78]"
      },
      {
        "addr": "146f0d924",
        "instruction": "call sub_141EE2C40",
        "refs": [
          {
            "addr": "0x141ee2c40",
            "name": "sub_141EE2C40"
          }
        ]
      },
      {
        "addr": "146f0d929",
        "instruction": "lea rcx, aCerealPacketDe; \"[cereal:packet_details]\"",
        "refs": [
          {
            "addr": "0x15095f4b2",
            "name": "aCerealPacketDe",
            "string": "[cereal:packet_details]"
          }
        ]
      },
      {
        "addr": "146f0d930",
        "instruction": "mov [rsp+0A8h+var_68], rcx"
      },
      {
        "addr": "146f0d935",
        "instruction": "mov [rsp+0A8h+var_60], 17h"
      },
      {
        "addr": "146f0d93e",
        "instruction": "lea r8, aSentByClientsT; \"\\n\\tSent by clients to the server for a\"...",
        "refs": [
          {
            "addr": "0x150bbba0f",
            "name": "aSentByClientsT",
            "string": "\n\tSent by clients to the server for activating/deactivating aim-assist.\n\tActivation uses the CameraPreset Id for server-side lookup and uses its aim_assist field\n\tfor aim-assist activation settings.\n\t"
          }
        ]
      },
      {
        "addr": "146f0d945",
        "instruction": "lea rdx, [rsp+0A8h+var_68]"
      },
      {
        "addr": "146f0d94a",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "146f0d94d",
        "instruction": "call sub_146F10020",
        "refs": [
          {
            "addr": "0x146f10020",
            "name": "sub_146F10020"
          }
        ]
      },
      {
        "addr": "146f0d952",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "146f0d955",
        "instruction": "call sub_146F10660",
        "refs": [
          {
            "addr": "0x146f10660",
            "name": "sub_146F10660"
          }
        ]
      },
      {
        "addr": "146f0d95a",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "146f0d95d",
        "instruction": "call sub_146FC38E0",
        "refs": [
          {
            "addr": "0x146fc38e0",
            "name": "sub_146FC38E0"
          }
        ]
      },
      {
        "addr": "146f0d962",
        "instruction": "nop"
      },
      {
        "addr": "146f0d963",
        "instruction": "add rsp, 0A0h",
        "label": "loc_146F0D963"
      },
      {
        "addr": "146f0d96a",
        "instruction": "pop rsi"
      },
      {
        "addr": "146f0d96b",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_88",
        "offset": "0x20",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_80",
        "offset": "0x28",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_78",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0x60",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_10",
        "offset": "0x98",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_F",
        "offset": "0x99",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "__return_address",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_UNKNOWN *"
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
  "instruction_count": 56,
  "total_instructions": null,
  "cursor": {
    "done": true
  }
}
```
