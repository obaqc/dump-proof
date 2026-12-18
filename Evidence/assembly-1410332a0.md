# IDA assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64. Inspect cursor for completeness.

```json
{
  "addr": "0x1410332A0",
  "asm": {
    "name": "sub_1410332A0",
    "start_ea": "0x1410332a0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1410332a0",
        "instruction": "push rsi",
        "label": "sub_1410332A0"
      },
      {
        "addr": "1410332a1",
        "instruction": "push rdi"
      },
      {
        "addr": "1410332a2",
        "instruction": "sub rsp, 0C8h"
      },
      {
        "addr": "1410332a9",
        "instruction": "mov rsi, rdx"
      },
      {
        "addr": "1410332ac",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1410332af",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "1410332b3",
        "instruction": "lea rdi, [rsp+0D8h+var_58]"
      },
      {
        "addr": "1410332bb",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "1410332be",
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
        "addr": "1410332c4",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1410332c7",
        "instruction": "movaps [rsp+0D8h+var_A8], xmm0"
      },
      {
        "addr": "1410332cc",
        "instruction": "mov [rsp+0D8h+var_98], 0"
      },
      {
        "addr": "1410332d5",
        "instruction": "mov [rsp+0D8h+var_90], 0Fh"
      },
      {
        "addr": "1410332de",
        "instruction": "mov rax, 0D0DFF44F59F6ADBBh"
      },
      {
        "addr": "1410332e8",
        "instruction": "mov [rsp+0D8h+var_78], rax"
      },
      {
        "addr": "1410332ed",
        "instruction": "lea rax, asc_150B8482D+0Fh; \"-\""
      },
      {
        "addr": "1410332f4",
        "instruction": "mov [rsp+0D8h+var_70], rax"
      },
      {
        "addr": "1410332f9",
        "instruction": "mov [rsp+0D8h+var_68], 1"
      },
      {
        "addr": "141033302",
        "instruction": "mov [rsp+0D8h+var_60], 0Dh"
      },
      {
        "addr": "14103330a",
        "instruction": "lea rax, sub_1408E3B90",
        "refs": [
          {
            "addr": "0x1408e3b90",
            "name": "sub_1408E3B90"
          }
        ]
      },
      {
        "addr": "141033311",
        "instruction": "mov [rsp+0D8h+var_88], rax"
      },
      {
        "addr": "141033316",
        "instruction": "lea rax, sub_140CE7750",
        "refs": [
          {
            "addr": "0x140ce7750",
            "name": "sub_140CE7750"
          }
        ]
      },
      {
        "addr": "14103331d",
        "instruction": "mov [rsp+0D8h+var_80], rax"
      },
      {
        "addr": "141033322",
        "instruction": "lea rax, [rsp+0D8h+var_78]"
      },
      {
        "addr": "141033327",
        "instruction": "mov [rsp+0D8h+Reserved], rax"
      },
      {
        "addr": "14103332c",
        "instruction": "lea r9, [rsp+0D8h+var_88]"
      },
      {
        "addr": "141033331",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "141033334",
        "instruction": "mov edx, 2"
      },
      {
        "addr": "141033339",
        "instruction": "mov r8d, 2Dh ; '-'"
      },
      {
        "addr": "14103333f",
        "instruction": "call sub_140CE7680",
        "refs": [
          {
            "addr": "0x140ce7680",
            "name": "sub_140CE7680"
          }
        ]
      },
      {
        "addr": "141033344",
        "instruction": "cmp byte ptr [rax+40h], 0"
      },
      {
        "addr": "141033348",
        "instruction": "lea rcx, [rsp+0D8h+var_A8]"
      },
      {
        "addr": "14103334d",
        "instruction": "cmovnz rcx, rax"
      },
      {
        "addr": "141033351",
        "instruction": "movups xmm0, xmmword ptr [rcx]"
      },
      {
        "addr": "141033354",
        "instruction": "movups xmm1, xmmword ptr [rcx+10h]"
      },
      {
        "addr": "141033358",
        "instruction": "movups xmmword ptr [rsi+10h], xmm1"
      },
      {
        "addr": "14103335c",
        "instruction": "movups xmmword ptr [rsi], xmm0"
      },
      {
        "addr": "14103335f",
        "instruction": "mov qword ptr [rcx+10h], 0"
      },
      {
        "addr": "141033367",
        "instruction": "mov qword ptr [rcx+18h], 0Fh"
      },
      {
        "addr": "14103336f",
        "instruction": "mov byte ptr [rcx], 0"
      },
      {
        "addr": "141033372",
        "instruction": "mov rax, [rsp+0D8h+var_90]"
      },
      {
        "addr": "141033377",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "14103337b",
        "instruction": "jb short loc_1410333AF",
        "refs": [
          {
            "addr": "0x1410333af",
            "name": "loc_1410333AF"
          }
        ]
      },
      {
        "addr": "14103337d",
        "instruction": "mov rcx, qword ptr [rsp+0D8h+var_A8]"
      },
      {
        "addr": "141033382",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "141033386",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "14103338d",
        "instruction": "jb short loc_1410333AA",
        "refs": [
          {
            "addr": "0x1410333aa",
            "name": "loc_1410333AA"
          }
        ]
      },
      {
        "addr": "14103338f",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "141033393",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "141033397",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "14103339a",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14103339e",
        "instruction": "jnb short loc_1410333C9",
        "refs": [
          {
            "addr": "0x1410333c9",
            "name": "loc_1410333C9"
          }
        ]
      },
      {
        "addr": "1410333a0",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "1410333a4",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1410333a7",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1410333aa",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1410333AA",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1410333af",
        "instruction": "lea rcx, [rsp+0D8h+var_58]",
        "label": "loc_1410333AF"
      },
      {
        "addr": "1410333b7",
        "instruction": "call sub_140CE9260",
        "refs": [
          {
            "addr": "0x140ce9260",
            "name": "sub_140CE9260"
          }
        ]
      },
      {
        "addr": "1410333bc",
        "instruction": "mov rax, rsi"
      },
      {
        "addr": "1410333bf",
        "instruction": "add rsp, 0C8h"
      },
      {
        "addr": "1410333c6",
        "instruction": "pop rdi"
      },
      {
        "addr": "1410333c7",
        "instruction": "pop rsi"
      },
      {
        "addr": "1410333c8",
        "instruction": "retn"
      },
      {
        "addr": "1410333c9",
        "instruction": "mov [rsp+0D8h+Reserved], 0; Reserved",
        "label": "loc_1410333C9",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "1410333d2",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "1410333d4",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "1410333d6",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "1410333d9",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "1410333dc",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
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
        "name": "var_A8",
        "offset": "0x30",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_98",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x78",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_58",
        "offset": "0x80",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "__return_address",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_UNKNOWN *"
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
      }
    ]
  },
  "instruction_count": 69,
  "total_instructions": null,
  "cursor": {
    "done": true
  }
}
```
