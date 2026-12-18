# NetherNet assembly 0x1429A80B0 offset 720

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429A80B0",
  "asm": {
    "name": "sub_1429A80B0",
    "start_ea": "0x1429a80b0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429a8c9e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8c9f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8ca0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8ca1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8ca5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8cac",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8cb1",
        "instruction": "mov rsi, [rbp+130h+var_68]"
      },
      {
        "addr": "1429a8cb8",
        "instruction": "mov rdi, [rbp+130h+var_60]"
      },
      {
        "addr": "1429a8cbf",
        "instruction": "lea rcx, [rsi+rdi]"
      },
      {
        "addr": "1429a8cc3",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a8cc8",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "1429a8ccb",
        "instruction": "jz short loc_1429A8CE2",
        "refs": [
          {
            "addr": "0x1429a8ce2",
            "name": "loc_1429A8CE2"
          }
        ]
      },
      {
        "addr": "1429a8ccd",
        "instruction": "nop dword ptr [rax]"
      },
      {
        "addr": "1429a8cd0",
        "instruction": "mov rcx, rsi",
        "label": "loc_1429A8CD0"
      },
      {
        "addr": "1429a8cd3",
        "instruction": "call sub_14020EFF0",
        "refs": [
          {
            "addr": "0x14020eff0",
            "name": "sub_14020EFF0"
          }
        ]
      },
      {
        "addr": "1429a8cd8",
        "instruction": "add rsi, 70h ; 'p'"
      },
      {
        "addr": "1429a8cdc",
        "instruction": "add rdi, 0FFFFFFFFFFFFFF90h"
      },
      {
        "addr": "1429a8ce0",
        "instruction": "jnz short loc_1429A8CD0",
        "refs": [
          {
            "addr": "0x1429a8cd0",
            "name": "loc_1429A8CD0"
          }
        ]
      },
      {
        "addr": "1429a8ce2",
        "instruction": "movaps xmm6, [rsp+80h+var_50]",
        "label": "loc_1429A8CE2"
      },
      {
        "addr": "1429a8ce7",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8ceb",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8cec",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8ced",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8cee",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8cf0",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8cf2",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8cf4",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8cf6",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8cf7",
        "instruction": "retn"
      },
      {
        "addr": "1429a8d00",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8D00"
      },
      {
        "addr": "1429a8d05",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8d06",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8d08",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8d0a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8d0c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a8d0e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8d0f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8d10",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8d11",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8d15",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8d1c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8d21",
        "instruction": "mov rax, [rbp+130h+var_78]"
      },
      {
        "addr": "1429a8d28",
        "instruction": "mov rdi, [rbp+130h+var_60]"
      },
      {
        "addr": "1429a8d2f",
        "instruction": "lea rcx, [rdi+rax]"
      },
      {
        "addr": "1429a8d33",
        "instruction": "add rcx, 70h ; 'p'"
      },
      {
        "addr": "1429a8d37",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a8d3c",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "1429a8d3f",
        "instruction": "mov rsi, [rbp+130h+Src]"
      },
      {
        "addr": "1429a8d43",
        "instruction": "jz short loc_1429A8D62",
        "refs": [
          {
            "addr": "0x1429a8d62",
            "name": "loc_1429A8D62"
          }
        ]
      },
      {
        "addr": "1429a8d45",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429a8d50",
        "instruction": "mov rcx, rsi",
        "label": "loc_1429A8D50"
      },
      {
        "addr": "1429a8d53",
        "instruction": "call sub_14020EFF0",
        "refs": [
          {
            "addr": "0x14020eff0",
            "name": "sub_14020EFF0"
          }
        ]
      },
      {
        "addr": "1429a8d58",
        "instruction": "add rsi, 70h ; 'p'"
      },
      {
        "addr": "1429a8d5c",
        "instruction": "add rdi, 0FFFFFFFFFFFFFF90h"
      },
      {
        "addr": "1429a8d60",
        "instruction": "jnz short loc_1429A8D50",
        "refs": [
          {
            "addr": "0x1429a8d50",
            "name": "loc_1429A8D50"
          }
        ]
      },
      {
        "addr": "1429a8d62",
        "instruction": "movaps xmm6, [rsp+80h+var_50]",
        "label": "loc_1429A8D62"
      },
      {
        "addr": "1429a8d67",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8d6b",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8d6c",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8d6d",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8d6e",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8d70",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8d72",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8d74",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8d76",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8d77",
        "instruction": "retn"
      },
      {
        "addr": "1429a8d80",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8D80"
      },
      {
        "addr": "1429a8d85",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8d86",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8d88",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8d8a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8d8c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a8d8e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8d8f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8d90",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8d91",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8d95",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8d9c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8da1",
        "instruction": "mov rcx, rbp"
      },
      {
        "addr": "1429a8da4",
        "instruction": "call sub_14299F9F0",
        "refs": [
          {
            "addr": "0x14299f9f0",
            "name": "sub_14299F9F0"
          }
        ]
      },
      {
        "addr": "1429a8da9",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a8dae",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8db2",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8db3",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8db4",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8db5",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8db7",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8db9",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8dbb",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8dbd",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8dbe",
        "instruction": "retn"
      },
      {
        "addr": "1429a8dc0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8DC0"
      },
      {
        "addr": "1429a8dc5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8dc6",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8dc8",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8dca",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8dcc",
        "instruction": "push r12"
      },
      {
        "addr": "1429a8dce",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8dcf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8dd0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8dd1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8dd5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8ddc",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8de1",
        "instruction": "lea rcx, [rbp+130h+var_B0]"
      },
      {
        "addr": "1429a8de8",
        "instruction": "call sub_142968E20",
        "refs": [
          {
            "addr": "0x142968e20",
            "name": "sub_142968E20"
          }
        ]
      },
      {
        "addr": "1429a8ded",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a8df2",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8df6",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8df7",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8df8",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8df9",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8dfb",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8dfd",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8dff",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8e01",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8e02",
        "instruction": "retn"
      },
      {
        "addr": "1429a8e10",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8E10"
      },
      {
        "addr": "1429a8e15",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8e16",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8e18",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8e1a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8e1c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a8e1e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8e1f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8e20",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8e21",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8e25",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8e2c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8e31",
        "instruction": "lea rcx, [rbp+130h+var_B0]"
      },
      {
        "addr": "1429a8e38",
        "instruction": "call sub_142968E20",
        "refs": [
          {
            "addr": "0x142968e20",
            "name": "sub_142968E20"
          }
        ]
      },
      {
        "addr": "1429a8e3d",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a8e42",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8e46",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8e47",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8e48",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8e49",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8e4b",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8e4d",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8e4f",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8e51",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8e52",
        "instruction": "retn"
      },
      {
        "addr": "1429a8e60",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A8E60"
      },
      {
        "addr": "1429a8e65",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a8e66",
        "instruction": "push r15"
      },
      {
        "addr": "1429a8e68",
        "instruction": "push r14"
      },
      {
        "addr": "1429a8e6a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a8e6c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a8e6e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a8e6f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a8e70",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a8e71",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a8e75",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a8e7c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a8e81",
        "instruction": "mov rcx, rbp"
      },
      {
        "addr": "1429a8e84",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a8e89",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a8e8e",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a8e92",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a8e93",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a8e94",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a8e95",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a8e97",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a8e99",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a8e9b",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a8e9d",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a8e9e",
        "instruction": "retn"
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
        "name": "var_188",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_178",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_170",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_168",
        "offset": "0xa0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_160",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_150",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_148",
        "offset": "0xc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_138",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_130",
        "offset": "0xd8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0xe8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_110",
        "offset": "0xf8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_100",
        "offset": "0x108",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x128",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x130",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x138",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Src",
        "offset": "0x140",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_C0",
        "offset": "0x148",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x150",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x168",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_90",
        "offset": "0x178",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_78",
        "offset": "0x190",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x198",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x1a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x1a8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x1b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x208",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x210",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x220",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64 *"
      }
    ]
  },
  "instruction_count": 166,
  "total_instructions": 886,
  "cursor": {
    "done": true
  }
}
```
