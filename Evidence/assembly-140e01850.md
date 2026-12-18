# IDA assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64. Inspect cursor for completeness.

```json
{
  "addr": "0x140E01850",
  "asm": {
    "name": "sub_140E01850",
    "start_ea": "0x140e01850",
    "segment": ".text",
    "lines": [
      {
        "addr": "140e01850",
        "instruction": "push rbp",
        "label": "sub_140E01850"
      },
      {
        "addr": "140e01851",
        "instruction": "push r15"
      },
      {
        "addr": "140e01853",
        "instruction": "push r14"
      },
      {
        "addr": "140e01855",
        "instruction": "push rsi"
      },
      {
        "addr": "140e01856",
        "instruction": "push rdi"
      },
      {
        "addr": "140e01857",
        "instruction": "push rbx"
      },
      {
        "addr": "140e01858",
        "instruction": "sub rsp, 0F8h"
      },
      {
        "addr": "140e0185f",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "140e01867",
        "instruction": "mov [rbp+0A0h+var_30], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "140e0186f",
        "instruction": "mov rsi, rdx"
      },
      {
        "addr": "140e01872",
        "instruction": "mov rdi, rcx"
      },
      {
        "addr": "140e01875",
        "instruction": "mov rax, [rcx+8]"
      },
      {
        "addr": "140e01879",
        "instruction": "test rax, rax"
      },
      {
        "addr": "140e0187c",
        "instruction": "jz loc_140E019DC",
        "refs": [
          {
            "addr": "0x140e019dc",
            "name": "loc_140E019DC"
          }
        ]
      },
      {
        "addr": "140e01882",
        "instruction": "mov rcx, [rdi]"
      },
      {
        "addr": "140e01885",
        "instruction": "xor r8d, r8d"
      },
      {
        "addr": "140e01888",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "140e0188a",
        "instruction": "xor r10d, r10d"
      },
      {
        "addr": "140e0188d",
        "instruction": "xor r11d, r11d"
      },
      {
        "addr": "140e01890",
        "instruction": "xor r9d, r9d"
      },
      {
        "addr": "140e01893",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "140e01895",
        "instruction": "jmp short loc_140E018AF",
        "refs": [
          {
            "addr": "0x140e018af",
            "name": "loc_140E018AF"
          }
        ]
      },
      {
        "addr": "140e018a0",
        "instruction": "xor r9d, r9d",
        "label": "loc_140E018A0"
      },
      {
        "addr": "140e018a3",
        "instruction": "inc r8",
        "label": "loc_140E018A3"
      },
      {
        "addr": "140e018a6",
        "instruction": "cmp r8, rax"
      },
      {
        "addr": "140e018a9",
        "instruction": "jnb loc_140E019DC",
        "refs": [
          {
            "addr": "0x140e019dc",
            "name": "loc_140E019DC"
          }
        ]
      },
      {
        "addr": "140e018af",
        "instruction": "movzx r14d, byte ptr [rcx+r8]",
        "label": "loc_140E018AF"
      },
      {
        "addr": "140e018b4",
        "instruction": "movzx r15d, r14b"
      },
      {
        "addr": "140e018b8",
        "instruction": "test bl, 1"
      },
      {
        "addr": "140e018bb",
        "instruction": "jz short loc_140E018E0",
        "refs": [
          {
            "addr": "0x140e018e0",
            "name": "loc_140E018E0"
          }
        ]
      },
      {
        "addr": "140e018bd",
        "instruction": "mov bl, 1"
      },
      {
        "addr": "140e018bf",
        "instruction": "test r9b, 1"
      },
      {
        "addr": "140e018c3",
        "instruction": "jnz short loc_140E018A0",
        "refs": [
          {
            "addr": "0x140e018a0",
            "name": "loc_140E018A0"
          }
        ]
      },
      {
        "addr": "140e018c5",
        "instruction": "cmp r15d, 5Ch ; '\\'"
      },
      {
        "addr": "140e018c9",
        "instruction": "jz loc_140E01973",
        "refs": [
          {
            "addr": "0x140e01973",
            "name": "loc_140E01973"
          }
        ]
      },
      {
        "addr": "140e018cf",
        "instruction": "cmp r15d, 22h ; '\"'"
      },
      {
        "addr": "140e018d3",
        "instruction": "jnz short loc_140E018A0",
        "refs": [
          {
            "addr": "0x140e018a0",
            "name": "loc_140E018A0"
          }
        ]
      },
      {
        "addr": "140e018d5",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "140e018d7",
        "instruction": "jmp short loc_140E018A0",
        "refs": [
          {
            "addr": "0x140e018a0",
            "name": "loc_140E018A0"
          }
        ]
      },
      {
        "addr": "140e018e0",
        "instruction": "test r11b, 1",
        "label": "loc_140E018E0"
      },
      {
        "addr": "140e018e4",
        "instruction": "jz short loc_140E01900",
        "refs": [
          {
            "addr": "0x140e01900",
            "name": "loc_140E01900"
          }
        ]
      },
      {
        "addr": "140e018e6",
        "instruction": "cmp r15d, 0Dh"
      },
      {
        "addr": "140e018ea",
        "instruction": "jz short loc_140E01930",
        "refs": [
          {
            "addr": "0x140e01930",
            "name": "loc_140E01930"
          }
        ]
      },
      {
        "addr": "140e018ec",
        "instruction": "cmp r15d, 0Ah"
      },
      {
        "addr": "140e018f0",
        "instruction": "jz short loc_140E01930",
        "refs": [
          {
            "addr": "0x140e01930",
            "name": "loc_140E01930"
          }
        ]
      },
      {
        "addr": "140e018f2",
        "instruction": "mov r11b, 1"
      },
      {
        "addr": "140e018f5",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "140e018f7",
        "instruction": "jmp short loc_140E018A3",
        "refs": [
          {
            "addr": "0x140e018a3",
            "name": "loc_140E018A3"
          }
        ]
      },
      {
        "addr": "140e01900",
        "instruction": "test r10b, 1",
        "label": "loc_140E01900"
      },
      {
        "addr": "140e01904",
        "instruction": "jz short loc_140E0193A",
        "refs": [
          {
            "addr": "0x140e0193a",
            "name": "loc_140E0193A"
          }
        ]
      },
      {
        "addr": "140e01906",
        "instruction": "mov r10b, 1"
      },
      {
        "addr": "140e01909",
        "instruction": "cmp r14b, 2Ah ; '*'"
      },
      {
        "addr": "140e0190d",
        "instruction": "jnz short loc_140E01930",
        "refs": [
          {
            "addr": "0x140e01930",
            "name": "loc_140E01930"
          }
        ]
      },
      {
        "addr": "140e0190f",
        "instruction": "lea r11, [r8+1]"
      },
      {
        "addr": "140e01913",
        "instruction": "cmp r11, rax"
      },
      {
        "addr": "140e01916",
        "instruction": "jnb short loc_140E01930",
        "refs": [
          {
            "addr": "0x140e01930",
            "name": "loc_140E01930"
          }
        ]
      },
      {
        "addr": "140e01918",
        "instruction": "cmp byte ptr [rcx+r8+1], 2Fh ; '/'"
      },
      {
        "addr": "140e0191e",
        "instruction": "setnz r10b"
      },
      {
        "addr": "140e01922",
        "instruction": "cmovz r8, r11"
      },
      {
        "addr": "140e01926",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "140e01930",
        "instruction": "xor ebx, ebx",
        "label": "loc_140E01930"
      },
      {
        "addr": "140e01932",
        "instruction": "xor r11d, r11d"
      },
      {
        "addr": "140e01935",
        "instruction": "jmp loc_140E018A3",
        "refs": [
          {
            "addr": "0x140e018a3",
            "name": "loc_140E018A3"
          }
        ]
      },
      {
        "addr": "140e0193a",
        "instruction": "cmp r14b, 22h ; '\"'",
        "label": "loc_140E0193A"
      },
      {
        "addr": "140e0193e",
        "instruction": "jz short loc_140E0197B",
        "refs": [
          {
            "addr": "0x140e0197b",
            "name": "loc_140E0197B"
          }
        ]
      },
      {
        "addr": "140e01940",
        "instruction": "cmp r15d, 2Fh ; '/'"
      },
      {
        "addr": "140e01944",
        "instruction": "jnz short loc_140E0197F",
        "refs": [
          {
            "addr": "0x140e0197f",
            "name": "loc_140E0197F"
          }
        ]
      },
      {
        "addr": "140e01946",
        "instruction": "lea r15, [r8+1]"
      },
      {
        "addr": "140e0194a",
        "instruction": "mov r14b, 0Fh"
      },
      {
        "addr": "140e0194d",
        "instruction": "cmp r15, rax"
      },
      {
        "addr": "140e01950",
        "instruction": "jnb short loc_140E019A6",
        "refs": [
          {
            "addr": "0x140e019a6",
            "name": "loc_140E019A6"
          }
        ]
      },
      {
        "addr": "140e01952",
        "instruction": "movzx r10d, byte ptr [rcx+r15]"
      },
      {
        "addr": "140e01957",
        "instruction": "cmp r10d, 2Fh ; '/'"
      },
      {
        "addr": "140e0195b",
        "instruction": "jz short loc_140E019CC",
        "refs": [
          {
            "addr": "0x140e019cc",
            "name": "loc_140E019CC"
          }
        ]
      },
      {
        "addr": "140e0195d",
        "instruction": "cmp r10d, 2Ah ; '*'"
      },
      {
        "addr": "140e01961",
        "instruction": "jnz short loc_140E019A6",
        "refs": [
          {
            "addr": "0x140e019a6",
            "name": "loc_140E019A6"
          }
        ]
      },
      {
        "addr": "140e01963",
        "instruction": "mov r10b, 1"
      },
      {
        "addr": "140e01966",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "140e01968",
        "instruction": "xor r11d, r11d"
      },
      {
        "addr": "140e0196b",
        "instruction": "mov r8, r15"
      },
      {
        "addr": "140e0196e",
        "instruction": "jmp loc_140E018A3",
        "refs": [
          {
            "addr": "0x140e018a3",
            "name": "loc_140E018A3"
          }
        ]
      },
      {
        "addr": "140e01973",
        "instruction": "mov r9b, 1",
        "label": "loc_140E01973"
      },
      {
        "addr": "140e01976",
        "instruction": "jmp loc_140E018A3",
        "refs": [
          {
            "addr": "0x140e018a3",
            "name": "loc_140E018A3"
          }
        ]
      },
      {
        "addr": "140e0197b",
        "instruction": "mov bl, 1",
        "label": "loc_140E0197B"
      },
      {
        "addr": "140e0197d",
        "instruction": "jmp short loc_140E019C1",
        "refs": [
          {
            "addr": "0x140e019c1",
            "name": "loc_140E019C1"
          }
        ]
      },
      {
        "addr": "140e0197f",
        "instruction": "and r14b, 0DFh",
        "label": "loc_140E0197F"
      },
      {
        "addr": "140e01983",
        "instruction": "cmp r14b, 5Bh ; '['"
      },
      {
        "addr": "140e01987",
        "instruction": "jnz short loc_140E019A6",
        "refs": [
          {
            "addr": "0x140e019a6",
            "name": "loc_140E019A6"
          }
        ]
      },
      {
        "addr": "140e01989",
        "instruction": "inc rdx"
      },
      {
        "addr": "140e0198c",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "140e0198e",
        "instruction": "mov r11d, 0"
      },
      {
        "addr": "140e01994",
        "instruction": "mov r10d, 0"
      },
      {
        "addr": "140e0199a",
        "instruction": "cmp rdx, 40h ; '@'"
      },
      {
        "addr": "140e0199e",
        "instruction": "jbe loc_140E018A3",
        "refs": [
          {
            "addr": "0x140e018a3",
            "name": "loc_140E018A3"
          }
        ]
      },
      {
        "addr": "140e019a4",
        "instruction": "jmp short loc_140E01A0B",
        "refs": [
          {
            "addr": "0x140e01a0b",
            "name": "loc_140E01A0B"
          }
        ]
      },
      {
        "addr": "140e019a6",
        "instruction": "cmp r14b, 5Dh ; ']'",
        "label": "loc_140E019A6"
      },
      {
        "addr": "140e019aa",
        "instruction": "setz r10b"
      },
      {
        "addr": "140e019ae",
        "instruction": "test rdx, rdx"
      },
      {
        "addr": "140e019b1",
        "instruction": "setnz r11b"
      },
      {
        "addr": "140e019b5",
        "instruction": "and r11b, r10b"
      },
      {
        "addr": "140e019b8",
        "instruction": "movzx r10d, r11b"
      },
      {
        "addr": "140e019bc",
        "instruction": "sub rdx, r10"
      },
      {
        "addr": "140e019bf",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "140e019c1",
        "instruction": "xor r11d, r11d",
        "label": "loc_140E019C1"
      },
      {
        "addr": "140e019c4",
        "instruction": "xor r10d, r10d"
      },
      {
        "addr": "140e019c7",
        "instruction": "jmp loc_140E018A3",
        "refs": [
          {
            "addr": "0x140e018a3",
            "name": "loc_140E018A3"
          }
        ]
      },
      {
        "addr": "140e019cc",
        "instruction": "xor ebx, ebx",
        "label": "loc_140E019CC"
      },
      {
        "addr": "140e019ce",
        "instruction": "mov r11b, 1"
      },
      {
        "addr": "140e019d1",
        "instruction": "xor r10d, r10d"
      },
      {
        "addr": "140e019d4",
        "instruction": "mov r8, r15"
      },
      {
        "addr": "140e019d7",
        "instruction": "jmp loc_140E018A3",
        "refs": [
          {
            "addr": "0x140e018a3",
            "name": "loc_140E018A3"
          }
        ]
      },
      {
        "addr": "140e019dc",
        "instruction": "lea rbx, [rbp+0A0h+var_F0]",
        "label": "loc_140E019DC"
      },
      {
        "addr": "140e019e0",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "140e019e3",
        "instruction": "call sub_14000CD60",
        "refs": [
          {
            "addr": "0x14000cd60",
            "name": "sub_14000CD60"
          }
        ]
      },
      {
        "addr": "140e019e8",
        "instruction": "mov rdx, [rdi]"
      },
      {
        "addr": "140e019eb",
        "instruction": "mov r8, [rdi+8]"
      },
      {
        "addr": "140e019ef",
        "instruction": "mov [rsp+120h+var_100], 0",
        "label": "loc_140E019EF"
      },
      {
        "addr": "140e019f4",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "140e019f7",
        "instruction": "mov r9, rsi"
      },
      {
        "addr": "140e019fa",
        "instruction": "call sub_14000D2D0",
        "refs": [
          {
            "addr": "0x14000d2d0",
            "name": "sub_14000D2D0"
          }
        ]
      },
      {
        "addr": "140e019ff",
        "instruction": "nop"
      },
      {
        "addr": "140e01a00",
        "instruction": "mov ebx, eax",
        "label": "loc_140E01A00"
      },
      {
        "addr": "140e01a02",
        "instruction": "lea rcx, [rbp+0A0h+var_F0]"
      },
      {
        "addr": "140e01a06",
        "instruction": "call sub_14000CF60",
        "refs": [
          {
            "addr": "0x14000cf60",
            "name": "sub_14000CF60"
          }
        ]
      },
      {
        "addr": "140e01a0b",
        "instruction": "mov eax, ebx",
        "label": "loc_140E01A0B"
      },
      {
        "addr": "140e01a0d",
        "instruction": "add rsp, 0F8h"
      },
      {
        "addr": "140e01a14",
        "instruction": "pop rbx"
      },
      {
        "addr": "140e01a15",
        "instruction": "pop rdi"
      },
      {
        "addr": "140e01a16",
        "instruction": "pop rsi"
      },
      {
        "addr": "140e01a17",
        "instruction": "pop r14"
      },
      {
        "addr": "140e01a19",
        "instruction": "pop r15"
      },
      {
        "addr": "140e01a1b",
        "instruction": "pop rbp"
      },
      {
        "addr": "140e01a1c",
        "instruction": "retn"
      },
      {
        "addr": "140e01a20",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_140E01A20"
      },
      {
        "addr": "140e01a25",
        "instruction": "push rbp"
      },
      {
        "addr": "140e01a26",
        "instruction": "push r15"
      },
      {
        "addr": "140e01a28",
        "instruction": "push r14"
      },
      {
        "addr": "140e01a2a",
        "instruction": "push rsi"
      },
      {
        "addr": "140e01a2b",
        "instruction": "push rdi"
      },
      {
        "addr": "140e01a2c",
        "instruction": "push rbx"
      },
      {
        "addr": "140e01a2d",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "140e01a31",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "140e01a38",
        "instruction": "lea rcx, [rbp+0A0h+var_F0]"
      },
      {
        "addr": "140e01a3c",
        "instruction": "call sub_14000CF60",
        "refs": [
          {
            "addr": "0x14000cf60",
            "name": "sub_14000CF60"
          }
        ]
      },
      {
        "addr": "140e01a41",
        "instruction": "nop"
      },
      {
        "addr": "140e01a42",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "140e01a46",
        "instruction": "pop rbx"
      },
      {
        "addr": "140e01a47",
        "instruction": "pop rdi"
      },
      {
        "addr": "140e01a48",
        "instruction": "pop rsi"
      },
      {
        "addr": "140e01a49",
        "instruction": "pop r14"
      },
      {
        "addr": "140e01a4b",
        "instruction": "pop r15"
      },
      {
        "addr": "140e01a4d",
        "instruction": "pop rbp"
      },
      {
        "addr": "140e01a4e",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_100",
        "offset": "0x20",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_F0",
        "offset": "0x30",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_30",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x128",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x138",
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
      }
    ]
  },
  "instruction_count": 153,
  "total_instructions": null,
  "cursor": {
    "done": true
  }
}
```
