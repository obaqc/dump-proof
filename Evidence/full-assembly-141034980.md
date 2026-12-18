# Full assembly capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Page lengths checked against instruction_count.

```json
{
  "addr": "0x141034980",
  "pages": [
    {
      "addr": "0x141034980",
      "asm": {
        "name": "sub_141034980",
        "start_ea": "0x141034980",
        "segment": ".text",
        "lines": [
          {
            "addr": "141034980",
            "instruction": "push rbp",
            "label": "sub_141034980"
          },
          {
            "addr": "141034981",
            "instruction": "push r14"
          },
          {
            "addr": "141034983",
            "instruction": "push rsi"
          },
          {
            "addr": "141034984",
            "instruction": "push rdi"
          },
          {
            "addr": "141034985",
            "instruction": "push rbx"
          },
          {
            "addr": "141034986",
            "instruction": "sub rsp, 130h"
          },
          {
            "addr": "14103498d",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "141034995",
            "instruction": "movaps [rbp+0D0h+var_30], xmm6"
          },
          {
            "addr": "14103499c",
            "instruction": "mov [rbp+0D0h+var_38], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "1410349a7",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "1410349aa",
            "instruction": "mov [rbp+0D0h+var_3C], 0"
          },
          {
            "addr": "1410349b4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1410349b7",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "1410349bb",
            "instruction": "lea rdx, [rbp+0D0h+var_D8]"
          },
          {
            "addr": "1410349bf",
            "instruction": "lea r8, [rbp+0D0h+var_3C]"
          },
          {
            "addr": "1410349c6",
            "instruction": "mov r9d, 4"
          },
          {
            "addr": "1410349cc",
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
            "addr": "1410349d2",
            "instruction": "movzx eax, [rbp+0D0h+var_98]"
          },
          {
            "addr": "1410349d6",
            "instruction": "mov [rbp+0D0h+var_50], al"
          },
          {
            "addr": "1410349dc",
            "instruction": "test al, al"
          },
          {
            "addr": "1410349de",
            "instruction": "jz short loc_1410349F1",
            "refs": [
              {
                "addr": "0x1410349f1",
                "name": "loc_1410349F1"
              }
            ]
          },
          {
            "addr": "1410349e0",
            "instruction": "mov byte ptr [rsi+40h], 1"
          },
          {
            "addr": "1410349e4",
            "instruction": "mov eax, [rbp+0D0h+var_3C]"
          },
          {
            "addr": "1410349ea",
            "instruction": "mov [rsi], eax"
          },
          {
            "addr": "1410349ec",
            "instruction": "jmp loc_141034AEF",
            "refs": [
              {
                "addr": "0x141034aef",
                "name": "loc_141034AEF"
              }
            ]
          },
          {
            "addr": "1410349f1",
            "instruction": "movups xmm0, [rbp+0D0h+var_D8]",
            "label": "loc_1410349F1"
          },
          {
            "addr": "1410349f5",
            "instruction": "movups xmm1, [rbp+0D0h+var_C8]"
          },
          {
            "addr": "1410349f9",
            "instruction": "movups xmm2, [rbp+0D0h+var_B8]"
          },
          {
            "addr": "1410349fd",
            "instruction": "movups xmm3, [rbp+0D0h+var_A8]"
          },
          {
            "addr": "141034a01",
            "instruction": "movaps [rbp+0D0h+var_90], xmm0"
          },
          {
            "addr": "141034a05",
            "instruction": "lea rcx, [rbp+0D0h+var_C8]"
          },
          {
            "addr": "141034a09",
            "instruction": "movaps [rbp+0D0h+var_80], xmm1"
          },
          {
            "addr": "141034a0d",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "141034a10",
            "instruction": "movups [rbp+0D0h+var_C8], xmm6"
          },
          {
            "addr": "141034a14",
            "instruction": "movups [rbp+0D0h+var_B8], xmm6"
          },
          {
            "addr": "141034a18",
            "instruction": "movaps [rbp+0D0h+var_70], xmm2"
          },
          {
            "addr": "141034a1c",
            "instruction": "movups [rbp+0D0h+var_A8], xmm6"
          },
          {
            "addr": "141034a20",
            "instruction": "movaps [rbp+0D0h+var_60], xmm3"
          },
          {
            "addr": "141034a24",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "141034a29",
            "instruction": "nop"
          },
          {
            "addr": "141034a2a",
            "instruction": "lea rcx, [rbp+0D0h+var_90]",
            "label": "loc_141034A2A"
          },
          {
            "addr": "141034a2e",
            "instruction": "call sub_141034B70",
            "refs": [
              {
                "addr": "0x141034b70",
                "name": "sub_141034B70"
              }
            ]
          },
          {
            "addr": "141034a33",
            "instruction": "nop"
          },
          {
            "addr": "141034a34",
            "instruction": "movaps xmm0, [rbp+0D0h+var_90]"
          },
          {
            "addr": "141034a38",
            "instruction": "movaps xmm1, [rbp+0D0h+var_80]"
          },
          {
            "addr": "141034a3c",
            "instruction": "movaps xmm2, [rbp+0D0h+var_70]"
          },
          {
            "addr": "141034a40",
            "instruction": "movaps xmm3, [rbp+0D0h+var_60]"
          },
          {
            "addr": "141034a44",
            "instruction": "movaps [rbp+0D0h+var_120], xmm0"
          },
          {
            "addr": "141034a48",
            "instruction": "movaps [rbp+0D0h+var_110], xmm1"
          },
          {
            "addr": "141034a4c",
            "instruction": "movaps [rbp+0D0h+var_80], xmm6"
          },
          {
            "addr": "141034a50",
            "instruction": "movaps [rbp+0D0h+var_70], xmm6"
          },
          {
            "addr": "141034a54",
            "instruction": "movaps [rbp+0D0h+var_100], xmm2"
          },
          {
            "addr": "141034a58",
            "instruction": "movaps [rbp+0D0h+var_60], xmm6"
          },
          {
            "addr": "141034a5c",
            "instruction": "movaps [rbp+0D0h+var_F0], xmm3"
          },
          {
            "addr": "141034a60",
            "instruction": "lea rdx, [rbp+0D0h+var_120]"
          },
          {
            "addr": "141034a64",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "141034a67",
            "instruction": "call sub_1408AF940",
            "refs": [
              {
                "addr": "0x1408af940",
                "name": "sub_1408AF940"
              }
            ]
          },
          {
            "addr": "141034a6c",
            "instruction": "nop"
          },
          {
            "addr": "141034a6d",
            "instruction": "test [rbp+0D0h+var_50], 1",
            "label": "loc_141034A6D"
          },
          {
            "addr": "141034a74",
            "instruction": "jnz short loc_141034AEF",
            "refs": [
              {
                "addr": "0x141034aef",
                "name": "loc_141034AEF"
              }
            ]
          },
          {
            "addr": "141034a76",
            "instruction": "mov rbx, qword ptr [rbp+0D0h+var_70+8]"
          },
          {
            "addr": "141034a7a",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "141034a7d",
            "instruction": "jz short loc_141034AE6",
            "refs": [
              {
                "addr": "0x141034ae6",
                "name": "loc_141034AE6"
              }
            ]
          },
          {
            "addr": "141034a7f",
            "instruction": "lea rdi, [rbp+0D0h+var_70+8]"
          },
          {
            "addr": "141034a83",
            "instruction": "mov r14, qword ptr [rbp+0D0h+var_60]"
          },
          {
            "addr": "141034a87",
            "instruction": "cmp rbx, r14"
          },
          {
            "addr": "141034a8a",
            "instruction": "jz short loc_141034AA8",
            "refs": [
              {
                "addr": "0x141034aa8",
                "name": "loc_141034AA8"
              }
            ]
          },
          {
            "addr": "141034a8c",
            "instruction": "nop dword ptr [rax+00h]"
          },
          {
            "addr": "141034a90",
            "instruction": "mov rcx, rdi",
            "label": "loc_141034A90"
          },
          {
            "addr": "141034a93",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "141034a96",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "141034a9b",
            "instruction": "add rbx, 40h ; '@'"
          },
          {
            "addr": "141034a9f",
            "instruction": "cmp rbx, r14"
          },
          {
            "addr": "141034aa2",
            "instruction": "jnz short loc_141034A90",
            "refs": [
              {
                "addr": "0x141034a90",
                "name": "loc_141034A90"
              }
            ]
          },
          {
            "addr": "141034aa4",
            "instruction": "mov rbx, qword ptr [rbp+0D0h+var_70+8]"
          },
          {
            "addr": "141034aa8",
            "instruction": "mov rdx, qword ptr [rbp+0D0h+var_60+8]",
            "label": "loc_141034AA8"
          },
          {
            "addr": "141034aac",
            "instruction": "sub rdx, rbx"
          },
          {
            "addr": "141034aaf",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "141034ab6",
            "instruction": "jb short loc_141034AD0",
            "refs": [
              {
                "addr": "0x141034ad0",
                "name": "loc_141034AD0"
              }
            ]
          },
          {
            "addr": "141034ab8",
            "instruction": "mov rax, [rbx-8]"
          },
          {
            "addr": "141034abc",
            "instruction": "add rbx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "141034ac0",
            "instruction": "sub rbx, rax"
          },
          {
            "addr": "141034ac3",
            "instruction": "cmp rbx, 20h ; ' '"
          },
          {
            "addr": "141034ac7",
            "instruction": "jnb short loc_141034B07",
            "refs": [
              {
                "addr": "0x141034b07",
                "name": "loc_141034B07"
              }
            ]
          },
          {
            "addr": "141034ac9",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "141034acd",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "141034ad0",
            "instruction": "mov rcx, rbx",
            "label": "loc_141034AD0"
          },
          {
            "addr": "141034ad3",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "141034ad8",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141034adb",
            "instruction": "movups xmmword ptr [rdi], xmm0"
          },
          {
            "addr": "141034ade",
            "instruction": "mov qword ptr [rdi+10h], 0"
          },
          {
            "addr": "141034ae6",
            "instruction": "lea rcx, [rbp+0D0h+var_80]",
            "label": "loc_141034AE6"
          },
          {
            "addr": "141034aea",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "141034aef",
            "instruction": "mov rax, rsi",
            "label": "loc_141034AEF"
          },
          {
            "addr": "141034af2",
            "instruction": "movaps xmm6, [rbp+0D0h+var_30]"
          },
          {
            "addr": "141034af9",
            "instruction": "add rsp, 130h"
          },
          {
            "addr": "141034b00",
            "instruction": "pop rbx"
          },
          {
            "addr": "141034b01",
            "instruction": "pop rdi"
          },
          {
            "addr": "141034b02",
            "instruction": "pop rsi"
          },
          {
            "addr": "141034b03",
            "instruction": "pop r14"
          },
          {
            "addr": "141034b05",
            "instruction": "pop rbp"
          },
          {
            "addr": "141034b06",
            "instruction": "retn"
          },
          {
            "addr": "141034b07",
            "instruction": "mov [rsp+150h+Reserved], 0; Reserved",
            "label": "loc_141034B07",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "141034b10",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "141034b12",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "141034b14",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "141034b17",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "141034b1a",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "141034b30",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141034B30"
          },
          {
            "addr": "141034b35",
            "instruction": "push rbp"
          },
          {
            "addr": "141034b36",
            "instruction": "push r14"
          },
          {
            "addr": "141034b38",
            "instruction": "push rsi"
          },
          {
            "addr": "141034b39",
            "instruction": "push rdi"
          },
          {
            "addr": "141034b3a",
            "instruction": "push rbx"
          },
          {
            "addr": "141034b3b",
            "instruction": "sub rsp, 40h"
          },
          {
            "addr": "141034b3f",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "141034b46",
            "instruction": "movaps xmmword ptr [rsp+20h], xmm6"
          },
          {
            "addr": "141034b4b",
            "instruction": "lea rcx, [rbp+0D0h+var_90]"
          },
          {
            "addr": "141034b4f",
            "instruction": "call sub_1408BBFE0",
            "refs": [
              {
                "addr": "0x1408bbfe0",
                "name": "sub_1408BBFE0"
              }
            ]
          },
          {
            "addr": "141034b54",
            "instruction": "movaps xmm6, xmmword ptr [rsp+20h]"
          },
          {
            "addr": "141034b59",
            "instruction": "add rsp, 40h"
          },
          {
            "addr": "141034b5d",
            "instruction": "pop rbx"
          },
          {
            "addr": "141034b5e",
            "instruction": "pop rdi"
          },
          {
            "addr": "141034b5f",
            "instruction": "pop rsi"
          },
          {
            "addr": "141034b60",
            "instruction": "pop r14"
          },
          {
            "addr": "141034b62",
            "instruction": "pop rbp"
          },
          {
            "addr": "141034b63",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x68",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_120",
            "offset": "0x78",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x88",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x98",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0xa8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D8",
            "offset": "0xc0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C8",
            "offset": "0xd0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B8",
            "offset": "0xe0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A8",
            "offset": "0xf0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_98",
            "offset": "0x100",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_90",
            "offset": "0x108",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x128",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_60",
            "offset": "0x138",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x148",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C",
            "offset": "0x15c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_38",
            "offset": "0x160",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0x168",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x198",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x1a0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x1b0",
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
          }
        ]
      },
      "instruction_count": 127,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
