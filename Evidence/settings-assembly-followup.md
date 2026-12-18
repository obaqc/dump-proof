# RequestNetworkSettings continued assembly and output table candidate

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Reader offset 300; handler offset 0; inspect cursors.

```json
{
  "readerRemainder": {
    "addr": "0x146C7D720",
    "asm": {
      "name": "sub_146C7D720",
      "start_ea": "0x146c7d720",
      "segment": ".text",
      "lines": [
        {
          "addr": "146c7dcdf",
          "instruction": "call sub_1408AF940",
          "refs": [
            {
              "addr": "0x1408af940",
              "name": "sub_1408AF940"
            }
          ]
        },
        {
          "addr": "146c7dce4",
          "instruction": "nop"
        },
        {
          "addr": "146c7dce5",
          "instruction": "test [rbp+200h+var_80], 1"
        },
        {
          "addr": "146c7dcec",
          "instruction": "jnz loc_146C7DD88",
          "refs": [
            {
              "addr": "0x146c7dd88",
              "name": "loc_146C7DD88"
            }
          ]
        },
        {
          "addr": "146c7dcf2",
          "instruction": "mov r14, qword ptr [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7dcf9",
          "instruction": "test r14, r14"
        },
        {
          "addr": "146c7dcfc",
          "instruction": "jz loc_146C7DD80",
          "refs": [
            {
              "addr": "0x146c7dd80",
              "name": "loc_146C7DD80"
            }
          ]
        },
        {
          "addr": "146c7dd02",
          "instruction": "lea rbx, [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7dd09",
          "instruction": "mov r15, qword ptr [rbp+200h+var_90]"
        },
        {
          "addr": "146c7dd10",
          "instruction": "cmp r14, r15"
        },
        {
          "addr": "146c7dd13",
          "instruction": "jz short loc_146C7DD3B",
          "refs": [
            {
              "addr": "0x146c7dd3b",
              "name": "loc_146C7DD3B"
            }
          ]
        },
        {
          "addr": "146c7dd15",
          "instruction": "nop word ptr [rax+rax+00000000h]"
        },
        {
          "addr": "146c7dd20",
          "instruction": "mov rcx, rbx",
          "label": "loc_146C7DD20"
        },
        {
          "addr": "146c7dd23",
          "instruction": "mov rdx, r14"
        },
        {
          "addr": "146c7dd26",
          "instruction": "call sub_1408D8380",
          "refs": [
            {
              "addr": "0x1408d8380",
              "name": "sub_1408D8380"
            }
          ]
        },
        {
          "addr": "146c7dd2b",
          "instruction": "add r14, 40h ; '@'"
        },
        {
          "addr": "146c7dd2f",
          "instruction": "cmp r14, r15"
        },
        {
          "addr": "146c7dd32",
          "instruction": "jnz short loc_146C7DD20",
          "refs": [
            {
              "addr": "0x146c7dd20",
              "name": "loc_146C7DD20"
            }
          ]
        },
        {
          "addr": "146c7dd34",
          "instruction": "mov r14, qword ptr [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7dd3b",
          "instruction": "mov rdx, qword ptr [rbp+200h+var_90+8]",
          "label": "loc_146C7DD3B"
        },
        {
          "addr": "146c7dd42",
          "instruction": "sub rdx, r14"
        },
        {
          "addr": "146c7dd45",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7dd4c",
          "instruction": "jb short loc_146C7DD6A",
          "refs": [
            {
              "addr": "0x146c7dd6a",
              "name": "loc_146C7DD6A"
            }
          ]
        },
        {
          "addr": "146c7dd4e",
          "instruction": "mov rax, [r14-8]"
        },
        {
          "addr": "146c7dd52",
          "instruction": "add r14, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7dd56",
          "instruction": "sub r14, rax"
        },
        {
          "addr": "146c7dd59",
          "instruction": "cmp r14, 20h ; ' '"
        },
        {
          "addr": "146c7dd5d",
          "instruction": "jnb loc_146C7DFB9",
          "refs": [
            {
              "addr": "0x146c7dfb9",
              "name": "loc_146C7DFB9"
            }
          ]
        },
        {
          "addr": "146c7dd63",
          "instruction": "or rdx, 27h"
        },
        {
          "addr": "146c7dd67",
          "instruction": "mov r14, rax"
        },
        {
          "addr": "146c7dd6a",
          "instruction": "mov rcx, r14",
          "label": "loc_146C7DD6A"
        },
        {
          "addr": "146c7dd6d",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7dd72",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7dd75",
          "instruction": "movups xmmword ptr [rbx], xmm0"
        },
        {
          "addr": "146c7dd78",
          "instruction": "mov qword ptr [rbx+10h], 0"
        },
        {
          "addr": "146c7dd80",
          "instruction": "mov rcx, rdi",
          "label": "loc_146C7DD80"
        },
        {
          "addr": "146c7dd83",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7dd88",
          "instruction": "movzx eax, byte ptr [rbp+200h+var_180]",
          "label": "loc_146C7DD88"
        },
        {
          "addr": "146c7dd8f",
          "instruction": "mov [rbp+200h+var_80], al"
        },
        {
          "addr": "146c7dd95",
          "instruction": "test al, 1"
        },
        {
          "addr": "146c7dd97",
          "instruction": "jz short loc_146C7DDBC",
          "refs": [
            {
              "addr": "0x146c7ddbc",
              "name": "loc_146C7DDBC"
            }
          ]
        },
        {
          "addr": "146c7dd99",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7dd9c",
          "instruction": "movups xmmword ptr [rsi+30h], xmm0"
        },
        {
          "addr": "146c7dda0",
          "instruction": "movups xmmword ptr [rsi+20h], xmm0"
        },
        {
          "addr": "146c7dda4",
          "instruction": "movups xmmword ptr [rsi+10h], xmm0"
        },
        {
          "addr": "146c7dda8",
          "instruction": "movups xmmword ptr [rsi], xmm0"
        },
        {
          "addr": "146c7ddab",
          "instruction": "mov qword ptr [rsi+40h], 0"
        },
        {
          "addr": "146c7ddb3",
          "instruction": "mov byte ptr [rsi+40h], 1"
        },
        {
          "addr": "146c7ddb7",
          "instruction": "jmp loc_146C7D7B4",
          "refs": [
            {
              "addr": "0x146c7d7b4",
              "name": "loc_146C7D7B4"
            }
          ]
        },
        {
          "addr": "146c7ddbc",
          "instruction": "movaps xmm0, [rbp+200h+var_1C0]",
          "label": "loc_146C7DDBC"
        },
        {
          "addr": "146c7ddc0",
          "instruction": "movaps xmm1, [rbp+200h+var_1B0]"
        },
        {
          "addr": "146c7ddc4",
          "instruction": "movaps [rbp+200h+var_C0], xmm0"
        },
        {
          "addr": "146c7ddcb",
          "instruction": "lea rcx, [rbp+200h+var_1B0]"
        },
        {
          "addr": "146c7ddcf",
          "instruction": "mov rbx, qword ptr [rbp+200h+var_1B0+8]"
        },
        {
          "addr": "146c7ddd3",
          "instruction": "movaps [rbp+200h+var_B0], xmm1"
        },
        {
          "addr": "146c7ddda",
          "instruction": "movaps xmm0, [rbp+200h+var_1A0]"
        },
        {
          "addr": "146c7ddde",
          "instruction": "xorps xmm1, xmm1"
        },
        {
          "addr": "146c7dde1",
          "instruction": "movaps [rbp+200h+var_1B0], xmm1"
        },
        {
          "addr": "146c7dde5",
          "instruction": "mov r14, qword ptr [rbp+200h+var_1A0]"
        },
        {
          "addr": "146c7dde9",
          "instruction": "movaps [rbp+200h+var_1A0], xmm1"
        },
        {
          "addr": "146c7dded",
          "instruction": "movaps [rbp+200h+var_A0], xmm0"
        },
        {
          "addr": "146c7ddf4",
          "instruction": "movaps xmm0, [rbp+200h+var_190]"
        },
        {
          "addr": "146c7ddf8",
          "instruction": "movaps [rbp+200h+var_190], xmm1"
        },
        {
          "addr": "146c7ddfc",
          "instruction": "movaps [rbp+200h+var_90], xmm0"
        },
        {
          "addr": "146c7de03",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7de08",
          "instruction": "lea rdi, [rbp+200h+var_B0]"
        },
        {
          "addr": "146c7de0f",
          "instruction": "movups xmm0, cs:xmmword_15037D6D8",
          "refs": [
            {
              "addr": "0x15037d6d8",
              "name": "xmmword_15037D6D8"
            }
          ]
        },
        {
          "addr": "146c7de16",
          "instruction": "movaps [rbp+200h+var_110], xmm0"
        },
        {
          "addr": "146c7de1d",
          "instruction": "movups xmm1, xmmword ptr cs:qword_15037D6C8",
          "refs": [
            {
              "addr": "0x15037d6c8",
              "name": "qword_15037D6C8"
            }
          ]
        },
        {
          "addr": "146c7de24",
          "instruction": "movaps [rbp+200h+var_120], xmm1"
        },
        {
          "addr": "146c7de2b",
          "instruction": "mov [rbp+200h+var_D0], 0"
        },
        {
          "addr": "146c7de32",
          "instruction": "cmp rbx, r14"
        },
        {
          "addr": "146c7de35",
          "instruction": "jz short loc_146C7DE4F",
          "refs": [
            {
              "addr": "0x146c7de4f",
              "name": "loc_146C7DE4F"
            }
          ]
        },
        {
          "addr": "146c7de37",
          "instruction": "movups xmmword ptr [rbx+10h], xmm0"
        },
        {
          "addr": "146c7de3b",
          "instruction": "movups xmmword ptr [rbx], xmm1"
        },
        {
          "addr": "146c7de3e",
          "instruction": "mov byte ptr [rbx+50h], 0"
        },
        {
          "addr": "146c7de42",
          "instruction": "add rbx, 58h ; 'X'"
        },
        {
          "addr": "146c7de46",
          "instruction": "mov qword ptr [rbp+200h+var_B0+8], rbx"
        },
        {
          "addr": "146c7de4d",
          "instruction": "jmp short loc_146C7DEB0",
          "refs": [
            {
              "addr": "0x146c7deb0",
              "name": "loc_146C7DEB0"
            }
          ]
        },
        {
          "addr": "146c7de4f",
          "instruction": "lea r8, [rbp+200h+var_120]",
          "label": "loc_146C7DE4F"
        },
        {
          "addr": "146c7de56",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "146c7de59",
          "instruction": "mov rdx, rbx"
        },
        {
          "addr": "146c7de5c",
          "instruction": "call sub_1408E9DB0",
          "refs": [
            {
              "addr": "0x1408e9db0",
              "name": "sub_1408E9DB0"
            }
          ]
        },
        {
          "addr": "146c7de61",
          "instruction": "nop"
        },
        {
          "addr": "146c7de62",
          "instruction": "cmp [rbp+200h+var_D0], 1"
        },
        {
          "addr": "146c7de69",
          "instruction": "jnz short loc_146C7DEB0",
          "refs": [
            {
              "addr": "0x146c7deb0",
              "name": "loc_146C7DEB0"
            }
          ]
        },
        {
          "addr": "146c7de6b",
          "instruction": "mov rax, qword ptr [rbp+200h+var_F0+8]"
        },
        {
          "addr": "146c7de72",
          "instruction": "cmp rax, 10h"
        },
        {
          "addr": "146c7de76",
          "instruction": "jb short loc_146C7DEB0",
          "refs": [
            {
              "addr": "0x146c7deb0",
              "name": "loc_146C7DEB0"
            }
          ]
        },
        {
          "addr": "146c7de78",
          "instruction": "mov rcx, qword ptr [rbp+200h+var_100]"
        },
        {
          "addr": "146c7de7f",
          "instruction": "lea rdx, [rax+1]"
        },
        {
          "addr": "146c7de83",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7de8a",
          "instruction": "jb short loc_146C7DEAB",
          "refs": [
            {
              "addr": "0x146c7deab",
              "name": "loc_146C7DEAB"
            }
          ]
        },
        {
          "addr": "146c7de8c",
          "instruction": "mov r8, [rcx-8]"
        },
        {
          "addr": "146c7de90",
          "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7de94",
          "instruction": "sub rcx, r8"
        },
        {
          "addr": "146c7de97",
          "instruction": "cmp rcx, 20h ; ' '"
        },
        {
          "addr": "146c7de9b",
          "instruction": "jnb loc_146C7DFB9",
          "refs": [
            {
              "addr": "0x146c7dfb9",
              "name": "loc_146C7DFB9"
            }
          ]
        },
        {
          "addr": "146c7dea1",
          "instruction": "add rax, 28h ; '('"
        },
        {
          "addr": "146c7dea5",
          "instruction": "mov rdx, rax"
        },
        {
          "addr": "146c7dea8",
          "instruction": "mov rcx, r8"
        },
        {
          "addr": "146c7deab",
          "instruction": "call sub_1500BAE10",
          "label": "loc_146C7DEAB",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7deb0",
          "instruction": "movaps xmm0, [rbp+200h+var_C0]",
          "label": "loc_146C7DEB0"
        },
        {
          "addr": "146c7deb7",
          "instruction": "mov rax, qword ptr [rbp+200h+var_B0]"
        },
        {
          "addr": "146c7debe",
          "instruction": "mov rcx, qword ptr [rbp+200h+var_B0+8]"
        },
        {
          "addr": "146c7dec5",
          "instruction": "movaps xmm1, [rbp+200h+var_A0]"
        },
        {
          "addr": "146c7decc",
          "instruction": "movaps xmm2, [rbp+200h+var_90]"
        },
        {
          "addr": "146c7ded3",
          "instruction": "movaps [rbp+200h+var_120], xmm0"
        },
        {
          "addr": "146c7deda",
          "instruction": "mov qword ptr [rbp+200h+var_110], rax"
        },
        {
          "addr": "146c7dee1",
          "instruction": "mov qword ptr [rbp+200h+var_110+8], rcx"
        },
        {
          "addr": "146c7dee8",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7deeb",
          "instruction": "movaps [rbp+200h+var_B0], xmm0"
        },
        {
          "addr": "146c7def2",
          "instruction": "movaps [rbp+200h+var_A0], xmm0"
        },
        {
          "addr": "146c7def9",
          "instruction": "movaps [rbp+200h+var_100], xmm1"
        },
        {
          "addr": "146c7df00",
          "instruction": "movaps [rbp+200h+var_90], xmm0"
        },
        {
          "addr": "146c7df07",
          "instruction": "movaps [rbp+200h+var_F0], xmm2"
        },
        {
          "addr": "146c7df0e",
          "instruction": "lea rdx, [rbp+200h+var_120]",
          "label": "loc_146C7DF0E"
        },
        {
          "addr": "146c7df15",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "146c7df18",
          "instruction": "call sub_1408AF940",
          "refs": [
            {
              "addr": "0x1408af940",
              "name": "sub_1408AF940"
            }
          ]
        },
        {
          "addr": "146c7df1d",
          "instruction": "nop"
        },
        {
          "addr": "146c7df1e",
          "instruction": "test [rbp+200h+var_80], 1",
          "label": "loc_146C7DF1E"
        },
        {
          "addr": "146c7df25",
          "instruction": "jnz loc_146C7D7B4",
          "refs": [
            {
              "addr": "0x146c7d7b4",
              "name": "loc_146C7D7B4"
            }
          ]
        },
        {
          "addr": "146c7df2b",
          "instruction": "mov r14, qword ptr [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7df32",
          "instruction": "test r14, r14"
        },
        {
          "addr": "146c7df35",
          "instruction": "jz short loc_146C7DFAC",
          "refs": [
            {
              "addr": "0x146c7dfac",
              "name": "loc_146C7DFAC"
            }
          ]
        },
        {
          "addr": "146c7df37",
          "instruction": "lea rbx, [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7df3e",
          "instruction": "mov r15, qword ptr [rbp+200h+var_90]"
        },
        {
          "addr": "146c7df45",
          "instruction": "cmp r14, r15"
        },
        {
          "addr": "146c7df48",
          "instruction": "jz short loc_146C7DF6B",
          "refs": [
            {
              "addr": "0x146c7df6b",
              "name": "loc_146C7DF6B"
            }
          ]
        },
        {
          "addr": "146c7df4a",
          "instruction": "nop word ptr [rax+rax+00h]"
        },
        {
          "addr": "146c7df50",
          "instruction": "mov rcx, rbx",
          "label": "loc_146C7DF50"
        },
        {
          "addr": "146c7df53",
          "instruction": "mov rdx, r14"
        },
        {
          "addr": "146c7df56",
          "instruction": "call sub_1408D8380",
          "refs": [
            {
              "addr": "0x1408d8380",
              "name": "sub_1408D8380"
            }
          ]
        },
        {
          "addr": "146c7df5b",
          "instruction": "add r14, 40h ; '@'"
        },
        {
          "addr": "146c7df5f",
          "instruction": "cmp r14, r15"
        },
        {
          "addr": "146c7df62",
          "instruction": "jnz short loc_146C7DF50",
          "refs": [
            {
              "addr": "0x146c7df50",
              "name": "loc_146C7DF50"
            }
          ]
        },
        {
          "addr": "146c7df64",
          "instruction": "mov r14, qword ptr [rbp+200h+var_A0+8]"
        },
        {
          "addr": "146c7df6b",
          "instruction": "mov rdx, qword ptr [rbp+200h+var_90+8]",
          "label": "loc_146C7DF6B"
        },
        {
          "addr": "146c7df72",
          "instruction": "sub rdx, r14"
        },
        {
          "addr": "146c7df75",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7df7c",
          "instruction": "jb short loc_146C7DF96",
          "refs": [
            {
              "addr": "0x146c7df96",
              "name": "loc_146C7DF96"
            }
          ]
        },
        {
          "addr": "146c7df7e",
          "instruction": "mov rax, [r14-8]"
        },
        {
          "addr": "146c7df82",
          "instruction": "add r14, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7df86",
          "instruction": "sub r14, rax"
        },
        {
          "addr": "146c7df89",
          "instruction": "cmp r14, 20h ; ' '"
        },
        {
          "addr": "146c7df8d",
          "instruction": "jnb short loc_146C7DFB9",
          "refs": [
            {
              "addr": "0x146c7dfb9",
              "name": "loc_146C7DFB9"
            }
          ]
        },
        {
          "addr": "146c7df8f",
          "instruction": "or rdx, 27h"
        },
        {
          "addr": "146c7df93",
          "instruction": "mov r14, rax"
        },
        {
          "addr": "146c7df96",
          "instruction": "mov rcx, r14",
          "label": "loc_146C7DF96"
        },
        {
          "addr": "146c7df99",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7df9e",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "146c7dfa1",
          "instruction": "movups xmmword ptr [rbx], xmm0"
        },
        {
          "addr": "146c7dfa4",
          "instruction": "mov qword ptr [rbx+10h], 0"
        },
        {
          "addr": "146c7dfac",
          "instruction": "mov rcx, rdi",
          "label": "loc_146C7DFAC"
        },
        {
          "addr": "146c7dfaf",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "146c7dfb4",
          "instruction": "jmp loc_146C7D7B4",
          "refs": [
            {
              "addr": "0x146c7d7b4",
              "name": "loc_146C7D7B4"
            }
          ]
        },
        {
          "addr": "146c7dfb9",
          "instruction": "mov [rsp+280h+Reserved], 0; Reserved",
          "label": "loc_146C7DFB9",
          "comments": [
            "Reserved"
          ]
        },
        {
          "addr": "146c7dfc2",
          "instruction": "xor ecx, ecx; Expression",
          "comments": [
            "Expression"
          ]
        },
        {
          "addr": "146c7dfc4",
          "instruction": "xor edx, edx; FunctionName",
          "comments": [
            "FunctionName"
          ]
        },
        {
          "addr": "146c7dfc6",
          "instruction": "xor r8d, r8d; FileName",
          "comments": [
            "FileName"
          ]
        },
        {
          "addr": "146c7dfc9",
          "instruction": "xor r9d, r9d; LineNo",
          "comments": [
            "LineNo"
          ]
        },
        {
          "addr": "146c7dfcc",
          "instruction": "call cs:_invoke_watson",
          "refs": [
            {
              "addr": "0x150cce8d0",
              "name": "_invoke_watson"
            }
          ]
        },
        {
          "addr": "146c7dfe0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7DFE0"
        },
        {
          "addr": "146c7dfe5",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7dfe6",
          "instruction": "push r15"
        },
        {
          "addr": "146c7dfe8",
          "instruction": "push r14"
        },
        {
          "addr": "146c7dfea",
          "instruction": "push r12"
        },
        {
          "addr": "146c7dfec",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7dfed",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7dfee",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7dfef",
          "instruction": "sub rsp, 70h"
        },
        {
          "addr": "146c7dff3",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7dffa",
          "instruction": "movaps xmmword ptr [rsp+0A0h+var_80], xmm9"
        },
        {
          "addr": "146c7e000",
          "instruction": "movaps [rsp+0A0h+var_70], xmm8"
        },
        {
          "addr": "146c7e006",
          "instruction": "movaps [rsp+0A0h+var_60], xmm7"
        },
        {
          "addr": "146c7e00b",
          "instruction": "movaps [rsp+0A0h+var_50], xmm6"
        },
        {
          "addr": "146c7e010",
          "instruction": "lea rcx, [rbp+200h+var_C0]"
        },
        {
          "addr": "146c7e017",
          "instruction": "call sub_1408BBFE0",
          "refs": [
            {
              "addr": "0x1408bbfe0",
              "name": "sub_1408BBFE0"
            }
          ]
        },
        {
          "addr": "146c7e01c",
          "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
        },
        {
          "addr": "146c7e021",
          "instruction": "movaps xmm7, [rsp+0A0h+var_60]"
        },
        {
          "addr": "146c7e026",
          "instruction": "movaps xmm8, [rsp+0A0h+var_70]"
        },
        {
          "addr": "146c7e02c",
          "instruction": "movaps xmm9, xmmword ptr [rsp+0A0h+var_80]"
        },
        {
          "addr": "146c7e032",
          "instruction": "add rsp, 70h"
        },
        {
          "addr": "146c7e036",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7e037",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7e038",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7e039",
          "instruction": "pop r12"
        },
        {
          "addr": "146c7e03b",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7e03d",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7e03f",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7e040",
          "instruction": "retn"
        },
        {
          "addr": "146c7e050",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7E050"
        },
        {
          "addr": "146c7e055",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7e056",
          "instruction": "push r15"
        },
        {
          "addr": "146c7e058",
          "instruction": "push r14"
        },
        {
          "addr": "146c7e05a",
          "instruction": "push r12"
        },
        {
          "addr": "146c7e05c",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7e05d",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7e05e",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7e05f",
          "instruction": "sub rsp, 70h"
        },
        {
          "addr": "146c7e063",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7e06a",
          "instruction": "movaps xmmword ptr [rsp+0A0h+var_80], xmm9"
        },
        {
          "addr": "146c7e070",
          "instruction": "movaps [rsp+0A0h+var_70], xmm8"
        },
        {
          "addr": "146c7e076",
          "instruction": "movaps [rsp+0A0h+var_60], xmm7"
        },
        {
          "addr": "146c7e07b",
          "instruction": "movaps [rsp+0A0h+var_50], xmm6"
        },
        {
          "addr": "146c7e080",
          "instruction": "lea rcx, [rbp+200h+var_C0]"
        },
        {
          "addr": "146c7e087",
          "instruction": "call sub_1408BBFE0",
          "refs": [
            {
              "addr": "0x1408bbfe0",
              "name": "sub_1408BBFE0"
            }
          ]
        },
        {
          "addr": "146c7e08c",
          "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
        },
        {
          "addr": "146c7e091",
          "instruction": "movaps xmm7, [rsp+0A0h+var_60]"
        },
        {
          "addr": "146c7e096",
          "instruction": "movaps xmm8, [rsp+0A0h+var_70]"
        },
        {
          "addr": "146c7e09c",
          "instruction": "movaps xmm9, xmmword ptr [rsp+0A0h+var_80]"
        },
        {
          "addr": "146c7e0a2",
          "instruction": "add rsp, 70h"
        },
        {
          "addr": "146c7e0a6",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7e0a7",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7e0a8",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7e0a9",
          "instruction": "pop r12"
        },
        {
          "addr": "146c7e0ab",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7e0ad",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7e0af",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7e0b0",
          "instruction": "retn"
        },
        {
          "addr": "146c7e0c0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7E0C0"
        },
        {
          "addr": "146c7e0c5",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7e0c6",
          "instruction": "push r15"
        },
        {
          "addr": "146c7e0c8",
          "instruction": "push r14"
        },
        {
          "addr": "146c7e0ca",
          "instruction": "push r12"
        },
        {
          "addr": "146c7e0cc",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7e0cd",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7e0ce",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7e0cf",
          "instruction": "sub rsp, 70h"
        },
        {
          "addr": "146c7e0d3",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7e0da",
          "instruction": "movaps xmmword ptr [rsp+0A0h+var_80], xmm9"
        },
        {
          "addr": "146c7e0e0",
          "instruction": "movaps [rsp+0A0h+var_70], xmm8"
        },
        {
          "addr": "146c7e0e6",
          "instruction": "movaps [rsp+0A0h+var_60], xmm7"
        },
        {
          "addr": "146c7e0eb",
          "instruction": "movaps [rsp+0A0h+var_50], xmm6"
        },
        {
          "addr": "146c7e0f0",
          "instruction": "lea rcx, [rbp+200h+var_120]"
        },
        {
          "addr": "146c7e0f7",
          "instruction": "call sub_1408D8540",
          "refs": [
            {
              "addr": "0x1408d8540",
              "name": "sub_1408D8540"
            }
          ]
        },
        {
          "addr": "146c7e0fc",
          "instruction": "lea rcx, [rbp+200h+var_C0]"
        },
        {
          "addr": "146c7e103",
          "instruction": "call sub_1408BBFE0",
          "refs": [
            {
              "addr": "0x1408bbfe0",
              "name": "sub_1408BBFE0"
            }
          ]
        },
        {
          "addr": "146c7e108",
          "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
        },
        {
          "addr": "146c7e10d",
          "instruction": "movaps xmm7, [rsp+0A0h+var_60]"
        },
        {
          "addr": "146c7e112",
          "instruction": "movaps xmm8, [rsp+0A0h+var_70]"
        },
        {
          "addr": "146c7e118",
          "instruction": "movaps xmm9, xmmword ptr [rsp+0A0h+var_80]"
        },
        {
          "addr": "146c7e11e",
          "instruction": "add rsp, 70h"
        },
        {
          "addr": "146c7e122",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7e123",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7e124",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7e125",
          "instruction": "pop r12"
        },
        {
          "addr": "146c7e127",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7e129",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7e12b",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7e12c",
          "instruction": "retn"
        },
        {
          "addr": "146c7e130",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7E130"
        },
        {
          "addr": "146c7e135",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7e136",
          "instruction": "push r15"
        },
        {
          "addr": "146c7e138",
          "instruction": "push r14"
        },
        {
          "addr": "146c7e13a",
          "instruction": "push r12"
        },
        {
          "addr": "146c7e13c",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7e13d",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7e13e",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7e13f",
          "instruction": "sub rsp, 70h"
        },
        {
          "addr": "146c7e143",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7e14a",
          "instruction": "movaps xmmword ptr [rsp+0A0h+var_80], xmm9"
        },
        {
          "addr": "146c7e150",
          "instruction": "movaps [rsp+0A0h+var_70], xmm8"
        },
        {
          "addr": "146c7e156",
          "instruction": "movaps [rsp+0A0h+var_60], xmm7"
        },
        {
          "addr": "146c7e15b",
          "instruction": "movaps [rsp+0A0h+var_50], xmm6"
        },
        {
          "addr": "146c7e160",
          "instruction": "lea rcx, [rbp+200h+var_120]"
        },
        {
          "addr": "146c7e167",
          "instruction": "call sub_1408D8540",
          "refs": [
            {
              "addr": "0x1408d8540",
              "name": "sub_1408D8540"
            }
          ]
        },
        {
          "addr": "146c7e16c",
          "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
        },
        {
          "addr": "146c7e171",
          "instruction": "movaps xmm7, [rsp+0A0h+var_60]"
        },
        {
          "addr": "146c7e176",
          "instruction": "movaps xmm8, [rsp+0A0h+var_70]"
        },
        {
          "addr": "146c7e17c",
          "instruction": "movaps xmm9, xmmword ptr [rsp+0A0h+var_80]"
        },
        {
          "addr": "146c7e182",
          "instruction": "add rsp, 70h"
        },
        {
          "addr": "146c7e186",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7e187",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7e188",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7e189",
          "instruction": "pop r12"
        },
        {
          "addr": "146c7e18b",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7e18d",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7e18f",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7e190",
          "instruction": "retn"
        },
        {
          "addr": "146c7e1a0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7E1A0"
        },
        {
          "addr": "146c7e1a5",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7e1a6",
          "instruction": "push r15"
        },
        {
          "addr": "146c7e1a8",
          "instruction": "push r14"
        },
        {
          "addr": "146c7e1aa",
          "instruction": "push r12"
        },
        {
          "addr": "146c7e1ac",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7e1ad",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7e1ae",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7e1af",
          "instruction": "sub rsp, 70h"
        },
        {
          "addr": "146c7e1b3",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7e1ba",
          "instruction": "movaps xmmword ptr [rsp+0A0h+var_80], xmm9"
        },
        {
          "addr": "146c7e1c0",
          "instruction": "movaps [rsp+0A0h+var_70], xmm8"
        },
        {
          "addr": "146c7e1c6",
          "instruction": "movaps [rsp+0A0h+var_60], xmm7"
        },
        {
          "addr": "146c7e1cb",
          "instruction": "movaps [rsp+0A0h+var_50], xmm6"
        },
        {
          "addr": "146c7e1d0",
          "instruction": "lea rcx, [rbp+200h+var_120]"
        },
        {
          "addr": "146c7e1d7",
          "instruction": "call sub_1408D8540",
          "refs": [
            {
              "addr": "0x1408d8540",
              "name": "sub_1408D8540"
            }
          ]
        },
        {
          "addr": "146c7e1dc",
          "instruction": "movaps xmm6, [rsp+0A0h+var_50]"
        },
        {
          "addr": "146c7e1e1",
          "instruction": "movaps xmm7, [rsp+0A0h+var_60]"
        },
        {
          "addr": "146c7e1e6",
          "instruction": "movaps xmm8, [rsp+0A0h+var_70]"
        },
        {
          "addr": "146c7e1ec",
          "instruction": "movaps xmm9, xmmword ptr [rsp+0A0h+var_80]"
        }
      ],
      "stack_frame": [
        {
          "name": "Reserved",
          "offset": "0xa8",
          "size": "0x8",
          "type": "uintptr_t"
        },
        {
          "name": "var_250",
          "offset": "0xb8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_240",
          "offset": "0xc8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_230",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_228",
          "offset": "0xe0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_218",
          "offset": "0xf0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_210",
          "offset": "0xf8",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_200",
          "offset": "0x108",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1F0",
          "offset": "0x118",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1E0",
          "offset": "0x128",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1D0",
          "offset": "0x138",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1C0",
          "offset": "0x148",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1B0",
          "offset": "0x158",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_1A0",
          "offset": "0x168",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_190",
          "offset": "0x178",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_180",
          "offset": "0x188",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_170",
          "offset": "0x198",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_160",
          "offset": "0x1a8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_150",
          "offset": "0x1b8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_140",
          "offset": "0x1c8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_130",
          "offset": "0x1d8",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_120",
          "offset": "0x1e8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_110",
          "offset": "0x1f8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_100",
          "offset": "0x208",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_F0",
          "offset": "0x218",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_E0",
          "offset": "0x228",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_D0",
          "offset": "0x238",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_C0",
          "offset": "0x248",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_B0",
          "offset": "0x258",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_A0",
          "offset": "0x268",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_90",
          "offset": "0x278",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_80",
          "offset": "0x288",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_78",
          "offset": "0x290",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_70",
          "offset": "0x298",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_60",
          "offset": "0x2a8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_50",
          "offset": "0x2b8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_40",
          "offset": "0x2c8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x308",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x310",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x320",
          "size": "0x8",
          "type": "_QWORD"
        }
      ],
      "return_type": "__int64",
      "arguments": [
        {
          "name": "arg0",
          "type": "_DWORD *"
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
    "instruction_count": 300,
    "total_instructions": null,
    "cursor": {
      "next": 600
    }
  },
  "handlerAssembly": {
    "addr": "0x147653380",
    "asm": {
      "name": "sub_147653380",
      "start_ea": "0x147653380",
      "segment": ".text",
      "lines": [
        {
          "addr": "147653380",
          "instruction": "push rbp",
          "label": "sub_147653380"
        },
        {
          "addr": "147653381",
          "instruction": "push r15"
        },
        {
          "addr": "147653383",
          "instruction": "push r14"
        },
        {
          "addr": "147653385",
          "instruction": "push r13"
        },
        {
          "addr": "147653387",
          "instruction": "push r12"
        },
        {
          "addr": "147653389",
          "instruction": "push rsi"
        },
        {
          "addr": "14765338a",
          "instruction": "push rdi"
        },
        {
          "addr": "14765338b",
          "instruction": "push rbx"
        },
        {
          "addr": "14765338c",
          "instruction": "sub rsp, 118h"
        },
        {
          "addr": "147653393",
          "instruction": "lea rbp, [rsp+150h+var_D0]"
        },
        {
          "addr": "14765339b",
          "instruction": "movaps [rbp+0D0h+var_50], xmm6"
        },
        {
          "addr": "1476533a2",
          "instruction": "mov [rbp+0D0h+var_58], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "1476533aa",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "1476533ad",
          "instruction": "mov rax, rcx"
        },
        {
          "addr": "1476533b0",
          "instruction": "lea rdi, [rcx-10h]"
        },
        {
          "addr": "1476533b4",
          "instruction": "mov rcx, [rcx+0E0h]"
        },
        {
          "addr": "1476533bb",
          "instruction": "mov ebx, [r8+30h]"
        },
        {
          "addr": "1476533bf",
          "instruction": "mov rdx, 100000002h"
        },
        {
          "addr": "1476533c9",
          "instruction": "cmp ebx, 8D3h"
        },
        {
          "addr": "1476533cf",
          "instruction": "jnz loc_14765350A",
          "refs": [
            {
              "addr": "0x14765350a",
              "name": "loc_14765350A"
            }
          ]
        },
        {
          "addr": "1476533d5",
          "instruction": "mov rdi, [rax+0C0h]"
        },
        {
          "addr": "1476533dc",
          "instruction": "movzx r8d, word ptr [rdi+22Ch]"
        },
        {
          "addr": "1476533e4",
          "instruction": "movzx r14d, word ptr [rdi+22Eh]"
        },
        {
          "addr": "1476533ec",
          "instruction": "movzx r15d, byte ptr [rdi+230h]"
        },
        {
          "addr": "1476533f4",
          "instruction": "movzx r12d, byte ptr [rdi+231h]"
        },
        {
          "addr": "1476533fc",
          "instruction": "movzx eax, word ptr [rdi+232h]"
        },
        {
          "addr": "147653403",
          "instruction": "mov [rbp+0D0h+var_60], ax"
        },
        {
          "addr": "147653407",
          "instruction": "movss xmm6, dword ptr [rdi+234h]"
        },
        {
          "addr": "14765340f",
          "instruction": "movzx eax, word ptr [rdi+238h]"
        },
        {
          "addr": "147653416",
          "instruction": "mov [rbp+0D0h+var_5E], ax"
        },
        {
          "addr": "14765341a",
          "instruction": "movzx r13d, byte ptr [rdi+23Ah]"
        },
        {
          "addr": "147653422",
          "instruction": "movzx eax, byte ptr [rdi+23Fh]"
        },
        {
          "addr": "147653429",
          "instruction": "mov byte ptr [rbp+0D0h+var_90+4], al"
        },
        {
          "addr": "14765342c",
          "instruction": "mov eax, [rdi+23Bh]"
        },
        {
          "addr": "147653432",
          "instruction": "mov dword ptr [rbp+0D0h+var_90], eax"
        },
        {
          "addr": "147653435",
          "instruction": "mov [rbp+0D0h+var_110], rdx"
        },
        {
          "addr": "147653439",
          "instruction": "mov [rbp+0D0h+var_108], 0"
        },
        {
          "addr": "14765343f",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "147653442",
          "instruction": "movups [rbp+0D0h+var_100], xmm0"
        },
        {
          "addr": "147653446",
          "instruction": "mov [rbp+0D0h+var_F0], 1"
        },
        {
          "addr": "14765344d",
          "instruction": "lea rax, off_150447F00",
          "refs": [
            {
              "addr": "0x150447f00",
              "name": "off_150447F00"
            }
          ]
        },
        {
          "addr": "147653454",
          "instruction": "mov [rbp+0D0h+var_118], rax"
        },
        {
          "addr": "147653458",
          "instruction": "mov word ptr [rbp+0D0h+var_68], r8w"
        },
        {
          "addr": "14765345d",
          "instruction": "mov word ptr [rbp+0D0h+var_E8], r8w"
        },
        {
          "addr": "147653462",
          "instruction": "mov word ptr [rbp+0D0h+var_E8+2], r14w"
        },
        {
          "addr": "147653467",
          "instruction": "mov byte ptr [rbp+0D0h+var_E4], r15b"
        },
        {
          "addr": "14765346b",
          "instruction": "mov byte ptr [rbp+0D0h+var_E4+1], r12b"
        },
        {
          "addr": "14765346f",
          "instruction": "movss [rbp+0D0h+var_E0], xmm6"
        },
        {
          "addr": "147653474",
          "instruction": "mov [rbp+0D0h+var_DC], r13b"
        },
        {
          "addr": "147653478",
          "instruction": "mov [rbp+0D0h+var_D8], 1"
        },
        {
          "addr": "14765347f",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147653482",
          "instruction": "mov rax, [rax+28h]"
        },
        {
          "addr": "147653486",
          "instruction": "lea r8, [rbp+0D0h+var_118]"
        },
        {
          "addr": "14765348a",
          "instruction": "mov rdx, rsi"
        },
        {
          "addr": "14765348d",
          "instruction": "xor r9d, r9d"
        },
        {
          "addr": "147653490",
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
          "addr": "147653496",
          "instruction": "mov rax, [rdi+0D8h]"
        },
        {
          "addr": "14765349d",
          "instruction": "mov rdx, [rdi+0E0h]"
        },
        {
          "addr": "1476534a4",
          "instruction": "cmp rdx, rax"
        },
        {
          "addr": "1476534a7",
          "instruction": "jz loc_14765362A",
          "refs": [
            {
              "addr": "0x14765362a",
              "name": "loc_14765362A"
            }
          ]
        },
        {
          "addr": "1476534ad",
          "instruction": "xor ebx, ebx"
        },
        {
          "addr": "1476534af",
          "instruction": "jmp short loc_1476534D6",
          "refs": [
            {
              "addr": "0x1476534d6",
              "name": "loc_1476534D6"
            }
          ]
        },
        {
          "addr": "1476534c0",
          "instruction": "inc rbx",
          "label": "loc_1476534C0"
        },
        {
          "addr": "1476534c3",
          "instruction": "mov rcx, rdx"
        },
        {
          "addr": "1476534c6",
          "instruction": "sub rcx, rax"
        },
        {
          "addr": "1476534c9",
          "instruction": "sar rcx, 3"
        },
        {
          "addr": "1476534cd",
          "instruction": "cmp rbx, rcx"
        },
        {
          "addr": "1476534d0",
          "instruction": "jnb loc_14765362A",
          "refs": [
            {
              "addr": "0x14765362a",
              "name": "loc_14765362A"
            }
          ]
        },
        {
          "addr": "1476534d6",
          "instruction": "mov rcx, [rax+rbx*8]",
          "label": "loc_1476534D6"
        },
        {
          "addr": "1476534da",
          "instruction": "mov r8d, [rcx+0A8h]"
        },
        {
          "addr": "1476534e1",
          "instruction": "cmp r8d, [rsi+0A8h]"
        },
        {
          "addr": "1476534e8",
          "instruction": "jnz short loc_1476534C0",
          "refs": [
            {
              "addr": "0x1476534c0",
              "name": "loc_1476534C0"
            }
          ]
        },
        {
          "addr": "1476534ea",
          "instruction": "mov rdx, rsi"
        },
        {
          "addr": "1476534ed",
          "instruction": "call sub_142B644A0",
          "refs": [
            {
              "addr": "0x142b644a0",
              "name": "sub_142B644A0"
            }
          ]
        },
        {
          "addr": "1476534f2",
          "instruction": "test al, al"
        },
        {
          "addr": "1476534f4",
          "instruction": "jnz loc_1476535E4",
          "refs": [
            {
              "addr": "0x1476535e4",
              "name": "loc_1476535E4"
            }
          ]
        },
        {
          "addr": "1476534fa",
          "instruction": "mov rax, [rdi+0D8h]"
        },
        {
          "addr": "147653501",
          "instruction": "mov rdx, [rdi+0E0h]"
        },
        {
          "addr": "147653508",
          "instruction": "jmp short loc_1476534C0",
          "refs": [
            {
              "addr": "0x1476534c0",
              "name": "loc_1476534C0"
            }
          ]
        },
        {
          "addr": "14765350a",
          "instruction": "setnl al",
          "label": "loc_14765350A"
        },
        {
          "addr": "14765350d",
          "instruction": "movzx eax, al"
        },
        {
          "addr": "147653510",
          "instruction": "inc eax"
        },
        {
          "addr": "147653512",
          "instruction": "mov [rbp+0D0h+var_110], rdx"
        },
        {
          "addr": "147653516",
          "instruction": "mov [rbp+0D0h+var_108], 0"
        },
        {
          "addr": "14765351c",
          "instruction": "xorps xmm6, xmm6"
        },
        {
          "addr": "14765351f",
          "instruction": "movups [rbp+0D0h+var_100], xmm6"
        },
        {
          "addr": "147653523",
          "instruction": "mov [rbp+0D0h+var_F0], 0"
        },
        {
          "addr": "14765352a",
          "instruction": "lea rdx, off_150448410",
          "refs": [
            {
              "addr": "0x150448410",
              "name": "off_150448410"
            }
          ]
        },
        {
          "addr": "147653531",
          "instruction": "mov [rbp+0D0h+var_118], rdx"
        },
        {
          "addr": "147653535",
          "instruction": "mov [rbp+0D0h+var_E8], eax"
        },
        {
          "addr": "147653538",
          "instruction": "mov [rbp+0D0h+var_E4], 1"
        },
        {
          "addr": "14765353f",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147653542",
          "instruction": "mov rax, [rax+28h]"
        },
        {
          "addr": "147653546",
          "instruction": "lea r8, [rbp+0D0h+var_118]"
        },
        {
          "addr": "14765354a",
          "instruction": "mov rdx, rsi"
        },
        {
          "addr": "14765354d",
          "instruction": "xor r9d, r9d"
        },
        {
          "addr": "147653550",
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
          "addr": "147653556",
          "instruction": "cmp ebx, 8D2h"
        },
        {
          "addr": "14765355c",
          "instruction": "jg short loc_1476535A1",
          "refs": [
            {
              "addr": "0x1476535a1",
              "name": "loc_1476535A1"
            }
          ]
        },
        {
          "addr": "14765355e",
          "instruction": "mov byte ptr [rbp+0D0h+var_B0], 0"
        },
        {
          "addr": "147653562",
          "instruction": "movaps [rbp+0D0h+var_90], xmm6"
        },
        {
          "addr": "147653566",
          "instruction": "mov [rbp+0D0h+var_80], 0"
        },
        {
          "addr": "14765356e",
          "instruction": "mov [rbp+0D0h+var_78], 0Fh"
        },
        {
          "addr": "147653576",
          "instruction": "mov rax, rbp",
          "label": "loc_147653576"
        },
        {
          "addr": "147653579",
          "instruction": "mov [rsp+150h+var_128], rax; __int64",
          "comments": [
            "__int64"
          ]
        },
        {
          "addr": "14765357e",
          "instruction": "lea rax, [rbp+0D0h+var_90]"
        },
        {
          "addr": "147653582",
          "instruction": "mov [rsp+150h+Src], rax; Src",
          "comments": [
            "Src"
          ]
        },
        {
          "addr": "147653587",
          "instruction": "mov rcx, rdi; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "14765358a",
          "instruction": "mov rdx, rsi; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "14765358d",
          "instruction": "xor r8d, r8d; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "147653590",
          "instruction": "mov r9d, 23h ; '#'; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "147653596",
          "instruction": "call sub_1476353E0",
          "refs": [
            {
              "addr": "0x1476353e0",
              "name": "sub_1476353E0"
            }
          ]
        },
        {
          "addr": "14765359b",
          "instruction": "nop"
        },
        {
          "addr": "14765359c",
          "instruction": "jmp loc_14765375D",
          "refs": [
            {
              "addr": "0x14765375d",
              "name": "loc_14765375D"
            }
          ]
        },
        {
          "addr": "1476535a1",
          "instruction": "mov byte ptr [rbp+0D0h+var_B0], 0",
          "label": "loc_1476535A1"
        },
        {
          "addr": "1476535a5",
          "instruction": "movaps [rbp+0D0h+var_90], xmm6"
        },
        {
          "addr": "1476535a9",
          "instruction": "mov [rbp+0D0h+var_80], 0"
        },
        {
          "addr": "1476535b1",
          "instruction": "mov [rbp+0D0h+var_78], 0Fh"
        },
        {
          "addr": "1476535b9",
          "instruction": "mov rax, rbp",
          "label": "loc_1476535B9"
        },
        {
          "addr": "1476535bc",
          "instruction": "mov [rsp+150h+var_128], rax; __int64",
          "comments": [
            "__int64"
          ]
        },
        {
          "addr": "1476535c1",
          "instruction": "lea rax, [rbp+0D0h+var_90]"
        },
        {
          "addr": "1476535c5",
          "instruction": "mov [rsp+150h+Src], rax; Src",
          "comments": [
            "Src"
          ]
        },
        {
          "addr": "1476535ca",
          "instruction": "mov rcx, rdi; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "1476535cd",
          "instruction": "mov rdx, rsi; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "1476535d0",
          "instruction": "xor r8d, r8d; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "1476535d3",
          "instruction": "mov r9d, 22h ; '\"'; int",
          "comments": [
            "int"
          ]
        },
        {
          "addr": "1476535d9",
          "instruction": "call sub_1476353E0",
          "refs": [
            {
              "addr": "0x1476353e0",
              "name": "sub_1476353E0"
            }
          ]
        },
        {
          "addr": "1476535de",
          "instruction": "nop"
        },
        {
          "addr": "1476535df",
          "instruction": "jmp loc_14765375D",
          "refs": [
            {
              "addr": "0x14765375d",
              "name": "loc_14765375D"
            }
          ]
        },
        {
          "addr": "1476535e4",
          "instruction": "mov rax, [rdi+0D8h]",
          "label": "loc_1476535E4"
        },
        {
          "addr": "1476535eb",
          "instruction": "mov rcx, [rax+rbx*8]"
        },
        {
          "addr": "1476535ef",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "1476535f2",
          "instruction": "jz short loc_14765362A",
          "refs": [
            {
              "addr": "0x14765362a",
              "name": "loc_14765362A"
            }
          ]
        },
        {
          "addr": "1476535f4",
          "instruction": "cmp byte ptr [rcx+199h], 0"
        },
        {
          "addr": "1476535fb",
          "instruction": "jnz short loc_14765362A",
          "refs": [
            {
              "addr": "0x14765362a",
              "name": "loc_14765362A"
            }
          ]
        },
        {
          "addr": "1476535fd",
          "instruction": "mov r9, [rcx+0E0h]"
        },
        {
          "addr": "147653604",
          "instruction": "test r9, r9"
        },
        {
          "addr": "147653607",
          "instruction": "jz short loc_14765362A",
          "refs": [
            {
              "addr": "0x14765362a",
              "name": "loc_14765362A"
            }
          ]
        },
        {
          "addr": "147653609",
          "instruction": "mov rcx, [rcx+0D8h]"
        },
        {
          "addr": "147653610",
          "instruction": "lock inc dword ptr [r9+0Ch]"
        },
        {
          "addr": "147653615",
          "instruction": "lock inc dword ptr [r9+0Ch]"
        },
        {
          "addr": "14765361a",
          "instruction": "mov rax, [rdi+0D8h]"
        },
        {
          "addr": "147653621",
          "instruction": "mov [rbp+0D0h+var_5C], 0"
        },
        {
          "addr": "147653628",
          "instruction": "jmp short loc_147653634",
          "refs": [
            {
              "addr": "0x147653634",
              "name": "loc_147653634"
            }
          ]
        },
        {
          "addr": "14765362a",
          "instruction": "mov cl, 1",
          "label": "loc_14765362A"
        },
        {
          "addr": "14765362c",
          "instruction": "mov [rbp+0D0h+var_5C], ecx"
        },
        {
          "addr": "14765362f",
          "instruction": "xor r9d, r9d"
        },
        {
          "addr": "147653632",
          "instruction": "xor ecx, ecx"
        },
        {
          "addr": "147653634",
          "instruction": "movzx edx, word ptr [rbp+0D0h+var_68]",
          "label": "loc_147653634"
        },
        {
          "addr": "147653638",
          "instruction": "mov [rbp+0D0h+var_B8], dx"
        },
        {
          "addr": "14765363c",
          "instruction": "mov [rbp+0D0h+var_B6], r14w"
        },
        {
          "addr": "147653641",
          "instruction": "mov [rbp+0D0h+var_B4], r15b"
        },
        {
          "addr": "147653645",
          "instruction": "mov [rbp+0D0h+var_B3], r12b"
        },
        {
          "addr": "147653649",
          "instruction": "movzx edx, [rbp+0D0h+var_60]"
        },
        {
          "addr": "14765364d",
          "instruction": "mov [rbp+0D0h+var_B2], dx"
        },
        {
          "addr": "147653651",
          "instruction": "movss [rbp+0D0h+var_B0], xmm6"
        },
        {
          "addr": "147653656",
          "instruction": "movzx edx, [rbp+0D0h+var_5E]"
        },
        {
          "addr": "14765365a",
          "instruction": "mov [rbp+0D0h+var_AC], dx"
        },
        {
          "addr": "14765365e",
          "instruction": "mov [rbp+0D0h+var_AA], r13b"
        },
        {
          "addr": "147653662",
          "instruction": "movzx edx, byte ptr [rbp+0D0h+var_90+4]"
        },
        {
          "addr": "147653666",
          "instruction": "mov [rbp+0D0h+var_A5], dl"
        },
        {
          "addr": "147653669",
          "instruction": "mov edx, dword ptr [rbp+0D0h+var_90]"
        },
        {
          "addr": "14765366c",
          "instruction": "mov [rbp+0D0h+var_A9], edx"
        },
        {
          "addr": "14765366f",
          "instruction": "lea r8, off_1505A66D0",
          "refs": [
            {
              "addr": "0x1505a66d0",
              "name": "off_1505A66D0"
            }
          ]
        },
        {
          "addr": "147653676",
          "instruction": "mov [rbp+0D0h+var_D0], r8"
        },
        {
          "addr": "14765367a",
          "instruction": "mov [rbp+0D0h+var_C8], rcx"
        },
        {
          "addr": "14765367e",
          "instruction": "mov [rbp+0D0h+var_68], r9"
        },
        {
          "addr": "147653682",
          "instruction": "mov [rbp+0D0h+var_C0], r9"
        },
        {
          "addr": "147653686",
          "instruction": "mov rbx, rbp"
        },
        {
          "addr": "147653689",
          "instruction": "mov [rbp+0D0h+var_98], rbx"
        },
        {
          "addr": "14765368d",
          "instruction": "mov rdx, [rdi+0E0h]"
        },
        {
          "addr": "147653694",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "147653697",
          "instruction": "cmp rdx, rax"
        },
        {
          "addr": "14765369a",
          "instruction": "jz loc_147653730",
          "refs": [
            {
              "addr": "0x147653730",
              "name": "loc_147653730"
            }
          ]
        },
        {
          "addr": "1476536a0",
          "instruction": "xor r14d, r14d"
        },
        {
          "addr": "1476536a3",
          "instruction": "jmp short loc_1476536C2",
          "refs": [
            {
              "addr": "0x1476536c2",
              "name": "loc_1476536C2"
            }
          ]
        },
        {
          "addr": "1476536b0",
          "instruction": "inc r14",
          "label": "loc_1476536B0"
        },
        {
          "addr": "1476536b3",
          "instruction": "mov rcx, rdx"
        },
        {
          "addr": "1476536b6",
          "instruction": "sub rcx, rax"
        },
        {
          "addr": "1476536b9",
          "instruction": "sar rcx, 3"
        },
        {
          "addr": "1476536bd",
          "instruction": "cmp r14, rcx"
        },
        {
          "addr": "1476536c0",
          "instruction": "jnb short loc_147653724",
          "refs": [
            {
              "addr": "0x147653724",
              "name": "loc_147653724"
            }
          ]
        },
        {
          "addr": "1476536c2",
          "instruction": "mov rcx, [rax+r14*8]",
          "label": "loc_1476536C2"
        },
        {
          "addr": "1476536c6",
          "instruction": "mov r8d, [rcx+0A8h]"
        },
        {
          "addr": "1476536cd",
          "instruction": "cmp r8d, [rsi+0A8h]"
        },
        {
          "addr": "1476536d4",
          "instruction": "jnz short loc_1476536B0",
          "refs": [
            {
              "addr": "0x1476536b0",
              "name": "loc_1476536B0"
            }
          ]
        },
        {
          "addr": "1476536d6",
          "instruction": "mov rdx, rsi",
          "label": "loc_1476536D6"
        },
        {
          "addr": "1476536d9",
          "instruction": "call sub_142B644A0",
          "refs": [
            {
              "addr": "0x142b644a0",
              "name": "sub_142B644A0"
            }
          ]
        },
        {
          "addr": "1476536de",
          "instruction": "nop"
        },
        {
          "addr": "1476536df",
          "instruction": "test al, al"
        },
        {
          "addr": "1476536e1",
          "instruction": "jnz short loc_1476536F3",
          "refs": [
            {
              "addr": "0x1476536f3",
              "name": "loc_1476536F3"
            }
          ]
        },
        {
          "addr": "1476536e3",
          "instruction": "mov rax, [rdi+0D8h]"
        },
        {
          "addr": "1476536ea",
          "instruction": "mov rdx, [rdi+0E0h]"
        },
        {
          "addr": "1476536f1",
          "instruction": "jmp short loc_1476536B0",
          "refs": [
            {
              "addr": "0x1476536b0",
              "name": "loc_1476536B0"
            }
          ]
        },
        {
          "addr": "1476536f3",
          "instruction": "mov rax, [rdi+0D8h]",
          "label": "loc_1476536F3"
        },
        {
          "addr": "1476536fa",
          "instruction": "mov rax, [rax+r14*8]"
        },
        {
          "addr": "1476536fe",
          "instruction": "test rax, rax"
        },
        {
          "addr": "147653701",
          "instruction": "jz short loc_147653724",
          "refs": [
            {
              "addr": "0x147653724",
              "name": "loc_147653724"
            }
          ]
        },
        {
          "addr": "147653703",
          "instruction": "cmp byte ptr [rax+199h], 0"
        },
        {
          "addr": "14765370a",
          "instruction": "jnz short loc_147653724",
          "refs": [
            {
              "addr": "0x147653724",
              "name": "loc_147653724"
            }
          ]
        },
        {
          "addr": "14765370c",
          "instruction": "mov rcx, [rax+118h]"
        },
        {
          "addr": "147653713",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147653716",
          "instruction": "mov rax, [rax+20h]"
        },
        {
          "addr": "14765371a",
          "instruction": "mov rdx, rbp"
        },
        {
          "addr": "14765371d",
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
          "addr": "147653723",
          "instruction": "nop"
        },
        {
          "addr": "147653724",
          "instruction": "mov rcx, [rbp+0D0h+var_98]",
          "label": "loc_147653724"
        },
        {
          "addr": "147653728",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "14765372b",
          "instruction": "jz short loc_147653740",
          "refs": [
            {
              "addr": "0x147653740",
              "name": "loc_147653740"
            }
          ]
        },
        {
          "addr": "14765372d",
          "instruction": "mov r8, [rcx]"
        },
        {
          "addr": "147653730",
          "instruction": "cmp rcx, rbx",
          "label": "loc_147653730"
        },
        {
          "addr": "147653733",
          "instruction": "setnz dl"
        },
        {
          "addr": "147653736",
          "instruction": "mov rax, [r8+20h]"
        },
        {
          "addr": "14765373a",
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
          "addr": "147653740",
          "instruction": "cmp byte ptr [rbp+0D0h+var_5C], 0",
          "label": "loc_147653740"
        },
        {
          "addr": "147653744",
          "instruction": "mov rcx, [rbp+0D0h+var_68]"
        },
        {
          "addr": "147653748",
          "instruction": "jnz short loc_14765375D",
          "refs": [
            {
              "addr": "0x14765375d",
              "name": "loc_14765375D"
            }
          ]
        },
        {
          "addr": "14765374a",
          "instruction": "lock dec dword ptr [rcx+0Ch]"
        },
        {
          "addr": "14765374e",
          "instruction": "jnz short loc_14765375D",
          "refs": [
            {
              "addr": "0x14765375d",
              "name": "loc_14765375D"
            }
          ]
        },
        {
          "addr": "147653750",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147653753",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "147653757",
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
          "addr": "14765375d",
          "instruction": "movaps xmm6, [rbp+0D0h+var_50]",
          "label": "loc_14765375D"
        },
        {
          "addr": "147653764",
          "instruction": "add rsp, 118h"
        },
        {
          "addr": "14765376b",
          "instruction": "pop rbx"
        },
        {
          "addr": "14765376c",
          "instruction": "pop rdi"
        },
        {
          "addr": "14765376d",
          "instruction": "pop rsi"
        },
        {
          "addr": "14765376e",
          "instruction": "pop r12"
        },
        {
          "addr": "147653770",
          "instruction": "pop r13"
        },
        {
          "addr": "147653772",
          "instruction": "pop r14"
        },
        {
          "addr": "147653774",
          "instruction": "pop r15"
        },
        {
          "addr": "147653776",
          "instruction": "pop rbp"
        },
        {
          "addr": "147653777",
          "instruction": "retn"
        },
        {
          "addr": "147653780",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_147653780"
        },
        {
          "addr": "147653785",
          "instruction": "push rbp"
        },
        {
          "addr": "147653786",
          "instruction": "push r15"
        },
        {
          "addr": "147653788",
          "instruction": "push r14"
        },
        {
          "addr": "14765378a",
          "instruction": "push r13"
        },
        {
          "addr": "14765378c",
          "instruction": "push r12"
        },
        {
          "addr": "14765378e",
          "instruction": "push rsi"
        },
        {
          "addr": "14765378f",
          "instruction": "push rdi"
        },
        {
          "addr": "147653790",
          "instruction": "push rbx"
        },
        {
          "addr": "147653791",
          "instruction": "sub rsp, 48h"
        },
        {
          "addr": "147653795",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "14765379c",
          "instruction": "movaps [rsp+80h+var_50], xmm6"
        },
        {
          "addr": "1476537a1",
          "instruction": "lea rcx, [rbp+0D0h+var_90]"
        },
        {
          "addr": "1476537a5",
          "instruction": "call sub_14002AF30",
          "refs": [
            {
              "addr": "0x14002af30",
              "name": "sub_14002AF30"
            }
          ]
        },
        {
          "addr": "1476537aa",
          "instruction": "movaps xmm6, [rsp+80h+var_50]"
        },
        {
          "addr": "1476537af",
          "instruction": "add rsp, 48h"
        },
        {
          "addr": "1476537b3",
          "instruction": "pop rbx"
        },
        {
          "addr": "1476537b4",
          "instruction": "pop rdi"
        },
        {
          "addr": "1476537b5",
          "instruction": "pop rsi"
        },
        {
          "addr": "1476537b6",
          "instruction": "pop r12"
        },
        {
          "addr": "1476537b8",
          "instruction": "pop r13"
        },
        {
          "addr": "1476537ba",
          "instruction": "pop r14"
        },
        {
          "addr": "1476537bc",
          "instruction": "pop r15"
        },
        {
          "addr": "1476537be",
          "instruction": "pop rbp"
        },
        {
          "addr": "1476537bf",
          "instruction": "retn"
        },
        {
          "addr": "1476537c0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_1476537C0"
        },
        {
          "addr": "1476537c5",
          "instruction": "push rbp"
        },
        {
          "addr": "1476537c6",
          "instruction": "push r15"
        },
        {
          "addr": "1476537c8",
          "instruction": "push r14"
        },
        {
          "addr": "1476537ca",
          "instruction": "push r13"
        },
        {
          "addr": "1476537cc",
          "instruction": "push r12"
        },
        {
          "addr": "1476537ce",
          "instruction": "push rsi"
        },
        {
          "addr": "1476537cf",
          "instruction": "push rdi"
        },
        {
          "addr": "1476537d0",
          "instruction": "push rbx"
        },
        {
          "addr": "1476537d1",
          "instruction": "sub rsp, 48h"
        },
        {
          "addr": "1476537d5",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "1476537dc",
          "instruction": "movaps [rsp+80h+var_50], xmm6"
        },
        {
          "addr": "1476537e1",
          "instruction": "mov rcx, [rbp+0D0h+var_98]"
        },
        {
          "addr": "1476537e5",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "1476537e8",
          "instruction": "jz short loc_147653800",
          "refs": [
            {
              "addr": "0x147653800",
              "name": "loc_147653800"
            }
          ]
        },
        {
          "addr": "1476537ea",
          "instruction": "mov rax, rbp"
        },
        {
          "addr": "1476537ed",
          "instruction": "cmp rcx, rax"
        },
        {
          "addr": "1476537f0",
          "instruction": "setnz dl"
        },
        {
          "addr": "1476537f3",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "1476537f6",
          "instruction": "mov rax, [rax+20h]"
        },
        {
          "addr": "1476537fa",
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
          "addr": "147653800",
          "instruction": "cmp byte ptr [rbp+0D0h+var_5C], 0",
          "label": "loc_147653800"
        },
        {
          "addr": "147653804",
          "instruction": "jnz short loc_147653821",
          "refs": [
            {
              "addr": "0x147653821",
              "name": "loc_147653821"
            }
          ]
        },
        {
          "addr": "147653806",
          "instruction": "mov rax, [rbp+0D0h+var_68]"
        },
        {
          "addr": "14765380a",
          "instruction": "lock dec dword ptr [rax+0Ch]"
        },
        {
          "addr": "14765380e",
          "instruction": "jnz short loc_147653821",
          "refs": [
            {
              "addr": "0x147653821",
              "name": "loc_147653821"
            }
          ]
        },
        {
          "addr": "147653810",
          "instruction": "mov rcx, [rbp+0D0h+var_68]"
        },
        {
          "addr": "147653814",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "147653817",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "14765381b",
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
          "addr": "147653821",
          "instruction": "movaps xmm6, [rsp+80h+var_50]",
          "label": "loc_147653821"
        },
        {
          "addr": "147653826",
          "instruction": "add rsp, 48h"
        },
        {
          "addr": "14765382a",
          "instruction": "pop rbx"
        },
        {
          "addr": "14765382b",
          "instruction": "pop rdi"
        },
        {
          "addr": "14765382c",
          "instruction": "pop rsi"
        },
        {
          "addr": "14765382d",
          "instruction": "pop r12"
        },
        {
          "addr": "14765382f",
          "instruction": "pop r13"
        },
        {
          "addr": "147653831",
          "instruction": "pop r14"
        },
        {
          "addr": "147653833",
          "instruction": "pop r15"
        },
        {
          "addr": "147653835",
          "instruction": "pop rbp"
        },
        {
          "addr": "147653836",
          "instruction": "retn"
        },
        {
          "addr": "147653840",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_147653840"
        }
      ],
      "stack_frame": [
        {
          "name": "Src",
          "offset": "0x20",
          "size": "0x8",
          "type": "void *"
        },
        {
          "name": "var_128",
          "offset": "0x28",
          "size": "0x8",
          "type": "__int64"
        },
        {
          "name": "var_118",
          "offset": "0x38",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_110",
          "offset": "0x40",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_108",
          "offset": "0x48",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_100",
          "offset": "0x50",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_F0",
          "offset": "0x60",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_E8",
          "offset": "0x68",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_E4",
          "offset": "0x6c",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_E0",
          "offset": "0x70",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_DC",
          "offset": "0x74",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_D8",
          "offset": "0x78",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_D0",
          "offset": "0x80",
          "size": "0x8",
          "type": "__int64"
        },
        {
          "name": "var_C8",
          "offset": "0x88",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_C0",
          "offset": "0x90",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B8",
          "offset": "0x98",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_B6",
          "offset": "0x9a",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_B4",
          "offset": "0x9c",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_B3",
          "offset": "0x9d",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_B2",
          "offset": "0x9e",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_B0",
          "offset": "0xa0",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_AC",
          "offset": "0xa4",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_AA",
          "offset": "0xa6",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_A9",
          "offset": "0xa7",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_A5",
          "offset": "0xab",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_98",
          "offset": "0xb8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_90",
          "offset": "0xc0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_80",
          "offset": "0xd0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_78",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0xe8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0xf0",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_5E",
          "offset": "0xf2",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_5C",
          "offset": "0xf4",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_58",
          "offset": "0xf8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x100",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x150",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x158",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x168",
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
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 300,
    "total_instructions": null,
    "cursor": {
      "next": 300
    }
  },
  "outputTable": {
    "result": [
      {
        "addr": "0x15031CD20",
        "data": "0x40 0xb3 0x11 0x41 0x1 0x0 0x0 0x0 0xf0 0xf1 0x10 0x41 0x1 0x0 0x0 0x0 0xe0 0xfb 0x10 0x41 0x1 0x0 0x0 0x0 0x0 0xfd 0x10 0x41 0x1 0x0 0x0 0x0 0x0 0xfd 0x10 0x41 0x1 0x0 0x0 0x0 0x90 0x3 0x11 0x41 0x1 0x0 0x0 0x0 0x90 0x3 0x11 0x41 0x1 0x0 0x0 0x0 0xc0 0xd 0x11 0x41 0x1 0x0 0x0 0x0 0x20 0xa 0x11 0x41 0x1 0x0 0x0 0x0 0xc0 0xd 0x11 0x41 0x1 0x0 0x0 0x0 0x50 0x14 0x11 0x41 0x1 0x0 0x0 0x0 0x50 0x14 0x11 0x41 0x1 0x0 0x0 0x0 0x60 0x29 0x11 0x41 0x1 0x0 0x0 0x0 0xa0 0x2f 0x11 0x41 0x1 0x0 0x0 0x0 0x40 0x29 0x11 0x41 0x1 0x0 0x0 0x0 0xf0 0x2f 0x11 0x41 0x1 0x0 0x0 0x0 0xf0 0x1a 0x11 0x41 0x1 0x0 0x0 0x0 0x90 0x1e 0x11 0x41 0x1 0x0 0x0 0x0 0x20 0x21 0x11 0x41 0x1 0x0 0x0 0x0 0x40 0x21 0x11 0x41 0x1 0x0 0x0 0x0"
      }
    ]
  },
  "outputTableXrefs": {
    "result": [
      {
        "addr": "0x15031CD20",
        "xrefs": [
          {
            "addr": "0x140d7583c",
            "type": "data",
            "fn": {
              "addr": "0x140d756e0",
              "name": "sub_140D756E0",
              "size": "0xf6d"
            }
          },
          {
            "addr": "0x140e0b0c6",
            "type": "data",
            "fn": {
              "addr": "0x140e0b070",
              "name": "sub_140E0B070",
              "size": "0x242"
            }
          },
          {
            "addr": "0x14167a9c2",
            "type": "data",
            "fn": {
              "addr": "0x14167a060",
              "name": "sub_14167A060",
              "size": "0x103e"
            }
          },
          {
            "addr": "0x14203d57e",
            "type": "data",
            "fn": {
              "addr": "0x14203c5b0",
              "name": "sub_14203C5B0",
              "size": "0x15e4"
            }
          },
          {
            "addr": "0x14203df05",
            "type": "data",
            "fn": {
              "addr": "0x14203de70",
              "name": "sub_14203DE70",
              "size": "0x20d"
            }
          },
          {
            "addr": "0x142980ba3",
            "type": "data",
            "fn": {
              "addr": "0x1429809d0",
              "name": "sub_1429809D0",
              "size": "0x4ed"
            }
          },
          {
            "addr": "0x142b6b580",
            "type": "data",
            "fn": {
              "addr": "0x142b6b240",
              "name": "sub_142B6B240",
              "size": "0x7a7"
            }
          },
          {
            "addr": "0x143dbdf48",
            "type": "data",
            "fn": {
              "addr": "0x143dbdef0",
              "name": "sub_143DBDEF0",
              "size": "0x14d"
            }
          },
          {
            "addr": "0x143f118c6",
            "type": "data",
            "fn": {
              "addr": "0x143f114c0",
              "name": "sub_143F114C0",
              "size": "0xe73"
            }
          },
          {
            "addr": "0x144b8f4ac",
            "type": "data",
            "fn": {
              "addr": "0x144b8ed90",
              "name": "sub_144B8ED90",
              "size": "0xb35"
            }
          },
          {
            "addr": "0x144b8fef3",
            "type": "data",
            "fn": {
              "addr": "0x144b8fb60",
              "name": "sub_144B8FB60",
              "size": "0x9b6"
            }
          },
          {
            "addr": "0x144b90835",
            "type": "data",
            "fn": {
              "addr": "0x144b906a0",
              "name": "sub_144B906A0",
              "size": "0x4d9"
            }
          },
          {
            "addr": "0x144b90dfa",
            "type": "data",
            "fn": {
              "addr": "0x144b90c60",
              "name": "sub_144B90C60",
              "size": "0x1198"
            }
          },
          {
            "addr": "0x144b92886",
            "type": "data",
            "fn": {
              "addr": "0x144b92240",
              "name": "sub_144B92240",
              "size": "0xa77"
            }
          },
          {
            "addr": "0x144b930ea",
            "type": "data",
            "fn": {
              "addr": "0x144b93020",
              "name": "sub_144B93020",
              "size": "0x818"
            }
          },
          {
            "addr": "0x144b93d8d",
            "type": "data",
            "fn": {
              "addr": "0x144b938c0",
              "name": "sub_144B938C0",
              "size": "0xff8"
            }
          },
          {
            "addr": "0x144b9417c",
            "type": "data",
            "fn": {
              "addr": "0x144b938c0",
              "name": "sub_144B938C0",
              "size": "0xff8"
            }
          },
          {
            "addr": "0x145dcfa05",
            "type": "data",
            "fn": {
              "addr": "0x145dcf980",
              "name": "sub_145DCF980",
              "size": "0x522"
            }
          },
          {
            "addr": "0x145dd13b5",
            "type": "data",
            "fn": {
              "addr": "0x145dd1330",
              "name": "sub_145DD1330",
              "size": "0x522"
            }
          },
          {
            "addr": "0x145dd4335",
            "type": "data",
            "fn": {
              "addr": "0x145dd42b0",
              "name": "sub_145DD42B0",
              "size": "0x522"
            }
          },
          {
            "addr": "0x145dd5cd5",
            "type": "data",
            "fn": {
              "addr": "0x145dd5c50",
              "name": "sub_145DD5C50",
              "size": "0x522"
            }
          },
          {
            "addr": "0x145dd7645",
            "type": "data",
            "fn": {
              "addr": "0x145dd75c0",
              "name": "sub_145DD75C0",
              "size": "0x522"
            }
          },
          {
            "addr": "0x147055de4",
            "type": "data",
            "fn": {
              "addr": "0x147055440",
              "name": "sub_147055440",
              "size": "0x1870"
            }
          },
          {
            "addr": "0x1470567ba",
            "type": "data",
            "fn": {
              "addr": "0x147055440",
              "name": "sub_147055440",
              "size": "0x1870"
            }
          },
          {
            "addr": "0x14705f189",
            "type": "data",
            "fn": {
              "addr": "0x14705f070",
              "name": "sub_14705F070",
              "size": "0xb08"
            }
          },
          {
            "addr": "0x147139e83",
            "type": "data",
            "fn": {
              "addr": "0x147139e30",
              "name": "sub_147139E30",
              "size": "0x1cc"
            }
          },
          {
            "addr": "0x147180c5e",
            "type": "data",
            "fn": {
              "addr": "0x147180af0",
              "name": "sub_147180AF0",
              "size": "0xaed"
            }
          },
          {
            "addr": "0x1472ac855",
            "type": "data",
            "fn": {
              "addr": "0x1472ac7d0",
              "name": "sub_1472AC7D0",
              "size": "0x522"
            }
          },
          {
            "addr": "0x1472aef05",
            "type": "data",
            "fn": {
              "addr": "0x1472aee80",
              "name": "sub_1472AEE80",
              "size": "0x522"
            }
          },
          {
            "addr": "0x1472b2595",
            "type": "data",
            "fn": {
              "addr": "0x1472b2510",
              "name": "sub_1472B2510",
              "size": "0x522"
            }
          }
        ],
        "more": true,
        "xref_count": 30
      }
    ]
  }
}
```
