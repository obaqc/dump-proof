# LAN dispatcher assembly 0x1429A6370 offset 1200

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429a6370",
  "asm": {
    "name": "sub_1429A6370",
    "start_ea": "0x1429a6370",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429a7915",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a791c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7921",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a7928",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a792d",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7932",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7936",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7937",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7938",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7939",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a793b",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a793d",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a793f",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7941",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7942",
        "instruction": "retn"
      },
      {
        "addr": "1429a7950",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7950"
      },
      {
        "addr": "1429a7955",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7956",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7958",
        "instruction": "push r14"
      },
      {
        "addr": "1429a795a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a795c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a795e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a795f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7960",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7961",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7965",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a796c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7971",
        "instruction": "lea rcx, [rbp+2C0h+var_168]"
      },
      {
        "addr": "1429a7978",
        "instruction": "call sub_14299F2D0",
        "refs": [
          {
            "addr": "0x14299f2d0",
            "name": "sub_14299F2D0"
          }
        ]
      },
      {
        "addr": "1429a797d",
        "instruction": "lea rcx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a7984",
        "instruction": "call sub_14299F3A0",
        "refs": [
          {
            "addr": "0x14299f3a0",
            "name": "sub_14299F3A0"
          }
        ]
      },
      {
        "addr": "1429a7989",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a798e",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7992",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7993",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7994",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7995",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7997",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7999",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a799b",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a799d",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a799e",
        "instruction": "retn"
      },
      {
        "addr": "1429a79a0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A79A0"
      },
      {
        "addr": "1429a79a5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a79a6",
        "instruction": "push r15"
      },
      {
        "addr": "1429a79a8",
        "instruction": "push r14"
      },
      {
        "addr": "1429a79aa",
        "instruction": "push r13"
      },
      {
        "addr": "1429a79ac",
        "instruction": "push r12"
      },
      {
        "addr": "1429a79ae",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a79af",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a79b0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a79b1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a79b5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a79bc",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a79c1",
        "instruction": "movsx rcx, [rbp+2C0h+var_178]"
      },
      {
        "addr": "1429a79c9",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429a79cc",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a79d3",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "1429a79d8",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a79dd",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a79e1",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a79e2",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a79e3",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a79e4",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a79e6",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a79e8",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a79ea",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a79ec",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a79ed",
        "instruction": "retn"
      },
      {
        "addr": "1429a79f0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A79F0"
      },
      {
        "addr": "1429a79f5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a79f6",
        "instruction": "push r15"
      },
      {
        "addr": "1429a79f8",
        "instruction": "push r14"
      },
      {
        "addr": "1429a79fa",
        "instruction": "push r13"
      },
      {
        "addr": "1429a79fc",
        "instruction": "push r12"
      },
      {
        "addr": "1429a79fe",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a79ff",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7a00",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7a01",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7a05",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7a0c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7a11",
        "instruction": "movsx rcx, [rbp+2C0h+var_178]"
      },
      {
        "addr": "1429a7a19",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429a7a1c",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a7a23",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "1429a7a28",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7a2d",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7a31",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7a32",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7a33",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7a34",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7a36",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7a38",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7a3a",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7a3c",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7a3d",
        "instruction": "retn"
      },
      {
        "addr": "1429a7a40",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7A40"
      },
      {
        "addr": "1429a7a45",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7a46",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7a48",
        "instruction": "push r14"
      },
      {
        "addr": "1429a7a4a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a7a4c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a7a4e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a7a4f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7a50",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7a51",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7a55",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7a5c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7a61",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a7a68",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a7a6d",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7a72",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7a76",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7a77",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7a78",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7a79",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7a7b",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7a7d",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7a7f",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7a81",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7a82",
        "instruction": "retn"
      },
      {
        "addr": "1429a7a90",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7A90"
      },
      {
        "addr": "1429a7a95",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7a96",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7a98",
        "instruction": "push r14"
      },
      {
        "addr": "1429a7a9a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a7a9c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a7a9e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a7a9f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7aa0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7aa1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7aa5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7aac",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7ab1",
        "instruction": "movsx rcx, [rbp+2C0h+var_78]"
      },
      {
        "addr": "1429a7ab9",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429a7abc",
        "instruction": "lea rdx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a7ac3",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "1429a7ac8",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7acd",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7ad1",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7ad2",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7ad3",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7ad4",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7ad6",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7ad8",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7ada",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7adc",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7add",
        "instruction": "retn"
      },
      {
        "addr": "1429a7ae0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7AE0"
      },
      {
        "addr": "1429a7ae5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7ae6",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7ae8",
        "instruction": "push r14"
      },
      {
        "addr": "1429a7aea",
        "instruction": "push r13"
      },
      {
        "addr": "1429a7aec",
        "instruction": "push r12"
      },
      {
        "addr": "1429a7aee",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a7aef",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7af0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7af1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7af5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7afc",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7b01",
        "instruction": "movsx rcx, [rbp+2C0h+var_178]"
      },
      {
        "addr": "1429a7b09",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429a7b0c",
        "instruction": "lea rdx, [rbp+2C0h+var_1E0]"
      },
      {
        "addr": "1429a7b13",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "1429a7b18",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7b1d",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7b21",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7b22",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7b23",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7b24",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7b26",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7b28",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7b2a",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7b2c",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7b2d",
        "instruction": "retn"
      },
      {
        "addr": "1429a7b30",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7B30"
      },
      {
        "addr": "1429a7b35",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7b36",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7b38",
        "instruction": "push r14"
      },
      {
        "addr": "1429a7b3a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a7b3c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a7b3e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a7b3f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7b40",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7b41",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7b45",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7b4c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7b51",
        "instruction": "mov edx, 50h ; 'P'"
      },
      {
        "addr": "1429a7b56",
        "instruction": "mov rcx, [rbp+2C0h+var_60]"
      },
      {
        "addr": "1429a7b5d",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429a7b62",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7b67",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7b6b",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7b6c",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7b6d",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7b6e",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7b70",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7b72",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7b74",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7b76",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7b77",
        "instruction": "retn"
      },
      {
        "addr": "1429a7b80",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7B80"
      },
      {
        "addr": "1429a7b85",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7b86",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7b88",
        "instruction": "push r14"
      },
      {
        "addr": "1429a7b8a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a7b8c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a7b8e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a7b8f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7b90",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7b91",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7b95",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7b9c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7ba1",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a7ba8",
        "instruction": "call sub_142968D50",
        "refs": [
          {
            "addr": "0x142968d50",
            "name": "sub_142968D50"
          }
        ]
      },
      {
        "addr": "1429a7bad",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7bb2",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7bb6",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7bb7",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7bb8",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7bb9",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a7bbb",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a7bbd",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a7bbf",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a7bc1",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a7bc2",
        "instruction": "retn"
      },
      {
        "addr": "1429a7bd0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7BD0"
      },
      {
        "addr": "1429a7bd5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7bd6",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7bd8",
        "instruction": "push r14"
      },
      {
        "addr": "1429a7bda",
        "instruction": "push r13"
      },
      {
        "addr": "1429a7bdc",
        "instruction": "push r12"
      },
      {
        "addr": "1429a7bde",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a7bdf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7be0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7be1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7be5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a7bec",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7bf1",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a7bf8",
        "instruction": "call sub_14296F7B0",
        "refs": [
          {
            "addr": "0x14296f7b0",
            "name": "sub_14296F7B0"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "var_320",
        "offset": "0x78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_318",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_308",
        "offset": "0x90",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0xc0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2D0",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0xd8",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2B8",
        "offset": "0xe0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2A8",
        "offset": "0xf0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2A0",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x108",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_288",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_280",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_278",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_270",
        "offset": "0x128",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_260",
        "offset": "0x138",
        "size": "0x1c",
        "type": "_BYTE[28]"
      },
      {
        "name": "var_240",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x168",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x188",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_208",
        "offset": "0x190",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_200",
        "offset": "0x198",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1F8",
        "offset": "0x1a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0x1b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1E0",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1D0",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0x1e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_190",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_180",
        "offset": "0x218",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_178",
        "offset": "0x220",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_170",
        "offset": "0x228",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_168",
        "offset": "0x230",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_138",
        "offset": "0x260",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x270",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_118",
        "offset": "0x280",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x290",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x298",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_F8",
        "offset": "0x2a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x2b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x2c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C0",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x2f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_90",
        "offset": "0x308",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_80",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x320",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_68",
        "offset": "0x330",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x338",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x340",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x398",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x3a0",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x3b0",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "void",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD **"
      },
      {
        "name": "arg1",
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "unsigned __int16 **"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1503,
  "cursor": {
    "next": 1440
  }
}
```
