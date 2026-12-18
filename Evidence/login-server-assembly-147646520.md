# Complete server Login function assembly

Windows Client 26.70.i64; AMD64; session ab1c78d6. Actual page lengths, cursor advancement and final done checked.

```json
{
  "addr": "0x147646520",
  "pages": [
    {
      "addr": "0x147646520",
      "asm": {
        "name": "sub_147646520",
        "start_ea": "0x147646520",
        "segment": ".text",
        "lines": [
          {
            "addr": "147646520",
            "instruction": "push rbp",
            "label": "sub_147646520"
          },
          {
            "addr": "147646521",
            "instruction": "push r15"
          },
          {
            "addr": "147646523",
            "instruction": "push r14"
          },
          {
            "addr": "147646525",
            "instruction": "push r13"
          },
          {
            "addr": "147646527",
            "instruction": "push r12"
          },
          {
            "addr": "147646529",
            "instruction": "push rsi"
          },
          {
            "addr": "14764652a",
            "instruction": "push rdi"
          },
          {
            "addr": "14764652b",
            "instruction": "push rbx"
          },
          {
            "addr": "14764652c",
            "instruction": "sub rsp, 948h"
          },
          {
            "addr": "147646533",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "14764653b",
            "instruction": "movaps [rbp+900h+var_50], xmm6"
          },
          {
            "addr": "147646542",
            "instruction": "mov [rbp+900h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "14764654d",
            "instruction": "mov rdi, rdx"
          },
          {
            "addr": "147646550",
            "instruction": "mov rbx, rcx"
          },
          {
            "addr": "147646553",
            "instruction": "lea rsi, [rcx-10h]"
          },
          {
            "addr": "147646557",
            "instruction": "mov [rbp+900h+var_60], r8"
          },
          {
            "addr": "14764655e",
            "instruction": "mov r9, [r8]"
          },
          {
            "addr": "147646561",
            "instruction": "mov rax, [rcx-10h]"
          },
          {
            "addr": "147646565",
            "instruction": "mov rax, [rax+18h]"
          },
          {
            "addr": "147646569",
            "instruction": "lea rdx, [rbp+900h+var_948]",
            "label": "loc_147646569"
          },
          {
            "addr": "14764656d",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147646570",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "147646573",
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
            "addr": "147646579",
            "instruction": "nop"
          },
          {
            "addr": "14764657a",
            "instruction": "cmp [rbp+900h+var_7C8], 1"
          },
          {
            "addr": "147646581",
            "instruction": "jnz loc_147646B4C",
            "refs": [
              {
                "addr": "0x147646b4c",
                "name": "loc_147646B4C"
              }
            ]
          },
          {
            "addr": "147646587",
            "instruction": "lea rcx, [rbp+900h+var_7C0]",
            "label": "loc_147646587"
          },
          {
            "addr": "14764658e",
            "instruction": "lea rdx, [rbp+900h+var_948]"
          },
          {
            "addr": "147646592",
            "instruction": "call sub_142B85460",
            "refs": [
              {
                "addr": "0x142b85460",
                "name": "sub_142B85460"
              }
            ]
          },
          {
            "addr": "147646597",
            "instruction": "nop"
          },
          {
            "addr": "147646598",
            "instruction": "mov rax, [rbp+900h+var_60]"
          },
          {
            "addr": "14764659f",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "1476465a2",
            "instruction": "mov r14, [rax+38h]"
          },
          {
            "addr": "1476465a6",
            "instruction": "mov [rbp+900h+var_490], 0"
          },
          {
            "addr": "1476465ad",
            "instruction": "mov rax, [rbx+538h]"
          },
          {
            "addr": "1476465b4",
            "instruction": "mov rcx, [rax]"
          },
          {
            "addr": "1476465b7",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1476465ba",
            "instruction": "mov rax, [rax+40h]"
          },
          {
            "addr": "1476465be",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1476465BE",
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
            "addr": "1476465c4",
            "instruction": "nop"
          },
          {
            "addr": "1476465c5",
            "instruction": "cmp byte ptr [rax], 1"
          },
          {
            "addr": "1476465c8",
            "instruction": "jnz loc_147646ABC",
            "refs": [
              {
                "addr": "0x147646abc",
                "name": "loc_147646ABC"
              }
            ]
          },
          {
            "addr": "1476465ce",
            "instruction": "lea rdx, [rbp+900h+var_110]"
          },
          {
            "addr": "1476465d5",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "1476465d8",
            "instruction": "call sub_140E17D70",
            "refs": [
              {
                "addr": "0x140e17d70",
                "name": "sub_140E17D70"
              }
            ]
          },
          {
            "addr": "1476465dd",
            "instruction": "nop"
          },
          {
            "addr": "1476465de",
            "instruction": "cmp [rbp+900h+var_100], 0"
          },
          {
            "addr": "1476465e6",
            "instruction": "jz loc_1476466C1",
            "refs": [
              {
                "addr": "0x1476466c1",
                "name": "loc_1476466C1"
              }
            ]
          },
          {
            "addr": "1476465ec",
            "instruction": "mov r15b, [rbp+900h+var_648]",
            "label": "loc_1476465EC"
          },
          {
            "addr": "1476465f3",
            "instruction": "lea r13, [rbp+900h+var_600]",
            "label": "loc_1476465F3"
          },
          {
            "addr": "1476465fa",
            "instruction": "lea r8, [rbp+900h+var_110]"
          },
          {
            "addr": "147646601",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147646604",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "147646607",
            "instruction": "call sub_147647C10",
            "refs": [
              {
                "addr": "0x147647c10",
                "name": "sub_147647C10"
              }
            ]
          },
          {
            "addr": "14764660c",
            "instruction": "nop"
          },
          {
            "addr": "14764660d",
            "instruction": "cmp [rbp+900h+var_580], 0"
          },
          {
            "addr": "147646614",
            "instruction": "jz loc_14764675E",
            "refs": [
              {
                "addr": "0x14764675e",
                "name": "loc_14764675E"
              }
            ]
          },
          {
            "addr": "14764661a",
            "instruction": "mov rax, [rbx+520h]"
          },
          {
            "addr": "147646621",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147646624",
            "instruction": "jnz short loc_14764663A",
            "refs": [
              {
                "addr": "0x14764663a",
                "name": "loc_14764663A"
              }
            ]
          },
          {
            "addr": "147646626",
            "instruction": "mov rax, cs:qword_1539C05D0",
            "refs": [
              {
                "addr": "0x1539c05d0",
                "name": "qword_1539C05D0"
              }
            ]
          },
          {
            "addr": "14764662d",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "147646633",
            "instruction": "mov rax, [rbx+520h]"
          },
          {
            "addr": "14764663a",
            "instruction": "cmp byte ptr [rax], 0",
            "label": "loc_14764663A"
          },
          {
            "addr": "14764663d",
            "instruction": "jnz short loc_14764664C",
            "refs": [
              {
                "addr": "0x14764664c",
                "name": "loc_14764664C"
              }
            ]
          },
          {
            "addr": "14764663f",
            "instruction": "mov rax, cs:qword_1539C05D8",
            "refs": [
              {
                "addr": "0x1539c05d8",
                "name": "qword_1539C05D8"
              }
            ]
          },
          {
            "addr": "147646646",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "14764664c",
            "instruction": "mov rcx, [rbx+530h]",
            "label": "loc_14764664C"
          },
          {
            "addr": "147646653",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147646656",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14764665a",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_14764665A",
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
            "addr": "147646660",
            "instruction": "nop"
          },
          {
            "addr": "147646661",
            "instruction": "mov r12, rax"
          },
          {
            "addr": "147646664",
            "instruction": "mov rdx, [rax+18h]"
          },
          {
            "addr": "147646668",
            "instruction": "add rdx, 60h ; '`'"
          },
          {
            "addr": "14764666c",
            "instruction": "lea rcx, [rbp+900h+Src]"
          },
          {
            "addr": "147646673",
            "instruction": "call sub_141D97F30",
            "refs": [
              {
                "addr": "0x141d97f30",
                "name": "sub_141D97F30"
              }
            ]
          },
          {
            "addr": "147646678",
            "instruction": "nop"
          },
          {
            "addr": "147646679",
            "instruction": "lea rcx, [rbp+900h+var_410]"
          },
          {
            "addr": "147646680",
            "instruction": "mov rdx, [r12+18h]"
          },
          {
            "addr": "147646685",
            "instruction": "mov byte ptr [rbp+900h+var_398+8], 0"
          },
          {
            "addr": "14764668c",
            "instruction": "cmp byte ptr [rdx+1C8h], 1"
          },
          {
            "addr": "147646693",
            "instruction": "jnz loc_14764676A",
            "refs": [
              {
                "addr": "0x14764676a",
                "name": "loc_14764676A"
              }
            ]
          },
          {
            "addr": "147646699",
            "instruction": "add rdx, 148h"
          },
          {
            "addr": "1476466a0",
            "instruction": "call sub_140AC0EE0",
            "label": "loc_1476466A0",
            "refs": [
              {
                "addr": "0x140ac0ee0",
                "name": "sub_140AC0EE0"
              }
            ]
          },
          {
            "addr": "1476466a5",
            "instruction": "nop"
          },
          {
            "addr": "1476466a6",
            "instruction": "mov byte ptr [rbp+900h+var_398+8], 1"
          },
          {
            "addr": "1476466ad",
            "instruction": "mov al, 1"
          },
          {
            "addr": "1476466af",
            "instruction": "cmp [rbp+900h+var_438], 0"
          },
          {
            "addr": "1476466b6",
            "instruction": "jz loc_147646775",
            "refs": [
              {
                "addr": "0x147646775",
                "name": "loc_147646775"
              }
            ]
          },
          {
            "addr": "1476466bc",
            "instruction": "jmp loc_147646791",
            "refs": [
              {
                "addr": "0x147646791",
                "name": "loc_147646791"
              }
            ]
          },
          {
            "addr": "1476466c1",
            "instruction": "mov rax, [rbx+520h]",
            "label": "loc_1476466C1"
          },
          {
            "addr": "1476466c8",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1476466cb",
            "instruction": "jnz short loc_1476466E1",
            "refs": [
              {
                "addr": "0x1476466e1",
                "name": "loc_1476466E1"
              }
            ]
          },
          {
            "addr": "1476466cd",
            "instruction": "mov rax, cs:qword_1539C05D0",
            "refs": [
              {
                "addr": "0x1539c05d0",
                "name": "qword_1539C05D0"
              }
            ]
          },
          {
            "addr": "1476466d4",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1476466da",
            "instruction": "mov rax, [rbx+520h]"
          },
          {
            "addr": "1476466e1",
            "instruction": "cmp byte ptr [rax], 0",
            "label": "loc_1476466E1"
          },
          {
            "addr": "1476466e4",
            "instruction": "jnz short loc_1476466F3",
            "refs": [
              {
                "addr": "0x1476466f3",
                "name": "loc_1476466F3"
              }
            ]
          },
          {
            "addr": "1476466e6",
            "instruction": "mov rax, cs:qword_1539C05D8",
            "refs": [
              {
                "addr": "0x1539c05d8",
                "name": "qword_1539C05D8"
              }
            ]
          },
          {
            "addr": "1476466ed",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "1476466f3",
            "instruction": "mov rcx, [rbx+530h]",
            "label": "loc_1476466F3"
          },
          {
            "addr": "1476466fa",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1476466fd",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147646701",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_147646701",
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
            "addr": "147646707",
            "instruction": "nop"
          },
          {
            "addr": "147646708",
            "instruction": "mov r12, [rax+18h]"
          },
          {
            "addr": "14764670c",
            "instruction": "cmp byte ptr [r12+1C8h], 1"
          },
          {
            "addr": "147646715",
            "instruction": "jnz loc_147646A77",
            "refs": [
              {
                "addr": "0x147646a77",
                "name": "loc_147646A77"
              }
            ]
          },
          {
            "addr": "14764671b",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "14764671e",
            "instruction": "xor ecx, ecx; Time",
            "comments": [
              "Time"
            ]
          },
          {
            "addr": "147646720",
            "instruction": "call cs:_time64",
            "refs": [
              {
                "addr": "0x150cce998",
                "name": "_time64"
              }
            ]
          },
          {
            "addr": "147646726",
            "instruction": "mov r15, rax"
          },
          {
            "addr": "147646729",
            "instruction": "add r12, 188h"
          },
          {
            "addr": "147646730",
            "instruction": "lea rdx, [rbp+900h+Src]"
          },
          {
            "addr": "147646737",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "14764673a",
            "instruction": "xor r8d, r8d"
          },
          {
            "addr": "14764673d",
            "instruction": "xor r9d, r9d"
          },
          {
            "addr": "147646740",
            "instruction": "call sub_141037C60",
            "refs": [
              {
                "addr": "0x141037c60",
                "name": "sub_141037C60"
              }
            ]
          },
          {
            "addr": "147646745",
            "instruction": "test al, al"
          },
          {
            "addr": "147646747",
            "instruction": "jz short loc_147646750",
            "refs": [
              {
                "addr": "0x147646750",
                "name": "loc_147646750"
              }
            ]
          },
          {
            "addr": "147646749",
            "instruction": "mov r13, [rbp+900h+Src]"
          },
          {
            "addr": "147646750",
            "instruction": "cmp r13, r15",
            "label": "loc_147646750"
          },
          {
            "addr": "147646753",
            "instruction": "jge loc_1476465EC",
            "refs": [
              {
                "addr": "0x1476465ec",
                "name": "loc_1476465EC"
              }
            ]
          },
          {
            "addr": "147646759",
            "instruction": "jmp loc_147646A77",
            "refs": [
              {
                "addr": "0x147646a77",
                "name": "loc_147646A77"
              }
            ]
          },
          {
            "addr": "14764675e",
            "instruction": "mov [rbp+900h+var_70], 0",
            "label": "loc_14764675E"
          },
          {
            "addr": "147646765",
            "instruction": "jmp loc_147646999",
            "refs": [
              {
                "addr": "0x147646999",
                "name": "loc_147646999"
              }
            ]
          },
          {
            "addr": "14764676a",
            "instruction": "xor eax, eax",
            "label": "loc_14764676A"
          },
          {
            "addr": "14764676c",
            "instruction": "cmp [rbp+900h+var_438], 0"
          },
          {
            "addr": "147646773",
            "instruction": "jnz short loc_147646791",
            "refs": [
              {
                "addr": "0x147646791",
                "name": "loc_147646791"
              }
            ]
          },
          {
            "addr": "147646775",
            "instruction": "xor ecx, ecx; Time",
            "label": "loc_147646775",
            "comments": [
              "Time"
            ]
          },
          {
            "addr": "147646777",
            "instruction": "call cs:_time64",
            "refs": [
              {
                "addr": "0x150cce998",
                "name": "_time64"
              }
            ]
          },
          {
            "addr": "14764677d",
            "instruction": "cmp rax, [rbp+900h+var_440]"
          },
          {
            "addr": "147646784",
            "instruction": "jge loc_14764680C",
            "refs": [
              {
                "addr": "0x14764680c",
                "name": "loc_14764680C"
              }
            ]
          },
          {
            "addr": "14764678a",
            "instruction": "movzx eax, byte ptr [rbp+900h+var_398+8]"
          },
          {
            "addr": "147646791",
            "instruction": "mov [rbp+900h+var_130], 0",
            "label": "loc_147646791"
          },
          {
            "addr": "147646798",
            "instruction": "test al, al"
          },
          {
            "addr": "14764679a",
            "instruction": "jz loc_147646944",
            "refs": [
              {
                "addr": "0x147646944",
                "name": "loc_147646944"
              }
            ]
          },
          {
            "addr": "1476467a0",
            "instruction": "lea rcx, [rbp+900h+var_1B0]",
            "label": "loc_1476467A0"
          },
          {
            "addr": "1476467a7",
            "instruction": "mov [rbp+900h+var_68], rcx"
          },
          {
            "addr": "1476467ae",
            "instruction": "lea rdx, [rbp+900h+var_410]"
          },
          {
            "addr": "1476467b5",
            "instruction": "call sub_140AC0EE0",
            "refs": [
              {
                "addr": "0x140ac0ee0",
                "name": "sub_140AC0EE0"
              }
            ]
          },
          {
            "addr": "1476467ba",
            "instruction": "nop"
          },
          {
            "addr": "1476467bb",
            "instruction": "mov [rbp+900h+var_130], 1"
          },
          {
            "addr": "1476467c2",
            "instruction": "xor r12d, r12d"
          },
          {
            "addr": "1476467c5",
            "instruction": "xor ecx, ecx; Time",
            "comments": [
              "Time"
            ]
          },
          {
            "addr": "1476467c7",
            "instruction": "call cs:_time64",
            "refs": [
              {
                "addr": "0x150cce998",
                "name": "_time64"
              }
            ]
          },
          {
            "addr": "1476467cd",
            "instruction": "mov r13, rax"
          },
          {
            "addr": "1476467d0",
            "instruction": "lea rcx, [rbp+900h+var_170]"
          },
          {
            "addr": "1476467d7",
            "instruction": "lea rdx, [rbp+900h+var_F0]"
          },
          {
            "addr": "1476467de",
            "instruction": "xor r8d, r8d"
          },
          {
            "addr": "1476467e1",
            "instruction": "xor r9d, r9d"
          },
          {
            "addr": "1476467e4",
            "instruction": "call sub_141037C60",
            "refs": [
              {
                "addr": "0x141037c60",
                "name": "sub_141037C60"
              }
            ]
          },
          {
            "addr": "1476467e9",
            "instruction": "test al, al"
          },
          {
            "addr": "1476467eb",
            "instruction": "jz short loc_1476467F4",
            "refs": [
              {
                "addr": "0x1476467f4",
                "name": "loc_1476467F4"
              }
            ]
          },
          {
            "addr": "1476467ed",
            "instruction": "mov r12, qword ptr [rbp+900h+var_F0]"
          },
          {
            "addr": "1476467f4",
            "instruction": "cmp r12, r13",
            "label": "loc_1476467F4"
          },
          {
            "addr": "1476467f7",
            "instruction": "jge short loc_14764681F",
            "refs": [
              {
                "addr": "0x14764681f",
                "name": "loc_14764681F"
              }
            ]
          },
          {
            "addr": "1476467f9",
            "instruction": "mov [rbp+900h+var_70], 0"
          },
          {
            "addr": "147646800",
            "instruction": "lea r13, [rbp+900h+var_600]"
          },
          {
            "addr": "147646807",
            "instruction": "jmp loc_14764694B",
            "refs": [
              {
                "addr": "0x14764694b",
                "name": "loc_14764694B"
              }
            ]
          },
          {
            "addr": "14764680c",
            "instruction": "mov [rbp+900h+var_70], 0",
            "label": "loc_14764680C"
          },
          {
            "addr": "147646813",
            "instruction": "lea r15, [rbp+900h+var_410]"
          },
          {
            "addr": "14764681a",
            "instruction": "jmp loc_147646967",
            "refs": [
              {
                "addr": "0x147646967",
                "name": "loc_147646967"
              }
            ]
          },
          {
            "addr": "14764681f",
            "instruction": "cmp [rbp+900h+var_5C8], 10h",
            "label": "loc_14764681F"
          },
          {
            "addr": "147646827",
            "instruction": "lea r13, [rbp+900h+var_600]"
          },
          {
            "addr": "14764682e",
            "instruction": "jb short loc_147646839",
            "refs": [
              {
                "addr": "0x147646839",
                "name": "loc_147646839"
              }
            ]
          },
          {
            "addr": "147646830",
            "instruction": "mov rdx, [rbp+900h+Buf2]"
          },
          {
            "addr": "147646837",
            "instruction": "jmp short loc_147646840",
            "refs": [
              {
                "addr": "0x147646840",
                "name": "loc_147646840"
              }
            ]
          },
          {
            "addr": "147646839",
            "instruction": "lea rdx, [rbp+900h+Buf2]; Buf2",
            "label": "loc_147646839",
            "comments": [
              "Buf2"
            ]
          },
          {
            "addr": "147646840",
            "instruction": "mov r8, [rbp+900h+Size]; Size",
            "label": "loc_147646840",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "147646847",
            "instruction": "mov rax, [rbp+900h+var_180]"
          },
          {
            "addr": "14764684e",
            "instruction": "cmp [rbp+900h+var_178], 10h"
          },
          {
            "addr": "147646856",
            "instruction": "jb short loc_147646861",
            "refs": [
              {
                "addr": "0x147646861",
                "name": "loc_147646861"
              }
            ]
          },
          {
            "addr": "147646858",
            "instruction": "mov rcx, [rbp+900h+Buf1]"
          },
          {
            "addr": "14764685f",
            "instruction": "jmp short loc_147646868",
            "refs": [
              {
                "addr": "0x147646868",
                "name": "loc_147646868"
              }
            ]
          },
          {
            "addr": "147646861",
            "instruction": "lea rcx, [rbp+900h+Buf1]; Buf1",
            "label": "loc_147646861",
            "comments": [
              "Buf1"
            ]
          },
          {
            "addr": "147646868",
            "instruction": "cmp rax, r8",
            "label": "loc_147646868"
          },
          {
            "addr": "14764686b",
            "instruction": "jnz loc_14764693B",
            "refs": [
              {
                "addr": "0x14764693b",
                "name": "loc_14764693B"
              }
            ]
          },
          {
            "addr": "147646871",
            "instruction": "test r8, r8"
          },
          {
            "addr": "147646874",
            "instruction": "jz loc_147647544",
            "refs": [
              {
                "addr": "0x147647544",
                "name": "loc_147647544"
              }
            ]
          },
          {
            "addr": "14764687a",
            "instruction": "call memcmp",
            "refs": [
              {
                "addr": "0x1500cbf20",
                "name": "memcmp"
              }
            ]
          },
          {
            "addr": "14764687f",
            "instruction": "test eax, eax"
          },
          {
            "addr": "147646881",
            "instruction": "setz al"
          },
          {
            "addr": "147646884",
            "instruction": "cmp al, r15b"
          },
          {
            "addr": "147646887",
            "instruction": "jnz loc_147646944",
            "refs": [
              {
                "addr": "0x147646944",
                "name": "loc_147646944"
              }
            ]
          },
          {
            "addr": "14764688d",
            "instruction": "cmp [rbp+900h+var_5E8], 10h",
            "label": "loc_14764688D"
          },
          {
            "addr": "147646895",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "147646898",
            "instruction": "lea r15, [rbp+900h+var_410]"
          },
          {
            "addr": "14764689f",
            "instruction": "jb short loc_1476468A8",
            "refs": [
              {
                "addr": "0x1476468a8",
                "name": "loc_1476468A8"
              }
            ]
          },
          {
            "addr": "1476468a1",
            "instruction": "mov rdx, [rbp+900h+var_600]; Buf2",
            "comments": [
              "Buf2"
            ]
          },
          {
            "addr": "1476468a8",
            "instruction": "mov r8, [rbp+900h+var_5F0]; Size",
            "label": "loc_1476468A8",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "1476468af",
            "instruction": "mov rax, [rbp+900h+var_1A0]"
          },
          {
            "addr": "1476468b6",
            "instruction": "cmp [rbp+900h+var_198], 10h"
          },
          {
            "addr": "1476468be",
            "instruction": "jb short loc_1476468CE",
            "refs": [
              {
                "addr": "0x1476468ce",
                "name": "loc_1476468CE"
              }
            ]
          },
          {
            "addr": "1476468c0",
            "instruction": "mov rcx, qword ptr [rbp+900h+var_1B0]"
          },
          {
            "addr": "1476468c7",
            "instruction": "mov [rbp+900h+var_68], rcx"
          },
          {
            "addr": "1476468ce",
            "instruction": "cmp rax, r8",
            "label": "loc_1476468CE"
          },
          {
            "addr": "1476468d1",
            "instruction": "jnz short loc_1476468E8",
            "refs": [
              {
                "addr": "0x1476468e8",
                "name": "loc_1476468E8"
              }
            ]
          },
          {
            "addr": "1476468d3",
            "instruction": "test r8, r8"
          },
          {
            "addr": "1476468d6",
            "instruction": "jz short loc_147646905",
            "refs": [
              {
                "addr": "0x147646905",
                "name": "loc_147646905"
              }
            ]
          },
          {
            "addr": "1476468d8",
            "instruction": "mov rcx, [rbp+900h+var_68]; Buf1",
            "comments": [
              "Buf1"
            ]
          },
          {
            "addr": "1476468df",
            "instruction": "call memcmp",
            "refs": [
              {
                "addr": "0x1500cbf20",
                "name": "memcmp"
              }
            ]
          },
          {
            "addr": "1476468e4",
            "instruction": "test eax, eax"
          },
          {
            "addr": "1476468e6",
            "instruction": "jz short loc_147646905",
            "refs": [
              {
                "addr": "0x147646905",
                "name": "loc_147646905"
              }
            ]
          },
          {
            "addr": "1476468e8",
            "instruction": "mov rcx, [rbx+390h]",
            "label": "loc_1476468E8"
          },
          {
            "addr": "1476468ef",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1476468f2",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1476468f6",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_1476468F6",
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
            "addr": "1476468fc",
            "instruction": "nop"
          },
          {
            "addr": "1476468fd",
            "instruction": "test al, al"
          },
          {
            "addr": "1476468ff",
            "instruction": "jz loc_147647552",
            "refs": [
              {
                "addr": "0x147647552",
                "name": "loc_147647552"
              }
            ]
          },
          {
            "addr": "147646905",
            "instruction": "mov [rbp+900h+var_70], 0",
            "label": "loc_147646905"
          },
          {
            "addr": "14764690c",
            "instruction": "cmp [rbp+900h+var_130], 1"
          },
          {
            "addr": "147646913",
            "instruction": "jnz short loc_147646952",
            "refs": [
              {
                "addr": "0x147646952",
                "name": "loc_147646952"
              }
            ]
          },
          {
            "addr": "147646915",
            "instruction": "lea rcx, [rbp+900h+var_F0]",
            "label": "loc_147646915"
          },
          {
            "addr": "14764691c",
            "instruction": "lea rdx, [rbp+900h+var_1B0]"
          },
          {
            "addr": "147646923",
            "instruction": "call sub_140AC0EE0",
            "refs": [
              {
                "addr": "0x140ac0ee0",
                "name": "sub_140AC0EE0"
              }
            ]
          },
          {
            "addr": "147646928",
            "instruction": "nop"
          },
          {
            "addr": "147646929",
            "instruction": "mov [rbp+900h+var_70], 1"
          },
          {
            "addr": "147646930",
            "instruction": "cmp [rbp+900h+var_130], 1"
          },
          {
            "addr": "147646937",
            "instruction": "jz short loc_14764695B",
            "refs": [
              {
                "addr": "0x14764695b",
                "name": "loc_14764695B"
              }
            ]
          },
          {
            "addr": "147646939",
            "instruction": "jmp short loc_147646967",
            "refs": [
              {
                "addr": "0x147646967",
                "name": "loc_147646967"
              }
            ]
          },
          {
            "addr": "14764693b",
            "instruction": "test r15b, r15b",
            "label": "loc_14764693B"
          },
          {
            "addr": "14764693e",
            "instruction": "jz loc_14764688D",
            "refs": [
              {
                "addr": "0x14764688d",
                "name": "loc_14764688D"
              }
            ]
          },
          {
            "addr": "147646944",
            "instruction": "mov [rbp+900h+var_70], 0",
            "label": "loc_147646944"
          },
          {
            "addr": "14764694b",
            "instruction": "lea r15, [rbp+900h+var_410]",
            "label": "loc_14764694B"
          },
          {
            "addr": "147646952",
            "instruction": "cmp [rbp+900h+var_130], 1",
            "label": "loc_147646952"
          },
          {
            "addr": "147646959",
            "instruction": "jnz short loc_147646967",
            "refs": [
              {
                "addr": "0x147646967",
                "name": "loc_147646967"
              }
            ]
          },
          {
            "addr": "14764695b",
            "instruction": "lea rcx, [rbp+900h+var_1B0]",
            "label": "loc_14764695B"
          },
          {
            "addr": "147646962",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147646967",
            "instruction": "cmp byte ptr [rbp+900h+var_398+8], 1",
            "label": "loc_147646967"
          },
          {
            "addr": "14764696e",
            "instruction": "jnz short loc_147646978",
            "refs": [
              {
                "addr": "0x147646978",
                "name": "loc_147646978"
              }
            ]
          },
          {
            "addr": "147646970",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "147646973",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147646978",
            "instruction": "lea rcx, [rbp+900h+Src]",
            "label": "loc_147646978"
          },
          {
            "addr": "14764697f",
            "instruction": "call sub_141877C00",
            "refs": [
              {
                "addr": "0x141877c00",
                "name": "sub_141877C00"
              }
            ]
          },
          {
            "addr": "147646984",
            "instruction": "cmp [rbp+900h+var_580], 1"
          },
          {
            "addr": "14764698b",
            "instruction": "jnz short loc_147646999",
            "refs": [
              {
                "addr": "0x147646999",
                "name": "loc_147646999"
              }
            ]
          },
          {
            "addr": "14764698d",
            "instruction": "lea rcx, [rbp+900h+var_600]"
          },
          {
            "addr": "147646994",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147646999",
            "instruction": "movzx eax, [rbp+900h+var_490]",
            "label": "loc_147646999"
          },
          {
            "addr": "1476469a0",
            "instruction": "cmp [rbp+900h+var_70], 1"
          },
          {
            "addr": "1476469a7",
            "instruction": "jnz short loc_1476469D2",
            "refs": [
              {
                "addr": "0x1476469d2",
                "name": "loc_1476469D2"
              }
            ]
          },
          {
            "addr": "1476469a9",
            "instruction": "test al, al"
          },
          {
            "addr": "1476469ab",
            "instruction": "jz loc_147646BA2",
            "refs": [
              {
                "addr": "0x147646ba2",
                "name": "loc_147646BA2"
              }
            ]
          },
          {
            "addr": "1476469b1",
            "instruction": "lea rcx, [rbp+900h+var_510]"
          },
          {
            "addr": "1476469b8",
            "instruction": "lea rdx, [rbp+900h+var_F0]"
          },
          {
            "addr": "1476469bf",
            "instruction": "call sub_1412418B0",
            "refs": [
              {
                "addr": "0x1412418b0",
                "name": "sub_1412418B0"
              }
            ]
          },
          {
            "addr": "1476469c4",
            "instruction": "cmp [rbp+900h+var_70], 1"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_958",
            "offset": "0x80",
            "size": "0x8",
            "type": "__int64"
          },
          {
            "name": "var_948",
            "offset": "0x90",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C8",
            "offset": "0x210",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C0",
            "offset": "0x218",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_740",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_730",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_728",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_720",
            "offset": "0x2b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_710",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_708",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_648",
            "offset": "0x390",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_600",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_5F0",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5E8",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf2",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Size",
            "offset": "0x408",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5C8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_580",
            "offset": "0x458",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_550",
            "offset": "0x488",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_510",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_500",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C0",
            "offset": "0x518",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x548",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x568",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_468",
            "offset": "0x570",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_458",
            "offset": "0x580",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_450",
            "offset": "0x588",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_448",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x5a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_410",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_400",
            "offset": "0x5d8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x620",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x640",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_388",
            "offset": "0x650",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_378",
            "offset": "0x660",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_358",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_348",
            "offset": "0x690",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_338",
            "offset": "0x6a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_328",
            "offset": "0x6b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_318",
            "offset": "0x6c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_308",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x700",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x720",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_298",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x750",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_278",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x768",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x798",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_238",
            "offset": "0x7a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x7c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_208",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x7e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x7f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x800",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x810",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1B0",
            "offset": "0x828",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x858",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x868",
            "size": "0x40",
            "type": "_BYTE[64]"
          },
          {
            "name": "var_130",
            "offset": "0x8a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0x8b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x8e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x8e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x8f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x908",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x918",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x928",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x938",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x948",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x958",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x968",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x970",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_60",
            "offset": "0x978",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x980",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x9f0",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 250,
      "total_instructions": null,
      "cursor": {
        "next": 250
      }
    },
    {
      "addr": "0x147646520",
      "asm": {
        "name": "sub_147646520",
        "start_ea": "0x147646520",
        "segment": ".text",
        "lines": [
          {
            "addr": "1476469cb",
            "instruction": "jnz short loc_1476469E7",
            "refs": [
              {
                "addr": "0x1476469e7",
                "name": "loc_1476469E7"
              }
            ]
          },
          {
            "addr": "1476469cd",
            "instruction": "jmp loc_147646CBC",
            "refs": [
              {
                "addr": "0x147646cbc",
                "name": "loc_147646CBC"
              }
            ]
          },
          {
            "addr": "1476469d2",
            "instruction": "test al, al",
            "label": "loc_1476469D2"
          },
          {
            "addr": "1476469d4",
            "instruction": "jnz loc_147646C9C",
            "refs": [
              {
                "addr": "0x147646c9c",
                "name": "loc_147646C9C"
              }
            ]
          },
          {
            "addr": "1476469da",
            "instruction": "cmp [rbp+900h+var_70], 1"
          },
          {
            "addr": "1476469e1",
            "instruction": "jz loc_147646CBC",
            "refs": [
              {
                "addr": "0x147646cbc",
                "name": "loc_147646CBC"
              }
            ]
          },
          {
            "addr": "1476469e7",
            "instruction": "test [rbp+900h+var_490], 1",
            "label": "loc_1476469E7"
          },
          {
            "addr": "1476469ee",
            "instruction": "jz loc_147646CD5",
            "refs": [
              {
                "addr": "0x147646cd5",
                "name": "loc_147646CD5"
              }
            ]
          },
          {
            "addr": "1476469f4",
            "instruction": "mov rcx, [rbx+390h]",
            "label": "loc_1476469F4"
          },
          {
            "addr": "1476469fb",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1476469fe",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147646a02",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_147646A02",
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
            "addr": "147646a08",
            "instruction": "nop"
          },
          {
            "addr": "147646a09",
            "instruction": "test al, al"
          },
          {
            "addr": "147646a0b",
            "instruction": "jz short loc_147646A77",
            "refs": [
              {
                "addr": "0x147646a77",
                "name": "loc_147646A77"
              }
            ]
          },
          {
            "addr": "147646a0d",
            "instruction": "lea r15, [rbp+900h+Src]"
          },
          {
            "addr": "147646a14",
            "instruction": "lea r8, [rbp+900h+var_110]"
          },
          {
            "addr": "147646a1b",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147646a1e",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "147646a21",
            "instruction": "call sub_147647C10",
            "refs": [
              {
                "addr": "0x147647c10",
                "name": "sub_147647C10"
              }
            ]
          },
          {
            "addr": "147646a26",
            "instruction": "nop"
          },
          {
            "addr": "147646a27",
            "instruction": "cmp [rbp+900h+var_400], 1"
          },
          {
            "addr": "147646a2e",
            "instruction": "jnz loc_147646E7A",
            "refs": [
              {
                "addr": "0x147646e7a",
                "name": "loc_147646E7A"
              }
            ]
          },
          {
            "addr": "147646a34",
            "instruction": "mov r12, [rbp+900h+var_470]"
          },
          {
            "addr": "147646a3b",
            "instruction": "cmp [rbp+900h+var_468], 10h"
          },
          {
            "addr": "147646a43",
            "instruction": "jb short loc_147646A4C",
            "refs": [
              {
                "addr": "0x147646a4c",
                "name": "loc_147646A4C"
              }
            ]
          },
          {
            "addr": "147646a45",
            "instruction": "mov r15, [rbp+900h+Src]"
          },
          {
            "addr": "147646a4c",
            "instruction": "lea r13, [rbp+900h+var_740]",
            "label": "loc_147646A4C"
          },
          {
            "addr": "147646a53",
            "instruction": "mov rax, [rbp+900h+var_728]"
          },
          {
            "addr": "147646a5a",
            "instruction": "cmp r12, rax"
          },
          {
            "addr": "147646a5d",
            "instruction": "jbe loc_147646DDC",
            "refs": [
              {
                "addr": "0x147646ddc",
                "name": "loc_147646DDC"
              }
            ]
          },
          {
            "addr": "147646a63",
            "instruction": "mov rcx, r13",
            "label": "loc_147646A63"
          },
          {
            "addr": "147646a66",
            "instruction": "mov rdx, r12"
          },
          {
            "addr": "147646a69",
            "instruction": "mov r9, r15"
          },
          {
            "addr": "147646a6c",
            "instruction": "call sub_1408D3000",
            "refs": [
              {
                "addr": "0x1408d3000",
                "name": "sub_1408D3000"
              }
            ]
          },
          {
            "addr": "147646a71",
            "instruction": "nop"
          },
          {
            "addr": "147646a72",
            "instruction": "jmp loc_147646E04",
            "refs": [
              {
                "addr": "0x147646e04",
                "name": "loc_147646E04"
              }
            ]
          },
          {
            "addr": "147646a77",
            "instruction": "mov rax, [rbp+900h+var_F8]",
            "label": "loc_147646A77"
          },
          {
            "addr": "147646a7e",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "147646a82",
            "instruction": "jb short loc_147646ABC",
            "refs": [
              {
                "addr": "0x147646abc",
                "name": "loc_147646ABC"
              }
            ]
          },
          {
            "addr": "147646a84",
            "instruction": "mov rcx, [rbp+900h+var_110]"
          },
          {
            "addr": "147646a8b",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "147646a8f",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "147646a96",
            "instruction": "jb short loc_147646AB7",
            "refs": [
              {
                "addr": "0x147646ab7",
                "name": "loc_147646AB7"
              }
            ]
          },
          {
            "addr": "147646a98",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "147646a9c",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "147646aa0",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "147646aa3",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "147646aa7",
            "instruction": "jnb loc_14764758B",
            "refs": [
              {
                "addr": "0x14764758b",
                "name": "loc_14764758B"
              }
            ]
          },
          {
            "addr": "147646aad",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "147646ab1",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "147646ab4",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "147646ab7",
            "instruction": "call sub_1500BAE10",
            "label": "loc_147646AB7",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147646abc",
            "instruction": "xorps xmm0, xmm0",
            "label": "loc_147646ABC"
          },
          {
            "addr": "147646abf",
            "instruction": "movaps [rbp+900h+var_120], xmm0"
          },
          {
            "addr": "147646ac6",
            "instruction": "mov rcx, [rbp+900h+var_60]"
          },
          {
            "addr": "147646acd",
            "instruction": "mov rax, [rcx+8]"
          },
          {
            "addr": "147646ad1",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147646ad4",
            "instruction": "jz short loc_147646AE0",
            "refs": [
              {
                "addr": "0x147646ae0",
                "name": "loc_147646AE0"
              }
            ]
          },
          {
            "addr": "147646ad6",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "147646ada",
            "instruction": "mov rax, [rcx+8]"
          },
          {
            "addr": "147646ade",
            "instruction": "jmp short loc_147646AE2",
            "refs": [
              {
                "addr": "0x147646ae2",
                "name": "loc_147646AE2"
              }
            ]
          },
          {
            "addr": "147646ae0",
            "instruction": "xor eax, eax",
            "label": "loc_147646AE0"
          },
          {
            "addr": "147646ae2",
            "instruction": "mov rcx, [rcx]",
            "label": "loc_147646AE2"
          },
          {
            "addr": "147646ae5",
            "instruction": "mov qword ptr [rbp+900h+var_120], rcx"
          },
          {
            "addr": "147646aec",
            "instruction": "mov qword ptr [rbp+900h+var_120+8], rax"
          },
          {
            "addr": "147646af3",
            "instruction": "lea rax, [rbp+900h+var_510]",
            "label": "loc_147646AF3"
          },
          {
            "addr": "147646afa",
            "instruction": "mov [rsp+980h+Reserved], rax"
          },
          {
            "addr": "147646aff",
            "instruction": "lea r8, [rbp+900h+var_120]"
          },
          {
            "addr": "147646b06",
            "instruction": "lea r9, [rbp+900h+var_7C0]"
          },
          {
            "addr": "147646b0d",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147646b10",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "147646b13",
            "instruction": "call sub_147647FB0",
            "refs": [
              {
                "addr": "0x147647fb0",
                "name": "sub_147647FB0"
              }
            ]
          },
          {
            "addr": "147646b18",
            "instruction": "nop"
          },
          {
            "addr": "147646b19",
            "instruction": "cmp [rbp+900h+var_490], 1",
            "label": "loc_147646B19"
          },
          {
            "addr": "147646b20",
            "instruction": "jnz short loc_147646B2E",
            "refs": [
              {
                "addr": "0x147646b2e",
                "name": "loc_147646B2E"
              }
            ]
          },
          {
            "addr": "147646b22",
            "instruction": "lea rcx, [rbp+900h+var_510]"
          },
          {
            "addr": "147646b29",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147646b2e",
            "instruction": "lea rcx, [rbp+900h+var_7C0]",
            "label": "loc_147646B2E"
          },
          {
            "addr": "147646b35",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "147646b3a",
            "instruction": "cmp [rbp+900h+var_7C8], 1"
          },
          {
            "addr": "147646b41",
            "instruction": "jnz short loc_147646B4C",
            "refs": [
              {
                "addr": "0x147646b4c",
                "name": "loc_147646B4C"
              }
            ]
          },
          {
            "addr": "147646b43",
            "instruction": "lea rcx, [rbp+900h+var_948]"
          },
          {
            "addr": "147646b47",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "147646b4c",
            "instruction": "mov rax, [rbp+900h+var_60]",
            "label": "loc_147646B4C"
          },
          {
            "addr": "147646b53",
            "instruction": "mov rsi, [rax+8]"
          },
          {
            "addr": "147646b57",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "147646b5a",
            "instruction": "jz short loc_147646B87",
            "refs": [
              {
                "addr": "0x147646b87",
                "name": "loc_147646B87"
              }
            ]
          },
          {
            "addr": "147646b5c",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "147646b60",
            "instruction": "jnz short loc_147646B87",
            "refs": [
              {
                "addr": "0x147646b87",
                "name": "loc_147646B87"
              }
            ]
          },
          {
            "addr": "147646b62",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147646b65",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "147646b68",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147646b6b",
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
            "addr": "147646b71",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "147646b75",
            "instruction": "jnz short loc_147646B87",
            "refs": [
              {
                "addr": "0x147646b87",
                "name": "loc_147646B87"
              }
            ]
          },
          {
            "addr": "147646b77",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147646b7a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147646b7e",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147646b81",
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
            "addr": "147646b87",
            "instruction": "movaps xmm6, [rbp+900h+var_50]",
            "label": "loc_147646B87"
          },
          {
            "addr": "147646b8e",
            "instruction": "add rsp, 948h"
          },
          {
            "addr": "147646b95",
            "instruction": "pop rbx"
          },
          {
            "addr": "147646b96",
            "instruction": "pop rdi"
          },
          {
            "addr": "147646b97",
            "instruction": "pop rsi"
          },
          {
            "addr": "147646b98",
            "instruction": "pop r12"
          },
          {
            "addr": "147646b9a",
            "instruction": "pop r13"
          },
          {
            "addr": "147646b9c",
            "instruction": "pop r14"
          },
          {
            "addr": "147646b9e",
            "instruction": "pop r15"
          },
          {
            "addr": "147646ba0",
            "instruction": "pop rbp"
          },
          {
            "addr": "147646ba1",
            "instruction": "retn"
          },
          {
            "addr": "147646ba2",
            "instruction": "movups xmm0, [rbp+900h+var_F0]",
            "label": "loc_147646BA2"
          },
          {
            "addr": "147646ba9",
            "instruction": "movups xmm1, [rbp+900h+var_E0]"
          },
          {
            "addr": "147646bb0",
            "instruction": "movups xmm2, [rbp+900h+var_D0]"
          },
          {
            "addr": "147646bb7",
            "instruction": "movups xmm3, [rbp+900h+var_C0]"
          },
          {
            "addr": "147646bbe",
            "instruction": "movaps [rbp+900h+var_500], xmm1"
          },
          {
            "addr": "147646bc5",
            "instruction": "movaps [rbp+900h+var_510], xmm0"
          },
          {
            "addr": "147646bcc",
            "instruction": "mov qword ptr [rbp+900h+var_E0], 0"
          },
          {
            "addr": "147646bd7",
            "instruction": "mov qword ptr [rbp+900h+var_E0+8], 0Fh"
          },
          {
            "addr": "147646be2",
            "instruction": "mov byte ptr [rbp+900h+var_F0], 0"
          },
          {
            "addr": "147646be9",
            "instruction": "movaps [rbp+900h+var_4F0], xmm2"
          },
          {
            "addr": "147646bf0",
            "instruction": "movaps [rbp+900h+var_4E0], xmm3"
          },
          {
            "addr": "147646bf7",
            "instruction": "mov qword ptr [rbp+900h+var_C0], 0"
          },
          {
            "addr": "147646c02",
            "instruction": "mov qword ptr [rbp+900h+var_C0+8], 0Fh"
          },
          {
            "addr": "147646c0d",
            "instruction": "mov byte ptr [rbp+900h+var_D0], 0"
          },
          {
            "addr": "147646c14",
            "instruction": "movups xmm0, [rbp+900h+var_B0]"
          },
          {
            "addr": "147646c1b",
            "instruction": "movaps [rbp+900h+var_4D0], xmm0"
          },
          {
            "addr": "147646c22",
            "instruction": "movups xmm0, [rbp+900h+var_A0]"
          },
          {
            "addr": "147646c29",
            "instruction": "movaps [rbp+900h+var_4C0], xmm0"
          },
          {
            "addr": "147646c30",
            "instruction": "mov qword ptr [rbp+900h+var_A0], 0"
          },
          {
            "addr": "147646c3b",
            "instruction": "mov qword ptr [rbp+900h+var_A0+8], 0Fh"
          },
          {
            "addr": "147646c46",
            "instruction": "mov byte ptr [rbp+900h+var_B0], 0"
          },
          {
            "addr": "147646c4d",
            "instruction": "movups xmm0, [rbp+900h+var_90]"
          },
          {
            "addr": "147646c54",
            "instruction": "movups xmm1, [rbp+900h+var_80]"
          },
          {
            "addr": "147646c5b",
            "instruction": "movaps [rbp+900h+var_4A0], xmm1"
          },
          {
            "addr": "147646c62",
            "instruction": "movaps [rbp+900h+var_4B0], xmm0"
          },
          {
            "addr": "147646c69",
            "instruction": "mov qword ptr [rbp+900h+var_80], 0"
          },
          {
            "addr": "147646c74",
            "instruction": "mov qword ptr [rbp+900h+var_80+8], 0Fh"
          },
          {
            "addr": "147646c7f",
            "instruction": "mov byte ptr [rbp+900h+var_90], 0"
          },
          {
            "addr": "147646c86",
            "instruction": "mov [rbp+900h+var_490], 1"
          },
          {
            "addr": "147646c8d",
            "instruction": "cmp [rbp+900h+var_70], 1"
          },
          {
            "addr": "147646c94",
            "instruction": "jnz loc_1476469E7",
            "refs": [
              {
                "addr": "0x1476469e7",
                "name": "loc_1476469E7"
              }
            ]
          },
          {
            "addr": "147646c9a",
            "instruction": "jmp short loc_147646CBC",
            "refs": [
              {
                "addr": "0x147646cbc",
                "name": "loc_147646CBC"
              }
            ]
          },
          {
            "addr": "147646c9c",
            "instruction": "lea rcx, [rbp+900h+var_510]",
            "label": "loc_147646C9C"
          },
          {
            "addr": "147646ca3",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147646ca8",
            "instruction": "mov [rbp+900h+var_490], 0"
          },
          {
            "addr": "147646caf",
            "instruction": "cmp [rbp+900h+var_70], 1"
          },
          {
            "addr": "147646cb6",
            "instruction": "jnz loc_1476469E7",
            "refs": [
              {
                "addr": "0x1476469e7",
                "name": "loc_1476469E7"
              }
            ]
          },
          {
            "addr": "147646cbc",
            "instruction": "lea rcx, [rbp+900h+var_F0]",
            "label": "loc_147646CBC"
          },
          {
            "addr": "147646cc3",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147646cc8",
            "instruction": "test [rbp+900h+var_490], 1"
          },
          {
            "addr": "147646ccf",
            "instruction": "jnz loc_1476469F4",
            "refs": [
              {
                "addr": "0x1476469f4",
                "name": "loc_1476469F4"
              }
            ]
          },
          {
            "addr": "147646cd5",
            "instruction": "mov rax, 100000002h",
            "label": "loc_147646CD5"
          },
          {
            "addr": "147646cdf",
            "instruction": "mov [rbp+900h+var_478], rax"
          },
          {
            "addr": "147646ce6",
            "instruction": "mov word ptr [rbp+900h+var_470], 0"
          },
          {
            "addr": "147646cef",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "147646cf2",
            "instruction": "movups xmmword ptr [rbp+900h+var_468], xmm6"
          },
          {
            "addr": "147646cf9",
            "instruction": "mov [rbp+900h+var_458], 0"
          },
          {
            "addr": "147646d03",
            "instruction": "lea rax, off_150448410",
            "refs": [
              {
                "addr": "0x150448410",
                "name": "off_150448410"
              }
            ]
          },
          {
            "addr": "147646d0a",
            "instruction": "mov [rbp+900h+Src], rax"
          },
          {
            "addr": "147646d11",
            "instruction": "mov rax, 100000004h"
          },
          {
            "addr": "147646d1b",
            "instruction": "mov [rbp+900h+var_450], rax"
          },
          {
            "addr": "147646d22",
            "instruction": "mov rcx, [rbx+0E0h]"
          },
          {
            "addr": "147646d29",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147646d2c",
            "instruction": "mov rax, [rax+28h]"
          },
          {
            "addr": "147646d30",
            "instruction": "lea r8, [rbp+900h+Src]",
            "label": "loc_147646D30"
          },
          {
            "addr": "147646d37",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "147646d3a",
            "instruction": "xor r9d, r9d"
          },
          {
            "addr": "147646d3d",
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
            "addr": "147646d43",
            "instruction": "nop"
          },
          {
            "addr": "147646d44",
            "instruction": "mov byte ptr [rbp+900h+Buf2], 0"
          },
          {
            "addr": "147646d4b",
            "instruction": "movaps [rbp+900h+var_1B0], xmm6"
          },
          {
            "addr": "147646d52",
            "instruction": "mov [rbp+900h+var_1A0], 0"
          },
          {
            "addr": "147646d5d",
            "instruction": "mov [rbp+900h+var_198], 0Fh"
          },
          {
            "addr": "147646d68",
            "instruction": "mov [rsp+980h+var_958], r13; __int64",
            "label": "loc_147646D68",
            "comments": [
              "__int64"
            ]
          },
          {
            "addr": "147646d6d",
            "instruction": "lea rax, [rbp+900h+var_1B0]"
          },
          {
            "addr": "147646d74",
            "instruction": "mov [rsp+980h+Reserved], rax; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "147646d79",
            "instruction": "mov rcx, rsi; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "147646d7c",
            "instruction": "mov rdx, rdi; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "147646d7f",
            "instruction": "xor r8d, r8d; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "147646d82",
            "instruction": "mov r9d, 2Fh ; '/'; int",
            "comments": [
              "int"
            ]
          },
          {
            "addr": "147646d88",
            "instruction": "call sub_1476353E0",
            "refs": [
              {
                "addr": "0x1476353e0",
                "name": "sub_1476353E0"
              }
            ]
          },
          {
            "addr": "147646d8d",
            "instruction": "nop"
          },
          {
            "addr": "147646d8e",
            "instruction": "mov rax, [rbp+900h+var_F8]",
            "label": "loc_147646D8E"
          },
          {
            "addr": "147646d95",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "147646d99",
            "instruction": "jb loc_147646B19",
            "refs": [
              {
                "addr": "0x147646b19",
                "name": "loc_147646B19"
              }
            ]
          },
          {
            "addr": "147646d9f",
            "instruction": "mov rcx, [rbp+900h+var_110]"
          },
          {
            "addr": "147646da6",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "147646daa",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "147646db1",
            "instruction": "jb short loc_147646DD2",
            "refs": [
              {
                "addr": "0x147646dd2",
                "name": "loc_147646DD2"
              }
            ]
          },
          {
            "addr": "147646db3",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "147646db7",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "147646dbb",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "147646dbe",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "147646dc2",
            "instruction": "jnb loc_14764758B",
            "refs": [
              {
                "addr": "0x14764758b",
                "name": "loc_14764758B"
              }
            ]
          },
          {
            "addr": "147646dc8",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "147646dcc",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "147646dcf",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "147646dd2",
            "instruction": "call sub_1500BAE10",
            "label": "loc_147646DD2",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "147646dd7",
            "instruction": "jmp loc_147646B19",
            "refs": [
              {
                "addr": "0x147646b19",
                "name": "loc_147646B19"
              }
            ]
          },
          {
            "addr": "147646ddc",
            "instruction": "cmp rax, 10h",
            "label": "loc_147646DDC"
          },
          {
            "addr": "147646de0",
            "instruction": "jb short loc_147646DE9",
            "refs": [
              {
                "addr": "0x147646de9",
                "name": "loc_147646DE9"
              }
            ]
          },
          {
            "addr": "147646de2",
            "instruction": "mov r13, [rbp+900h+var_740]"
          },
          {
            "addr": "147646de9",
            "instruction": "mov [rbp+900h+var_730], r12",
            "label": "loc_147646DE9"
          },
          {
            "addr": "147646df0",
            "instruction": "mov rcx, r13; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "147646df3",
            "instruction": "mov rdx, r15; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "147646df6",
            "instruction": "mov r8, r12; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "147646df9",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "147646dfe",
            "instruction": "mov byte ptr [r13+r12+0], 0"
          },
          {
            "addr": "147646e04",
            "instruction": "cmp [rbp+900h+var_400], 0",
            "label": "loc_147646E04"
          },
          {
            "addr": "147646e0b",
            "instruction": "jz loc_1476475A5",
            "refs": [
              {
                "addr": "0x1476475a5",
                "name": "loc_1476475A5"
              }
            ]
          },
          {
            "addr": "147646e11",
            "instruction": "mov r15, [rbp+900h+var_450]"
          },
          {
            "addr": "147646e18",
            "instruction": "cmp [rbp+900h+var_448], 10h"
          },
          {
            "addr": "147646e20",
            "instruction": "jb short loc_147646E2B",
            "refs": [
              {
                "addr": "0x147646e2b",
                "name": "loc_147646E2B"
              }
            ]
          },
          {
            "addr": "147646e22",
            "instruction": "mov r9, [rbp+900h+var_468+8]"
          },
          {
            "addr": "147646e29",
            "instruction": "jmp short loc_147646E32",
            "refs": [
              {
                "addr": "0x147646e32",
                "name": "loc_147646E32"
              }
            ]
          },
          {
            "addr": "147646e2b",
            "instruction": "lea r9, [rbp+900h+var_468+8]",
            "label": "loc_147646E2B"
          },
          {
            "addr": "147646e32",
            "instruction": "lea r12, [rbp+900h+var_720]",
            "label": "loc_147646E32"
          },
          {
            "addr": "147646e39",
            "instruction": "mov rax, [rbp+900h+var_708]"
          },
          {
            "addr": "147646e40",
            "instruction": "cmp r15, rax"
          },
          {
            "addr": "147646e43",
            "instruction": "jbe short loc_147646E53",
            "refs": [
              {
                "addr": "0x147646e53",
                "name": "loc_147646E53"
              }
            ]
          },
          {
            "addr": "147646e45",
            "instruction": "mov rcx, r12",
            "label": "loc_147646E45"
          },
          {
            "addr": "147646e48",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "147646e4b",
            "instruction": "call sub_1408D3000",
            "refs": [
              {
                "addr": "0x1408d3000",
                "name": "sub_1408D3000"
              }
            ]
          },
          {
            "addr": "147646e50",
            "instruction": "nop"
          },
          {
            "addr": "147646e51",
            "instruction": "jmp short loc_147646E7A",
            "label": "loc_147646E51",
            "refs": [
              {
                "addr": "0x147646e7a",
                "name": "loc_147646E7A"
              }
            ]
          },
          {
            "addr": "147646e53",
            "instruction": "cmp rax, 10h",
            "label": "loc_147646E53"
          },
          {
            "addr": "147646e57",
            "instruction": "jb short loc_147646E60",
            "refs": [
              {
                "addr": "0x147646e60",
                "name": "loc_147646E60"
              }
            ]
          },
          {
            "addr": "147646e59",
            "instruction": "mov r12, [rbp+900h+var_720]"
          },
          {
            "addr": "147646e60",
            "instruction": "mov [rbp+900h+var_710], r15",
            "label": "loc_147646E60"
          },
          {
            "addr": "147646e67",
            "instruction": "mov rcx, r12; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "147646e6a",
            "instruction": "mov rdx, r9; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "147646e6d",
            "instruction": "mov r8, r15; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "147646e70",
            "instruction": "call memmove",
            "refs": [
              {
                "addr": "0x1500cbe70",
                "name": "memmove"
              }
            ]
          },
          {
            "addr": "147646e75",
            "instruction": "mov byte ptr [r12+r15], 0"
          },
          {
            "addr": "147646e7a",
            "instruction": "cmp [rbp+900h+var_400], 1",
            "label": "loc_147646E7A"
          },
          {
            "addr": "147646e81",
            "instruction": "jnz short loc_147646E8F",
            "refs": [
              {
                "addr": "0x147646e8f",
                "name": "loc_147646E8F"
              }
            ]
          },
          {
            "addr": "147646e83",
            "instruction": "lea rcx, [rbp+900h+Src]"
          },
          {
            "addr": "147646e8a",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147646e8f",
            "instruction": "lea rcx, [rbp+900h+var_600]; void *",
            "label": "loc_147646E8F",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "147646e96",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "147646e9c",
            "instruction": "mov rdx, rdi; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "147646e9f",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "147646ea4",
            "instruction": "mov [rbp+900h+Src], rsi"
          },
          {
            "addr": "147646eab",
            "instruction": "lea rcx, [rbp+900h+var_478]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "147646eb2",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "147646eb8",
            "instruction": "mov rdx, rdi; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "147646ebb",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "147646ec0",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147646ec3",
            "instruction": "movups [rbp+900h+var_3C8], xmm0"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_958",
            "offset": "0x80",
            "size": "0x8",
            "type": "__int64"
          },
          {
            "name": "var_948",
            "offset": "0x90",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C8",
            "offset": "0x210",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C0",
            "offset": "0x218",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_740",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_730",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_728",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_720",
            "offset": "0x2b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_710",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_708",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_648",
            "offset": "0x390",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_600",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_5F0",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5E8",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf2",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Size",
            "offset": "0x408",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5C8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_580",
            "offset": "0x458",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_550",
            "offset": "0x488",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_510",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_500",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C0",
            "offset": "0x518",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x548",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x568",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_468",
            "offset": "0x570",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_458",
            "offset": "0x580",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_450",
            "offset": "0x588",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_448",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x5a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_410",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_400",
            "offset": "0x5d8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x620",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x640",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_388",
            "offset": "0x650",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_378",
            "offset": "0x660",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_358",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_348",
            "offset": "0x690",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_338",
            "offset": "0x6a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_328",
            "offset": "0x6b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_318",
            "offset": "0x6c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_308",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x700",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x720",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_298",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x750",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_278",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x768",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x798",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_238",
            "offset": "0x7a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x7c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_208",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x7e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x7f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x800",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x810",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1B0",
            "offset": "0x828",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x858",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x868",
            "size": "0x40",
            "type": "_BYTE[64]"
          },
          {
            "name": "var_130",
            "offset": "0x8a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0x8b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x8e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x8e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x8f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x908",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x918",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x928",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x938",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x948",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x958",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x968",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x970",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_60",
            "offset": "0x978",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x980",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x9f0",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 250,
      "total_instructions": null,
      "cursor": {
        "next": 500
      }
    },
    {
      "addr": "0x147646520",
      "asm": {
        "name": "sub_147646520",
        "start_ea": "0x147646520",
        "segment": ".text",
        "lines": [
          {
            "addr": "147646eca",
            "instruction": "mov rcx, [rbp+900h+var_60]"
          },
          {
            "addr": "147646ed1",
            "instruction": "mov rax, [rcx+8]"
          },
          {
            "addr": "147646ed5",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147646ed8",
            "instruction": "jz short loc_147646EE4",
            "refs": [
              {
                "addr": "0x147646ee4",
                "name": "loc_147646EE4"
              }
            ]
          },
          {
            "addr": "147646eda",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "147646ede",
            "instruction": "mov rax, [rcx+8]"
          },
          {
            "addr": "147646ee2",
            "instruction": "jmp short loc_147646EE6",
            "refs": [
              {
                "addr": "0x147646ee6",
                "name": "loc_147646EE6"
              }
            ]
          },
          {
            "addr": "147646ee4",
            "instruction": "xor eax, eax",
            "label": "loc_147646EE4"
          },
          {
            "addr": "147646ee6",
            "instruction": "mov rcx, [rcx]",
            "label": "loc_147646EE6"
          },
          {
            "addr": "147646ee9",
            "instruction": "mov qword ptr [rbp+900h+var_3C8], rcx"
          },
          {
            "addr": "147646ef0",
            "instruction": "mov qword ptr [rbp+900h+var_3C8+8], rax"
          },
          {
            "addr": "147646ef7",
            "instruction": "lea r15, [rbp+900h+var_3B8]"
          },
          {
            "addr": "147646efe",
            "instruction": "lea rdx, [rbp+900h+var_7C0]",
            "label": "loc_147646EFE"
          },
          {
            "addr": "147646f05",
            "instruction": "mov rcx, r15"
          },
          {
            "addr": "147646f08",
            "instruction": "call sub_142B85460",
            "refs": [
              {
                "addr": "0x142b85460",
                "name": "sub_142B85460"
              }
            ]
          },
          {
            "addr": "147646f0d",
            "instruction": "nop"
          },
          {
            "addr": "147646f0e",
            "instruction": "lea r12, [rbp+900h+var_238]"
          },
          {
            "addr": "147646f15",
            "instruction": "mov [rbp+900h+var_1B8], 0"
          },
          {
            "addr": "147646f1c",
            "instruction": "cmp [rbp+900h+var_490], 1"
          },
          {
            "addr": "147646f23",
            "instruction": "jnz short loc_147646F3C",
            "refs": [
              {
                "addr": "0x147646f3c",
                "name": "loc_147646F3C"
              }
            ]
          },
          {
            "addr": "147646f25",
            "instruction": "lea rdx, [rbp+900h+var_510]",
            "label": "loc_147646F25"
          },
          {
            "addr": "147646f2c",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "147646f2f",
            "instruction": "call sub_140AC0EE0",
            "refs": [
              {
                "addr": "0x140ac0ee0",
                "name": "sub_140AC0EE0"
              }
            ]
          },
          {
            "addr": "147646f34",
            "instruction": "nop"
          },
          {
            "addr": "147646f35",
            "instruction": "mov [rbp+900h+var_1B8], 1"
          },
          {
            "addr": "147646f3c",
            "instruction": "lea rdx, [rbp+900h+var_1B0]",
            "label": "loc_147646F3C"
          },
          {
            "addr": "147646f43",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "147646f46",
            "instruction": "call sub_140E17F10",
            "refs": [
              {
                "addr": "0x140e17f10",
                "name": "sub_140E17F10"
              }
            ]
          },
          {
            "addr": "147646f4b",
            "instruction": "nop"
          },
          {
            "addr": "147646f4c",
            "instruction": "lea rdx, [rbp+900h+var_F0]",
            "label": "loc_147646F4C"
          },
          {
            "addr": "147646f53",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "147646f56",
            "instruction": "call sub_140E180B0",
            "refs": [
              {
                "addr": "0x140e180b0",
                "name": "sub_140E180B0"
              }
            ]
          },
          {
            "addr": "147646f5b",
            "instruction": "nop"
          },
          {
            "addr": "147646f5c",
            "instruction": "mov rax, [rbx+520h]"
          },
          {
            "addr": "147646f63",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147646f66",
            "instruction": "jnz short loc_147646F7C",
            "refs": [
              {
                "addr": "0x147646f7c",
                "name": "loc_147646F7C"
              }
            ]
          },
          {
            "addr": "147646f68",
            "instruction": "mov rax, cs:qword_1539C05D0",
            "refs": [
              {
                "addr": "0x1539c05d0",
                "name": "qword_1539C05D0"
              }
            ]
          },
          {
            "addr": "147646f6f",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "147646f75",
            "instruction": "mov rax, [rbx+520h]"
          },
          {
            "addr": "147646f7c",
            "instruction": "cmp byte ptr [rax], 0",
            "label": "loc_147646F7C"
          },
          {
            "addr": "147646f7f",
            "instruction": "jnz short loc_147646F8E",
            "refs": [
              {
                "addr": "0x147646f8e",
                "name": "loc_147646F8E"
              }
            ]
          },
          {
            "addr": "147646f81",
            "instruction": "mov rax, cs:qword_1539C05D8",
            "refs": [
              {
                "addr": "0x1539c05d8",
                "name": "qword_1539C05D8"
              }
            ]
          },
          {
            "addr": "147646f88",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "147646f8e",
            "instruction": "mov rcx, [rbx+530h]",
            "label": "loc_147646F8E"
          },
          {
            "addr": "147646f95",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147646f98",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "147646f9c",
            "instruction": "call cs:__guard_dispatch_icall_fptr",
            "label": "loc_147646F9C",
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
            "addr": "147646fa2",
            "instruction": "nop"
          },
          {
            "addr": "147646fa3",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "147646fa6",
            "instruction": "mov [rbp+900h+var_548], 0"
          },
          {
            "addr": "147646fb1",
            "instruction": "lea rax, off_1505A66B8",
            "refs": [
              {
                "addr": "0x1505a66b8",
                "name": "off_1505A66B8"
              }
            ]
          },
          {
            "addr": "147646fb8",
            "instruction": "mov [rbp+900h+var_550], rax"
          },
          {
            "addr": "147646fbf",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "147646fc6",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "147646fc9",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147646fcd",
            "instruction": "mov edx, 2D0h",
            "label": "loc_147646FCD"
          },
          {
            "addr": "147646fd2",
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
            "addr": "147646fd8",
            "instruction": "nop"
          },
          {
            "addr": "147646fd9",
            "instruction": "mov rbx, rax",
            "label": "loc_147646FD9"
          },
          {
            "addr": "147646fdc",
            "instruction": "test rax, rax"
          },
          {
            "addr": "147646fdf",
            "instruction": "jz loc_14764756B",
            "refs": [
              {
                "addr": "0x14764756b",
                "name": "loc_14764756B"
              }
            ]
          },
          {
            "addr": "147646fe5",
            "instruction": "lea rdx, [rbp+900h+Src]; Src",
            "label": "loc_147646FE5",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "147646fec",
            "instruction": "mov r8d, 0B8h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "147646ff2",
            "instruction": "mov rcx, rbx; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "147646ff5",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "147646ffa",
            "instruction": "mov rax, qword ptr [rbp+900h+var_3C8]"
          },
          {
            "addr": "147647001",
            "instruction": "mov [rbx+0B8h], rax"
          },
          {
            "addr": "147647008",
            "instruction": "mov rax, qword ptr [rbp+900h+var_3C8+8]"
          },
          {
            "addr": "14764700f",
            "instruction": "mov [rbx+0C0h], rax"
          },
          {
            "addr": "147647016",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "147647019",
            "instruction": "lea rax, [rbp+900h+var_3C8]"
          },
          {
            "addr": "147647020",
            "instruction": "movups xmmword ptr [rax], xmm0"
          },
          {
            "addr": "147647023",
            "instruction": "movups xmm0, xmmword ptr [r15]"
          },
          {
            "addr": "147647027",
            "instruction": "movups xmm1, xmmword ptr [r15+10h]"
          },
          {
            "addr": "14764702c",
            "instruction": "movups xmmword ptr [rbx+0D8h], xmm1"
          },
          {
            "addr": "147647033",
            "instruction": "movups xmmword ptr [rbx+0C8h], xmm0"
          },
          {
            "addr": "14764703a",
            "instruction": "mov [rbp+900h+var_3A8], 0"
          },
          {
            "addr": "147647045",
            "instruction": "mov [rbp+900h+var_3A0], 0Fh"
          },
          {
            "addr": "147647050",
            "instruction": "mov byte ptr [rbp+900h+var_3B8], 0"
          },
          {
            "addr": "147647057",
            "instruction": "movups xmm0, [rbp+900h+var_398]"
          },
          {
            "addr": "14764705e",
            "instruction": "movups xmm1, [rbp+900h+var_388]"
          },
          {
            "addr": "147647065",
            "instruction": "movups xmmword ptr [rbx+0F8h], xmm1"
          },
          {
            "addr": "14764706c",
            "instruction": "movups xmmword ptr [rbx+0E8h], xmm0"
          },
          {
            "addr": "147647073",
            "instruction": "mov qword ptr [rbp+900h+var_388], 0"
          },
          {
            "addr": "14764707e",
            "instruction": "mov qword ptr [rbp+900h+var_388+8], 0Fh"
          },
          {
            "addr": "147647089",
            "instruction": "mov byte ptr [rbp+900h+var_398], 0"
          },
          {
            "addr": "147647090",
            "instruction": "movups xmm0, [rbp+900h+var_378]"
          },
          {
            "addr": "147647097",
            "instruction": "movups xmm1, [rbp+900h+var_368]"
          },
          {
            "addr": "14764709e",
            "instruction": "movups xmmword ptr [rbx+118h], xmm1"
          },
          {
            "addr": "1476470a5",
            "instruction": "movups xmmword ptr [rbx+108h], xmm0"
          },
          {
            "addr": "1476470ac",
            "instruction": "mov qword ptr [rbp+900h+var_368], 0"
          },
          {
            "addr": "1476470b7",
            "instruction": "mov qword ptr [rbp+900h+var_368+8], 0Fh"
          },
          {
            "addr": "1476470c2",
            "instruction": "mov byte ptr [rbp+900h+var_378], 0"
          },
          {
            "addr": "1476470c9",
            "instruction": "movups xmm0, [rbp+900h+var_358]"
          },
          {
            "addr": "1476470d0",
            "instruction": "movups xmm1, [rbp+900h+var_348]"
          },
          {
            "addr": "1476470d7",
            "instruction": "movups xmmword ptr [rbx+138h], xmm1"
          },
          {
            "addr": "1476470de",
            "instruction": "movups xmmword ptr [rbx+128h], xmm0"
          },
          {
            "addr": "1476470e5",
            "instruction": "mov qword ptr [rbp+900h+var_348], 0"
          },
          {
            "addr": "1476470f0",
            "instruction": "mov qword ptr [rbp+900h+var_348+8], 0Fh"
          },
          {
            "addr": "1476470fb",
            "instruction": "mov byte ptr [rbp+900h+var_358], 0"
          },
          {
            "addr": "147647102",
            "instruction": "movups xmm0, [rbp+900h+var_338]"
          },
          {
            "addr": "147647109",
            "instruction": "movups xmm1, [rbp+900h+var_328]"
          },
          {
            "addr": "147647110",
            "instruction": "movups xmmword ptr [rbx+158h], xmm1"
          },
          {
            "addr": "147647117",
            "instruction": "movups xmmword ptr [rbx+148h], xmm0"
          },
          {
            "addr": "14764711e",
            "instruction": "mov qword ptr [rbp+900h+var_328], 0"
          },
          {
            "addr": "147647129",
            "instruction": "mov qword ptr [rbp+900h+var_328+8], 0Fh"
          },
          {
            "addr": "147647134",
            "instruction": "mov byte ptr [rbp+900h+var_338], 0"
          },
          {
            "addr": "14764713b",
            "instruction": "movups xmm0, [rbp+900h+var_318]"
          },
          {
            "addr": "147647142",
            "instruction": "movups xmm1, [rbp+900h+var_308]"
          },
          {
            "addr": "147647149",
            "instruction": "movups xmmword ptr [rbx+178h], xmm1"
          },
          {
            "addr": "147647150",
            "instruction": "movups xmmword ptr [rbx+168h], xmm0"
          },
          {
            "addr": "147647157",
            "instruction": "mov qword ptr [rbp+900h+var_308], 0"
          },
          {
            "addr": "147647162",
            "instruction": "mov qword ptr [rbp+900h+var_308+8], 0Fh"
          },
          {
            "addr": "14764716d",
            "instruction": "mov byte ptr [rbp+900h+var_318], 0"
          },
          {
            "addr": "147647174",
            "instruction": "movups xmm0, [rbp+900h+var_2F8]"
          },
          {
            "addr": "14764717b",
            "instruction": "movups xmm1, [rbp+900h+var_2E8]"
          },
          {
            "addr": "147647182",
            "instruction": "movups xmmword ptr [rbx+198h], xmm1"
          },
          {
            "addr": "147647189",
            "instruction": "movups xmmword ptr [rbx+188h], xmm0"
          },
          {
            "addr": "147647190",
            "instruction": "mov qword ptr [rbp+900h+var_2E8], 0"
          },
          {
            "addr": "14764719b",
            "instruction": "mov qword ptr [rbp+900h+var_2E8+8], 0Fh"
          },
          {
            "addr": "1476471a6",
            "instruction": "mov byte ptr [rbp+900h+var_2F8], 0"
          },
          {
            "addr": "1476471ad",
            "instruction": "movups xmm0, [rbp+900h+var_2D8]"
          },
          {
            "addr": "1476471b4",
            "instruction": "movups xmm1, [rbp+900h+var_2C8]"
          },
          {
            "addr": "1476471bb",
            "instruction": "movups xmmword ptr [rbx+1B8h], xmm1"
          },
          {
            "addr": "1476471c2",
            "instruction": "movups xmmword ptr [rbx+1A8h], xmm0"
          },
          {
            "addr": "1476471c9",
            "instruction": "mov qword ptr [rbp+900h+var_2C8], 0"
          },
          {
            "addr": "1476471d4",
            "instruction": "mov qword ptr [rbp+900h+var_2C8+8], 0Fh"
          },
          {
            "addr": "1476471df",
            "instruction": "mov byte ptr [rbp+900h+var_2D8], 0"
          },
          {
            "addr": "1476471e6",
            "instruction": "movups xmm0, [rbp+900h+var_2B8]"
          },
          {
            "addr": "1476471ed",
            "instruction": "movups xmm1, [rbp+900h+var_2A8]"
          },
          {
            "addr": "1476471f4",
            "instruction": "movups xmmword ptr [rbx+1D8h], xmm1"
          },
          {
            "addr": "1476471fb",
            "instruction": "movups xmmword ptr [rbx+1C8h], xmm0"
          },
          {
            "addr": "147647202",
            "instruction": "mov qword ptr [rbp+900h+var_2A8], 0"
          },
          {
            "addr": "14764720d",
            "instruction": "mov qword ptr [rbp+900h+var_2A8+8], 0Fh"
          },
          {
            "addr": "147647218",
            "instruction": "mov byte ptr [rbp+900h+var_2B8], 0"
          },
          {
            "addr": "14764721f",
            "instruction": "movups xmm0, [rbp+900h+var_298]"
          },
          {
            "addr": "147647226",
            "instruction": "movups xmm1, [rbp+900h+var_288]"
          },
          {
            "addr": "14764722d",
            "instruction": "movups xmmword ptr [rbx+1F8h], xmm1"
          },
          {
            "addr": "147647234",
            "instruction": "movups xmmword ptr [rbx+1E8h], xmm0"
          },
          {
            "addr": "14764723b",
            "instruction": "mov qword ptr [rbp+900h+var_288], 0"
          },
          {
            "addr": "147647246",
            "instruction": "mov qword ptr [rbp+900h+var_288+8], 0Fh"
          },
          {
            "addr": "147647251",
            "instruction": "mov byte ptr [rbp+900h+var_298], 0"
          },
          {
            "addr": "147647258",
            "instruction": "mov rax, [rbp+900h+var_278]"
          },
          {
            "addr": "14764725f",
            "instruction": "mov [rbx+208h], rax"
          },
          {
            "addr": "147647266",
            "instruction": "movups xmm0, [rbp+900h+var_270]"
          },
          {
            "addr": "14764726d",
            "instruction": "movups xmm1, [rbp+900h+var_260]"
          },
          {
            "addr": "147647274",
            "instruction": "movups xmmword ptr [rbx+220h], xmm1"
          },
          {
            "addr": "14764727b",
            "instruction": "movups xmmword ptr [rbx+210h], xmm0"
          },
          {
            "addr": "147647282",
            "instruction": "mov qword ptr [rbp+900h+var_260], 0"
          },
          {
            "addr": "14764728d",
            "instruction": "mov qword ptr [rbp+900h+var_260+8], 0Fh"
          },
          {
            "addr": "147647298",
            "instruction": "mov byte ptr [rbp+900h+var_270], 0"
          },
          {
            "addr": "14764729f",
            "instruction": "movzx eax, [rbp+900h+var_240]"
          },
          {
            "addr": "1476472a6",
            "instruction": "mov [rbx+240h], ax"
          },
          {
            "addr": "1476472ad",
            "instruction": "movups xmm0, [rbp+900h+var_250]"
          },
          {
            "addr": "1476472b4",
            "instruction": "movups xmmword ptr [rbx+230h], xmm0"
          },
          {
            "addr": "1476472bb",
            "instruction": "mov byte ptr [rbx+2C8h], 0"
          },
          {
            "addr": "1476472c2",
            "instruction": "cmp [rbp+900h+var_1B8], 1"
          },
          {
            "addr": "1476472c9",
            "instruction": "jnz loc_1476473B7",
            "refs": [
              {
                "addr": "0x1476473b7",
                "name": "loc_1476473B7"
              }
            ]
          },
          {
            "addr": "1476472cf",
            "instruction": "movups xmm0, xmmword ptr [r12]"
          },
          {
            "addr": "1476472d4",
            "instruction": "movups xmm1, xmmword ptr [r12+10h]"
          },
          {
            "addr": "1476472da",
            "instruction": "movups xmmword ptr [rbx+258h], xmm1"
          },
          {
            "addr": "1476472e1",
            "instruction": "movups xmmword ptr [rbx+248h], xmm0"
          },
          {
            "addr": "1476472e8",
            "instruction": "mov [rbp+900h+var_228], 0"
          },
          {
            "addr": "1476472f3",
            "instruction": "mov [rbp+900h+var_220], 0Fh"
          },
          {
            "addr": "1476472fe",
            "instruction": "mov byte ptr [rbp+900h+var_238], 0"
          },
          {
            "addr": "147647305",
            "instruction": "movups xmm0, [rbp+900h+var_218]"
          },
          {
            "addr": "14764730c",
            "instruction": "movups xmm1, [rbp+900h+var_208]"
          },
          {
            "addr": "147647313",
            "instruction": "movups xmmword ptr [rbx+278h], xmm1"
          },
          {
            "addr": "14764731a",
            "instruction": "movups xmmword ptr [rbx+268h], xmm0"
          },
          {
            "addr": "147647321",
            "instruction": "mov qword ptr [rbp+900h+var_208], 0"
          },
          {
            "addr": "14764732c",
            "instruction": "mov qword ptr [rbp+900h+var_208+8], 0Fh"
          },
          {
            "addr": "147647337",
            "instruction": "mov byte ptr [rbp+900h+var_218], 0"
          },
          {
            "addr": "14764733e",
            "instruction": "movups xmm0, [rbp+900h+var_1F8]"
          },
          {
            "addr": "147647345",
            "instruction": "movups xmm1, [rbp+900h+var_1E8]"
          },
          {
            "addr": "14764734c",
            "instruction": "movups xmmword ptr [rbx+298h], xmm1"
          },
          {
            "addr": "147647353",
            "instruction": "movups xmmword ptr [rbx+288h], xmm0"
          },
          {
            "addr": "14764735a",
            "instruction": "mov qword ptr [rbp+900h+var_1E8], 0"
          },
          {
            "addr": "147647365",
            "instruction": "mov qword ptr [rbp+900h+var_1E8+8], 0Fh"
          },
          {
            "addr": "147647370",
            "instruction": "mov byte ptr [rbp+900h+var_1F8], 0"
          },
          {
            "addr": "147647377",
            "instruction": "movups xmm0, [rbp+900h+var_1D8]"
          },
          {
            "addr": "14764737e",
            "instruction": "movups xmm1, [rbp+900h+var_1C8]"
          },
          {
            "addr": "147647385",
            "instruction": "movups xmmword ptr [rbx+2B8h], xmm1"
          },
          {
            "addr": "14764738c",
            "instruction": "movups xmmword ptr [rbx+2A8h], xmm0"
          },
          {
            "addr": "147647393",
            "instruction": "mov qword ptr [rbp+900h+var_1C8], 0"
          },
          {
            "addr": "14764739e",
            "instruction": "mov qword ptr [rbp+900h+var_1C8+8], 0Fh"
          },
          {
            "addr": "1476473a9",
            "instruction": "mov byte ptr [rbp+900h+var_1D8], 0"
          },
          {
            "addr": "1476473b0",
            "instruction": "mov byte ptr [rbx+2C8h], 1"
          },
          {
            "addr": "1476473b7",
            "instruction": "mov [rbp+900h+var_548], rbx",
            "label": "loc_1476473B7"
          },
          {
            "addr": "1476473be",
            "instruction": "mov [rbp+900h+var_638], 0"
          },
          {
            "addr": "1476473c9",
            "instruction": "lea rax, off_1505A66A0",
            "refs": [
              {
                "addr": "0x1505a66a0",
                "name": "off_1505A66A0"
              }
            ]
          },
          {
            "addr": "1476473d0",
            "instruction": "mov [rbp+900h+var_640], rax"
          },
          {
            "addr": "1476473d7",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "1476473de",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "1476473e1",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1476473e5",
            "instruction": "mov edx, 0B8h",
            "label": "loc_1476473E5"
          },
          {
            "addr": "1476473ea",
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
            "addr": "1476473f0",
            "instruction": "nop"
          },
          {
            "addr": "1476473f1",
            "instruction": "mov rbx, rax",
            "label": "loc_1476473F1"
          },
          {
            "addr": "1476473f4",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1476473f7",
            "instruction": "jz loc_14764757B",
            "refs": [
              {
                "addr": "0x14764757b",
                "name": "loc_14764757B"
              }
            ]
          },
          {
            "addr": "1476473fd",
            "instruction": "mov r14, rbx",
            "label": "loc_1476473FD"
          },
          {
            "addr": "147647400",
            "instruction": "mov [rbx], rsi"
          },
          {
            "addr": "147647403",
            "instruction": "add rbx, 8"
          },
          {
            "addr": "147647407",
            "instruction": "lea rdx, [rbp+900h+var_600]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "14764740e",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "147647414",
            "instruction": "mov rcx, rbx; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "147647417",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "14764741c",
            "instruction": "mov [rbp+900h+var_638], r14"
          },
          {
            "addr": "147647423",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "147647426",
            "instruction": "mov rax, [rax+10h]"
          },
          {
            "addr": "14764742a",
            "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
            "refs": [
              {
                "addr": "0x150cc7010",
                "name": "__guard_dispatch_icall_fptr"
              }
            ]
          },
          {
            "addr": "147647431",
            "instruction": "lea rcx, [rbp+900h+var_550]",
            "label": "loc_147647431"
          },
          {
            "addr": "147647438",
            "instruction": "mov [rsp+980h+Reserved], rcx"
          },
          {
            "addr": "14764743d",
            "instruction": "lea rdx, [rbp+900h+var_1B0]"
          },
          {
            "addr": "147647444",
            "instruction": "lea r8, [rbp+900h+var_F0]"
          },
          {
            "addr": "14764744b",
            "instruction": "lea r9, [rbp+900h+var_640]"
          },
          {
            "addr": "147647452",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "147647455",
            "instruction": "call r10 ; _guard_dispatch_icall_nop",
            "refs": [
              {
                "addr": "0x1500ca380",
                "name": "_guard_dispatch_icall_nop"
              }
            ]
          },
          {
            "addr": "147647458",
            "instruction": "nop"
          },
          {
            "addr": "147647459",
            "instruction": "mov rax, qword ptr [rbp+900h+var_E0+8]",
            "label": "loc_147647459"
          },
          {
            "addr": "147647460",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "147647464",
            "instruction": "jb short loc_14764749E",
            "refs": [
              {
                "addr": "0x14764749e",
                "name": "loc_14764749E"
              }
            ]
          },
          {
            "addr": "147647466",
            "instruction": "mov rcx, qword ptr [rbp+900h+var_F0]"
          },
          {
            "addr": "14764746d",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "147647471",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "147647478",
            "instruction": "jb short loc_147647499",
            "refs": [
              {
                "addr": "0x147647499",
                "name": "loc_147647499"
              }
            ]
          },
          {
            "addr": "14764747a",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "14764747e",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "147647482",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "147647485",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "147647489",
            "instruction": "jnb loc_14764758B",
            "refs": [
              {
                "addr": "0x14764758b",
                "name": "loc_14764758B"
              }
            ]
          },
          {
            "addr": "14764748f",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "147647493",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "147647496",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "147647499",
            "instruction": "call sub_1500BAE10",
            "label": "loc_147647499",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14764749e",
            "instruction": "mov rax, [rbp+900h+var_198]",
            "label": "loc_14764749E"
          },
          {
            "addr": "1476474a5",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "1476474a9",
            "instruction": "jb short loc_1476474E3",
            "refs": [
              {
                "addr": "0x1476474e3",
                "name": "loc_1476474E3"
              }
            ]
          },
          {
            "addr": "1476474ab",
            "instruction": "mov rcx, qword ptr [rbp+900h+var_1B0]"
          },
          {
            "addr": "1476474b2",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "1476474b6",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1476474bd",
            "instruction": "jb short loc_1476474DE",
            "refs": [
              {
                "addr": "0x1476474de",
                "name": "loc_1476474DE"
              }
            ]
          },
          {
            "addr": "1476474bf",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "1476474c3",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1476474c7",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "1476474ca",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "1476474ce",
            "instruction": "jnb loc_14764758B",
            "refs": [
              {
                "addr": "0x14764758b",
                "name": "loc_14764758B"
              }
            ]
          },
          {
            "addr": "1476474d4",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "1476474d8",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "1476474db",
            "instruction": "mov rcx, r8"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_958",
            "offset": "0x80",
            "size": "0x8",
            "type": "__int64"
          },
          {
            "name": "var_948",
            "offset": "0x90",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C8",
            "offset": "0x210",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C0",
            "offset": "0x218",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_740",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_730",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_728",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_720",
            "offset": "0x2b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_710",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_708",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_648",
            "offset": "0x390",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_600",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_5F0",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5E8",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf2",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Size",
            "offset": "0x408",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5C8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_580",
            "offset": "0x458",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_550",
            "offset": "0x488",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_510",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_500",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C0",
            "offset": "0x518",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x548",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x568",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_468",
            "offset": "0x570",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_458",
            "offset": "0x580",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_450",
            "offset": "0x588",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_448",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x5a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_410",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_400",
            "offset": "0x5d8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x620",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x640",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_388",
            "offset": "0x650",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_378",
            "offset": "0x660",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_358",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_348",
            "offset": "0x690",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_338",
            "offset": "0x6a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_328",
            "offset": "0x6b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_318",
            "offset": "0x6c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_308",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x700",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x720",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_298",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x750",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_278",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x768",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x798",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_238",
            "offset": "0x7a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x7c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_208",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x7e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x7f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x800",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x810",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1B0",
            "offset": "0x828",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x858",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x868",
            "size": "0x40",
            "type": "_BYTE[64]"
          },
          {
            "name": "var_130",
            "offset": "0x8a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0x8b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x8e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x8e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x8f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x908",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x918",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x928",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x938",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x948",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x958",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x968",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x970",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_60",
            "offset": "0x978",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x980",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x9f0",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 250,
      "total_instructions": null,
      "cursor": {
        "next": 750
      }
    },
    {
      "addr": "0x147646520",
      "asm": {
        "name": "sub_147646520",
        "start_ea": "0x147646520",
        "segment": ".text",
        "lines": [
          {
            "addr": "1476474de",
            "instruction": "call sub_1500BAE10",
            "label": "loc_1476474DE",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1476474e3",
            "instruction": "cmp [rbp+900h+var_1B8], 1",
            "label": "loc_1476474E3"
          },
          {
            "addr": "1476474ea",
            "instruction": "jnz short loc_1476474F4",
            "refs": [
              {
                "addr": "0x1476474f4",
                "name": "loc_1476474F4"
              }
            ]
          },
          {
            "addr": "1476474ec",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "1476474ef",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1476474f4",
            "instruction": "mov rcx, r15",
            "label": "loc_1476474F4"
          },
          {
            "addr": "1476474f7",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "1476474fc",
            "instruction": "mov rsi, qword ptr [rbp+900h+var_3C8+8]"
          },
          {
            "addr": "147647503",
            "instruction": "test rsi, rsi"
          },
          {
            "addr": "147647506",
            "instruction": "jz loc_147646D8E",
            "refs": [
              {
                "addr": "0x147646d8e",
                "name": "loc_147646D8E"
              }
            ]
          },
          {
            "addr": "14764750c",
            "instruction": "lock dec dword ptr [rsi+8]"
          },
          {
            "addr": "147647510",
            "instruction": "jnz loc_147646D8E",
            "refs": [
              {
                "addr": "0x147646d8e",
                "name": "loc_147646D8E"
              }
            ]
          },
          {
            "addr": "147647516",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147647519",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "14764751c",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14764751f",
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
            "addr": "147647525",
            "instruction": "lock dec dword ptr [rsi+0Ch]"
          },
          {
            "addr": "147647529",
            "instruction": "jnz loc_147646D8E",
            "refs": [
              {
                "addr": "0x147646d8e",
                "name": "loc_147646D8E"
              }
            ]
          },
          {
            "addr": "14764752f",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "147647532",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147647536",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "147647539",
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
            "addr": "14764753f",
            "instruction": "jmp loc_147646D8E",
            "refs": [
              {
                "addr": "0x147646d8e",
                "name": "loc_147646D8E"
              }
            ]
          },
          {
            "addr": "147647544",
            "instruction": "test r15b, r15b",
            "label": "loc_147647544"
          },
          {
            "addr": "147647547",
            "instruction": "jnz loc_14764688D",
            "refs": [
              {
                "addr": "0x14764688d",
                "name": "loc_14764688D"
              }
            ]
          },
          {
            "addr": "14764754d",
            "instruction": "jmp loc_147646944",
            "refs": [
              {
                "addr": "0x147646944",
                "name": "loc_147646944"
              }
            ]
          },
          {
            "addr": "147647552",
            "instruction": "mov [rbp+900h+var_70], 0",
            "label": "loc_147647552"
          },
          {
            "addr": "147647559",
            "instruction": "cmp [rbp+900h+var_130], 1"
          },
          {
            "addr": "147647560",
            "instruction": "jz loc_14764695B",
            "refs": [
              {
                "addr": "0x14764695b",
                "name": "loc_14764695B"
              }
            ]
          },
          {
            "addr": "147647566",
            "instruction": "jmp loc_147646967",
            "refs": [
              {
                "addr": "0x147646967",
                "name": "loc_147646967"
              }
            ]
          },
          {
            "addr": "14764756b",
            "instruction": "mov ecx, 2D0h",
            "label": "loc_14764756B"
          },
          {
            "addr": "147647570",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147647575",
            "instruction": "nop"
          },
          {
            "addr": "147647576",
            "instruction": "jmp loc_147646FE5",
            "refs": [
              {
                "addr": "0x147646fe5",
                "name": "loc_147646FE5"
              }
            ]
          },
          {
            "addr": "14764757b",
            "instruction": "mov ecx, 0B8h",
            "label": "loc_14764757B"
          },
          {
            "addr": "147647580",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "147647585",
            "instruction": "nop"
          },
          {
            "addr": "147647586",
            "instruction": "jmp loc_1476473FD",
            "refs": [
              {
                "addr": "0x1476473fd",
                "name": "loc_1476473FD"
              }
            ]
          },
          {
            "addr": "14764758b",
            "instruction": "mov [rsp+980h+Reserved], 0; Reserved",
            "label": "loc_14764758B",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "147647594",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "147647596",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "147647598",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "14764759b",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "14764759e",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "1476475a5",
            "instruction": "call sub_1409788D0",
            "label": "loc_1476475A5",
            "refs": [
              {
                "addr": "0x1409788d0",
                "name": "sub_1409788D0"
              }
            ]
          },
          {
            "addr": "1476475b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476475B0"
          },
          {
            "addr": "1476475b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476475b6",
            "instruction": "push r15"
          },
          {
            "addr": "1476475b8",
            "instruction": "push r14"
          },
          {
            "addr": "1476475ba",
            "instruction": "push r13"
          },
          {
            "addr": "1476475bc",
            "instruction": "push r12"
          },
          {
            "addr": "1476475be",
            "instruction": "push rsi"
          },
          {
            "addr": "1476475bf",
            "instruction": "push rdi"
          },
          {
            "addr": "1476475c0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476475c1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1476475c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476475cc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1476475d1",
            "instruction": "cmp byte ptr [rbp+900h+var_398+8], 1"
          },
          {
            "addr": "1476475d8",
            "instruction": "jnz short loc_1476475E6",
            "refs": [
              {
                "addr": "0x1476475e6",
                "name": "loc_1476475E6"
              }
            ]
          },
          {
            "addr": "1476475da",
            "instruction": "lea rcx, [rbp+900h+var_410]"
          },
          {
            "addr": "1476475e1",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1476475e6",
            "instruction": "lea rcx, [rbp+900h+Src]",
            "label": "loc_1476475E6"
          },
          {
            "addr": "1476475ed",
            "instruction": "call sub_141877C00",
            "refs": [
              {
                "addr": "0x141877c00",
                "name": "sub_141877C00"
              }
            ]
          },
          {
            "addr": "1476475f2",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1476475f7",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1476475fb",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476475fc",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476475fd",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476475fe",
            "instruction": "pop r12"
          },
          {
            "addr": "147647600",
            "instruction": "pop r13"
          },
          {
            "addr": "147647602",
            "instruction": "pop r14"
          },
          {
            "addr": "147647604",
            "instruction": "pop r15"
          },
          {
            "addr": "147647606",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647607",
            "instruction": "retn"
          },
          {
            "addr": "147647610",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647610"
          },
          {
            "addr": "147647615",
            "instruction": "push rbp"
          },
          {
            "addr": "147647616",
            "instruction": "push r15"
          },
          {
            "addr": "147647618",
            "instruction": "push r14"
          },
          {
            "addr": "14764761a",
            "instruction": "push r13"
          },
          {
            "addr": "14764761c",
            "instruction": "push r12"
          },
          {
            "addr": "14764761e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764761f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647620",
            "instruction": "push rbx"
          },
          {
            "addr": "147647621",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647625",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764762c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647631",
            "instruction": "cmp [rbp+900h+var_130], 1"
          },
          {
            "addr": "147647638",
            "instruction": "jnz short loc_147647646",
            "refs": [
              {
                "addr": "0x147647646",
                "name": "loc_147647646"
              }
            ]
          },
          {
            "addr": "14764763a",
            "instruction": "lea rcx, [rbp+900h+var_1B0]"
          },
          {
            "addr": "147647641",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147647646",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147647646"
          },
          {
            "addr": "14764764b",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14764764f",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647650",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647651",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647652",
            "instruction": "pop r12"
          },
          {
            "addr": "147647654",
            "instruction": "pop r13"
          },
          {
            "addr": "147647656",
            "instruction": "pop r14"
          },
          {
            "addr": "147647658",
            "instruction": "pop r15"
          },
          {
            "addr": "14764765a",
            "instruction": "pop rbp"
          },
          {
            "addr": "14764765b",
            "instruction": "retn"
          },
          {
            "addr": "147647660",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647660"
          },
          {
            "addr": "147647665",
            "instruction": "push rbp"
          },
          {
            "addr": "147647666",
            "instruction": "push r15"
          },
          {
            "addr": "147647668",
            "instruction": "push r14"
          },
          {
            "addr": "14764766a",
            "instruction": "push r13"
          },
          {
            "addr": "14764766c",
            "instruction": "push r12"
          },
          {
            "addr": "14764766e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764766f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647670",
            "instruction": "push rbx"
          },
          {
            "addr": "147647671",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647675",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764767c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647681",
            "instruction": "cmp [rbp+900h+var_70], 1"
          },
          {
            "addr": "147647688",
            "instruction": "jnz short loc_147647696",
            "refs": [
              {
                "addr": "0x147647696",
                "name": "loc_147647696"
              }
            ]
          },
          {
            "addr": "14764768a",
            "instruction": "lea rcx, [rbp+900h+var_F0]"
          },
          {
            "addr": "147647691",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147647696",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147647696"
          },
          {
            "addr": "14764769b",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14764769f",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476476a0",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476476a1",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476476a2",
            "instruction": "pop r12"
          },
          {
            "addr": "1476476a4",
            "instruction": "pop r13"
          },
          {
            "addr": "1476476a6",
            "instruction": "pop r14"
          },
          {
            "addr": "1476476a8",
            "instruction": "pop r15"
          },
          {
            "addr": "1476476aa",
            "instruction": "pop rbp"
          },
          {
            "addr": "1476476ab",
            "instruction": "retn"
          },
          {
            "addr": "1476476b0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476476B0"
          },
          {
            "addr": "1476476b5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476476b6",
            "instruction": "push r15"
          },
          {
            "addr": "1476476b8",
            "instruction": "push r14"
          },
          {
            "addr": "1476476ba",
            "instruction": "push r13"
          },
          {
            "addr": "1476476bc",
            "instruction": "push r12"
          },
          {
            "addr": "1476476be",
            "instruction": "push rsi"
          },
          {
            "addr": "1476476bf",
            "instruction": "push rdi"
          },
          {
            "addr": "1476476c0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476476c1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1476476c5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476476cc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1476476d1",
            "instruction": "cmp [rbp+900h+var_130], 1"
          },
          {
            "addr": "1476476d8",
            "instruction": "jnz short loc_1476476E6",
            "refs": [
              {
                "addr": "0x1476476e6",
                "name": "loc_1476476E6"
              }
            ]
          },
          {
            "addr": "1476476da",
            "instruction": "lea rcx, [rbp+900h+var_1B0]"
          },
          {
            "addr": "1476476e1",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1476476e6",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_1476476E6"
          },
          {
            "addr": "1476476eb",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1476476ef",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476476f0",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476476f1",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476476f2",
            "instruction": "pop r12"
          },
          {
            "addr": "1476476f4",
            "instruction": "pop r13"
          },
          {
            "addr": "1476476f6",
            "instruction": "pop r14"
          },
          {
            "addr": "1476476f8",
            "instruction": "pop r15"
          },
          {
            "addr": "1476476fa",
            "instruction": "pop rbp"
          },
          {
            "addr": "1476476fb",
            "instruction": "retn"
          },
          {
            "addr": "147647700",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647700"
          },
          {
            "addr": "147647705",
            "instruction": "push rbp"
          },
          {
            "addr": "147647706",
            "instruction": "push r15"
          },
          {
            "addr": "147647708",
            "instruction": "push r14"
          },
          {
            "addr": "14764770a",
            "instruction": "push r13"
          },
          {
            "addr": "14764770c",
            "instruction": "push r12"
          },
          {
            "addr": "14764770e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764770f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647710",
            "instruction": "push rbx"
          },
          {
            "addr": "147647711",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647715",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764771c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647721",
            "instruction": "lea rcx, [rbp+900h+Src]"
          },
          {
            "addr": "147647728",
            "instruction": "call sub_14766AA00",
            "refs": [
              {
                "addr": "0x14766aa00",
                "name": "sub_14766AA00"
              }
            ]
          },
          {
            "addr": "14764772d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147647732",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647736",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647737",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647738",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647739",
            "instruction": "pop r12"
          },
          {
            "addr": "14764773b",
            "instruction": "pop r13"
          },
          {
            "addr": "14764773d",
            "instruction": "pop r14"
          },
          {
            "addr": "14764773f",
            "instruction": "pop r15"
          },
          {
            "addr": "147647741",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647742",
            "instruction": "retn"
          },
          {
            "addr": "147647750",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647750"
          },
          {
            "addr": "147647755",
            "instruction": "push rbp"
          },
          {
            "addr": "147647756",
            "instruction": "push r15"
          },
          {
            "addr": "147647758",
            "instruction": "push r14"
          },
          {
            "addr": "14764775a",
            "instruction": "push r13"
          },
          {
            "addr": "14764775c",
            "instruction": "push r12"
          },
          {
            "addr": "14764775e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764775f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647760",
            "instruction": "push rbx"
          },
          {
            "addr": "147647761",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647765",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764776c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647771",
            "instruction": "cmp [rbp+900h+var_580], 1"
          },
          {
            "addr": "147647778",
            "instruction": "jnz short loc_147647786",
            "refs": [
              {
                "addr": "0x147647786",
                "name": "loc_147647786"
              }
            ]
          },
          {
            "addr": "14764777a",
            "instruction": "lea rcx, [rbp+900h+var_600]"
          },
          {
            "addr": "147647781",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147647786",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147647786"
          },
          {
            "addr": "14764778b",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14764778f",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647790",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647791",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647792",
            "instruction": "pop r12"
          },
          {
            "addr": "147647794",
            "instruction": "pop r13"
          },
          {
            "addr": "147647796",
            "instruction": "pop r14"
          },
          {
            "addr": "147647798",
            "instruction": "pop r15"
          },
          {
            "addr": "14764779a",
            "instruction": "pop rbp"
          },
          {
            "addr": "14764779b",
            "instruction": "retn"
          },
          {
            "addr": "1476477a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476477A0"
          },
          {
            "addr": "1476477a5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476477a6",
            "instruction": "push r15"
          },
          {
            "addr": "1476477a8",
            "instruction": "push r14"
          },
          {
            "addr": "1476477aa",
            "instruction": "push r13"
          },
          {
            "addr": "1476477ac",
            "instruction": "push r12"
          },
          {
            "addr": "1476477ae",
            "instruction": "push rsi"
          },
          {
            "addr": "1476477af",
            "instruction": "push rdi"
          },
          {
            "addr": "1476477b0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476477b1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1476477b5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476477bc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1476477c1",
            "instruction": "cmp [rbp+900h+var_1B8], 1"
          },
          {
            "addr": "1476477c8",
            "instruction": "jnz short loc_1476477D6",
            "refs": [
              {
                "addr": "0x1476477d6",
                "name": "loc_1476477D6"
              }
            ]
          },
          {
            "addr": "1476477ca",
            "instruction": "lea rcx, [rbp+900h+var_238]"
          },
          {
            "addr": "1476477d1",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "1476477d6",
            "instruction": "lea rcx, [rbp+900h+var_3B8]",
            "label": "loc_1476477D6"
          },
          {
            "addr": "1476477dd",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "1476477e2",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1476477e7",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1476477eb",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476477ec",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476477ed",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476477ee",
            "instruction": "pop r12"
          },
          {
            "addr": "1476477f0",
            "instruction": "pop r13"
          },
          {
            "addr": "1476477f2",
            "instruction": "pop r14"
          },
          {
            "addr": "1476477f4",
            "instruction": "pop r15"
          },
          {
            "addr": "1476477f6",
            "instruction": "pop rbp"
          },
          {
            "addr": "1476477f7",
            "instruction": "retn"
          },
          {
            "addr": "147647800",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647800"
          },
          {
            "addr": "147647805",
            "instruction": "push rbp"
          },
          {
            "addr": "147647806",
            "instruction": "push r15"
          },
          {
            "addr": "147647808",
            "instruction": "push r14"
          },
          {
            "addr": "14764780a",
            "instruction": "push r13"
          },
          {
            "addr": "14764780c",
            "instruction": "push r12"
          },
          {
            "addr": "14764780e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764780f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647810",
            "instruction": "push rbx"
          },
          {
            "addr": "147647811",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647815",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764781c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647821",
            "instruction": "mov rax, [rbp+900h+var_550]"
          },
          {
            "addr": "147647828",
            "instruction": "test rax, rax"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_958",
            "offset": "0x80",
            "size": "0x8",
            "type": "__int64"
          },
          {
            "name": "var_948",
            "offset": "0x90",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C8",
            "offset": "0x210",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C0",
            "offset": "0x218",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_740",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_730",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_728",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_720",
            "offset": "0x2b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_710",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_708",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_648",
            "offset": "0x390",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_600",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_5F0",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5E8",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf2",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Size",
            "offset": "0x408",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5C8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_580",
            "offset": "0x458",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_550",
            "offset": "0x488",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_510",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_500",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C0",
            "offset": "0x518",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x548",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x568",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_468",
            "offset": "0x570",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_458",
            "offset": "0x580",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_450",
            "offset": "0x588",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_448",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x5a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_410",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_400",
            "offset": "0x5d8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x620",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x640",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_388",
            "offset": "0x650",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_378",
            "offset": "0x660",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_358",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_348",
            "offset": "0x690",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_338",
            "offset": "0x6a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_328",
            "offset": "0x6b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_318",
            "offset": "0x6c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_308",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x700",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x720",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_298",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x750",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_278",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x768",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x798",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_238",
            "offset": "0x7a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x7c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_208",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x7e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x7f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x800",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x810",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1B0",
            "offset": "0x828",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x858",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x868",
            "size": "0x40",
            "type": "_BYTE[64]"
          },
          {
            "name": "var_130",
            "offset": "0x8a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0x8b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x8e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x8e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x8f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x908",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x918",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x928",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x938",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x948",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x958",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x968",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x970",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_60",
            "offset": "0x978",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x980",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x9f0",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 250,
      "total_instructions": null,
      "cursor": {
        "next": 1000
      }
    },
    {
      "addr": "0x147646520",
      "asm": {
        "name": "sub_147646520",
        "start_ea": "0x147646520",
        "segment": ".text",
        "lines": [
          {
            "addr": "14764782b",
            "instruction": "jz short loc_14764783E",
            "refs": [
              {
                "addr": "0x14764783e",
                "name": "loc_14764783E"
              }
            ]
          },
          {
            "addr": "14764782d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147647831",
            "instruction": "lea rcx, [rbp+900h+var_550]"
          },
          {
            "addr": "147647838",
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
            "addr": "14764783e",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_14764783E"
          },
          {
            "addr": "147647843",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647847",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647848",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647849",
            "instruction": "pop rsi"
          },
          {
            "addr": "14764784a",
            "instruction": "pop r12"
          },
          {
            "addr": "14764784c",
            "instruction": "pop r13"
          },
          {
            "addr": "14764784e",
            "instruction": "pop r14"
          },
          {
            "addr": "147647850",
            "instruction": "pop r15"
          },
          {
            "addr": "147647852",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647853",
            "instruction": "retn"
          },
          {
            "addr": "147647860",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647860"
          },
          {
            "addr": "147647865",
            "instruction": "push rbp"
          },
          {
            "addr": "147647866",
            "instruction": "push r15"
          },
          {
            "addr": "147647868",
            "instruction": "push r14"
          },
          {
            "addr": "14764786a",
            "instruction": "push r13"
          },
          {
            "addr": "14764786c",
            "instruction": "push r12"
          },
          {
            "addr": "14764786e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764786f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647870",
            "instruction": "push rbx"
          },
          {
            "addr": "147647871",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647875",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764787c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647881",
            "instruction": "mov rax, [rbp+900h+var_640]"
          },
          {
            "addr": "147647888",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14764788b",
            "instruction": "jz short loc_14764789E",
            "refs": [
              {
                "addr": "0x14764789e",
                "name": "loc_14764789E"
              }
            ]
          },
          {
            "addr": "14764788d",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "147647891",
            "instruction": "lea rcx, [rbp+900h+var_640]"
          },
          {
            "addr": "147647898",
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
            "addr": "14764789e",
            "instruction": "mov rax, [rbp+900h+var_550]",
            "label": "loc_14764789E"
          },
          {
            "addr": "1476478a5",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1476478a8",
            "instruction": "jz short loc_1476478BB",
            "refs": [
              {
                "addr": "0x1476478bb",
                "name": "loc_1476478BB"
              }
            ]
          },
          {
            "addr": "1476478aa",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "1476478ae",
            "instruction": "lea rcx, [rbp+900h+var_550]"
          },
          {
            "addr": "1476478b5",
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
            "addr": "1476478bb",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_1476478BB"
          },
          {
            "addr": "1476478c0",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1476478c4",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476478c5",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476478c6",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476478c7",
            "instruction": "pop r12"
          },
          {
            "addr": "1476478c9",
            "instruction": "pop r13"
          },
          {
            "addr": "1476478cb",
            "instruction": "pop r14"
          },
          {
            "addr": "1476478cd",
            "instruction": "pop r15"
          },
          {
            "addr": "1476478cf",
            "instruction": "pop rbp"
          },
          {
            "addr": "1476478d0",
            "instruction": "retn"
          },
          {
            "addr": "1476478e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476478E0"
          },
          {
            "addr": "1476478e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476478e6",
            "instruction": "push r15"
          },
          {
            "addr": "1476478e8",
            "instruction": "push r14"
          },
          {
            "addr": "1476478ea",
            "instruction": "push r13"
          },
          {
            "addr": "1476478ec",
            "instruction": "push r12"
          },
          {
            "addr": "1476478ee",
            "instruction": "push rsi"
          },
          {
            "addr": "1476478ef",
            "instruction": "push rdi"
          },
          {
            "addr": "1476478f0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476478f1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1476478f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476478fc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647901",
            "instruction": "cmp [rbp+900h+var_400], 1"
          },
          {
            "addr": "147647908",
            "instruction": "jnz short loc_147647916",
            "refs": [
              {
                "addr": "0x147647916",
                "name": "loc_147647916"
              }
            ]
          },
          {
            "addr": "14764790a",
            "instruction": "lea rcx, [rbp+900h+Src]"
          },
          {
            "addr": "147647911",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147647916",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147647916"
          },
          {
            "addr": "14764791b",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "14764791f",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647920",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647921",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647922",
            "instruction": "pop r12"
          },
          {
            "addr": "147647924",
            "instruction": "pop r13"
          },
          {
            "addr": "147647926",
            "instruction": "pop r14"
          },
          {
            "addr": "147647928",
            "instruction": "pop r15"
          },
          {
            "addr": "14764792a",
            "instruction": "pop rbp"
          },
          {
            "addr": "14764792b",
            "instruction": "retn"
          },
          {
            "addr": "147647930",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647930"
          },
          {
            "addr": "147647935",
            "instruction": "push rbp"
          },
          {
            "addr": "147647936",
            "instruction": "push r15"
          },
          {
            "addr": "147647938",
            "instruction": "push r14"
          },
          {
            "addr": "14764793a",
            "instruction": "push r13"
          },
          {
            "addr": "14764793c",
            "instruction": "push r12"
          },
          {
            "addr": "14764793e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764793f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647940",
            "instruction": "push rbx"
          },
          {
            "addr": "147647941",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647945",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764794c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647951",
            "instruction": "lea rcx, [rbp+900h+var_3C8]"
          },
          {
            "addr": "147647958",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "14764795d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147647962",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647966",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647967",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647968",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647969",
            "instruction": "pop r12"
          },
          {
            "addr": "14764796b",
            "instruction": "pop r13"
          },
          {
            "addr": "14764796d",
            "instruction": "pop r14"
          },
          {
            "addr": "14764796f",
            "instruction": "pop r15"
          },
          {
            "addr": "147647971",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647972",
            "instruction": "retn"
          },
          {
            "addr": "147647980",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647980"
          },
          {
            "addr": "147647985",
            "instruction": "push rbp"
          },
          {
            "addr": "147647986",
            "instruction": "push r15"
          },
          {
            "addr": "147647988",
            "instruction": "push r14"
          },
          {
            "addr": "14764798a",
            "instruction": "push r13"
          },
          {
            "addr": "14764798c",
            "instruction": "push r12"
          },
          {
            "addr": "14764798e",
            "instruction": "push rsi"
          },
          {
            "addr": "14764798f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647990",
            "instruction": "push rbx"
          },
          {
            "addr": "147647991",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647995",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14764799c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1476479a1",
            "instruction": "lea rcx, [rbp+900h+var_F0]"
          },
          {
            "addr": "1476479a8",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "1476479ad",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "1476479b2",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "1476479b6",
            "instruction": "pop rbx"
          },
          {
            "addr": "1476479b7",
            "instruction": "pop rdi"
          },
          {
            "addr": "1476479b8",
            "instruction": "pop rsi"
          },
          {
            "addr": "1476479b9",
            "instruction": "pop r12"
          },
          {
            "addr": "1476479bb",
            "instruction": "pop r13"
          },
          {
            "addr": "1476479bd",
            "instruction": "pop r14"
          },
          {
            "addr": "1476479bf",
            "instruction": "pop r15"
          },
          {
            "addr": "1476479c1",
            "instruction": "pop rbp"
          },
          {
            "addr": "1476479c2",
            "instruction": "retn"
          },
          {
            "addr": "1476479d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1476479D0"
          },
          {
            "addr": "1476479d5",
            "instruction": "push rbp"
          },
          {
            "addr": "1476479d6",
            "instruction": "push r15"
          },
          {
            "addr": "1476479d8",
            "instruction": "push r14"
          },
          {
            "addr": "1476479da",
            "instruction": "push r13"
          },
          {
            "addr": "1476479dc",
            "instruction": "push r12"
          },
          {
            "addr": "1476479de",
            "instruction": "push rsi"
          },
          {
            "addr": "1476479df",
            "instruction": "push rdi"
          },
          {
            "addr": "1476479e0",
            "instruction": "push rbx"
          },
          {
            "addr": "1476479e1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "1476479e5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1476479ec",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "1476479f1",
            "instruction": "lea rcx, [rbp+900h+var_1B0]"
          },
          {
            "addr": "1476479f8",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "1476479fd",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147647a02",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647a06",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647a07",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647a08",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647a09",
            "instruction": "pop r12"
          },
          {
            "addr": "147647a0b",
            "instruction": "pop r13"
          },
          {
            "addr": "147647a0d",
            "instruction": "pop r14"
          },
          {
            "addr": "147647a0f",
            "instruction": "pop r15"
          },
          {
            "addr": "147647a11",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647a12",
            "instruction": "retn"
          },
          {
            "addr": "147647a20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647A20"
          },
          {
            "addr": "147647a25",
            "instruction": "push rbp"
          },
          {
            "addr": "147647a26",
            "instruction": "push r15"
          },
          {
            "addr": "147647a28",
            "instruction": "push r14"
          },
          {
            "addr": "147647a2a",
            "instruction": "push r13"
          },
          {
            "addr": "147647a2c",
            "instruction": "push r12"
          },
          {
            "addr": "147647a2e",
            "instruction": "push rsi"
          },
          {
            "addr": "147647a2f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647a30",
            "instruction": "push rbx"
          },
          {
            "addr": "147647a31",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647a35",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147647a3c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647a41",
            "instruction": "lea rcx, [rbp+900h+Src]"
          },
          {
            "addr": "147647a48",
            "instruction": "call sub_147647F40",
            "refs": [
              {
                "addr": "0x147647f40",
                "name": "sub_147647F40"
              }
            ]
          },
          {
            "addr": "147647a4d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147647a52",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647a56",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647a57",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647a58",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647a59",
            "instruction": "pop r12"
          },
          {
            "addr": "147647a5b",
            "instruction": "pop r13"
          },
          {
            "addr": "147647a5d",
            "instruction": "pop r14"
          },
          {
            "addr": "147647a5f",
            "instruction": "pop r15"
          },
          {
            "addr": "147647a61",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647a62",
            "instruction": "retn"
          },
          {
            "addr": "147647a70",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647A70"
          },
          {
            "addr": "147647a75",
            "instruction": "push rbp"
          },
          {
            "addr": "147647a76",
            "instruction": "push r15"
          },
          {
            "addr": "147647a78",
            "instruction": "push r14"
          },
          {
            "addr": "147647a7a",
            "instruction": "push r13"
          },
          {
            "addr": "147647a7c",
            "instruction": "push r12"
          },
          {
            "addr": "147647a7e",
            "instruction": "push rsi"
          },
          {
            "addr": "147647a7f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647a80",
            "instruction": "push rbx"
          },
          {
            "addr": "147647a81",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647a85",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147647a8c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647a91",
            "instruction": "cmp [rbp+900h+var_490], 1"
          },
          {
            "addr": "147647a98",
            "instruction": "jnz short loc_147647AA6",
            "refs": [
              {
                "addr": "0x147647aa6",
                "name": "loc_147647AA6"
              }
            ]
          },
          {
            "addr": "147647a9a",
            "instruction": "lea rcx, [rbp+900h+var_510]"
          },
          {
            "addr": "147647aa1",
            "instruction": "call sub_140923AA0",
            "refs": [
              {
                "addr": "0x140923aa0",
                "name": "sub_140923AA0"
              }
            ]
          },
          {
            "addr": "147647aa6",
            "instruction": "lea rcx, [rbp+900h+var_7C0]",
            "label": "loc_147647AA6"
          },
          {
            "addr": "147647aad",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "147647ab2",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147647ab7",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647abb",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647abc",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647abd",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647abe",
            "instruction": "pop r12"
          },
          {
            "addr": "147647ac0",
            "instruction": "pop r13"
          },
          {
            "addr": "147647ac2",
            "instruction": "pop r14"
          },
          {
            "addr": "147647ac4",
            "instruction": "pop r15"
          },
          {
            "addr": "147647ac6",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647ac7",
            "instruction": "retn"
          },
          {
            "addr": "147647ad0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647AD0"
          },
          {
            "addr": "147647ad5",
            "instruction": "push rbp"
          },
          {
            "addr": "147647ad6",
            "instruction": "push r15"
          },
          {
            "addr": "147647ad8",
            "instruction": "push r14"
          },
          {
            "addr": "147647ada",
            "instruction": "push r13"
          },
          {
            "addr": "147647adc",
            "instruction": "push r12"
          },
          {
            "addr": "147647ade",
            "instruction": "push rsi"
          },
          {
            "addr": "147647adf",
            "instruction": "push rdi"
          },
          {
            "addr": "147647ae0",
            "instruction": "push rbx"
          },
          {
            "addr": "147647ae1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647ae5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147647aec",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647af1",
            "instruction": "cmp [rbp+900h+var_7C8], 1"
          },
          {
            "addr": "147647af8",
            "instruction": "jnz short loc_147647B03",
            "refs": [
              {
                "addr": "0x147647b03",
                "name": "loc_147647B03"
              }
            ]
          },
          {
            "addr": "147647afa",
            "instruction": "lea rcx, [rbp+900h+var_948]"
          },
          {
            "addr": "147647afe",
            "instruction": "call sub_141360D00",
            "refs": [
              {
                "addr": "0x141360d00",
                "name": "sub_141360D00"
              }
            ]
          },
          {
            "addr": "147647b03",
            "instruction": "movaps xmm6, [rsp+80h+var_50]",
            "label": "loc_147647B03"
          },
          {
            "addr": "147647b08",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647b0c",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647b0d",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647b0e",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647b0f",
            "instruction": "pop r12"
          },
          {
            "addr": "147647b11",
            "instruction": "pop r13"
          },
          {
            "addr": "147647b13",
            "instruction": "pop r14"
          },
          {
            "addr": "147647b15",
            "instruction": "pop r15"
          },
          {
            "addr": "147647b17",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647b18",
            "instruction": "retn"
          },
          {
            "addr": "147647b20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647B20"
          },
          {
            "addr": "147647b25",
            "instruction": "push rbp"
          },
          {
            "addr": "147647b26",
            "instruction": "push r15"
          },
          {
            "addr": "147647b28",
            "instruction": "push r14"
          },
          {
            "addr": "147647b2a",
            "instruction": "push r13"
          },
          {
            "addr": "147647b2c",
            "instruction": "push r12"
          },
          {
            "addr": "147647b2e",
            "instruction": "push rsi"
          },
          {
            "addr": "147647b2f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647b30",
            "instruction": "push rbx"
          },
          {
            "addr": "147647b31",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647b35",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147647b3c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647b41",
            "instruction": "mov rcx, [rbp+900h+var_60]"
          },
          {
            "addr": "147647b48",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "147647b4d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147647b52",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647b56",
            "instruction": "pop rbx"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_958",
            "offset": "0x80",
            "size": "0x8",
            "type": "__int64"
          },
          {
            "name": "var_948",
            "offset": "0x90",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C8",
            "offset": "0x210",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C0",
            "offset": "0x218",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_740",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_730",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_728",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_720",
            "offset": "0x2b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_710",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_708",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_648",
            "offset": "0x390",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_600",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_5F0",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5E8",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf2",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Size",
            "offset": "0x408",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5C8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_580",
            "offset": "0x458",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_550",
            "offset": "0x488",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_510",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_500",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C0",
            "offset": "0x518",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x548",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x568",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_468",
            "offset": "0x570",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_458",
            "offset": "0x580",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_450",
            "offset": "0x588",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_448",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x5a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_410",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_400",
            "offset": "0x5d8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x620",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x640",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_388",
            "offset": "0x650",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_378",
            "offset": "0x660",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_358",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_348",
            "offset": "0x690",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_338",
            "offset": "0x6a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_328",
            "offset": "0x6b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_318",
            "offset": "0x6c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_308",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x700",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x720",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_298",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x750",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_278",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x768",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x798",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_238",
            "offset": "0x7a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x7c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_208",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x7e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x7f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x800",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x810",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1B0",
            "offset": "0x828",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x858",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x868",
            "size": "0x40",
            "type": "_BYTE[64]"
          },
          {
            "name": "var_130",
            "offset": "0x8a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0x8b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x8e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x8e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x8f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x908",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x918",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x928",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x938",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x948",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x958",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x968",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x970",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_60",
            "offset": "0x978",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x980",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x9f0",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 250,
      "total_instructions": null,
      "cursor": {
        "next": 1250
      }
    },
    {
      "addr": "0x147646520",
      "asm": {
        "name": "sub_147646520",
        "start_ea": "0x147646520",
        "segment": ".text",
        "lines": [
          {
            "addr": "147647b57",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647b58",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647b59",
            "instruction": "pop r12"
          },
          {
            "addr": "147647b5b",
            "instruction": "pop r13"
          },
          {
            "addr": "147647b5d",
            "instruction": "pop r14"
          },
          {
            "addr": "147647b5f",
            "instruction": "pop r15"
          },
          {
            "addr": "147647b61",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647b62",
            "instruction": "retn"
          },
          {
            "addr": "147647b70",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647B70"
          },
          {
            "addr": "147647b75",
            "instruction": "push rbp"
          },
          {
            "addr": "147647b76",
            "instruction": "push r15"
          },
          {
            "addr": "147647b78",
            "instruction": "push r14"
          },
          {
            "addr": "147647b7a",
            "instruction": "push r13"
          },
          {
            "addr": "147647b7c",
            "instruction": "push r12"
          },
          {
            "addr": "147647b7e",
            "instruction": "push rsi"
          },
          {
            "addr": "147647b7f",
            "instruction": "push rdi"
          },
          {
            "addr": "147647b80",
            "instruction": "push rbx"
          },
          {
            "addr": "147647b81",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647b85",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147647b8c",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647b91",
            "instruction": "lea rcx, [rbp+900h+var_1B0]"
          },
          {
            "addr": "147647b98",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "147647b9d",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147647ba2",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647ba6",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647ba7",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647ba8",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647ba9",
            "instruction": "pop r12"
          },
          {
            "addr": "147647bab",
            "instruction": "pop r13"
          },
          {
            "addr": "147647bad",
            "instruction": "pop r14"
          },
          {
            "addr": "147647baf",
            "instruction": "pop r15"
          },
          {
            "addr": "147647bb1",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647bb2",
            "instruction": "retn"
          },
          {
            "addr": "147647bc0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_147647BC0"
          },
          {
            "addr": "147647bc5",
            "instruction": "push rbp"
          },
          {
            "addr": "147647bc6",
            "instruction": "push r15"
          },
          {
            "addr": "147647bc8",
            "instruction": "push r14"
          },
          {
            "addr": "147647bca",
            "instruction": "push r13"
          },
          {
            "addr": "147647bcc",
            "instruction": "push r12"
          },
          {
            "addr": "147647bce",
            "instruction": "push rsi"
          },
          {
            "addr": "147647bcf",
            "instruction": "push rdi"
          },
          {
            "addr": "147647bd0",
            "instruction": "push rbx"
          },
          {
            "addr": "147647bd1",
            "instruction": "sub rsp, 48h"
          },
          {
            "addr": "147647bd5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "147647bdc",
            "instruction": "movaps [rsp+80h+var_50], xmm6"
          },
          {
            "addr": "147647be1",
            "instruction": "lea rcx, [rbp+900h+var_110]"
          },
          {
            "addr": "147647be8",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "147647bed",
            "instruction": "movaps xmm6, [rsp+80h+var_50]"
          },
          {
            "addr": "147647bf2",
            "instruction": "add rsp, 48h"
          },
          {
            "addr": "147647bf6",
            "instruction": "pop rbx"
          },
          {
            "addr": "147647bf7",
            "instruction": "pop rdi"
          },
          {
            "addr": "147647bf8",
            "instruction": "pop rsi"
          },
          {
            "addr": "147647bf9",
            "instruction": "pop r12"
          },
          {
            "addr": "147647bfb",
            "instruction": "pop r13"
          },
          {
            "addr": "147647bfd",
            "instruction": "pop r14"
          },
          {
            "addr": "147647bff",
            "instruction": "pop r15"
          },
          {
            "addr": "147647c01",
            "instruction": "pop rbp"
          },
          {
            "addr": "147647c02",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "Reserved",
            "offset": "0x78",
            "size": "0x8",
            "type": "uintptr_t"
          },
          {
            "name": "var_958",
            "offset": "0x80",
            "size": "0x8",
            "type": "__int64"
          },
          {
            "name": "var_948",
            "offset": "0x90",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C8",
            "offset": "0x210",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_7C0",
            "offset": "0x218",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_740",
            "offset": "0x298",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_730",
            "offset": "0x2a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_728",
            "offset": "0x2b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_720",
            "offset": "0x2b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_710",
            "offset": "0x2c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_708",
            "offset": "0x2d0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_648",
            "offset": "0x390",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_640",
            "offset": "0x398",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_638",
            "offset": "0x3a0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_600",
            "offset": "0x3d8",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_5F0",
            "offset": "0x3e8",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5E8",
            "offset": "0x3f0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf2",
            "offset": "0x3f8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Size",
            "offset": "0x408",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_5C8",
            "offset": "0x410",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_580",
            "offset": "0x458",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_550",
            "offset": "0x488",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_548",
            "offset": "0x490",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_510",
            "offset": "0x4c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_500",
            "offset": "0x4d8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4F0",
            "offset": "0x4e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4E0",
            "offset": "0x4f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4D0",
            "offset": "0x508",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4C0",
            "offset": "0x518",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4B0",
            "offset": "0x528",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_4A0",
            "offset": "0x538",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_490",
            "offset": "0x548",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Src",
            "offset": "0x558",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_478",
            "offset": "0x560",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_470",
            "offset": "0x568",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_468",
            "offset": "0x570",
            "size": "0x10",
            "type": "void *[2]"
          },
          {
            "name": "var_458",
            "offset": "0x580",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_450",
            "offset": "0x588",
            "size": "0x8",
            "type": "size_t"
          },
          {
            "name": "var_448",
            "offset": "0x590",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_440",
            "offset": "0x598",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_438",
            "offset": "0x5a0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_410",
            "offset": "0x5c8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_400",
            "offset": "0x5d8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_3C8",
            "offset": "0x610",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3B8",
            "offset": "0x620",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_3A8",
            "offset": "0x630",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_3A0",
            "offset": "0x638",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_398",
            "offset": "0x640",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_388",
            "offset": "0x650",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_378",
            "offset": "0x660",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_368",
            "offset": "0x670",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_358",
            "offset": "0x680",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_348",
            "offset": "0x690",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_338",
            "offset": "0x6a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_328",
            "offset": "0x6b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_318",
            "offset": "0x6c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_308",
            "offset": "0x6d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2F8",
            "offset": "0x6e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2E8",
            "offset": "0x6f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2D8",
            "offset": "0x700",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2C8",
            "offset": "0x710",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2B8",
            "offset": "0x720",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_2A8",
            "offset": "0x730",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_298",
            "offset": "0x740",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_288",
            "offset": "0x750",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_278",
            "offset": "0x760",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_270",
            "offset": "0x768",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_260",
            "offset": "0x778",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_250",
            "offset": "0x788",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_240",
            "offset": "0x798",
            "size": "0x2",
            "type": "_WORD"
          },
          {
            "name": "var_238",
            "offset": "0x7a0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_228",
            "offset": "0x7b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_220",
            "offset": "0x7b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_218",
            "offset": "0x7c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_208",
            "offset": "0x7d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1F8",
            "offset": "0x7e0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E8",
            "offset": "0x7f0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D8",
            "offset": "0x800",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C8",
            "offset": "0x810",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B8",
            "offset": "0x820",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1B0",
            "offset": "0x828",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0x838",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_198",
            "offset": "0x840",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x848",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x858",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0x860",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0x868",
            "size": "0x40",
            "type": "_BYTE[64]"
          },
          {
            "name": "var_130",
            "offset": "0x8a8",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0x8b8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_110",
            "offset": "0x8c8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_100",
            "offset": "0x8d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F8",
            "offset": "0x8e0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x8e8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x8f8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x908",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x918",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x928",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x938",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x948",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x958",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x968",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_68",
            "offset": "0x970",
            "size": "0x8",
            "type": "void *"
          },
          {
            "name": "var_60",
            "offset": "0x978",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x980",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x988",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x9d8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x9e0",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x9f0",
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
            "type": "const void *"
          },
          {
            "name": "arg2",
            "type": "_QWORD *"
          }
        ]
      },
      "instruction_count": 58,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
