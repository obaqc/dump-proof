# NetherNet assembly 0x142965E70 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x142965E70",
  "asm": {
    "name": "sub_142965E70",
    "start_ea": "0x142965e70",
    "segment": ".text",
    "lines": [
      {
        "addr": "142965e70",
        "instruction": "push rbp",
        "label": "sub_142965E70"
      },
      {
        "addr": "142965e71",
        "instruction": "push r15"
      },
      {
        "addr": "142965e73",
        "instruction": "push r14"
      },
      {
        "addr": "142965e75",
        "instruction": "push r13"
      },
      {
        "addr": "142965e77",
        "instruction": "push r12"
      },
      {
        "addr": "142965e79",
        "instruction": "push rsi"
      },
      {
        "addr": "142965e7a",
        "instruction": "push rdi"
      },
      {
        "addr": "142965e7b",
        "instruction": "push rbx"
      },
      {
        "addr": "142965e7c",
        "instruction": "sub rsp, 208h"
      },
      {
        "addr": "142965e83",
        "instruction": "lea rbp, [rsp+240h+var_1C0]"
      },
      {
        "addr": "142965e8b",
        "instruction": "mov [rbp+1C0h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142965e96",
        "instruction": "mov r12, rcx"
      },
      {
        "addr": "142965e99",
        "instruction": "pxor xmm0, xmm0"
      },
      {
        "addr": "142965e9d",
        "instruction": "movdqa [rbp+1C0h+var_1C0], xmm0"
      },
      {
        "addr": "142965ea2",
        "instruction": "mov qword ptr [rbp+1C0h+var_1B0], 0"
      },
      {
        "addr": "142965eaa",
        "instruction": "mov qword ptr [rbp+1C0h+var_1B0+8], 0Fh"
      },
      {
        "addr": "142965eb2",
        "instruction": "movdqa [rbp+1C0h+var_1A0], xmm0"
      },
      {
        "addr": "142965eb7",
        "instruction": "mov [rbp+1C0h+var_190], 0"
      },
      {
        "addr": "142965ebf",
        "instruction": "mov [rbp+1C0h+var_188], 0Fh"
      },
      {
        "addr": "142965ec7",
        "instruction": "movdqa [rbp+1C0h+var_180], xmm0"
      },
      {
        "addr": "142965ecc",
        "instruction": "mov [rbp+1C0h+var_170], 0"
      },
      {
        "addr": "142965ed4",
        "instruction": "mov [rbp+1C0h+var_168], 0Fh"
      },
      {
        "addr": "142965edc",
        "instruction": "movdqa [rbp+1C0h+var_160], xmm0"
      },
      {
        "addr": "142965ee1",
        "instruction": "mov [rbp+1C0h+var_150], 0"
      },
      {
        "addr": "142965ee9",
        "instruction": "mov [rbp+1C0h+var_148], 0Fh"
      },
      {
        "addr": "142965ef1",
        "instruction": "mov [rbp+1C0h+var_120], 0"
      },
      {
        "addr": "142965ef8",
        "instruction": "lea r8, sub_140D15F50",
        "label": "loc_142965EF8",
        "refs": [
          {
            "addr": "0x140d15f50",
            "name": "sub_140D15F50"
          }
        ]
      },
      {
        "addr": "142965eff",
        "instruction": "lea rcx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "142965f06",
        "instruction": "mov [rbp+1C0h+var_1F0], rdx"
      },
      {
        "addr": "142965f0a",
        "instruction": "call sub_140D17270",
        "refs": [
          {
            "addr": "0x140d17270",
            "name": "sub_140D17270"
          }
        ]
      },
      {
        "addr": "142965f0f",
        "instruction": "nop"
      },
      {
        "addr": "142965f10",
        "instruction": "lea r13, [rbp+1C0h+var_180]"
      },
      {
        "addr": "142965f14",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_80]"
      },
      {
        "addr": "142965f1b",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "142965f22",
        "instruction": "jmp short loc_142965F34",
        "refs": [
          {
            "addr": "0x142965f34",
            "name": "loc_142965F34"
          }
        ]
      },
      {
        "addr": "142965f30",
        "instruction": "add rax, 20h ; ' '",
        "label": "loc_142965F30"
      },
      {
        "addr": "142965f34",
        "instruction": "cmp rax, rcx",
        "label": "loc_142965F34"
      },
      {
        "addr": "142965f37",
        "instruction": "jz loc_142966237",
        "refs": [
          {
            "addr": "0x142966237",
            "name": "loc_142966237"
          }
        ]
      },
      {
        "addr": "142965f3d",
        "instruction": "cmp qword ptr [rax+18h], 10h"
      },
      {
        "addr": "142965f42",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "142965f45",
        "instruction": "jb short loc_142965F4A",
        "refs": [
          {
            "addr": "0x142965f4a",
            "name": "loc_142965F4A"
          }
        ]
      },
      {
        "addr": "142965f47",
        "instruction": "mov rdi, [rax]"
      },
      {
        "addr": "142965f4a",
        "instruction": "mov rbx, [rax+10h]",
        "label": "loc_142965F4A"
      },
      {
        "addr": "142965f4e",
        "instruction": "cmp rbx, 0Bh"
      },
      {
        "addr": "142965f52",
        "instruction": "jb short loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142965f54",
        "instruction": "movzx edx, byte ptr [rdi]"
      },
      {
        "addr": "142965f57",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "142965f5b",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142965f5f",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142965f63",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "142965f67",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "142965f6b",
        "instruction": "cmp r8b, 61h ; 'a'"
      },
      {
        "addr": "142965f6f",
        "instruction": "jnz short loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142965f71",
        "instruction": "movzx edx, byte ptr [rdi+1]"
      },
      {
        "addr": "142965f75",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "142965f79",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142965f7d",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142965f81",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "142965f85",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "142965f89",
        "instruction": "cmp r8b, 3Dh ; '='"
      },
      {
        "addr": "142965f8d",
        "instruction": "jnz short loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142965f8f",
        "instruction": "movzx edx, byte ptr [rdi+2]"
      },
      {
        "addr": "142965f93",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "142965f97",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142965f9b",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142965f9f",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "142965fa3",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "142965fa7",
        "instruction": "cmp r8b, 69h ; 'i'"
      },
      {
        "addr": "142965fab",
        "instruction": "jnz short loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142965fad",
        "instruction": "movzx edx, byte ptr [rdi+3]"
      },
      {
        "addr": "142965fb1",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "142965fb5",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142965fb9",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142965fbd",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "142965fc1",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "142965fc5",
        "instruction": "cmp r8b, 64h ; 'd'"
      },
      {
        "addr": "142965fc9",
        "instruction": "jnz loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142965fcf",
        "instruction": "movzx edx, byte ptr [rdi+4]"
      },
      {
        "addr": "142965fd3",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "142965fd7",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142965fdb",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142965fdf",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "142965fe3",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "142965fe7",
        "instruction": "cmp r8b, 65h ; 'e'"
      },
      {
        "addr": "142965feb",
        "instruction": "jnz loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142965ff1",
        "instruction": "movzx edx, byte ptr [rdi+5]"
      },
      {
        "addr": "142965ff5",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "142965ff9",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142965ffd",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142966001",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "142966005",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "142966009",
        "instruction": "cmp r8b, 6Eh ; 'n'"
      },
      {
        "addr": "14296600d",
        "instruction": "jnz loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142966013",
        "instruction": "movzx edx, byte ptr [rdi+6]"
      },
      {
        "addr": "142966017",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "14296601b",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "14296601f",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142966023",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "142966027",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "14296602b",
        "instruction": "cmp r8b, 74h ; 't'"
      },
      {
        "addr": "14296602f",
        "instruction": "jnz loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142966035",
        "instruction": "movzx edx, byte ptr [rdi+7]"
      },
      {
        "addr": "142966039",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "14296603d",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142966041",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142966045",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "142966049",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "14296604d",
        "instruction": "cmp r8b, 69h ; 'i'"
      },
      {
        "addr": "142966051",
        "instruction": "jnz loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142966057",
        "instruction": "movzx edx, byte ptr [rdi+8]"
      },
      {
        "addr": "14296605b",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "14296605f",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142966063",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142966067",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "14296606b",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "14296606f",
        "instruction": "cmp r8b, 74h ; 't'"
      },
      {
        "addr": "142966073",
        "instruction": "jnz loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "142966079",
        "instruction": "movzx edx, byte ptr [rdi+9]"
      },
      {
        "addr": "14296607d",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "142966081",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "142966085",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "142966089",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "14296608d",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "142966091",
        "instruction": "cmp r8b, 79h ; 'y'"
      },
      {
        "addr": "142966095",
        "instruction": "jnz loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "14296609b",
        "instruction": "movzx edx, byte ptr [rdi+0Ah]"
      },
      {
        "addr": "14296609f",
        "instruction": "lea r8d, [rdx-41h]"
      },
      {
        "addr": "1429660a3",
        "instruction": "lea r9d, [rdx+20h]"
      },
      {
        "addr": "1429660a7",
        "instruction": "cmp r8b, 1Ah"
      },
      {
        "addr": "1429660ab",
        "instruction": "movzx r8d, r9b"
      },
      {
        "addr": "1429660af",
        "instruction": "cmovnb r8d, edx"
      },
      {
        "addr": "1429660b3",
        "instruction": "cmp r8b, 3Ah ; ':'"
      },
      {
        "addr": "1429660b7",
        "instruction": "jnz loc_142965F30",
        "refs": [
          {
            "addr": "0x142965f30",
            "name": "loc_142965F30"
          }
        ]
      },
      {
        "addr": "1429660bd",
        "instruction": "add rbx, 0FFFFFFFFFFFFFFF5h"
      },
      {
        "addr": "1429660c1",
        "instruction": "cmp rbx, 15559h"
      },
      {
        "addr": "1429660c8",
        "instruction": "jb short loc_142966118",
        "refs": [
          {
            "addr": "0x142966118",
            "name": "loc_142966118"
          }
        ]
      },
      {
        "addr": "1429660ca",
        "instruction": "call sub_142965470",
        "label": "loc_1429660CA",
        "refs": [
          {
            "addr": "0x142965470",
            "name": "sub_142965470"
          }
        ]
      },
      {
        "addr": "1429660cf",
        "instruction": "nop"
      },
      {
        "addr": "1429660d0",
        "instruction": "test al, al"
      },
      {
        "addr": "1429660d2",
        "instruction": "jnz short loc_142966107",
        "refs": [
          {
            "addr": "0x142966107",
            "name": "loc_142966107"
          }
        ]
      },
      {
        "addr": "1429660d4",
        "instruction": "lea rax, aDAWork1SHandhe_122; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/N\"...",
        "refs": [
          {
            "addr": "0x150860033",
            "name": "aDAWork1SHandhe_122",
            "string": "D:\\a\\_work\\1\\s\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp"
          }
        ]
      },
      {
        "addr": "1429660db",
        "instruction": "mov qword ptr [rbp+1C0h+var_E0], rax"
      },
      {
        "addr": "1429660e2",
        "instruction": "mov dword ptr [rbp+1C0h+var_E0+8], 48Ah"
      },
      {
        "addr": "1429660ec",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "1429660f3",
        "instruction": "lea r8, byte_1508B080F",
        "refs": [
          {
            "addr": "0x1508b080f",
            "name": "byte_1508B080F"
          }
        ]
      },
      {
        "addr": "1429660fa",
        "instruction": "lea rdx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966101",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "142966106",
        "instruction": "nop"
      },
      {
        "addr": "142966107",
        "instruction": "lea rcx, [rbp+1C0h+var_80]",
        "label": "loc_142966107"
      },
      {
        "addr": "14296610e",
        "instruction": "call sub_1408AA4F0",
        "refs": [
          {
            "addr": "0x1408aa4f0",
            "name": "sub_1408AA4F0"
          }
        ]
      },
      {
        "addr": "142966113",
        "instruction": "jmp loc_142966270",
        "refs": [
          {
            "addr": "0x142966270",
            "name": "loc_142966270"
          }
        ]
      },
      {
        "addr": "142966118",
        "instruction": "pxor xmm0, xmm0",
        "label": "loc_142966118"
      },
      {
        "addr": "14296611c",
        "instruction": "movdqa [rbp+1C0h+var_E0], xmm0"
      },
      {
        "addr": "142966124",
        "instruction": "cmp rbx, 10h"
      },
      {
        "addr": "142966128",
        "instruction": "jnb short loc_142966138",
        "refs": [
          {
            "addr": "0x142966138",
            "name": "loc_142966138"
          }
        ]
      },
      {
        "addr": "14296612a",
        "instruction": "lea r15, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966131",
        "instruction": "mov esi, 0Fh"
      },
      {
        "addr": "142966136",
        "instruction": "jmp short loc_142966183",
        "refs": [
          {
            "addr": "0x142966183",
            "name": "loc_142966183"
          }
        ]
      },
      {
        "addr": "142966138",
        "instruction": "mov rax, rbx",
        "label": "loc_142966138"
      },
      {
        "addr": "14296613b",
        "instruction": "or rax, 0Fh"
      },
      {
        "addr": "14296613f",
        "instruction": "cmp rax, 17h"
      },
      {
        "addr": "142966143",
        "instruction": "mov esi, 16h"
      },
      {
        "addr": "142966148",
        "instruction": "cmovnb rsi, rax"
      },
      {
        "addr": "14296614c",
        "instruction": "cmp rax, 0FFFh"
      },
      {
        "addr": "142966152",
        "instruction": "jb short loc_14296616F",
        "refs": [
          {
            "addr": "0x14296616f",
            "name": "loc_14296616F"
          }
        ]
      },
      {
        "addr": "142966154",
        "instruction": "lea rcx, [rsi+28h]"
      },
      {
        "addr": "142966158",
        "instruction": "call sub_140B9FB50",
        "refs": [
          {
            "addr": "0x140b9fb50",
            "name": "sub_140B9FB50"
          }
        ]
      },
      {
        "addr": "14296615d",
        "instruction": "nop"
      },
      {
        "addr": "14296615e",
        "instruction": "mov r15, rax"
      },
      {
        "addr": "142966161",
        "instruction": "add r15, 27h ; '''"
      },
      {
        "addr": "142966165",
        "instruction": "and r15, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "142966169",
        "instruction": "mov [r15-8], rax"
      },
      {
        "addr": "14296616d",
        "instruction": "jmp short loc_14296617C",
        "refs": [
          {
            "addr": "0x14296617c",
            "name": "loc_14296617C"
          }
        ]
      },
      {
        "addr": "14296616f",
        "instruction": "lea rcx, [rsi+1]",
        "label": "loc_14296616F"
      },
      {
        "addr": "142966173",
        "instruction": "call sub_140B9FB50",
        "refs": [
          {
            "addr": "0x140b9fb50",
            "name": "sub_140B9FB50"
          }
        ]
      },
      {
        "addr": "142966178",
        "instruction": "nop"
      },
      {
        "addr": "142966179",
        "instruction": "mov r15, rax",
        "label": "loc_142966179"
      },
      {
        "addr": "14296617c",
        "instruction": "mov qword ptr [rbp+1C0h+var_E0], r15",
        "label": "loc_14296617C"
      },
      {
        "addr": "142966183",
        "instruction": "add rdi, 0Bh",
        "label": "loc_142966183"
      },
      {
        "addr": "142966187",
        "instruction": "mov [rbp+1C0h+Block], rbx"
      },
      {
        "addr": "14296618e",
        "instruction": "mov [rbp+1C0h+Block+8], rsi"
      },
      {
        "addr": "142966195",
        "instruction": "mov rcx, r15; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142966198",
        "instruction": "mov rdx, rdi; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14296619b",
        "instruction": "mov r8, rbx; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "14296619e",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "1429661a3",
        "instruction": "mov byte ptr [r15+rbx], 0"
      },
      {
        "addr": "1429661a8",
        "instruction": "cmp [rbp+1C0h+var_120], 1"
      },
      {
        "addr": "1429661af",
        "instruction": "jnz short loc_142966214",
        "refs": [
          {
            "addr": "0x142966214",
            "name": "loc_142966214"
          }
        ]
      },
      {
        "addr": "1429661b1",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_130+8]"
      },
      {
        "addr": "1429661b8",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429661bc",
        "instruction": "jb short loc_1429661F6",
        "refs": [
          {
            "addr": "0x1429661f6",
            "name": "loc_1429661F6"
          }
        ]
      },
      {
        "addr": "1429661be",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_140]"
      },
      {
        "addr": "1429661c5",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1429661c9",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429661d0",
        "instruction": "jb short loc_1429661F1",
        "refs": [
          {
            "addr": "0x1429661f1",
            "name": "loc_1429661F1"
          }
        ]
      },
      {
        "addr": "1429661d2",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "1429661d6",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429661da",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "1429661dd",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429661e1",
        "instruction": "jnb loc_14296726A",
        "refs": [
          {
            "addr": "0x14296726a",
            "name": "loc_14296726A"
          }
        ]
      },
      {
        "addr": "1429661e7",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "1429661eb",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429661ee",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1429661f1",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429661F1",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429661f6",
        "instruction": "movaps xmm0, [rbp+1C0h+var_E0]",
        "label": "loc_1429661F6"
      },
      {
        "addr": "1429661fd",
        "instruction": "movaps xmm1, xmmword ptr [rbp+1C0h+Block]"
      },
      {
        "addr": "142966204",
        "instruction": "movaps [rbp+1C0h+var_130], xmm1"
      },
      {
        "addr": "14296620b",
        "instruction": "movaps [rbp+1C0h+var_140], xmm0"
      },
      {
        "addr": "142966212",
        "instruction": "jmp short loc_142966237",
        "refs": [
          {
            "addr": "0x142966237",
            "name": "loc_142966237"
          }
        ]
      },
      {
        "addr": "142966214",
        "instruction": "movaps xmm0, [rbp+1C0h+var_E0]",
        "label": "loc_142966214"
      },
      {
        "addr": "14296621b",
        "instruction": "movaps xmm1, xmmword ptr [rbp+1C0h+Block]"
      },
      {
        "addr": "142966222",
        "instruction": "movaps [rbp+1C0h+var_130], xmm1"
      },
      {
        "addr": "142966229",
        "instruction": "movaps [rbp+1C0h+var_140], xmm0"
      },
      {
        "addr": "142966230",
        "instruction": "mov [rbp+1C0h+var_120], 1"
      },
      {
        "addr": "142966237",
        "instruction": "lea rsi, [rbp+1C0h+var_80]",
        "label": "loc_142966237"
      },
      {
        "addr": "14296623e",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142966241",
        "instruction": "call sub_1408AA4F0",
        "refs": [
          {
            "addr": "0x1408aa4f0",
            "name": "sub_1408AA4F0"
          }
        ]
      },
      {
        "addr": "142966246",
        "instruction": "cmp [rbp+1C0h+var_120], 1"
      },
      {
        "addr": "14296624d",
        "instruction": "jnz short loc_142966270",
        "refs": [
          {
            "addr": "0x142966270",
            "name": "loc_142966270"
          }
        ]
      },
      {
        "addr": "14296624f",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_130]"
      },
      {
        "addr": "142966256",
        "instruction": "cmp qword ptr [rbp+1C0h+var_130+8], 10h"
      },
      {
        "addr": "14296625e",
        "instruction": "mov [rbp+1C0h+Buf1], rsi"
      },
      {
        "addr": "142966265",
        "instruction": "jb short loc_142966277",
        "refs": [
          {
            "addr": "0x142966277",
            "name": "loc_142966277"
          }
        ]
      },
      {
        "addr": "142966267",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_140]"
      },
      {
        "addr": "14296626e",
        "instruction": "jmp short loc_14296627E",
        "refs": [
          {
            "addr": "0x14296627e",
            "name": "loc_14296627E"
          }
        ]
      },
      {
        "addr": "142966270",
        "instruction": "xor ebx, ebx",
        "label": "loc_142966270"
      },
      {
        "addr": "142966272",
        "instruction": "jmp loc_142966A9D",
        "refs": [
          {
            "addr": "0x142966a9d",
            "name": "loc_142966A9D"
          }
        ]
      },
      {
        "addr": "142966277",
        "instruction": "lea rcx, [rbp+1C0h+var_140]",
        "label": "loc_142966277"
      },
      {
        "addr": "14296627e",
        "instruction": "mov [rbp+1C0h+var_200], rcx",
        "label": "loc_14296627E"
      },
      {
        "addr": "142966282",
        "instruction": "mov [rbp+1C0h+var_1F8], rax"
      },
      {
        "addr": "142966286",
        "instruction": "lea rdi, [rbp+1C0h+var_1E8]",
        "label": "loc_142966286"
      },
      {
        "addr": "14296628a",
        "instruction": "lea rdx, [rbp+1C0h+var_200]"
      },
      {
        "addr": "14296628e",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142966291",
        "instruction": "xor r8d, r8d"
      },
      {
        "addr": "142966294",
        "instruction": "call sub_140071700",
        "refs": [
          {
            "addr": "0x140071700",
            "name": "sub_140071700"
          }
        ]
      },
      {
        "addr": "142966299",
        "instruction": "nop"
      },
      {
        "addr": "14296629a",
        "instruction": "cmp [rbp+1C0h+var_1C8], 0"
      },
      {
        "addr": "14296629e",
        "instruction": "jz loc_142966712",
        "refs": [
          {
            "addr": "0x142966712",
            "name": "loc_142966712"
          }
        ]
      },
      {
        "addr": "1429662a4",
        "instruction": "movdqu xmm0, cs:xmmword_1503B38D0",
        "refs": [
          {
            "addr": "0x1503b38d0",
            "name": "xmmword_1503B38D0"
          }
        ]
      },
      {
        "addr": "1429662ac",
        "instruction": "movdqa [rbp+1C0h+var_210], xmm0"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x20",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_218",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x30",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1D8",
        "offset": "0x68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1D0",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C8",
        "offset": "0x78",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1C0",
        "offset": "0x80",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0x90",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0xa0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_190",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_188",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_180",
        "offset": "0xc0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_168",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_160",
        "offset": "0xe0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_150",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_148",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x100",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_130",
        "offset": "0x110",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x120",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_118",
        "offset": "0x128",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Buf1",
        "offset": "0x130",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_108",
        "offset": "0x138",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x140",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x148",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x150",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x158",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x160",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "Block",
        "offset": "0x170",
        "size": "0x10",
        "type": "void *[2]"
      },
      {
        "name": "var_C0",
        "offset": "0x180",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x190",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x1a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x1a8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x1b0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_88",
        "offset": "0x1b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x1c0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_70",
        "offset": "0x1d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_58",
        "offset": "0x1e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x1f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0x1f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0x200",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x248",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x258",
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
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1276,
  "cursor": {
    "next": 240
  }
}
```
