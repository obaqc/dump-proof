# RequestNetworkSettings writerEntry assembly capture

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Offset 0; inspect cursor for completeness.

```json
{
  "assembly": {
    "addr": "0x146C7CBB0",
    "asm": {
      "name": "sub_146C7CBB0",
      "start_ea": "0x146c7cbb0",
      "segment": ".text",
      "lines": [
        {
          "addr": "146c7cbb0",
          "instruction": "push r15",
          "label": "sub_146C7CBB0"
        },
        {
          "addr": "146c7cbb2",
          "instruction": "push r14"
        },
        {
          "addr": "146c7cbb4",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7cbb5",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7cbb6",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7cbb7",
          "instruction": "sub rsp, 20h"
        },
        {
          "addr": "146c7cbbb",
          "instruction": "mov rbx, r9"
        },
        {
          "addr": "146c7cbbe",
          "instruction": "mov rdi, r8"
        },
        {
          "addr": "146c7cbc1",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "146c7cbc4",
          "instruction": "mov r15, rcx"
        },
        {
          "addr": "146c7cbc7",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "146c7cbca",
          "instruction": "mov rax, [rax+60h]"
        },
        {
          "addr": "146c7cbce",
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
          "addr": "146c7cbd4",
          "instruction": "mov r14d, eax"
        },
        {
          "addr": "146c7cbd7",
          "instruction": "bt rbx, 20h ; ' '"
        },
        {
          "addr": "146c7cbdc",
          "instruction": "cmovb r14d, ebx"
        },
        {
          "addr": "146c7cbe0",
          "instruction": "lea rbx, [r15+30h]"
        },
        {
          "addr": "146c7cbe4",
          "instruction": "mov rax, [r15]"
        },
        {
          "addr": "146c7cbe7",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "146c7cbeb",
          "instruction": "mov rcx, r15"
        },
        {
          "addr": "146c7cbee",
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
          "addr": "146c7cbf4",
          "instruction": "lea eax, [r14-3]"
        },
        {
          "addr": "146c7cbf8",
          "instruction": "cmp eax, 2"
        },
        {
          "addr": "146c7cbfb",
          "instruction": "jb short loc_146C7CC03",
          "refs": [
            {
              "addr": "0x146c7cc03",
              "name": "loc_146C7CC03"
            }
          ]
        },
        {
          "addr": "146c7cbfd",
          "instruction": "cmp r14d, 5"
        },
        {
          "addr": "146c7cc01",
          "instruction": "jnz short loc_146C7CC1C",
          "refs": [
            {
              "addr": "0x146c7cc1c",
              "name": "loc_146C7CC1C"
            }
          ]
        },
        {
          "addr": "146c7cc03",
          "instruction": "mov rcx, rdi",
          "label": "loc_146C7CC03"
        },
        {
          "addr": "146c7cc06",
          "instruction": "mov rdx, rbx"
        },
        {
          "addr": "146c7cc09",
          "instruction": "mov r8, rsi"
        },
        {
          "addr": "146c7cc0c",
          "instruction": "add rsp, 20h"
        },
        {
          "addr": "146c7cc10",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7cc11",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7cc12",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7cc13",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7cc15",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7cc17",
          "instruction": "jmp sub_146D50BD0",
          "refs": [
            {
              "addr": "0x146d50bd0",
              "name": "sub_146D50BD0"
            }
          ]
        },
        {
          "addr": "146c7cc1c",
          "instruction": "mov edx, [rbx]",
          "label": "loc_146C7CC1C"
        },
        {
          "addr": "146c7cc1e",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "146c7cc21",
          "instruction": "mov rax, [rax+40h]"
        },
        {
          "addr": "146c7cc25",
          "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
          "refs": [
            {
              "addr": "0x150cc7010",
              "name": "__guard_dispatch_icall_fptr"
            }
          ]
        },
        {
          "addr": "146c7cc2c",
          "instruction": "lea r8, dword_15087C914",
          "refs": [
            {
              "addr": "0x15087c914",
              "name": "dword_15087C914"
            }
          ]
        },
        {
          "addr": "146c7cc33",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "146c7cc36",
          "instruction": "xor r9d, r9d"
        },
        {
          "addr": "146c7cc39",
          "instruction": "add rsp, 20h"
        },
        {
          "addr": "146c7cc3d",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7cc3e",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7cc3f",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7cc40",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7cc42",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7cc44",
          "instruction": "jmp r10"
        }
      ],
      "stack_frame": [
        {
          "name": "__return_address",
          "offset": "0x48",
          "size": "0x8",
          "type": "_UNKNOWN *"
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
        },
        {
          "name": "arg2",
          "type": "__int64"
        },
        {
          "name": "arg3",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 50,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  }
}
```
