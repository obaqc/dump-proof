# NetherNet assembly 0x14298A870 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 101; declared 101.

```json
{
  "addr": "0x14298A870",
  "asm": {
    "name": "sub_14298A870",
    "start_ea": "0x14298a870",
    "segment": ".text",
    "lines": [
      {
        "addr": "14298a870",
        "instruction": "push rbp",
        "label": "sub_14298A870"
      },
      {
        "addr": "14298a871",
        "instruction": "push r15"
      },
      {
        "addr": "14298a873",
        "instruction": "push r14"
      },
      {
        "addr": "14298a875",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a876",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a877",
        "instruction": "push rbx"
      },
      {
        "addr": "14298a878",
        "instruction": "sub rsp, 78h"
      },
      {
        "addr": "14298a87c",
        "instruction": "lea rbp, [rsp+70h]"
      },
      {
        "addr": "14298a881",
        "instruction": "mov [rbp+30h+var_30], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14298a889",
        "instruction": "mov rdi, r9"
      },
      {
        "addr": "14298a88c",
        "instruction": "mov rbx, r8"
      },
      {
        "addr": "14298a88f",
        "instruction": "mov r14b, dl"
      },
      {
        "addr": "14298a892",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14298a895",
        "instruction": "lea rdx, [r9+1]"
      },
      {
        "addr": "14298a899",
        "instruction": "lea r15, [rbp+30h+var_48]"
      },
      {
        "addr": "14298a89d",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "14298a8a0",
        "instruction": "call sub_14007B660",
        "refs": [
          {
            "addr": "0x14007b660",
            "name": "sub_14007B660"
          }
        ]
      },
      {
        "addr": "14298a8a5",
        "instruction": "mov rax, [rbp+30h+var_48]"
      },
      {
        "addr": "14298a8a9",
        "instruction": "mov rdx, [rax+8]"
      },
      {
        "addr": "14298a8ad",
        "instruction": "sub rdx, [rbp+30h+var_40]"
      },
      {
        "addr": "14298a8b1",
        "instruction": "mov rcx, r15",
        "label": "loc_14298A8B1"
      },
      {
        "addr": "14298a8b4",
        "instruction": "call sub_14007BA20",
        "refs": [
          {
            "addr": "0x14007ba20",
            "name": "sub_14007BA20"
          }
        ]
      },
      {
        "addr": "14298a8b9",
        "instruction": "nop"
      },
      {
        "addr": "14298a8ba",
        "instruction": "mov rax, [rbp+30h+var_48]"
      },
      {
        "addr": "14298a8be",
        "instruction": "mov rcx, [rbp+30h+var_40]"
      },
      {
        "addr": "14298a8c2",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "14298a8c6",
        "instruction": "mov [rax+rcx], r14b"
      },
      {
        "addr": "14298a8ca",
        "instruction": "mov rax, [rbp+30h+var_48]"
      },
      {
        "addr": "14298a8ce",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298a8d1",
        "instruction": "jz short loc_14298A8F3",
        "refs": [
          {
            "addr": "0x14298a8f3",
            "name": "loc_14298A8F3"
          }
        ]
      },
      {
        "addr": "14298a8d3",
        "instruction": "mov rdx, [rax+8]"
      },
      {
        "addr": "14298a8d7",
        "instruction": "sub rdx, [rbp+30h+var_40]"
      },
      {
        "addr": "14298a8db",
        "instruction": "lea rcx, [rbp+30h+var_48]"
      },
      {
        "addr": "14298a8df",
        "instruction": "call sub_14007BA20",
        "refs": [
          {
            "addr": "0x14007ba20",
            "name": "sub_14007BA20"
          }
        ]
      },
      {
        "addr": "14298a8e4",
        "instruction": "nop"
      },
      {
        "addr": "14298a8e5",
        "instruction": "mov rax, [rbp+30h+var_48]",
        "label": "loc_14298A8E5"
      },
      {
        "addr": "14298a8e9",
        "instruction": "mov rcx, [rax+10h]"
      },
      {
        "addr": "14298a8ed",
        "instruction": "add rcx, [rbp+30h+var_40]"
      },
      {
        "addr": "14298a8f1",
        "instruction": "jmp short loc_14298A8F5",
        "refs": [
          {
            "addr": "0x14298a8f5",
            "name": "loc_14298A8F5"
          }
        ]
      },
      {
        "addr": "14298a8f3",
        "instruction": "xor ecx, ecx",
        "label": "loc_14298A8F3"
      },
      {
        "addr": "14298a8f5",
        "instruction": "mov r14d, [rbp+30h+arg_20]",
        "label": "loc_14298A8F5"
      },
      {
        "addr": "14298a8f9",
        "instruction": "inc rcx; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14298a8fc",
        "instruction": "mov rdx, rbx; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14298a8ff",
        "instruction": "mov r8, rdi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "14298a902",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "14298a907",
        "instruction": "test r14d, r14d"
      },
      {
        "addr": "14298a90a",
        "instruction": "jz short loc_14298A938",
        "refs": [
          {
            "addr": "0x14298a938",
            "name": "loc_14298A938"
          }
        ]
      },
      {
        "addr": "14298a90c",
        "instruction": "cmp r14d, 1"
      },
      {
        "addr": "14298a910",
        "instruction": "jnz short loc_14298A95C",
        "refs": [
          {
            "addr": "0x14298a95c",
            "name": "loc_14298A95C"
          }
        ]
      },
      {
        "addr": "14298a912",
        "instruction": "add rsi, 118h"
      },
      {
        "addr": "14298a919",
        "instruction": "lea rdi, [rbp+30h+var_78]"
      },
      {
        "addr": "14298a91d",
        "instruction": "lea rdx, [rbp+30h+var_48]"
      },
      {
        "addr": "14298a921",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298a924",
        "instruction": "call sub_14007B630",
        "refs": [
          {
            "addr": "0x14007b630",
            "name": "sub_14007B630"
          }
        ]
      },
      {
        "addr": "14298a929",
        "instruction": "nop"
      },
      {
        "addr": "14298a92a",
        "instruction": "mov rcx, rsi",
        "label": "loc_14298A92A"
      },
      {
        "addr": "14298a92d",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "14298a930",
        "instruction": "call sub_14298A9B0",
        "refs": [
          {
            "addr": "0x14298a9b0",
            "name": "sub_14298A9B0"
          }
        ]
      },
      {
        "addr": "14298a935",
        "instruction": "nop"
      },
      {
        "addr": "14298a936",
        "instruction": "jmp short loc_14298A95C",
        "refs": [
          {
            "addr": "0x14298a95c",
            "name": "loc_14298A95C"
          }
        ]
      },
      {
        "addr": "14298a938",
        "instruction": "add rsi, 210h",
        "label": "loc_14298A938"
      },
      {
        "addr": "14298a93f",
        "instruction": "lea rdi, [rbp+30h+var_60]"
      },
      {
        "addr": "14298a943",
        "instruction": "lea rdx, [rbp+30h+var_48]"
      },
      {
        "addr": "14298a947",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298a94a",
        "instruction": "call sub_14007B630",
        "refs": [
          {
            "addr": "0x14007b630",
            "name": "sub_14007B630"
          }
        ]
      },
      {
        "addr": "14298a94f",
        "instruction": "nop"
      },
      {
        "addr": "14298a950",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14298a953",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "14298a956",
        "instruction": "call sub_14298A9B0",
        "refs": [
          {
            "addr": "0x14298a9b0",
            "name": "sub_14298A9B0"
          }
        ]
      },
      {
        "addr": "14298a95b",
        "instruction": "nop"
      },
      {
        "addr": "14298a95c",
        "instruction": "lea rcx, [rbp+30h+var_48]",
        "label": "loc_14298A95C"
      },
      {
        "addr": "14298a960",
        "instruction": "call sub_14007B7D0",
        "refs": [
          {
            "addr": "0x14007b7d0",
            "name": "sub_14007B7D0"
          }
        ]
      },
      {
        "addr": "14298a965",
        "instruction": "nop"
      },
      {
        "addr": "14298a966",
        "instruction": "add rsp, 78h"
      },
      {
        "addr": "14298a96a",
        "instruction": "pop rbx"
      },
      {
        "addr": "14298a96b",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298a96c",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298a96d",
        "instruction": "pop r14"
      },
      {
        "addr": "14298a96f",
        "instruction": "pop r15"
      },
      {
        "addr": "14298a971",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298a972",
        "instruction": "retn"
      },
      {
        "addr": "14298a980",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298A980"
      },
      {
        "addr": "14298a985",
        "instruction": "push rbp"
      },
      {
        "addr": "14298a986",
        "instruction": "push r15"
      },
      {
        "addr": "14298a988",
        "instruction": "push r14"
      },
      {
        "addr": "14298a98a",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a98b",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a98c",
        "instruction": "push rbx"
      },
      {
        "addr": "14298a98d",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "14298a991",
        "instruction": "lea rbp, [rdx+70h]"
      },
      {
        "addr": "14298a995",
        "instruction": "lea rcx, [rbp+30h+var_48]"
      },
      {
        "addr": "14298a999",
        "instruction": "call sub_14007B7D0",
        "refs": [
          {
            "addr": "0x14007b7d0",
            "name": "sub_14007B7D0"
          }
        ]
      },
      {
        "addr": "14298a99e",
        "instruction": "nop"
      },
      {
        "addr": "14298a99f",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "14298a9a3",
        "instruction": "pop rbx"
      },
      {
        "addr": "14298a9a4",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298a9a5",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298a9a6",
        "instruction": "pop r14"
      },
      {
        "addr": "14298a9a8",
        "instruction": "pop r15"
      },
      {
        "addr": "14298a9aa",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298a9ab",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_78",
        "offset": "0x28",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_60",
        "offset": "0x40",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_48",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_30",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "arg_20",
        "offset": "0xd0",
        "size": "0x4",
        "type": "_DWORD"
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
        "type": "char"
      },
      {
        "name": "arg2",
        "type": "const void *"
      },
      {
        "name": "arg3",
        "type": "size_t"
      },
      {
        "name": "arg4",
        "type": "int"
      }
    ]
  },
  "instruction_count": 101,
  "total_instructions": 101,
  "cursor": {
    "done": true
  }
}
```
