# NetherNet assembly 0x142974550 offset 720

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x142974550",
  "asm": {
    "name": "sub_142974550",
    "start_ea": "0x142974550",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429752cc",
        "instruction": "cmp byte ptr [rax+0C60h], 1"
      },
      {
        "addr": "1429752d3",
        "instruction": "jnz loc_142975BBE",
        "refs": [
          {
            "addr": "0x142975bbe",
            "name": "loc_142975BBE"
          }
        ]
      },
      {
        "addr": "1429752d9",
        "instruction": "mov r13, cs:qword_1539AF3E0",
        "refs": [
          {
            "addr": "0x1539af3e0",
            "name": "qword_1539AF3E0"
          }
        ]
      },
      {
        "addr": "1429752e0",
        "instruction": "test r13, r13"
      },
      {
        "addr": "1429752e3",
        "instruction": "jnz loc_142975376",
        "refs": [
          {
            "addr": "0x142975376",
            "name": "loc_142975376"
          }
        ]
      },
      {
        "addr": "1429752e9",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429752f0",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429752f3",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429752f7",
        "instruction": "mov edx, 70h ; 'p'"
      },
      {
        "addr": "1429752fc",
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
        "addr": "142975302",
        "instruction": "nop"
      },
      {
        "addr": "142975303",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "142975306",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142975309",
        "instruction": "jz loc_142975DE5",
        "refs": [
          {
            "addr": "0x142975de5",
            "name": "loc_142975DE5"
          }
        ]
      },
      {
        "addr": "14297530f",
        "instruction": "lea rax, aMainThread; \"Main Thread\"",
        "label": "loc_14297530F",
        "refs": [
          {
            "addr": "0x1509091ca",
            "name": "aMainThread",
            "string": "Main Thread"
          }
        ]
      },
      {
        "addr": "142975316",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], rax"
      },
      {
        "addr": "14297531d",
        "instruction": "mov qword ptr [rbp+3A0h+var_210+8], 0Bh"
      },
      {
        "addr": "142975328",
        "instruction": "lea rdx, [rbp+3A0h+var_210]",
        "label": "loc_142975328"
      },
      {
        "addr": "14297532f",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142975332",
        "instruction": "mov r8w, 3Ch ; '<'"
      },
      {
        "addr": "142975337",
        "instruction": "mov [rbp+3A0h+var_60], rsi"
      },
      {
        "addr": "14297533e",
        "instruction": "call sub_141108090",
        "refs": [
          {
            "addr": "0x141108090",
            "name": "sub_141108090"
          }
        ]
      },
      {
        "addr": "142975343",
        "instruction": "nop"
      },
      {
        "addr": "142975344",
        "instruction": "mov rcx, cs:qword_1539AF3E0",
        "label": "loc_142975344",
        "refs": [
          {
            "addr": "0x1539af3e0",
            "name": "qword_1539AF3E0"
          }
        ]
      },
      {
        "addr": "14297534b",
        "instruction": "mov r13, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975352",
        "instruction": "mov cs:qword_1539AF3E0, r13",
        "refs": [
          {
            "addr": "0x1539af3e0",
            "name": "qword_1539AF3E0"
          }
        ]
      },
      {
        "addr": "142975359",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14297535c",
        "instruction": "jz short loc_142975376",
        "refs": [
          {
            "addr": "0x142975376",
            "name": "loc_142975376"
          }
        ]
      },
      {
        "addr": "14297535e",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142975361",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142975364",
        "instruction": "mov edx, 1"
      },
      {
        "addr": "142975369",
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
        "addr": "14297536f",
        "instruction": "mov r13, cs:qword_1539AF3E0",
        "refs": [
          {
            "addr": "0x1539af3e0",
            "name": "qword_1539AF3E0"
          }
        ]
      },
      {
        "addr": "142975376",
        "instruction": "mov rax, qword ptr cs:xmmword_1539AF430",
        "label": "loc_142975376",
        "refs": [
          {
            "addr": "0x1539af430",
            "name": "xmmword_1539AF430"
          }
        ]
      },
      {
        "addr": "14297537d",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142975380",
        "instruction": "jz loc_1429754C4",
        "refs": [
          {
            "addr": "0x1429754c4",
            "name": "loc_1429754C4"
          }
        ]
      },
      {
        "addr": "142975386",
        "instruction": "cmp byte ptr [rax], 0"
      },
      {
        "addr": "142975389",
        "instruction": "jnz short loc_142975398",
        "refs": [
          {
            "addr": "0x142975398",
            "name": "loc_142975398"
          }
        ]
      },
      {
        "addr": "14297538b",
        "instruction": "mov rax, cs:qword_153958D28",
        "label": "loc_14297538B",
        "refs": [
          {
            "addr": "0x153958d28",
            "name": "qword_153958D28"
          }
        ]
      },
      {
        "addr": "142975392",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142975398",
        "instruction": "mov rdi, cs:qword_1539AF440",
        "label": "loc_142975398",
        "refs": [
          {
            "addr": "0x1539af440",
            "name": "qword_1539AF440"
          }
        ]
      },
      {
        "addr": "14297539f",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429753a6",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429753a9",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429753ad",
        "instruction": "mov edx, 2E8h",
        "label": "loc_1429753AD"
      },
      {
        "addr": "1429753b2",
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
        "addr": "1429753b8",
        "instruction": "nop"
      },
      {
        "addr": "1429753b9",
        "instruction": "mov r15, rax"
      },
      {
        "addr": "1429753bc",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429753bf",
        "instruction": "jz loc_142975DA5",
        "refs": [
          {
            "addr": "0x142975da5",
            "name": "loc_142975DA5"
          }
        ]
      },
      {
        "addr": "1429753c5",
        "instruction": "mov rax, 100000001h",
        "label": "loc_1429753C5"
      },
      {
        "addr": "1429753cf",
        "instruction": "mov [r15+8], rax"
      },
      {
        "addr": "1429753d3",
        "instruction": "lea rax, off_150369420",
        "refs": [
          {
            "addr": "0x150369420",
            "name": "off_150369420"
          }
        ]
      },
      {
        "addr": "1429753da",
        "instruction": "mov [r15], rax"
      },
      {
        "addr": "1429753dd",
        "instruction": "lea rax, off_1503B3B80",
        "refs": [
          {
            "addr": "0x1503b3b80",
            "name": "off_1503B3B80"
          }
        ]
      },
      {
        "addr": "1429753e4",
        "instruction": "mov qword ptr [rbp+3A0h+var_210], rax"
      },
      {
        "addr": "1429753eb",
        "instruction": "mov rax, [rbp+3A0h+var_78]"
      },
      {
        "addr": "1429753f2",
        "instruction": "mov qword ptr [rbp+3A0h+var_210+8], rax"
      },
      {
        "addr": "1429753f9",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429753fc",
        "instruction": "movaps [rbp+3A0h+var_E0], xmm0"
      },
      {
        "addr": "142975403",
        "instruction": "movaps [rbp+3A0h+var_D0], xmm0"
      },
      {
        "addr": "14297540a",
        "instruction": "mov rax, [rbp+3A0h+var_68]"
      },
      {
        "addr": "142975411",
        "instruction": "mov rsi, [rax+0C48h]"
      },
      {
        "addr": "142975418",
        "instruction": "cmp qword ptr [rax+0C50h], 10h"
      },
      {
        "addr": "142975420",
        "instruction": "jb short loc_14297542B",
        "refs": [
          {
            "addr": "0x14297542b",
            "name": "loc_14297542B"
          }
        ]
      },
      {
        "addr": "142975422",
        "instruction": "mov r14, [rax+0C38h]"
      },
      {
        "addr": "142975429",
        "instruction": "jmp short loc_142975432",
        "refs": [
          {
            "addr": "0x142975432",
            "name": "loc_142975432"
          }
        ]
      },
      {
        "addr": "14297542b",
        "instruction": "lea r14, [rax+0C38h]",
        "label": "loc_14297542B"
      },
      {
        "addr": "142975432",
        "instruction": "test rsi, rsi",
        "label": "loc_142975432"
      },
      {
        "addr": "142975435",
        "instruction": "mov [rbp+3A0h+var_60], r15"
      },
      {
        "addr": "14297543c",
        "instruction": "js loc_142975E4A",
        "refs": [
          {
            "addr": "0x142975e4a",
            "name": "loc_142975E4A"
          }
        ]
      },
      {
        "addr": "142975442",
        "instruction": "cmp rsi, 0Fh"
      },
      {
        "addr": "142975446",
        "instruction": "ja short loc_14297546A",
        "refs": [
          {
            "addr": "0x14297546a",
            "name": "loc_14297546A"
          }
        ]
      },
      {
        "addr": "142975448",
        "instruction": "mov qword ptr [rbp+3A0h+var_D0], rsi"
      },
      {
        "addr": "14297544f",
        "instruction": "mov qword ptr [rbp+3A0h+var_D0+8], 0Fh"
      },
      {
        "addr": "14297545a",
        "instruction": "movups xmm0, xmmword ptr [r14]"
      },
      {
        "addr": "14297545e",
        "instruction": "movaps [rbp+3A0h+var_E0], xmm0"
      },
      {
        "addr": "142975465",
        "instruction": "jmp loc_142975569",
        "refs": [
          {
            "addr": "0x142975569",
            "name": "loc_142975569"
          }
        ]
      },
      {
        "addr": "14297546a",
        "instruction": "mov rdx, rsi",
        "label": "loc_14297546A"
      },
      {
        "addr": "14297546d",
        "instruction": "or rdx, 0Fh"
      },
      {
        "addr": "142975471",
        "instruction": "cmp rdx, 17h"
      },
      {
        "addr": "142975475",
        "instruction": "mov ebx, 16h"
      },
      {
        "addr": "14297547a",
        "instruction": "cmovnb rbx, rdx"
      },
      {
        "addr": "14297547e",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142975485",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142975488",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14297548c",
        "instruction": "cmp rdx, 0FFFh"
      },
      {
        "addr": "142975493",
        "instruction": "jb loc_14297551B",
        "refs": [
          {
            "addr": "0x14297551b",
            "name": "loc_14297551B"
          }
        ]
      },
      {
        "addr": "142975499",
        "instruction": "lea r12, [rbx+28h]"
      },
      {
        "addr": "14297549d",
        "instruction": "mov rdx, r12",
        "label": "loc_14297549D"
      },
      {
        "addr": "1429754a0",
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
        "addr": "1429754a6",
        "instruction": "nop"
      },
      {
        "addr": "1429754a7",
        "instruction": "mov r15, rax"
      },
      {
        "addr": "1429754aa",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429754ad",
        "instruction": "jz loc_142975DF5",
        "refs": [
          {
            "addr": "0x142975df5",
            "name": "loc_142975DF5"
          }
        ]
      },
      {
        "addr": "1429754b3",
        "instruction": "mov rax, r15",
        "label": "loc_1429754B3"
      },
      {
        "addr": "1429754b6",
        "instruction": "add r15, 27h ; '''"
      },
      {
        "addr": "1429754ba",
        "instruction": "and r15, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "1429754be",
        "instruction": "mov [r15-8], rax"
      },
      {
        "addr": "1429754c2",
        "instruction": "jmp short loc_142975535",
        "refs": [
          {
            "addr": "0x142975535",
            "name": "loc_142975535"
          }
        ]
      },
      {
        "addr": "1429754c4",
        "instruction": "mov rax, cs:qword_153958D20",
        "label": "loc_1429754C4",
        "refs": [
          {
            "addr": "0x153958d20",
            "name": "qword_153958D20"
          }
        ]
      },
      {
        "addr": "1429754cb",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "1429754d1",
        "instruction": "mov rax, qword ptr cs:xmmword_1539AF430",
        "refs": [
          {
            "addr": "0x1539af430",
            "name": "xmmword_1539AF430"
          }
        ]
      },
      {
        "addr": "1429754d8",
        "instruction": "cmp byte ptr [rax], 0"
      },
      {
        "addr": "1429754db",
        "instruction": "jz loc_14297538B",
        "refs": [
          {
            "addr": "0x14297538b",
            "name": "loc_14297538B"
          }
        ]
      },
      {
        "addr": "1429754e1",
        "instruction": "jmp loc_142975398",
        "refs": [
          {
            "addr": "0x142975398",
            "name": "loc_142975398"
          }
        ]
      },
      {
        "addr": "1429754e6",
        "instruction": "lea rcx, [rbp+3A0h+var_B8]",
        "label": "loc_1429754E6"
      },
      {
        "addr": "1429754ed",
        "instruction": "lea rdx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "1429754f4",
        "instruction": "call sub_140073810",
        "refs": [
          {
            "addr": "0x140073810",
            "name": "sub_140073810"
          }
        ]
      },
      {
        "addr": "1429754f9",
        "instruction": "nop"
      },
      {
        "addr": "1429754fa",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142975501",
        "instruction": "call sub_140073DB0",
        "refs": [
          {
            "addr": "0x140073db0",
            "name": "sub_140073DB0"
          }
        ]
      },
      {
        "addr": "142975506",
        "instruction": "nop"
      },
      {
        "addr": "142975507",
        "instruction": "test al, al"
      },
      {
        "addr": "142975509",
        "instruction": "jz loc_142975BE9",
        "refs": [
          {
            "addr": "0x142975be9",
            "name": "loc_142975BE9"
          }
        ]
      },
      {
        "addr": "14297550f",
        "instruction": "mov rbx, [rbp+3A0h+var_68]"
      },
      {
        "addr": "142975516",
        "instruction": "jmp loc_142974DBD",
        "refs": [
          {
            "addr": "0x142974dbd",
            "name": "loc_142974DBD"
          }
        ]
      },
      {
        "addr": "14297551b",
        "instruction": "lea r12, [rbx+1]",
        "label": "loc_14297551B"
      },
      {
        "addr": "14297551f",
        "instruction": "mov rdx, r12",
        "label": "loc_14297551F"
      },
      {
        "addr": "142975522",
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
        "addr": "142975528",
        "instruction": "nop"
      },
      {
        "addr": "142975529",
        "instruction": "mov r15, rax",
        "label": "loc_142975529"
      },
      {
        "addr": "14297552c",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297552f",
        "instruction": "jz loc_142975E03",
        "refs": [
          {
            "addr": "0x142975e03",
            "name": "loc_142975E03"
          }
        ]
      },
      {
        "addr": "142975535",
        "instruction": "mov qword ptr [rbp+3A0h+var_E0], r15",
        "label": "loc_142975535"
      },
      {
        "addr": "14297553c",
        "instruction": "mov qword ptr [rbp+3A0h+var_D0], rsi"
      },
      {
        "addr": "142975543",
        "instruction": "mov qword ptr [rbp+3A0h+var_D0+8], rbx"
      },
      {
        "addr": "14297554a",
        "instruction": "inc rsi"
      },
      {
        "addr": "14297554d",
        "instruction": "mov rcx, r15; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142975550",
        "instruction": "mov rdx, r14; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142975553",
        "instruction": "mov r8, rsi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142975556",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "14297555b",
        "instruction": "mov rax, [rbp+3A0h+var_68]"
      },
      {
        "addr": "142975562",
        "instruction": "mov r15, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975569",
        "instruction": "mov bx, [rax+0C58h]",
        "label": "loc_142975569"
      },
      {
        "addr": "142975570",
        "instruction": "movaps xmm0, [rbp+3A0h+var_E0]"
      },
      {
        "addr": "142975577",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_D0]"
      },
      {
        "addr": "14297557e",
        "instruction": "mov qword ptr [rbp+3A0h+var_120], rax"
      },
      {
        "addr": "142975585",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_D0+8]"
      },
      {
        "addr": "14297558c",
        "instruction": "mov qword ptr [rbp+3A0h+var_120+8], rax"
      },
      {
        "addr": "142975593",
        "instruction": "movaps [rbp+3A0h+var_130], xmm0"
      },
      {
        "addr": "14297559a",
        "instruction": "mov qword ptr [rbp+3A0h+var_D0], 0"
      },
      {
        "addr": "1429755a5",
        "instruction": "mov qword ptr [rbp+3A0h+var_D0+8], 0Fh"
      },
      {
        "addr": "1429755b0",
        "instruction": "mov byte ptr [rbp+3A0h+var_E0], 0"
      },
      {
        "addr": "1429755b7",
        "instruction": "lea rax, off_150270BF0",
        "refs": [
          {
            "addr": "0x150270bf0",
            "name": "off_150270BF0"
          }
        ]
      },
      {
        "addr": "1429755be",
        "instruction": "mov [r15+10h], rax"
      },
      {
        "addr": "1429755c2",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429755c9",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429755cc",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429755d0",
        "instruction": "mov edx, 18h",
        "label": "loc_1429755D0"
      },
      {
        "addr": "1429755d5",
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
        "addr": "1429755db",
        "instruction": "nop"
      },
      {
        "addr": "1429755dc",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "1429755df",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429755e2",
        "instruction": "jz loc_142975DB5",
        "refs": [
          {
            "addr": "0x142975db5",
            "name": "loc_142975DB5"
          }
        ]
      },
      {
        "addr": "1429755e8",
        "instruction": "mov rax, 100000001h",
        "label": "loc_1429755E8"
      },
      {
        "addr": "1429755f2",
        "instruction": "mov [rsi+8], rax"
      },
      {
        "addr": "1429755f6",
        "instruction": "lea rax, off_150270C00",
        "refs": [
          {
            "addr": "0x150270c00",
            "name": "off_150270C00"
          }
        ]
      },
      {
        "addr": "1429755fd",
        "instruction": "mov [rsi], rax"
      },
      {
        "addr": "142975600",
        "instruction": "mov rax, rsi"
      },
      {
        "addr": "142975603",
        "instruction": "add rax, 10h"
      },
      {
        "addr": "142975607",
        "instruction": "mov byte ptr [rsi+10h], 1"
      },
      {
        "addr": "14297560b",
        "instruction": "mov rdx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142975612",
        "instruction": "mov [rdx+18h], rax"
      },
      {
        "addr": "142975616",
        "instruction": "mov [rdx+20h], rsi"
      },
      {
        "addr": "14297561a",
        "instruction": "lea rax, off_1503B4750",
        "refs": [
          {
            "addr": "0x1503b4750",
            "name": "off_1503B4750"
          }
        ]
      },
      {
        "addr": "142975621",
        "instruction": "mov [rdx+10h], rax"
      },
      {
        "addr": "142975625",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "142975628",
        "instruction": "movups xmmword ptr [rdx+28h], xmm0"
      },
      {
        "addr": "14297562c",
        "instruction": "mov rax, [rbp+3A0h+var_88]"
      },
      {
        "addr": "142975633",
        "instruction": "mov rax, [rax+20h]"
      },
      {
        "addr": "142975637",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297563a",
        "instruction": "jz short loc_142975640",
        "refs": [
          {
            "addr": "0x142975640",
            "name": "loc_142975640"
          }
        ]
      },
      {
        "addr": "14297563c",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "142975640",
        "instruction": "lea rax, [rdx+10h]",
        "label": "loc_142975640"
      },
      {
        "addr": "142975644",
        "instruction": "mov [rbp+3A0h+var_70], rax"
      },
      {
        "addr": "14297564b",
        "instruction": "mov rcx, [rbp+3A0h+var_88]"
      },
      {
        "addr": "142975652",
        "instruction": "mov rax, [rcx+18h]"
      },
      {
        "addr": "142975656",
        "instruction": "mov [rdx+28h], rax"
      },
      {
        "addr": "14297565a",
        "instruction": "mov rax, [rcx+20h]"
      },
      {
        "addr": "14297565e",
        "instruction": "mov [rdx+30h], rax"
      },
      {
        "addr": "142975662",
        "instruction": "mov rax, [rcx+28h]"
      },
      {
        "addr": "142975666",
        "instruction": "mov [rdx+38h], rax"
      },
      {
        "addr": "14297566a",
        "instruction": "lea rax, sub_1429A57C0",
        "refs": [
          {
            "addr": "0x1429a57c0",
            "name": "sub_1429A57C0"
          }
        ]
      },
      {
        "addr": "142975671",
        "instruction": "mov [rdx+48h], rax"
      },
      {
        "addr": "142975675",
        "instruction": "lea rax, sub_1429A57A0",
        "refs": [
          {
            "addr": "0x1429a57a0",
            "name": "sub_1429A57A0"
          }
        ]
      },
      {
        "addr": "14297567c",
        "instruction": "mov [rdx+50h], rax"
      },
      {
        "addr": "142975680",
        "instruction": "lea rax, sub_1429A55E0",
        "refs": [
          {
            "addr": "0x1429a55e0",
            "name": "sub_1429A55E0"
          }
        ]
      },
      {
        "addr": "142975687",
        "instruction": "mov [rdx+58h], rax"
      },
      {
        "addr": "14297568b",
        "instruction": "lea rax, off_1503B47A0",
        "refs": [
          {
            "addr": "0x1503b47a0",
            "name": "off_1503B47A0"
          }
        ]
      },
      {
        "addr": "142975692",
        "instruction": "mov [rdx+40h], rax"
      },
      {
        "addr": "142975696",
        "instruction": "movups xmmword ptr [rdx+60h], xmm0"
      },
      {
        "addr": "14297569a",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429756a1",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429756a4",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429756a8",
        "instruction": "mov edx, 28h ; '('",
        "label": "loc_1429756A8"
      },
      {
        "addr": "1429756ad",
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
        "addr": "1429756b3",
        "instruction": "nop"
      },
      {
        "addr": "1429756b4",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "1429756b7",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429756ba",
        "instruction": "jz loc_142975DC5",
        "refs": [
          {
            "addr": "0x142975dc5",
            "name": "loc_142975DC5"
          }
        ]
      },
      {
        "addr": "1429756c0",
        "instruction": "mov r14, [rbp+3A0h+var_60]",
        "label": "loc_1429756C0"
      },
      {
        "addr": "1429756c7",
        "instruction": "lea rax, [r14+40h]"
      },
      {
        "addr": "1429756cb",
        "instruction": "mov [rbp+3A0h+var_80], rax"
      },
      {
        "addr": "1429756d2",
        "instruction": "mov [rsi], rsi"
      },
      {
        "addr": "1429756d5",
        "instruction": "mov [rsi+8], rsi"
      },
      {
        "addr": "1429756d9",
        "instruction": "mov [rsi+10h], rsi"
      },
      {
        "addr": "1429756dd",
        "instruction": "mov word ptr [rsi+18h], 101h"
      },
      {
        "addr": "1429756e3",
        "instruction": "mov [r14+60h], rsi"
      },
      {
        "addr": "1429756e7",
        "instruction": "lea rax, off_1503B36A0",
        "refs": [
          {
            "addr": "0x1503b36a0",
            "name": "off_1503B36A0"
          }
        ]
      },
      {
        "addr": "1429756ee",
        "instruction": "mov [r14+10h], rax"
      },
      {
        "addr": "1429756f2",
        "instruction": "lea rax, off_1503B36F8",
        "refs": [
          {
            "addr": "0x1503b36f8",
            "name": "off_1503B36F8"
          }
        ]
      },
      {
        "addr": "1429756f9",
        "instruction": "mov [r14+40h], rax"
      },
      {
        "addr": "1429756fd",
        "instruction": "mov [r14+70h], bx"
      },
      {
        "addr": "142975702",
        "instruction": "lea rax, [r14+78h]"
      },
      {
        "addr": "142975706",
        "instruction": "mov [rbp+3A0h+var_68], rax"
      },
      {
        "addr": "14297570d",
        "instruction": "movaps xmm0, [rbp+3A0h+var_130]"
      },
      {
        "addr": "142975714",
        "instruction": "movaps xmm1, [rbp+3A0h+var_120]"
      },
      {
        "addr": "14297571b",
        "instruction": "movups xmmword ptr [r14+88h], xmm1"
      },
      {
        "addr": "142975723",
        "instruction": "movups xmmword ptr [r14+78h], xmm0"
      },
      {
        "addr": "142975728",
        "instruction": "mov qword ptr [rbp+3A0h+var_120], 0"
      },
      {
        "addr": "142975733",
        "instruction": "mov qword ptr [rbp+3A0h+var_120+8], 0Fh"
      },
      {
        "addr": "14297573e",
        "instruction": "mov byte ptr [rbp+3A0h+var_130], 0"
      },
      {
        "addr": "142975745",
        "instruction": "lea rax, [r14+98h]"
      },
      {
        "addr": "14297574c",
        "instruction": "mov [rbp+3A0h+var_90], rax"
      },
      {
        "addr": "142975753",
        "instruction": "lea rax, [r14+0A0h]"
      },
      {
        "addr": "14297575a",
        "instruction": "mov [rbp+3A0h+var_108], rax"
      },
      {
        "addr": "142975761",
        "instruction": "lea rsi, [r14+0B8h]"
      },
      {
        "addr": "142975768",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14297576b",
        "instruction": "movups xmmword ptr [r14+0A8h], xmm0"
      },
      {
        "addr": "142975773",
        "instruction": "movups xmmword ptr [r14+98h], xmm0"
      },
      {
        "addr": "14297577b",
        "instruction": "mov qword ptr [rbp+3A0h+var_F8], 0"
      },
      {
        "addr": "142975786",
        "instruction": "mov qword ptr [rbp+3A0h+var_F8+8], 0Ah"
      },
      {
        "addr": "142975791",
        "instruction": "mov [rbp+3A0h+var_E8], 0Fh"
      },
      {
        "addr": "14297579c",
        "instruction": "mov rax, 7672655370747448h"
      },
      {
        "addr": "1429757a6",
        "instruction": "mov [rbp+3A0h+var_100], rax"
      },
      {
        "addr": "1429757ad",
        "instruction": "mov word ptr [rbp+3A0h+var_F8], 7265h"
      },
      {
        "addr": "1429757b6",
        "instruction": "lea r9, [rbp+3A0h+var_100]",
        "label": "loc_1429757B6"
      },
      {
        "addr": "1429757bd",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429757c0",
        "instruction": "mov rdx, rdi"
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
        "name": "var_3F8",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3F0",
        "offset": "0x88",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_3E8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3E0",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D0",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3C8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xc0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_380",
        "offset": "0xf8",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_270",
        "offset": "0x208",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_26C",
        "offset": "0x20c",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_266",
        "offset": "0x212",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_250",
        "offset": "0x228",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_248",
        "offset": "0x230",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_240",
        "offset": "0x238",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_238",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_230",
        "offset": "0x248",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_228",
        "offset": "0x250",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_220",
        "offset": "0x258",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x268",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0x278",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x280",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1D8",
        "offset": "0x2a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1B8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x2d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x2d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x338",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_130",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x370",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x390",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x398",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x3a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x3c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x3d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x3f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x400",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x408",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x410",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x420",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x428",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x478",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x480",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x490",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD *"
      },
      {
        "name": "arg1",
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1944,
  "cursor": {
    "next": 960
  }
}
```
