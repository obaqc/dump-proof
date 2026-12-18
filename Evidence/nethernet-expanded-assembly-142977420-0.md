# NetherNet assembly 0x142977420 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 139; declared 139.

```json
{
  "addr": "0x142977420",
  "asm": {
    "name": "sub_142977420",
    "start_ea": "0x142977420",
    "segment": ".text",
    "lines": [
      {
        "addr": "142977420",
        "instruction": "push rbp",
        "label": "sub_142977420"
      },
      {
        "addr": "142977421",
        "instruction": "push r15"
      },
      {
        "addr": "142977423",
        "instruction": "push r14"
      },
      {
        "addr": "142977425",
        "instruction": "push r12"
      },
      {
        "addr": "142977427",
        "instruction": "push rsi"
      },
      {
        "addr": "142977428",
        "instruction": "push rdi"
      },
      {
        "addr": "142977429",
        "instruction": "push rbx"
      },
      {
        "addr": "14297742a",
        "instruction": "sub rsp, 50h"
      },
      {
        "addr": "14297742e",
        "instruction": "lea rbp, [rsp+50h]"
      },
      {
        "addr": "142977433",
        "instruction": "mov [rbp+30h+var_38], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14297743b",
        "instruction": "mov rsi, r9"
      },
      {
        "addr": "14297743e",
        "instruction": "mov rdi, r8"
      },
      {
        "addr": "142977441",
        "instruction": "mov rbx, rdx"
      },
      {
        "addr": "142977444",
        "instruction": "mov r14, rcx"
      },
      {
        "addr": "142977447",
        "instruction": "lea r15, [rcx+50h]"
      },
      {
        "addr": "14297744b",
        "instruction": "mov rcx, r15; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "14297744e",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "142977453",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142977455",
        "instruction": "jnz loc_142977591",
        "refs": [
          {
            "addr": "0x142977591",
            "name": "loc_142977591"
          }
        ]
      },
      {
        "addr": "14297745b",
        "instruction": "cmp dword ptr [r14+9Ch], 7FFFFFFFh"
      },
      {
        "addr": "142977466",
        "instruction": "jz loc_14297759B",
        "refs": [
          {
            "addr": "0x14297759b",
            "name": "loc_14297759B"
          }
        ]
      },
      {
        "addr": "14297746c",
        "instruction": "mov r14, [r14+40h]"
      },
      {
        "addr": "142977470",
        "instruction": "mov rax, [rbx+10h]"
      },
      {
        "addr": "142977474",
        "instruction": "mov [rbp+30h+var_50], rax"
      },
      {
        "addr": "142977478",
        "instruction": "movups xmm0, xmmword ptr [rbx]"
      },
      {
        "addr": "14297747b",
        "instruction": "movaps [rbp+30h+var_60], xmm0"
      },
      {
        "addr": "14297747f",
        "instruction": "lea r12, [r14+30h]"
      },
      {
        "addr": "142977483",
        "instruction": "mov rcx, r12; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977486",
        "instruction": "call _Mtx_trylock",
        "refs": [
          {
            "addr": "0x1500cac10",
            "name": "_Mtx_trylock"
          }
        ]
      },
      {
        "addr": "14297748b",
        "instruction": "test eax, eax"
      },
      {
        "addr": "14297748d",
        "instruction": "jz short loc_142977496",
        "refs": [
          {
            "addr": "0x142977496",
            "name": "loc_142977496"
          }
        ]
      },
      {
        "addr": "14297748f",
        "instruction": "xor edi, edi"
      },
      {
        "addr": "142977491",
        "instruction": "jmp loc_142977578",
        "refs": [
          {
            "addr": "0x142977578",
            "name": "loc_142977578"
          }
        ]
      },
      {
        "addr": "142977496",
        "instruction": "cmp dword ptr [r14+7Ch], 7FFFFFFFh",
        "label": "loc_142977496"
      },
      {
        "addr": "14297749e",
        "instruction": "jnz short loc_1429774AF",
        "refs": [
          {
            "addr": "0x1429774af",
            "name": "loc_1429774AF"
          }
        ]
      },
      {
        "addr": "1429774a0",
        "instruction": "mov dword ptr [r14+7Ch], 7FFFFFFEh"
      },
      {
        "addr": "1429774a8",
        "instruction": "xor edi, edi"
      },
      {
        "addr": "1429774aa",
        "instruction": "jmp loc_142977578",
        "refs": [
          {
            "addr": "0x142977578",
            "name": "loc_142977578"
          }
        ]
      },
      {
        "addr": "1429774af",
        "instruction": "lea rcx, [r14+80h]",
        "label": "loc_1429774AF"
      },
      {
        "addr": "1429774b6",
        "instruction": "lea rdx, [rbp+30h+var_60]"
      },
      {
        "addr": "1429774ba",
        "instruction": "call sub_1429A8F20",
        "refs": [
          {
            "addr": "0x1429a8f20",
            "name": "sub_1429A8F20"
          }
        ]
      },
      {
        "addr": "1429774bf",
        "instruction": "cmp rax, [r14+80h]"
      },
      {
        "addr": "1429774c6",
        "instruction": "jz loc_14297756E",
        "refs": [
          {
            "addr": "0x14297756e",
            "name": "loc_14297756E"
          }
        ]
      },
      {
        "addr": "1429774cc",
        "instruction": "mov rcx, [rax+38h]"
      },
      {
        "addr": "1429774d0",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429774d4",
        "instruction": "cmp rcx, rax"
      },
      {
        "addr": "1429774d7",
        "instruction": "jz loc_14297756E",
        "refs": [
          {
            "addr": "0x14297756e",
            "name": "loc_14297756E"
          }
        ]
      },
      {
        "addr": "1429774dd",
        "instruction": "nop dword ptr [rax]"
      },
      {
        "addr": "1429774e0",
        "instruction": "mov rbx, [rcx]",
        "label": "loc_1429774E0"
      },
      {
        "addr": "1429774e3",
        "instruction": "mov rdx, [rbx+60h]"
      },
      {
        "addr": "1429774e7",
        "instruction": "cmp [rdx+80h], rdi"
      },
      {
        "addr": "1429774ee",
        "instruction": "jz short loc_1429774FB",
        "refs": [
          {
            "addr": "0x1429774fb",
            "name": "loc_1429774FB"
          }
        ]
      },
      {
        "addr": "1429774f0",
        "instruction": "add rcx, 8"
      },
      {
        "addr": "1429774f4",
        "instruction": "cmp rcx, rax"
      },
      {
        "addr": "1429774f7",
        "instruction": "jnz short loc_1429774E0",
        "refs": [
          {
            "addr": "0x1429774e0",
            "name": "loc_1429774E0"
          }
        ]
      },
      {
        "addr": "1429774f9",
        "instruction": "jmp short loc_14297756E",
        "refs": [
          {
            "addr": "0x14297756e",
            "name": "loc_14297756E"
          }
        ]
      },
      {
        "addr": "1429774fb",
        "instruction": "lea rdi, [rbx+148h]",
        "label": "loc_1429774FB"
      },
      {
        "addr": "142977502",
        "instruction": "mov rcx, rdi; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977505",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "14297750a",
        "instruction": "test eax, eax"
      },
      {
        "addr": "14297750c",
        "instruction": "jnz loc_1429775B1",
        "refs": [
          {
            "addr": "0x1429775b1",
            "name": "loc_1429775B1"
          }
        ]
      },
      {
        "addr": "142977512",
        "instruction": "cmp dword ptr [rbx+194h], 7FFFFFFFh"
      },
      {
        "addr": "14297751c",
        "instruction": "jz loc_1429775C4",
        "refs": [
          {
            "addr": "0x1429775c4",
            "name": "loc_1429775C4"
          }
        ]
      },
      {
        "addr": "142977522",
        "instruction": "cmp qword ptr [rbx+1B8h], 0"
      },
      {
        "addr": "14297752a",
        "instruction": "jz short loc_142977566",
        "refs": [
          {
            "addr": "0x142977566",
            "name": "loc_142977566"
          }
        ]
      },
      {
        "addr": "14297752c",
        "instruction": "mov rax, [rbx+1A8h]"
      },
      {
        "addr": "142977533",
        "instruction": "dec rax"
      },
      {
        "addr": "142977536",
        "instruction": "and rax, [rbx+1B0h]"
      },
      {
        "addr": "14297753d",
        "instruction": "mov rcx, [rbx+1A0h]"
      },
      {
        "addr": "142977544",
        "instruction": "mov rax, [rcx+rax*8]"
      },
      {
        "addr": "142977548",
        "instruction": "mov r14, [rax]"
      },
      {
        "addr": "14297754b",
        "instruction": "mov rbx, [rax+8]"
      },
      {
        "addr": "14297754f",
        "instruction": "mov rcx, rdi; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977552",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977557",
        "instruction": "mov dil, 1"
      },
      {
        "addr": "14297755a",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "14297755d",
        "instruction": "jz short loc_142977570",
        "refs": [
          {
            "addr": "0x142977570",
            "name": "loc_142977570"
          }
        ]
      },
      {
        "addr": "14297755f",
        "instruction": "sub ebx, r14d"
      },
      {
        "addr": "142977562",
        "instruction": "mov [rsi], ebx"
      },
      {
        "addr": "142977564",
        "instruction": "jmp short loc_142977570",
        "refs": [
          {
            "addr": "0x142977570",
            "name": "loc_142977570"
          }
        ]
      },
      {
        "addr": "142977566",
        "instruction": "mov rcx, rdi; _Mtx_t",
        "label": "loc_142977566",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977569",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "14297756e",
        "instruction": "xor edi, edi",
        "label": "loc_14297756E"
      },
      {
        "addr": "142977570",
        "instruction": "mov rcx, r12; _Mtx_t",
        "label": "loc_142977570",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977573",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977578",
        "instruction": "mov rcx, r15; _Mtx_t",
        "label": "loc_142977578",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "14297757b",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977580",
        "instruction": "mov eax, edi"
      },
      {
        "addr": "142977582",
        "instruction": "add rsp, 50h"
      },
      {
        "addr": "142977586",
        "instruction": "pop rbx"
      },
      {
        "addr": "142977587",
        "instruction": "pop rdi"
      },
      {
        "addr": "142977588",
        "instruction": "pop rsi"
      },
      {
        "addr": "142977589",
        "instruction": "pop r12"
      },
      {
        "addr": "14297758b",
        "instruction": "pop r14"
      },
      {
        "addr": "14297758d",
        "instruction": "pop r15"
      },
      {
        "addr": "14297758f",
        "instruction": "pop rbp"
      },
      {
        "addr": "142977590",
        "instruction": "retn"
      },
      {
        "addr": "142977591",
        "instruction": "mov ecx, 5; int",
        "label": "loc_142977591",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142977596",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "14297759b",
        "instruction": "mov dword ptr [r14+9Ch], 7FFFFFFEh",
        "label": "loc_14297759B"
      },
      {
        "addr": "1429775a6",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429775ab",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "1429775b0",
        "instruction": "nop"
      },
      {
        "addr": "1429775b1",
        "instruction": "mov [rbp+30h+var_40], r12",
        "label": "loc_1429775B1"
      },
      {
        "addr": "1429775b5",
        "instruction": "mov [rbp+30h+var_48], r15"
      },
      {
        "addr": "1429775b9",
        "instruction": "mov ecx, 5; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429775be",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "1429775c3",
        "instruction": "nop"
      },
      {
        "addr": "1429775c4",
        "instruction": "mov [rbp+30h+var_40], r12",
        "label": "loc_1429775C4"
      },
      {
        "addr": "1429775c8",
        "instruction": "mov [rbp+30h+var_48], r15"
      },
      {
        "addr": "1429775cc",
        "instruction": "mov dword ptr [rbx+194h], 7FFFFFFEh"
      },
      {
        "addr": "1429775d6",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429775db",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "1429775e0",
        "instruction": "nop"
      },
      {
        "addr": "1429775e1",
        "instruction": "int 3; Trap to Debugger",
        "label": "loc_1429775E1",
        "comments": [
          "Trap to Debugger"
        ]
      },
      {
        "addr": "1429775f0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429775F0"
      },
      {
        "addr": "1429775f5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429775f6",
        "instruction": "push r15"
      },
      {
        "addr": "1429775f8",
        "instruction": "push r14"
      },
      {
        "addr": "1429775fa",
        "instruction": "push r12"
      },
      {
        "addr": "1429775fc",
        "instruction": "push rsi"
      },
      {
        "addr": "1429775fd",
        "instruction": "push rdi"
      },
      {
        "addr": "1429775fe",
        "instruction": "push rbx"
      },
      {
        "addr": "1429775ff",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "142977603",
        "instruction": "lea rbp, [rdx+50h]"
      },
      {
        "addr": "142977607",
        "instruction": "mov rcx, [rbp+30h+var_40]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "14297760b",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977610",
        "instruction": "mov rcx, [rbp+30h+var_48]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977614",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977619",
        "instruction": "nop"
      },
      {
        "addr": "14297761a",
        "instruction": "add rsp, 20h"
      },
      {
        "addr": "14297761e",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297761f",
        "instruction": "pop rdi"
      },
      {
        "addr": "142977620",
        "instruction": "pop rsi"
      },
      {
        "addr": "142977621",
        "instruction": "pop r12"
      },
      {
        "addr": "142977623",
        "instruction": "pop r14"
      },
      {
        "addr": "142977625",
        "instruction": "pop r15"
      },
      {
        "addr": "142977627",
        "instruction": "pop rbp"
      },
      {
        "addr": "142977628",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_60",
        "offset": "0x20",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0x38",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_40",
        "offset": "0x40",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_38",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x88",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x98",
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
        "type": "__int128 *"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "_DWORD *"
      }
    ]
  },
  "instruction_count": 139,
  "total_instructions": 139,
  "cursor": {
    "done": true
  }
}
```
