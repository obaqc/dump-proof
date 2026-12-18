# NetherNet assembly 0x14298A2E0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 142; declared 142.

```json
{
  "addr": "0x14298A2E0",
  "asm": {
    "name": "sub_14298A2E0",
    "start_ea": "0x14298a2e0",
    "segment": ".text",
    "lines": [
      {
        "addr": "14298a2e0",
        "instruction": "push rbp",
        "label": "sub_14298A2E0"
      },
      {
        "addr": "14298a2e1",
        "instruction": "push r15"
      },
      {
        "addr": "14298a2e3",
        "instruction": "push r14"
      },
      {
        "addr": "14298a2e5",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a2e6",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a2e7",
        "instruction": "push rbx"
      },
      {
        "addr": "14298a2e8",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "14298a2ec",
        "instruction": "lea rbp, [rsp+40h]"
      },
      {
        "addr": "14298a2f1",
        "instruction": "movaps [rbp+30h+var_40], xmm6"
      },
      {
        "addr": "14298a2f5",
        "instruction": "mov [rbp+30h+var_48], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14298a2fd",
        "instruction": "mov rdi, r9"
      },
      {
        "addr": "14298a300",
        "instruction": "mov rbx, r8"
      },
      {
        "addr": "14298a303",
        "instruction": "mov r14, rdx"
      },
      {
        "addr": "14298a306",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14298a309",
        "instruction": "lea rax, off_150270BF0",
        "refs": [
          {
            "addr": "0x150270bf0",
            "name": "off_150270BF0"
          }
        ]
      },
      {
        "addr": "14298a310",
        "instruction": "mov [rcx], rax"
      },
      {
        "addr": "14298a313",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "14298a31a",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a31d",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a321",
        "instruction": "mov edx, 18h",
        "label": "loc_14298A321"
      },
      {
        "addr": "14298a326",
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
        "addr": "14298a32c",
        "instruction": "nop"
      },
      {
        "addr": "14298a32d",
        "instruction": "mov r15, rax",
        "label": "loc_14298A32D"
      },
      {
        "addr": "14298a330",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a333",
        "instruction": "jz loc_14298A4C7",
        "refs": [
          {
            "addr": "0x14298a4c7",
            "name": "loc_14298A4C7"
          }
        ]
      },
      {
        "addr": "14298a339",
        "instruction": "mov rax, 100000001h",
        "label": "loc_14298A339"
      },
      {
        "addr": "14298a343",
        "instruction": "mov [r15+8], rax"
      },
      {
        "addr": "14298a347",
        "instruction": "lea rax, off_150270C00",
        "refs": [
          {
            "addr": "0x150270c00",
            "name": "off_150270C00"
          }
        ]
      },
      {
        "addr": "14298a34e",
        "instruction": "mov [r15], rax"
      },
      {
        "addr": "14298a351",
        "instruction": "mov rax, r15"
      },
      {
        "addr": "14298a354",
        "instruction": "add rax, 10h"
      },
      {
        "addr": "14298a358",
        "instruction": "mov byte ptr [r15+10h], 1"
      },
      {
        "addr": "14298a35d",
        "instruction": "mov [rsi+8], rax"
      },
      {
        "addr": "14298a361",
        "instruction": "mov [rsi+10h], r15"
      },
      {
        "addr": "14298a365",
        "instruction": "lea rax, off_1503B4750",
        "refs": [
          {
            "addr": "0x1503b4750",
            "name": "off_1503B4750"
          }
        ]
      },
      {
        "addr": "14298a36c",
        "instruction": "mov [rsi], rax"
      },
      {
        "addr": "14298a36f",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14298a372",
        "instruction": "movups xmmword ptr [rsi+18h], xmm0"
      },
      {
        "addr": "14298a376",
        "instruction": "mov rax, [r14+20h]"
      },
      {
        "addr": "14298a37a",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a37d",
        "instruction": "jz short loc_14298A383",
        "refs": [
          {
            "addr": "0x14298a383",
            "name": "loc_14298A383"
          }
        ]
      },
      {
        "addr": "14298a37f",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "14298a383",
        "instruction": "mov rax, [r14+18h]",
        "label": "loc_14298A383"
      },
      {
        "addr": "14298a387",
        "instruction": "mov [rsi+18h], rax"
      },
      {
        "addr": "14298a38b",
        "instruction": "mov rax, [r14+20h]"
      },
      {
        "addr": "14298a38f",
        "instruction": "mov [rsi+20h], rax"
      },
      {
        "addr": "14298a393",
        "instruction": "mov rax, [r14+28h]"
      },
      {
        "addr": "14298a397",
        "instruction": "mov [rsi+28h], rax"
      },
      {
        "addr": "14298a39b",
        "instruction": "lea rax, off_1503B3300",
        "refs": [
          {
            "addr": "0x1503b3300",
            "name": "off_1503B3300"
          }
        ]
      },
      {
        "addr": "14298a3a2",
        "instruction": "mov [rsi], rax"
      },
      {
        "addr": "14298a3a5",
        "instruction": "lea rax, off_1503B3350",
        "refs": [
          {
            "addr": "0x1503b3350",
            "name": "off_1503B3350"
          }
        ]
      },
      {
        "addr": "14298a3ac",
        "instruction": "mov [rsi+30h], rax"
      },
      {
        "addr": "14298a3b0",
        "instruction": "movups xmmword ptr [rsi+38h], xmm0"
      },
      {
        "addr": "14298a3b4",
        "instruction": "mov rax, [rbx]"
      },
      {
        "addr": "14298a3b7",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a3ba",
        "instruction": "jz short loc_14298A3D1",
        "refs": [
          {
            "addr": "0x14298a3d1",
            "name": "loc_14298A3D1"
          }
        ]
      },
      {
        "addr": "14298a3bc",
        "instruction": "lea rdx, [rsi+38h]"
      },
      {
        "addr": "14298a3c0",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14298a3c3",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "14298a3c6",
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
        "addr": "14298a3cc",
        "instruction": "mov rax, [rbx]"
      },
      {
        "addr": "14298a3cf",
        "instruction": "jmp short loc_14298A3D3",
        "refs": [
          {
            "addr": "0x14298a3d3",
            "name": "loc_14298A3D3"
          }
        ]
      },
      {
        "addr": "14298a3d1",
        "instruction": "xor eax, eax",
        "label": "loc_14298A3D1"
      },
      {
        "addr": "14298a3d3",
        "instruction": "mov qword ptr [rbx], 0",
        "label": "loc_14298A3D3"
      },
      {
        "addr": "14298a3da",
        "instruction": "mov [rsi+38h], rax"
      },
      {
        "addr": "14298a3de",
        "instruction": "xorps xmm6, xmm6"
      },
      {
        "addr": "14298a3e1",
        "instruction": "movups xmmword ptr [rsi+78h], xmm6"
      },
      {
        "addr": "14298a3e5",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298a3e8",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a3eb",
        "instruction": "jz short loc_14298A402",
        "refs": [
          {
            "addr": "0x14298a402",
            "name": "loc_14298A402"
          }
        ]
      },
      {
        "addr": "14298a3ed",
        "instruction": "lea rdx, [rsi+78h]"
      },
      {
        "addr": "14298a3f1",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14298a3f4",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298a3f7",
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
        "addr": "14298a3fd",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298a400",
        "instruction": "jmp short loc_14298A404",
        "refs": [
          {
            "addr": "0x14298a404",
            "name": "loc_14298A404"
          }
        ]
      },
      {
        "addr": "14298a402",
        "instruction": "xor eax, eax",
        "label": "loc_14298A402"
      },
      {
        "addr": "14298a404",
        "instruction": "mov qword ptr [rdi], 0",
        "label": "loc_14298A404"
      },
      {
        "addr": "14298a40b",
        "instruction": "mov [rsi+78h], rax"
      },
      {
        "addr": "14298a40f",
        "instruction": "movups xmmword ptr [rsi+0B8h], xmm6"
      },
      {
        "addr": "14298a416",
        "instruction": "movups xmmword ptr [rsi+0C8h], xmm6"
      },
      {
        "addr": "14298a41d",
        "instruction": "mov qword ptr [rsi+0D8h], 0"
      },
      {
        "addr": "14298a428",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "14298a42f",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a432",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a436",
        "instruction": "mov edx, 10h",
        "label": "loc_14298A436"
      },
      {
        "addr": "14298a43b",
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
        "addr": "14298a441",
        "instruction": "nop"
      },
      {
        "addr": "14298a442",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "14298a445",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a448",
        "instruction": "jz loc_14298A4D7",
        "refs": [
          {
            "addr": "0x14298a4d7",
            "name": "loc_14298A4D7"
          }
        ]
      },
      {
        "addr": "14298a44e",
        "instruction": "lea rax, [rsi+0B8h]",
        "label": "loc_14298A44E"
      },
      {
        "addr": "14298a455",
        "instruction": "mov qword ptr [r14+8], 0"
      },
      {
        "addr": "14298a45d",
        "instruction": "mov [rsi+0B8h], r14"
      },
      {
        "addr": "14298a464",
        "instruction": "mov [r14], rax"
      },
      {
        "addr": "14298a467",
        "instruction": "mov dword ptr [rsi+0E0h], 3"
      },
      {
        "addr": "14298a471",
        "instruction": "mov qword ptr [rsi+0E8h], 0"
      },
      {
        "addr": "14298a47c",
        "instruction": "lea rcx, [rsi+0F0h]"
      },
      {
        "addr": "14298a483",
        "instruction": "call sub_14007BD50",
        "refs": [
          {
            "addr": "0x14007bd50",
            "name": "sub_14007BD50"
          }
        ]
      },
      {
        "addr": "14298a488",
        "instruction": "nop"
      },
      {
        "addr": "14298a489",
        "instruction": "mov rax, [rbx]",
        "label": "loc_14298A489"
      },
      {
        "addr": "14298a48c",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a48f",
        "instruction": "jz short loc_14298A49E",
        "refs": [
          {
            "addr": "0x14298a49e",
            "name": "loc_14298A49E"
          }
        ]
      },
      {
        "addr": "14298a491",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a495",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "14298a498",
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
        "addr": "14298a49e",
        "instruction": "mov rax, [rdi]",
        "label": "loc_14298A49E"
      },
      {
        "addr": "14298a4a1",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a4a4",
        "instruction": "jz short loc_14298A4B3",
        "refs": [
          {
            "addr": "0x14298a4b3",
            "name": "loc_14298A4B3"
          }
        ]
      },
      {
        "addr": "14298a4a6",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a4aa",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298a4ad",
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
        "addr": "14298a4b3",
        "instruction": "mov rax, rsi",
        "label": "loc_14298A4B3"
      },
      {
        "addr": "14298a4b6",
        "instruction": "movaps xmm6, [rbp+30h+var_40]"
      },
      {
        "addr": "14298a4ba",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "14298a4be",
        "instruction": "pop rbx"
      },
      {
        "addr": "14298a4bf",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298a4c0",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298a4c1",
        "instruction": "pop r14"
      },
      {
        "addr": "14298a4c3",
        "instruction": "pop r15"
      },
      {
        "addr": "14298a4c5",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298a4c6",
        "instruction": "retn"
      },
      {
        "addr": "14298a4c7",
        "instruction": "mov ecx, 18h",
        "label": "loc_14298A4C7"
      },
      {
        "addr": "14298a4cc",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14298a4d1",
        "instruction": "nop"
      },
      {
        "addr": "14298a4d2",
        "instruction": "jmp loc_14298A339",
        "refs": [
          {
            "addr": "0x14298a339",
            "name": "loc_14298A339"
          }
        ]
      },
      {
        "addr": "14298a4d7",
        "instruction": "mov ecx, 10h",
        "label": "loc_14298A4D7"
      },
      {
        "addr": "14298a4dc",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14298a4e1",
        "instruction": "nop"
      },
      {
        "addr": "14298a4e2",
        "instruction": "jmp loc_14298A44E",
        "label": "loc_14298A4E2",
        "refs": [
          {
            "addr": "0x14298a44e",
            "name": "loc_14298A44E"
          }
        ]
      },
      {
        "addr": "14298a4f0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298A4F0"
      },
      {
        "addr": "14298a4f5",
        "instruction": "push rbp"
      },
      {
        "addr": "14298a4f6",
        "instruction": "push r15"
      },
      {
        "addr": "14298a4f8",
        "instruction": "push r14"
      },
      {
        "addr": "14298a4fa",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a4fb",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a4fc",
        "instruction": "push rbx"
      },
      {
        "addr": "14298a4fd",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "14298a501",
        "instruction": "lea rbp, [rdx+40h]"
      },
      {
        "addr": "14298a505",
        "instruction": "movaps [rsp+60h+var_40], xmm6"
      },
      {
        "addr": "14298a50a",
        "instruction": "call __std_terminate",
        "refs": [
          {
            "addr": "0x1500cbed0",
            "name": "__std_terminate"
          }
        ]
      },
      {
        "addr": "14298a50f",
        "instruction": "int 3; Trap to Debugger",
        "comments": [
          "Trap to Debugger"
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "var_48",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0x78",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xc0",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xd0",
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
        "type": "_QWORD *"
      },
      {
        "name": "arg2",
        "type": "void (__fastcall ***)(__int64, __int64)"
      },
      {
        "name": "arg3",
        "type": "void (__fastcall ***)(__int64, __int64)"
      }
    ]
  },
  "instruction_count": 142,
  "total_instructions": 142,
  "cursor": {
    "done": true
  }
}
```
