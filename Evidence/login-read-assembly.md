# Login read candidate assembly

Windows Client 26.70.i64; session ab1c78d6.

```json
{
  "addr": "0x145225120",
  "asm": {
    "name": "sub_145225120",
    "start_ea": "0x145225120",
    "segment": ".text",
    "lines": [
      {
        "addr": "145225120",
        "instruction": "push rbp",
        "label": "sub_145225120"
      },
      {
        "addr": "145225121",
        "instruction": "push r15"
      },
      {
        "addr": "145225123",
        "instruction": "push r14"
      },
      {
        "addr": "145225125",
        "instruction": "push r13"
      },
      {
        "addr": "145225127",
        "instruction": "push r12"
      },
      {
        "addr": "145225129",
        "instruction": "push rsi"
      },
      {
        "addr": "14522512a",
        "instruction": "push rdi"
      },
      {
        "addr": "14522512b",
        "instruction": "push rbx"
      },
      {
        "addr": "14522512c",
        "instruction": "sub rsp, 2D8h"
      },
      {
        "addr": "145225133",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14522513b",
        "instruction": "movaps [rbp+290h+var_50], xmm6"
      },
      {
        "addr": "145225142",
        "instruction": "mov [rbp+290h+var_58], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14522514d",
        "instruction": "mov r14, r9"
      },
      {
        "addr": "145225150",
        "instruction": "mov rbx, r8"
      },
      {
        "addr": "145225153",
        "instruction": "mov rsi, rdx"
      },
      {
        "addr": "145225156",
        "instruction": "mov rdi, rcx"
      },
      {
        "addr": "145225159",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14522515c",
        "instruction": "mov rax, [rax+60h]"
      },
      {
        "addr": "145225160",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          },
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "145225166",
        "instruction": "mov r12d, eax"
      },
      {
        "addr": "145225169",
        "instruction": "lea r15, [rdi+30h]"
      },
      {
        "addr": "14522516d",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "145225170",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "145225174",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "145225177",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          },
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "14522517d",
        "instruction": "lea eax, [r12-3]"
      },
      {
        "addr": "145225182",
        "instruction": "cmp eax, 2"
      },
      {
        "addr": "145225185",
        "instruction": "jb short loc_14522518D",
        "refs": [
          {
            "addr": "0x14522518d",
            "name": "loc_14522518D"
          }
        ]
      },
      {
        "addr": "145225187",
        "instruction": "cmp r12d, 5"
      },
      {
        "addr": "14522518b",
        "instruction": "jnz short loc_1452251BC",
        "refs": [
          {
            "addr": "0x1452251bc",
            "name": "loc_1452251BC"
          }
        ]
      },
      {
        "addr": "14522518d",
        "instruction": "mov rcx, rsi",
        "label": "loc_14522518D"
      },
      {
        "addr": "145225190",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "145225193",
        "instruction": "mov r8, rbx"
      },
      {
        "addr": "145225196",
        "instruction": "mov r9, r15"
      },
      {
        "addr": "145225199",
        "instruction": "call sub_145319CB0",
        "refs": [
          {
            "addr": "0x145319cb0",
            "name": "sub_145319CB0"
          }
        ]
      },
      {
        "addr": "14522519e",
        "instruction": "mov rax, rsi",
        "label": "loc_14522519E"
      },
      {
        "addr": "1452251a1",
        "instruction": "movaps xmm6, [rbp+290h+var_50]"
      },
      {
        "addr": "1452251a8",
        "instruction": "add rsp, 2D8h"
      },
      {
        "addr": "1452251af",
        "instruction": "pop rbx"
      },
      {
        "addr": "1452251b0",
        "instruction": "pop rdi"
      },
      {
        "addr": "1452251b1",
        "instruction": "pop rsi"
      },
      {
        "addr": "1452251b2",
        "instruction": "pop r12"
      },
      {
        "addr": "1452251b4",
        "instruction": "pop r13"
      },
      {
        "addr": "1452251b6",
        "instruction": "pop r14"
      },
      {
        "addr": "1452251b8",
        "instruction": "pop r15"
      },
      {
        "addr": "1452251ba",
        "instruction": "pop rbp"
      },
      {
        "addr": "1452251bb",
        "instruction": "retn"
      },
      {
        "addr": "1452251bc",
        "instruction": "mov [rbp+290h+var_188], 0",
        "label": "loc_1452251BC"
      },
      {
        "addr": "1452251c7",
        "instruction": "lea rdx, [rbp+290h+var_170]",
        "label": "loc_1452251C7"
      },
      {
        "addr": "1452251ce",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1452251d1",
        "instruction": "call sub_141110730",
        "refs": [
          {
            "addr": "0x141110730",
            "name": "sub_141110730"
          }
        ]
      },
      {
        "addr": "1452251d6",
        "instruction": "nop"
      },
      {
        "addr": "1452251d7",
        "instruction": "movzx eax, [rbp+290h+var_130]"
      },
      {
        "addr": "1452251de",
        "instruction": "mov [rbp+290h+var_60], al"
      },
      {
        "addr": "1452251e4",
        "instruction": "cmp al, 1"
      },
      {
        "addr": "1452251e6",
        "instruction": "jnz loc_14522527C",
        "refs": [
          {
            "addr": "0x14522527c",
            "name": "loc_14522527C"
          }
        ]
      },
      {
        "addr": "1452251ec",
        "instruction": "mov r14d, dword ptr [rbp+290h+var_170]"
      },
      {
        "addr": "1452251f3",
        "instruction": "mov dword ptr [rbp+290h+var_A0], r14d"
      },
      {
        "addr": "1452251fa",
        "instruction": "cmp r14d, 8D3h"
      },
      {
        "addr": "145225201",
        "instruction": "jnz loc_1452252F9",
        "refs": [
          {
            "addr": "0x1452252f9",
            "name": "loc_1452252F9"
          }
        ]
      },
      {
        "addr": "145225207",
        "instruction": "mov [rbp+290h+var_B0], 0",
        "label": "loc_145225207"
      },
      {
        "addr": "145225212",
        "instruction": "lea rdx, [rbp+290h+var_170]",
        "label": "loc_145225212"
      },
      {
        "addr": "145225219",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "14522521c",
        "instruction": "mov r8, 0FFFFFFFFFFFFFFFFh"
      },
      {
        "addr": "145225223",
        "instruction": "call sub_141113BC0",
        "refs": [
          {
            "addr": "0x141113bc0",
            "name": "sub_141113BC0"
          }
        ]
      },
      {
        "addr": "145225228",
        "instruction": "nop"
      },
      {
        "addr": "145225229",
        "instruction": "movzx eax, [rbp+290h+var_130]"
      },
      {
        "addr": "145225230",
        "instruction": "mov [rbp+290h+var_190], al"
      },
      {
        "addr": "145225236",
        "instruction": "cmp al, 1"
      },
      {
        "addr": "145225238",
        "instruction": "jnz loc_145225309",
        "refs": [
          {
            "addr": "0x145225309",
            "name": "loc_145225309"
          }
        ]
      },
      {
        "addr": "14522523e",
        "instruction": "movups xmm0, [rbp+290h+var_170]"
      },
      {
        "addr": "145225245",
        "instruction": "movups xmm1, [rbp+290h+var_160]"
      },
      {
        "addr": "14522524c",
        "instruction": "movaps [rbp+290h+var_1C0], xmm1"
      },
      {
        "addr": "145225253",
        "instruction": "movaps [rbp+290h+var_1D0], xmm0"
      },
      {
        "addr": "14522525a",
        "instruction": "mov qword ptr [rbp+290h+var_160], 0"
      },
      {
        "addr": "145225265",
        "instruction": "mov qword ptr [rbp+290h+var_160+8], 0Fh"
      },
      {
        "addr": "145225270",
        "instruction": "mov byte ptr [rbp+290h+var_170], 0"
      },
      {
        "addr": "145225277",
        "instruction": "jmp loc_145225359",
        "refs": [
          {
            "addr": "0x145225359",
            "name": "loc_145225359"
          }
        ]
      },
      {
        "addr": "14522527c",
        "instruction": "movups xmm0, [rbp+290h+var_170]",
        "label": "loc_14522527C"
      },
      {
        "addr": "145225283",
        "instruction": "movups xmm1, [rbp+290h+var_160]"
      },
      {
        "addr": "14522528a",
        "instruction": "movups xmm2, [rbp+290h+var_150]"
      },
      {
        "addr": "145225291",
        "instruction": "movups xmm3, [rbp+290h+var_140]"
      },
      {
        "addr": "145225298",
        "instruction": "movaps [rbp+290h+var_A0], xmm0"
      },
      {
        "addr": "14522529f",
        "instruction": "lea rcx, [rbp+290h+var_160]"
      },
      {
        "addr": "1452252a6",
        "instruction": "movaps [rbp+290h+var_90], xmm1"
      },
      {
        "addr": "1452252ad",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1452252b0",
        "instruction": "movups [rbp+290h+var_160], xmm0"
      },
      {
        "addr": "1452252b7",
        "instruction": "movups [rbp+290h+var_150], xmm0"
      },
      {
        "addr": "1452252be",
        "instruction": "movaps [rbp+290h+var_80], xmm2"
      },
      {
        "addr": "1452252c5",
        "instruction": "movups [rbp+290h+var_140], xmm0"
      },
      {
        "addr": "1452252cc",
        "instruction": "movaps [rbp+290h+var_70], xmm3"
      },
      {
        "addr": "1452252d3",
        "instruction": "call sub_1408D8440",
        "refs": [
          {
            "addr": "0x1408d8440",
            "name": "sub_1408D8440"
          }
        ]
      },
      {
        "addr": "1452252d8",
        "instruction": "test [rbp+290h+var_60], 1"
      },
      {
        "addr": "1452252df",
        "instruction": "jz loc_145225A9D",
        "refs": [
          {
            "addr": "0x145225a9d",
            "name": "loc_145225A9D"
          }
        ]
      },
      {
        "addr": "1452252e5",
        "instruction": "mov r14d, dword ptr [rbp+290h+var_A0]"
      },
      {
        "addr": "1452252ec",
        "instruction": "cmp r14d, 8D3h"
      },
      {
        "addr": "1452252f3",
        "instruction": "jz loc_145225207",
        "refs": [
          {
            "addr": "0x145225207",
            "name": "loc_145225207"
          }
        ]
      },
      {
        "addr": "1452252f9",
        "instruction": "mov rax, [rbx+30h]",
        "label": "loc_1452252F9"
      },
      {
        "addr": "1452252fd",
        "instruction": "mov [rbx+38h], rax"
      },
      {
        "addr": "145225301",
        "instruction": "xor r12d, r12d"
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
        "name": "var_2E8",
        "offset": "0x80",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_2E0",
        "offset": "0x88",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0x90",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2D0",
        "offset": "0x98",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0xa8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2B0",
        "offset": "0xb8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2A0",
        "offset": "0xc8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_290",
        "offset": "0xd8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_280",
        "offset": "0xe8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_270",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_260",
        "offset": "0x108",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_250",
        "offset": "0x118",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_240",
        "offset": "0x128",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_238",
        "offset": "0x130",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_228",
        "offset": "0x140",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_220",
        "offset": "0x148",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_218",
        "offset": "0x150",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_208",
        "offset": "0x160",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x170",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0x180",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1D8",
        "offset": "0x190",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1D0",
        "offset": "0x198",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_190",
        "offset": "0x1d8",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_188",
        "offset": "0x1e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_180",
        "offset": "0x1e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_178",
        "offset": "0x1f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_170",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_160",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_150",
        "offset": "0x218",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_140",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_130",
        "offset": "0x238",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_120",
        "offset": "0x248",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_E8",
        "offset": "0x280",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_E0",
        "offset": "0x288",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x298",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x2a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x2c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_90",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_80",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_70",
        "offset": "0x2f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_60",
        "offset": "0x308",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_58",
        "offset": "0x310",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x318",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x368",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x370",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x380",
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
  "instruction_count": 100,
  "total_instructions": null,
  "cursor": {
    "next": 100
  }
}
```
