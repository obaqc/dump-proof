# NetherNet assembly 0x142965E70 offset 240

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
        "addr": "1429662b1",
        "instruction": "mov rax, [rbp+1C0h+var_1D8]"
      },
      {
        "addr": "1429662b5",
        "instruction": "cmp [rbp+1C0h+var_1D0], 10h"
      },
      {
        "addr": "1429662ba",
        "instruction": "jb short loc_1429662C0",
        "refs": [
          {
            "addr": "0x1429662c0",
            "name": "loc_1429662C0"
          }
        ]
      },
      {
        "addr": "1429662bc",
        "instruction": "mov rdi, [rbp+1C0h+var_1E8]"
      },
      {
        "addr": "1429662c0",
        "instruction": "mov [rbp+1C0h+var_100], rdi",
        "label": "loc_1429662C0"
      },
      {
        "addr": "1429662c7",
        "instruction": "mov [rbp+1C0h+var_F8], rdi"
      },
      {
        "addr": "1429662ce",
        "instruction": "add rdi, rax"
      },
      {
        "addr": "1429662d1",
        "instruction": "mov [rbp+1C0h+var_F0], rdi"
      },
      {
        "addr": "1429662d8",
        "instruction": "mov [rbp+1C0h+var_E8], rax"
      },
      {
        "addr": "1429662df",
        "instruction": "pxor xmm0, xmm0"
      },
      {
        "addr": "1429662e3",
        "instruction": "movdqa xmmword ptr [rbp+1C0h+Block], xmm0"
      },
      {
        "addr": "1429662eb",
        "instruction": "movdqa [rbp+1C0h+var_E0], xmm0"
      },
      {
        "addr": "1429662f3",
        "instruction": "mov qword ptr [rbp+1C0h+var_C0], 0"
      },
      {
        "addr": "1429662fe",
        "instruction": "mov qword ptr [rbp+1C0h+var_C0+8], 100h"
      },
      {
        "addr": "142966309",
        "instruction": "mov dword ptr [rbp+1C0h+var_A0], 2"
      },
      {
        "addr": "142966313",
        "instruction": "lea rax, [rbp+1C0h+var_210]"
      },
      {
        "addr": "142966317",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rax"
      },
      {
        "addr": "14296631e",
        "instruction": "mov qword ptr [rbp+1C0h+var_80+8], 0"
      },
      {
        "addr": "142966329",
        "instruction": "mov byte ptr [rbp+1C0h+var_70], 0"
      },
      {
        "addr": "142966330",
        "instruction": "movdqu [rbp+1C0h+var_68], xmm0"
      },
      {
        "addr": "142966338",
        "instruction": "mov [rbp+1C0h+var_58], 0"
      },
      {
        "addr": "142966343",
        "instruction": "mov dword ptr [rbp+1C0h+var_B0], 0"
      },
      {
        "addr": "14296634d",
        "instruction": "mov qword ptr [rbp+1C0h+var_B0+8], 0"
      },
      {
        "addr": "142966358",
        "instruction": "lea rcx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "14296635f",
        "instruction": "lea rdx, [rbp+1C0h+var_100]"
      },
      {
        "addr": "142966366",
        "instruction": "call sub_14299C860",
        "refs": [
          {
            "addr": "0x14299c860",
            "name": "sub_14299C860"
          }
        ]
      },
      {
        "addr": "14296636b",
        "instruction": "mov dword ptr [rbp+1C0h+var_50], 0"
      },
      {
        "addr": "142966375",
        "instruction": "cmp dword ptr [rbp+1C0h+var_B0], 0"
      },
      {
        "addr": "14296637c",
        "instruction": "jnz loc_142966843",
        "refs": [
          {
            "addr": "0x142966843",
            "name": "loc_142966843"
          }
        ]
      },
      {
        "addr": "142966382",
        "instruction": "mov [rbp+1C0h+var_48], r12"
      },
      {
        "addr": "142966389",
        "instruction": "mov esi, 2"
      },
      {
        "addr": "14296638e",
        "instruction": "lea r13, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966395",
        "instruction": "lea r12, [rbp+1C0h+var_100]"
      },
      {
        "addr": "14296639c",
        "instruction": "lea r15, jpt_142966441",
        "refs": [
          {
            "addr": "0x1503b47a8",
            "name": "jpt_142966441"
          }
        ]
      },
      {
        "addr": "1429663a3",
        "instruction": "jmp short loc_1429663E1",
        "refs": [
          {
            "addr": "0x1429663e1",
            "name": "loc_1429663E1"
          }
        ]
      },
      {
        "addr": "1429663a5",
        "instruction": "mov rcx, r13; jumptable 0000000142966441 default case, cases 2,10",
        "label": "def_142966441",
        "comments": [
          "jumptable 0000000142966441 default case, cases 2,10"
        ]
      },
      {
        "addr": "1429663a8",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "1429663ab",
        "instruction": "lea r8, [rbp+1C0h+var_80]"
      },
      {
        "addr": "1429663b2",
        "instruction": "call sub_14299CD60",
        "refs": [
          {
            "addr": "0x14299cd60",
            "name": "sub_14299CD60"
          }
        ]
      },
      {
        "addr": "1429663b7",
        "instruction": "nop"
      },
      {
        "addr": "1429663b8",
        "instruction": "xor ebx, ebx"
      },
      {
        "addr": "1429663ba",
        "instruction": "cmp dword ptr [rbp+1C0h+var_B0], 0",
        "label": "loc_1429663BA"
      },
      {
        "addr": "1429663c1",
        "instruction": "jnz loc_1429667BC",
        "refs": [
          {
            "addr": "0x1429667bc",
            "name": "loc_1429667BC"
          }
        ]
      },
      {
        "addr": "1429663c7",
        "instruction": "mov rcx, r13",
        "label": "loc_1429663C7"
      },
      {
        "addr": "1429663ca",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "1429663cd",
        "instruction": "call sub_14299C860",
        "refs": [
          {
            "addr": "0x14299c860",
            "name": "sub_14299C860"
          }
        ]
      },
      {
        "addr": "1429663d2",
        "instruction": "cmp dword ptr [rbp+1C0h+var_B0], 0"
      },
      {
        "addr": "1429663d9",
        "instruction": "mov esi, ebx"
      },
      {
        "addr": "1429663db",
        "instruction": "jnz loc_1429667BC",
        "refs": [
          {
            "addr": "0x1429667bc",
            "name": "loc_1429667BC"
          }
        ]
      },
      {
        "addr": "1429663e1",
        "instruction": "mov rax, [rbp+1C0h+var_100]",
        "label": "loc_1429663E1"
      },
      {
        "addr": "1429663e8",
        "instruction": "mov rcx, [rbp+1C0h+var_F0]"
      },
      {
        "addr": "1429663ef",
        "instruction": "cmp rax, rcx"
      },
      {
        "addr": "1429663f2",
        "instruction": "jz loc_142966758",
        "refs": [
          {
            "addr": "0x142966758",
            "name": "loc_142966758"
          }
        ]
      },
      {
        "addr": "1429663f8",
        "instruction": "movzx edx, byte ptr [rax]"
      },
      {
        "addr": "1429663fb",
        "instruction": "test rdx, rdx"
      },
      {
        "addr": "1429663fe",
        "instruction": "jz loc_142966758",
        "refs": [
          {
            "addr": "0x142966758",
            "name": "loc_142966758"
          }
        ]
      },
      {
        "addr": "142966404",
        "instruction": "lea r8, qword_150319F60",
        "refs": [
          {
            "addr": "0x150319f60",
            "name": "qword_150319F60"
          }
        ]
      },
      {
        "addr": "14296640b",
        "instruction": "movzx edx, byte ptr [rdx+r8]"
      },
      {
        "addr": "142966410",
        "instruction": "mov r14d, esi"
      },
      {
        "addr": "142966413",
        "instruction": "lea r8, [r14+r14*4]"
      },
      {
        "addr": "142966417",
        "instruction": "lea r8, [r14+r8*2]"
      },
      {
        "addr": "14296641b",
        "instruction": "lea r9, qword_15031A060",
        "refs": [
          {
            "addr": "0x15031a060",
            "name": "qword_15031A060"
          }
        ]
      },
      {
        "addr": "142966422",
        "instruction": "add r8, r9"
      },
      {
        "addr": "142966425",
        "instruction": "movzx edi, byte ptr [rdx+r8]"
      },
      {
        "addr": "14296642a",
        "instruction": "lea edx, [rdi-1]; switch 13 cases",
        "comments": [
          "switch 13 cases"
        ]
      },
      {
        "addr": "14296642d",
        "instruction": "cmp edx, 0Ch"
      },
      {
        "addr": "142966430",
        "instruction": "ja def_142966441; jumptable 0000000142966441 default case, cases 2,10",
        "refs": [
          {
            "addr": "0x1429663a5",
            "name": "def_142966441"
          }
        ]
      },
      {
        "addr": "142966436",
        "instruction": "movsx ebx, dil"
      },
      {
        "addr": "14296643a",
        "instruction": "movsxd rdx, ds:(jpt_142966441 - 1503B47A8h)[r15+rdx*4]",
        "refs": [
          {
            "addr": "0x1503b47a8",
            "name": "jpt_142966441"
          }
        ]
      },
      {
        "addr": "14296643e",
        "instruction": "add rdx, r15"
      },
      {
        "addr": "142966441",
        "instruction": "jmp rdx; switch jump",
        "comments": [
          "switch jump"
        ],
        "refs": [
          {
            "addr": "0x1429663a5",
            "name": "def_142966441"
          },
          {
            "addr": "0x142966443",
            "name": "loc_142966443"
          },
          {
            "addr": "0x14296646f",
            "name": "loc_14296646F"
          },
          {
            "addr": "0x142966488",
            "name": "loc_142966488"
          },
          {
            "addr": "0x1429664ba",
            "name": "loc_1429664BA"
          },
          {
            "addr": "0x14296653d",
            "name": "loc_14296653D"
          },
          {
            "addr": "0x14296655a",
            "name": "loc_14296655A"
          },
          {
            "addr": "0x14296656e",
            "name": "loc_14296656E"
          },
          {
            "addr": "0x14296658e",
            "name": "loc_14296658E"
          },
          {
            "addr": "0x1429667da",
            "name": "loc_1429667DA"
          }
        ]
      },
      {
        "addr": "142966443",
        "instruction": "mov r14d, 8; jumptable 0000000142966441 cases 3,7",
        "label": "loc_142966443",
        "comments": [
          "jumptable 0000000142966441 cases 3,7"
        ]
      },
      {
        "addr": "142966449",
        "instruction": "cmp esi, 7"
      },
      {
        "addr": "14296644c",
        "instruction": "jz loc_1429665AE",
        "refs": [
          {
            "addr": "0x1429665ae",
            "name": "loc_1429665AE"
          }
        ]
      },
      {
        "addr": "142966452",
        "instruction": "cmp esi, 0Bh"
      },
      {
        "addr": "142966455",
        "instruction": "jz loc_1429665AE",
        "refs": [
          {
            "addr": "0x1429665ae",
            "name": "loc_1429665AE"
          }
        ]
      },
      {
        "addr": "14296645b",
        "instruction": "cmp esi, 0Dh"
      },
      {
        "addr": "14296645e",
        "instruction": "jnz loc_1429665AB",
        "refs": [
          {
            "addr": "0x1429665ab",
            "name": "loc_1429665AB"
          }
        ]
      },
      {
        "addr": "142966464",
        "instruction": "mov r14d, 5"
      },
      {
        "addr": "14296646a",
        "instruction": "jmp loc_1429665AE",
        "refs": [
          {
            "addr": "0x1429665ae",
            "name": "loc_1429665AE"
          }
        ]
      },
      {
        "addr": "14296646f",
        "instruction": "inc rax; jumptable 0000000142966441 cases 11,12",
        "label": "loc_14296646F",
        "comments": [
          "jumptable 0000000142966441 cases 11,12"
        ]
      },
      {
        "addr": "142966472",
        "instruction": "mov [rbp+1C0h+var_100], rax"
      },
      {
        "addr": "142966479",
        "instruction": "mov rax, [rbp+1C0h+Block+8]"
      },
      {
        "addr": "142966480",
        "instruction": "inc dword ptr [rax-4]"
      },
      {
        "addr": "142966483",
        "instruction": "jmp loc_1429663C7",
        "refs": [
          {
            "addr": "0x1429663c7",
            "name": "loc_1429663C7"
          }
        ]
      },
      {
        "addr": "142966488",
        "instruction": "cmp esi, 0Bh; jumptable 0000000142966441 case 9",
        "label": "loc_142966488",
        "comments": [
          "jumptable 0000000142966441 case 9"
        ]
      },
      {
        "addr": "14296648b",
        "instruction": "jz loc_142966815",
        "refs": [
          {
            "addr": "0x142966815",
            "name": "loc_142966815"
          }
        ]
      },
      {
        "addr": "142966491",
        "instruction": "mov rcx, [rbp+1C0h+Block+8]"
      },
      {
        "addr": "142966498",
        "instruction": "lea rdx, [rcx-8]"
      },
      {
        "addr": "14296649c",
        "instruction": "mov [rbp+1C0h+Block+8], rdx"
      },
      {
        "addr": "1429664a3",
        "instruction": "mov ebx, [rcx-8]"
      },
      {
        "addr": "1429664a6",
        "instruction": "dec qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "1429664ad",
        "instruction": "cmp ebx, 2"
      },
      {
        "addr": "1429664b0",
        "instruction": "mov ecx, 0"
      },
      {
        "addr": "1429664b5",
        "instruction": "cmovz ebx, ecx"
      },
      {
        "addr": "1429664b8",
        "instruction": "jmp short loc_142966522",
        "refs": [
          {
            "addr": "0x142966522",
            "name": "loc_142966522"
          }
        ]
      },
      {
        "addr": "1429664ba",
        "instruction": "cmp esi, 0Ch; jumptable 0000000142966441 case 6",
        "label": "loc_1429664BA",
        "comments": [
          "jumptable 0000000142966441 case 6"
        ]
      },
      {
        "addr": "1429664bd",
        "instruction": "jz loc_142966807",
        "refs": [
          {
            "addr": "0x142966807",
            "name": "loc_142966807"
          }
        ]
      },
      {
        "addr": "1429664c3",
        "instruction": "mov rdx, [rbp+1C0h+Block+8]"
      },
      {
        "addr": "1429664ca",
        "instruction": "lea r8, [rdx-8]"
      },
      {
        "addr": "1429664ce",
        "instruction": "mov [rbp+1C0h+Block+8], r8"
      },
      {
        "addr": "1429664d5",
        "instruction": "mov ebx, [rdx-8]"
      },
      {
        "addr": "1429664d8",
        "instruction": "mov rdx, qword ptr [rbp+1C0h+var_80]"
      },
      {
        "addr": "1429664df",
        "instruction": "cmp byte ptr [rdx+9], 1"
      },
      {
        "addr": "1429664e3",
        "instruction": "jnz short loc_14296650B",
        "refs": [
          {
            "addr": "0x14296650b",
            "name": "loc_14296650B"
          }
        ]
      },
      {
        "addr": "1429664e5",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_68+8]"
      },
      {
        "addr": "1429664ec",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFC0h"
      },
      {
        "addr": "1429664f0",
        "instruction": "call sub_1408BBBE0",
        "refs": [
          {
            "addr": "0x1408bbbe0",
            "name": "sub_1408BBBE0"
          }
        ]
      },
      {
        "addr": "1429664f5",
        "instruction": "add qword ptr [rbp+1C0h+var_68+8], 0FFFFFFFFFFFFFFC0h"
      },
      {
        "addr": "1429664fd",
        "instruction": "mov rax, [rbp+1C0h+var_100]"
      },
      {
        "addr": "142966504",
        "instruction": "mov rcx, [rbp+1C0h+var_F0]"
      },
      {
        "addr": "14296650b",
        "instruction": "dec qword ptr [rbp+1C0h+var_80+8]",
        "label": "loc_14296650B"
      },
      {
        "addr": "142966512",
        "instruction": "cmp ebx, 2"
      },
      {
        "addr": "142966515",
        "instruction": "mov edx, 0"
      },
      {
        "addr": "14296651a",
        "instruction": "cmovz ebx, edx"
      },
      {
        "addr": "14296651d",
        "instruction": "cmp rax, rcx"
      },
      {
        "addr": "142966520",
        "instruction": "jz short loc_14296652F",
        "refs": [
          {
            "addr": "0x14296652f",
            "name": "loc_14296652F"
          }
        ]
      },
      {
        "addr": "142966522",
        "instruction": "inc rax",
        "label": "loc_142966522"
      },
      {
        "addr": "142966525",
        "instruction": "mov [rbp+1C0h+var_100], rax"
      },
      {
        "addr": "14296652c",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "14296652f",
        "instruction": "cmp ebx, 1",
        "label": "loc_14296652F"
      },
      {
        "addr": "142966532",
        "instruction": "jnz loc_1429663C7",
        "refs": [
          {
            "addr": "0x1429663c7",
            "name": "loc_1429663C7"
          }
        ]
      },
      {
        "addr": "142966538",
        "instruction": "jmp loc_1429667B3",
        "refs": [
          {
            "addr": "0x1429667b3",
            "name": "loc_1429667B3"
          }
        ]
      },
      {
        "addr": "14296653d",
        "instruction": "mov rcx, r13; jumptable 0000000142966441 case 5",
        "label": "loc_14296653D",
        "comments": [
          "jumptable 0000000142966441 case 5"
        ]
      },
      {
        "addr": "142966540",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "142966543",
        "instruction": "lea r8, [rbp+1C0h+var_80]"
      },
      {
        "addr": "14296654a",
        "instruction": "call sub_14299CD60",
        "refs": [
          {
            "addr": "0x14299cd60",
            "name": "sub_14299CD60"
          }
        ]
      },
      {
        "addr": "14296654f",
        "instruction": "nop"
      },
      {
        "addr": "142966550",
        "instruction": "mov ebx, 5"
      },
      {
        "addr": "142966555",
        "instruction": "jmp loc_1429663BA",
        "refs": [
          {
            "addr": "0x1429663ba",
            "name": "loc_1429663BA"
          }
        ]
      },
      {
        "addr": "14296655a",
        "instruction": "inc rax; jumptable 0000000142966441 case 13",
        "label": "loc_14296655A",
        "comments": [
          "jumptable 0000000142966441 case 13"
        ]
      },
      {
        "addr": "14296655d",
        "instruction": "mov [rbp+1C0h+var_100], rax"
      },
      {
        "addr": "142966564",
        "instruction": "mov ebx, 0Dh"
      },
      {
        "addr": "142966569",
        "instruction": "jmp loc_1429663C7",
        "refs": [
          {
            "addr": "0x1429663c7",
            "name": "loc_1429663C7"
          }
        ]
      },
      {
        "addr": "14296656e",
        "instruction": "mov rcx, r13; jumptable 0000000142966441 case 4",
        "label": "loc_14296656E",
        "comments": [
          "jumptable 0000000142966441 case 4"
        ]
      },
      {
        "addr": "142966571",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "142966574",
        "instruction": "lea r8, [rbp+1C0h+var_80]"
      },
      {
        "addr": "14296657b",
        "instruction": "mov r9b, 1"
      },
      {
        "addr": "14296657e",
        "instruction": "call sub_14299C9C0",
        "refs": [
          {
            "addr": "0x14299c9c0",
            "name": "sub_14299C9C0"
          }
        ]
      },
      {
        "addr": "142966583",
        "instruction": "nop"
      },
      {
        "addr": "142966584",
        "instruction": "mov ebx, 4"
      },
      {
        "addr": "142966589",
        "instruction": "jmp loc_1429663BA",
        "refs": [
          {
            "addr": "0x1429663ba",
            "name": "loc_1429663BA"
          }
        ]
      },
      {
        "addr": "14296658e",
        "instruction": "mov rcx, r13; jumptable 0000000142966441 case 8",
        "label": "loc_14296658E",
        "comments": [
          "jumptable 0000000142966441 case 8"
        ]
      },
      {
        "addr": "142966591",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "142966594",
        "instruction": "lea r8, [rbp+1C0h+var_80]"
      },
      {
        "addr": "14296659b",
        "instruction": "call sub_14299CD60",
        "refs": [
          {
            "addr": "0x14299cd60",
            "name": "sub_14299CD60"
          }
        ]
      },
      {
        "addr": "1429665a0",
        "instruction": "nop"
      },
      {
        "addr": "1429665a1",
        "instruction": "mov ebx, 8"
      },
      {
        "addr": "1429665a6",
        "instruction": "jmp loc_1429663BA",
        "refs": [
          {
            "addr": "0x1429663ba",
            "name": "loc_1429663BA"
          }
        ]
      },
      {
        "addr": "1429665ab",
        "instruction": "mov r14d, esi",
        "label": "loc_1429665AB"
      },
      {
        "addr": "1429665ae",
        "instruction": "mov rax, [rbp+1C0h+Block+8]",
        "label": "loc_1429665AE"
      },
      {
        "addr": "1429665b5",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_C0]"
      },
      {
        "addr": "1429665bc",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1429665bf",
        "instruction": "cmp rcx, 3"
      },
      {
        "addr": "1429665c3",
        "instruction": "jle loc_1429666DE",
        "refs": [
          {
            "addr": "0x1429666de",
            "name": "loc_1429666DE"
          }
        ]
      },
      {
        "addr": "1429665c9",
        "instruction": "lea rcx, [rax+4]",
        "label": "loc_1429665C9"
      },
      {
        "addr": "1429665cd",
        "instruction": "mov [rbp+1C0h+Block+8], rcx"
      },
      {
        "addr": "1429665d4",
        "instruction": "mov [rax], r14d"
      },
      {
        "addr": "1429665d7",
        "instruction": "mov rax, [rbp+1C0h+Block+8]"
      },
      {
        "addr": "1429665de",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_C0]"
      },
      {
        "addr": "1429665e5",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1429665e8",
        "instruction": "cmp rcx, 3"
      },
      {
        "addr": "1429665ec",
        "instruction": "jle loc_1429666F8",
        "refs": [
          {
            "addr": "0x1429666f8",
            "name": "loc_1429666F8"
          }
        ]
      },
      {
        "addr": "1429665f2",
        "instruction": "lea rcx, [rax+4]",
        "label": "loc_1429665F2"
      },
      {
        "addr": "1429665f6",
        "instruction": "mov [rbp+1C0h+Block+8], rcx"
      },
      {
        "addr": "1429665fd",
        "instruction": "mov dword ptr [rax], 0"
      },
      {
        "addr": "142966603",
        "instruction": "movzx ecx, byte ptr [rbp+1C0h+var_70]"
      },
      {
        "addr": "14296660a",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_80]"
      },
      {
        "addr": "142966611",
        "instruction": "cmp dil, 3"
      },
      {
        "addr": "142966615",
        "instruction": "jnz short loc_14296667D",
        "refs": [
          {
            "addr": "0x14296667d",
            "name": "loc_14296667D"
          }
        ]
      },
      {
        "addr": "142966617",
        "instruction": "test cl, cl"
      },
      {
        "addr": "142966619",
        "instruction": "jnz short loc_142966622",
        "refs": [
          {
            "addr": "0x142966622",
            "name": "loc_142966622"
          }
        ]
      },
      {
        "addr": "14296661b",
        "instruction": "mov byte ptr [rbp+1C0h+var_70], 1"
      },
      {
        "addr": "142966622",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_80+8]",
        "label": "loc_142966622"
      },
      {
        "addr": "142966629",
        "instruction": "inc rcx"
      },
      {
        "addr": "14296662c",
        "instruction": "mov qword ptr [rbp+1C0h+var_80+8], rcx"
      },
      {
        "addr": "142966633",
        "instruction": "cmp rcx, [rax]"
      },
      {
        "addr": "142966636",
        "instruction": "ja loc_14296679E",
        "refs": [
          {
            "addr": "0x14296679e",
            "name": "loc_14296679E"
          }
        ]
      },
      {
        "addr": "14296663c",
        "instruction": "cmp byte ptr [rax+9], 1"
      },
      {
        "addr": "142966640",
        "instruction": "jnz short loc_1429666AC",
        "refs": [
          {
            "addr": "0x1429666ac",
            "name": "loc_1429666AC"
          }
        ]
      },
      {
        "addr": "142966642",
        "instruction": "mov rdx, qword ptr [rbp+1C0h+var_68+8]"
      },
      {
        "addr": "142966649",
        "instruction": "cmp rdx, [rbp+1C0h+var_58]"
      },
      {
        "addr": "142966650",
        "instruction": "jz short loc_1429666CF",
        "refs": [
          {
            "addr": "0x1429666cf",
            "name": "loc_1429666CF"
          }
        ]
      },
      {
        "addr": "142966652",
        "instruction": "mov dword ptr [rbp+1C0h+var_108], 0"
      },
      {
        "addr": "14296665c",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "14296665f",
        "instruction": "lea rdx, [rbp+1C0h+var_108]"
      },
      {
        "addr": "142966666",
        "instruction": "lea r8, [rbp+1C0h+var_118]"
      },
      {
        "addr": "14296666d",
        "instruction": "call sub_1408D7FC0",
        "refs": [
          {
            "addr": "0x1408d7fc0",
            "name": "sub_1408D7FC0"
          }
        ]
      },
      {
        "addr": "142966672",
        "instruction": "nop"
      },
      {
        "addr": "142966673",
        "instruction": "add qword ptr [rbp+1C0h+var_68+8], 40h ; '@'"
      },
      {
        "addr": "14296667b",
        "instruction": "jmp short loc_1429666AC",
        "refs": [
          {
            "addr": "0x1429666ac",
            "name": "loc_1429666AC"
          }
        ]
      },
      {
        "addr": "14296667d",
        "instruction": "test cl, cl",
        "label": "loc_14296667D"
      },
      {
        "addr": "14296667f",
        "instruction": "jnz short loc_142966692",
        "refs": [
          {
            "addr": "0x142966692",
            "name": "loc_142966692"
          }
        ]
      },
      {
        "addr": "142966681",
        "instruction": "mov byte ptr [rbp+1C0h+var_70], 1"
      },
      {
        "addr": "142966688",
        "instruction": "cmp byte ptr [rax+8], 0"
      },
      {
        "addr": "14296668c",
        "instruction": "jnz loc_14296679E",
        "refs": [
          {
            "addr": "0x14296679e",
            "name": "loc_14296679E"
          }
        ]
      },
      {
        "addr": "142966692",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_80+8]",
        "label": "loc_142966692"
      },
      {
        "addr": "142966699",
        "instruction": "inc rcx"
      },
      {
        "addr": "14296669c",
        "instruction": "mov qword ptr [rbp+1C0h+var_80+8], rcx"
      },
      {
        "addr": "1429666a3",
        "instruction": "cmp rcx, [rax]"
      },
      {
        "addr": "1429666a6",
        "instruction": "ja loc_14296679E",
        "refs": [
          {
            "addr": "0x14296679e",
            "name": "loc_14296679E"
          }
        ]
      },
      {
        "addr": "1429666ac",
        "instruction": "mov rax, [rbp+1C0h+var_100]",
        "label": "loc_1429666AC"
      },
      {
        "addr": "1429666b3",
        "instruction": "cmp rax, [rbp+1C0h+var_F0]"
      },
      {
        "addr": "1429666ba",
        "instruction": "jz loc_1429663C7",
        "refs": [
          {
            "addr": "0x1429663c7",
            "name": "loc_1429663C7"
          }
        ]
      },
      {
        "addr": "1429666c0",
        "instruction": "inc rax"
      },
      {
        "addr": "1429666c3",
        "instruction": "mov [rbp+1C0h+var_100], rax"
      },
      {
        "addr": "1429666ca",
        "instruction": "jmp loc_1429663C7",
        "refs": [
          {
            "addr": "0x1429663c7",
            "name": "loc_1429663C7"
          }
        ]
      },
      {
        "addr": "1429666cf",
        "instruction": "lea rcx, [rbp+1C0h+var_68]",
        "label": "loc_1429666CF"
      },
      {
        "addr": "1429666d6",
        "instruction": "call sub_14299DA40",
        "refs": [
          {
            "addr": "0x14299da40",
            "name": "sub_14299DA40"
          }
        ]
      },
      {
        "addr": "1429666db",
        "instruction": "nop"
      },
      {
        "addr": "1429666dc",
        "instruction": "jmp short loc_1429666AC",
        "refs": [
          {
            "addr": "0x1429666ac",
            "name": "loc_1429666AC"
          }
        ]
      },
      {
        "addr": "1429666de",
        "instruction": "mov edx, 1",
        "label": "loc_1429666DE"
      },
      {
        "addr": "1429666e3",
        "instruction": "mov rcx, r13"
      },
      {
        "addr": "1429666e6",
        "instruction": "call sub_141051E60",
        "refs": [
          {
            "addr": "0x141051e60",
            "name": "sub_141051E60"
          }
        ]
      },
      {
        "addr": "1429666eb",
        "instruction": "nop"
      },
      {
        "addr": "1429666ec",
        "instruction": "mov rax, [rbp+1C0h+Block+8]"
      },
      {
        "addr": "1429666f3",
        "instruction": "jmp loc_1429665C9",
        "refs": [
          {
            "addr": "0x1429665c9",
            "name": "loc_1429665C9"
          }
        ]
      },
      {
        "addr": "1429666f8",
        "instruction": "mov edx, 1",
        "label": "loc_1429666F8"
      },
      {
        "addr": "1429666fd",
        "instruction": "mov rcx, r13"
      },
      {
        "addr": "142966700",
        "instruction": "call sub_141051E60",
        "refs": [
          {
            "addr": "0x141051e60",
            "name": "sub_141051E60"
          }
        ]
      },
      {
        "addr": "142966705",
        "instruction": "nop"
      },
      {
        "addr": "142966706",
        "instruction": "mov rax, [rbp+1C0h+Block+8]"
      },
      {
        "addr": "14296670d",
        "instruction": "jmp loc_1429665F2",
        "refs": [
          {
            "addr": "0x1429665f2",
            "name": "loc_1429665F2"
          }
        ]
      },
      {
        "addr": "142966712",
        "instruction": "call sub_142965470",
        "label": "loc_142966712",
        "refs": [
          {
            "addr": "0x142965470",
            "name": "sub_142965470"
          }
        ]
      },
      {
        "addr": "142966717",
        "instruction": "nop"
      },
      {
        "addr": "142966718",
        "instruction": "test al, al"
      },
      {
        "addr": "14296671a",
        "instruction": "jnz loc_142966A56",
        "refs": [
          {
            "addr": "0x142966a56",
            "name": "loc_142966A56"
          }
        ]
      },
      {
        "addr": "142966720",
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
        "addr": "142966727",
        "instruction": "mov qword ptr [rbp+1C0h+var_E0], rax"
      },
      {
        "addr": "14296672e",
        "instruction": "mov dword ptr [rbp+1C0h+var_E0+8], 4F2h"
      },
      {
        "addr": "142966738",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "14296673f",
        "instruction": "lea r8, aIdentityFailed_0; \"[Identity] Failed to base64-decode a=id\"...",
        "refs": [
          {
            "addr": "0x1508b59b7",
            "name": "aIdentityFailed_0",
            "string": "[Identity] Failed to base64-decode a=identity attribute"
          }
        ]
      },
      {
        "addr": "142966746",
        "instruction": "lea rdx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "14296674d",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "142966752",
        "instruction": "nop"
      },
      {
        "addr": "142966753",
        "instruction": "jmp loc_142966A56",
        "refs": [
          {
            "addr": "0x142966a56",
            "name": "loc_142966A56"
          }
        ]
      },
      {
        "addr": "142966758",
        "instruction": "test esi, esi",
        "label": "loc_142966758"
      },
      {
        "addr": "14296675a",
        "instruction": "jz short loc_142966794",
        "refs": [
          {
            "addr": "0x142966794",
            "name": "loc_142966794"
          }
        ]
      },
      {
        "addr": "14296675c",
        "instruction": "sub rax, [rbp+1C0h+var_F8]"
      },
      {
        "addr": "142966763",
        "instruction": "add esi, 0FFFFFFFEh; switch 12 cases",
        "comments": [
          "switch 12 cases"
        ]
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
    "next": 480
  }
}
```
