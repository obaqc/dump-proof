# NetherNet assembly 0x142982800 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x142982800",
  "asm": {
    "name": "sub_142982800",
    "start_ea": "0x142982800",
    "segment": ".text",
    "lines": [
      {
        "addr": "142982800",
        "instruction": "push rbp",
        "label": "sub_142982800"
      },
      {
        "addr": "142982801",
        "instruction": "push r15"
      },
      {
        "addr": "142982803",
        "instruction": "push r14"
      },
      {
        "addr": "142982805",
        "instruction": "push r12"
      },
      {
        "addr": "142982807",
        "instruction": "push rsi"
      },
      {
        "addr": "142982808",
        "instruction": "push rdi"
      },
      {
        "addr": "142982809",
        "instruction": "push rbx"
      },
      {
        "addr": "14298280a",
        "instruction": "sub rsp, 110h"
      },
      {
        "addr": "142982811",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "142982819",
        "instruction": "movapd [rbp+0C0h+var_40], xmm6"
      },
      {
        "addr": "142982821",
        "instruction": "mov qword ptr [rbp+0C0h+var_50+8], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142982829",
        "instruction": "mov ebx, edx"
      },
      {
        "addr": "14298282b",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14298282e",
        "instruction": "mov [rcx+70h], edx"
      },
      {
        "addr": "142982831",
        "instruction": "mov rax, [rcx+60h]"
      },
      {
        "addr": "142982835",
        "instruction": "mov r12, [rax+80h]"
      },
      {
        "addr": "14298283c",
        "instruction": "lea rdi, [rcx+40h]"
      },
      {
        "addr": "142982840",
        "instruction": "lea r14, [rbp+0C0h+var_68]"
      },
      {
        "addr": "142982844",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142982847",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "14298284a",
        "instruction": "call sub_14296A6A0",
        "refs": [
          {
            "addr": "0x14296a6a0",
            "name": "sub_14296A6A0"
          }
        ]
      },
      {
        "addr": "14298284f",
        "instruction": "mov rax, [rsi+78h]"
      },
      {
        "addr": "142982853",
        "instruction": "mov rax, [rax+0A0h]"
      },
      {
        "addr": "14298285a",
        "instruction": "mov rcx, [rax+68h]"
      },
      {
        "addr": "14298285e",
        "instruction": "mov [rbp+0C0h+var_E0], rcx"
      },
      {
        "addr": "142982862",
        "instruction": "movupd xmm0, xmmword ptr [rax+58h]"
      },
      {
        "addr": "142982867",
        "instruction": "movapd xmmword ptr [rbp+0C0h+fPending], xmm0"
      },
      {
        "addr": "14298286c",
        "instruction": "lea rcx, [rbp+0C0h+fPending]",
        "label": "loc_14298286C"
      },
      {
        "addr": "142982870",
        "instruction": "lea r15, [rbp+0C0h+var_88]"
      },
      {
        "addr": "142982874",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "142982877",
        "instruction": "call sub_14296A6A0",
        "refs": [
          {
            "addr": "0x14296a6a0",
            "name": "sub_14296A6A0"
          }
        ]
      },
      {
        "addr": "14298287c",
        "instruction": "nop"
      },
      {
        "addr": "14298287d",
        "instruction": "mov rax, [rbp+0C0h+var_78]"
      },
      {
        "addr": "142982881",
        "instruction": "cmp [rbp+0C0h+var_70], 10h"
      },
      {
        "addr": "142982886",
        "instruction": "jb short loc_14298288C",
        "refs": [
          {
            "addr": "0x14298288c",
            "name": "loc_14298288C"
          }
        ]
      },
      {
        "addr": "142982888",
        "instruction": "mov r15, [rbp+0C0h+var_88]"
      },
      {
        "addr": "14298288c",
        "instruction": "mov qword ptr [rbp+0C0h+var_D0], r15",
        "label": "loc_14298288C"
      },
      {
        "addr": "142982890",
        "instruction": "mov qword ptr [rbp+0C0h+var_D0+8], rax"
      },
      {
        "addr": "142982894",
        "instruction": "mov dword ptr [rbp+0C0h+var_C0], ebx"
      },
      {
        "addr": "142982897",
        "instruction": "mov rax, [rbp+0C0h+var_58]"
      },
      {
        "addr": "14298289b",
        "instruction": "cmp qword ptr [rbp+0C0h+var_50], 10h"
      },
      {
        "addr": "1429828a0",
        "instruction": "jb short loc_1429828A6",
        "refs": [
          {
            "addr": "0x1429828a6",
            "name": "loc_1429828A6"
          }
        ]
      },
      {
        "addr": "1429828a2",
        "instruction": "mov r14, [rbp+0C0h+var_68]"
      },
      {
        "addr": "1429828a6",
        "instruction": "mov [rbp+0C0h+var_B0], r14",
        "label": "loc_1429828A6"
      },
      {
        "addr": "1429828aa",
        "instruction": "mov [rbp+0C0h+var_A8], rax"
      },
      {
        "addr": "1429828ae",
        "instruction": "mov [rbp+0C0h+var_A0], r12"
      },
      {
        "addr": "1429828b2",
        "instruction": "mov [rbp+0C0h+var_110], 4D1Dh"
      },
      {
        "addr": "1429828ba",
        "instruction": "lea rax, [rbp+0C0h+var_D0]"
      },
      {
        "addr": "1429828be",
        "instruction": "mov [rbp+0C0h+var_108], rax"
      },
      {
        "addr": "1429828c2",
        "instruction": "lea rax, aIceConnectionS; \"[{}] Ice Connection State Change: [Stat\"...",
        "refs": [
          {
            "addr": "0x150922714",
            "name": "aIceConnectionS",
            "string": "[{}] Ice Connection State Change: [State: {}] [RemoteID: {}] [ConnectionId: {}]"
          }
        ]
      },
      {
        "addr": "1429828c9",
        "instruction": "mov [rbp+0C0h+var_100], rax"
      },
      {
        "addr": "1429828cd",
        "instruction": "mov [rbp+0C0h+var_F8], 4Fh ; 'O'"
      },
      {
        "addr": "1429828d5",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1429828d8",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429828dc",
        "instruction": "lea r8, [rbp+0C0h+var_100]",
        "label": "loc_1429828DC"
      },
      {
        "addr": "1429828e0",
        "instruction": "lea r9, [rbp+0C0h+var_110]"
      },
      {
        "addr": "1429828e4",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429828e7",
        "instruction": "mov edx, 4"
      },
      {
        "addr": "1429828ec",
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
        "addr": "1429828f2",
        "instruction": "nop"
      },
      {
        "addr": "1429828f3",
        "instruction": "mov rax, [rbp+0C0h+var_70]",
        "label": "loc_1429828F3"
      },
      {
        "addr": "1429828f7",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429828fb",
        "instruction": "jb short loc_142982932",
        "refs": [
          {
            "addr": "0x142982932",
            "name": "loc_142982932"
          }
        ]
      },
      {
        "addr": "1429828fd",
        "instruction": "mov rcx, [rbp+0C0h+var_88]"
      },
      {
        "addr": "142982901",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142982905",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "14298290c",
        "instruction": "jb short loc_14298292D",
        "refs": [
          {
            "addr": "0x14298292d",
            "name": "loc_14298292D"
          }
        ]
      },
      {
        "addr": "14298290e",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142982912",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142982916",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142982919",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14298291d",
        "instruction": "jnb loc_142982B05",
        "refs": [
          {
            "addr": "0x142982b05",
            "name": "loc_142982B05"
          }
        ]
      },
      {
        "addr": "142982923",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142982927",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14298292a",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14298292d",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14298292D",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142982932",
        "instruction": "mov rax, qword ptr [rbp+0C0h+var_50]",
        "label": "loc_142982932"
      },
      {
        "addr": "142982936",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "14298293a",
        "instruction": "jb short loc_142982971",
        "refs": [
          {
            "addr": "0x142982971",
            "name": "loc_142982971"
          }
        ]
      },
      {
        "addr": "14298293c",
        "instruction": "mov rcx, [rbp+0C0h+var_68]"
      },
      {
        "addr": "142982940",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142982944",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "14298294b",
        "instruction": "jb short loc_14298296C",
        "refs": [
          {
            "addr": "0x14298296c",
            "name": "loc_14298296C"
          }
        ]
      },
      {
        "addr": "14298294d",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142982951",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142982955",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142982958",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14298295c",
        "instruction": "jnb loc_142982B05",
        "refs": [
          {
            "addr": "0x142982b05",
            "name": "loc_142982B05"
          }
        ]
      },
      {
        "addr": "142982962",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142982966",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142982969",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14298296c",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14298296C",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142982971",
        "instruction": "cmp ebx, 1",
        "label": "loc_142982971"
      },
      {
        "addr": "142982974",
        "instruction": "jz loc_142982A32",
        "refs": [
          {
            "addr": "0x142982a32",
            "name": "loc_142982A32"
          }
        ]
      },
      {
        "addr": "14298297a",
        "instruction": "cmp ebx, 2"
      },
      {
        "addr": "14298297d",
        "instruction": "jz short loc_14298299A",
        "refs": [
          {
            "addr": "0x14298299a",
            "name": "loc_14298299A"
          }
        ]
      },
      {
        "addr": "14298297f",
        "instruction": "cmp ebx, 4"
      },
      {
        "addr": "142982982",
        "instruction": "jnz loc_142982AEC",
        "refs": [
          {
            "addr": "0x142982aec",
            "name": "loc_142982AEC"
          }
        ]
      },
      {
        "addr": "142982988",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14298298b",
        "instruction": "mov edx, 5"
      },
      {
        "addr": "142982990",
        "instruction": "call sub_142982FC0",
        "refs": [
          {
            "addr": "0x142982fc0",
            "name": "sub_142982FC0"
          }
        ]
      },
      {
        "addr": "142982995",
        "instruction": "jmp loc_142982AEC",
        "refs": [
          {
            "addr": "0x142982aec",
            "name": "loc_142982AEC"
          }
        ]
      },
      {
        "addr": "14298299a",
        "instruction": "mov rcx, rsi",
        "label": "loc_14298299A"
      },
      {
        "addr": "14298299d",
        "instruction": "call sub_142982C80",
        "refs": [
          {
            "addr": "0x142982c80",
            "name": "sub_142982C80"
          }
        ]
      },
      {
        "addr": "1429829a2",
        "instruction": "mov rcx, [rsi+68h]"
      },
      {
        "addr": "1429829a6",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429829a9",
        "instruction": "jz loc_142982A64",
        "refs": [
          {
            "addr": "0x142982a64",
            "name": "loc_142982A64"
          }
        ]
      },
      {
        "addr": "1429829af",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429829b2",
        "instruction": "mov rax, [rax+1A0h]"
      },
      {
        "addr": "1429829b9",
        "instruction": "lea rdx, [rbp+0C0h+var_68]"
      },
      {
        "addr": "1429829bd",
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
        "addr": "1429829c3",
        "instruction": "mov rcx, [rbp+0C0h+var_68]"
      },
      {
        "addr": "1429829c7",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429829ca",
        "instruction": "jz loc_142982A64",
        "refs": [
          {
            "addr": "0x142982a64",
            "name": "loc_142982A64"
          }
        ]
      },
      {
        "addr": "1429829d0",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429829d3",
        "instruction": "mov rax, [rax+20h]"
      },
      {
        "addr": "1429829d7",
        "instruction": "lea rdx, [rbp+0C0h+var_D0]",
        "label": "loc_1429829D7"
      },
      {
        "addr": "1429829db",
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
        "addr": "1429829e1",
        "instruction": "nop"
      },
      {
        "addr": "1429829e2",
        "instruction": "movsd xmm6, [rbp+0C0h+var_C0]",
        "label": "loc_1429829E2"
      },
      {
        "addr": "1429829e7",
        "instruction": "movzx ebx, [rbp+0C0h+var_B8]"
      },
      {
        "addr": "1429829eb",
        "instruction": "lea rcx, [rbp+0C0h+var_D0]"
      },
      {
        "addr": "1429829ef",
        "instruction": "call sub_14007B590",
        "refs": [
          {
            "addr": "0x14007b590",
            "name": "sub_14007B590"
          }
        ]
      },
      {
        "addr": "1429829f4",
        "instruction": "cmp bl, 1"
      },
      {
        "addr": "1429829f7",
        "instruction": "jnz short loc_142982A4D",
        "refs": [
          {
            "addr": "0x142982a4d",
            "name": "loc_142982A4D"
          }
        ]
      },
      {
        "addr": "1429829f9",
        "instruction": "movsd xmm0, cs:qword_1500CD040",
        "refs": [
          {
            "addr": "0x1500cd040",
            "name": "qword_1500CD040"
          }
        ]
      },
      {
        "addr": "142982a01",
        "instruction": "ucomisd xmm0, xmm6"
      },
      {
        "addr": "142982a05",
        "instruction": "jnb short loc_142982A3F",
        "refs": [
          {
            "addr": "0x142982a3f",
            "name": "loc_142982A3F"
          }
        ]
      },
      {
        "addr": "142982a07",
        "instruction": "cvttsd2si rax, xmm6"
      },
      {
        "addr": "142982a0c",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142982a0f",
        "instruction": "sar rcx, 3Fh"
      },
      {
        "addr": "142982a13",
        "instruction": "subsd xmm6, cs:qword_1500D4FF8",
        "refs": [
          {
            "addr": "0x1500d4ff8",
            "name": "qword_1500D4FF8"
          }
        ]
      },
      {
        "addr": "142982a1b",
        "instruction": "cvttsd2si rdx, xmm6"
      },
      {
        "addr": "142982a20",
        "instruction": "and rdx, rcx"
      },
      {
        "addr": "142982a23",
        "instruction": "or rdx, rax"
      },
      {
        "addr": "142982a26",
        "instruction": "dec rdx"
      },
      {
        "addr": "142982a29",
        "instruction": "mov [rsi+140h], rdx"
      },
      {
        "addr": "142982a30",
        "instruction": "jmp short loc_142982A4D",
        "refs": [
          {
            "addr": "0x142982a4d",
            "name": "loc_142982A4D"
          }
        ]
      },
      {
        "addr": "142982a32",
        "instruction": "mov rcx, rsi",
        "label": "loc_142982A32"
      },
      {
        "addr": "142982a35",
        "instruction": "call sub_142982C80",
        "refs": [
          {
            "addr": "0x142982c80",
            "name": "sub_142982C80"
          }
        ]
      },
      {
        "addr": "142982a3a",
        "instruction": "jmp loc_142982AEC",
        "refs": [
          {
            "addr": "0x142982aec",
            "name": "loc_142982AEC"
          }
        ]
      },
      {
        "addr": "142982a3f",
        "instruction": "mov rcx, rsi",
        "label": "loc_142982A3F"
      },
      {
        "addr": "142982a42",
        "instruction": "mov edx, 22h ; '\"'"
      },
      {
        "addr": "142982a47",
        "instruction": "call sub_142982FC0",
        "refs": [
          {
            "addr": "0x142982fc0",
            "name": "sub_142982FC0"
          }
        ]
      },
      {
        "addr": "142982a4c",
        "instruction": "nop"
      },
      {
        "addr": "142982a4d",
        "instruction": "mov rcx, [rbp+0C0h+var_68]",
        "label": "loc_142982A4D"
      },
      {
        "addr": "142982a51",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "142982a54",
        "instruction": "jz short loc_142982A64",
        "refs": [
          {
            "addr": "0x142982a64",
            "name": "loc_142982A64"
          }
        ]
      },
      {
        "addr": "142982a56",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142982a59",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142982a5d",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "label": "loc_142982A5D",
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
        "addr": "142982a63",
        "instruction": "nop"
      },
      {
        "addr": "142982a64",
        "instruction": "mov byte ptr [rsi+3Ah], 1",
        "label": "loc_142982A64"
      },
      {
        "addr": "142982a68",
        "instruction": "mov rax, [rsi+60h]"
      },
      {
        "addr": "142982a6c",
        "instruction": "mov r14, [rax+80h]"
      },
      {
        "addr": "142982a73",
        "instruction": "lea rbx, [rsi+0C0h]"
      },
      {
        "addr": "142982a7a",
        "instruction": "lea r8, [rbp+0C0h+fPending]; fPending",
        "comments": [
          "fPending"
        ]
      },
      {
        "addr": "142982a7e",
        "instruction": "mov rcx, rbx; lpInitOnce",
        "comments": [
          "lpInitOnce"
        ]
      },
      {
        "addr": "142982a81",
        "instruction": "xor edx, edx; dwFlags",
        "comments": [
          "dwFlags"
        ]
      },
      {
        "addr": "142982a83",
        "instruction": "xor r9d, r9d; lpContext",
        "comments": [
          "lpContext"
        ]
      },
      {
        "addr": "142982a86",
        "instruction": "call InitOnceBeginInitialize",
        "refs": [
          {
            "addr": "0x1500c4f40",
            "name": "InitOnceBeginInitialize"
          }
        ]
      },
      {
        "addr": "142982a8b",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142982a8d",
        "instruction": "jz loc_142982B1E",
        "refs": [
          {
            "addr": "0x142982b1e",
            "name": "loc_142982B1E"
          }
        ]
      },
      {
        "addr": "142982a93",
        "instruction": "cmp [rbp+0C0h+fPending], 0"
      },
      {
        "addr": "142982a97",
        "instruction": "jz short loc_142982AEC",
        "refs": [
          {
            "addr": "0x142982aec",
            "name": "loc_142982AEC"
          }
        ]
      },
      {
        "addr": "142982a99",
        "instruction": "mov [rbp+0C0h+var_68], rbx"
      },
      {
        "addr": "142982a9d",
        "instruction": "mov [rbp+0C0h+var_60], 4"
      },
      {
        "addr": "142982aa4",
        "instruction": "mov rax, [rdi+10h]"
      },
      {
        "addr": "142982aa8",
        "instruction": "mov [rbp+0C0h+var_C0], rax"
      },
      {
        "addr": "142982aac",
        "instruction": "movupd xmm0, xmmword ptr [rdi]"
      },
      {
        "addr": "142982ab0",
        "instruction": "movapd [rbp+0C0h+var_D0], xmm0"
      },
      {
        "addr": "142982ab5",
        "instruction": "mov [rbp+0C0h+var_88], r14"
      },
      {
        "addr": "142982ab9",
        "instruction": "mov rcx, [rsi+0B8h]"
      },
      {
        "addr": "142982ac0",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "142982ac3",
        "instruction": "jz short loc_142982B25",
        "refs": [
          {
            "addr": "0x142982b25",
            "name": "loc_142982B25"
          }
        ]
      },
      {
        "addr": "142982ac5",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142982ac8",
        "instruction": "mov rax, [rax+10h]"
      },
      {
        "addr": "142982acc",
        "instruction": "lea rdx, [rbp+0C0h+var_D0]",
        "label": "loc_142982ACC"
      },
      {
        "addr": "142982ad0",
        "instruction": "lea r8, [rbp+0C0h+var_88]"
      },
      {
        "addr": "142982ad4",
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
        "addr": "142982ada",
        "instruction": "nop"
      },
      {
        "addr": "142982adb",
        "instruction": "mov rcx, rbx; lpInitOnce",
        "comments": [
          "lpInitOnce"
        ]
      },
      {
        "addr": "142982ade",
        "instruction": "xor edx, edx; dwFlags",
        "comments": [
          "dwFlags"
        ]
      },
      {
        "addr": "142982ae0",
        "instruction": "xor r8d, r8d; lpContext",
        "comments": [
          "lpContext"
        ]
      },
      {
        "addr": "142982ae3",
        "instruction": "call InitOnceComplete",
        "refs": [
          {
            "addr": "0x1500c4f48",
            "name": "InitOnceComplete"
          }
        ]
      },
      {
        "addr": "142982ae8",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142982aea",
        "instruction": "jz short loc_142982B2B",
        "refs": [
          {
            "addr": "0x142982b2b",
            "name": "loc_142982B2B"
          }
        ]
      },
      {
        "addr": "142982aec",
        "instruction": "movaps xmm6, [rbp+0C0h+var_40]",
        "label": "loc_142982AEC"
      },
      {
        "addr": "142982af3",
        "instruction": "add rsp, 110h"
      },
      {
        "addr": "142982afa",
        "instruction": "pop rbx"
      },
      {
        "addr": "142982afb",
        "instruction": "pop rdi"
      },
      {
        "addr": "142982afc",
        "instruction": "pop rsi"
      },
      {
        "addr": "142982afd",
        "instruction": "pop r12"
      },
      {
        "addr": "142982aff",
        "instruction": "pop r14"
      },
      {
        "addr": "142982b01",
        "instruction": "pop r15"
      },
      {
        "addr": "142982b03",
        "instruction": "pop rbp"
      },
      {
        "addr": "142982b04",
        "instruction": "retn"
      },
      {
        "addr": "142982b05",
        "instruction": "mov [rsp+140h+Reserved], 0; Reserved",
        "label": "loc_142982B05",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "142982b0e",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "142982b10",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "142982b12",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "142982b15",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "142982b18",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "142982b1e",
        "instruction": "call cs:abort",
        "label": "loc_142982B1E",
        "refs": [
          {
            "addr": "0x150cce908",
            "name": "abort"
          }
        ]
      },
      {
        "addr": "142982b25",
        "instruction": "call ?_Xbad_function_call@std@@YAXXZ; std::_Xbad_function_call(void)",
        "label": "loc_142982B25",
        "refs": [
          {
            "addr": "0x1500caa70",
            "name": "?_Xbad_function_call@std@@YAXXZ"
          }
        ]
      },
      {
        "addr": "142982b2a",
        "instruction": "nop"
      },
      {
        "addr": "142982b2b",
        "instruction": "call sub_1500C4F50",
        "label": "loc_142982B2B",
        "refs": [
          {
            "addr": "0x1500c4f50",
            "name": "sub_1500C4F50"
          }
        ]
      },
      {
        "addr": "142982b40",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142982B40"
      },
      {
        "addr": "142982b45",
        "instruction": "push rbp"
      },
      {
        "addr": "142982b46",
        "instruction": "push r15"
      },
      {
        "addr": "142982b48",
        "instruction": "push r14"
      },
      {
        "addr": "142982b4a",
        "instruction": "push r12"
      },
      {
        "addr": "142982b4c",
        "instruction": "push rsi"
      },
      {
        "addr": "142982b4d",
        "instruction": "push rdi"
      },
      {
        "addr": "142982b4e",
        "instruction": "push rbx"
      },
      {
        "addr": "142982b4f",
        "instruction": "sub rsp, 40h"
      },
      {
        "addr": "142982b53",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142982b5a",
        "instruction": "movapd [rsp+70h+var_50], xmm6"
      },
      {
        "addr": "142982b60",
        "instruction": "lea rcx, [rbp+0C0h+var_88]"
      },
      {
        "addr": "142982b64",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142982b69",
        "instruction": "movapd xmm6, [rsp+70h+var_50]"
      },
      {
        "addr": "142982b6f",
        "instruction": "add rsp, 40h"
      },
      {
        "addr": "142982b73",
        "instruction": "pop rbx"
      },
      {
        "addr": "142982b74",
        "instruction": "pop rdi"
      },
      {
        "addr": "142982b75",
        "instruction": "pop rsi"
      },
      {
        "addr": "142982b76",
        "instruction": "pop r12"
      },
      {
        "addr": "142982b78",
        "instruction": "pop r14"
      },
      {
        "addr": "142982b7a",
        "instruction": "pop r15"
      },
      {
        "addr": "142982b7c",
        "instruction": "pop rbp"
      },
      {
        "addr": "142982b7d",
        "instruction": "retn"
      },
      {
        "addr": "142982b80",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142982B80"
      },
      {
        "addr": "142982b85",
        "instruction": "push rbp"
      },
      {
        "addr": "142982b86",
        "instruction": "push r15"
      },
      {
        "addr": "142982b88",
        "instruction": "push r14"
      },
      {
        "addr": "142982b8a",
        "instruction": "push r12"
      },
      {
        "addr": "142982b8c",
        "instruction": "push rsi"
      },
      {
        "addr": "142982b8d",
        "instruction": "push rdi"
      },
      {
        "addr": "142982b8e",
        "instruction": "push rbx"
      },
      {
        "addr": "142982b8f",
        "instruction": "sub rsp, 40h"
      },
      {
        "addr": "142982b93",
        "instruction": "lea rbp, [rdx+80h]"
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
        "name": "var_110",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_108",
        "offset": "0x38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "fPending",
        "offset": "0x50",
        "size": "0x10",
        "type": "BOOL[4]"
      },
      {
        "name": "var_E0",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x70",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C0",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x88",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_B0",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A0",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0xe0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_58",
        "offset": "0xe8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0xf0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_40",
        "offset": "0x100",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x140",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x148",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x158",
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
        "type": "int"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 316,
  "cursor": {
    "next": 240
  }
}
```
