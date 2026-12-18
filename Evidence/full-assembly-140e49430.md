# Full assembly capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Page lengths checked against instruction_count.

```json
{
  "addr": "0x140E49430",
  "pages": [
    {
      "addr": "0x140E49430",
      "asm": {
        "name": "sub_140E49430",
        "start_ea": "0x140e49430",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e49430",
            "instruction": "push r14",
            "label": "sub_140E49430"
          },
          {
            "addr": "140e49432",
            "instruction": "push rsi"
          },
          {
            "addr": "140e49433",
            "instruction": "push rdi"
          },
          {
            "addr": "140e49434",
            "instruction": "push rbx"
          },
          {
            "addr": "140e49435",
            "instruction": "sub rsp, 88h"
          },
          {
            "addr": "140e4943c",
            "instruction": "mov rdi, r9"
          },
          {
            "addr": "140e4943f",
            "instruction": "mov r14, r8"
          },
          {
            "addr": "140e49442",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "140e49445",
            "instruction": "mov rbx, rcx"
          },
          {
            "addr": "140e49448",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "140e4944b",
            "instruction": "mov rax, [rax+50h]"
          },
          {
            "addr": "140e4944f",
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
            "addr": "140e49455",
            "instruction": "cmp rax, rdi"
          },
          {
            "addr": "140e49458",
            "instruction": "jb short loc_140E4949F",
            "refs": [
              {
                "addr": "0x140e4949f",
                "name": "loc_140E4949F"
              }
            ]
          },
          {
            "addr": "140e4945a",
            "instruction": "mov rdx, [rbx+10h]"
          },
          {
            "addr": "140e4945e",
            "instruction": "add rdx, [rbx+8]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "140e49462",
            "instruction": "mov rcx, r14; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "140e49465",
            "instruction": "mov r8, rdi; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "140e49468",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "140e4946d",
            "instruction": "add [rbx+8], rdi"
          },
          {
            "addr": "140e49471",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "140e49474",
            "instruction": "movups xmmword ptr [rsi+30h], xmm0"
          },
          {
            "addr": "140e49478",
            "instruction": "movups xmmword ptr [rsi+20h], xmm0"
          },
          {
            "addr": "140e4947c",
            "instruction": "movups xmmword ptr [rsi+10h], xmm0"
          },
          {
            "addr": "140e49480",
            "instruction": "movups xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "140e49483",
            "instruction": "mov qword ptr [rsi+40h], 0"
          },
          {
            "addr": "140e4948b",
            "instruction": "mov byte ptr [rsi+40h], 1"
          },
          {
            "addr": "140e4948f",
            "instruction": "mov rax, rsi",
            "label": "loc_140E4948F"
          },
          {
            "addr": "140e49492",
            "instruction": "add rsp, 88h"
          },
          {
            "addr": "140e49499",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e4949a",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e4949b",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e4949c",
            "instruction": "pop r14"
          },
          {
            "addr": "140e4949e",
            "instruction": "retn"
          },
          {
            "addr": "140e4949f",
            "instruction": "mov [rsp+0A8h+var_78], 68h ; 'h'",
            "label": "loc_140E4949F"
          },
          {
            "addr": "140e494a7",
            "instruction": "lea rax, off_1502723F0",
            "refs": [
              {
                "addr": "0x1502723f0",
                "name": "off_1502723F0"
              }
            ]
          },
          {
            "addr": "140e494ae",
            "instruction": "mov [rsp+0A8h+var_70], rax"
          },
          {
            "addr": "140e494b3",
            "instruction": "mov [rsp+0A8h+var_68], 1"
          },
          {
            "addr": "140e494b8",
            "instruction": "lea rdi, [rsp+0A8h+var_60]"
          },
          {
            "addr": "140e494bd",
            "instruction": "lea rdx, [rsp+0A8h+var_78]"
          },
          {
            "addr": "140e494c2",
            "instruction": "lea r8, [rsp+0A8h+var_79]"
          },
          {
            "addr": "140e494c7",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e494ca",
            "instruction": "call sub_140E494F0",
            "refs": [
              {
                "addr": "0x140e494f0",
                "name": "sub_140E494F0"
              }
            ]
          },
          {
            "addr": "140e494cf",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e494d2",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e494d5",
            "instruction": "call sub_1408AF940",
            "refs": [
              {
                "addr": "0x1408af940",
                "name": "sub_1408AF940"
              }
            ]
          },
          {
            "addr": "140e494da",
            "instruction": "jmp short loc_140E4948F",
            "refs": [
              {
                "addr": "0x140e4948f",
                "name": "loc_140E4948F"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "var_79",
            "offset": "0x2f",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_78",
            "offset": "0x30",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_70",
            "offset": "0x38",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x40",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x48",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "__return_address",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "_QWORD *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          },
          {
            "name": "arg2",
            "type": "void *"
          },
          {
            "name": "arg3",
            "type": "size_t"
          }
        ]
      },
      "instruction_count": 47,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
