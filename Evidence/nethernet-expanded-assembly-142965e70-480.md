# NetherNet assembly 0x142965E70 offset 480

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
        "addr": "142966766",
        "instruction": "cmp esi, 0Bh"
      },
      {
        "addr": "142966769",
        "instruction": "mov r12, [rbp+1C0h+var_48]"
      },
      {
        "addr": "142966770",
        "instruction": "lea r13, [rbp+1C0h+var_180]"
      },
      {
        "addr": "142966774",
        "instruction": "ja def_142966788; jumptable 0000000142966788 default case, cases 6,8-10",
        "refs": [
          {
            "addr": "0x1429670a7",
            "name": "def_142966788"
          }
        ]
      },
      {
        "addr": "14296677a",
        "instruction": "lea rcx, jpt_142966788",
        "refs": [
          {
            "addr": "0x1503b4814",
            "name": "jpt_142966788"
          }
        ]
      },
      {
        "addr": "142966781",
        "instruction": "movsxd rdx, ds:(jpt_142966788 - 1503B4814h)[rcx+rsi*4]",
        "refs": [
          {
            "addr": "0x1503b4814",
            "name": "jpt_142966788"
          }
        ]
      },
      {
        "addr": "142966785",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "142966788",
        "instruction": "jmp rdx; switch jump",
        "comments": [
          "switch jump"
        ],
        "refs": [
          {
            "addr": "0x14296678a",
            "name": "loc_14296678A"
          },
          {
            "addr": "0x1429667d3",
            "name": "loc_1429667D3"
          },
          {
            "addr": "0x142967089",
            "name": "loc_142967089"
          },
          {
            "addr": "0x142967093",
            "name": "loc_142967093"
          },
          {
            "addr": "0x14296709d",
            "name": "loc_14296709D"
          },
          {
            "addr": "0x1429670a7",
            "name": "def_142966788"
          }
        ]
      },
      {
        "addr": "14296678a",
        "instruction": "mov ecx, 3; jumptable 0000000142966788 cases 7,11,13",
        "label": "loc_14296678A",
        "comments": [
          "jumptable 0000000142966788 cases 7,11,13"
        ]
      },
      {
        "addr": "14296678f",
        "instruction": "jmp loc_14296682C",
        "refs": [
          {
            "addr": "0x14296682c",
            "name": "loc_14296682C"
          }
        ]
      },
      {
        "addr": "142966794",
        "instruction": "mov al, 1",
        "label": "loc_142966794"
      },
      {
        "addr": "142966796",
        "instruction": "mov dword ptr [rbp+1C0h+var_50], eax"
      },
      {
        "addr": "14296679c",
        "instruction": "jmp short loc_1429667C6",
        "refs": [
          {
            "addr": "0x1429667c6",
            "name": "loc_1429667C6"
          }
        ]
      },
      {
        "addr": "14296679e",
        "instruction": "mov rax, [rbp+1C0h+var_100]",
        "label": "loc_14296679E"
      },
      {
        "addr": "1429667a5",
        "instruction": "sub rax, [rbp+1C0h+var_F8]"
      },
      {
        "addr": "1429667ac",
        "instruction": "mov ecx, 10h"
      },
      {
        "addr": "1429667b1",
        "instruction": "jmp short loc_142966821",
        "refs": [
          {
            "addr": "0x142966821",
            "name": "loc_142966821"
          }
        ]
      },
      {
        "addr": "1429667b3",
        "instruction": "cmp dword ptr [rbp+1C0h+var_B0], 0",
        "label": "loc_1429667B3"
      },
      {
        "addr": "1429667ba",
        "instruction": "jz short loc_1429667DD",
        "refs": [
          {
            "addr": "0x1429667dd",
            "name": "loc_1429667DD"
          }
        ]
      },
      {
        "addr": "1429667bc",
        "instruction": "mov dword ptr [rbp+1C0h+var_50], 0",
        "label": "loc_1429667BC"
      },
      {
        "addr": "1429667c6",
        "instruction": "mov r12, [rbp+1C0h+var_48]",
        "label": "loc_1429667C6"
      },
      {
        "addr": "1429667cd",
        "instruction": "lea r13, [rbp+1C0h+var_180]"
      },
      {
        "addr": "1429667d1",
        "instruction": "jmp short loc_142966843",
        "refs": [
          {
            "addr": "0x142966843",
            "name": "loc_142966843"
          }
        ]
      },
      {
        "addr": "1429667d3",
        "instruction": "mov ecx, 4; jumptable 0000000142966788 cases 3,12",
        "label": "loc_1429667D3",
        "comments": [
          "jumptable 0000000142966788 cases 3,12"
        ]
      },
      {
        "addr": "1429667d8",
        "instruction": "jmp short loc_14296682C",
        "refs": [
          {
            "addr": "0x14296682c",
            "name": "loc_14296682C"
          }
        ]
      },
      {
        "addr": "1429667da",
        "instruction": "mov rcx, rax; jumptable 0000000142966441 case 1",
        "label": "loc_1429667DA",
        "comments": [
          "jumptable 0000000142966441 case 1"
        ]
      },
      {
        "addr": "1429667dd",
        "instruction": "mov rax, rcx",
        "label": "loc_1429667DD"
      },
      {
        "addr": "1429667e0",
        "instruction": "sub rax, [rbp+1C0h+var_F8]"
      },
      {
        "addr": "1429667e7",
        "instruction": "cmp esi, 0Dh; switch 14 cases",
        "comments": [
          "switch 14 cases"
        ]
      },
      {
        "addr": "1429667ea",
        "instruction": "ja def_1429667FE; jumptable 00000001429667FE default case, cases 1,6,8-10",
        "refs": [
          {
            "addr": "0x142967115",
            "name": "def_1429667FE"
          }
        ]
      },
      {
        "addr": "1429667f0",
        "instruction": "lea rcx, jpt_1429667FE",
        "refs": [
          {
            "addr": "0x1503b47dc",
            "name": "jpt_1429667FE"
          }
        ]
      },
      {
        "addr": "1429667f7",
        "instruction": "movsxd rdx, ds:(jpt_1429667FE - 1503B47DCh)[rcx+r14*4]",
        "refs": [
          {
            "addr": "0x1503b47dc",
            "name": "jpt_1429667FE"
          }
        ]
      },
      {
        "addr": "1429667fb",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "1429667fe",
        "instruction": "jmp rdx; switch jump",
        "comments": [
          "switch jump"
        ],
        "refs": [
          {
            "addr": "0x142966800",
            "name": "loc_142966800"
          },
          {
            "addr": "0x14296680e",
            "name": "loc_14296680E"
          },
          {
            "addr": "0x14296681c",
            "name": "loc_14296681C"
          },
          {
            "addr": "0x1429670f7",
            "name": "loc_1429670F7"
          },
          {
            "addr": "0x142967101",
            "name": "loc_142967101"
          },
          {
            "addr": "0x14296710b",
            "name": "loc_14296710B"
          },
          {
            "addr": "0x142967115",
            "name": "def_1429667FE"
          }
        ]
      },
      {
        "addr": "142966800",
        "instruction": "mov ecx, 2; jumptable 00000001429667FE case 0",
        "label": "loc_142966800",
        "comments": [
          "jumptable 00000001429667FE case 0"
        ]
      },
      {
        "addr": "142966805",
        "instruction": "jmp short loc_142966821",
        "refs": [
          {
            "addr": "0x142966821",
            "name": "loc_142966821"
          }
        ]
      },
      {
        "addr": "142966807",
        "instruction": "sub rax, [rbp+1C0h+var_F8]",
        "label": "loc_142966807"
      },
      {
        "addr": "14296680e",
        "instruction": "mov ecx, 4; jumptable 00000001429667FE cases 3,12",
        "label": "loc_14296680E",
        "comments": [
          "jumptable 00000001429667FE cases 3,12"
        ]
      },
      {
        "addr": "142966813",
        "instruction": "jmp short loc_142966821",
        "refs": [
          {
            "addr": "0x142966821",
            "name": "loc_142966821"
          }
        ]
      },
      {
        "addr": "142966815",
        "instruction": "sub rax, [rbp+1C0h+var_F8]",
        "label": "loc_142966815"
      },
      {
        "addr": "14296681c",
        "instruction": "mov ecx, 3; jumptable 00000001429667FE cases 7,11,13",
        "label": "loc_14296681C",
        "comments": [
          "jumptable 00000001429667FE cases 7,11,13"
        ]
      },
      {
        "addr": "142966821",
        "instruction": "mov r12, [rbp+1C0h+var_48]",
        "label": "loc_142966821"
      },
      {
        "addr": "142966828",
        "instruction": "lea r13, [rbp+1C0h+var_180]"
      },
      {
        "addr": "14296682c",
        "instruction": "mov dword ptr [rbp+1C0h+var_B0], ecx",
        "label": "loc_14296682C"
      },
      {
        "addr": "142966832",
        "instruction": "mov qword ptr [rbp+1C0h+var_B0+8], rax"
      },
      {
        "addr": "142966839",
        "instruction": "mov dword ptr [rbp+1C0h+var_50], 0"
      },
      {
        "addr": "142966843",
        "instruction": "mov rcx, [rbp+1C0h+Block]",
        "label": "loc_142966843"
      },
      {
        "addr": "14296684a",
        "instruction": "mov [rbp+1C0h+Block+8], rcx"
      },
      {
        "addr": "142966851",
        "instruction": "mov rdi, qword ptr [rbp+1C0h+var_68]"
      },
      {
        "addr": "142966858",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "14296685b",
        "instruction": "jz short loc_1429668C6",
        "refs": [
          {
            "addr": "0x1429668c6",
            "name": "loc_1429668C6"
          }
        ]
      },
      {
        "addr": "14296685d",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_68+8]"
      },
      {
        "addr": "142966864",
        "instruction": "cmp rdi, rsi"
      },
      {
        "addr": "142966867",
        "instruction": "jz short loc_142966888",
        "refs": [
          {
            "addr": "0x142966888",
            "name": "loc_142966888"
          }
        ]
      },
      {
        "addr": "142966869",
        "instruction": "nop dword ptr [rax+00000000h]"
      },
      {
        "addr": "142966870",
        "instruction": "mov rcx, rdi",
        "label": "loc_142966870"
      },
      {
        "addr": "142966873",
        "instruction": "call sub_1408BBBE0",
        "refs": [
          {
            "addr": "0x1408bbbe0",
            "name": "sub_1408BBBE0"
          }
        ]
      },
      {
        "addr": "142966878",
        "instruction": "add rdi, 40h ; '@'"
      },
      {
        "addr": "14296687c",
        "instruction": "cmp rdi, rsi"
      },
      {
        "addr": "14296687f",
        "instruction": "jnz short loc_142966870",
        "refs": [
          {
            "addr": "0x142966870",
            "name": "loc_142966870"
          }
        ]
      },
      {
        "addr": "142966881",
        "instruction": "mov rdi, qword ptr [rbp+1C0h+var_68]"
      },
      {
        "addr": "142966888",
        "instruction": "mov rdx, [rbp+1C0h+var_58]",
        "label": "loc_142966888"
      },
      {
        "addr": "14296688f",
        "instruction": "sub rdx, rdi"
      },
      {
        "addr": "142966892",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142966899",
        "instruction": "jb short loc_1429668B7",
        "refs": [
          {
            "addr": "0x1429668b7",
            "name": "loc_1429668B7"
          }
        ]
      },
      {
        "addr": "14296689b",
        "instruction": "mov rax, [rdi-8]"
      },
      {
        "addr": "14296689f",
        "instruction": "add rdi, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429668a3",
        "instruction": "sub rdi, rax"
      },
      {
        "addr": "1429668a6",
        "instruction": "cmp rdi, 20h ; ' '"
      },
      {
        "addr": "1429668aa",
        "instruction": "jnb loc_14296726A",
        "refs": [
          {
            "addr": "0x14296726a",
            "name": "loc_14296726A"
          }
        ]
      },
      {
        "addr": "1429668b0",
        "instruction": "or rdx, 27h"
      },
      {
        "addr": "1429668b4",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "1429668b7",
        "instruction": "mov rcx, rdi",
        "label": "loc_1429668B7"
      },
      {
        "addr": "1429668ba",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429668bf",
        "instruction": "mov rcx, [rbp+1C0h+Block]; Block",
        "comments": [
          "Block"
        ]
      },
      {
        "addr": "1429668c6",
        "instruction": "call cs:__imp_free",
        "label": "loc_1429668C6",
        "refs": [
          {
            "addr": "0x150cccbe8",
            "name": "__imp_free"
          }
        ]
      },
      {
        "addr": "1429668cc",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_E0+8]"
      },
      {
        "addr": "1429668d3",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429668d6",
        "instruction": "jz short loc_1429668E2",
        "refs": [
          {
            "addr": "0x1429668e2",
            "name": "loc_1429668E2"
          }
        ]
      },
      {
        "addr": "1429668d8",
        "instruction": "mov edx, 1"
      },
      {
        "addr": "1429668dd",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429668e2",
        "instruction": "cmp byte ptr [rbp+1C0h+var_50], 0",
        "label": "loc_1429668E2"
      },
      {
        "addr": "1429668e9",
        "instruction": "jz loc_142966A19",
        "refs": [
          {
            "addr": "0x142966a19",
            "name": "loc_142966A19"
          }
        ]
      },
      {
        "addr": "1429668ef",
        "instruction": "pxor xmm0, xmm0"
      },
      {
        "addr": "1429668f3",
        "instruction": "movdqa [rbp+1C0h+var_B0], xmm0"
      },
      {
        "addr": "1429668fb",
        "instruction": "movdqa [rbp+1C0h+var_C0], xmm0"
      },
      {
        "addr": "142966903",
        "instruction": "movdqa xmmword ptr [rbp+1C0h+Block], xmm0"
      },
      {
        "addr": "14296690b",
        "instruction": "movdqa [rbp+1C0h+var_E0], xmm0"
      },
      {
        "addr": "142966913",
        "instruction": "mov [rbp+1C0h+var_A0], 0"
      },
      {
        "addr": "14296691e",
        "instruction": "mov [rbp+1C0h+var_98], 400h"
      },
      {
        "addr": "142966929",
        "instruction": "mov [rbp+1C0h+var_90], 0"
      },
      {
        "addr": "142966933",
        "instruction": "mov [rbp+1C0h+var_88], 0"
      },
      {
        "addr": "14296693e",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142966945",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142966948",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14296694c",
        "instruction": "mov edx, 28h ; '('",
        "label": "loc_14296694C"
      },
      {
        "addr": "142966951",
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
        "addr": "142966957",
        "instruction": "nop"
      },
      {
        "addr": "142966958",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "14296695b",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14296695e",
        "instruction": "jz loc_14296725A",
        "refs": [
          {
            "addr": "0x14296725a",
            "name": "loc_14296725A"
          }
        ]
      },
      {
        "addr": "142966964",
        "instruction": "mov qword ptr [rdi], 0",
        "label": "loc_142966964"
      },
      {
        "addr": "14296696b",
        "instruction": "mov qword ptr [rdi+8], 10000h"
      },
      {
        "addr": "142966973",
        "instruction": "pxor xmm0, xmm0"
      },
      {
        "addr": "142966977",
        "instruction": "movdqu xmmword ptr [rdi+10h], xmm0"
      },
      {
        "addr": "14296697c",
        "instruction": "mov qword ptr [rdi+20h], 0"
      },
      {
        "addr": "142966984",
        "instruction": "mov [rbp+1C0h+Block], rdi"
      },
      {
        "addr": "14296698b",
        "instruction": "mov [rbp+1C0h+Block+8], rdi"
      },
      {
        "addr": "142966992",
        "instruction": "mov rbx, [rbp+1C0h+var_1E8]"
      },
      {
        "addr": "142966996",
        "instruction": "mov rdi, [rbp+1C0h+var_1D8]"
      },
      {
        "addr": "14296699a",
        "instruction": "mov r15, [rbp+1C0h+var_1D0]"
      },
      {
        "addr": "14296699e",
        "instruction": "cmp r15, 10h"
      },
      {
        "addr": "1429669a2",
        "instruction": "lea r14, [rbp+1C0h+var_1E8]"
      },
      {
        "addr": "1429669a6",
        "instruction": "mov rsi, r14"
      },
      {
        "addr": "1429669a9",
        "instruction": "cmovnb rsi, rbx"
      },
      {
        "addr": "1429669ad",
        "instruction": "cmp rdi, 8000001h"
      },
      {
        "addr": "1429669b4",
        "instruction": "jb loc_142966D30",
        "refs": [
          {
            "addr": "0x142966d30",
            "name": "loc_142966D30"
          }
        ]
      },
      {
        "addr": "1429669ba",
        "instruction": "movdqa [rbp+1C0h+var_E0], xmm0"
      },
      {
        "addr": "1429669c2",
        "instruction": "call sub_142965470",
        "label": "loc_1429669C2",
        "refs": [
          {
            "addr": "0x142965470",
            "name": "sub_142965470"
          }
        ]
      },
      {
        "addr": "1429669c7",
        "instruction": "nop"
      },
      {
        "addr": "1429669c8",
        "instruction": "test al, al"
      },
      {
        "addr": "1429669ca",
        "instruction": "jnz short loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "1429669cc",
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
        "addr": "1429669d3",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rax"
      },
      {
        "addr": "1429669da",
        "instruction": "mov dword ptr [rbp+1C0h+var_80+8], 5B2h"
      },
      {
        "addr": "1429669e4",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "1429669eb",
        "instruction": "lea r8, aIdentityAIdent; \"[Identity] a=identity payload is not a \"...",
        "refs": [
          {
            "addr": "0x15081abe0",
            "name": "aIdentityAIdent",
            "string": "[Identity] a=identity payload is not a JSON object"
          }
        ]
      },
      {
        "addr": "1429669f2",
        "instruction": "lea rdx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "1429669f9",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "1429669fe",
        "instruction": "nop"
      },
      {
        "addr": "1429669ff",
        "instruction": "xor ebx, ebx",
        "label": "loc_1429669FF"
      },
      {
        "addr": "142966a01",
        "instruction": "lea rcx, [rbp+1C0h+var_E0]",
        "label": "loc_142966A01"
      },
      {
        "addr": "142966a08",
        "instruction": "call sub_1409DA440",
        "refs": [
          {
            "addr": "0x1409da440",
            "name": "sub_1409DA440"
          }
        ]
      },
      {
        "addr": "142966a0d",
        "instruction": "cmp [rbp+1C0h+var_1C8], 1"
      },
      {
        "addr": "142966a11",
        "instruction": "jnz loc_142966A9D",
        "refs": [
          {
            "addr": "0x142966a9d",
            "name": "loc_142966A9D"
          }
        ]
      },
      {
        "addr": "142966a17",
        "instruction": "jmp short loc_142966A5E",
        "refs": [
          {
            "addr": "0x142966a5e",
            "name": "loc_142966A5E"
          }
        ]
      },
      {
        "addr": "142966a19",
        "instruction": "call sub_142965470",
        "label": "loc_142966A19",
        "refs": [
          {
            "addr": "0x142965470",
            "name": "sub_142965470"
          }
        ]
      },
      {
        "addr": "142966a1e",
        "instruction": "nop"
      },
      {
        "addr": "142966a1f",
        "instruction": "test al, al"
      },
      {
        "addr": "142966a21",
        "instruction": "jnz short loc_142966A56",
        "refs": [
          {
            "addr": "0x142966a56",
            "name": "loc_142966A56"
          }
        ]
      },
      {
        "addr": "142966a23",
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
        "addr": "142966a2a",
        "instruction": "mov qword ptr [rbp+1C0h+var_E0], rax"
      },
      {
        "addr": "142966a31",
        "instruction": "mov dword ptr [rbp+1C0h+var_E0+8], 55Ah"
      },
      {
        "addr": "142966a3b",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "142966a42",
        "instruction": "lea r8, aIdentityAIdent_0; \"[Identity] a=identity payload is invali\"...",
        "refs": [
          {
            "addr": "0x15081ca84",
            "name": "aIdentityAIdent_0",
            "string": "[Identity] a=identity payload is invalid JSON, is not an object, exceeds the nesting limit, or contains duplicate keys"
          }
        ]
      },
      {
        "addr": "142966a49",
        "instruction": "lea rdx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966a50",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "142966a55",
        "instruction": "nop"
      },
      {
        "addr": "142966a56",
        "instruction": "xor ebx, ebx",
        "label": "loc_142966A56"
      },
      {
        "addr": "142966a58",
        "instruction": "cmp [rbp+1C0h+var_1C8], 1"
      },
      {
        "addr": "142966a5c",
        "instruction": "jnz short loc_142966A9D",
        "refs": [
          {
            "addr": "0x142966a9d",
            "name": "loc_142966A9D"
          }
        ]
      },
      {
        "addr": "142966a5e",
        "instruction": "mov rax, [rbp+1C0h+var_1D0]",
        "label": "loc_142966A5E"
      },
      {
        "addr": "142966a62",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142966a66",
        "instruction": "jb short loc_142966A9D",
        "refs": [
          {
            "addr": "0x142966a9d",
            "name": "loc_142966A9D"
          }
        ]
      },
      {
        "addr": "142966a68",
        "instruction": "mov rcx, [rbp+1C0h+var_1E8]"
      },
      {
        "addr": "142966a6c",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142966a70",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142966a77",
        "instruction": "jb short loc_142966A98",
        "refs": [
          {
            "addr": "0x142966a98",
            "name": "loc_142966A98"
          }
        ]
      },
      {
        "addr": "142966a79",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142966a7d",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142966a81",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142966a84",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142966a88",
        "instruction": "jnb loc_14296726A",
        "refs": [
          {
            "addr": "0x14296726a",
            "name": "loc_14296726A"
          }
        ]
      },
      {
        "addr": "142966a8e",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142966a92",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142966a95",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142966a98",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142966A98",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142966a9d",
        "instruction": "cmp [rbp+1C0h+var_120], 1",
        "label": "loc_142966A9D"
      },
      {
        "addr": "142966aa4",
        "instruction": "jnz short loc_142966AEB",
        "refs": [
          {
            "addr": "0x142966aeb",
            "name": "loc_142966AEB"
          }
        ]
      },
      {
        "addr": "142966aa6",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_130+8]"
      },
      {
        "addr": "142966aad",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142966ab1",
        "instruction": "jb short loc_142966AEB",
        "refs": [
          {
            "addr": "0x142966aeb",
            "name": "loc_142966AEB"
          }
        ]
      },
      {
        "addr": "142966ab3",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_140]"
      },
      {
        "addr": "142966aba",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142966abe",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142966ac5",
        "instruction": "jb short loc_142966AE6",
        "refs": [
          {
            "addr": "0x142966ae6",
            "name": "loc_142966AE6"
          }
        ]
      },
      {
        "addr": "142966ac7",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142966acb",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142966acf",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142966ad2",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142966ad6",
        "instruction": "jnb loc_14296726A",
        "refs": [
          {
            "addr": "0x14296726a",
            "name": "loc_14296726A"
          }
        ]
      },
      {
        "addr": "142966adc",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142966ae0",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142966ae3",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142966ae6",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142966AE6",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142966aeb",
        "instruction": "test bl, bl",
        "label": "loc_142966AEB"
      },
      {
        "addr": "142966aed",
        "instruction": "jz loc_142966C78",
        "refs": [
          {
            "addr": "0x142966c78",
            "name": "loc_142966C78"
          }
        ]
      },
      {
        "addr": "142966af3",
        "instruction": "lea rdi, [rbp+1C0h+var_E0]",
        "label": "loc_142966AF3"
      },
      {
        "addr": "142966afa",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142966afd",
        "instruction": "mov rdx, [rbp+1C0h+var_1F0]"
      },
      {
        "addr": "142966b01",
        "instruction": "call sub_142965480",
        "refs": [
          {
            "addr": "0x142965480",
            "name": "sub_142965480"
          }
        ]
      },
      {
        "addr": "142966b06",
        "instruction": "nop"
      },
      {
        "addr": "142966b07",
        "instruction": "cmp [rbp+1C0h+Block], 12h"
      },
      {
        "addr": "142966b0f",
        "instruction": "jnz short loc_142966B51",
        "refs": [
          {
            "addr": "0x142966b51",
            "name": "loc_142966B51"
          }
        ]
      },
      {
        "addr": "142966b11",
        "instruction": "cmp [rbp+1C0h+Block+8], 10h"
      },
      {
        "addr": "142966b19",
        "instruction": "jb short loc_142966B22",
        "refs": [
          {
            "addr": "0x142966b22",
            "name": "loc_142966B22"
          }
        ]
      },
      {
        "addr": "142966b1b",
        "instruction": "mov rdi, qword ptr [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966b22",
        "instruction": "movdqu xmm0, xmmword ptr [rdi]",
        "label": "loc_142966B22"
      },
      {
        "addr": "142966b26",
        "instruction": "movzx eax, word ptr [rdi+10h]"
      },
      {
        "addr": "142966b2a",
        "instruction": "movd xmm1, eax"
      },
      {
        "addr": "142966b2e",
        "instruction": "pcmpeqb xmm0, cs:xmmword_1503B2CB0",
        "refs": [
          {
            "addr": "0x1503b2cb0",
            "name": "xmmword_1503B2CB0"
          }
        ]
      },
      {
        "addr": "142966b36",
        "instruction": "pcmpeqb xmm1, cs:xmmword_1503B2CC0",
        "refs": [
          {
            "addr": "0x1503b2cc0",
            "name": "xmmword_1503B2CC0"
          }
        ]
      },
      {
        "addr": "142966b3e",
        "instruction": "pand xmm1, xmm0"
      },
      {
        "addr": "142966b42",
        "instruction": "pmovmskb eax, xmm1"
      },
      {
        "addr": "142966b46",
        "instruction": "cmp eax, 0FFFFh"
      },
      {
        "addr": "142966b4b",
        "instruction": "jz loc_142966CA0",
        "refs": [
          {
            "addr": "0x142966ca0",
            "name": "loc_142966CA0"
          }
        ]
      },
      {
        "addr": "142966b51",
        "instruction": "mov rax, [rbp+1C0h+var_148]",
        "label": "loc_142966B51"
      },
      {
        "addr": "142966b55",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142966b59",
        "instruction": "jb short loc_142966B90",
        "refs": [
          {
            "addr": "0x142966b90",
            "name": "loc_142966B90"
          }
        ]
      },
      {
        "addr": "142966b5b",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_160]"
      },
      {
        "addr": "142966b5f",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142966b63",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142966b6a",
        "instruction": "jb short loc_142966B8B",
        "refs": [
          {
            "addr": "0x142966b8b",
            "name": "loc_142966B8B"
          }
        ]
      },
      {
        "addr": "142966b6c",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142966b70",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142966b74",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142966b77",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142966b7b",
        "instruction": "jnb loc_14296726A",
        "refs": [
          {
            "addr": "0x14296726a",
            "name": "loc_14296726A"
          }
        ]
      },
      {
        "addr": "142966b81",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142966b85",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142966b88",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142966b8b",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142966B8B",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142966b90",
        "instruction": "lea rax, [rbp+1C0h+var_160]",
        "label": "loc_142966B90"
      },
      {
        "addr": "142966b94",
        "instruction": "movups xmm0, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966b9b",
        "instruction": "movups xmm1, xmmword ptr [rbp+1C0h+Block]"
      },
      {
        "addr": "142966ba2",
        "instruction": "movups xmmword ptr [rax+10h], xmm1"
      },
      {
        "addr": "142966ba6",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "142966ba9",
        "instruction": "mov [rbp+1C0h+Block], 0"
      },
      {
        "addr": "142966bb4",
        "instruction": "mov [rbp+1C0h+Block+8], 0Fh"
      },
      {
        "addr": "142966bbf",
        "instruction": "mov byte ptr [rbp+1C0h+var_E0], 0"
      },
      {
        "addr": "142966bc6",
        "instruction": "movaps xmm0, [rbp+1C0h+var_1C0]"
      },
      {
        "addr": "142966bca",
        "instruction": "movaps xmm1, [rbp+1C0h+var_1B0]"
      },
      {
        "addr": "142966bce",
        "instruction": "movups xmmword ptr [r12+10h], xmm1"
      },
      {
        "addr": "142966bd4",
        "instruction": "movups xmmword ptr [r12], xmm0"
      },
      {
        "addr": "142966bd9",
        "instruction": "mov qword ptr [rbp+1C0h+var_1B0], 0"
      },
      {
        "addr": "142966be1",
        "instruction": "mov qword ptr [rbp+1C0h+var_1B0+8], 0Fh"
      },
      {
        "addr": "142966be9",
        "instruction": "mov byte ptr [rbp+1C0h+var_1C0], 0"
      },
      {
        "addr": "142966bed",
        "instruction": "lea rcx, [rbp+1C0h+var_1A0]"
      },
      {
        "addr": "142966bf1",
        "instruction": "movups xmm0, xmmword ptr [rcx]"
      },
      {
        "addr": "142966bf4",
        "instruction": "movups xmm1, xmmword ptr [rcx+10h]"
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
    "next": 720
  }
}
```
