# NetherNet assembly 0x1429AD6A0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 189; declared 189.

```json
{
  "addr": "0x1429AD6A0",
  "asm": {
    "name": "sub_1429AD6A0",
    "start_ea": "0x1429ad6a0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429ad6a0",
        "instruction": "push rbp",
        "label": "sub_1429AD6A0"
      },
      {
        "addr": "1429ad6a1",
        "instruction": "push r15"
      },
      {
        "addr": "1429ad6a3",
        "instruction": "push r14"
      },
      {
        "addr": "1429ad6a5",
        "instruction": "push r13"
      },
      {
        "addr": "1429ad6a7",
        "instruction": "push r12"
      },
      {
        "addr": "1429ad6a9",
        "instruction": "push rsi"
      },
      {
        "addr": "1429ad6aa",
        "instruction": "push rdi"
      },
      {
        "addr": "1429ad6ab",
        "instruction": "push rbx"
      },
      {
        "addr": "1429ad6ac",
        "instruction": "sub rsp, 68h"
      },
      {
        "addr": "1429ad6b0",
        "instruction": "lea rbp, [rsp+60h]"
      },
      {
        "addr": "1429ad6b5",
        "instruction": "mov [rbp+40h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "1429ad6bd",
        "instruction": "mov rsi, [rcx+8]"
      },
      {
        "addr": "1429ad6c1",
        "instruction": "mov rbx, [r8]"
      },
      {
        "addr": "1429ad6c4",
        "instruction": "cmp rbx, 1"
      },
      {
        "addr": "1429ad6c8",
        "instruction": "ja short loc_1429AD73C",
        "refs": [
          {
            "addr": "0x1429ad73c",
            "name": "loc_1429AD73C"
          }
        ]
      },
      {
        "addr": "1429ad6ca",
        "instruction": "mov [rbp+40h+var_78], rbx"
      },
      {
        "addr": "1429ad6ce",
        "instruction": "mov [rbp+40h+var_68], 4"
      },
      {
        "addr": "1429ad6d6",
        "instruction": "lea rax, [rbp+40h+var_78]"
      },
      {
        "addr": "1429ad6da",
        "instruction": "mov [rbp+40h+var_60], rax"
      },
      {
        "addr": "1429ad6de",
        "instruction": "lea rax, aReceivedMalfor_0; \"Received malformed unordered packet wit\"...",
        "refs": [
          {
            "addr": "0x15087b401",
            "name": "aReceivedMalfor_0",
            "string": "Received malformed unordered packet with size {}, closing session"
          }
        ]
      },
      {
        "addr": "1429ad6e5",
        "instruction": "mov [rbp+40h+var_58], rax"
      },
      {
        "addr": "1429ad6e9",
        "instruction": "mov [rbp+40h+var_50], 41h ; 'A'"
      },
      {
        "addr": "1429ad6f1",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1429ad6f4",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429ad6f8",
        "instruction": "lea r8, [rbp+40h+var_58]"
      },
      {
        "addr": "1429ad6fc",
        "instruction": "lea r9, [rbp+40h+var_68]"
      },
      {
        "addr": "1429ad700",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429ad703",
        "instruction": "mov edx, 2"
      },
      {
        "addr": "1429ad708",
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
        "addr": "1429ad70e",
        "instruction": "mov rcx, [rsi+2F8h]"
      },
      {
        "addr": "1429ad715",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429ad718",
        "instruction": "jz short loc_1429AD72B",
        "refs": [
          {
            "addr": "0x1429ad72b",
            "name": "loc_1429AD72B"
          }
        ]
      },
      {
        "addr": "1429ad71a",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429ad71d",
        "instruction": "mov rax, [rax+0B0h]"
      },
      {
        "addr": "1429ad724",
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
        "addr": "1429ad72a",
        "instruction": "nop"
      },
      {
        "addr": "1429ad72b",
        "instruction": "add rsp, 68h",
        "label": "loc_1429AD72B"
      },
      {
        "addr": "1429ad72f",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429ad730",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429ad731",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429ad732",
        "instruction": "pop r12"
      },
      {
        "addr": "1429ad734",
        "instruction": "pop r13"
      },
      {
        "addr": "1429ad736",
        "instruction": "pop r14"
      },
      {
        "addr": "1429ad738",
        "instruction": "pop r15"
      },
      {
        "addr": "1429ad73a",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429ad73b",
        "instruction": "retn"
      },
      {
        "addr": "1429ad73c",
        "instruction": "mov rdi, [rdx]",
        "label": "loc_1429AD73C"
      },
      {
        "addr": "1429ad73f",
        "instruction": "lea r14, [rsi+38h]"
      },
      {
        "addr": "1429ad743",
        "instruction": "mov rcx, r14; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429ad746",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "1429ad74b",
        "instruction": "test eax, eax"
      },
      {
        "addr": "1429ad74d",
        "instruction": "jnz loc_1429AD8FC",
        "refs": [
          {
            "addr": "0x1429ad8fc",
            "name": "loc_1429AD8FC"
          }
        ]
      },
      {
        "addr": "1429ad753",
        "instruction": "mov [rbp+40h+var_48], r14"
      },
      {
        "addr": "1429ad757",
        "instruction": "cmp dword ptr [rsi+84h], 7FFFFFFFh"
      },
      {
        "addr": "1429ad761",
        "instruction": "jz loc_1429AD906",
        "refs": [
          {
            "addr": "0x1429ad906",
            "name": "loc_1429AD906"
          }
        ]
      },
      {
        "addr": "1429ad767",
        "instruction": "mov r15, [rsi+98h]"
      },
      {
        "addr": "1429ad76e",
        "instruction": "mov rax, [rsi+0A8h]"
      },
      {
        "addr": "1429ad775",
        "instruction": "lea rcx, [rax+1]"
      },
      {
        "addr": "1429ad779",
        "instruction": "cmp r15, rcx"
      },
      {
        "addr": "1429ad77c",
        "instruction": "ja short loc_1429AD799",
        "refs": [
          {
            "addr": "0x1429ad799",
            "name": "loc_1429AD799"
          }
        ]
      },
      {
        "addr": "1429ad77e",
        "instruction": "lea rcx, [rsi+88h]"
      },
      {
        "addr": "1429ad785",
        "instruction": "call sub_140C13CE0",
        "label": "loc_1429AD785",
        "refs": [
          {
            "addr": "0x140c13ce0",
            "name": "sub_140C13CE0"
          }
        ]
      },
      {
        "addr": "1429ad78a",
        "instruction": "nop"
      },
      {
        "addr": "1429ad78b",
        "instruction": "mov r15, [rsi+98h]"
      },
      {
        "addr": "1429ad792",
        "instruction": "mov rax, [rsi+0A8h]"
      },
      {
        "addr": "1429ad799",
        "instruction": "dec r15",
        "label": "loc_1429AD799"
      },
      {
        "addr": "1429ad79c",
        "instruction": "mov r13, [rsi+0A0h]"
      },
      {
        "addr": "1429ad7a3",
        "instruction": "and r13, r15"
      },
      {
        "addr": "1429ad7a6",
        "instruction": "mov [rsi+0A0h], r13"
      },
      {
        "addr": "1429ad7ad",
        "instruction": "add r13, rax"
      },
      {
        "addr": "1429ad7b0",
        "instruction": "and r15, r13"
      },
      {
        "addr": "1429ad7b3",
        "instruction": "mov rax, [rsi+90h]"
      },
      {
        "addr": "1429ad7ba",
        "instruction": "mov r12, [rax+r15*8]"
      },
      {
        "addr": "1429ad7be",
        "instruction": "test r12, r12"
      },
      {
        "addr": "1429ad7c1",
        "instruction": "jnz short loc_1429AD80C",
        "refs": [
          {
            "addr": "0x1429ad80c",
            "name": "loc_1429AD80C"
          }
        ]
      },
      {
        "addr": "1429ad7c3",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429ad7ca",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429ad7cd",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429ad7d1",
        "instruction": "mov edx, 18h"
      },
      {
        "addr": "1429ad7d6",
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
        "addr": "1429ad7dc",
        "instruction": "nop"
      },
      {
        "addr": "1429ad7dd",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "1429ad7e0",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429ad7e3",
        "instruction": "jz loc_1429AD8EC",
        "refs": [
          {
            "addr": "0x1429ad8ec",
            "name": "loc_1429AD8EC"
          }
        ]
      },
      {
        "addr": "1429ad7e9",
        "instruction": "mov rax, [rsi+90h]",
        "label": "loc_1429AD7E9"
      },
      {
        "addr": "1429ad7f0",
        "instruction": "mov [rax+r15*8], r14"
      },
      {
        "addr": "1429ad7f4",
        "instruction": "mov rax, [rsi+90h]"
      },
      {
        "addr": "1429ad7fb",
        "instruction": "mov rcx, [rsi+98h]"
      },
      {
        "addr": "1429ad802",
        "instruction": "dec rcx"
      },
      {
        "addr": "1429ad805",
        "instruction": "and rcx, r13"
      },
      {
        "addr": "1429ad808",
        "instruction": "mov r12, [rax+rcx*8]"
      },
      {
        "addr": "1429ad80c",
        "instruction": "xorps xmm0, xmm0",
        "label": "loc_1429AD80C"
      },
      {
        "addr": "1429ad80f",
        "instruction": "movups xmmword ptr [r12], xmm0"
      },
      {
        "addr": "1429ad814",
        "instruction": "mov qword ptr [r12+10h], 0"
      },
      {
        "addr": "1429ad81d",
        "instruction": "test rbx, rbx"
      },
      {
        "addr": "1429ad820",
        "instruction": "jle loc_1429AD91B",
        "refs": [
          {
            "addr": "0x1429ad91b",
            "name": "loc_1429AD91B"
          }
        ]
      },
      {
        "addr": "1429ad826",
        "instruction": "lea r14, [rbx-1]"
      },
      {
        "addr": "1429ad82a",
        "instruction": "cmp rbx, 1001h"
      },
      {
        "addr": "1429ad831",
        "instruction": "jb short loc_1429AD868",
        "refs": [
          {
            "addr": "0x1429ad868",
            "name": "loc_1429AD868"
          }
        ]
      },
      {
        "addr": "1429ad833",
        "instruction": "add rbx, 26h ; '&'"
      },
      {
        "addr": "1429ad837",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429ad83e",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429ad841",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429ad845",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "1429ad848",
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
        "addr": "1429ad84e",
        "instruction": "nop"
      },
      {
        "addr": "1429ad84f",
        "instruction": "mov r15, rax"
      },
      {
        "addr": "1429ad852",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429ad855",
        "instruction": "jz short loc_1429AD8D0",
        "refs": [
          {
            "addr": "0x1429ad8d0",
            "name": "loc_1429AD8D0"
          }
        ]
      },
      {
        "addr": "1429ad857",
        "instruction": "mov rax, r15",
        "label": "loc_1429AD857"
      },
      {
        "addr": "1429ad85a",
        "instruction": "add r15, 27h ; '''"
      },
      {
        "addr": "1429ad85e",
        "instruction": "and r15, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "1429ad862",
        "instruction": "mov [r15-8], rax"
      },
      {
        "addr": "1429ad866",
        "instruction": "jmp short loc_1429AD888",
        "refs": [
          {
            "addr": "0x1429ad888",
            "name": "loc_1429AD888"
          }
        ]
      },
      {
        "addr": "1429ad868",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "label": "loc_1429AD868",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429ad86f",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429ad872",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429ad876",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "1429ad879",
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
        "addr": "1429ad87f",
        "instruction": "nop"
      },
      {
        "addr": "1429ad880",
        "instruction": "mov r15, rax",
        "label": "loc_1429AD880"
      },
      {
        "addr": "1429ad883",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429ad886",
        "instruction": "jz short loc_1429AD8DE",
        "refs": [
          {
            "addr": "0x1429ad8de",
            "name": "loc_1429AD8DE"
          }
        ]
      },
      {
        "addr": "1429ad888",
        "instruction": "inc rdi",
        "label": "loc_1429AD888"
      },
      {
        "addr": "1429ad88b",
        "instruction": "mov [r12], r15"
      },
      {
        "addr": "1429ad88f",
        "instruction": "mov [r12+8], r15"
      },
      {
        "addr": "1429ad894",
        "instruction": "lea rbx, [r15+r14]"
      },
      {
        "addr": "1429ad898",
        "instruction": "mov [r12+10h], rbx"
      },
      {
        "addr": "1429ad89d",
        "instruction": "mov rcx, r15; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429ad8a0",
        "instruction": "mov rdx, rdi; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429ad8a3",
        "instruction": "mov r8, r14; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "1429ad8a6",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "1429ad8ab",
        "instruction": "mov [r12+8], rbx"
      },
      {
        "addr": "1429ad8b0",
        "instruction": "inc qword ptr [rsi+0A8h]"
      },
      {
        "addr": "1429ad8b7",
        "instruction": "mov rcx, [rbp+40h+var_48]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429ad8bb",
        "instruction": "add rsp, 68h"
      },
      {
        "addr": "1429ad8bf",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429ad8c0",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429ad8c1",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429ad8c2",
        "instruction": "pop r12"
      },
      {
        "addr": "1429ad8c4",
        "instruction": "pop r13"
      },
      {
        "addr": "1429ad8c6",
        "instruction": "pop r14"
      },
      {
        "addr": "1429ad8c8",
        "instruction": "pop r15"
      },
      {
        "addr": "1429ad8ca",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429ad8cb",
        "instruction": "jmp _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "1429ad8d0",
        "instruction": "mov rcx, rbx",
        "label": "loc_1429AD8D0"
      },
      {
        "addr": "1429ad8d3",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429ad8d8",
        "instruction": "nop"
      },
      {
        "addr": "1429ad8d9",
        "instruction": "jmp loc_1429AD857",
        "refs": [
          {
            "addr": "0x1429ad857",
            "name": "loc_1429AD857"
          }
        ]
      },
      {
        "addr": "1429ad8de",
        "instruction": "mov rcx, r14",
        "label": "loc_1429AD8DE"
      },
      {
        "addr": "1429ad8e1",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429ad8e6",
        "instruction": "nop"
      },
      {
        "addr": "1429ad8e7",
        "instruction": "xor r15d, r15d"
      },
      {
        "addr": "1429ad8ea",
        "instruction": "jmp short loc_1429AD888",
        "refs": [
          {
            "addr": "0x1429ad888",
            "name": "loc_1429AD888"
          }
        ]
      },
      {
        "addr": "1429ad8ec",
        "instruction": "mov ecx, 18h",
        "label": "loc_1429AD8EC"
      },
      {
        "addr": "1429ad8f1",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429ad8f6",
        "instruction": "nop"
      },
      {
        "addr": "1429ad8f7",
        "instruction": "jmp loc_1429AD7E9",
        "label": "loc_1429AD8F7",
        "refs": [
          {
            "addr": "0x1429ad7e9",
            "name": "loc_1429AD7E9"
          }
        ]
      },
      {
        "addr": "1429ad8fc",
        "instruction": "mov ecx, 5; int",
        "label": "loc_1429AD8FC",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429ad901",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "1429ad906",
        "instruction": "mov dword ptr [rsi+84h], 7FFFFFFEh",
        "label": "loc_1429AD906"
      },
      {
        "addr": "1429ad910",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429ad915",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "1429ad91a",
        "instruction": "nop"
      },
      {
        "addr": "1429ad91b",
        "instruction": "call unknown_libname_1; Microsoft VisualC v14 64bit runtime",
        "label": "loc_1429AD91B",
        "refs": [
          {
            "addr": "0x140003a50",
            "name": "unknown_libname_1"
          }
        ]
      },
      {
        "addr": "1429ad930",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429AD930"
      },
      {
        "addr": "1429ad935",
        "instruction": "push rbp"
      },
      {
        "addr": "1429ad936",
        "instruction": "push r15"
      },
      {
        "addr": "1429ad938",
        "instruction": "push r14"
      },
      {
        "addr": "1429ad93a",
        "instruction": "push r13"
      },
      {
        "addr": "1429ad93c",
        "instruction": "push r12"
      },
      {
        "addr": "1429ad93e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429ad93f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429ad940",
        "instruction": "push rbx"
      },
      {
        "addr": "1429ad941",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "1429ad945",
        "instruction": "lea rbp, [rdx+60h]"
      },
      {
        "addr": "1429ad949",
        "instruction": "mov rcx, [rbp+40h+var_48]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429ad94d",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "1429ad952",
        "instruction": "nop"
      },
      {
        "addr": "1429ad953",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "1429ad957",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429ad958",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429ad959",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429ad95a",
        "instruction": "pop r12"
      },
      {
        "addr": "1429ad95c",
        "instruction": "pop r13"
      },
      {
        "addr": "1429ad95e",
        "instruction": "pop r14"
      },
      {
        "addr": "1429ad960",
        "instruction": "pop r15"
      },
      {
        "addr": "1429ad962",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429ad963",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_78",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0x58",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_40",
        "offset": "0x60",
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
      }
    ],
    "return_type": "int",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "__int64 *"
      },
      {
        "name": "arg2",
        "type": "__int64 *"
      }
    ]
  },
  "instruction_count": 189,
  "total_instructions": 189,
  "cursor": {
    "done": true
  }
}
```
