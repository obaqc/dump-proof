# Complete paginated delivery-path assembly

Windows Client 26.70.i64; session ab1c78d6; AMD64. Each returned line-array length checked against instruction_count; advancing cursors and final done checked.

```json
{
  "addr": "0x143EE01A0",
  "pages": [
    {
      "addr": "0x143EE01A0",
      "asm": {
        "name": "sub_143EE01A0",
        "start_ea": "0x143ee01a0",
        "segment": ".text",
        "lines": [
          {
            "addr": "143ee01a0",
            "instruction": "push rbp",
            "label": "sub_143EE01A0"
          },
          {
            "addr": "143ee01a1",
            "instruction": "push r15"
          },
          {
            "addr": "143ee01a3",
            "instruction": "push r14"
          },
          {
            "addr": "143ee01a5",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee01a6",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee01a7",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee01a8",
            "instruction": "sub rsp, 98h"
          },
          {
            "addr": "143ee01af",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "143ee01b7",
            "instruction": "movaps [rbp+40h+var_40], xmm6"
          },
          {
            "addr": "143ee01bb",
            "instruction": "mov [rbp+40h+var_48], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "143ee01c3",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "143ee01c6",
            "instruction": "mov rdi, rcx"
          },
          {
            "addr": "143ee01c9",
            "instruction": "call sub_1479C1AF0",
            "refs": [
              {
                "addr": "0x1479c1af0",
                "name": "sub_1479C1AF0"
              }
            ]
          },
          {
            "addr": "143ee01ce",
            "instruction": "lea rax, off_15045BEC0",
            "refs": [
              {
                "addr": "0x15045bec0",
                "name": "off_15045BEC0"
              }
            ]
          },
          {
            "addr": "143ee01d5",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "143ee01d8",
            "instruction": "lea rax, off_15045C730",
            "refs": [
              {
                "addr": "0x15045c730",
                "name": "off_15045C730"
              }
            ]
          },
          {
            "addr": "143ee01df",
            "instruction": "mov [rdi+2C0h], rax"
          },
          {
            "addr": "143ee01e6",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee01e9",
            "instruction": "mov [rbp+40h+var_58], rdi"
          },
          {
            "addr": "143ee01ed",
            "instruction": "movups xmmword ptr [rdi+2C8h], xmm0"
          },
          {
            "addr": "143ee01f4",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee01fb",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee01fe",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee0202",
            "instruction": "mov edx, 88h",
            "label": "loc_143EE0202"
          },
          {
            "addr": "143ee0207",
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
            "addr": "143ee020d",
            "instruction": "nop"
          },
          {
            "addr": "143ee020e",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "143ee0211",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee0214",
            "instruction": "jz loc_143EE067F",
            "refs": [
              {
                "addr": "0x143ee067f",
                "name": "loc_143EE067F"
              }
            ]
          },
          {
            "addr": "143ee021a",
            "instruction": "mov rax, [rbp+40h+var_58]",
            "label": "loc_143EE021A"
          },
          {
            "addr": "143ee021e",
            "instruction": "lea rcx, [rax+2C8h]"
          },
          {
            "addr": "143ee0225",
            "instruction": "mov [rbp+40h+var_A0], rcx"
          },
          {
            "addr": "143ee0229",
            "instruction": "mov [rdi], rdi"
          },
          {
            "addr": "143ee022c",
            "instruction": "mov [rdi+8], rdi"
          },
          {
            "addr": "143ee0230",
            "instruction": "mov [rdi+10h], rdi"
          },
          {
            "addr": "143ee0234",
            "instruction": "mov word ptr [rdi+18h], 101h"
          },
          {
            "addr": "143ee023a",
            "instruction": "mov [rax+2C8h], rdi"
          },
          {
            "addr": "143ee0241",
            "instruction": "lea rcx, [rax+2D8h]"
          },
          {
            "addr": "143ee0248",
            "instruction": "mov [rbp+40h+var_98], rcx"
          },
          {
            "addr": "143ee024c",
            "instruction": "lea rcx, [rax+2F8h]"
          },
          {
            "addr": "143ee0253",
            "instruction": "mov [rbp+40h+var_90], rcx"
          },
          {
            "addr": "143ee0257",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee025a",
            "instruction": "movups xmmword ptr [rax+2F8h], xmm0"
          },
          {
            "addr": "143ee0261",
            "instruction": "mov qword ptr [rax+308h], 0"
          },
          {
            "addr": "143ee026c",
            "instruction": "movups xmmword ptr [rax+2D8h], xmm0"
          },
          {
            "addr": "143ee0273",
            "instruction": "movups xmmword ptr [rax+2E4h], xmm0"
          },
          {
            "addr": "143ee027a",
            "instruction": "mov qword ptr [rax+310h], 0Fh"
          },
          {
            "addr": "143ee0285",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee028c",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee028f",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee0293",
            "instruction": "mov edx, 30h ; '0'",
            "label": "loc_143EE0293"
          },
          {
            "addr": "143ee0298",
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
            "addr": "143ee029e",
            "instruction": "nop"
          },
          {
            "addr": "143ee029f",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "143ee02a2",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee02a5",
            "instruction": "jz loc_143EE068F",
            "refs": [
              {
                "addr": "0x143ee068f",
                "name": "loc_143EE068F"
              }
            ]
          },
          {
            "addr": "143ee02ab",
            "instruction": "mov rcx, [rbp+40h+var_58]",
            "label": "loc_143EE02AB"
          },
          {
            "addr": "143ee02af",
            "instruction": "lea rax, [rcx+318h]"
          },
          {
            "addr": "143ee02b6",
            "instruction": "mov [rbp+40h+var_88], rax"
          },
          {
            "addr": "143ee02ba",
            "instruction": "mov [rdi], rcx"
          },
          {
            "addr": "143ee02bd",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee02c0",
            "instruction": "movups xmmword ptr [rdi+8], xmm0"
          },
          {
            "addr": "143ee02c4",
            "instruction": "movups xmmword ptr [rdi+18h], xmm0"
          },
          {
            "addr": "143ee02c8",
            "instruction": "mov qword ptr [rdi+28h], 0"
          },
          {
            "addr": "143ee02d0",
            "instruction": "mov [rcx+318h], rdi"
          },
          {
            "addr": "143ee02d7",
            "instruction": "mov byte ptr [rcx+330h], 0"
          },
          {
            "addr": "143ee02de",
            "instruction": "movups xmm1, cs:xmmword_1539DF030",
            "refs": [
              {
                "addr": "0x1539df030",
                "name": "xmmword_1539DF030"
              }
            ]
          },
          {
            "addr": "143ee02e5",
            "instruction": "movups xmmword ptr [rcx+338h], xmm1"
          },
          {
            "addr": "143ee02ec",
            "instruction": "movups xmmword ptr [rcx+348h], xmm0"
          },
          {
            "addr": "143ee02f3",
            "instruction": "movups xmmword ptr [rcx+358h], xmm0"
          },
          {
            "addr": "143ee02fa",
            "instruction": "movups xmmword ptr [rcx+368h], xmm0"
          },
          {
            "addr": "143ee0301",
            "instruction": "movups xmmword ptr [rcx+378h], xmm0"
          },
          {
            "addr": "143ee0308",
            "instruction": "movups xmmword ptr [rcx+388h], xmm0"
          },
          {
            "addr": "143ee030f",
            "instruction": "movups xmmword ptr [rcx+398h], xmm0"
          },
          {
            "addr": "143ee0316",
            "instruction": "movups xmmword ptr [rcx+3A8h], xmm0"
          },
          {
            "addr": "143ee031d",
            "instruction": "movups xmmword ptr [rcx+3B8h], xmm0"
          },
          {
            "addr": "143ee0324",
            "instruction": "mov dword ptr [rcx+3C8h], 4"
          },
          {
            "addr": "143ee032e",
            "instruction": "mov eax, [rsi+210h]"
          },
          {
            "addr": "143ee0334",
            "instruction": "mov [rcx+3D0h], eax"
          },
          {
            "addr": "143ee033a",
            "instruction": "lea rax, [rcx+3D8h]"
          },
          {
            "addr": "143ee0341",
            "instruction": "mov [rbp+40h+var_80], rax"
          },
          {
            "addr": "143ee0345",
            "instruction": "movups xmmword ptr [rcx+3E8h], xmm0"
          },
          {
            "addr": "143ee034c",
            "instruction": "movups xmmword ptr [rcx+3D8h], xmm0"
          },
          {
            "addr": "143ee0353",
            "instruction": "movups xmm0, xmmword ptr [rsi+218h]"
          },
          {
            "addr": "143ee035a",
            "instruction": "movups xmm1, xmmword ptr [rsi+228h]"
          },
          {
            "addr": "143ee0361",
            "instruction": "movups xmmword ptr [rcx+3E8h], xmm1"
          },
          {
            "addr": "143ee0368",
            "instruction": "movups xmmword ptr [rcx+3D8h], xmm0"
          },
          {
            "addr": "143ee036f",
            "instruction": "mov qword ptr [rsi+228h], 0"
          },
          {
            "addr": "143ee037a",
            "instruction": "mov qword ptr [rsi+230h], 0Fh"
          },
          {
            "addr": "143ee0385",
            "instruction": "mov byte ptr [rsi+218h], 0"
          },
          {
            "addr": "143ee038c",
            "instruction": "mov qword ptr [rcx+3F8h], 0"
          },
          {
            "addr": "143ee0397",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee039e",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee03a1",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee03a5",
            "instruction": "mov edx, 18h",
            "label": "loc_143EE03A5"
          },
          {
            "addr": "143ee03aa",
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
            "addr": "143ee03b0",
            "instruction": "nop"
          },
          {
            "addr": "143ee03b1",
            "instruction": "mov rdi, rax",
            "label": "loc_143EE03B1"
          },
          {
            "addr": "143ee03b4",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee03b7",
            "instruction": "jz loc_143EE069F",
            "refs": [
              {
                "addr": "0x143ee069f",
                "name": "loc_143EE069F"
              }
            ]
          },
          {
            "addr": "143ee03bd",
            "instruction": "mov rax, 100000001h",
            "label": "loc_143EE03BD"
          },
          {
            "addr": "143ee03c7",
            "instruction": "mov [rdi+8], rax"
          },
          {
            "addr": "143ee03cb",
            "instruction": "lea rax, off_150270C00",
            "refs": [
              {
                "addr": "0x150270c00",
                "name": "off_150270C00"
              }
            ]
          },
          {
            "addr": "143ee03d2",
            "instruction": "mov [rdi], rax"
          },
          {
            "addr": "143ee03d5",
            "instruction": "mov rax, rdi"
          },
          {
            "addr": "143ee03d8",
            "instruction": "add rax, 10h"
          },
          {
            "addr": "143ee03dc",
            "instruction": "mov byte ptr [rdi+10h], 1"
          },
          {
            "addr": "143ee03e0",
            "instruction": "mov r14, [rbp+40h+var_58]"
          },
          {
            "addr": "143ee03e4",
            "instruction": "mov [r14+400h], rax"
          },
          {
            "addr": "143ee03eb",
            "instruction": "mov [r14+408h], rdi"
          },
          {
            "addr": "143ee03f2",
            "instruction": "mov rax, [rsi+1F0h]"
          },
          {
            "addr": "143ee03f9",
            "instruction": "mov qword ptr [rsi+1F0h], 0"
          },
          {
            "addr": "143ee0404",
            "instruction": "mov [r14+410h], rax"
          },
          {
            "addr": "143ee040b",
            "instruction": "movups xmm0, xmmword ptr [rsi+1F8h]"
          },
          {
            "addr": "143ee0412",
            "instruction": "movups xmmword ptr [r14+418h], xmm0"
          },
          {
            "addr": "143ee041a",
            "instruction": "mov rax, [rsi+208h]"
          },
          {
            "addr": "143ee0421",
            "instruction": "mov [r14+428h], rax"
          },
          {
            "addr": "143ee0428",
            "instruction": "mov byte ptr [r14+430h], 0"
          },
          {
            "addr": "143ee0430",
            "instruction": "lea r15, [r14+438h]"
          },
          {
            "addr": "143ee0437",
            "instruction": "mov rbx, [rsi+238h]"
          },
          {
            "addr": "143ee043e",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee0441",
            "instruction": "movups xmmword ptr [r14+438h], xmm0"
          },
          {
            "addr": "143ee0449",
            "instruction": "mov qword ptr [r14+448h], 0"
          },
          {
            "addr": "143ee0454",
            "instruction": "mov rax, [rbx+10h]"
          },
          {
            "addr": "143ee0458",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee045b",
            "instruction": "jz short loc_143EE04AD",
            "refs": [
              {
                "addr": "0x143ee04ad",
                "name": "loc_143EE04AD"
              }
            ]
          },
          {
            "addr": "143ee045d",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "143ee0461",
            "instruction": "mov rdi, [r14+440h]"
          },
          {
            "addr": "143ee0468",
            "instruction": "movups xmm0, xmmword ptr [rbx+8]"
          },
          {
            "addr": "143ee046c",
            "instruction": "mov rax, [rbx+8]"
          },
          {
            "addr": "143ee0470",
            "instruction": "movups xmmword ptr [r14+438h], xmm0"
          },
          {
            "addr": "143ee0478",
            "instruction": "test rdi, rdi"
          },
          {
            "addr": "143ee047b",
            "instruction": "jz short loc_143EE04C3",
            "refs": [
              {
                "addr": "0x143ee04c3",
                "name": "loc_143EE04C3"
              }
            ]
          },
          {
            "addr": "143ee047d",
            "instruction": "lock dec dword ptr [rdi+8]"
          },
          {
            "addr": "143ee0481",
            "instruction": "jnz short loc_143EE04A8",
            "refs": [
              {
                "addr": "0x143ee04a8",
                "name": "loc_143EE04A8"
              }
            ]
          },
          {
            "addr": "143ee0483",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "143ee0486",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee0489",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee048c",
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
            "addr": "143ee0492",
            "instruction": "lock dec dword ptr [rdi+0Ch]"
          },
          {
            "addr": "143ee0496",
            "instruction": "jnz short loc_143EE04A8",
            "refs": [
              {
                "addr": "0x143ee04a8",
                "name": "loc_143EE04A8"
              }
            ]
          },
          {
            "addr": "143ee0498",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "143ee049b",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee049f",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee04a2",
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
            "addr": "143ee04a8",
            "instruction": "mov rax, [r15]",
            "label": "loc_143EE04A8"
          },
          {
            "addr": "143ee04ab",
            "instruction": "jmp short loc_143EE04C3",
            "refs": [
              {
                "addr": "0x143ee04c3",
                "name": "loc_143EE04C3"
              }
            ]
          },
          {
            "addr": "143ee04ad",
            "instruction": "mov rax, [rbx+8]",
            "label": "loc_143EE04AD"
          },
          {
            "addr": "143ee04b1",
            "instruction": "mov [r14+438h], rax"
          },
          {
            "addr": "143ee04b8",
            "instruction": "mov qword ptr [r14+440h], 0"
          },
          {
            "addr": "143ee04c3",
            "instruction": "mov [rbp+40h+var_78], r15",
            "label": "loc_143EE04C3"
          },
          {
            "addr": "143ee04c7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee04ca",
            "instruction": "jz loc_143EE0679",
            "refs": [
              {
                "addr": "0x143ee0679",
                "name": "loc_143EE0679"
              }
            ]
          },
          {
            "addr": "143ee04d0",
            "instruction": "mov [r14+448h], rbx"
          },
          {
            "addr": "143ee04d7",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "143ee04da",
            "instruction": "jz loc_143EE0679",
            "refs": [
              {
                "addr": "0x143ee0679",
                "name": "loc_143EE0679"
              }
            ]
          },
          {
            "addr": "143ee04e0",
            "instruction": "lea rax, [r14+400h]"
          },
          {
            "addr": "143ee04e7",
            "instruction": "mov [rbp+40h+var_70], rax"
          },
          {
            "addr": "143ee04eb",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "143ee04f2",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee04f5",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "143ee04f9",
            "instruction": "mov edx, 40h ; '@'",
            "label": "loc_143EE04F9"
          },
          {
            "addr": "143ee04fe",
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
            "addr": "143ee0504",
            "instruction": "nop"
          },
          {
            "addr": "143ee0505",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "143ee0508",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee050b",
            "instruction": "jz loc_143EE06AF",
            "refs": [
              {
                "addr": "0x143ee06af",
                "name": "loc_143EE06AF"
              }
            ]
          },
          {
            "addr": "143ee0511",
            "instruction": "mov [rbp+40h+var_5C], 0",
            "label": "loc_143EE0511"
          },
          {
            "addr": "143ee0518",
            "instruction": "lea rdx, [rbp+40h+var_5C]",
            "label": "loc_143EE0518"
          },
          {
            "addr": "143ee051c",
            "instruction": "lea r8, [rbp+40h+var_49]"
          },
          {
            "addr": "143ee0520",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee0523",
            "instruction": "mov [rbp+40h+var_68], rdi"
          },
          {
            "addr": "143ee0527",
            "instruction": "call sub_1442B00E0",
            "refs": [
              {
                "addr": "0x1442b00e0",
                "name": "sub_1442B00E0"
              }
            ]
          },
          {
            "addr": "143ee052c",
            "instruction": "nop"
          },
          {
            "addr": "143ee052d",
            "instruction": "mov rbx, [rbp+40h+var_58]",
            "label": "loc_143EE052D"
          },
          {
            "addr": "143ee0531",
            "instruction": "mov rax, [rbp+40h+var_68]"
          },
          {
            "addr": "143ee0535",
            "instruction": "mov [rbx+450h], rax"
          },
          {
            "addr": "143ee053c",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "143ee053f",
            "instruction": "movups xmmword ptr [rbx+458h], xmm6"
          },
          {
            "addr": "143ee0546",
            "instruction": "mov rax, [rsi+1B0h]"
          },
          {
            "addr": "143ee054d",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee0550",
            "instruction": "jz short loc_143EE0571",
            "refs": [
              {
                "addr": "0x143ee0571",
                "name": "loc_143EE0571"
              }
            ]
          },
          {
            "addr": "143ee0552",
            "instruction": "lea rdx, [rbx+458h]"
          },
          {
            "addr": "143ee0559",
            "instruction": "lea rdi, [rsi+1B0h]"
          },
          {
            "addr": "143ee0560",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee0563",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "143ee0566",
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
            "addr": "143ee056c",
            "instruction": "mov rax, [rdi]"
          },
          {
            "addr": "143ee056f",
            "instruction": "jmp short loc_143EE0573",
            "refs": [
              {
                "addr": "0x143ee0573",
                "name": "loc_143EE0573"
              }
            ]
          },
          {
            "addr": "143ee0571",
            "instruction": "xor eax, eax",
            "label": "loc_143EE0571"
          },
          {
            "addr": "143ee0573",
            "instruction": "mov qword ptr [rsi+1B0h], 0",
            "label": "loc_143EE0573"
          },
          {
            "addr": "143ee057e",
            "instruction": "mov [rbx+458h], rax"
          },
          {
            "addr": "143ee0585",
            "instruction": "movups xmmword ptr [rbx+498h], xmm6"
          },
          {
            "addr": "143ee058c",
            "instruction": "mov rax, [rsi+248h]"
          },
          {
            "addr": "143ee0593",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee0596",
            "instruction": "jz short loc_143EE05A5",
            "refs": [
              {
                "addr": "0x143ee05a5",
                "name": "loc_143EE05A5"
              }
            ]
          },
          {
            "addr": "143ee0598",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "143ee059c",
            "instruction": "mov rax, [rsi+248h]"
          },
          {
            "addr": "143ee05a3",
            "instruction": "jmp short loc_143EE05A7",
            "refs": [
              {
                "addr": "0x143ee05a7",
                "name": "loc_143EE05A7"
              }
            ]
          },
          {
            "addr": "143ee05a5",
            "instruction": "xor eax, eax",
            "label": "loc_143EE05A5"
          },
          {
            "addr": "143ee05a7",
            "instruction": "mov rcx, [rsi+240h]",
            "label": "loc_143EE05A7"
          },
          {
            "addr": "143ee05ae",
            "instruction": "mov [rbx+498h], rcx"
          },
          {
            "addr": "143ee05b5",
            "instruction": "mov [rbx+4A0h], rax"
          },
          {
            "addr": "143ee05bc",
            "instruction": "mov rax, [rsi+250h]"
          },
          {
            "addr": "143ee05c3",
            "instruction": "mov [rbx+4A8h], rax"
          },
          {
            "addr": "143ee05ca",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee05cd",
            "instruction": "jz loc_143EE0679",
            "refs": [
              {
                "addr": "0x143ee0679",
                "name": "loc_143EE0679"
              }
            ]
          },
          {
            "addr": "143ee05d3",
            "instruction": "cmp byte ptr [rcx], 0"
          },
          {
            "addr": "143ee05d6",
            "instruction": "jz loc_143EE0679",
            "refs": [
              {
                "addr": "0x143ee0679",
                "name": "loc_143EE0679"
              }
            ]
          },
          {
            "addr": "143ee05dc",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "143ee05df",
            "instruction": "movups xmmword ptr [rbx+4B0h], xmm0"
          },
          {
            "addr": "143ee05e6",
            "instruction": "mov rax, [rsi+260h]"
          },
          {
            "addr": "143ee05ed",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee05f0",
            "instruction": "jz short loc_143EE05F6",
            "refs": [
              {
                "addr": "0x143ee05f6",
                "name": "loc_143EE05F6"
              }
            ]
          },
          {
            "addr": "143ee05f2",
            "instruction": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "143ee05f6",
            "instruction": "mov rax, [rsi+258h]",
            "label": "loc_143EE05F6"
          },
          {
            "addr": "143ee05fd",
            "instruction": "mov [rbx+4B0h], rax"
          },
          {
            "addr": "143ee0604",
            "instruction": "mov rax, [rsi+260h]"
          },
          {
            "addr": "143ee060b",
            "instruction": "mov [rbx+4B8h], rax"
          },
          {
            "addr": "143ee0612",
            "instruction": "mov rax, [rsi+268h]"
          },
          {
            "addr": "143ee0619",
            "instruction": "mov [rbx+4C0h], rax"
          },
          {
            "addr": "143ee0620",
            "instruction": "movups xmmword ptr [rbx+4C8h], xmm0"
          },
          {
            "addr": "143ee0627",
            "instruction": "mov rax, [rsi+270h]"
          },
          {
            "addr": "143ee062e",
            "instruction": "add rsi, 270h"
          },
          {
            "addr": "143ee0635",
            "instruction": "test rax, rax"
          },
          {
            "addr": "143ee0638",
            "instruction": "jz short loc_143EE0652",
            "refs": [
              {
                "addr": "0x143ee0652",
                "name": "loc_143EE0652"
              }
            ]
          },
          {
            "addr": "143ee063a",
            "instruction": "lea rdx, [rbx+4C8h]"
          },
          {
            "addr": "143ee0641",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee0644",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "143ee0647",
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
            "addr": "143ee064d",
            "instruction": "mov rax, [rsi]"
          },
          {
            "addr": "143ee0650",
            "instruction": "jmp short loc_143EE0654",
            "refs": [
              {
                "addr": "0x143ee0654",
                "name": "loc_143EE0654"
              }
            ]
          },
          {
            "addr": "143ee0652",
            "instruction": "xor eax, eax",
            "label": "loc_143EE0652"
          },
          {
            "addr": "143ee0654",
            "instruction": "mov qword ptr [rsi], 0",
            "label": "loc_143EE0654"
          },
          {
            "addr": "143ee065b",
            "instruction": "mov [rbx+4C8h], rax"
          },
          {
            "addr": "143ee0662",
            "instruction": "mov rax, rbx"
          },
          {
            "addr": "143ee0665",
            "instruction": "movaps xmm6, [rbp+40h+var_40]"
          },
          {
            "addr": "143ee0669",
            "instruction": "add rsp, 98h"
          },
          {
            "addr": "143ee0670",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee0671",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee0672",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee0673",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee0675",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee0677",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee0678",
            "instruction": "retn"
          },
          {
            "addr": "143ee0679",
            "instruction": "call sub_1408ADBD0",
            "label": "loc_143EE0679",
            "refs": [
              {
                "addr": "0x1408adbd0",
                "name": "sub_1408ADBD0"
              }
            ]
          },
          {
            "addr": "143ee067f",
            "instruction": "mov ecx, 88h",
            "label": "loc_143EE067F"
          },
          {
            "addr": "143ee0684",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee0689",
            "instruction": "nop"
          },
          {
            "addr": "143ee068a",
            "instruction": "jmp loc_143EE021A",
            "refs": [
              {
                "addr": "0x143ee021a",
                "name": "loc_143EE021A"
              }
            ]
          },
          {
            "addr": "143ee068f",
            "instruction": "mov ecx, 30h ; '0'",
            "label": "loc_143EE068F"
          },
          {
            "addr": "143ee0694",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee0699",
            "instruction": "nop"
          },
          {
            "addr": "143ee069a",
            "instruction": "jmp loc_143EE02AB",
            "refs": [
              {
                "addr": "0x143ee02ab",
                "name": "loc_143EE02AB"
              }
            ]
          },
          {
            "addr": "143ee069f",
            "instruction": "mov ecx, 18h",
            "label": "loc_143EE069F"
          },
          {
            "addr": "143ee06a4",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee06a9",
            "instruction": "nop"
          },
          {
            "addr": "143ee06aa",
            "instruction": "jmp loc_143EE03BD",
            "refs": [
              {
                "addr": "0x143ee03bd",
                "name": "loc_143EE03BD"
              }
            ]
          },
          {
            "addr": "143ee06af",
            "instruction": "mov ecx, 40h ; '@'",
            "label": "loc_143EE06AF"
          },
          {
            "addr": "143ee06b4",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "143ee06b9",
            "instruction": "nop"
          },
          {
            "addr": "143ee06ba",
            "instruction": "jmp loc_143EE0511",
            "label": "loc_143EE06BA",
            "refs": [
              {
                "addr": "0x143ee0511",
                "name": "loc_143EE0511"
              }
            ]
          },
          {
            "addr": "143ee06c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE06C0"
          },
          {
            "addr": "143ee06c5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee06c6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee06c8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee06ca",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee06cb",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee06cc",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee06cd",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "143ee06d1",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee06d8",
            "instruction": "movaps [rsp+60h+var_40], xmm6"
          },
          {
            "addr": "143ee06dd",
            "instruction": "mov rcx, [rbp+40h+var_78]"
          },
          {
            "addr": "143ee06e1",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "143ee06e6",
            "instruction": "mov rax, [rbp+40h+var_58]"
          },
          {
            "addr": "143ee06ea",
            "instruction": "mov rcx, [rax+410h]"
          },
          {
            "addr": "143ee06f1",
            "instruction": "test rcx, rcx"
          },
          {
            "addr": "143ee06f4",
            "instruction": "jz short loc_143EE0707",
            "refs": [
              {
                "addr": "0x143ee0707",
                "name": "loc_143EE0707"
              }
            ]
          },
          {
            "addr": "143ee06f6",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "143ee06f9",
            "instruction": "mov rax, [rax]"
          },
          {
            "addr": "143ee06fc",
            "instruction": "mov edx, 1"
          },
          {
            "addr": "143ee0701",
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
            "addr": "143ee0707",
            "instruction": "mov rcx, [rbp+40h+var_70]",
            "label": "loc_143EE0707"
          },
          {
            "addr": "143ee070b",
            "instruction": "call sub_1408AF1B0",
            "refs": [
              {
                "addr": "0x1408af1b0",
                "name": "sub_1408AF1B0"
              }
            ]
          },
          {
            "addr": "143ee0710",
            "instruction": "movaps xmm6, [rsp+60h+var_40]"
          },
          {
            "addr": "143ee0715",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "143ee0719",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee071a",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee071b",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee071c",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee071e",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee0720",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee0721",
            "instruction": "retn"
          },
          {
            "addr": "143ee0730",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE0730"
          },
          {
            "addr": "143ee0735",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee0736",
            "instruction": "push r15"
          },
          {
            "addr": "143ee0738",
            "instruction": "push r14"
          },
          {
            "addr": "143ee073a",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee073b",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee073c",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee073d",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "143ee0741",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee0748",
            "instruction": "movaps [rsp+60h+var_40], xmm6"
          },
          {
            "addr": "143ee074d",
            "instruction": "mov rcx, [rbp+40h+var_80]"
          },
          {
            "addr": "143ee0751",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee0756",
            "instruction": "mov rcx, [rbp+40h+var_88]"
          },
          {
            "addr": "143ee075a",
            "instruction": "call sub_143EE0850",
            "refs": [
              {
                "addr": "0x143ee0850",
                "name": "sub_143EE0850"
              }
            ]
          },
          {
            "addr": "143ee075f",
            "instruction": "movaps xmm6, [rsp+60h+var_40]"
          },
          {
            "addr": "143ee0764",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "143ee0768",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee0769",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee076a",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee076b",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee076d",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee076f",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee0770",
            "instruction": "retn"
          },
          {
            "addr": "143ee0780",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE0780"
          },
          {
            "addr": "143ee0785",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee0786",
            "instruction": "push r15"
          },
          {
            "addr": "143ee0788",
            "instruction": "push r14"
          },
          {
            "addr": "143ee078a",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee078b",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee078c",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee078d",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "143ee0791",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee0798",
            "instruction": "movaps [rsp+60h+var_40], xmm6"
          },
          {
            "addr": "143ee079d",
            "instruction": "mov rcx, [rbp+40h+var_90]"
          },
          {
            "addr": "143ee07a1",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "143ee07a6",
            "instruction": "mov rcx, [rbp+40h+var_98]"
          },
          {
            "addr": "143ee07aa",
            "instruction": "call sub_1408AD9E0",
            "refs": [
              {
                "addr": "0x1408ad9e0",
                "name": "sub_1408AD9E0"
              }
            ]
          },
          {
            "addr": "143ee07af",
            "instruction": "mov rcx, [rbp+40h+var_A0]"
          },
          {
            "addr": "143ee07b3",
            "instruction": "call sub_142ACEA20",
            "refs": [
              {
                "addr": "0x142acea20",
                "name": "sub_142ACEA20"
              }
            ]
          },
          {
            "addr": "143ee07b8",
            "instruction": "movaps xmm6, [rsp+60h+var_40]"
          },
          {
            "addr": "143ee07bd",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "143ee07c1",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee07c2",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee07c3",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee07c4",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee07c6",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee07c8",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee07c9",
            "instruction": "retn"
          },
          {
            "addr": "143ee07d0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE07D0"
          },
          {
            "addr": "143ee07d5",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee07d6",
            "instruction": "push r15"
          },
          {
            "addr": "143ee07d8",
            "instruction": "push r14"
          },
          {
            "addr": "143ee07da",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee07db",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee07dc",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee07dd",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "143ee07e1",
            "instruction": "lea rbp, [rdx+80h]"
          }
        ],
        "stack_frame": [
          {
            "name": "var_A0",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C",
            "offset": "0xac",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_58",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_49",
            "offset": "0xbf",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_48",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xc8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x110",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "_QWORD *",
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
      "instruction_count": 350,
      "total_instructions": null,
      "cursor": {
        "next": 350
      }
    },
    {
      "addr": "0x143EE01A0",
      "asm": {
        "name": "sub_143EE01A0",
        "start_ea": "0x143ee01a0",
        "segment": ".text",
        "lines": [
          {
            "addr": "143ee07e8",
            "instruction": "movaps [rsp+60h+var_40], xmm6"
          },
          {
            "addr": "143ee07ed",
            "instruction": "mov rcx, [rbp+40h+var_58]"
          },
          {
            "addr": "143ee07f1",
            "instruction": "call sub_1479C3C90",
            "refs": [
              {
                "addr": "0x1479c3c90",
                "name": "sub_1479C3C90"
              }
            ]
          },
          {
            "addr": "143ee07f6",
            "instruction": "movaps xmm6, [rsp+60h+var_40]"
          },
          {
            "addr": "143ee07fb",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "143ee07ff",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee0800",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee0801",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee0802",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee0804",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee0806",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee0807",
            "instruction": "retn"
          },
          {
            "addr": "143ee0810",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_143EE0810"
          },
          {
            "addr": "143ee0815",
            "instruction": "push rbp"
          },
          {
            "addr": "143ee0816",
            "instruction": "push r15"
          },
          {
            "addr": "143ee0818",
            "instruction": "push r14"
          },
          {
            "addr": "143ee081a",
            "instruction": "push rsi"
          },
          {
            "addr": "143ee081b",
            "instruction": "push rdi"
          },
          {
            "addr": "143ee081c",
            "instruction": "push rbx"
          },
          {
            "addr": "143ee081d",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "143ee0821",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "143ee0828",
            "instruction": "movaps [rsp+60h+var_40], xmm6"
          },
          {
            "addr": "143ee082d",
            "instruction": "mov edx, 40h ; '@'"
          },
          {
            "addr": "143ee0832",
            "instruction": "mov rcx, [rbp+40h+var_68]"
          },
          {
            "addr": "143ee0836",
            "instruction": "call sub_1500BAE10",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "143ee083b",
            "instruction": "movaps xmm6, [rsp+60h+var_40]"
          },
          {
            "addr": "143ee0840",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "143ee0844",
            "instruction": "pop rbx"
          },
          {
            "addr": "143ee0845",
            "instruction": "pop rdi"
          },
          {
            "addr": "143ee0846",
            "instruction": "pop rsi"
          },
          {
            "addr": "143ee0847",
            "instruction": "pop r14"
          },
          {
            "addr": "143ee0849",
            "instruction": "pop r15"
          },
          {
            "addr": "143ee084b",
            "instruction": "pop rbp"
          },
          {
            "addr": "143ee084c",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "var_A0",
            "offset": "0x68",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_98",
            "offset": "0x70",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x78",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_78",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_70",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_5C",
            "offset": "0xac",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_58",
            "offset": "0xb0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_49",
            "offset": "0xbf",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_48",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_40",
            "offset": "0xc8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x110",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x120",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "_QWORD *",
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
      "instruction_count": 34,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
