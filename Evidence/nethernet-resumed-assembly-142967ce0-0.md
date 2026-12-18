# NetherNet resumed assembly-142967ce0-0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x142967CE0",
  "asm": {
    "name": "sub_142967CE0",
    "start_ea": "0x142967ce0",
    "segment": ".text",
    "lines": [
      {
        "addr": "142967ce0",
        "instruction": "push rbp",
        "label": "sub_142967CE0"
      },
      {
        "addr": "142967ce1",
        "instruction": "push r15"
      },
      {
        "addr": "142967ce3",
        "instruction": "push r14"
      },
      {
        "addr": "142967ce5",
        "instruction": "push rsi"
      },
      {
        "addr": "142967ce6",
        "instruction": "push rdi"
      },
      {
        "addr": "142967ce7",
        "instruction": "push rbx"
      },
      {
        "addr": "142967ce8",
        "instruction": "sub rsp, 98h"
      },
      {
        "addr": "142967cef",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "142967cf7",
        "instruction": "movaps [rbp+40h+var_40], xmm6"
      },
      {
        "addr": "142967cfb",
        "instruction": "mov [rbp+40h+var_48], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142967d03",
        "instruction": "mov rbx, r8"
      },
      {
        "addr": "142967d06",
        "instruction": "mov rsi, rdx"
      },
      {
        "addr": "142967d09",
        "instruction": "mov rdi, rcx"
      },
      {
        "addr": "142967d0c",
        "instruction": "mov r14, [rcx+150h]"
      },
      {
        "addr": "142967d13",
        "instruction": "mov qword ptr [rcx+150h], 0"
      },
      {
        "addr": "142967d1e",
        "instruction": "test r14, r14"
      },
      {
        "addr": "142967d21",
        "instruction": "jz short loc_142967D38",
        "refs": [
          {
            "addr": "0x142967d38",
            "name": "loc_142967D38"
          }
        ]
      },
      {
        "addr": "142967d23",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142967d26",
        "instruction": "call sub_1429A5020",
        "refs": [
          {
            "addr": "0x1429a5020",
            "name": "sub_1429A5020"
          }
        ]
      },
      {
        "addr": "142967d2b",
        "instruction": "mov edx, 40h ; '@'"
      },
      {
        "addr": "142967d30",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142967d33",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142967d38",
        "instruction": "mov [rbp+40h+var_98], rbx",
        "label": "loc_142967D38"
      },
      {
        "addr": "142967d3c",
        "instruction": "call sub_1400574A0",
        "refs": [
          {
            "addr": "0x1400574a0",
            "name": "sub_1400574A0"
          }
        ]
      },
      {
        "addr": "142967d41",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "142967d44",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142967d47",
        "instruction": "call sub_14005E7C0",
        "refs": [
          {
            "addr": "0x14005e7c0",
            "name": "sub_14005E7C0"
          }
        ]
      },
      {
        "addr": "142967d4c",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "142967d4f",
        "instruction": "movaps [rbp+40h+var_70], xmm0"
      },
      {
        "addr": "142967d53",
        "instruction": "mov [rbp+40h+var_60], 0"
      },
      {
        "addr": "142967d5b",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142967d5d",
        "instruction": "jz short loc_142967D70",
        "refs": [
          {
            "addr": "0x142967d70",
            "name": "loc_142967D70"
          }
        ]
      },
      {
        "addr": "142967d5f",
        "instruction": "movsxd rdx, eax"
      },
      {
        "addr": "142967d62",
        "instruction": "lea rcx, [rbp+40h+var_70]",
        "label": "loc_142967D62"
      },
      {
        "addr": "142967d66",
        "instruction": "lea r8, [rbp+40h+var_49]"
      },
      {
        "addr": "142967d6a",
        "instruction": "call sub_140BA0200",
        "refs": [
          {
            "addr": "0x140ba0200",
            "name": "sub_140BA0200"
          }
        ]
      },
      {
        "addr": "142967d6f",
        "instruction": "nop"
      },
      {
        "addr": "142967d70",
        "instruction": "call sub_14005B0B0",
        "label": "loc_142967D70",
        "refs": [
          {
            "addr": "0x14005b0b0",
            "name": "sub_14005B0B0"
          }
        ]
      },
      {
        "addr": "142967d75",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142967d78",
        "instruction": "jz loc_142967E0D",
        "refs": [
          {
            "addr": "0x142967e0d",
            "name": "loc_142967E0D"
          }
        ]
      },
      {
        "addr": "142967d7e",
        "instruction": "mov rbx, rax"
      },
      {
        "addr": "142967d81",
        "instruction": "lea r15, [rbp+40h+var_90+8]"
      },
      {
        "addr": "142967d85",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142967d88",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "142967d8b",
        "instruction": "xor r8d, r8d"
      },
      {
        "addr": "142967d8e",
        "instruction": "call sub_14005B830",
        "refs": [
          {
            "addr": "0x14005b830",
            "name": "sub_14005B830"
          }
        ]
      },
      {
        "addr": "142967d93",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "142967d96",
        "instruction": "jnz short loc_142967DE9",
        "refs": [
          {
            "addr": "0x142967de9",
            "name": "loc_142967DE9"
          }
        ]
      },
      {
        "addr": "142967d98",
        "instruction": "lea rdx, [rbp+40h+var_98]"
      },
      {
        "addr": "142967d9c",
        "instruction": "mov r8d, 8"
      },
      {
        "addr": "142967da2",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142967da5",
        "instruction": "call sub_14005B840",
        "refs": [
          {
            "addr": "0x14005b840",
            "name": "sub_14005B840"
          }
        ]
      },
      {
        "addr": "142967daa",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "142967dad",
        "instruction": "jnz short loc_142967DE9",
        "refs": [
          {
            "addr": "0x142967de9",
            "name": "loc_142967DE9"
          }
        ]
      },
      {
        "addr": "142967daf",
        "instruction": "mov rdx, qword ptr [rbp+40h+var_70]"
      },
      {
        "addr": "142967db3",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142967db6",
        "instruction": "xor r8d, r8d"
      },
      {
        "addr": "142967db9",
        "instruction": "call sub_14005B970",
        "refs": [
          {
            "addr": "0x14005b970",
            "name": "sub_14005B970"
          }
        ]
      },
      {
        "addr": "142967dbe",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "142967dc1",
        "instruction": "jnz short loc_142967DE9",
        "refs": [
          {
            "addr": "0x142967de9",
            "name": "loc_142967DE9"
          }
        ]
      },
      {
        "addr": "142967dc3",
        "instruction": "lea r15, [rbp+40h+var_80]"
      },
      {
        "addr": "142967dc7",
        "instruction": "mov rax, [rbp+40h+var_60]"
      },
      {
        "addr": "142967dcb",
        "instruction": "mov [rbp+40h+var_60], 0"
      },
      {
        "addr": "142967dd3",
        "instruction": "movaps xmm0, [rbp+40h+var_70]"
      },
      {
        "addr": "142967dd7",
        "instruction": "xorps xmm1, xmm1"
      },
      {
        "addr": "142967dda",
        "instruction": "movaps [rbp+40h+var_70], xmm1"
      },
      {
        "addr": "142967dde",
        "instruction": "movaps [rbp+40h+var_90], xmm0"
      },
      {
        "addr": "142967de2",
        "instruction": "mov r14b, 1"
      },
      {
        "addr": "142967de5",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "142967de7",
        "instruction": "jmp short loc_142967DFD",
        "refs": [
          {
            "addr": "0x142967dfd",
            "name": "loc_142967DFD"
          }
        ]
      },
      {
        "addr": "142967de9",
        "instruction": "call sub_140068F30",
        "label": "loc_142967DE9",
        "refs": [
          {
            "addr": "0x140068f30",
            "name": "sub_140068F30"
          }
        ]
      },
      {
        "addr": "142967dee",
        "instruction": "mov dword ptr [rbp+40h+var_90], eax"
      },
      {
        "addr": "142967df1",
        "instruction": "mov cl, 1"
      },
      {
        "addr": "142967df3",
        "instruction": "lea rax, off_1538F9C90",
        "refs": [
          {
            "addr": "0x1538f9c90",
            "name": "off_1538F9C90"
          }
        ]
      },
      {
        "addr": "142967dfa",
        "instruction": "xor r14d, r14d"
      },
      {
        "addr": "142967dfd",
        "instruction": "mov [r15], rax",
        "label": "loc_142967DFD"
      },
      {
        "addr": "142967e00",
        "instruction": "mov [rbp+40h+var_78], cl"
      },
      {
        "addr": "142967e03",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142967e06",
        "instruction": "call sub_14005B0D0",
        "refs": [
          {
            "addr": "0x14005b0d0",
            "name": "sub_14005B0D0"
          }
        ]
      },
      {
        "addr": "142967e0b",
        "instruction": "jmp short loc_142967E27",
        "refs": [
          {
            "addr": "0x142967e27",
            "name": "loc_142967E27"
          }
        ]
      },
      {
        "addr": "142967e0d",
        "instruction": "call sub_140068F30",
        "label": "loc_142967E0D",
        "refs": [
          {
            "addr": "0x140068f30",
            "name": "sub_140068F30"
          }
        ]
      },
      {
        "addr": "142967e12",
        "instruction": "mov dword ptr [rbp+40h+var_90], eax"
      },
      {
        "addr": "142967e15",
        "instruction": "lea rax, off_1538F9C90",
        "refs": [
          {
            "addr": "0x1538f9c90",
            "name": "off_1538F9C90"
          }
        ]
      },
      {
        "addr": "142967e1c",
        "instruction": "mov qword ptr [rbp+40h+var_90+8], rax"
      },
      {
        "addr": "142967e20",
        "instruction": "mov [rbp+40h+var_78], 1"
      },
      {
        "addr": "142967e24",
        "instruction": "xor r14d, r14d"
      },
      {
        "addr": "142967e27",
        "instruction": "mov rcx, qword ptr [rbp+40h+var_70]",
        "label": "loc_142967E27"
      },
      {
        "addr": "142967e2b",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "142967e2e",
        "instruction": "jz short loc_142967E61",
        "refs": [
          {
            "addr": "0x142967e61",
            "name": "loc_142967E61"
          }
        ]
      },
      {
        "addr": "142967e30",
        "instruction": "mov rdx, [rbp+40h+var_60]"
      },
      {
        "addr": "142967e34",
        "instruction": "sub rdx, rcx"
      },
      {
        "addr": "142967e37",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142967e3e",
        "instruction": "jb short loc_142967E5C",
        "refs": [
          {
            "addr": "0x142967e5c",
            "name": "loc_142967E5C"
          }
        ]
      },
      {
        "addr": "142967e40",
        "instruction": "mov rax, [rcx-8]"
      },
      {
        "addr": "142967e44",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142967e48",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "142967e4b",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142967e4f",
        "instruction": "jnb loc_142967F29",
        "refs": [
          {
            "addr": "0x142967f29",
            "name": "loc_142967F29"
          }
        ]
      },
      {
        "addr": "142967e55",
        "instruction": "add rdx, 27h ; '''"
      },
      {
        "addr": "142967e59",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142967e5c",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142967E5C",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142967e61",
        "instruction": "test r14b, r14b",
        "label": "loc_142967E61"
      },
      {
        "addr": "142967e64",
        "instruction": "jz loc_142967EF7",
        "refs": [
          {
            "addr": "0x142967ef7",
            "name": "loc_142967EF7"
          }
        ]
      },
      {
        "addr": "142967e6a",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142967e71",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142967e74",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142967e78",
        "instruction": "mov edx, 40h ; '@'",
        "label": "loc_142967E78"
      },
      {
        "addr": "142967e7d",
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
        "addr": "142967e83",
        "instruction": "nop"
      },
      {
        "addr": "142967e84",
        "instruction": "mov rbx, rax"
      },
      {
        "addr": "142967e87",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142967e8a",
        "instruction": "jz loc_142967F19",
        "refs": [
          {
            "addr": "0x142967f19",
            "name": "loc_142967F19"
          }
        ]
      },
      {
        "addr": "142967e90",
        "instruction": "call sub_140062210",
        "label": "loc_142967E90",
        "refs": [
          {
            "addr": "0x140062210",
            "name": "sub_140062210"
          }
        ]
      },
      {
        "addr": "142967e95",
        "instruction": "lea rcx, sub_140062240",
        "refs": [
          {
            "addr": "0x140062240",
            "name": "sub_140062240"
          }
        ]
      },
      {
        "addr": "142967e9c",
        "instruction": "mov [rbx], rcx"
      },
      {
        "addr": "142967e9f",
        "instruction": "mov [rbx+8], rax"
      },
      {
        "addr": "142967ea3",
        "instruction": "mov rax, [rbp+40h+var_80]"
      },
      {
        "addr": "142967ea7",
        "instruction": "movaps xmm0, [rbp+40h+var_90]"
      },
      {
        "addr": "142967eab",
        "instruction": "movups xmmword ptr [rbx+10h], xmm0"
      },
      {
        "addr": "142967eaf",
        "instruction": "mov [rbx+20h], rax"
      },
      {
        "addr": "142967eb3",
        "instruction": "xorps xmm6, xmm6"
      },
      {
        "addr": "142967eb6",
        "instruction": "movups xmmword ptr [rbx+28h], xmm6"
      },
      {
        "addr": "142967eba",
        "instruction": "mov qword ptr [rbx+38h], 0"
      },
      {
        "addr": "142967ec2",
        "instruction": "mov r14, [rdi+150h]"
      },
      {
        "addr": "142967ec9",
        "instruction": "mov [rdi+150h], rbx"
      },
      {
        "addr": "142967ed0",
        "instruction": "test r14, r14"
      },
      {
        "addr": "142967ed3",
        "instruction": "jz short loc_142967EEA",
        "refs": [
          {
            "addr": "0x142967eea",
            "name": "loc_142967EEA"
          }
        ]
      },
      {
        "addr": "142967ed5",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142967ed8",
        "instruction": "call sub_1429A5020",
        "refs": [
          {
            "addr": "0x1429a5020",
            "name": "sub_1429A5020"
          }
        ]
      },
      {
        "addr": "142967edd",
        "instruction": "mov edx, 40h ; '@'"
      },
      {
        "addr": "142967ee2",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142967ee5",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142967eea",
        "instruction": "movups xmmword ptr [rsi], xmm6",
        "label": "loc_142967EEA"
      },
      {
        "addr": "142967eed",
        "instruction": "mov qword ptr [rsi+10h], 0"
      },
      {
        "addr": "142967ef5",
        "instruction": "jmp short loc_142967F02",
        "refs": [
          {
            "addr": "0x142967f02",
            "name": "loc_142967F02"
          }
        ]
      },
      {
        "addr": "142967ef7",
        "instruction": "movaps xmm0, [rbp+40h+var_90]",
        "label": "loc_142967EF7"
      },
      {
        "addr": "142967efb",
        "instruction": "movups xmmword ptr [rsi], xmm0"
      },
      {
        "addr": "142967efe",
        "instruction": "mov byte ptr [rsi+10h], 1"
      },
      {
        "addr": "142967f02",
        "instruction": "mov rax, rsi",
        "label": "loc_142967F02"
      },
      {
        "addr": "142967f05",
        "instruction": "movaps xmm6, [rbp+40h+var_40]"
      },
      {
        "addr": "142967f09",
        "instruction": "add rsp, 98h"
      },
      {
        "addr": "142967f10",
        "instruction": "pop rbx"
      },
      {
        "addr": "142967f11",
        "instruction": "pop rdi"
      },
      {
        "addr": "142967f12",
        "instruction": "pop rsi"
      },
      {
        "addr": "142967f13",
        "instruction": "pop r14"
      },
      {
        "addr": "142967f15",
        "instruction": "pop r15"
      },
      {
        "addr": "142967f17",
        "instruction": "pop rbp"
      },
      {
        "addr": "142967f18",
        "instruction": "retn"
      },
      {
        "addr": "142967f19",
        "instruction": "mov ecx, 40h ; '@'",
        "label": "loc_142967F19"
      },
      {
        "addr": "142967f1e",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142967f23",
        "instruction": "nop"
      },
      {
        "addr": "142967f24",
        "instruction": "jmp loc_142967E90",
        "label": "loc_142967F24",
        "refs": [
          {
            "addr": "0x142967e90",
            "name": "loc_142967E90"
          }
        ]
      },
      {
        "addr": "142967f29",
        "instruction": "mov [rsp+0C0h+Reserved], 0; Reserved",
        "label": "loc_142967F29",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "142967f32",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "142967f34",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "142967f36",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "142967f39",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "142967f3c",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "142967f50",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142967F50"
      },
      {
        "addr": "142967f55",
        "instruction": "push rbp"
      },
      {
        "addr": "142967f56",
        "instruction": "push r15"
      },
      {
        "addr": "142967f58",
        "instruction": "push r14"
      },
      {
        "addr": "142967f5a",
        "instruction": "push rsi"
      },
      {
        "addr": "142967f5b",
        "instruction": "push rdi"
      },
      {
        "addr": "142967f5c",
        "instruction": "push rbx"
      },
      {
        "addr": "142967f5d",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142967f61",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142967f68",
        "instruction": "movaps [rsp+60h+var_40], xmm6"
      },
      {
        "addr": "142967f6d",
        "instruction": "lea rcx, [rbp+40h+var_70]"
      },
      {
        "addr": "142967f71",
        "instruction": "call sub_140079400",
        "refs": [
          {
            "addr": "0x140079400",
            "name": "sub_140079400"
          }
        ]
      },
      {
        "addr": "142967f76",
        "instruction": "movaps xmm6, [rsp+60h+var_40]"
      },
      {
        "addr": "142967f7b",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "142967f7f",
        "instruction": "pop rbx"
      },
      {
        "addr": "142967f80",
        "instruction": "pop rdi"
      },
      {
        "addr": "142967f81",
        "instruction": "pop rsi"
      },
      {
        "addr": "142967f82",
        "instruction": "pop r14"
      },
      {
        "addr": "142967f84",
        "instruction": "pop r15"
      },
      {
        "addr": "142967f86",
        "instruction": "pop rbp"
      },
      {
        "addr": "142967f87",
        "instruction": "retn"
      },
      {
        "addr": "142967f90",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142967F90"
      },
      {
        "addr": "142967f95",
        "instruction": "push rbp"
      },
      {
        "addr": "142967f96",
        "instruction": "push r15"
      },
      {
        "addr": "142967f98",
        "instruction": "push r14"
      },
      {
        "addr": "142967f9a",
        "instruction": "push rsi"
      },
      {
        "addr": "142967f9b",
        "instruction": "push rdi"
      },
      {
        "addr": "142967f9c",
        "instruction": "push rbx"
      },
      {
        "addr": "142967f9d",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142967fa1",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142967fa8",
        "instruction": "movaps [rsp+60h+var_40], xmm6"
      },
      {
        "addr": "142967fad",
        "instruction": "lea rcx, [rbp+40h+var_90]"
      },
      {
        "addr": "142967fb1",
        "instruction": "call sub_142968690",
        "refs": [
          {
            "addr": "0x142968690",
            "name": "sub_142968690"
          }
        ]
      },
      {
        "addr": "142967fb6",
        "instruction": "movaps xmm6, [rsp+60h+var_40]"
      },
      {
        "addr": "142967fbb",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "142967fbf",
        "instruction": "pop rbx"
      },
      {
        "addr": "142967fc0",
        "instruction": "pop rdi"
      },
      {
        "addr": "142967fc1",
        "instruction": "pop rsi"
      },
      {
        "addr": "142967fc2",
        "instruction": "pop r14"
      },
      {
        "addr": "142967fc4",
        "instruction": "pop r15"
      },
      {
        "addr": "142967fc6",
        "instruction": "pop rbp"
      },
      {
        "addr": "142967fc7",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x68",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_98",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x78",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_80",
        "offset": "0x88",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x90",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_70",
        "offset": "0x98",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_60",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_49",
        "offset": "0xbf",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_48",
        "offset": "0xc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0xc8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x108",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x110",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x120",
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
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 200,
  "total_instructions": 200,
  "cursor": {
    "done": true
  }
}
```
