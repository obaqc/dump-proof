# NetherNet assembly 0x1423720E0 offset 480

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x1423720E0",
  "asm": {
    "name": "sub_1423720E0",
    "start_ea": "0x1423720e0",
    "segment": ".text",
    "lines": [
      {
        "addr": "142372955",
        "instruction": "mov qword ptr [rbp+1C0h+var_B0+8], rax"
      },
      {
        "addr": "14237295c",
        "instruction": "lea rdx, [rbp+1C0h+var_B0]",
        "label": "loc_14237295C"
      },
      {
        "addr": "142372963",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372966",
        "instruction": "call sub_14110A7C0",
        "refs": [
          {
            "addr": "0x14110a7c0",
            "name": "sub_14110A7C0"
          }
        ]
      },
      {
        "addr": "14237296b",
        "instruction": "nop"
      },
      {
        "addr": "14237296c",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_80]"
      },
      {
        "addr": "142372973",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "14237297a",
        "instruction": "xorps xmm7, xmm7"
      },
      {
        "addr": "14237297d",
        "instruction": "movaps [rbp+1C0h+var_80], xmm7"
      },
      {
        "addr": "142372984",
        "instruction": "lea rdx, [rax+90h]"
      },
      {
        "addr": "14237298b",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14237298e",
        "instruction": "cmovz rdx, rax"
      },
      {
        "addr": "142372992",
        "instruction": "mov qword ptr [rbp+1C0h+var_190], rdx"
      },
      {
        "addr": "142372996",
        "instruction": "mov qword ptr [rbp+1C0h+var_190+8], rcx"
      },
      {
        "addr": "14237299a",
        "instruction": "lea rcx, [rbp+1C0h+var_F0]"
      },
      {
        "addr": "1423729a1",
        "instruction": "lea rdx, [rbp+1C0h+var_190]"
      },
      {
        "addr": "1423729a5",
        "instruction": "call sub_140996AF0",
        "refs": [
          {
            "addr": "0x140996af0",
            "name": "sub_140996AF0"
          }
        ]
      },
      {
        "addr": "1423729aa",
        "instruction": "nop"
      },
      {
        "addr": "1423729ab",
        "instruction": "movaps xmm6, [rbp+1C0h+var_F0]",
        "label": "loc_1423729AB"
      },
      {
        "addr": "1423729b2",
        "instruction": "movaps [rbp+1C0h+var_F0], xmm7"
      },
      {
        "addr": "1423729b9",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "1423729c0",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "1423729c3",
        "instruction": "jz short loc_1423729F0",
        "refs": [
          {
            "addr": "0x1423729f0",
            "name": "loc_1423729F0"
          }
        ]
      },
      {
        "addr": "1423729c5",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "1423729c9",
        "instruction": "jnz short loc_1423729F0",
        "refs": [
          {
            "addr": "0x1423729f0",
            "name": "loc_1423729F0"
          }
        ]
      },
      {
        "addr": "1423729cb",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1423729ce",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "1423729d1",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1423729d4",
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
        "addr": "1423729da",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "1423729de",
        "instruction": "jnz short loc_1423729F0",
        "refs": [
          {
            "addr": "0x1423729f0",
            "name": "loc_1423729F0"
          }
        ]
      },
      {
        "addr": "1423729e0",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1423729e3",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1423729e7",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1423729ea",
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
        "addr": "1423729f0",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_E0+8]",
        "label": "loc_1423729F0"
      },
      {
        "addr": "1423729f7",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "1423729fa",
        "instruction": "jz short loc_142372A27",
        "refs": [
          {
            "addr": "0x142372a27",
            "name": "loc_142372A27"
          }
        ]
      },
      {
        "addr": "1423729fc",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142372a00",
        "instruction": "jnz short loc_142372A27",
        "refs": [
          {
            "addr": "0x142372a27",
            "name": "loc_142372A27"
          }
        ]
      },
      {
        "addr": "142372a02",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372a05",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142372a08",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372a0b",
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
        "addr": "142372a11",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142372a15",
        "instruction": "jnz short loc_142372A27",
        "refs": [
          {
            "addr": "0x142372a27",
            "name": "loc_142372A27"
          }
        ]
      },
      {
        "addr": "142372a17",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372a1a",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142372a1e",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372a21",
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
        "addr": "142372a27",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_210+8]",
        "label": "loc_142372A27"
      },
      {
        "addr": "142372a2b",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142372a2e",
        "instruction": "jz short loc_142372A5B",
        "refs": [
          {
            "addr": "0x142372a5b",
            "name": "loc_142372A5B"
          }
        ]
      },
      {
        "addr": "142372a30",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142372a34",
        "instruction": "jnz short loc_142372A5B",
        "refs": [
          {
            "addr": "0x142372a5b",
            "name": "loc_142372A5B"
          }
        ]
      },
      {
        "addr": "142372a36",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372a39",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142372a3c",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372a3f",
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
        "addr": "142372a45",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142372a49",
        "instruction": "jnz short loc_142372A5B",
        "refs": [
          {
            "addr": "0x142372a5b",
            "name": "loc_142372A5B"
          }
        ]
      },
      {
        "addr": "142372a4b",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372a4e",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142372a52",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372a55",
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
        "addr": "142372a5b",
        "instruction": "movups xmmword ptr [rdi], xmm6",
        "label": "loc_142372A5B"
      },
      {
        "addr": "142372a5e",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_200+8]"
      },
      {
        "addr": "142372a62",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142372a65",
        "instruction": "jz short loc_142372A92",
        "refs": [
          {
            "addr": "0x142372a92",
            "name": "loc_142372A92"
          }
        ]
      },
      {
        "addr": "142372a67",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142372a6b",
        "instruction": "jnz short loc_142372A92",
        "refs": [
          {
            "addr": "0x142372a92",
            "name": "loc_142372A92"
          }
        ]
      },
      {
        "addr": "142372a6d",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372a70",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142372a73",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372a76",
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
        "addr": "142372a7c",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142372a80",
        "instruction": "jnz short loc_142372A92",
        "refs": [
          {
            "addr": "0x142372a92",
            "name": "loc_142372A92"
          }
        ]
      },
      {
        "addr": "142372a82",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372a85",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142372a89",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372a8c",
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
        "addr": "142372a92",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_130+8]",
        "label": "loc_142372A92"
      },
      {
        "addr": "142372a99",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142372a9c",
        "instruction": "jz short loc_142372AC9",
        "refs": [
          {
            "addr": "0x142372ac9",
            "name": "loc_142372AC9"
          }
        ]
      },
      {
        "addr": "142372a9e",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142372aa2",
        "instruction": "jnz short loc_142372AC9",
        "refs": [
          {
            "addr": "0x142372ac9",
            "name": "loc_142372AC9"
          }
        ]
      },
      {
        "addr": "142372aa4",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372aa7",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142372aaa",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372aad",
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
        "addr": "142372ab3",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142372ab7",
        "instruction": "jnz short loc_142372AC9",
        "refs": [
          {
            "addr": "0x142372ac9",
            "name": "loc_142372AC9"
          }
        ]
      },
      {
        "addr": "142372ab9",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372abc",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142372ac0",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372ac3",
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
        "addr": "142372ac9",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_180+8]",
        "label": "loc_142372AC9"
      },
      {
        "addr": "142372acd",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142372ad0",
        "instruction": "jz short loc_142372AFD",
        "refs": [
          {
            "addr": "0x142372afd",
            "name": "loc_142372AFD"
          }
        ]
      },
      {
        "addr": "142372ad2",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142372ad6",
        "instruction": "jnz short loc_142372AFD",
        "refs": [
          {
            "addr": "0x142372afd",
            "name": "loc_142372AFD"
          }
        ]
      },
      {
        "addr": "142372ad8",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372adb",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142372ade",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372ae1",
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
        "addr": "142372ae7",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142372aeb",
        "instruction": "jnz short loc_142372AFD",
        "refs": [
          {
            "addr": "0x142372afd",
            "name": "loc_142372AFD"
          }
        ]
      },
      {
        "addr": "142372aed",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372af0",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142372af4",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372af7",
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
        "addr": "142372afd",
        "instruction": "mov rax, rdi",
        "label": "loc_142372AFD"
      },
      {
        "addr": "142372b00",
        "instruction": "movaps xmm6, [rbp+1C0h+var_60]"
      },
      {
        "addr": "142372b07",
        "instruction": "movaps xmm7, [rbp+1C0h+var_50]"
      },
      {
        "addr": "142372b0e",
        "instruction": "add rsp, 208h"
      },
      {
        "addr": "142372b15",
        "instruction": "pop rbx"
      },
      {
        "addr": "142372b16",
        "instruction": "pop rdi"
      },
      {
        "addr": "142372b17",
        "instruction": "pop rsi"
      },
      {
        "addr": "142372b18",
        "instruction": "pop r12"
      },
      {
        "addr": "142372b1a",
        "instruction": "pop r13"
      },
      {
        "addr": "142372b1c",
        "instruction": "pop r14"
      },
      {
        "addr": "142372b1e",
        "instruction": "pop r15"
      },
      {
        "addr": "142372b20",
        "instruction": "pop rbp"
      },
      {
        "addr": "142372b21",
        "instruction": "retn"
      },
      {
        "addr": "142372b22",
        "instruction": "mov ecx, 48h ; 'H'",
        "label": "loc_142372B22"
      },
      {
        "addr": "142372b27",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142372b2c",
        "instruction": "nop"
      },
      {
        "addr": "142372b2d",
        "instruction": "jmp loc_142372155",
        "refs": [
          {
            "addr": "0x142372155",
            "name": "loc_142372155"
          }
        ]
      },
      {
        "addr": "142372b32",
        "instruction": "mov rcx, [rbp+1C0h+var_88]",
        "label": "loc_142372B32"
      },
      {
        "addr": "142372b39",
        "instruction": "mov [rbp+1C0h+var_90], rcx"
      },
      {
        "addr": "142372b40",
        "instruction": "lea rcx, [r15+28h]",
        "label": "loc_142372B40"
      },
      {
        "addr": "142372b44",
        "instruction": "mov [rbp+1C0h+var_198], rax"
      },
      {
        "addr": "142372b48",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142372b4d",
        "instruction": "mov rax, [rbp+1C0h+var_198]"
      },
      {
        "addr": "142372b51",
        "instruction": "jmp loc_142372416",
        "refs": [
          {
            "addr": "0x142372416",
            "name": "loc_142372416"
          }
        ]
      },
      {
        "addr": "142372b56",
        "instruction": "mov rax, [rbp+1C0h+var_88]",
        "label": "loc_142372B56"
      },
      {
        "addr": "142372b5d",
        "instruction": "mov [rbp+1C0h+var_90], rax"
      },
      {
        "addr": "142372b64",
        "instruction": "lea rcx, [r15+1]"
      },
      {
        "addr": "142372b68",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142372b6d",
        "instruction": "nop"
      },
      {
        "addr": "142372b6e",
        "instruction": "xor eax, eax"
      },
      {
        "addr": "142372b70",
        "instruction": "jmp loc_142372450",
        "refs": [
          {
            "addr": "0x142372450",
            "name": "loc_142372450"
          }
        ]
      },
      {
        "addr": "142372b75",
        "instruction": "mov [rbp+1C0h+var_98], r13",
        "label": "loc_142372B75"
      },
      {
        "addr": "142372b7c",
        "instruction": "mov ecx, 5; int",
        "label": "loc_142372B7C",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142372b81",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142372b86",
        "instruction": "nop"
      },
      {
        "addr": "142372b87",
        "instruction": "mov dword ptr [rbx+0E4h], 7FFFFFFEh",
        "label": "loc_142372B87"
      },
      {
        "addr": "142372b91",
        "instruction": "mov [rbp+1C0h+var_98], r13"
      },
      {
        "addr": "142372b98",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142372b9d",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142372ba2",
        "instruction": "nop"
      },
      {
        "addr": "142372ba3",
        "instruction": "mov rax, [rbp+1C0h+var_88]",
        "label": "loc_142372BA3"
      },
      {
        "addr": "142372baa",
        "instruction": "mov [rbp+1C0h+var_90], rax"
      },
      {
        "addr": "142372bb1",
        "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
        "label": "loc_142372BB1",
        "refs": [
          {
            "addr": "0x1408aa060",
            "name": "unknown_libname_5"
          }
        ]
      },
      {
        "addr": "142372bb7",
        "instruction": "mov [rsp+240h+Reserved], 0; Reserved",
        "label": "loc_142372BB7",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "142372bc0",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "142372bc2",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "142372bc4",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "142372bc7",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "142372bca",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "142372be0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142372BE0"
      },
      {
        "addr": "142372be5",
        "instruction": "push rbp"
      },
      {
        "addr": "142372be6",
        "instruction": "push r15"
      },
      {
        "addr": "142372be8",
        "instruction": "push r14"
      },
      {
        "addr": "142372bea",
        "instruction": "push r13"
      },
      {
        "addr": "142372bec",
        "instruction": "push r12"
      },
      {
        "addr": "142372bee",
        "instruction": "push rsi"
      },
      {
        "addr": "142372bef",
        "instruction": "push rdi"
      },
      {
        "addr": "142372bf0",
        "instruction": "push rbx"
      },
      {
        "addr": "142372bf1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142372bf5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142372bfc",
        "instruction": "movaps [rsp+90h+var_60], xmm7"
      },
      {
        "addr": "142372c01",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142372c06",
        "instruction": "lea rcx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "142372c0d",
        "instruction": "call sub_1408AF1B0",
        "refs": [
          {
            "addr": "0x1408af1b0",
            "name": "sub_1408AF1B0"
          }
        ]
      },
      {
        "addr": "142372c12",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142372c17",
        "instruction": "movaps xmm7, [rsp+90h+var_60]"
      },
      {
        "addr": "142372c1c",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142372c20",
        "instruction": "pop rbx"
      },
      {
        "addr": "142372c21",
        "instruction": "pop rdi"
      },
      {
        "addr": "142372c22",
        "instruction": "pop rsi"
      },
      {
        "addr": "142372c23",
        "instruction": "pop r12"
      },
      {
        "addr": "142372c25",
        "instruction": "pop r13"
      },
      {
        "addr": "142372c27",
        "instruction": "pop r14"
      },
      {
        "addr": "142372c29",
        "instruction": "pop r15"
      },
      {
        "addr": "142372c2b",
        "instruction": "pop rbp"
      },
      {
        "addr": "142372c2c",
        "instruction": "retn"
      },
      {
        "addr": "142372c30",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142372C30"
      },
      {
        "addr": "142372c35",
        "instruction": "push rbp"
      },
      {
        "addr": "142372c36",
        "instruction": "push r15"
      },
      {
        "addr": "142372c38",
        "instruction": "push r14"
      },
      {
        "addr": "142372c3a",
        "instruction": "push r13"
      },
      {
        "addr": "142372c3c",
        "instruction": "push r12"
      },
      {
        "addr": "142372c3e",
        "instruction": "push rsi"
      },
      {
        "addr": "142372c3f",
        "instruction": "push rdi"
      },
      {
        "addr": "142372c40",
        "instruction": "push rbx"
      },
      {
        "addr": "142372c41",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142372c45",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142372c4c",
        "instruction": "movaps [rsp+90h+var_60], xmm7"
      },
      {
        "addr": "142372c51",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142372c56",
        "instruction": "lea rcx, [rbp+1C0h+var_130]"
      },
      {
        "addr": "142372c5d",
        "instruction": "call sub_1400A2BE0",
        "refs": [
          {
            "addr": "0x1400a2be0",
            "name": "sub_1400A2BE0"
          }
        ]
      },
      {
        "addr": "142372c62",
        "instruction": "lea rcx, [rbp+1C0h+var_F0]"
      },
      {
        "addr": "142372c69",
        "instruction": "call sub_1408AF1B0",
        "refs": [
          {
            "addr": "0x1408af1b0",
            "name": "sub_1408AF1B0"
          }
        ]
      },
      {
        "addr": "142372c6e",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142372c73",
        "instruction": "movaps xmm7, [rsp+90h+var_60]"
      },
      {
        "addr": "142372c78",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142372c7c",
        "instruction": "pop rbx"
      },
      {
        "addr": "142372c7d",
        "instruction": "pop rdi"
      },
      {
        "addr": "142372c7e",
        "instruction": "pop rsi"
      },
      {
        "addr": "142372c7f",
        "instruction": "pop r12"
      },
      {
        "addr": "142372c81",
        "instruction": "pop r13"
      },
      {
        "addr": "142372c83",
        "instruction": "pop r14"
      },
      {
        "addr": "142372c85",
        "instruction": "pop r15"
      },
      {
        "addr": "142372c87",
        "instruction": "pop rbp"
      },
      {
        "addr": "142372c88",
        "instruction": "retn"
      },
      {
        "addr": "142372c90",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142372C90"
      },
      {
        "addr": "142372c95",
        "instruction": "push rbp"
      },
      {
        "addr": "142372c96",
        "instruction": "push r15"
      },
      {
        "addr": "142372c98",
        "instruction": "push r14"
      },
      {
        "addr": "142372c9a",
        "instruction": "push r13"
      },
      {
        "addr": "142372c9c",
        "instruction": "push r12"
      },
      {
        "addr": "142372c9e",
        "instruction": "push rsi"
      },
      {
        "addr": "142372c9f",
        "instruction": "push rdi"
      },
      {
        "addr": "142372ca0",
        "instruction": "push rbx"
      },
      {
        "addr": "142372ca1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142372ca5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142372cac",
        "instruction": "movaps [rsp+90h+var_60], xmm7"
      },
      {
        "addr": "142372cb1",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142372cb6",
        "instruction": "lea rcx, [rbp+1C0h+var_F0]"
      },
      {
        "addr": "142372cbd",
        "instruction": "call sub_1408AF1B0",
        "refs": [
          {
            "addr": "0x1408af1b0",
            "name": "sub_1408AF1B0"
          }
        ]
      },
      {
        "addr": "142372cc2",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142372cc7",
        "instruction": "movaps xmm7, [rsp+90h+var_60]"
      },
      {
        "addr": "142372ccc",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142372cd0",
        "instruction": "pop rbx"
      },
      {
        "addr": "142372cd1",
        "instruction": "pop rdi"
      },
      {
        "addr": "142372cd2",
        "instruction": "pop rsi"
      },
      {
        "addr": "142372cd3",
        "instruction": "pop r12"
      },
      {
        "addr": "142372cd5",
        "instruction": "pop r13"
      },
      {
        "addr": "142372cd7",
        "instruction": "pop r14"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x88",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_218",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x98",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0xa8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0xc0",
        "size": "0x18",
        "type": "_BYTE[24]"
      },
      {
        "name": "var_1D0",
        "offset": "0xd8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x100",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x108",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_198",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x118",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_180",
        "offset": "0x128",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0x138",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_168",
        "offset": "0x140",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_160",
        "offset": "0x148",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0x150",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_150",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_140",
        "offset": "0x168",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_138",
        "offset": "0x170",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_130",
        "offset": "0x178",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x188",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_118",
        "offset": "0x190",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_100",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x1c8",
        "size": "0x18",
        "type": "_BYTE[24]"
      },
      {
        "name": "var_C8",
        "offset": "0x1e0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_98",
        "offset": "0x210",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x218",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x220",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_68",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x248",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x258",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x2a8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "_OWORD *",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "_OWORD *"
      },
      {
        "name": "arg2",
        "type": "_QWORD *"
      },
      {
        "name": "arg3",
        "type": "__int128 *"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 986,
  "cursor": {
    "next": 720
  }
}
```
