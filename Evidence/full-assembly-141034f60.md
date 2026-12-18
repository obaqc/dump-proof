# Full assembly capture

Windows Client 26.70.i64; session ab1c78d6; AMD64. Page lengths checked against instruction_count.

```json
{
  "addr": "0x141034F60",
  "pages": [
    {
      "addr": "0x141034F60",
      "asm": {
        "name": "sub_141034F60",
        "start_ea": "0x141034f60",
        "segment": ".text",
        "lines": [
          {
            "addr": "141034f60",
            "instruction": "push rbp",
            "label": "sub_141034F60"
          },
          {
            "addr": "141034f61",
            "instruction": "push r15"
          },
          {
            "addr": "141034f63",
            "instruction": "push r14"
          },
          {
            "addr": "141034f65",
            "instruction": "push r13"
          },
          {
            "addr": "141034f67",
            "instruction": "push r12"
          },
          {
            "addr": "141034f69",
            "instruction": "push rsi"
          },
          {
            "addr": "141034f6a",
            "instruction": "push rdi"
          },
          {
            "addr": "141034f6b",
            "instruction": "push rbx"
          },
          {
            "addr": "141034f6c",
            "instruction": "sub rsp, 228h"
          },
          {
            "addr": "141034f73",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "141034f7b",
            "instruction": "mov [rbp+1E0h+var_40], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "141034f86",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "141034f89",
            "instruction": "mov rdi, rcx"
          },
          {
            "addr": "141034f8c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "141034f8f",
            "instruction": "mov rax, [rax+38h]"
          },
          {
            "addr": "141034f93",
            "instruction": "lea rdx, [rbp+1E0h+Size]"
          },
          {
            "addr": "141034f9a",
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
            "addr": "141034fa0",
            "instruction": "movzx eax, [rbp+1E0h+var_80]"
          },
          {
            "addr": "141034fa7",
            "instruction": "mov [rbp+1E0h+var_D0], al"
          },
          {
            "addr": "141034fad",
            "instruction": "cmp al, 1"
          },
          {
            "addr": "141034faf",
            "instruction": "jnz loc_141035059",
            "refs": [
              {
                "addr": "0x141035059",
                "name": "loc_141035059"
              }
            ]
          },
          {
            "addr": "141034fb5",
            "instruction": "mov eax, dword ptr [rbp+1E0h+Size]"
          },
          {
            "addr": "141034fbb",
            "instruction": "mov dword ptr [rbp+1E0h+var_110], eax"
          },
          {
            "addr": "141034fc1",
            "instruction": "test eax, eax"
          },
          {
            "addr": "141034fc3",
            "instruction": "js loc_1410350D0",
            "refs": [
              {
                "addr": "0x1410350d0",
                "name": "loc_1410350D0"
              }
            ]
          },
          {
            "addr": "141034fc9",
            "instruction": "jz loc_1410351AE",
            "label": "loc_141034FC9",
            "refs": [
              {
                "addr": "0x1410351ae",
                "name": "loc_1410351AE"
              }
            ]
          },
          {
            "addr": "141034fcf",
            "instruction": "mov ebx, eax"
          },
          {
            "addr": "141034fd1",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141034fd4",
            "instruction": "movaps [rbp+1E0h+var_50], xmm0"
          },
          {
            "addr": "141034fdb",
            "instruction": "movaps [rbp+1E0h+var_60], xmm0"
          },
          {
            "addr": "141034fe2",
            "instruction": "lea r14, [rbp+1E0h+var_60]"
          },
          {
            "addr": "141034fe9",
            "instruction": "mov r13d, 0Fh"
          },
          {
            "addr": "141034fef",
            "instruction": "mov r15, r14"
          },
          {
            "addr": "141034ff2",
            "instruction": "cmp eax, 10h"
          },
          {
            "addr": "141034ff5",
            "instruction": "jb loc_1410351EE",
            "refs": [
              {
                "addr": "0x1410351ee",
                "name": "loc_1410351EE"
              }
            ]
          },
          {
            "addr": "141034ffb",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "141034ffe",
            "instruction": "or rdx, 0Fh"
          },
          {
            "addr": "141035002",
            "instruction": "cmp rdx, 17h"
          },
          {
            "addr": "141035006",
            "instruction": "mov r13d, 16h"
          },
          {
            "addr": "14103500c",
            "instruction": "cmovnb r13, rdx"
          },
          {
            "addr": "141035010",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "141035017",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "14103501a",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "14103501e",
            "instruction": "cmp rdx, 0FFFh"
          },
          {
            "addr": "141035025",
            "instruction": "jb loc_1410351CD",
            "refs": [
              {
                "addr": "0x1410351cd",
                "name": "loc_1410351CD"
              }
            ]
          },
          {
            "addr": "14103502b",
            "instruction": "lea r12, [r13+28h]"
          },
          {
            "addr": "14103502f",
            "instruction": "mov rdx, r12",
            "label": "loc_14103502F"
          },
          {
            "addr": "141035032",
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
            "addr": "141035038",
            "instruction": "nop"
          },
          {
            "addr": "141035039",
            "instruction": "mov r15, rax"
          },
          {
            "addr": "14103503c",
            "instruction": "test rax, rax"
          },
          {
            "addr": "14103503f",
            "instruction": "jz loc_141035526",
            "refs": [
              {
                "addr": "0x141035526",
                "name": "loc_141035526"
              }
            ]
          },
          {
            "addr": "141035045",
            "instruction": "mov rax, r15",
            "label": "loc_141035045"
          },
          {
            "addr": "141035048",
            "instruction": "add r15, 27h ; '''"
          },
          {
            "addr": "14103504c",
            "instruction": "and r15, 0FFFFFFFFFFFFFFE0h"
          },
          {
            "addr": "141035050",
            "instruction": "mov [r15-8], rax"
          },
          {
            "addr": "141035054",
            "instruction": "jmp loc_1410351E7",
            "refs": [
              {
                "addr": "0x1410351e7",
                "name": "loc_1410351E7"
              }
            ]
          },
          {
            "addr": "141035059",
            "instruction": "movups xmm0, xmmword ptr [rbp+1E0h+Size]",
            "label": "loc_141035059"
          },
          {
            "addr": "141035060",
            "instruction": "movups xmm1, [rbp+1E0h+var_B0]"
          },
          {
            "addr": "141035067",
            "instruction": "movups xmm2, [rbp+1E0h+var_A0]"
          },
          {
            "addr": "14103506e",
            "instruction": "movups xmm3, [rbp+1E0h+var_90]"
          },
          {
            "addr": "141035075",
            "instruction": "movaps [rbp+1E0h+var_110], xmm0"
          },
          {
            "addr": "14103507c",
            "instruction": "lea rcx, [rbp+1E0h+var_B0]"
          },
          {
            "addr": "141035083",
            "instruction": "movaps [rbp+1E0h+var_100], xmm1"
          },
          {
            "addr": "14103508a",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14103508d",
            "instruction": "movups [rbp+1E0h+var_B0], xmm0"
          },
          {
            "addr": "141035094",
            "instruction": "movups [rbp+1E0h+var_A0], xmm0"
          },
          {
            "addr": "14103509b",
            "instruction": "movaps [rbp+1E0h+var_F0], xmm2"
          },
          {
            "addr": "1410350a2",
            "instruction": "movups [rbp+1E0h+var_90], xmm0"
          },
          {
            "addr": "1410350a9",
            "instruction": "movaps [rbp+1E0h+var_E0], xmm3"
          },
          {
            "addr": "1410350b0",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "1410350b5",
            "instruction": "test [rbp+1E0h+var_D0], 1"
          },
          {
            "addr": "1410350bc",
            "instruction": "jz loc_141035383",
            "refs": [
              {
                "addr": "0x141035383",
                "name": "loc_141035383"
              }
            ]
          },
          {
            "addr": "1410350c2",
            "instruction": "mov eax, dword ptr [rbp+1E0h+var_110]"
          },
          {
            "addr": "1410350c8",
            "instruction": "test eax, eax"
          },
          {
            "addr": "1410350ca",
            "instruction": "jns loc_141034FC9",
            "refs": [
              {
                "addr": "0x141034fc9",
                "name": "loc_141034FC9"
              }
            ]
          },
          {
            "addr": "1410350d0",
            "instruction": "mov [rbp+1E0h+var_120], 68h ; 'h'",
            "label": "loc_1410350D0"
          },
          {
            "addr": "1410350da",
            "instruction": "lea rax, off_1502723F0",
            "refs": [
              {
                "addr": "0x1502723f0",
                "name": "off_1502723F0"
              }
            ]
          },
          {
            "addr": "1410350e1",
            "instruction": "mov [rbp+1E0h+var_118], rax"
          },
          {
            "addr": "1410350e8",
            "instruction": "movups xmm0, cs:xmmword_150319478",
            "refs": [
              {
                "addr": "0x150319478",
                "name": "xmmword_150319478"
              }
            ]
          },
          {
            "addr": "1410350ef",
            "instruction": "movaps [rbp+1E0h+var_B0], xmm0"
          },
          {
            "addr": "1410350f6",
            "instruction": "movups xmm0, xmmword ptr cs:qword_150319468",
            "refs": [
              {
                "addr": "0x150319468",
                "name": "qword_150319468"
              }
            ]
          },
          {
            "addr": "1410350fd",
            "instruction": "movaps xmmword ptr [rbp+1E0h+Size], xmm0"
          },
          {
            "addr": "141035104",
            "instruction": "mov [rbp+1E0h+var_70], 0"
          },
          {
            "addr": "14103510b",
            "instruction": "lea rdi, [rbp+1E0h+var_168]"
          },
          {
            "addr": "14103510f",
            "instruction": "lea rdx, [rbp+1E0h+Size]"
          },
          {
            "addr": "141035116",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "141035119",
            "instruction": "call sub_140CE39E0",
            "refs": [
              {
                "addr": "0x140ce39e0",
                "name": "sub_140CE39E0"
              }
            ]
          },
          {
            "addr": "14103511e",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141035121",
            "instruction": "movaps [rbp+1E0h+var_60], xmm0"
          },
          {
            "addr": "141035128",
            "instruction": "mov qword ptr [rbp+1E0h+var_50], 0"
          },
          {
            "addr": "141035133",
            "instruction": "lea rcx, [rbp+1E0h+var_230]"
          },
          {
            "addr": "141035137",
            "instruction": "lea rdx, [rbp+1E0h+var_120]"
          },
          {
            "addr": "14103513e",
            "instruction": "lea r9, [rbp+1E0h+var_60]"
          },
          {
            "addr": "141035145",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "141035148",
            "instruction": "call sub_140CE3BA0",
            "refs": [
              {
                "addr": "0x140ce3ba0",
                "name": "sub_140CE3BA0"
              }
            ]
          },
          {
            "addr": "14103514d",
            "instruction": "cmp [rbp+1E0h+var_70], 1"
          },
          {
            "addr": "141035154",
            "instruction": "jnz short loc_14103519C",
            "refs": [
              {
                "addr": "0x14103519c",
                "name": "loc_14103519C"
              }
            ]
          },
          {
            "addr": "141035156",
            "instruction": "mov rax, qword ptr [rbp+1E0h+var_90+8]"
          },
          {
            "addr": "14103515d",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "141035161",
            "instruction": "jb short loc_14103519C",
            "refs": [
              {
                "addr": "0x14103519c",
                "name": "loc_14103519C"
              }
            ]
          },
          {
            "addr": "141035163",
            "instruction": "mov rcx, qword ptr [rbp+1E0h+var_A0]"
          },
          {
            "addr": "14103516a",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "14103516e",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "141035175",
            "instruction": "jb short loc_141035196",
            "refs": [
              {
                "addr": "0x141035196",
                "name": "loc_141035196"
              }
            ]
          },
          {
            "addr": "141035177",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "14103517b",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "14103517f",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "141035182",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "141035186",
            "instruction": "jnb loc_141035545",
            "refs": [
              {
                "addr": "0x141035545",
                "name": "loc_141035545"
              }
            ]
          },
          {
            "addr": "14103518c",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "141035190",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "141035193",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "141035196",
            "instruction": "call sub_1500BAE10",
            "label": "loc_141035196",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "14103519b",
            "instruction": "nop"
          },
          {
            "addr": "14103519c",
            "instruction": "lea rdx, [rbp+1E0h+var_230]",
            "label": "loc_14103519C"
          },
          {
            "addr": "1410351a0",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1410351a3",
            "instruction": "call sub_1408AF940",
            "refs": [
              {
                "addr": "0x1408af940",
                "name": "sub_1408AF940"
              }
            ]
          },
          {
            "addr": "1410351a8",
            "instruction": "nop"
          },
          {
            "addr": "1410351a9",
            "instruction": "jmp loc_1410352CA",
            "refs": [
              {
                "addr": "0x1410352ca",
                "name": "loc_1410352CA"
              }
            ]
          },
          {
            "addr": "1410351ae",
            "instruction": "mov byte ptr [rsi+40h], 1",
            "label": "loc_1410351AE"
          },
          {
            "addr": "1410351b2",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1410351b5",
            "instruction": "movups xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "1410351b8",
            "instruction": "mov qword ptr [rsi+10h], 0"
          },
          {
            "addr": "1410351c0",
            "instruction": "mov qword ptr [rsi+18h], 0Fh"
          },
          {
            "addr": "1410351c8",
            "instruction": "jmp loc_1410352CA",
            "refs": [
              {
                "addr": "0x1410352ca",
                "name": "loc_1410352CA"
              }
            ]
          },
          {
            "addr": "1410351cd",
            "instruction": "lea r12, [r13+1]",
            "label": "loc_1410351CD"
          },
          {
            "addr": "1410351d1",
            "instruction": "mov rdx, r12"
          },
          {
            "addr": "1410351d4",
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
            "addr": "1410351da",
            "instruction": "nop"
          },
          {
            "addr": "1410351db",
            "instruction": "mov r15, rax",
            "label": "loc_1410351DB"
          },
          {
            "addr": "1410351de",
            "instruction": "test rax, rax"
          },
          {
            "addr": "1410351e1",
            "instruction": "jz loc_141035534",
            "refs": [
              {
                "addr": "0x141035534",
                "name": "loc_141035534"
              }
            ]
          },
          {
            "addr": "1410351e7",
            "instruction": "mov qword ptr [rbp+1E0h+var_60], r15",
            "label": "loc_1410351E7"
          },
          {
            "addr": "1410351ee",
            "instruction": "mov qword ptr [rbp+1E0h+var_50], rbx",
            "label": "loc_1410351EE"
          },
          {
            "addr": "1410351f5",
            "instruction": "mov qword ptr [rbp+1E0h+var_50+8], r13"
          },
          {
            "addr": "1410351fc",
            "instruction": "mov rcx, r15; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "1410351ff",
            "instruction": "xor edx, edx; Val",
            "comments": [
              "Val"
            ]
          },
          {
            "addr": "141035201",
            "instruction": "mov r8, rbx; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "141035204",
            "instruction": "call memset",
            "refs": [
              {
                "addr": "0x1500cbf40",
                "name": "memset"
              }
            ]
          },
          {
            "addr": "141035209",
            "instruction": "mov byte ptr [r15+rbx], 0"
          },
          {
            "addr": "14103520e",
            "instruction": "cmp qword ptr [rbp+1E0h+var_50+8], 10h"
          },
          {
            "addr": "141035216",
            "instruction": "jb short loc_14103521F",
            "refs": [
              {
                "addr": "0x14103521f",
                "name": "loc_14103521F"
              }
            ]
          },
          {
            "addr": "141035218",
            "instruction": "mov r14, qword ptr [rbp+1E0h+var_60]"
          },
          {
            "addr": "14103521f",
            "instruction": "mov rax, [rdi]",
            "label": "loc_14103521F"
          },
          {
            "addr": "141035222",
            "instruction": "mov rax, [rax+48h]"
          },
          {
            "addr": "141035226",
            "instruction": "lea rdx, [rbp+1E0h+var_168]",
            "label": "loc_141035226"
          },
          {
            "addr": "14103522a",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "14103522d",
            "instruction": "mov r8, r14"
          },
          {
            "addr": "141035230",
            "instruction": "mov r9, rbx"
          },
          {
            "addr": "141035233",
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
            "addr": "141035239",
            "instruction": "nop"
          },
          {
            "addr": "14103523a",
            "instruction": "movzx eax, [rbp+1E0h+var_128]"
          },
          {
            "addr": "141035241",
            "instruction": "mov [rbp+1E0h+var_80], al"
          },
          {
            "addr": "141035247",
            "instruction": "cmp al, 1"
          },
          {
            "addr": "141035249",
            "instruction": "jz short loc_1410352B1",
            "refs": [
              {
                "addr": "0x1410352b1",
                "name": "loc_1410352B1"
              }
            ]
          },
          {
            "addr": "14103524b",
            "instruction": "movups xmm0, [rbp+1E0h+var_168]"
          },
          {
            "addr": "14103524f",
            "instruction": "movups xmm1, [rbp+1E0h+var_158]"
          },
          {
            "addr": "141035256",
            "instruction": "movups xmm2, [rbp+1E0h+var_148]"
          },
          {
            "addr": "14103525d",
            "instruction": "movups xmm3, [rbp+1E0h+var_138]"
          },
          {
            "addr": "141035264",
            "instruction": "movaps xmmword ptr [rbp+1E0h+Size], xmm0"
          },
          {
            "addr": "14103526b",
            "instruction": "lea rcx, [rbp+1E0h+var_158]"
          },
          {
            "addr": "141035272",
            "instruction": "movaps [rbp+1E0h+var_B0], xmm1"
          },
          {
            "addr": "141035279",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14103527c",
            "instruction": "movups [rbp+1E0h+var_158], xmm0"
          },
          {
            "addr": "141035283",
            "instruction": "movups [rbp+1E0h+var_148], xmm0"
          },
          {
            "addr": "14103528a",
            "instruction": "movaps [rbp+1E0h+var_A0], xmm2"
          },
          {
            "addr": "141035291",
            "instruction": "movups [rbp+1E0h+var_138], xmm0"
          },
          {
            "addr": "141035298",
            "instruction": "movaps [rbp+1E0h+var_90], xmm3"
          },
          {
            "addr": "14103529f",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "1410352a4",
            "instruction": "test [rbp+1E0h+var_80], 1"
          },
          {
            "addr": "1410352ab",
            "instruction": "jz loc_1410353E6",
            "refs": [
              {
                "addr": "0x1410353e6",
                "name": "loc_1410353E6"
              }
            ]
          },
          {
            "addr": "1410352b1",
            "instruction": "mov byte ptr [rsi+40h], 1",
            "label": "loc_1410352B1"
          },
          {
            "addr": "1410352b5",
            "instruction": "movaps xmm0, [rbp+1E0h+var_60]"
          },
          {
            "addr": "1410352bc",
            "instruction": "movaps xmm1, [rbp+1E0h+var_50]"
          },
          {
            "addr": "1410352c3",
            "instruction": "movups xmmword ptr [rsi], xmm0"
          },
          {
            "addr": "1410352c6",
            "instruction": "movups xmmword ptr [rsi+10h], xmm1"
          },
          {
            "addr": "1410352ca",
            "instruction": "test [rbp+1E0h+var_D0], 1",
            "label": "loc_1410352CA"
          },
          {
            "addr": "1410352d1",
            "instruction": "jnz loc_14103536C",
            "refs": [
              {
                "addr": "0x14103536c",
                "name": "loc_14103536C"
              }
            ]
          },
          {
            "addr": "1410352d7",
            "instruction": "mov rbx, qword ptr [rbp+1E0h+var_F0+8]"
          },
          {
            "addr": "1410352de",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "1410352e1",
            "instruction": "jz short loc_141035360",
            "refs": [
              {
                "addr": "0x141035360",
                "name": "loc_141035360"
              }
            ]
          },
          {
            "addr": "1410352e3",
            "instruction": "lea rdi, [rbp+1E0h+var_F0+8]"
          },
          {
            "addr": "1410352ea",
            "instruction": "mov r14, qword ptr [rbp+1E0h+var_E0]"
          },
          {
            "addr": "1410352f1",
            "instruction": "cmp rbx, r14"
          },
          {
            "addr": "1410352f4",
            "instruction": "jz short loc_14103531B",
            "refs": [
              {
                "addr": "0x14103531b",
                "name": "loc_14103531B"
              }
            ]
          },
          {
            "addr": "1410352f6",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "141035300",
            "instruction": "mov rcx, rdi",
            "label": "loc_141035300"
          },
          {
            "addr": "141035303",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "141035306",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "14103530b",
            "instruction": "add rbx, 40h ; '@'"
          },
          {
            "addr": "14103530f",
            "instruction": "cmp rbx, r14"
          },
          {
            "addr": "141035312",
            "instruction": "jnz short loc_141035300",
            "refs": [
              {
                "addr": "0x141035300",
                "name": "loc_141035300"
              }
            ]
          },
          {
            "addr": "141035314",
            "instruction": "mov rbx, qword ptr [rbp+1E0h+var_F0+8]"
          },
          {
            "addr": "14103531b",
            "instruction": "mov rdx, qword ptr [rbp+1E0h+var_E0+8]",
            "label": "loc_14103531B"
          },
          {
            "addr": "141035322",
            "instruction": "sub rdx, rbx"
          },
          {
            "addr": "141035325",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "14103532c",
            "instruction": "jb short loc_14103534A",
            "refs": [
              {
                "addr": "0x14103534a",
                "name": "loc_14103534A"
              }
            ]
          },
          {
            "addr": "14103532e",
            "instruction": "mov rax, [rbx-8]"
          },
          {
            "addr": "141035332",
            "instruction": "add rbx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "141035336",
            "instruction": "sub rbx, rax"
          },
          {
            "addr": "141035339",
            "instruction": "cmp rbx, 20h ; ' '"
          },
          {
            "addr": "14103533d",
            "instruction": "jnb loc_141035545",
            "refs": [
              {
                "addr": "0x141035545",
                "name": "loc_141035545"
              }
            ]
          },
          {
            "addr": "141035343",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "141035347",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "14103534a",
            "instruction": "mov rcx, rbx",
            "label": "loc_14103534A"
          },
          {
            "addr": "14103534d",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "141035352",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "141035355",
            "instruction": "movups xmmword ptr [rdi], xmm0"
          },
          {
            "addr": "141035358",
            "instruction": "mov qword ptr [rdi+10h], 0"
          },
          {
            "addr": "141035360",
            "instruction": "lea rcx, [rbp+1E0h+var_100]",
            "label": "loc_141035360"
          },
          {
            "addr": "141035367",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "14103536c",
            "instruction": "mov rax, rsi",
            "label": "loc_14103536C"
          },
          {
            "addr": "14103536f",
            "instruction": "add rsp, 228h"
          },
          {
            "addr": "141035376",
            "instruction": "pop rbx"
          },
          {
            "addr": "141035377",
            "instruction": "pop rdi"
          },
          {
            "addr": "141035378",
            "instruction": "pop rsi"
          },
          {
            "addr": "141035379",
            "instruction": "pop r12"
          },
          {
            "addr": "14103537b",
            "instruction": "pop r13"
          },
          {
            "addr": "14103537d",
            "instruction": "pop r14"
          },
          {
            "addr": "14103537f",
            "instruction": "pop r15"
          },
          {
            "addr": "141035381",
            "instruction": "pop rbp"
          },
          {
            "addr": "141035382",
            "instruction": "retn"
          },
          {
            "addr": "141035383",
            "instruction": "lea rcx, [rbp+1E0h+var_110]",
            "label": "loc_141035383"
          },
          {
            "addr": "14103538a",
            "instruction": "call sub_141035620",
            "refs": [
              {
                "addr": "0x141035620",
                "name": "sub_141035620"
              }
            ]
          },
          {
            "addr": "14103538f",
            "instruction": "nop"
          },
          {
            "addr": "141035390",
            "instruction": "movaps xmm0, [rbp+1E0h+var_110]"
          },
          {
            "addr": "141035397",
            "instruction": "movaps xmm1, [rbp+1E0h+var_100]"
          },
          {
            "addr": "14103539e",
            "instruction": "movaps xmm2, [rbp+1E0h+var_F0]"
          },
          {
            "addr": "1410353a5",
            "instruction": "movaps xmm3, [rbp+1E0h+var_E0]"
          },
          {
            "addr": "1410353ac",
            "instruction": "movaps [rbp+1E0h+var_1F0], xmm0"
          },
          {
            "addr": "1410353b0",
            "instruction": "movaps [rbp+1E0h+var_1E0], xmm1"
          },
          {
            "addr": "1410353b4",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1410353b7",
            "instruction": "movaps [rbp+1E0h+var_100], xmm0"
          },
          {
            "addr": "1410353be",
            "instruction": "movaps [rbp+1E0h+var_F0], xmm0"
          },
          {
            "addr": "1410353c5",
            "instruction": "movaps [rbp+1E0h+var_1D0], xmm2"
          },
          {
            "addr": "1410353c9",
            "instruction": "movaps [rbp+1E0h+var_E0], xmm0"
          },
          {
            "addr": "1410353d0",
            "instruction": "movaps [rbp+1E0h+var_1C0], xmm3"
          },
          {
            "addr": "1410353d4",
            "instruction": "lea rdx, [rbp+1E0h+var_1F0]"
          },
          {
            "addr": "1410353d8",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "1410353db",
            "instruction": "call sub_1408AF940",
            "refs": [
              {
                "addr": "0x1408af940",
                "name": "sub_1408AF940"
              }
            ]
          },
          {
            "addr": "1410353e0",
            "instruction": "nop"
          },
          {
            "addr": "1410353e1",
            "instruction": "jmp loc_1410352CA",
            "refs": [
              {
                "addr": "0x1410352ca",
                "name": "loc_1410352CA"
              }
            ]
          },
          {
            "addr": "1410353e6",
            "instruction": "lea rcx, [rbp+1E0h+Size]",
            "label": "loc_1410353E6"
          },
          {
            "addr": "1410353ed",
            "instruction": "call sub_141035720",
            "refs": [
              {
                "addr": "0x141035720",
                "name": "sub_141035720"
              }
            ]
          },
          {
            "addr": "1410353f2",
            "instruction": "nop"
          },
          {
            "addr": "1410353f3",
            "instruction": "movaps xmm0, xmmword ptr [rbp+1E0h+Size]"
          },
          {
            "addr": "1410353fa",
            "instruction": "movaps xmm1, [rbp+1E0h+var_B0]"
          },
          {
            "addr": "141035401",
            "instruction": "movaps xmm2, [rbp+1E0h+var_A0]"
          },
          {
            "addr": "141035408",
            "instruction": "movaps xmm3, [rbp+1E0h+var_90]"
          },
          {
            "addr": "14103540f",
            "instruction": "movaps [rbp+1E0h+var_1B0], xmm0"
          },
          {
            "addr": "141035413",
            "instruction": "movaps [rbp+1E0h+var_1A0], xmm1"
          },
          {
            "addr": "141035417",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "14103541a",
            "instruction": "movaps [rbp+1E0h+var_B0], xmm0"
          },
          {
            "addr": "141035421",
            "instruction": "movaps [rbp+1E0h+var_A0], xmm0"
          },
          {
            "addr": "141035428",
            "instruction": "movaps [rbp+1E0h+var_190], xmm2"
          },
          {
            "addr": "14103542c",
            "instruction": "movaps [rbp+1E0h+var_90], xmm0"
          },
          {
            "addr": "141035433",
            "instruction": "movaps [rbp+1E0h+var_180], xmm3"
          },
          {
            "addr": "141035437",
            "instruction": "lea rdx, [rbp+1E0h+var_1B0]"
          },
          {
            "addr": "14103543b",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "14103543e",
            "instruction": "call sub_1408AF940",
            "refs": [
              {
                "addr": "0x1408af940",
                "name": "sub_1408AF940"
              }
            ]
          },
          {
            "addr": "141035443",
            "instruction": "nop"
          },
          {
            "addr": "141035444",
            "instruction": "test [rbp+1E0h+var_80], 1"
          },
          {
            "addr": "14103544b",
            "instruction": "jnz loc_1410354DC",
            "refs": [
              {
                "addr": "0x1410354dc",
                "name": "loc_1410354DC"
              }
            ]
          },
          {
            "addr": "141035451",
            "instruction": "mov rbx, qword ptr [rbp+1E0h+var_A0+8]"
          },
          {
            "addr": "141035458",
            "instruction": "test rbx, rbx"
          },
          {
            "addr": "14103545b",
            "instruction": "jz short loc_1410354D0",
            "refs": [
              {
                "addr": "0x1410354d0",
                "name": "loc_1410354D0"
              }
            ]
          },
          {
            "addr": "14103545d",
            "instruction": "lea rdi, [rbp+1E0h+var_A0+8]"
          },
          {
            "addr": "141035464",
            "instruction": "mov r14, qword ptr [rbp+1E0h+var_90]"
          },
          {
            "addr": "14103546b",
            "instruction": "cmp rbx, r14"
          },
          {
            "addr": "14103546e",
            "instruction": "jz short loc_14103548B",
            "refs": [
              {
                "addr": "0x14103548b",
                "name": "loc_14103548B"
              }
            ]
          },
          {
            "addr": "141035470",
            "instruction": "mov rcx, rdi",
            "label": "loc_141035470"
          },
          {
            "addr": "141035473",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "141035476",
            "instruction": "call sub_1408D8380",
            "refs": [
              {
                "addr": "0x1408d8380",
                "name": "sub_1408D8380"
              }
            ]
          },
          {
            "addr": "14103547b",
            "instruction": "add rbx, 40h ; '@'"
          },
          {
            "addr": "14103547f",
            "instruction": "cmp rbx, r14"
          },
          {
            "addr": "141035482",
            "instruction": "jnz short loc_141035470",
            "refs": [
              {
                "addr": "0x141035470",
                "name": "loc_141035470"
              }
            ]
          },
          {
            "addr": "141035484",
            "instruction": "mov rbx, qword ptr [rbp+1E0h+var_A0+8]"
          },
          {
            "addr": "14103548b",
            "instruction": "mov rdx, qword ptr [rbp+1E0h+var_90+8]",
            "label": "loc_14103548B"
          },
          {
            "addr": "141035492",
            "instruction": "sub rdx, rbx"
          },
          {
            "addr": "141035495",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "14103549c",
            "instruction": "jb short loc_1410354BA",
            "refs": [
              {
                "addr": "0x1410354ba",
                "name": "loc_1410354BA"
              }
            ]
          },
          {
            "addr": "14103549e",
            "instruction": "mov rax, [rbx-8]"
          },
          {
            "addr": "1410354a2",
            "instruction": "add rbx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "1410354a6",
            "instruction": "sub rbx, rax"
          },
          {
            "addr": "1410354a9",
            "instruction": "cmp rbx, 20h ; ' '"
          },
          {
            "addr": "1410354ad",
            "instruction": "jnb loc_141035545",
            "refs": [
              {
                "addr": "0x141035545",
                "name": "loc_141035545"
              }
            ]
          },
          {
            "addr": "1410354b3",
            "instruction": "or rdx, 27h"
          },
          {
            "addr": "1410354b7",
            "instruction": "mov rbx, rax"
          },
          {
            "addr": "1410354ba",
            "instruction": "mov rcx, rbx",
            "label": "loc_1410354BA"
          },
          {
            "addr": "1410354bd",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "1410354c2",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "1410354c5",
            "instruction": "movups xmmword ptr [rdi], xmm0"
          },
          {
            "addr": "1410354c8",
            "instruction": "mov qword ptr [rdi+10h], 0"
          },
          {
            "addr": "1410354d0",
            "instruction": "lea rcx, [rbp+1E0h+var_B0]",
            "label": "loc_1410354D0"
          },
          {
            "addr": "1410354d7",
            "instruction": "call sub_1408D8440",
            "refs": [
              {
                "addr": "0x1408d8440",
                "name": "sub_1408D8440"
              }
            ]
          },
          {
            "addr": "1410354dc",
            "instruction": "mov rax, qword ptr [rbp+1E0h+var_50+8]",
            "label": "loc_1410354DC"
          },
          {
            "addr": "1410354e3",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "1410354e7",
            "instruction": "jb loc_1410352CA",
            "refs": [
              {
                "addr": "0x1410352ca",
                "name": "loc_1410352CA"
              }
            ]
          },
          {
            "addr": "1410354ed",
            "instruction": "mov rcx, qword ptr [rbp+1E0h+var_60]"
          },
          {
            "addr": "1410354f4",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "1410354f8",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "1410354ff",
            "instruction": "jb short loc_14103551C",
            "refs": [
              {
                "addr": "0x14103551c",
                "name": "loc_14103551C"
              }
            ]
          },
          {
            "addr": "141035501",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "141035505",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "141035509",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "14103550c",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "141035510",
            "instruction": "jnb short loc_141035545",
            "refs": [
              {
                "addr": "0x141035545",
                "name": "loc_141035545"
              }
            ]
          },
          {
            "addr": "141035512",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "141035516",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "141035519",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "14103551c",
            "instruction": "call sub_1500BAE10",
            "label": "loc_14103551C",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "141035521",
            "instruction": "jmp loc_1410352CA",
            "refs": [
              {
                "addr": "0x1410352ca",
                "name": "loc_1410352CA"
              }
            ]
          },
          {
            "addr": "141035526",
            "instruction": "mov rcx, r12",
            "label": "loc_141035526"
          },
          {
            "addr": "141035529",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14103552e",
            "instruction": "nop"
          },
          {
            "addr": "14103552f",
            "instruction": "jmp loc_141035045",
            "refs": [
              {
                "addr": "0x141035045",
                "name": "loc_141035045"
              }
            ]
          },
          {
            "addr": "141035534",
            "instruction": "mov rcx, r12",
            "label": "loc_141035534"
          },
          {
            "addr": "141035537",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "14103553c",
            "instruction": "nop"
          },
          {
            "addr": "14103553d",
            "instruction": "xor r15d, r15d",
            "label": "loc_14103553D"
          },
          {
            "addr": "141035540",
            "instruction": "jmp loc_1410351E7",
            "refs": [
              {
                "addr": "0x1410351e7",
                "name": "loc_1410351E7"
              }
            ]
          },
          {
            "addr": "141035545",
            "instruction": "mov [rsp+260h+Reserved], 0; Reserved",
            "label": "loc_141035545",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "14103554e",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "141035550",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "141035552",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "141035555",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "141035558",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "141035560",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_141035560"
          },
          {
            "addr": "141035565",
            "instruction": "push rbp"
          },
          {
            "addr": "141035566",
            "instruction": "push r15"
          },
          {
            "addr": "141035568",
            "instruction": "push r14"
          },
          {
            "addr": "14103556a",
            "instruction": "push r13"
          },
          {
            "addr": "14103556c",
            "instruction": "push r12"
          },
          {
            "addr": "14103556e",
            "instruction": "push rsi"
          },
          {
            "addr": "14103556f",
            "instruction": "push rdi"
          },
          {
            "addr": "141035570",
            "instruction": "push rbx"
          },
          {
            "addr": "141035571",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "141035575",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "14103557c",
            "instruction": "lea rcx, [rbp+1E0h+Size]"
          },
          {
            "addr": "141035583",
            "instruction": "call sub_1408BBFE0",
            "refs": [
              {
                "addr": "0x1408bbfe0",
                "name": "sub_1408BBFE0"
              }
            ]
          },
          {
            "addr": "141035588",
            "instruction": "nop"
          },
          {
            "addr": "141035589",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "14103558d",
            "instruction": "pop rbx"
          },
          {
            "addr": "14103558e",
            "instruction": "pop rdi"
          },
          {
            "addr": "14103558f",
            "instruction": "pop rsi"
          },
          {
            "addr": "141035590",
            "instruction": "pop r12"
          },
          {
            "addr": "141035592",
            "instruction": "pop r13"
          },
          {
            "addr": "141035594",
            "instruction": "pop r14"
          },
          {
            "addr": "141035596",
            "instruction": "pop r15"
          },
          {
            "addr": "141035598",
            "instruction": "pop rbp"
          },
          {
            "addr": "141035599",
            "instruction": "retn"
          },
          {
            "addr": "1410355a0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1410355A0"
          },
          {
            "addr": "1410355a5",
            "instruction": "push rbp"
          },
          {
            "addr": "1410355a6",
            "instruction": "push r15"
          },
          {
            "addr": "1410355a8",
            "instruction": "push r14"
          },
          {
            "addr": "1410355aa",
            "instruction": "push r13"
          },
          {
            "addr": "1410355ac",
            "instruction": "push r12"
          },
          {
            "addr": "1410355ae",
            "instruction": "push rsi"
          },
          {
            "addr": "1410355af",
            "instruction": "push rdi"
          },
          {
            "addr": "1410355b0",
            "instruction": "push rbx"
          },
          {
            "addr": "1410355b1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "1410355b5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1410355bc",
            "instruction": "lea rcx, [rbp+1E0h+var_110]"
          },
          {
            "addr": "1410355c3",
            "instruction": "call sub_1408BBFE0",
            "refs": [
              {
                "addr": "0x1408bbfe0",
                "name": "sub_1408BBFE0"
              }
            ]
          },
          {
            "addr": "1410355c8",
            "instruction": "nop"
          },
          {
            "addr": "1410355c9",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "1410355cd",
            "instruction": "pop rbx"
          },
          {
            "addr": "1410355ce",
            "instruction": "pop rdi"
          },
          {
            "addr": "1410355cf",
            "instruction": "pop rsi"
          },
          {
            "addr": "1410355d0",
            "instruction": "pop r12"
          },
          {
            "addr": "1410355d2",
            "instruction": "pop r13"
          },
          {
            "addr": "1410355d4",
            "instruction": "pop r14"
          },
          {
            "addr": "1410355d6",
            "instruction": "pop r15"
          },
          {
            "addr": "1410355d8",
            "instruction": "pop rbp"
          },
          {
            "addr": "1410355d9",
            "instruction": "retn"
          },
          {
            "addr": "1410355e0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_1410355E0"
          },
          {
            "addr": "1410355e5",
            "instruction": "push rbp"
          },
          {
            "addr": "1410355e6",
            "instruction": "push r15"
          },
          {
            "addr": "1410355e8",
            "instruction": "push r14"
          },
          {
            "addr": "1410355ea",
            "instruction": "push r13"
          },
          {
            "addr": "1410355ec",
            "instruction": "push r12"
          },
          {
            "addr": "1410355ee",
            "instruction": "push rsi"
          },
          {
            "addr": "1410355ef",
            "instruction": "push rdi"
          },
          {
            "addr": "1410355f0",
            "instruction": "push rbx"
          },
          {
            "addr": "1410355f1",
            "instruction": "sub rsp, 28h"
          },
          {
            "addr": "1410355f5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "1410355fc",
            "instruction": "lea rcx, [rbp+1E0h+var_60]"
          },
          {
            "addr": "141035603",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "141035608",
            "instruction": "nop"
          },
          {
            "addr": "141035609",
            "instruction": "add rsp, 28h"
          },
          {
            "addr": "14103560d",
            "instruction": "pop rbx"
          },
          {
            "addr": "14103560e",
            "instruction": "pop rdi"
          },
          {
            "addr": "14103560f",
            "instruction": "pop rsi"
          },
          {
            "addr": "141035610",
            "instruction": "pop r12"
          },
          {
            "addr": "141035612",
            "instruction": "pop r13"
          },
          {
            "addr": "141035614",
            "instruction": "pop r14"
          },
          {
            "addr": "141035616",
            "instruction": "pop r15"
          },
          {
            "addr": "141035618",
            "instruction": "pop rbp"
          },
          {
            "addr": "141035619",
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
            "name": "var_230",
            "offset": "0x30",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_1F0",
            "offset": "0x70",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1E0",
            "offset": "0x80",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1D0",
            "offset": "0x90",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1C0",
            "offset": "0xa0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1B0",
            "offset": "0xb0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_1A0",
            "offset": "0xc0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_190",
            "offset": "0xd0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_180",
            "offset": "0xe0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_168",
            "offset": "0xf8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_158",
            "offset": "0x108",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_148",
            "offset": "0x118",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_138",
            "offset": "0x128",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_128",
            "offset": "0x138",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_120",
            "offset": "0x140",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_118",
            "offset": "0x148",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x150",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_100",
            "offset": "0x160",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_F0",
            "offset": "0x170",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x180",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x190",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "Size",
            "offset": "0x1a0",
            "size": "0x10",
            "type": "size_t[2]"
          },
          {
            "name": "var_B0",
            "offset": "0x1b0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x1c0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_90",
            "offset": "0x1d0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_80",
            "offset": "0x1e0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_70",
            "offset": "0x1f0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_60",
            "offset": "0x200",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x210",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_40",
            "offset": "0x220",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x260",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x268",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x278",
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
      "instruction_count": 400,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
