# NetherNet assembly 0x14298A060 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 143; declared 143.

```json
{
  "addr": "0x14298A060",
  "asm": {
    "name": "sub_14298A060",
    "start_ea": "0x14298a060",
    "segment": ".text",
    "lines": [
      {
        "addr": "14298a060",
        "instruction": "push rbp",
        "label": "sub_14298A060"
      },
      {
        "addr": "14298a061",
        "instruction": "push r14"
      },
      {
        "addr": "14298a063",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a064",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a065",
        "instruction": "push rbx"
      },
      {
        "addr": "14298a066",
        "instruction": "sub rsp, 140h"
      },
      {
        "addr": "14298a06d",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14298a075",
        "instruction": "movaps [rbp+0E0h+var_30], xmm6"
      },
      {
        "addr": "14298a07c",
        "instruction": "mov [rbp+0E0h+var_38], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14298a087",
        "instruction": "mov rdi, r8"
      },
      {
        "addr": "14298a08a",
        "instruction": "mov rbx, rdx"
      },
      {
        "addr": "14298a08d",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14298a090",
        "instruction": "lea rax, off_150270BF0",
        "refs": [
          {
            "addr": "0x150270bf0",
            "name": "off_150270BF0"
          }
        ]
      },
      {
        "addr": "14298a097",
        "instruction": "mov [rcx], rax"
      },
      {
        "addr": "14298a09a",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "14298a0a1",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a0a4",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a0a8",
        "instruction": "mov edx, 18h",
        "label": "loc_14298A0A8"
      },
      {
        "addr": "14298a0ad",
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
        "addr": "14298a0b3",
        "instruction": "nop"
      },
      {
        "addr": "14298a0b4",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "14298a0b7",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a0ba",
        "instruction": "jz loc_14298A286",
        "refs": [
          {
            "addr": "0x14298a286",
            "name": "loc_14298A286"
          }
        ]
      },
      {
        "addr": "14298a0c0",
        "instruction": "mov rax, 100000001h",
        "label": "loc_14298A0C0"
      },
      {
        "addr": "14298a0ca",
        "instruction": "mov [r14+8], rax"
      },
      {
        "addr": "14298a0ce",
        "instruction": "lea rax, off_150270C00",
        "refs": [
          {
            "addr": "0x150270c00",
            "name": "off_150270C00"
          }
        ]
      },
      {
        "addr": "14298a0d5",
        "instruction": "mov [r14], rax"
      },
      {
        "addr": "14298a0d8",
        "instruction": "mov rax, r14"
      },
      {
        "addr": "14298a0db",
        "instruction": "add rax, 10h"
      },
      {
        "addr": "14298a0df",
        "instruction": "mov byte ptr [r14+10h], 1"
      },
      {
        "addr": "14298a0e4",
        "instruction": "mov [rsi+8], rax"
      },
      {
        "addr": "14298a0e8",
        "instruction": "mov [rsi+10h], r14"
      },
      {
        "addr": "14298a0ec",
        "instruction": "lea rax, off_1503B4750",
        "refs": [
          {
            "addr": "0x1503b4750",
            "name": "off_1503B4750"
          }
        ]
      },
      {
        "addr": "14298a0f3",
        "instruction": "mov [rsi], rax"
      },
      {
        "addr": "14298a0f6",
        "instruction": "xorps xmm6, xmm6"
      },
      {
        "addr": "14298a0f9",
        "instruction": "movups xmmword ptr [rsi+18h], xmm6"
      },
      {
        "addr": "14298a0fd",
        "instruction": "mov rax, [rbx+20h]"
      },
      {
        "addr": "14298a101",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a104",
        "instruction": "jz short loc_14298A10A",
        "refs": [
          {
            "addr": "0x14298a10a",
            "name": "loc_14298A10A"
          }
        ]
      },
      {
        "addr": "14298a106",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "14298a10a",
        "instruction": "mov rax, [rbx+18h]",
        "label": "loc_14298A10A"
      },
      {
        "addr": "14298a10e",
        "instruction": "mov [rsi+18h], rax"
      },
      {
        "addr": "14298a112",
        "instruction": "mov rax, [rbx+20h]"
      },
      {
        "addr": "14298a116",
        "instruction": "mov [rsi+20h], rax"
      },
      {
        "addr": "14298a11a",
        "instruction": "mov rax, [rbx+28h]"
      },
      {
        "addr": "14298a11e",
        "instruction": "mov [rsi+28h], rax"
      },
      {
        "addr": "14298a122",
        "instruction": "lea rax, off_1503B32B0",
        "refs": [
          {
            "addr": "0x1503b32b0",
            "name": "off_1503B32B0"
          }
        ]
      },
      {
        "addr": "14298a129",
        "instruction": "mov [rsi], rax"
      },
      {
        "addr": "14298a12c",
        "instruction": "mov qword ptr [rsi+30h], 3FFFFh"
      },
      {
        "addr": "14298a134",
        "instruction": "lea rcx, [rsi+38h]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "14298a138",
        "instruction": "movups xmmword ptr [rsi+38h], xmm6"
      },
      {
        "addr": "14298a13c",
        "instruction": "movups xmmword ptr [rsi+48h], xmm6"
      },
      {
        "addr": "14298a140",
        "instruction": "movups xmmword ptr [rsi+58h], xmm6"
      },
      {
        "addr": "14298a144",
        "instruction": "movups xmmword ptr [rsi+68h], xmm6"
      },
      {
        "addr": "14298a148",
        "instruction": "movups xmmword ptr [rsi+78h], xmm6"
      },
      {
        "addr": "14298a14c",
        "instruction": "mov edx, 2; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "14298a151",
        "instruction": "call _Mtx_init_in_situ",
        "refs": [
          {
            "addr": "0x1500ca900",
            "name": "_Mtx_init_in_situ"
          }
        ]
      },
      {
        "addr": "14298a156",
        "instruction": "movups xmmword ptr [rsi+98h], xmm6"
      },
      {
        "addr": "14298a15d",
        "instruction": "movups xmmword ptr [rsi+88h], xmm6"
      },
      {
        "addr": "14298a164",
        "instruction": "mov qword ptr [rsi+0A8h], 0"
      },
      {
        "addr": "14298a16f",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "14298a176",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a179",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a17d",
        "instruction": "mov edx, 10h"
      },
      {
        "addr": "14298a182",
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
        "addr": "14298a188",
        "instruction": "nop"
      },
      {
        "addr": "14298a189",
        "instruction": "mov r14, rax",
        "label": "loc_14298A189"
      },
      {
        "addr": "14298a18c",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a18f",
        "instruction": "jz loc_14298A296",
        "refs": [
          {
            "addr": "0x14298a296",
            "name": "loc_14298A296"
          }
        ]
      },
      {
        "addr": "14298a195",
        "instruction": "lea rax, [rsi+88h]",
        "label": "loc_14298A195"
      },
      {
        "addr": "14298a19c",
        "instruction": "mov qword ptr [r14+8], 0"
      },
      {
        "addr": "14298a1a4",
        "instruction": "mov [rsi+88h], r14"
      },
      {
        "addr": "14298a1ab",
        "instruction": "mov [r14], rax"
      },
      {
        "addr": "14298a1ae",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14298a1b1",
        "instruction": "movups xmmword ptr [rsi+0B0h], xmm0"
      },
      {
        "addr": "14298a1b8",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298a1bb",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a1be",
        "instruction": "jz short loc_14298A1D8",
        "refs": [
          {
            "addr": "0x14298a1d8",
            "name": "loc_14298A1D8"
          }
        ]
      },
      {
        "addr": "14298a1c0",
        "instruction": "lea rdx, [rsi+0B0h]"
      },
      {
        "addr": "14298a1c7",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14298a1ca",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298a1cd",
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
        "addr": "14298a1d3",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298a1d6",
        "instruction": "jmp short loc_14298A1DA",
        "refs": [
          {
            "addr": "0x14298a1da",
            "name": "loc_14298A1DA"
          }
        ]
      },
      {
        "addr": "14298a1d8",
        "instruction": "xor eax, eax",
        "label": "loc_14298A1D8"
      },
      {
        "addr": "14298a1da",
        "instruction": "mov qword ptr [rdi], 0",
        "label": "loc_14298A1DA"
      },
      {
        "addr": "14298a1e1",
        "instruction": "mov [rsi+0B0h], rax"
      },
      {
        "addr": "14298a1e8",
        "instruction": "mov byte ptr [rsi+110h], 0"
      },
      {
        "addr": "14298a1ef",
        "instruction": "lea rcx, [rsi+118h]"
      },
      {
        "addr": "14298a1f6",
        "instruction": "lea rax, off_1503B3E98",
        "refs": [
          {
            "addr": "0x1503b3e98",
            "name": "off_1503B3E98"
          }
        ]
      },
      {
        "addr": "14298a1fd",
        "instruction": "mov [rbp+0E0h+var_138], rax"
      },
      {
        "addr": "14298a201",
        "instruction": "mov [rbp+0E0h+var_130], rsi"
      },
      {
        "addr": "14298a205",
        "instruction": "lea rax, off_1503B3E80",
        "refs": [
          {
            "addr": "0x1503b3e80",
            "name": "off_1503B3E80"
          }
        ]
      },
      {
        "addr": "14298a20c",
        "instruction": "mov [rbp+0E0h+var_F8], rax"
      },
      {
        "addr": "14298a210",
        "instruction": "mov [rbp+0E0h+var_F0], rsi"
      },
      {
        "addr": "14298a214",
        "instruction": "lea r8, [rbp+0E0h+var_F8]"
      },
      {
        "addr": "14298a218",
        "instruction": "lea r9, [rbp+0E0h+var_138]"
      },
      {
        "addr": "14298a21c",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "14298a21f",
        "instruction": "call sub_14298A2E0",
        "refs": [
          {
            "addr": "0x14298a2e0",
            "name": "sub_14298A2E0"
          }
        ]
      },
      {
        "addr": "14298a224",
        "instruction": "lea rax, off_1503B3EC8",
        "refs": [
          {
            "addr": "0x1503b3ec8",
            "name": "off_1503B3EC8"
          }
        ]
      },
      {
        "addr": "14298a22b",
        "instruction": "mov [rbp+0E0h+var_B8], rax"
      },
      {
        "addr": "14298a22f",
        "instruction": "mov [rbp+0E0h+var_B0], rsi"
      },
      {
        "addr": "14298a233",
        "instruction": "lea rax, off_1503B3EB0",
        "refs": [
          {
            "addr": "0x1503b3eb0",
            "name": "off_1503B3EB0"
          }
        ]
      },
      {
        "addr": "14298a23a",
        "instruction": "mov [rbp+0E0h+var_78], rax"
      },
      {
        "addr": "14298a23e",
        "instruction": "mov [rbp+0E0h+var_70], rsi"
      },
      {
        "addr": "14298a242",
        "instruction": "lea rcx, [rsi+210h]"
      },
      {
        "addr": "14298a249",
        "instruction": "lea r8, [rbp+0E0h+var_78]"
      },
      {
        "addr": "14298a24d",
        "instruction": "lea r9, [rbp+0E0h+var_B8]"
      },
      {
        "addr": "14298a251",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "14298a254",
        "instruction": "call sub_14298A2E0",
        "refs": [
          {
            "addr": "0x14298a2e0",
            "name": "sub_14298A2E0"
          }
        ]
      },
      {
        "addr": "14298a259",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298a25c",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a25f",
        "instruction": "jz short loc_14298A26E",
        "refs": [
          {
            "addr": "0x14298a26e",
            "name": "loc_14298A26E"
          }
        ]
      },
      {
        "addr": "14298a261",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a265",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298a268",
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
        "addr": "14298a26e",
        "instruction": "mov rax, rsi",
        "label": "loc_14298A26E"
      },
      {
        "addr": "14298a271",
        "instruction": "movaps xmm6, [rbp+0E0h+var_30]"
      },
      {
        "addr": "14298a278",
        "instruction": "add rsp, 140h"
      },
      {
        "addr": "14298a27f",
        "instruction": "pop rbx"
      },
      {
        "addr": "14298a280",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298a281",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298a282",
        "instruction": "pop r14"
      },
      {
        "addr": "14298a284",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298a285",
        "instruction": "retn"
      },
      {
        "addr": "14298a286",
        "instruction": "mov ecx, 18h",
        "label": "loc_14298A286"
      },
      {
        "addr": "14298a28b",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14298a290",
        "instruction": "nop"
      },
      {
        "addr": "14298a291",
        "instruction": "jmp loc_14298A0C0",
        "refs": [
          {
            "addr": "0x14298a0c0",
            "name": "loc_14298A0C0"
          }
        ]
      },
      {
        "addr": "14298a296",
        "instruction": "mov ecx, 10h",
        "label": "loc_14298A296"
      },
      {
        "addr": "14298a29b",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14298a2a0",
        "instruction": "nop"
      },
      {
        "addr": "14298a2a1",
        "instruction": "jmp loc_14298A195",
        "label": "loc_14298A2A1",
        "refs": [
          {
            "addr": "0x14298a195",
            "name": "loc_14298A195"
          }
        ]
      },
      {
        "addr": "14298a2b0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298A2B0"
      },
      {
        "addr": "14298a2b5",
        "instruction": "push rbp"
      },
      {
        "addr": "14298a2b6",
        "instruction": "push r14"
      },
      {
        "addr": "14298a2b8",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a2b9",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a2ba",
        "instruction": "push rbx"
      },
      {
        "addr": "14298a2bb",
        "instruction": "sub rsp, 30h"
      },
      {
        "addr": "14298a2bf",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14298a2c6",
        "instruction": "movaps [rsp+50h+var_30], xmm6"
      },
      {
        "addr": "14298a2cb",
        "instruction": "call __std_terminate",
        "refs": [
          {
            "addr": "0x1500cbed0",
            "name": "__std_terminate"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "var_138",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_130",
        "offset": "0x68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F0",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B8",
        "offset": "0xe0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0xe8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x128",
        "size": "0x8",
        "type": "_QWORD"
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
        "type": "_QWORD *"
      },
      {
        "name": "arg2",
        "type": "void (__fastcall ***)(__int64, __int64)"
      }
    ]
  },
  "instruction_count": 143,
  "total_instructions": 143,
  "cursor": {
    "done": true
  }
}
```
