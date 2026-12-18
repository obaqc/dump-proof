# NetherNet assembly 0x1429770F0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 218; declared 218.

```json
{
  "addr": "0x1429770F0",
  "asm": {
    "name": "sub_1429770F0",
    "start_ea": "0x1429770f0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429770f0",
        "instruction": "push rbp",
        "label": "sub_1429770F0"
      },
      {
        "addr": "1429770f1",
        "instruction": "push r15"
      },
      {
        "addr": "1429770f3",
        "instruction": "push r14"
      },
      {
        "addr": "1429770f5",
        "instruction": "push r13"
      },
      {
        "addr": "1429770f7",
        "instruction": "push r12"
      },
      {
        "addr": "1429770f9",
        "instruction": "push rsi"
      },
      {
        "addr": "1429770fa",
        "instruction": "push rdi"
      },
      {
        "addr": "1429770fb",
        "instruction": "push rbx"
      },
      {
        "addr": "1429770fc",
        "instruction": "sub rsp, 0A8h"
      },
      {
        "addr": "142977103",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14297710b",
        "instruction": "mov [rbp+60h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142977113",
        "instruction": "mov rdi, r9"
      },
      {
        "addr": "142977116",
        "instruction": "mov r14, r8"
      },
      {
        "addr": "142977119",
        "instruction": "mov rbx, rdx"
      },
      {
        "addr": "14297711c",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14297711f",
        "instruction": "lea r15, [rcx+50h]"
      },
      {
        "addr": "142977123",
        "instruction": "mov rcx, r15; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977126",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "14297712b",
        "instruction": "test eax, eax"
      },
      {
        "addr": "14297712d",
        "instruction": "jnz loc_142977357",
        "refs": [
          {
            "addr": "0x142977357",
            "name": "loc_142977357"
          }
        ]
      },
      {
        "addr": "142977133",
        "instruction": "cmp dword ptr [rsi+9Ch], 7FFFFFFFh"
      },
      {
        "addr": "14297713d",
        "instruction": "jz loc_142977361",
        "refs": [
          {
            "addr": "0x142977361",
            "name": "loc_142977361"
          }
        ]
      },
      {
        "addr": "142977143",
        "instruction": "mov rsi, [rsi+40h]"
      },
      {
        "addr": "142977147",
        "instruction": "cmp qword ptr [rdi+18h], 10h"
      },
      {
        "addr": "14297714c",
        "instruction": "mov r12, rdi"
      },
      {
        "addr": "14297714f",
        "instruction": "jb short loc_142977154",
        "refs": [
          {
            "addr": "0x142977154",
            "name": "loc_142977154"
          }
        ]
      },
      {
        "addr": "142977151",
        "instruction": "mov r12, [rdi]"
      },
      {
        "addr": "142977154",
        "instruction": "mov edi, [rdi+10h]",
        "label": "loc_142977154"
      },
      {
        "addr": "142977157",
        "instruction": "mov rax, [rbx+10h]"
      },
      {
        "addr": "14297715b",
        "instruction": "mov [rbp+60h+var_A0], rax"
      },
      {
        "addr": "14297715f",
        "instruction": "movups xmm0, xmmword ptr [rbx]"
      },
      {
        "addr": "142977162",
        "instruction": "movaps [rbp+60h+var_B0], xmm0"
      },
      {
        "addr": "142977166",
        "instruction": "lea rbx, [rsi+30h]"
      },
      {
        "addr": "14297716a",
        "instruction": "mov rcx, rbx; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "14297716d",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "142977172",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142977174",
        "instruction": "mov [rbp+60h+var_50], r15"
      },
      {
        "addr": "142977178",
        "instruction": "jnz loc_142977376",
        "refs": [
          {
            "addr": "0x142977376",
            "name": "loc_142977376"
          }
        ]
      },
      {
        "addr": "14297717e",
        "instruction": "cmp dword ptr [rsi+7Ch], 7FFFFFFFh"
      },
      {
        "addr": "142977185",
        "instruction": "jz loc_142977381",
        "refs": [
          {
            "addr": "0x142977381",
            "name": "loc_142977381"
          }
        ]
      },
      {
        "addr": "14297718b",
        "instruction": "lea rcx, [rsi+80h]"
      },
      {
        "addr": "142977192",
        "instruction": "lea rdx, [rbp+60h+var_B0]"
      },
      {
        "addr": "142977196",
        "instruction": "call sub_1429A8F20",
        "refs": [
          {
            "addr": "0x1429a8f20",
            "name": "sub_1429A8F20"
          }
        ]
      },
      {
        "addr": "14297719b",
        "instruction": "cmp rax, [rsi+80h]"
      },
      {
        "addr": "1429771a2",
        "instruction": "mov [rbp+60h+var_48], rbx"
      },
      {
        "addr": "1429771a6",
        "instruction": "jz loc_14297732B",
        "refs": [
          {
            "addr": "0x14297732b",
            "name": "loc_14297732B"
          }
        ]
      },
      {
        "addr": "1429771ac",
        "instruction": "mov rcx, [rax+38h]"
      },
      {
        "addr": "1429771b0",
        "instruction": "mov rdx, [rax+40h]"
      },
      {
        "addr": "1429771b4",
        "instruction": "cmp rcx, rdx"
      },
      {
        "addr": "1429771b7",
        "instruction": "jz loc_14297732B",
        "refs": [
          {
            "addr": "0x14297732b",
            "name": "loc_14297732B"
          }
        ]
      },
      {
        "addr": "1429771bd",
        "instruction": "mov eax, [rbp+60h+arg_20]"
      },
      {
        "addr": "1429771c3",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429771d0",
        "instruction": "mov rbx, [rcx]",
        "label": "loc_1429771D0"
      },
      {
        "addr": "1429771d3",
        "instruction": "mov r8, [rbx+60h]"
      },
      {
        "addr": "1429771d7",
        "instruction": "cmp [r8+80h], r14"
      },
      {
        "addr": "1429771de",
        "instruction": "jz short loc_1429771EE",
        "refs": [
          {
            "addr": "0x1429771ee",
            "name": "loc_1429771EE"
          }
        ]
      },
      {
        "addr": "1429771e0",
        "instruction": "add rcx, 8"
      },
      {
        "addr": "1429771e4",
        "instruction": "cmp rcx, rdx"
      },
      {
        "addr": "1429771e7",
        "instruction": "jnz short loc_1429771D0",
        "refs": [
          {
            "addr": "0x1429771d0",
            "name": "loc_1429771D0"
          }
        ]
      },
      {
        "addr": "1429771e9",
        "instruction": "jmp loc_14297732B",
        "refs": [
          {
            "addr": "0x14297732b",
            "name": "loc_14297732B"
          }
        ]
      },
      {
        "addr": "1429771ee",
        "instruction": "mov r13, [rbx+140h]",
        "label": "loc_1429771EE"
      },
      {
        "addr": "1429771f5",
        "instruction": "add rbx, 110h"
      },
      {
        "addr": "1429771fc",
        "instruction": "cmp rdi, r13"
      },
      {
        "addr": "1429771ff",
        "instruction": "jbe loc_1429772C9",
        "refs": [
          {
            "addr": "0x1429772c9",
            "name": "loc_1429772C9"
          }
        ]
      },
      {
        "addr": "142977205",
        "instruction": "mov rcx, r13"
      },
      {
        "addr": "142977208",
        "instruction": "shl rcx, 8"
      },
      {
        "addr": "14297720c",
        "instruction": "sub rcx, r13"
      },
      {
        "addr": "14297720f",
        "instruction": "cmp rdi, rcx"
      },
      {
        "addr": "142977212",
        "instruction": "ja loc_14297732B",
        "refs": [
          {
            "addr": "0x14297732b",
            "name": "loc_14297732B"
          }
        ]
      },
      {
        "addr": "142977218",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "14297721b",
        "instruction": "jnz loc_1429772E3",
        "refs": [
          {
            "addr": "0x1429772e3",
            "name": "loc_1429772E3"
          }
        ]
      },
      {
        "addr": "142977221",
        "instruction": "mov [rbp+60h+var_78], r12"
      },
      {
        "addr": "142977225",
        "instruction": "lea eax, [rdi-1]"
      },
      {
        "addr": "142977228",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "14297722a",
        "instruction": "div r13d"
      },
      {
        "addr": "14297722d",
        "instruction": "mov r12d, eax"
      },
      {
        "addr": "142977230",
        "instruction": "lea eax, [r12+1]"
      },
      {
        "addr": "142977235",
        "instruction": "movzx r15d, al"
      },
      {
        "addr": "142977239",
        "instruction": "mov dword ptr [rbp+60h+var_70], r15d"
      },
      {
        "addr": "14297723d",
        "instruction": "mov [rbp+60h+var_98], 2"
      },
      {
        "addr": "142977245",
        "instruction": "lea rax, [rbp+60h+var_70]"
      },
      {
        "addr": "142977249",
        "instruction": "mov [rbp+60h+var_90], rax"
      },
      {
        "addr": "14297724d",
        "instruction": "lea rax, aPacketTooLarge; \"Packet too large! Sending in {} fragmen\"...",
        "refs": [
          {
            "addr": "0x1508202f6",
            "name": "aPacketTooLarge",
            "string": "Packet too large! Sending in {} fragments"
          }
        ]
      },
      {
        "addr": "142977254",
        "instruction": "mov [rbp+60h+var_60], rax"
      },
      {
        "addr": "142977258",
        "instruction": "mov [rbp+60h+var_58], 29h ; ')'"
      },
      {
        "addr": "142977260",
        "instruction": "mov rax, [rbx]"
      },
      {
        "addr": "142977263",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "142977267",
        "instruction": "mov r8, rbp",
        "label": "loc_142977267"
      },
      {
        "addr": "14297726a",
        "instruction": "lea r9, [rbp+60h+var_98]"
      },
      {
        "addr": "14297726e",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142977271",
        "instruction": "mov edx, 3"
      },
      {
        "addr": "142977276",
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
        "addr": "14297727c",
        "instruction": "nop"
      },
      {
        "addr": "14297727d",
        "instruction": "mov r14b, 1"
      },
      {
        "addr": "142977280",
        "instruction": "cmp r12b, 0FFh"
      },
      {
        "addr": "142977284",
        "instruction": "jz loc_14297732E",
        "refs": [
          {
            "addr": "0x14297732e",
            "name": "loc_14297732E"
          }
        ]
      },
      {
        "addr": "14297728a",
        "instruction": "xor esi, esi"
      },
      {
        "addr": "14297728c",
        "instruction": "nop dword ptr [rax+00h]"
      },
      {
        "addr": "142977290",
        "instruction": "dec r15d",
        "label": "loc_142977290"
      },
      {
        "addr": "142977293",
        "instruction": "cmp rdi, r13"
      },
      {
        "addr": "142977296",
        "instruction": "mov r12, r13"
      },
      {
        "addr": "142977299",
        "instruction": "cmovb r12, rdi"
      },
      {
        "addr": "14297729d",
        "instruction": "mov rax, [rbp+60h+var_78]"
      },
      {
        "addr": "1429772a1",
        "instruction": "lea r8, [rax+rsi]"
      },
      {
        "addr": "1429772a5",
        "instruction": "mov [rsp+0E0h+var_C0], 1"
      },
      {
        "addr": "1429772ad",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1429772b0",
        "instruction": "mov edx, r15d"
      },
      {
        "addr": "1429772b3",
        "instruction": "mov r9, r12"
      },
      {
        "addr": "1429772b6",
        "instruction": "call sub_14298A870",
        "refs": [
          {
            "addr": "0x14298a870",
            "name": "sub_14298A870"
          }
        ]
      },
      {
        "addr": "1429772bb",
        "instruction": "nop"
      },
      {
        "addr": "1429772bc",
        "instruction": "add rsi, r13"
      },
      {
        "addr": "1429772bf",
        "instruction": "sub rdi, r12"
      },
      {
        "addr": "1429772c2",
        "instruction": "test r15d, r15d"
      },
      {
        "addr": "1429772c5",
        "instruction": "jnz short loc_142977290",
        "refs": [
          {
            "addr": "0x142977290",
            "name": "loc_142977290"
          }
        ]
      },
      {
        "addr": "1429772c7",
        "instruction": "jmp short loc_14297732E",
        "refs": [
          {
            "addr": "0x14297732e",
            "name": "loc_14297732E"
          }
        ]
      },
      {
        "addr": "1429772c9",
        "instruction": "mov r14b, 1",
        "label": "loc_1429772C9"
      },
      {
        "addr": "1429772cc",
        "instruction": "mov [rsp+0E0h+var_C0], eax"
      },
      {
        "addr": "1429772d0",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1429772d3",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "1429772d5",
        "instruction": "mov r8, r12"
      },
      {
        "addr": "1429772d8",
        "instruction": "mov r9, rdi"
      },
      {
        "addr": "1429772db",
        "instruction": "call sub_14298A870",
        "refs": [
          {
            "addr": "0x14298a870",
            "name": "sub_14298A870"
          }
        ]
      },
      {
        "addr": "1429772e0",
        "instruction": "nop"
      },
      {
        "addr": "1429772e1",
        "instruction": "jmp short loc_14297732E",
        "refs": [
          {
            "addr": "0x14297732e",
            "name": "loc_14297732E"
          }
        ]
      },
      {
        "addr": "1429772e3",
        "instruction": "mov [rbp+60h+var_98], rdi",
        "label": "loc_1429772E3"
      },
      {
        "addr": "1429772e7",
        "instruction": "mov [rbp+60h+var_88], r13"
      },
      {
        "addr": "1429772eb",
        "instruction": "mov [rbp+60h+var_70], 44h ; 'D'"
      },
      {
        "addr": "1429772f3",
        "instruction": "lea rax, [rbp+60h+var_98]"
      },
      {
        "addr": "1429772f7",
        "instruction": "mov [rbp+60h+var_68], rax"
      },
      {
        "addr": "1429772fb",
        "instruction": "lea rax, aPacketOfSizeEx; \"Packet of size {} exceeds fragment limi\"...",
        "refs": [
          {
            "addr": "0x150baabeb",
            "name": "aPacketOfSizeEx",
            "string": "Packet of size {} exceeds fragment limit ({}) on unreliable channel, dropping!"
          }
        ]
      },
      {
        "addr": "142977302",
        "instruction": "mov [rbp+60h+var_60], rax"
      },
      {
        "addr": "142977306",
        "instruction": "mov [rbp+60h+var_58], 4Eh ; 'N'"
      },
      {
        "addr": "14297730e",
        "instruction": "mov rax, [rbx]"
      },
      {
        "addr": "142977311",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "142977315",
        "instruction": "mov r8, rbp"
      },
      {
        "addr": "142977318",
        "instruction": "lea r9, [rbp+60h+var_70]"
      },
      {
        "addr": "14297731c",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "14297731f",
        "instruction": "mov edx, 2"
      },
      {
        "addr": "142977324",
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
        "addr": "14297732a",
        "instruction": "nop"
      },
      {
        "addr": "14297732b",
        "instruction": "xor r14d, r14d",
        "label": "loc_14297732B"
      },
      {
        "addr": "14297732e",
        "instruction": "mov rcx, [rbp+60h+var_48]; _Mtx_t",
        "label": "loc_14297732E",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977332",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977337",
        "instruction": "mov rcx, [rbp+60h+var_50]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "14297733b",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977340",
        "instruction": "mov eax, r14d"
      },
      {
        "addr": "142977343",
        "instruction": "add rsp, 0A8h"
      },
      {
        "addr": "14297734a",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297734b",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297734c",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297734d",
        "instruction": "pop r12"
      },
      {
        "addr": "14297734f",
        "instruction": "pop r13"
      },
      {
        "addr": "142977351",
        "instruction": "pop r14"
      },
      {
        "addr": "142977353",
        "instruction": "pop r15"
      },
      {
        "addr": "142977355",
        "instruction": "pop rbp"
      },
      {
        "addr": "142977356",
        "instruction": "retn"
      },
      {
        "addr": "142977357",
        "instruction": "mov ecx, 5; int",
        "label": "loc_142977357",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "14297735c",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142977361",
        "instruction": "mov dword ptr [rsi+9Ch], 7FFFFFFEh",
        "label": "loc_142977361"
      },
      {
        "addr": "14297736b",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142977370",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142977375",
        "instruction": "nop"
      },
      {
        "addr": "142977376",
        "instruction": "mov ecx, 5; int",
        "label": "loc_142977376",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "14297737b",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142977380",
        "instruction": "nop"
      },
      {
        "addr": "142977381",
        "instruction": "mov dword ptr [rsi+7Ch], 7FFFFFFEh",
        "label": "loc_142977381"
      },
      {
        "addr": "142977388",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "14297738d",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142977392",
        "instruction": "nop"
      },
      {
        "addr": "142977393",
        "instruction": "int 3; Trap to Debugger",
        "label": "loc_142977393",
        "comments": [
          "Trap to Debugger"
        ]
      },
      {
        "addr": "1429773a0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429773A0"
      },
      {
        "addr": "1429773a5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429773a6",
        "instruction": "push r15"
      },
      {
        "addr": "1429773a8",
        "instruction": "push r14"
      },
      {
        "addr": "1429773aa",
        "instruction": "push r13"
      },
      {
        "addr": "1429773ac",
        "instruction": "push r12"
      },
      {
        "addr": "1429773ae",
        "instruction": "push rsi"
      },
      {
        "addr": "1429773af",
        "instruction": "push rdi"
      },
      {
        "addr": "1429773b0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429773b1",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "1429773b5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429773bc",
        "instruction": "mov rcx, [rbp+60h+var_48]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429773c0",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "1429773c5",
        "instruction": "nop"
      },
      {
        "addr": "1429773c6",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "1429773ca",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429773cb",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429773cc",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429773cd",
        "instruction": "pop r12"
      },
      {
        "addr": "1429773cf",
        "instruction": "pop r13"
      },
      {
        "addr": "1429773d1",
        "instruction": "pop r14"
      },
      {
        "addr": "1429773d3",
        "instruction": "pop r15"
      },
      {
        "addr": "1429773d5",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429773d6",
        "instruction": "retn"
      },
      {
        "addr": "1429773e0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429773E0"
      },
      {
        "addr": "1429773e5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429773e6",
        "instruction": "push r15"
      },
      {
        "addr": "1429773e8",
        "instruction": "push r14"
      },
      {
        "addr": "1429773ea",
        "instruction": "push r13"
      },
      {
        "addr": "1429773ec",
        "instruction": "push r12"
      },
      {
        "addr": "1429773ee",
        "instruction": "push rsi"
      },
      {
        "addr": "1429773ef",
        "instruction": "push rdi"
      },
      {
        "addr": "1429773f0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429773f1",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "1429773f5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429773fc",
        "instruction": "mov rcx, [rbp+60h+var_50]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977400",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977405",
        "instruction": "nop"
      },
      {
        "addr": "142977406",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "14297740a",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297740b",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297740c",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297740d",
        "instruction": "pop r12"
      },
      {
        "addr": "14297740f",
        "instruction": "pop r13"
      },
      {
        "addr": "142977411",
        "instruction": "pop r14"
      },
      {
        "addr": "142977413",
        "instruction": "pop r15"
      },
      {
        "addr": "142977415",
        "instruction": "pop rbp"
      },
      {
        "addr": "142977416",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_C0",
        "offset": "0x20",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x30",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x88",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x90",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_48",
        "offset": "0x98",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_40",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xe0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xe8",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "arg_20",
        "offset": "0x110",
        "size": "0x4",
        "type": "_DWORD"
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
        "type": "__int64 *"
      },
      {
        "name": "arg4",
        "type": "int"
      }
    ]
  },
  "instruction_count": 218,
  "total_instructions": 218,
  "cursor": {
    "done": true
  }
}
```
