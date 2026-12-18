# Provider secondary caller prefix and entry

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Prefix only; not a complete function capture.

```json
{
  "entry": {
    "result": [
      {
        "addr": "0x1505B3F20",
        "data": "0x0 0x32 0x95 0x47 0x1 0x0 0x0 0x0"
      }
    ]
  },
  "prefix": {
    "addr": "0x147953200",
    "asm": {
      "name": "sub_147953200",
      "start_ea": "0x147953200",
      "segment": ".text",
      "lines": [
        {
          "addr": "147953200",
          "instruction": "push rbp",
          "label": "sub_147953200"
        },
        {
          "addr": "147953201",
          "instruction": "push r15"
        },
        {
          "addr": "147953203",
          "instruction": "push r14"
        },
        {
          "addr": "147953205",
          "instruction": "push r13"
        },
        {
          "addr": "147953207",
          "instruction": "push r12"
        },
        {
          "addr": "147953209",
          "instruction": "push rsi"
        },
        {
          "addr": "14795320a",
          "instruction": "push rdi"
        },
        {
          "addr": "14795320b",
          "instruction": "push rbx"
        },
        {
          "addr": "14795320c",
          "instruction": "sub rsp, 1D8h"
        },
        {
          "addr": "147953213",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "14795321b",
          "instruction": "movaps [rbp+190h+var_50], xmm6"
        },
        {
          "addr": "147953222",
          "instruction": "mov [rbp+190h+var_58], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "14795322d",
          "instruction": "mov rdi, r8"
        },
        {
          "addr": "147953230",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "147953233",
          "instruction": "mov rbx, rcx"
        },
        {
          "addr": "147953236",
          "instruction": "mov rax, [r8+8]"
        },
        {
          "addr": "14795323a",
          "instruction": "mov qword ptr [r8+8], 0"
        },
        {
          "addr": "147953242",
          "instruction": "mov rcx, [rcx+0A90h]"
        },
        {
          "addr": "147953249",
          "instruction": "mov [rbx+0A90h], rax"
        },
        {
          "addr": "147953250",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "147953253",
          "instruction": "jz short loc_147953266",
          "refs": [
            {
              "addr": "0x147953266",
              "name": "loc_147953266"
            }
          ]
        },
        {
          "addr": "147953255",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147953258",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "14795325b",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "147953260",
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
          "addr": "147953266",
          "instruction": "cmp byte ptr [rdi+10h], 0",
          "label": "loc_147953266"
        },
        {
          "addr": "14795326a",
          "instruction": "jnz short loc_14795327F",
          "refs": [
            {
              "addr": "0x14795327f",
              "name": "loc_14795327F"
            }
          ]
        },
        {
          "addr": "14795326c",
          "instruction": "cmp byte ptr [rbx+0D00h], 1"
        },
        {
          "addr": "147953273",
          "instruction": "jnz short loc_14795327F",
          "refs": [
            {
              "addr": "0x14795327f",
              "name": "loc_14795327F"
            }
          ]
        },
        {
          "addr": "147953275",
          "instruction": "movzx eax, byte ptr [rdi+11h]"
        },
        {
          "addr": "147953279",
          "instruction": "mov [rbx+0CF8h], al"
        },
        {
          "addr": "14795327f",
          "instruction": "mov [rbp+190h+var_60], rdi",
          "label": "loc_14795327F"
        },
        {
          "addr": "147953286",
          "instruction": "mov rcx, [rbx+130h]"
        },
        {
          "addr": "14795328d",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147953290",
          "instruction": "mov rax, [rax+0F8h]"
        },
        {
          "addr": "147953297",
          "instruction": "mov dl, 1",
          "label": "loc_147953297"
        },
        {
          "addr": "147953299",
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
          "addr": "14795329f",
          "instruction": "nop"
        },
        {
          "addr": "1479532a0",
          "instruction": "mov rcx, [rbx+130h]"
        },
        {
          "addr": "1479532a7",
          "instruction": "mov rax, [rcx]"
        }
      ],
      "stack_frame": [
        {
          "name": "Reserved",
          "offset": "0x210",
          "size": "0x8",
          "type": "uintptr_t"
        },
        {
          "name": "var_1E8",
          "offset": "0x218",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_1E0",
          "offset": "0x220",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_1D8",
          "offset": "0x228",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_1D0",
          "offset": "0x230",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_1C8",
          "offset": "0x238",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_1C0",
          "offset": "0x240",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1B0",
          "offset": "0x250",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_1A8",
          "offset": "0x258",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_1A0",
          "offset": "0x260",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_190",
          "offset": "0x270",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_178",
          "offset": "0x288",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_170",
          "offset": "0x290",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_168",
          "offset": "0x298",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_160",
          "offset": "0x2a0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_150",
          "offset": "0x2b0",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_120",
          "offset": "0x2e0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_110",
          "offset": "0x2f0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_E0",
          "offset": "0x320",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_D0",
          "offset": "0x330",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_C0",
          "offset": "0x340",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_A8",
          "offset": "0x358",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A0",
          "offset": "0x360",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_90",
          "offset": "0x370",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_88",
          "offset": "0x378",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0x398",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0x3a0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_58",
          "offset": "0x3a8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x3b0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x400",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x408",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x418",
          "size": "0x8",
          "type": "_QWORD"
        }
      ],
      "return_type": "_QWORD *",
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
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 40,
    "total_instructions": null,
    "cursor": {
      "next": 40
    }
  }
}
```
