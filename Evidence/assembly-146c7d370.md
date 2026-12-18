# IDA assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64. Inspect cursor for completeness.

```json
{
  "addr": "0x146C7D370",
  "asm": {
    "name": "sub_146C7D370",
    "start_ea": "0x146c7d370",
    "segment": ".text",
    "lines": [
      {
        "addr": "146c7d370",
        "instruction": "push rsi",
        "label": "sub_146C7D370"
      },
      {
        "addr": "146c7d371",
        "instruction": "sub rsp, 0A0h"
      },
      {
        "addr": "146c7d378",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "146c7d37b",
        "instruction": "call sub_146C7EB00",
        "refs": [
          {
            "addr": "0x146c7eb00",
            "name": "sub_146C7EB00"
          }
        ]
      },
      {
        "addr": "146c7d380",
        "instruction": "lea rcx, [rsi+18h]"
      },
      {
        "addr": "146c7d384",
        "instruction": "call sub_146D52250",
        "refs": [
          {
            "addr": "0x146d52250",
            "name": "sub_146D52250"
          }
        ]
      },
      {
        "addr": "146c7d389",
        "instruction": "cmp dword ptr [rax+60h], 0D4C25870h"
      },
      {
        "addr": "146c7d390",
        "instruction": "jnz short loc_146C7D3AC",
        "refs": [
          {
            "addr": "0x146c7d3ac",
            "name": "loc_146C7D3AC"
          }
        ]
      },
      {
        "addr": "146c7d392",
        "instruction": "mov rax, [rax+68h]"
      },
      {
        "addr": "146c7d396",
        "instruction": "test rax, rax"
      },
      {
        "addr": "146c7d399",
        "instruction": "jz short loc_146C7D3AC",
        "refs": [
          {
            "addr": "0x146c7d3ac",
            "name": "loc_146C7D3AC"
          }
        ]
      },
      {
        "addr": "146c7d39b",
        "instruction": "mov rcx, [rax+28h]"
      },
      {
        "addr": "146c7d39f",
        "instruction": "cmp qword ptr [rax+30h], 10h"
      },
      {
        "addr": "146c7d3a4",
        "instruction": "jb short loc_146C7D3C3",
        "refs": [
          {
            "addr": "0x146c7d3c3",
            "name": "loc_146C7D3C3"
          }
        ]
      },
      {
        "addr": "146c7d3a6",
        "instruction": "mov rax, [rax+18h]"
      },
      {
        "addr": "146c7d3aa",
        "instruction": "jmp short loc_146C7D3C7",
        "refs": [
          {
            "addr": "0x146c7d3c7",
            "name": "loc_146C7D3C7"
          }
        ]
      },
      {
        "addr": "146c7d3ac",
        "instruction": "lea rax, word_150817842",
        "label": "loc_146C7D3AC",
        "refs": [
          {
            "addr": "0x150817842",
            "name": "word_150817842"
          }
        ]
      },
      {
        "addr": "146c7d3b3",
        "instruction": "mov [rsp+0A8h+var_78], rax"
      },
      {
        "addr": "146c7d3b8",
        "instruction": "mov [rsp+0A8h+var_70], 1Ch"
      },
      {
        "addr": "146c7d3c1",
        "instruction": "jmp short loc_146C7D3D1",
        "refs": [
          {
            "addr": "0x146c7d3d1",
            "name": "loc_146C7D3D1"
          }
        ]
      },
      {
        "addr": "146c7d3c3",
        "instruction": "add rax, 18h",
        "label": "loc_146C7D3C3"
      },
      {
        "addr": "146c7d3c7",
        "instruction": "mov [rsp+0A8h+var_78], rax",
        "label": "loc_146C7D3C7"
      },
      {
        "addr": "146c7d3cc",
        "instruction": "mov [rsp+0A8h+var_70], rcx"
      },
      {
        "addr": "146c7d3d1",
        "instruction": "mov [rsp+0A8h+var_80], 0",
        "label": "loc_146C7D3D1"
      },
      {
        "addr": "146c7d3d6",
        "instruction": "mov [rsp+0A8h+var_88], 0"
      },
      {
        "addr": "146c7d3de",
        "instruction": "lea rcx, [rsp+0A8h+var_48]"
      },
      {
        "addr": "146c7d3e3",
        "instruction": "lea r9, [rsp+0A8h+var_78]"
      },
      {
        "addr": "146c7d3e8",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "146c7d3eb",
        "instruction": "mov r8d, 0E316CF79h"
      },
      {
        "addr": "146c7d3f1",
        "instruction": "call sub_146D52630",
        "refs": [
          {
            "addr": "0x146d52630",
            "name": "sub_146D52630"
          }
        ]
      },
      {
        "addr": "146c7d3f6",
        "instruction": "mov [rsp+0A8h+var_F], 1"
      },
      {
        "addr": "146c7d3fe",
        "instruction": "cmp [rsp+0A8h+var_10], 0"
      },
      {
        "addr": "146c7d406",
        "instruction": "jnz short loc_146C7D473",
        "refs": [
          {
            "addr": "0x146c7d473",
            "name": "loc_146C7D473"
          }
        ]
      },
      {
        "addr": "146c7d408",
        "instruction": "mov dword ptr [rsp+0A8h+var_78], 0C1h"
      },
      {
        "addr": "146c7d410",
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
        "addr": "146c7d417",
        "instruction": "mov [rsp+0A8h+var_58], rax"
      },
      {
        "addr": "146c7d41c",
        "instruction": "mov [rsp+0A8h+var_50], 0Fh"
      },
      {
        "addr": "146c7d425",
        "instruction": "lea rcx, [rsp+0A8h+var_48]"
      },
      {
        "addr": "146c7d42a",
        "instruction": "lea rdx, [rsp+0A8h+var_58]"
      },
      {
        "addr": "146c7d42f",
        "instruction": "lea r8, [rsp+0A8h+var_78]"
      },
      {
        "addr": "146c7d434",
        "instruction": "call sub_141EE2C40",
        "refs": [
          {
            "addr": "0x141ee2c40",
            "name": "sub_141EE2C40"
          }
        ]
      },
      {
        "addr": "146c7d439",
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
        "addr": "146c7d440",
        "instruction": "mov [rsp+0A8h+var_68], rcx"
      },
      {
        "addr": "146c7d445",
        "instruction": "mov [rsp+0A8h+var_60], 17h"
      },
      {
        "addr": "146c7d44e",
        "instruction": "lea r8, aThisIsTheIniti; \"This is the initial packet sent from th\"...",
        "refs": [
          {
            "addr": "0x150b67daa",
            "name": "aThisIsTheIniti",
            "string": "This is the initial packet sent from the client to initiate a connection.  NOTE: this packet should not contain anything other than the client version, don't add new data here."
          }
        ]
      },
      {
        "addr": "146c7d455",
        "instruction": "lea rdx, [rsp+0A8h+var_68]"
      },
      {
        "addr": "146c7d45a",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "146c7d45d",
        "instruction": "call sub_146C7ECB0",
        "refs": [
          {
            "addr": "0x146c7ecb0",
            "name": "sub_146C7ECB0"
          }
        ]
      },
      {
        "addr": "146c7d462",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "146c7d465",
        "instruction": "call sub_146C7F2F0",
        "refs": [
          {
            "addr": "0x146c7f2f0",
            "name": "sub_146C7F2F0"
          }
        ]
      },
      {
        "addr": "146c7d46a",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "146c7d46d",
        "instruction": "call sub_146D534E0",
        "refs": [
          {
            "addr": "0x146d534e0",
            "name": "sub_146D534E0"
          }
        ]
      },
      {
        "addr": "146c7d472",
        "instruction": "nop"
      },
      {
        "addr": "146c7d473",
        "instruction": "add rsp, 0A0h",
        "label": "loc_146C7D473"
      },
      {
        "addr": "146c7d47a",
        "instruction": "pop rsi"
      },
      {
        "addr": "146c7d47b",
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
