# NetherNet assembly 0x142970920 offset 240

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x142970920",
  "asm": {
    "name": "sub_142970920",
    "start_ea": "0x142970920",
    "segment": ".text",
    "lines": [
      {
        "addr": "142970dee",
        "instruction": "nop"
      },
      {
        "addr": "142970def",
        "instruction": "mov rsi, [rbp+370h+var_98]"
      },
      {
        "addr": "142970df6",
        "instruction": "jmp loc_1429713E4",
        "refs": [
          {
            "addr": "0x1429713e4",
            "name": "loc_1429713E4"
          }
        ]
      },
      {
        "addr": "142970dfb",
        "instruction": "mov dword ptr [rbp+370h+var_260], 0Ah",
        "label": "loc_142970DFB"
      },
      {
        "addr": "142970e05",
        "instruction": "lea rax, off_1538F9CA0",
        "refs": [
          {
            "addr": "0x1538f9ca0",
            "name": "off_1538F9CA0"
          }
        ]
      },
      {
        "addr": "142970e0c",
        "instruction": "mov qword ptr [rbp+370h+var_260+8], rax"
      },
      {
        "addr": "142970e13",
        "instruction": "lea rcx, [rbp+370h+var_368]",
        "label": "loc_142970E13"
      },
      {
        "addr": "142970e17",
        "instruction": "lea rdx, [rbp+370h+var_260]"
      },
      {
        "addr": "142970e1e",
        "instruction": "call sub_1429726D0",
        "refs": [
          {
            "addr": "0x1429726d0",
            "name": "sub_1429726D0"
          }
        ]
      },
      {
        "addr": "142970e23",
        "instruction": "nop"
      },
      {
        "addr": "142970e24",
        "instruction": "jmp loc_1429712B8",
        "refs": [
          {
            "addr": "0x1429712b8",
            "name": "loc_1429712B8"
          }
        ]
      },
      {
        "addr": "142970e29",
        "instruction": "xorps xmm0, xmm0",
        "label": "loc_142970E29"
      },
      {
        "addr": "142970e2c",
        "instruction": "movaps [rbp+370h+var_70], xmm0"
      },
      {
        "addr": "142970e33",
        "instruction": "mov qword ptr [rbp+370h+var_60], 0"
      },
      {
        "addr": "142970e3e",
        "instruction": "mov qword ptr [rbp+370h+var_60+8], 0Fh"
      },
      {
        "addr": "142970e49",
        "instruction": "lea rsi, [rbp+370h+var_110]"
      },
      {
        "addr": "142970e50",
        "instruction": "lea rdx, [rbp+370h+var_2D0]"
      },
      {
        "addr": "142970e57",
        "instruction": "lea r8, [rbp+370h+var_2B0]"
      },
      {
        "addr": "142970e5e",
        "instruction": "lea r9, [rbp+370h+var_70]"
      },
      {
        "addr": "142970e65",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142970e68",
        "instruction": "call sub_142963FC0",
        "refs": [
          {
            "addr": "0x142963fc0",
            "name": "sub_142963FC0"
          }
        ]
      },
      {
        "addr": "142970e6d",
        "instruction": "nop"
      },
      {
        "addr": "142970e6e",
        "instruction": "mov rax, qword ptr [rbp+370h+var_100]"
      },
      {
        "addr": "142970e75",
        "instruction": "cmp qword ptr [rbp+370h+var_100+8], 10h"
      },
      {
        "addr": "142970e7d",
        "instruction": "jb short loc_142970E86",
        "refs": [
          {
            "addr": "0x142970e86",
            "name": "loc_142970E86"
          }
        ]
      },
      {
        "addr": "142970e7f",
        "instruction": "mov rsi, [rbp+370h+var_110]"
      },
      {
        "addr": "142970e86",
        "instruction": "mov [rsp+3F0h+var_3C8], r12",
        "label": "loc_142970E86"
      },
      {
        "addr": "142970e8b",
        "instruction": "mov [rsp+3F0h+Reserved], rax"
      },
      {
        "addr": "142970e90",
        "instruction": "lea rdx, [rbp+370h+var_260]"
      },
      {
        "addr": "142970e97",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "142970e9a",
        "instruction": "lea r8, [rdi+140h]"
      },
      {
        "addr": "142970ea1",
        "instruction": "mov r9, rsi"
      },
      {
        "addr": "142970ea4",
        "instruction": "call sub_14296F1C0",
        "refs": [
          {
            "addr": "0x14296f1c0",
            "name": "sub_14296F1C0"
          }
        ]
      },
      {
        "addr": "142970ea9",
        "instruction": "nop"
      },
      {
        "addr": "142970eaa",
        "instruction": "movups xmm0, [rbp+370h+var_260]"
      },
      {
        "addr": "142970eb1",
        "instruction": "movaps [rbp+370h+var_180], xmm0"
      },
      {
        "addr": "142970eb8",
        "instruction": "add rdi, 0C0h"
      },
      {
        "addr": "142970ebf",
        "instruction": "mov rax, [rbp+370h+var_160]"
      },
      {
        "addr": "142970ec6",
        "instruction": "mov qword ptr [rbp+370h+var_240], rax"
      },
      {
        "addr": "142970ecd",
        "instruction": "movaps xmm1, [rbp+370h+var_170]"
      },
      {
        "addr": "142970ed4",
        "instruction": "movaps [rbp+370h+var_250], xmm1"
      },
      {
        "addr": "142970edb",
        "instruction": "movaps [rbp+370h+var_260], xmm0"
      },
      {
        "addr": "142970ee2",
        "instruction": "lea rax, [rbp+370h+var_158]"
      },
      {
        "addr": "142970ee9",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142970eec",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142970ef0",
        "instruction": "movups [rbp+370h+var_240+8], xmm0"
      },
      {
        "addr": "142970ef7",
        "instruction": "movups [rbp+370h+var_230+8], xmm1"
      },
      {
        "addr": "142970efe",
        "instruction": "mov [rbp+370h+var_148], 0"
      },
      {
        "addr": "142970f09",
        "instruction": "mov [rbp+370h+var_140], 0Fh"
      },
      {
        "addr": "142970f14",
        "instruction": "mov byte ptr [rbp+370h+var_158], 0"
      },
      {
        "addr": "142970f1b",
        "instruction": "lea rax, [rbp+370h+Src]"
      },
      {
        "addr": "142970f22",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142970f25",
        "instruction": "movups xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142970f29",
        "instruction": "movups [rbp+370h+var_220+8], xmm0"
      },
      {
        "addr": "142970f30",
        "instruction": "movups [rbp+370h+var_210+8], xmm1"
      },
      {
        "addr": "142970f37",
        "instruction": "mov qword ptr [rbp+370h+var_128], 0"
      },
      {
        "addr": "142970f42",
        "instruction": "mov qword ptr [rbp+370h+var_128+8], 0Fh"
      },
      {
        "addr": "142970f4d",
        "instruction": "mov byte ptr [rbp+370h+Src], 0"
      },
      {
        "addr": "142970f54",
        "instruction": "mov byte ptr [rbp+370h+var_1F8], 0"
      },
      {
        "addr": "142970f5b",
        "instruction": "lea rdx, [rbp+370h+var_260]",
        "label": "loc_142970F5B"
      },
      {
        "addr": "142970f62",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142970f65",
        "instruction": "call sub_1409151A0",
        "refs": [
          {
            "addr": "0x1409151a0",
            "name": "sub_1409151A0"
          }
        ]
      },
      {
        "addr": "142970f6a",
        "instruction": "nop"
      },
      {
        "addr": "142970f6b",
        "instruction": "movsx rcx, byte ptr [rbp+370h+var_1F8]"
      },
      {
        "addr": "142970f73",
        "instruction": "inc rcx"
      },
      {
        "addr": "142970f76",
        "instruction": "lea rdx, [rbp+370h+var_260]"
      },
      {
        "addr": "142970f7d",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "142970f82",
        "instruction": "mov rax, qword ptr [rbp+370h+var_100+8]"
      },
      {
        "addr": "142970f89",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142970f8d",
        "instruction": "jb loc_1429712B8",
        "refs": [
          {
            "addr": "0x1429712b8",
            "name": "loc_1429712B8"
          }
        ]
      },
      {
        "addr": "142970f93",
        "instruction": "mov rcx, [rbp+370h+var_110]"
      },
      {
        "addr": "142970f9a",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142970f9e",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142970fa5",
        "instruction": "jb short loc_142970FC6",
        "refs": [
          {
            "addr": "0x142970fc6",
            "name": "loc_142970FC6"
          }
        ]
      },
      {
        "addr": "142970fa7",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142970fab",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142970faf",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142970fb2",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142970fb6",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142970fbc",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142970fc0",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142970fc3",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142970fc6",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142970FC6",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142970fcb",
        "instruction": "jmp loc_1429712B8",
        "refs": [
          {
            "addr": "0x1429712b8",
            "name": "loc_1429712B8"
          }
        ]
      },
      {
        "addr": "142970fd0",
        "instruction": "mov r9, 0B2F4FC0794908CF3h",
        "label": "loc_142970FD0"
      },
      {
        "addr": "142970fda",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142970fdd",
        "instruction": "imul r9"
      },
      {
        "addr": "142970fe0",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "142970fe3",
        "instruction": "add r8, rcx"
      },
      {
        "addr": "142970fe6",
        "instruction": "mov rax, r8"
      },
      {
        "addr": "142970fe9",
        "instruction": "shr rax, 3Fh"
      },
      {
        "addr": "142970fed",
        "instruction": "sar r8, 18h"
      },
      {
        "addr": "142970ff1",
        "instruction": "add r8, rax"
      },
      {
        "addr": "142970ff4",
        "instruction": "imul rax, r8, 16E3600h"
      },
      {
        "addr": "142970ffb",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "142970ffe",
        "instruction": "imul rcx, 3B9ACA00h"
      },
      {
        "addr": "142971005",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "142971008",
        "instruction": "imul r9"
      },
      {
        "addr": "14297100b",
        "instruction": "imul rax, r8, 3B9ACA00h"
      },
      {
        "addr": "142971012",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "142971015",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "142971018",
        "instruction": "shr rcx, 3Fh"
      },
      {
        "addr": "14297101c",
        "instruction": "sar rdx, 18h"
      },
      {
        "addr": "142971020",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "142971023",
        "instruction": "add rdx, rax"
      },
      {
        "addr": "142971026",
        "instruction": "jmp short loc_14297106E",
        "refs": [
          {
            "addr": "0x14297106e",
            "name": "loc_14297106E"
          }
        ]
      },
      {
        "addr": "142971028",
        "instruction": "mov rcx, rax",
        "label": "loc_142971028"
      },
      {
        "addr": "14297102b",
        "instruction": "or rcx, r15"
      },
      {
        "addr": "14297102e",
        "instruction": "shr rcx, 20h"
      },
      {
        "addr": "142971032",
        "instruction": "jz short loc_14297103B",
        "refs": [
          {
            "addr": "0x14297103b",
            "name": "loc_14297103B"
          }
        ]
      },
      {
        "addr": "142971034",
        "instruction": "cqo"
      },
      {
        "addr": "142971036",
        "instruction": "idiv r15"
      },
      {
        "addr": "142971039",
        "instruction": "jmp short loc_142971040",
        "refs": [
          {
            "addr": "0x142971040",
            "name": "loc_142971040"
          }
        ]
      },
      {
        "addr": "14297103b",
        "instruction": "xor edx, edx",
        "label": "loc_14297103B"
      },
      {
        "addr": "14297103d",
        "instruction": "div r15d"
      },
      {
        "addr": "142971040",
        "instruction": "imul rcx, rax, 3B9ACA00h",
        "label": "loc_142971040"
      },
      {
        "addr": "142971047",
        "instruction": "imul rax, rdx, 3B9ACA00h"
      },
      {
        "addr": "14297104e",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142971051",
        "instruction": "or rdx, r15"
      },
      {
        "addr": "142971054",
        "instruction": "shr rdx, 20h"
      },
      {
        "addr": "142971058",
        "instruction": "jz short loc_142971064",
        "refs": [
          {
            "addr": "0x142971064",
            "name": "loc_142971064"
          }
        ]
      },
      {
        "addr": "14297105a",
        "instruction": "cqo"
      },
      {
        "addr": "14297105c",
        "instruction": "idiv r15"
      },
      {
        "addr": "14297105f",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142971062",
        "instruction": "jmp short loc_14297106B",
        "refs": [
          {
            "addr": "0x14297106b",
            "name": "loc_14297106B"
          }
        ]
      },
      {
        "addr": "142971064",
        "instruction": "xor edx, edx",
        "label": "loc_142971064"
      },
      {
        "addr": "142971066",
        "instruction": "div r15d"
      },
      {
        "addr": "142971069",
        "instruction": "mov edx, eax"
      },
      {
        "addr": "14297106b",
        "instruction": "add rdx, rcx",
        "label": "loc_14297106B"
      },
      {
        "addr": "14297106e",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_2B0]",
        "label": "loc_14297106E"
      },
      {
        "addr": "142971075",
        "instruction": "mov r8, qword ptr [rbp+370h+var_2B0+8]"
      },
      {
        "addr": "14297107c",
        "instruction": "movzx r11d, byte ptr [rbp+370h+var_2A0]"
      },
      {
        "addr": "142971084",
        "instruction": "mov eax, dword ptr [rbp+370h+var_2A0+1]"
      },
      {
        "addr": "14297108a",
        "instruction": "mov dword ptr [rbp+370h+var_88], eax"
      },
      {
        "addr": "142971090",
        "instruction": "mov eax, dword ptr [rbp+370h+var_2A0+4]"
      },
      {
        "addr": "142971096",
        "instruction": "mov dword ptr [rbp+370h+var_88+3], eax"
      },
      {
        "addr": "14297109c",
        "instruction": "mov r9, qword ptr [rbp+370h+var_2D0]"
      },
      {
        "addr": "1429710a3",
        "instruction": "mov r10, qword ptr [rbp+370h+var_2D0+8]"
      },
      {
        "addr": "1429710aa",
        "instruction": "movzx r14d, byte ptr [rbp+370h+var_2C0]"
      },
      {
        "addr": "1429710b2",
        "instruction": "mov eax, dword ptr [rbp+370h+var_2C0+1]"
      },
      {
        "addr": "1429710b8",
        "instruction": "mov dword ptr [rbp+370h+var_80], eax"
      },
      {
        "addr": "1429710be",
        "instruction": "mov eax, dword ptr [rbp+370h+var_2C0+4]"
      },
      {
        "addr": "1429710c4",
        "instruction": "mov dword ptr [rbp+370h+var_80+3], eax"
      },
      {
        "addr": "1429710ca",
        "instruction": "cmp qword ptr [rdi+1E8h], 3Fh ; '?'"
      },
      {
        "addr": "1429710d2",
        "instruction": "ja loc_14297124B",
        "refs": [
          {
            "addr": "0x14297124b",
            "name": "loc_14297124B"
          }
        ]
      },
      {
        "addr": "1429710d8",
        "instruction": "mov rax, [rdi+210h]"
      },
      {
        "addr": "1429710df",
        "instruction": "cmp rax, 0FFFFFFFFFFFFFFFFh"
      },
      {
        "addr": "1429710e3",
        "instruction": "jz loc_14297124B",
        "refs": [
          {
            "addr": "0x14297124b",
            "name": "loc_14297124B"
          }
        ]
      },
      {
        "addr": "1429710e9",
        "instruction": "mov [rbp+370h+var_2D8], rdx"
      },
      {
        "addr": "1429710f0",
        "instruction": "cmp qword ptr [rdi+208h], 0"
      },
      {
        "addr": "1429710f8",
        "instruction": "mov [rbp+370h+var_50], r9"
      },
      {
        "addr": "1429710ff",
        "instruction": "mov [rbp+370h+var_78], rcx"
      },
      {
        "addr": "142971106",
        "instruction": "mov [rbp+370h+var_270], r8"
      },
      {
        "addr": "14297110d",
        "instruction": "mov [rbp+370h+var_268], r10"
      },
      {
        "addr": "142971114",
        "instruction": "mov [rbp+370h+var_42], r11b"
      },
      {
        "addr": "14297111b",
        "instruction": "mov byte ptr [rbp+370h+var_90], r14b"
      },
      {
        "addr": "142971122",
        "instruction": "jnz loc_1429711D6",
        "refs": [
          {
            "addr": "0x1429711d6",
            "name": "loc_1429711D6"
          }
        ]
      },
      {
        "addr": "142971128",
        "instruction": "lea r13, off_150373748",
        "refs": [
          {
            "addr": "0x150373748",
            "name": "off_150373748"
          }
        ]
      },
      {
        "addr": "14297112f",
        "instruction": "lea r12, off_1503737B0",
        "refs": [
          {
            "addr": "0x1503737b0",
            "name": "off_1503737B0"
          }
        ]
      },
      {
        "addr": "142971136",
        "instruction": "lea rbx, [rbp+370h+var_300]"
      },
      {
        "addr": "14297113a",
        "instruction": "lea r14, [rbp+370h+var_260]"
      },
      {
        "addr": "142971141",
        "instruction": "lea r15, [rbp+370h+var_110]"
      },
      {
        "addr": "142971148",
        "instruction": "nop dword ptr [rax+rax+00000000h]"
      },
      {
        "addr": "142971150",
        "instruction": "mov qword ptr [rbp+370h+var_260], r13",
        "label": "loc_142971150"
      },
      {
        "addr": "142971157",
        "instruction": "call sub_141DBE940",
        "label": "loc_142971157",
        "refs": [
          {
            "addr": "0x141dbe940",
            "name": "sub_141DBE940"
          }
        ]
      },
      {
        "addr": "14297115c",
        "instruction": "nop"
      },
      {
        "addr": "14297115d",
        "instruction": "mov qword ptr [rbp+370h+var_260+8], r12"
      },
      {
        "addr": "142971164",
        "instruction": "mov [rbp+370h+var_300], 0"
      },
      {
        "addr": "14297116c",
        "instruction": "mov [rbp+370h+var_110], rbx"
      },
      {
        "addr": "142971173",
        "instruction": "mov [rbp+370h+var_110+8], 8"
      },
      {
        "addr": "14297117e",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142971181",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "142971184",
        "instruction": "xor r8d, r8d"
      },
      {
        "addr": "142971187",
        "instruction": "call sub_141DC95F0",
        "refs": [
          {
            "addr": "0x141dc95f0",
            "name": "sub_141DC95F0"
          }
        ]
      },
      {
        "addr": "14297118c",
        "instruction": "mov rax, [rbp+370h+var_300]"
      },
      {
        "addr": "142971190",
        "instruction": "mov [rdi+208h], rax"
      },
      {
        "addr": "142971197",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297119a",
        "instruction": "jz short loc_142971150",
        "refs": [
          {
            "addr": "0x142971150",
            "name": "loc_142971150"
          }
        ]
      },
      {
        "addr": "14297119c",
        "instruction": "mov rax, [rdi+210h]"
      },
      {
        "addr": "1429711a3",
        "instruction": "lea rbx, [rdi-138h]"
      },
      {
        "addr": "1429711aa",
        "instruction": "mov rcx, [rbp+370h+var_78]"
      },
      {
        "addr": "1429711b1",
        "instruction": "mov r8, [rbp+370h+var_270]"
      },
      {
        "addr": "1429711b8",
        "instruction": "mov r9, [rbp+370h+var_50]"
      },
      {
        "addr": "1429711bf",
        "instruction": "mov r10, [rbp+370h+var_268]"
      },
      {
        "addr": "1429711c6",
        "instruction": "movzx r11d, [rbp+370h+var_42]"
      },
      {
        "addr": "1429711ce",
        "instruction": "movzx r14d, byte ptr [rbp+370h+var_90]"
      },
      {
        "addr": "1429711d6",
        "instruction": "inc rax",
        "label": "loc_1429711D6"
      },
      {
        "addr": "1429711d9",
        "instruction": "mov [rbp+370h+var_A0], rax"
      },
      {
        "addr": "1429711e0",
        "instruction": "mov [rdi+210h], rax"
      },
      {
        "addr": "1429711e7",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429711ea",
        "instruction": "movaps [rbp+370h+var_290], xmm0"
      },
      {
        "addr": "1429711f1",
        "instruction": "movaps [rbp+370h+var_280], xmm0"
      },
      {
        "addr": "1429711f8",
        "instruction": "mov r15, qword ptr [rbp+370h+var_128]"
      },
      {
        "addr": "1429711ff",
        "instruction": "cmp qword ptr [rbp+370h+var_128+8], 10h"
      },
      {
        "addr": "142971207",
        "instruction": "lea rax, [rbp+370h+Src]"
      },
      {
        "addr": "14297120e",
        "instruction": "jb short loc_142971217",
        "refs": [
          {
            "addr": "0x142971217",
            "name": "loc_142971217"
          }
        ]
      },
      {
        "addr": "142971210",
        "instruction": "mov rax, qword ptr [rbp+370h+Src]"
      },
      {
        "addr": "142971217",
        "instruction": "test r15, r15",
        "label": "loc_142971217"
      },
      {
        "addr": "14297121a",
        "instruction": "js loc_14297215E",
        "refs": [
          {
            "addr": "0x14297215e",
            "name": "loc_14297215E"
          }
        ]
      },
      {
        "addr": "142971220",
        "instruction": "cmp r15, 0Fh"
      },
      {
        "addr": "142971224",
        "instruction": "ja loc_142971437",
        "refs": [
          {
            "addr": "0x142971437",
            "name": "loc_142971437"
          }
        ]
      },
      {
        "addr": "14297122a",
        "instruction": "mov qword ptr [rbp+370h+var_280], r15"
      },
      {
        "addr": "142971231",
        "instruction": "mov qword ptr [rbp+370h+var_280+8], 0Fh"
      },
      {
        "addr": "14297123c",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "14297123f",
        "instruction": "movaps [rbp+370h+var_290], xmm0"
      },
      {
        "addr": "142971246",
        "instruction": "jmp loc_1429714FB",
        "refs": [
          {
            "addr": "0x1429714fb",
            "name": "loc_1429714FB"
          }
        ]
      },
      {
        "addr": "14297124b",
        "instruction": "mov dword ptr [rbp+370h+var_260], 77h ; 'w'",
        "label": "loc_14297124B"
      },
      {
        "addr": "142971255",
        "instruction": "lea rax, off_1502723F0",
        "refs": [
          {
            "addr": "0x1502723f0",
            "name": "off_1502723F0"
          }
        ]
      },
      {
        "addr": "14297125c",
        "instruction": "mov qword ptr [rbp+370h+var_260+8], rax"
      },
      {
        "addr": "142971263",
        "instruction": "mov [rbp+370h+var_1F0], 1"
      },
      {
        "addr": "14297126a",
        "instruction": "mov eax, dword ptr [rbp+370h+var_260]",
        "label": "loc_14297126A"
      },
      {
        "addr": "142971270",
        "instruction": "mov dword ptr [rbp+370h+var_110], eax"
      },
      {
        "addr": "142971276",
        "instruction": "mov eax, dword ptr [rbp+370h+var_260+4]"
      },
      {
        "addr": "14297127c",
        "instruction": "mov dword ptr [rbp+370h+var_110+4], eax"
      },
      {
        "addr": "142971282",
        "instruction": "mov rax, qword ptr [rbp+370h+var_260+8]"
      },
      {
        "addr": "142971289",
        "instruction": "mov [rbp+370h+var_110+8], rax"
      },
      {
        "addr": "142971290",
        "instruction": "lea rcx, [rbp+370h+var_368]",
        "label": "loc_142971290"
      },
      {
        "addr": "142971294",
        "instruction": "lea rdx, [rbp+370h+var_110]"
      },
      {
        "addr": "14297129b",
        "instruction": "call sub_1429726D0",
        "refs": [
          {
            "addr": "0x1429726d0",
            "name": "sub_1429726D0"
          }
        ]
      },
      {
        "addr": "1429712a0",
        "instruction": "nop"
      },
      {
        "addr": "1429712a1",
        "instruction": "movsx rcx, [rbp+370h+var_1F0]",
        "label": "loc_1429712A1"
      },
      {
        "addr": "1429712a9",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429712ac",
        "instruction": "lea rdx, [rbp+370h+var_260]"
      },
      {
        "addr": "1429712b3",
        "instruction": "call sub_1429A02C0",
        "refs": [
          {
            "addr": "0x1429a02c0",
            "name": "sub_1429A02C0"
          }
        ]
      },
      {
        "addr": "1429712b8",
        "instruction": "mov rax, [rbp+370h+var_3A0]",
        "label": "loc_1429712B8"
      },
      {
        "addr": "1429712bc",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429712c0",
        "instruction": "mov rsi, [rbp+370h+var_98]"
      },
      {
        "addr": "1429712c7",
        "instruction": "jb short loc_1429712FE",
        "refs": [
          {
            "addr": "0x1429712fe",
            "name": "loc_1429712FE"
          }
        ]
      },
      {
        "addr": "1429712c9",
        "instruction": "mov rcx, [rbp+370h+var_3B8]"
      },
      {
        "addr": "1429712cd",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1429712d1",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429712d8",
        "instruction": "jb short loc_1429712F9",
        "refs": [
          {
            "addr": "0x1429712f9",
            "name": "loc_1429712F9"
          }
        ]
      },
      {
        "addr": "1429712da",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "1429712de",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429712e2",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "1429712e5",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429712e9",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "1429712ef",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "1429712f3",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429712f6",
        "instruction": "mov rcx, r8"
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
        "name": "var_3C8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3A0",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_368",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_360",
        "offset": "0xf8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_350",
        "offset": "0x108",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_348",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_340",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_338",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_330",
        "offset": "0x128",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_32F",
        "offset": "0x129",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_328",
        "offset": "0x130",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_320",
        "offset": "0x138",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_310",
        "offset": "0x148",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_300",
        "offset": "0x158",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F8",
        "offset": "0x160",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F0",
        "offset": "0x168",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2E8",
        "offset": "0x170",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E7",
        "offset": "0x171",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_2E0",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D0",
        "offset": "0x188",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0x198",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2B0",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2A0",
        "offset": "0x1b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_280",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_270",
        "offset": "0x1e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_268",
        "offset": "0x1f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_260",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_250",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_240",
        "offset": "0x218",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x238",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_210",
        "offset": "0x248",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0x268",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1A0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_198",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x2c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_180",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_160",
        "offset": "0x2f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0x300",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_148",
        "offset": "0x310",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Src",
        "offset": "0x320",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x330",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_110",
        "offset": "0x348",
        "size": "0x10",
        "type": "void *[2]"
      },
      {
        "name": "var_100",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x368",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x390",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x3b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_A0",
        "offset": "0x3b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3d0",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_80",
        "offset": "0x3d8",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_78",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x3e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_60",
        "offset": "0x3f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x408",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_42",
        "offset": "0x416",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_41",
        "offset": "0x417",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_40",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x458",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x460",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x470",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "unsigned __int64",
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
        "type": "__int128 *"
      },
      {
        "name": "arg3",
        "type": "_OWORD *"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1739,
  "cursor": {
    "next": 480
  }
}
```
