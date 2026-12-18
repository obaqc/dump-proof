# IDA assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64. Inspect cursor for completeness.

```json
{
  "addr": "0x140E014E0",
  "asm": {
    "name": "sub_140E014E0",
    "start_ea": "0x140e014e0",
    "segment": ".text",
    "lines": [
      {
        "addr": "140e014e0",
        "instruction": "push rbp",
        "label": "sub_140E014E0"
      },
      {
        "addr": "140e014e1",
        "instruction": "push rsi"
      },
      {
        "addr": "140e014e2",
        "instruction": "push rdi"
      },
      {
        "addr": "140e014e3",
        "instruction": "sub rsp, 150h"
      },
      {
        "addr": "140e014ea",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "140e014f2",
        "instruction": "mov [rbp+0E0h+var_18], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "140e014fd",
        "instruction": "mov rdi, rcx"
      },
      {
        "addr": "140e01500",
        "instruction": "mov rax, [rdx+10h]"
      },
      {
        "addr": "140e01504",
        "instruction": "cmp qword ptr [rdx+18h], 10h"
      },
      {
        "addr": "140e01509",
        "instruction": "jb short loc_140E0150E",
        "refs": [
          {
            "addr": "0x140e0150e",
            "name": "loc_140E0150E"
          }
        ]
      },
      {
        "addr": "140e0150b",
        "instruction": "mov rdx, [rdx]"
      },
      {
        "addr": "140e0150e",
        "instruction": "lea rcx, off_150310330",
        "label": "loc_140E0150E",
        "refs": [
          {
            "addr": "0x150310330",
            "name": "off_150310330"
          }
        ]
      },
      {
        "addr": "140e01515",
        "instruction": "mov [rbp+0E0h+var_B0], rcx"
      },
      {
        "addr": "140e01519",
        "instruction": "mov [rbp+0E0h+var_A8], 0"
      },
      {
        "addr": "140e01521",
        "instruction": "mov [rbp+0E0h+var_A0], rdx"
      },
      {
        "addr": "140e01525",
        "instruction": "mov [rbp+0E0h+var_98], rax"
      },
      {
        "addr": "140e01529",
        "instruction": "lea rcx, [rbp+0E0h+var_B0]"
      },
      {
        "addr": "140e0152d",
        "instruction": "lea rsi, [rbp+0E0h+var_70]"
      },
      {
        "addr": "140e01531",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "140e01534",
        "instruction": "call sub_1410332A0",
        "refs": [
          {
            "addr": "0x1410332a0",
            "name": "sub_1410332A0"
          }
        ]
      },
      {
        "addr": "140e01539",
        "instruction": "nop"
      },
      {
        "addr": "140e0153a",
        "instruction": "lea rcx, [rbp+0E0h+var_30]",
        "label": "loc_140E0153A"
      },
      {
        "addr": "140e01541",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "140e01543",
        "instruction": "call sub_140001000",
        "refs": [
          {
            "addr": "0x140001000",
            "name": "sub_140001000"
          }
        ]
      },
      {
        "addr": "140e01548",
        "instruction": "nop"
      },
      {
        "addr": "140e01549",
        "instruction": "mov rax, [rbp+0E0h+var_60]"
      },
      {
        "addr": "140e01550",
        "instruction": "cmp [rbp+0E0h+var_58], 10h"
      },
      {
        "addr": "140e01558",
        "instruction": "jb short loc_140E0155E",
        "refs": [
          {
            "addr": "0x140e0155e",
            "name": "loc_140E0155E"
          }
        ]
      },
      {
        "addr": "140e0155a",
        "instruction": "mov rsi, [rbp+0E0h+var_70]"
      },
      {
        "addr": "140e0155e",
        "instruction": "mov [rbp+0E0h+var_90], rsi",
        "label": "loc_140E0155E"
      },
      {
        "addr": "140e01562",
        "instruction": "mov [rbp+0E0h+var_88], rax"
      },
      {
        "addr": "140e01566",
        "instruction": "lea rcx, [rbp+0E0h+var_90]",
        "label": "loc_140E01566"
      },
      {
        "addr": "140e0156a",
        "instruction": "lea rdx, [rbp+0E0h+var_30]"
      },
      {
        "addr": "140e01571",
        "instruction": "call sub_140E01850",
        "refs": [
          {
            "addr": "0x140e01850",
            "name": "sub_140E01850"
          }
        ]
      },
      {
        "addr": "140e01576",
        "instruction": "nop"
      },
      {
        "addr": "140e01577",
        "instruction": "test al, al"
      },
      {
        "addr": "140e01579",
        "instruction": "jnz short loc_140E015A3",
        "refs": [
          {
            "addr": "0x140e015a3",
            "name": "loc_140E015A3"
          }
        ]
      },
      {
        "addr": "140e0157b",
        "instruction": "lea rcx, [rbp+0E0h+var_138]"
      },
      {
        "addr": "140e0157f",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "140e01581",
        "instruction": "call sub_140001000",
        "refs": [
          {
            "addr": "0x140001000",
            "name": "sub_140001000"
          }
        ]
      },
      {
        "addr": "140e01586",
        "instruction": "nop"
      },
      {
        "addr": "140e01587",
        "instruction": "lea rcx, [rbp+0E0h+var_30]"
      },
      {
        "addr": "140e0158e",
        "instruction": "lea rsi, [rbp+0E0h+var_138]"
      },
      {
        "addr": "140e01592",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "140e01595",
        "instruction": "call sub_1400019B0",
        "refs": [
          {
            "addr": "0x1400019b0",
            "name": "sub_1400019B0"
          }
        ]
      },
      {
        "addr": "140e0159a",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "140e0159d",
        "instruction": "call sub_1400010E0",
        "refs": [
          {
            "addr": "0x1400010e0",
            "name": "sub_1400010E0"
          }
        ]
      },
      {
        "addr": "140e015a2",
        "instruction": "nop"
      },
      {
        "addr": "140e015a3",
        "instruction": "lea rcx, [rbp+0E0h+var_B0]",
        "label": "loc_140E015A3"
      },
      {
        "addr": "140e015a7",
        "instruction": "lea rsi, [rbp+0E0h+var_50]"
      },
      {
        "addr": "140e015ae",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "140e015b1",
        "instruction": "call sub_1410332A0",
        "refs": [
          {
            "addr": "0x1410332a0",
            "name": "sub_1410332A0"
          }
        ]
      },
      {
        "addr": "140e015b6",
        "instruction": "nop"
      },
      {
        "addr": "140e015b7",
        "instruction": "mov rax, [rbp+0E0h+var_40]"
      },
      {
        "addr": "140e015be",
        "instruction": "cmp [rbp+0E0h+var_38], 10h"
      },
      {
        "addr": "140e015c6",
        "instruction": "jb short loc_140E015CF",
        "refs": [
          {
            "addr": "0x140e015cf",
            "name": "loc_140E015CF"
          }
        ]
      },
      {
        "addr": "140e015c8",
        "instruction": "mov rsi, [rbp+0E0h+var_50]"
      },
      {
        "addr": "140e015cf",
        "instruction": "mov [rbp+0E0h+var_80], rsi",
        "label": "loc_140E015CF"
      },
      {
        "addr": "140e015d3",
        "instruction": "mov [rbp+0E0h+var_78], rax"
      },
      {
        "addr": "140e015d7",
        "instruction": "lea rcx, [rbp+0E0h+var_138]",
        "label": "loc_140E015D7"
      },
      {
        "addr": "140e015db",
        "instruction": "lea rdx, [rbp+0E0h+var_80]"
      },
      {
        "addr": "140e015df",
        "instruction": "mov r8d, 0A00000h"
      },
      {
        "addr": "140e015e5",
        "instruction": "call sub_146316450",
        "refs": [
          {
            "addr": "0x146316450",
            "name": "sub_146316450"
          }
        ]
      },
      {
        "addr": "140e015ea",
        "instruction": "nop"
      },
      {
        "addr": "140e015eb",
        "instruction": "mov byte ptr [rdi+80h], 0"
      },
      {
        "addr": "140e015f2",
        "instruction": "cmp [rbp+0E0h+var_B8], 1"
      },
      {
        "addr": "140e015f6",
        "instruction": "jnz loc_140E01688",
        "refs": [
          {
            "addr": "0x140e01688",
            "name": "loc_140E01688"
          }
        ]
      },
      {
        "addr": "140e015fc",
        "instruction": "movups xmm0, [rbp+0E0h+var_138]"
      },
      {
        "addr": "140e01600",
        "instruction": "movups xmm1, [rbp+0E0h+var_128]"
      },
      {
        "addr": "140e01604",
        "instruction": "movups xmmword ptr [rdi+10h], xmm1"
      },
      {
        "addr": "140e01608",
        "instruction": "movups xmmword ptr [rdi], xmm0"
      },
      {
        "addr": "140e0160b",
        "instruction": "mov qword ptr [rbp+0E0h+var_128], 0"
      },
      {
        "addr": "140e01613",
        "instruction": "mov qword ptr [rbp+0E0h+var_128+8], 0Fh"
      },
      {
        "addr": "140e0161b",
        "instruction": "mov byte ptr [rbp+0E0h+var_138], 0"
      },
      {
        "addr": "140e0161f",
        "instruction": "lea rcx, [rdi+20h]"
      },
      {
        "addr": "140e01623",
        "instruction": "lea rdx, [rbp+0E0h+var_118]"
      },
      {
        "addr": "140e01627",
        "instruction": "call sub_140001920",
        "refs": [
          {
            "addr": "0x140001920",
            "name": "sub_140001920"
          }
        ]
      },
      {
        "addr": "140e0162c",
        "instruction": "movups xmm0, [rbp+0E0h+var_108]"
      },
      {
        "addr": "140e01630",
        "instruction": "movups xmm1, [rbp+0E0h+var_F8]"
      },
      {
        "addr": "140e01634",
        "instruction": "movups xmmword ptr [rdi+40h], xmm1"
      },
      {
        "addr": "140e01638",
        "instruction": "movups xmmword ptr [rdi+30h], xmm0"
      },
      {
        "addr": "140e0163c",
        "instruction": "mov qword ptr [rbp+0E0h+var_F8], 0"
      },
      {
        "addr": "140e01644",
        "instruction": "mov qword ptr [rbp+0E0h+var_F8+8], 0Fh"
      },
      {
        "addr": "140e0164c",
        "instruction": "mov byte ptr [rbp+0E0h+var_108], 0"
      },
      {
        "addr": "140e01650",
        "instruction": "lea rcx, [rdi+50h]"
      },
      {
        "addr": "140e01654",
        "instruction": "lea rdx, [rbp+0E0h+var_E8]"
      },
      {
        "addr": "140e01658",
        "instruction": "call sub_140001920",
        "refs": [
          {
            "addr": "0x140001920",
            "name": "sub_140001920"
          }
        ]
      },
      {
        "addr": "140e0165d",
        "instruction": "movups xmm0, [rbp+0E0h+var_D8]"
      },
      {
        "addr": "140e01661",
        "instruction": "movups xmm1, [rbp+0E0h+var_C8]"
      },
      {
        "addr": "140e01665",
        "instruction": "movups xmmword ptr [rdi+70h], xmm1"
      },
      {
        "addr": "140e01669",
        "instruction": "movups xmmword ptr [rdi+60h], xmm0"
      },
      {
        "addr": "140e0166d",
        "instruction": "mov qword ptr [rbp+0E0h+var_C8], 0"
      },
      {
        "addr": "140e01675",
        "instruction": "mov qword ptr [rbp+0E0h+var_C8+8], 0Fh"
      },
      {
        "addr": "140e0167d",
        "instruction": "mov byte ptr [rbp+0E0h+var_D8], 0"
      },
      {
        "addr": "140e01681",
        "instruction": "mov byte ptr [rdi+80h], 1"
      },
      {
        "addr": "140e01688",
        "instruction": "mov [rbp+0E0h+var_20], rdi",
        "label": "loc_140E01688"
      },
      {
        "addr": "140e0168f",
        "instruction": "lea rcx, [rdi+88h]"
      },
      {
        "addr": "140e01696",
        "instruction": "lea rdx, [rbp+0E0h+var_30]",
        "label": "loc_140E01696"
      },
      {
        "addr": "140e0169d",
        "instruction": "call sub_140001710",
        "refs": [
          {
            "addr": "0x140001710",
            "name": "sub_140001710"
          }
        ]
      },
      {
        "addr": "140e016a2",
        "instruction": "nop"
      },
      {
        "addr": "140e016a3",
        "instruction": "cmp [rbp+0E0h+var_B8], 1",
        "label": "loc_140E016A3"
      },
      {
        "addr": "140e016a7",
        "instruction": "jnz short loc_140E016B2",
        "refs": [
          {
            "addr": "0x140e016b2",
            "name": "loc_140E016B2"
          }
        ]
      },
      {
        "addr": "140e016a9",
        "instruction": "lea rcx, [rbp+0E0h+var_138]"
      },
      {
        "addr": "140e016ad",
        "instruction": "call sub_140E48E90",
        "refs": [
          {
            "addr": "0x140e48e90",
            "name": "sub_140E48E90"
          }
        ]
      },
      {
        "addr": "140e016b2",
        "instruction": "mov rax, [rbp+0E0h+var_38]",
        "label": "loc_140E016B2"
      },
      {
        "addr": "140e016b9",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "140e016bd",
        "instruction": "mov rsi, [rbp+0E0h+var_20]"
      },
      {
        "addr": "140e016c4",
        "instruction": "jb short loc_140E016FA",
        "refs": [
          {
            "addr": "0x140e016fa",
            "name": "loc_140E016FA"
          }
        ]
      },
      {
        "addr": "140e016c6",
        "instruction": "mov rcx, [rbp+0E0h+var_50]"
      },
      {
        "addr": "140e016cd",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "140e016d1",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "140e016d8",
        "instruction": "jb short loc_140E016F5",
        "refs": [
          {
            "addr": "0x140e016f5",
            "name": "loc_140E016F5"
          }
        ]
      },
      {
        "addr": "140e016da",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "140e016de",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "140e016e2",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "140e016e5",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "140e016e9",
        "instruction": "jnb short loc_140E01752",
        "refs": [
          {
            "addr": "0x140e01752",
            "name": "loc_140E01752"
          }
        ]
      },
      {
        "addr": "140e016eb",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "140e016ef",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "140e016f2",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "140e016f5",
        "instruction": "call sub_1500BAE10",
        "label": "loc_140E016F5",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "140e016fa",
        "instruction": "lea rcx, [rbp+0E0h+var_30]",
        "label": "loc_140E016FA"
      },
      {
        "addr": "140e01701",
        "instruction": "call sub_1400010E0",
        "refs": [
          {
            "addr": "0x1400010e0",
            "name": "sub_1400010E0"
          }
        ]
      },
      {
        "addr": "140e01706",
        "instruction": "mov rax, [rbp+0E0h+var_58]"
      },
      {
        "addr": "140e0170d",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "140e01711",
        "instruction": "jb short loc_140E01744",
        "refs": [
          {
            "addr": "0x140e01744",
            "name": "loc_140E01744"
          }
        ]
      },
      {
        "addr": "140e01713",
        "instruction": "mov rcx, [rbp+0E0h+var_70]"
      },
      {
        "addr": "140e01717",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "140e0171b",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "140e01722",
        "instruction": "jb short loc_140E0173F",
        "refs": [
          {
            "addr": "0x140e0173f",
            "name": "loc_140E0173F"
          }
        ]
      },
      {
        "addr": "140e01724",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "140e01728",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "140e0172c",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "140e0172f",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "140e01733",
        "instruction": "jnb short loc_140E01752",
        "refs": [
          {
            "addr": "0x140e01752",
            "name": "loc_140E01752"
          }
        ]
      },
      {
        "addr": "140e01735",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "140e01739",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "140e0173c",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "140e0173f",
        "instruction": "call sub_1500BAE10",
        "label": "loc_140E0173F",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "140e01744",
        "instruction": "mov rax, rsi",
        "label": "loc_140E01744"
      },
      {
        "addr": "140e01747",
        "instruction": "add rsp, 150h"
      },
      {
        "addr": "140e0174e",
        "instruction": "pop rdi"
      },
      {
        "addr": "140e0174f",
        "instruction": "pop rsi"
      },
      {
        "addr": "140e01750",
        "instruction": "pop rbp"
      },
      {
        "addr": "140e01751",
        "instruction": "retn"
      },
      {
        "addr": "140e01752",
        "instruction": "mov [rsp+160h+Reserved], 0; Reserved",
        "label": "loc_140E01752",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "140e0175b",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "140e0175d",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "140e0175f",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "140e01762",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "140e01765",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "140e01770",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_140E01770"
      },
      {
        "addr": "140e01775",
        "instruction": "push rbp"
      },
      {
        "addr": "140e01776",
        "instruction": "push rsi"
      },
      {
        "addr": "140e01777",
        "instruction": "push rdi"
      },
      {
        "addr": "140e01778",
        "instruction": "sub rsp, 30h"
      },
      {
        "addr": "140e0177c",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "140e01783",
        "instruction": "mov rax, [rbp+0E0h+var_20]"
      },
      {
        "addr": "140e0178a",
        "instruction": "cmp byte ptr [rax+80h], 1"
      },
      {
        "addr": "140e01791",
        "instruction": "jnz short loc_140E0179F",
        "refs": [
          {
            "addr": "0x140e0179f",
            "name": "loc_140E0179F"
          }
        ]
      },
      {
        "addr": "140e01793",
        "instruction": "mov rcx, [rbp+0E0h+var_20]"
      },
      {
        "addr": "140e0179a",
        "instruction": "call sub_140E48E90",
        "refs": [
          {
            "addr": "0x140e48e90",
            "name": "sub_140E48E90"
          }
        ]
      },
      {
        "addr": "140e0179f",
        "instruction": "cmp [rbp+0E0h+var_B8], 1",
        "label": "loc_140E0179F"
      },
      {
        "addr": "140e017a3",
        "instruction": "jnz short loc_140E017AF",
        "refs": [
          {
            "addr": "0x140e017af",
            "name": "loc_140E017AF"
          }
        ]
      },
      {
        "addr": "140e017a5",
        "instruction": "lea rcx, [rbp+0E0h+var_138]"
      },
      {
        "addr": "140e017a9",
        "instruction": "call sub_140E48E90",
        "refs": [
          {
            "addr": "0x140e48e90",
            "name": "sub_140E48E90"
          }
        ]
      },
      {
        "addr": "140e017ae",
        "instruction": "nop"
      },
      {
        "addr": "140e017af",
        "instruction": "add rsp, 30h",
        "label": "loc_140E017AF"
      },
      {
        "addr": "140e017b3",
        "instruction": "pop rdi"
      },
      {
        "addr": "140e017b4",
        "instruction": "pop rsi"
      },
      {
        "addr": "140e017b5",
        "instruction": "pop rbp"
      },
      {
        "addr": "140e017b6",
        "instruction": "retn"
      },
      {
        "addr": "140e017c0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_140E017C0"
      },
      {
        "addr": "140e017c5",
        "instruction": "push rbp"
      },
      {
        "addr": "140e017c6",
        "instruction": "push rsi"
      },
      {
        "addr": "140e017c7",
        "instruction": "push rdi"
      },
      {
        "addr": "140e017c8",
        "instruction": "sub rsp, 30h"
      },
      {
        "addr": "140e017cc",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "140e017d3",
        "instruction": "lea rcx, [rbp+0E0h+var_50]"
      },
      {
        "addr": "140e017da",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "140e017df",
        "instruction": "nop"
      },
      {
        "addr": "140e017e0",
        "instruction": "add rsp, 30h"
      },
      {
        "addr": "140e017e4",
        "instruction": "pop rdi"
      },
      {
        "addr": "140e017e5",
        "instruction": "pop rsi"
      },
      {
        "addr": "140e017e6",
        "instruction": "pop rbp"
      },
      {
        "addr": "140e017e7",
        "instruction": "retn"
      },
      {
        "addr": "140e017f0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_140E017F0"
      },
      {
        "addr": "140e017f5",
        "instruction": "push rbp"
      },
      {
        "addr": "140e017f6",
        "instruction": "push rsi"
      },
      {
        "addr": "140e017f7",
        "instruction": "push rdi"
      },
      {
        "addr": "140e017f8",
        "instruction": "sub rsp, 30h"
      },
      {
        "addr": "140e017fc",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "140e01803",
        "instruction": "lea rcx, [rbp+0E0h+var_30]"
      },
      {
        "addr": "140e0180a",
        "instruction": "call sub_1400010E0",
        "refs": [
          {
            "addr": "0x1400010e0",
            "name": "sub_1400010E0"
          }
        ]
      },
      {
        "addr": "140e0180f",
        "instruction": "nop"
      },
      {
        "addr": "140e01810",
        "instruction": "add rsp, 30h"
      },
      {
        "addr": "140e01814",
        "instruction": "pop rdi"
      },
      {
        "addr": "140e01815",
        "instruction": "pop rsi"
      },
      {
        "addr": "140e01816",
        "instruction": "pop rbp"
      },
      {
        "addr": "140e01817",
        "instruction": "retn"
      },
      {
        "addr": "140e01820",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_140E01820"
      },
      {
        "addr": "140e01825",
        "instruction": "push rbp"
      },
      {
        "addr": "140e01826",
        "instruction": "push rsi"
      },
      {
        "addr": "140e01827",
        "instruction": "push rdi"
      },
      {
        "addr": "140e01828",
        "instruction": "sub rsp, 30h"
      },
      {
        "addr": "140e0182c",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "140e01833",
        "instruction": "lea rcx, [rbp+0E0h+var_70]"
      },
      {
        "addr": "140e01837",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "140e0183c",
        "instruction": "nop"
      },
      {
        "addr": "140e0183d",
        "instruction": "add rsp, 30h"
      },
      {
        "addr": "140e01841",
        "instruction": "pop rdi"
      },
      {
        "addr": "140e01842",
        "instruction": "pop rsi"
      },
      {
        "addr": "140e01843",
        "instruction": "pop rbp"
      },
      {
        "addr": "140e01844",
        "instruction": "retn"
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
        "name": "var_138",
        "offset": "0x28",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x38",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_118",
        "offset": "0x48",
        "size": "0x10",
        "type": "_BYTE[16]"
      },
      {
        "name": "var_108",
        "offset": "0x58",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x68",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x78",
        "size": "0x10",
        "type": "_BYTE[16]"
      },
      {
        "name": "var_D8",
        "offset": "0x88",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x98",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0xa8",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_B0",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A8",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A0",
        "offset": "0xc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0xe0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0xe8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x100",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x108",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_38",
        "offset": "0x128",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_30",
        "offset": "0x130",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_20",
        "offset": "0x140",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_18",
        "offset": "0x148",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x160",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x168",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x178",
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
      }
    ]
  },
  "instruction_count": 214,
  "total_instructions": null,
  "cursor": {
    "done": true
  }
}
```
