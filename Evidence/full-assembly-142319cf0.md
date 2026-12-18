# Full assembly capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Page lengths checked against instruction_count.

```json
{
  "addr": "0x142319CF0",
  "pages": [
    {
      "addr": "0x142319CF0",
      "asm": {
        "name": "sub_142319CF0",
        "start_ea": "0x142319cf0",
        "segment": ".text",
        "lines": [
          {
            "addr": "142319cf0",
            "instruction": "push rbp",
            "label": "sub_142319CF0"
          },
          {
            "addr": "142319cf1",
            "instruction": "push r15"
          },
          {
            "addr": "142319cf3",
            "instruction": "push r14"
          },
          {
            "addr": "142319cf5",
            "instruction": "push rsi"
          },
          {
            "addr": "142319cf6",
            "instruction": "push rdi"
          },
          {
            "addr": "142319cf7",
            "instruction": "push rbx"
          },
          {
            "addr": "142319cf8",
            "instruction": "sub rsp, 0C8h"
          },
          {
            "addr": "142319cff",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "142319d07",
            "instruction": "mov [rbp+70h+var_30], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "142319d0f",
            "instruction": "mov rdi, r8"
          },
          {
            "addr": "142319d12",
            "instruction": "mov rbx, rdx"
          },
          {
            "addr": "142319d15",
            "instruction": "mov qword ptr [rcx+10h], 3"
          },
          {
            "addr": "142319d1d",
            "instruction": "mov qword ptr [rcx+18h], 0Fh"
          },
          {
            "addr": "142319d25",
            "instruction": "movups xmm0, cs:xmmword_150391BC0",
            "refs": [
              {
                "addr": "0x150391bc0",
                "name": "xmmword_150391BC0"
              }
            ]
          },
          {
            "addr": "142319d2c",
            "instruction": "movups xmmword ptr [rcx], xmm0"
          },
          {
            "addr": "142319d2f",
            "instruction": "mov [rbp+70h+var_38], rcx"
          },
          {
            "addr": "142319d33",
            "instruction": "lea rsi, [rcx+20h]"
          },
          {
            "addr": "142319d37",
            "instruction": "lea rcx, [rbp+70h+var_50]"
          },
          {
            "addr": "142319d3b",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "142319d3d",
            "instruction": "call sub_141DC9CD0",
            "refs": [
              {
                "addr": "0x141dc9cd0",
                "name": "sub_141DC9CD0"
              }
            ]
          },
          {
            "addr": "142319d42",
            "instruction": "mov rax, [rbp+70h+var_50]"
          },
          {
            "addr": "142319d46",
            "instruction": "mov rcx, [rbp+70h+var_48]"
          },
          {
            "addr": "142319d4a",
            "instruction": "movzx edx, cx"
          },
          {
            "addr": "142319d4d",
            "instruction": "mov r8, rcx"
          },
          {
            "addr": "142319d50",
            "instruction": "shr r8, 10h"
          },
          {
            "addr": "142319d54",
            "instruction": "shr rcx, 30h"
          },
          {
            "addr": "142319d58",
            "instruction": "movzx r9d, ax"
          },
          {
            "addr": "142319d5c",
            "instruction": "mov r10d, eax"
          },
          {
            "addr": "142319d5f",
            "instruction": "shr r10d, 10h"
          },
          {
            "addr": "142319d63",
            "instruction": "shr rax, 20h"
          },
          {
            "addr": "142319d67",
            "instruction": "mov [rbp+70h+var_D0], eax"
          },
          {
            "addr": "142319d6a",
            "instruction": "mov [rbp+70h+var_C0], r10d"
          },
          {
            "addr": "142319d6e",
            "instruction": "mov [rbp+70h+var_B0], r9d"
          },
          {
            "addr": "142319d72",
            "instruction": "mov [rbp+70h+var_A0], ecx"
          },
          {
            "addr": "142319d75",
            "instruction": "mov [rbp+70h+var_90], r8d"
          },
          {
            "addr": "142319d79",
            "instruction": "mov [rbp+70h+var_80], edx"
          },
          {
            "addr": "142319d7c",
            "instruction": "mov [rbp+70h+var_70], 122112h"
          },
          {
            "addr": "142319d84",
            "instruction": "lea rax, [rbp+70h+var_D0]"
          },
          {
            "addr": "142319d88",
            "instruction": "mov [rbp+70h+var_68], rax"
          },
          {
            "addr": "142319d8c",
            "instruction": "lea rax, a08x04x04x04x08; \"{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x\"...",
            "refs": [
              {
                "addr": "0x1507e11d0",
                "name": "a08x04x04x04x08",
                "string": "{:08x}-{:04x}-{:04x}-{:04x}-{:08x}{:04x}"
              }
            ]
          },
          {
            "addr": "142319d93",
            "instruction": "mov [rbp+70h+var_60], rax"
          },
          {
            "addr": "142319d97",
            "instruction": "mov [rbp+70h+var_58], 28h ; '('"
          },
          {
            "addr": "142319d9f",
            "instruction": "lea rdx, [rbp+70h+var_60]",
            "label": "loc_142319D9F"
          },
          {
            "addr": "142319da3",
            "instruction": "mov r8, rbp"
          },
          {
            "addr": "142319da6",
            "instruction": "mov rcx, rsi; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142319da9",
            "instruction": "call sub_140005C70",
            "refs": [
              {
                "addr": "0x140005c70",
                "name": "sub_140005C70"
              }
            ]
          },
          {
            "addr": "142319dae",
            "instruction": "nop"
          },
          {
            "addr": "142319daf",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "142319db2",
            "instruction": "mov rdx, [rbp+70h+var_38]"
          },
          {
            "addr": "142319db6",
            "instruction": "movups xmmword ptr [rdx+40h], xmm0"
          },
          {
            "addr": "142319dba",
            "instruction": "mov qword ptr [rdx+50h], 0"
          },
          {
            "addr": "142319dc2",
            "instruction": "mov qword ptr [rdx+58h], 0Fh"
          },
          {
            "addr": "142319dca",
            "instruction": "lea rax, [rdx+60h]"
          },
          {
            "addr": "142319dce",
            "instruction": "mov [rbp+70h+var_40], rax"
          },
          {
            "addr": "142319dd2",
            "instruction": "movups xmmword ptr [rdx+60h], xmm0"
          },
          {
            "addr": "142319dd6",
            "instruction": "mov qword ptr [rdx+70h], 0"
          },
          {
            "addr": "142319dde",
            "instruction": "mov qword ptr [rdx+78h], 0Fh"
          },
          {
            "addr": "142319de6",
            "instruction": "lea rcx, [rdx+80h]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142319ded",
            "instruction": "movups xmmword ptr [rdx+80h], xmm0"
          },
          {
            "addr": "142319df4",
            "instruction": "mov qword ptr [rdx+90h], 0"
          },
          {
            "addr": "142319dff",
            "instruction": "mov qword ptr [rdx+98h], 0Fh"
          },
          {
            "addr": "142319e0a",
            "instruction": "movups xmmword ptr [rdx+0A0h], xmm0"
          },
          {
            "addr": "142319e11",
            "instruction": "mov qword ptr [rdx+0B0h], 0"
          },
          {
            "addr": "142319e1c",
            "instruction": "mov qword ptr [rdx+0B8h], 0Fh"
          },
          {
            "addr": "142319e27",
            "instruction": "cmp rcx, rbx"
          },
          {
            "addr": "142319e2a",
            "instruction": "jz short loc_142319E50",
            "refs": [
              {
                "addr": "0x142319e50",
                "name": "loc_142319E50"
              }
            ]
          },
          {
            "addr": "142319e2c",
            "instruction": "mov r14, [rbx+10h]"
          },
          {
            "addr": "142319e30",
            "instruction": "cmp qword ptr [rbx+18h], 10h"
          },
          {
            "addr": "142319e35",
            "instruction": "jb short loc_142319E3A",
            "refs": [
              {
                "addr": "0x142319e3a",
                "name": "loc_142319E3A"
              }
            ]
          },
          {
            "addr": "142319e37",
            "instruction": "mov rbx, [rbx]"
          },
          {
            "addr": "142319e3a",
            "instruction": "mov r15, [rbp+70h+var_38]",
            "label": "loc_142319E3A"
          },
          {
            "addr": "142319e3e",
            "instruction": "cmp r14, 0Fh"
          },
          {
            "addr": "142319e42",
            "instruction": "jbe short loc_142319E58",
            "refs": [
              {
                "addr": "0x142319e58",
                "name": "loc_142319E58"
              }
            ]
          },
          {
            "addr": "142319e44",
            "instruction": "mov rdx, r14",
            "label": "loc_142319E44"
          },
          {
            "addr": "142319e47",
            "instruction": "mov r9, rbx"
          },
          {
            "addr": "142319e4a",
            "instruction": "call sub_1408D3000",
            "refs": [
              {
                "addr": "0x1408d3000",
                "name": "sub_1408D3000"
              }
            ]
          },
          {
            "addr": "142319e4f",
            "instruction": "nop"
          },
          {
            "addr": "142319e50",
            "instruction": "cmp [rbp+70h+var_40], rdi",
            "label": "loc_142319E50"
          },
          {
            "addr": "142319e54",
            "instruction": "jnz short loc_142319E79",
            "refs": [
              {
                "addr": "0x142319e79",
                "name": "loc_142319E79"
              }
            ]
          },
          {
            "addr": "142319e56",
            "instruction": "jmp short loc_142319ECB",
            "refs": [
              {
                "addr": "0x142319ecb",
                "name": "loc_142319ECB"
              }
            ]
          },
          {
            "addr": "142319e58",
            "instruction": "mov [r15+90h], r14",
            "label": "loc_142319E58"
          },
          {
            "addr": "142319e5f",
            "instruction": "mov rdx, rbx; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142319e62",
            "instruction": "mov r8, r14; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142319e65",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "142319e6a",
            "instruction": "mov byte ptr [r15+r14+80h], 0"
          },
          {
            "addr": "142319e73",
            "instruction": "cmp [rbp+70h+var_40], rdi"
          },
          {
            "addr": "142319e77",
            "instruction": "jz short loc_142319ECB",
            "refs": [
              {
                "addr": "0x142319ecb",
                "name": "loc_142319ECB"
              }
            ]
          },
          {
            "addr": "142319e79",
            "instruction": "mov rbx, [rdi+10h]",
            "label": "loc_142319E79"
          },
          {
            "addr": "142319e7d",
            "instruction": "cmp qword ptr [rdi+18h], 10h"
          },
          {
            "addr": "142319e82",
            "instruction": "jb short loc_142319E87",
            "refs": [
              {
                "addr": "0x142319e87",
                "name": "loc_142319E87"
              }
            ]
          },
          {
            "addr": "142319e84",
            "instruction": "mov rdi, [rdi]"
          },
          {
            "addr": "142319e87",
            "instruction": "mov rcx, [rbp+70h+var_38]",
            "label": "loc_142319E87"
          },
          {
            "addr": "142319e8b",
            "instruction": "mov rax, [rcx+78h]"
          },
          {
            "addr": "142319e8f",
            "instruction": "cmp rbx, rax"
          },
          {
            "addr": "142319e92",
            "instruction": "jbe short loc_142319EA6",
            "refs": [
              {
                "addr": "0x142319ea6",
                "name": "loc_142319EA6"
              }
            ]
          },
          {
            "addr": "142319e94",
            "instruction": "mov rcx, [rbp+70h+var_40]",
            "label": "loc_142319E94"
          },
          {
            "addr": "142319e98",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "142319e9b",
            "instruction": "mov r9, rdi"
          },
          {
            "addr": "142319e9e",
            "instruction": "call sub_1408D3000",
            "refs": [
              {
                "addr": "0x1408d3000",
                "name": "sub_1408D3000"
              }
            ]
          },
          {
            "addr": "142319ea3",
            "instruction": "nop"
          },
          {
            "addr": "142319ea4",
            "instruction": "jmp short loc_142319ECB",
            "label": "loc_142319EA4",
            "refs": [
              {
                "addr": "0x142319ecb",
                "name": "loc_142319ECB"
              }
            ]
          },
          {
            "addr": "142319ea6",
            "instruction": "mov r14, [rbp+70h+var_40]",
            "label": "loc_142319EA6"
          },
          {
            "addr": "142319eaa",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "142319eae",
            "instruction": "jb short loc_142319EB4",
            "refs": [
              {
                "addr": "0x142319eb4",
                "name": "loc_142319EB4"
              }
            ]
          },
          {
            "addr": "142319eb0",
            "instruction": "mov r14, [rcx+60h]"
          },
          {
            "addr": "142319eb4",
            "instruction": "mov [rcx+70h], rbx",
            "label": "loc_142319EB4"
          },
          {
            "addr": "142319eb8",
            "instruction": "mov rcx, r14; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142319ebb",
            "instruction": "mov rdx, rdi; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142319ebe",
            "instruction": "mov r8, rbx; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142319ec1",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "142319ec6",
            "instruction": "mov byte ptr [r14+rbx], 0"
          },
          {
            "addr": "142319ecb",
            "instruction": "mov rcx, [rbp+70h+var_38]",
            "label": "loc_142319ECB"
          },
          {
            "addr": "142319ecf",
            "instruction": "mov rdi, [rcx+30h]"
          },
          {
            "addr": "142319ed3",
            "instruction": "cmp qword ptr [rcx+38h], 10h"
          },
          {
            "addr": "142319ed8",
            "instruction": "jb short loc_142319EDE",
            "refs": [
              {
                "addr": "0x142319ede",
                "name": "loc_142319EDE"
              }
            ]
          },
          {
            "addr": "142319eda",
            "instruction": "mov rsi, [rcx+20h]"
          },
          {
            "addr": "142319ede",
            "instruction": "lea rbx, [rcx+0A0h]",
            "label": "loc_142319EDE"
          },
          {
            "addr": "142319ee5",
            "instruction": "mov rax, [rcx+0B8h]"
          },
          {
            "addr": "142319eec",
            "instruction": "cmp rdi, rax"
          },
          {
            "addr": "142319eef",
            "instruction": "jbe short loc_142319F02",
            "refs": [
              {
                "addr": "0x142319f02",
                "name": "loc_142319F02"
              }
            ]
          },
          {
            "addr": "142319ef1",
            "instruction": "mov rcx, rbx",
            "label": "loc_142319EF1"
          },
          {
            "addr": "142319ef4",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142319ef7",
            "instruction": "mov r9, rsi"
          },
          {
            "addr": "142319efa",
            "instruction": "call sub_1408D3000",
            "refs": [
              {
                "addr": "0x1408d3000",
                "name": "sub_1408D3000"
              }
            ]
          },
          {
            "addr": "142319eff",
            "instruction": "nop"
          },
          {
            "addr": "142319f00",
            "instruction": "jmp short loc_142319F28",
            "label": "loc_142319F00",
            "refs": [
              {
                "addr": "0x142319f28",
                "name": "loc_142319F28"
              }
            ]
          },
          {
            "addr": "142319f02",
            "instruction": "cmp rax, 10h",
            "label": "loc_142319F02"
          },
          {
            "addr": "142319f06",
            "instruction": "jb short loc_142319F0F",
            "refs": [
              {
                "addr": "0x142319f0f",
                "name": "loc_142319F0F"
              }
            ]
          },
          {
            "addr": "142319f08",
            "instruction": "mov rbx, [rcx+0A0h]"
          },
          {
            "addr": "142319f0f",
            "instruction": "mov [rcx+0B0h], rdi",
            "label": "loc_142319F0F"
          },
          {
            "addr": "142319f16",
            "instruction": "mov rcx, rbx; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142319f19",
            "instruction": "mov rdx, rsi; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142319f1c",
            "instruction": "mov r8, rdi; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142319f1f",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "142319f24",
            "instruction": "mov byte ptr [rbx+rdi], 0"
          },
          {
            "addr": "142319f28",
            "instruction": "mov rcx, [rbp+70h+var_38]",
            "label": "loc_142319F28"
          },
          {
            "addr": "142319f2c",
            "instruction": "cmp qword ptr [rcx+58h], 20h ; ' '"
          },
          {
            "addr": "142319f31",
            "instruction": "jnb short loc_142319F4B",
            "refs": [
              {
                "addr": "0x142319f4b",
                "name": "loc_142319F4B"
              }
            ]
          },
          {
            "addr": "142319f33",
            "instruction": "add rcx, 40h ; '@'",
            "label": "loc_142319F33"
          },
          {
            "addr": "142319f37",
            "instruction": "lea r9, aSignalingSendc; \"Signaling_SendClientMessage_v1_0\"",
            "refs": [
              {
                "addr": "0x150b414aa",
                "name": "aSignalingSendc",
                "string": "Signaling_SendClientMessage_v1_0"
              }
            ]
          },
          {
            "addr": "142319f3e",
            "instruction": "mov edx, 20h ; ' '"
          },
          {
            "addr": "142319f43",
            "instruction": "call sub_1408D3000",
            "refs": [
              {
                "addr": "0x1408d3000",
                "name": "sub_1408D3000"
              }
            ]
          },
          {
            "addr": "142319f48",
            "instruction": "nop"
          },
          {
            "addr": "142319f49",
            "instruction": "jmp short loc_142319F70",
            "label": "loc_142319F49",
            "refs": [
              {
                "addr": "0x142319f70",
                "name": "loc_142319F70"
              }
            ]
          },
          {
            "addr": "142319f4b",
            "instruction": "mov rax, [rcx+40h]",
            "label": "loc_142319F4B"
          },
          {
            "addr": "142319f4f",
            "instruction": "mov qword ptr [rcx+50h], 20h ; ' '"
          },
          {
            "addr": "142319f57",
            "instruction": "movups xmm0, xmmword ptr cs:aSignalingSendc+10h; \"ientMessage_v1_0\""
          },
          {
            "addr": "142319f5e",
            "instruction": "movups xmmword ptr [rax+10h], xmm0"
          },
          {
            "addr": "142319f62",
            "instruction": "movups xmm0, xmmword ptr cs:aSignalingSendc; \"Signaling_SendClientMessage_v1_0\"",
            "refs": [
              {
                "addr": "0x150b414aa",
                "name": "aSignalingSendc",
                "string": "Signaling_SendClientMessage_v1_0"
              }
            ]
          },
          {
            "addr": "142319f69",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "142319f6c",
            "instruction": "mov byte ptr [rax+20h], 0"
          },
          {
            "addr": "142319f70",
            "instruction": "mov rax, [rbp+70h+var_38]",
            "label": "loc_142319F70"
          },
          {
            "addr": "142319f74",
            "instruction": "add rsp, 0C8h"
          },
          {
            "addr": "142319f7b",
            "instruction": "pop rbx"
          },
          {
            "addr": "142319f7c",
            "instruction": "pop rdi"
          },
          {
            "addr": "142319f7d",
            "instruction": "pop rsi"
          },
          {
            "addr": "142319f7e",
            "instruction": "pop r14"
          },
          {
            "addr": "142319f80",
            "instruction": "pop r15"
          },
          {
            "addr": "142319f82",
            "instruction": "pop rbp"
          },
          {
            "addr": "142319f83",
            "instruction": "retn"
          },
          {
            "addr": "142319f90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142319F90"
          },
          {
            "addr": "142319f95",
            "instruction": "push rbp"
          },
          {
            "addr": "142319f96",
            "instruction": "push r15"
          },
          {
            "addr": "142319f98",
            "instruction": "push r14"
          },
          {
            "addr": "142319f9a",
            "instruction": "push rsi"
          },
          {
            "addr": "142319f9b",
            "instruction": "push rdi"
          },
          {
            "addr": "142319f9c",
            "instruction": "push rbx"
          },
          {
            "addr": "142319f9d",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142319fa1",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142319fa8",
            "instruction": "mov rcx, [rbp+70h+var_40]"
          },
          {
            "addr": "142319fac",
            "instruction": "call sub_14091E260",
            "refs": [
              {
                "addr": "0x14091e260",
                "name": "sub_14091E260"
              }
            ]
          },
          {
            "addr": "142319fb1",
            "instruction": "mov rcx, [rbp+70h+var_38]"
          },
          {
            "addr": "142319fb5",
            "instruction": "call sub_14091E260",
            "refs": [
              {
                "addr": "0x14091e260",
                "name": "sub_14091E260"
              }
            ]
          },
          {
            "addr": "142319fba",
            "instruction": "nop"
          },
          {
            "addr": "142319fbb",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "142319fbf",
            "instruction": "pop rbx"
          },
          {
            "addr": "142319fc0",
            "instruction": "pop rdi"
          },
          {
            "addr": "142319fc1",
            "instruction": "pop rsi"
          },
          {
            "addr": "142319fc2",
            "instruction": "pop r14"
          },
          {
            "addr": "142319fc4",
            "instruction": "pop r15"
          },
          {
            "addr": "142319fc6",
            "instruction": "pop rbp"
          },
          {
            "addr": "142319fc7",
            "instruction": "retn"
          },
          {
            "addr": "142319fd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_142319FD0"
          },
          {
            "addr": "142319fd5",
            "instruction": "push rbp"
          },
          {
            "addr": "142319fd6",
            "instruction": "push r15"
          },
          {
            "addr": "142319fd8",
            "instruction": "push r14"
          },
          {
            "addr": "142319fda",
            "instruction": "push rsi"
          },
          {
            "addr": "142319fdb",
            "instruction": "push rdi"
          },
          {
            "addr": "142319fdc",
            "instruction": "push rbx"
          },
          {
            "addr": "142319fdd",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "142319fe1",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "142319fe8",
            "instruction": "mov rcx, [rbp+70h+var_38]"
          },
          {
            "addr": "142319fec",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "142319ff1",
            "instruction": "nop"
          },
          {
            "addr": "142319ff2",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "142319ff6",
            "instruction": "pop rbx"
          },
          {
            "addr": "142319ff7",
            "instruction": "pop rdi"
          },
          {
            "addr": "142319ff8",
            "instruction": "pop rsi"
          },
          {
            "addr": "142319ff9",
            "instruction": "pop r14"
          },
          {
            "addr": "142319ffb",
            "instruction": "pop r15"
          },
          {
            "addr": "142319ffd",
            "instruction": "pop rbp"
          },
          {
            "addr": "142319ffe",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "var_D0",
            "offset": "0x20",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x30",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x40",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x50",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_90",
            "offset": "0x60",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_80",
            "offset": "0x70",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_70",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_48",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xb0",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_38",
            "offset": "0xb8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_30",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x108",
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
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 202,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
