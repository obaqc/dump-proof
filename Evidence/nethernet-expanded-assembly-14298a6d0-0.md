# NetherNet assembly 0x14298A6D0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 113; declared 113.

```json
{
  "addr": "0x14298A6D0",
  "asm": {
    "name": "sub_14298A6D0",
    "start_ea": "0x14298a6d0",
    "segment": ".text",
    "lines": [
      {
        "addr": "14298a6d0",
        "instruction": "push rbp",
        "label": "sub_14298A6D0"
      },
      {
        "addr": "14298a6d1",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a6d2",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a6d3",
        "instruction": "sub rsp, 40h"
      },
      {
        "addr": "14298a6d7",
        "instruction": "lea rbp, [rsp+40h]"
      },
      {
        "addr": "14298a6dc",
        "instruction": "mov [rbp+10h+var_18], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14298a6e4",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14298a6e7",
        "instruction": "mov rdi, [rcx+0E8h]"
      },
      {
        "addr": "14298a6ee",
        "instruction": "mov qword ptr [rcx+0E8h], 0"
      },
      {
        "addr": "14298a6f9",
        "instruction": "mov rax, [rdx]"
      },
      {
        "addr": "14298a6fc",
        "instruction": "mov [rbp+10h+var_28], rdx"
      },
      {
        "addr": "14298a700",
        "instruction": "mov qword ptr [rdx], 0"
      },
      {
        "addr": "14298a707",
        "instruction": "mov rcx, [rcx+0E8h]"
      },
      {
        "addr": "14298a70e",
        "instruction": "mov [rsi+0E8h], rax"
      },
      {
        "addr": "14298a715",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298a718",
        "instruction": "jz short loc_14298A728",
        "refs": [
          {
            "addr": "0x14298a728",
            "name": "loc_14298A728"
          }
        ]
      },
      {
        "addr": "14298a71a",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a71d",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a721",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "label": "loc_14298A721",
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
        "addr": "14298a727",
        "instruction": "nop"
      },
      {
        "addr": "14298a728",
        "instruction": "test rdi, rdi",
        "label": "loc_14298A728"
      },
      {
        "addr": "14298a72b",
        "instruction": "jz short loc_14298A754",
        "refs": [
          {
            "addr": "0x14298a754",
            "name": "loc_14298A754"
          }
        ]
      },
      {
        "addr": "14298a72d",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298a730",
        "instruction": "mov rax, [rax+20h]"
      },
      {
        "addr": "14298a734",
        "instruction": "mov rcx, rdi",
        "label": "loc_14298A734"
      },
      {
        "addr": "14298a737",
        "instruction": "mov [rbp+10h+var_20], rdi"
      },
      {
        "addr": "14298a73b",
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
        "addr": "14298a741",
        "instruction": "nop"
      },
      {
        "addr": "14298a742",
        "instruction": "mov rcx, [rbp+10h+var_20]"
      },
      {
        "addr": "14298a746",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a749",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a74d",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "label": "loc_14298A74D",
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
        "addr": "14298a753",
        "instruction": "nop"
      },
      {
        "addr": "14298a754",
        "instruction": "mov rcx, [rsi+0E8h]",
        "label": "loc_14298A754"
      },
      {
        "addr": "14298a75b",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298a75e",
        "instruction": "jz short loc_14298A775",
        "refs": [
          {
            "addr": "0x14298a775",
            "name": "loc_14298A775"
          }
        ]
      },
      {
        "addr": "14298a760",
        "instruction": "add rsi, 30h ; '0'"
      },
      {
        "addr": "14298a764",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a767",
        "instruction": "mov rax, [rax+18h]"
      },
      {
        "addr": "14298a76b",
        "instruction": "mov rdx, rsi",
        "label": "loc_14298A76B"
      },
      {
        "addr": "14298a76e",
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
        "addr": "14298a774",
        "instruction": "nop"
      },
      {
        "addr": "14298a775",
        "instruction": "mov rax, [rbp+10h+var_28]",
        "label": "loc_14298A775"
      },
      {
        "addr": "14298a779",
        "instruction": "mov rcx, [rax]"
      },
      {
        "addr": "14298a77c",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298a77f",
        "instruction": "jz short loc_14298A78F",
        "refs": [
          {
            "addr": "0x14298a78f",
            "name": "loc_14298A78F"
          }
        ]
      },
      {
        "addr": "14298a781",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a784",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a788",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "label": "loc_14298A788",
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
        "addr": "14298a78e",
        "instruction": "nop"
      },
      {
        "addr": "14298a78f",
        "instruction": "add rsp, 40h",
        "label": "loc_14298A78F"
      },
      {
        "addr": "14298a793",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298a794",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298a795",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298a796",
        "instruction": "retn"
      },
      {
        "addr": "14298a7a0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298A7A0"
      },
      {
        "addr": "14298a7a5",
        "instruction": "push rbp"
      },
      {
        "addr": "14298a7a6",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a7a7",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a7a8",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "14298a7ac",
        "instruction": "lea rbp, [rdx+40h]"
      },
      {
        "addr": "14298a7b0",
        "instruction": "mov rax, [rbp+10h+var_28]"
      },
      {
        "addr": "14298a7b4",
        "instruction": "mov rcx, [rax]"
      },
      {
        "addr": "14298a7b7",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298a7ba",
        "instruction": "jz short loc_14298A7CA",
        "refs": [
          {
            "addr": "0x14298a7ca",
            "name": "loc_14298A7CA"
          }
        ]
      },
      {
        "addr": "14298a7bc",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a7bf",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a7c3",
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
        "addr": "14298a7c9",
        "instruction": "nop"
      },
      {
        "addr": "14298a7ca",
        "instruction": "add rsp, 20h",
        "label": "loc_14298A7CA"
      },
      {
        "addr": "14298a7ce",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298a7cf",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298a7d0",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298a7d1",
        "instruction": "retn"
      },
      {
        "addr": "14298a7e0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298A7E0"
      },
      {
        "addr": "14298a7e5",
        "instruction": "push rbp"
      },
      {
        "addr": "14298a7e6",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a7e7",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a7e8",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "14298a7ec",
        "instruction": "lea rbp, [rdx+40h]"
      },
      {
        "addr": "14298a7f0",
        "instruction": "call __std_terminate",
        "refs": [
          {
            "addr": "0x1500cbed0",
            "name": "__std_terminate"
          }
        ]
      },
      {
        "addr": "14298a7f5",
        "instruction": "int 3; Trap to Debugger",
        "comments": [
          "Trap to Debugger"
        ]
      },
      {
        "addr": "14298a800",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298A800"
      },
      {
        "addr": "14298a805",
        "instruction": "push rbp"
      },
      {
        "addr": "14298a806",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a807",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a808",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "14298a80c",
        "instruction": "lea rbp, [rdx+40h]"
      },
      {
        "addr": "14298a810",
        "instruction": "call __std_terminate",
        "refs": [
          {
            "addr": "0x1500cbed0",
            "name": "__std_terminate"
          }
        ]
      },
      {
        "addr": "14298a815",
        "instruction": "int 3; Trap to Debugger",
        "comments": [
          "Trap to Debugger"
        ]
      },
      {
        "addr": "14298a820",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298A820"
      },
      {
        "addr": "14298a825",
        "instruction": "push rbp"
      },
      {
        "addr": "14298a826",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a827",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a828",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "14298a82c",
        "instruction": "lea rbp, [rdx+40h]"
      },
      {
        "addr": "14298a830",
        "instruction": "mov rcx, [rbp+10h+var_20]"
      },
      {
        "addr": "14298a834",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298a837",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298a83b",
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
        "addr": "14298a841",
        "instruction": "nop"
      },
      {
        "addr": "14298a842",
        "instruction": "add rsp, 20h"
      },
      {
        "addr": "14298a846",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298a847",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298a848",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298a849",
        "instruction": "retn"
      },
      {
        "addr": "14298a850",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298A850"
      },
      {
        "addr": "14298a855",
        "instruction": "push rbp"
      },
      {
        "addr": "14298a856",
        "instruction": "push rsi"
      },
      {
        "addr": "14298a857",
        "instruction": "push rdi"
      },
      {
        "addr": "14298a858",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "14298a85c",
        "instruction": "lea rbp, [rdx+40h]"
      },
      {
        "addr": "14298a860",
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
        "name": "var_28",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_20",
        "offset": "0x38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_18",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x60",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x70",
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
      }
    ]
  },
  "instruction_count": 113,
  "total_instructions": 113,
  "cursor": {
    "done": true
  }
}
```
