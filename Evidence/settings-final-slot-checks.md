# RequestNetworkSettings identity, branch and distinct stream adapters

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "idAssembly": {
    "addr": "0x146C7CB80",
    "asm": {
      "name": "sub_146C7CB80",
      "start_ea": "0x146c7cb80",
      "segment": ".text",
      "lines": [
        {
          "addr": "146c7cb80",
          "instruction": "mov eax, 0C1h",
          "label": "sub_146C7CB80"
        },
        {
          "addr": "146c7cb85",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "__return_address",
          "offset": "0x0",
          "size": "0x8",
          "type": "_UNKNOWN *"
        }
      ]
    },
    "instruction_count": 2,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "factoryBranch": {
    "result": [
      {
        "query": {
          "mnem": null,
          "op0": null,
          "op1": null,
          "op2": null,
          "op_any": null,
          "func": null,
          "segment": null,
          "start": "0x142B65DB8",
          "end": "0x142B65DC5",
          "offset": 0,
          "count": 10,
          "max_scan_insns": 10,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x142b65db8",
            "end": "0x142b65dc5"
          }
        ],
        "matches": [
          {
            "addr": "0x142b65db8",
            "disasm": "mov rcx, rsi; jumptable 0000000142B65540 case 193",
            "fn": {
              "addr": "0x142b65520",
              "name": "sub_142B65520",
              "size": "0xc67"
            }
          },
          {
            "addr": "0x142b65dbb",
            "disasm": "call sub_142B7CEC0",
            "fn": {
              "addr": "0x142b65520",
              "name": "sub_142B65520",
              "size": "0xc67"
            }
          },
          {
            "addr": "0x142b65dc0",
            "disasm": "jmp loc_142B65548",
            "fn": {
              "addr": "0x142b65520",
              "name": "sub_142B65520",
              "size": "0xc67"
            }
          }
        ],
        "count": 3,
        "cursor": {
          "done": true
        },
        "scanned": 3,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  },
  "literal": {
    "result": [
      {
        "addr": "0x150817842",
        "value": "RequestNetworkSettingsPacket"
      }
    ]
  },
  "otherAdapterAssembly": {
    "addr": "0x141035A20",
    "asm": {
      "name": "sub_141035A20",
      "start_ea": "0x141035a20",
      "segment": ".text",
      "lines": [
        {
          "addr": "141035a20",
          "instruction": "mov rcx, [rcx+8]",
          "label": "sub_141035A20"
        },
        {
          "addr": "141035a24",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "141035a27",
          "instruction": "mov rax, [rax+30h]"
        },
        {
          "addr": "141035a2b",
          "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "141035a32",
          "instruction": "lea r8, aSignedShort; \"Signed Short\"",
          "refs": [
            {
              "addr": "0x150803e14",
              "name": "aSignedShort",
              "string": "Signed Short"
            }
          ]
        },
        {
          "addr": "141035a39",
          "instruction": "xor r9d, r9d"
        },
        {
          "addr": "141035a3c",
          "instruction": "jmp r10"
        }
      ]
    },
    "instruction_count": 7,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "patterns": {
    "result": [
      {
        "addr": "0x142B7CEC0",
        "data": "0x56 0x57 0x48 0x83 0xec 0x28 0x48 0x89 0xce 0x8b 0x5 0xd5 0xbd 0xe5 0x10 0x8b 0xd 0x13 0x40 0xd9 0x10 0x65 0x48 0x8b 0x14 0x25 0x58 0x0 0x0 0x0 0x48 0x8b"
      }
    ]
  }
}
```
