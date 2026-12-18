# Full assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6. AMD64 instructions. Pages follow IDA cursor until done.

```json
{
  "addr": "0x140E09690",
  "pages": [
    {
      "addr": "0x140E09690",
      "asm": {
        "name": "sub_140E09690",
        "start_ea": "0x140e09690",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e09690",
            "instruction": "push rbp",
            "label": "sub_140E09690"
          },
          {
            "addr": "140e09691",
            "instruction": "push r15"
          },
          {
            "addr": "140e09693",
            "instruction": "push r14"
          },
          {
            "addr": "140e09695",
            "instruction": "push r13"
          },
          {
            "addr": "140e09697",
            "instruction": "push r12"
          },
          {
            "addr": "140e09699",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0969a",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0969b",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0969c",
            "instruction": "sub rsp, 188h"
          },
          {
            "addr": "140e096a3",
            "instruction": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "140e096ab",
            "instruction": "movaps [rbp+140h+var_50], xmm6"
          },
          {
            "addr": "140e096b2",
            "instruction": "mov [rbp+140h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "140e096bd",
            "instruction": "cmp byte ptr [rcx+88h], 1"
          },
          {
            "addr": "140e096c4",
            "instruction": "jnz loc_140E0A57A",
            "refs": [
              {
                "addr": "0x140e0a57a",
                "name": "loc_140E0A57A"
              }
            ]
          },
          {
            "addr": "140e096ca",
            "instruction": "lea rdi, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e096ce",
            "instruction": "mov [rbp+140h+var_60], rcx"
          },
          {
            "addr": "140e096d5",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e096d8",
            "instruction": "call sub_140E06010",
            "refs": [
              {
                "addr": "0x140e06010",
                "name": "sub_140E06010"
              }
            ]
          },
          {
            "addr": "140e096dd",
            "instruction": "mov rcx, [rbp+140h+var_F0]"
          },
          {
            "addr": "140e096e1",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e096e5",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e096e9",
            "instruction": "jb short loc_140E096EF",
            "refs": [
              {
                "addr": "0x140e096ef",
                "name": "loc_140E096EF"
              }
            ]
          },
          {
            "addr": "140e096eb",
            "instruction": "mov rdi, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e096ef",
            "instruction": "test rcx, rcx",
            "label": "loc_140E096EF"
          },
          {
            "addr": "140e096f2",
            "instruction": "jz loc_140E0984F",
            "refs": [
              {
                "addr": "0x140e0984f",
                "name": "loc_140E0984F"
              }
            ]
          },
          {
            "addr": "140e096f8",
            "instruction": "xor r8d, r8d"
          },
          {
            "addr": "140e096fb",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e096fd",
            "instruction": "xor r10d, r10d"
          },
          {
            "addr": "140e09700",
            "instruction": "xor r11d, r11d"
          },
          {
            "addr": "140e09703",
            "instruction": "xor r9d, r9d"
          },
          {
            "addr": "140e09706",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e09709",
            "instruction": "jmp short loc_140E0971F",
            "refs": [
              {
                "addr": "0x140e0971f",
                "name": "loc_140E0971F"
              }
            ]
          },
          {
            "addr": "140e09710",
            "instruction": "xor r9d, r9d",
            "label": "loc_140E09710"
          },
          {
            "addr": "140e09713",
            "instruction": "inc r8",
            "label": "loc_140E09713"
          },
          {
            "addr": "140e09716",
            "instruction": "cmp r8, rcx"
          },
          {
            "addr": "140e09719",
            "instruction": "jnb loc_140E0984F",
            "refs": [
              {
                "addr": "0x140e0984f",
                "name": "loc_140E0984F"
              }
            ]
          },
          {
            "addr": "140e0971f",
            "instruction": "movzx ebx, byte ptr [rdi+r8]",
            "label": "loc_140E0971F"
          },
          {
            "addr": "140e09724",
            "instruction": "movzx esi, bl"
          },
          {
            "addr": "140e09727",
            "instruction": "test r13b, 1"
          },
          {
            "addr": "140e0972b",
            "instruction": "jz short loc_140E09750",
            "refs": [
              {
                "addr": "0x140e09750",
                "name": "loc_140E09750"
              }
            ]
          },
          {
            "addr": "140e0972d",
            "instruction": "mov r13b, 1"
          },
          {
            "addr": "140e09730",
            "instruction": "test r9b, 1"
          },
          {
            "addr": "140e09734",
            "instruction": "jnz short loc_140E09710",
            "refs": [
              {
                "addr": "0x140e09710",
                "name": "loc_140E09710"
              }
            ]
          },
          {
            "addr": "140e09736",
            "instruction": "cmp esi, 5Ch ; '\\'"
          },
          {
            "addr": "140e09739",
            "instruction": "jz loc_140E097E2",
            "refs": [
              {
                "addr": "0x140e097e2",
                "name": "loc_140E097E2"
              }
            ]
          },
          {
            "addr": "140e0973f",
            "instruction": "cmp esi, 22h ; '\"'"
          },
          {
            "addr": "140e09742",
            "instruction": "jnz short loc_140E09710",
            "refs": [
              {
                "addr": "0x140e09710",
                "name": "loc_140E09710"
              }
            ]
          },
          {
            "addr": "140e09744",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e09747",
            "instruction": "jmp short loc_140E09710",
            "refs": [
              {
                "addr": "0x140e09710",
                "name": "loc_140E09710"
              }
            ]
          },
          {
            "addr": "140e09750",
            "instruction": "test r11b, 1",
            "label": "loc_140E09750"
          },
          {
            "addr": "140e09754",
            "instruction": "jz short loc_140E09770",
            "refs": [
              {
                "addr": "0x140e09770",
                "name": "loc_140E09770"
              }
            ]
          },
          {
            "addr": "140e09756",
            "instruction": "cmp esi, 0Dh"
          },
          {
            "addr": "140e09759",
            "instruction": "jz short loc_140E097A0",
            "refs": [
              {
                "addr": "0x140e097a0",
                "name": "loc_140E097A0"
              }
            ]
          },
          {
            "addr": "140e0975b",
            "instruction": "cmp esi, 0Ah"
          },
          {
            "addr": "140e0975e",
            "instruction": "jz short loc_140E097A0",
            "refs": [
              {
                "addr": "0x140e097a0",
                "name": "loc_140E097A0"
              }
            ]
          },
          {
            "addr": "140e09760",
            "instruction": "mov r11b, 1"
          },
          {
            "addr": "140e09763",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e09766",
            "instruction": "jmp short loc_140E09713",
            "refs": [
              {
                "addr": "0x140e09713",
                "name": "loc_140E09713"
              }
            ]
          },
          {
            "addr": "140e09770",
            "instruction": "test r10b, 1",
            "label": "loc_140E09770"
          },
          {
            "addr": "140e09774",
            "instruction": "jz short loc_140E097AB",
            "refs": [
              {
                "addr": "0x140e097ab",
                "name": "loc_140E097AB"
              }
            ]
          },
          {
            "addr": "140e09776",
            "instruction": "mov r10b, 1"
          },
          {
            "addr": "140e09779",
            "instruction": "cmp bl, 2Ah ; '*'"
          },
          {
            "addr": "140e0977c",
            "instruction": "jnz short loc_140E097A0",
            "refs": [
              {
                "addr": "0x140e097a0",
                "name": "loc_140E097A0"
              }
            ]
          },
          {
            "addr": "140e0977e",
            "instruction": "lea r11, [r8+1]"
          },
          {
            "addr": "140e09782",
            "instruction": "cmp r11, rcx"
          },
          {
            "addr": "140e09785",
            "instruction": "jnb short loc_140E097A0",
            "refs": [
              {
                "addr": "0x140e097a0",
                "name": "loc_140E097A0"
              }
            ]
          },
          {
            "addr": "140e09787",
            "instruction": "cmp byte ptr [rdi+r8+1], 2Fh ; '/'"
          },
          {
            "addr": "140e0978d",
            "instruction": "setnz r10b"
          },
          {
            "addr": "140e09791",
            "instruction": "cmovz r8, r11"
          },
          {
            "addr": "140e09795",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "140e097a0",
            "instruction": "xor r13d, r13d",
            "label": "loc_140E097A0"
          },
          {
            "addr": "140e097a3",
            "instruction": "xor r11d, r11d"
          },
          {
            "addr": "140e097a6",
            "instruction": "jmp loc_140E09713",
            "refs": [
              {
                "addr": "0x140e09713",
                "name": "loc_140E09713"
              }
            ]
          },
          {
            "addr": "140e097ab",
            "instruction": "cmp bl, 22h ; '\"'",
            "label": "loc_140E097AB"
          },
          {
            "addr": "140e097ae",
            "instruction": "jz short loc_140E097EA",
            "refs": [
              {
                "addr": "0x140e097ea",
                "name": "loc_140E097EA"
              }
            ]
          },
          {
            "addr": "140e097b0",
            "instruction": "cmp esi, 2Fh ; '/'"
          },
          {
            "addr": "140e097b3",
            "instruction": "jnz short loc_140E097EF",
            "refs": [
              {
                "addr": "0x140e097ef",
                "name": "loc_140E097EF"
              }
            ]
          },
          {
            "addr": "140e097b5",
            "instruction": "lea rsi, [r8+1]"
          },
          {
            "addr": "140e097b9",
            "instruction": "mov bl, 0Fh"
          },
          {
            "addr": "140e097bb",
            "instruction": "cmp rsi, rcx"
          },
          {
            "addr": "140e097be",
            "instruction": "jnb short loc_140E09818",
            "refs": [
              {
                "addr": "0x140e09818",
                "name": "loc_140E09818"
              }
            ]
          },
          {
            "addr": "140e097c0",
            "instruction": "movzx r10d, byte ptr [rdi+rsi]"
          },
          {
            "addr": "140e097c5",
            "instruction": "cmp r10d, 2Fh ; '/'"
          },
          {
            "addr": "140e097c9",
            "instruction": "jz short loc_140E0983E",
            "refs": [
              {
                "addr": "0x140e0983e",
                "name": "loc_140E0983E"
              }
            ]
          },
          {
            "addr": "140e097cb",
            "instruction": "cmp r10d, 2Ah ; '*'"
          },
          {
            "addr": "140e097cf",
            "instruction": "jnz short loc_140E09818",
            "refs": [
              {
                "addr": "0x140e09818",
                "name": "loc_140E09818"
              }
            ]
          },
          {
            "addr": "140e097d1",
            "instruction": "mov r10b, 1"
          },
          {
            "addr": "140e097d4",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e097d7",
            "instruction": "xor r11d, r11d"
          },
          {
            "addr": "140e097da",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "140e097dd",
            "instruction": "jmp loc_140E09713",
            "refs": [
              {
                "addr": "0x140e09713",
                "name": "loc_140E09713"
              }
            ]
          },
          {
            "addr": "140e097e2",
            "instruction": "mov r9b, 1",
            "label": "loc_140E097E2"
          },
          {
            "addr": "140e097e5",
            "instruction": "jmp loc_140E09713",
            "refs": [
              {
                "addr": "0x140e09713",
                "name": "loc_140E09713"
              }
            ]
          },
          {
            "addr": "140e097ea",
            "instruction": "mov r13b, 1",
            "label": "loc_140E097EA"
          },
          {
            "addr": "140e097ed",
            "instruction": "jmp short loc_140E09833",
            "refs": [
              {
                "addr": "0x140e09833",
                "name": "loc_140E09833"
              }
            ]
          },
          {
            "addr": "140e097ef",
            "instruction": "and bl, 0DFh",
            "label": "loc_140E097EF"
          },
          {
            "addr": "140e097f2",
            "instruction": "cmp bl, 5Bh ; '['"
          },
          {
            "addr": "140e097f5",
            "instruction": "jnz short loc_140E09818",
            "refs": [
              {
                "addr": "0x140e09818",
                "name": "loc_140E09818"
              }
            ]
          },
          {
            "addr": "140e097f7",
            "instruction": "inc rdx"
          },
          {
            "addr": "140e097fa",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e097fd",
            "instruction": "mov r11d, 0"
          },
          {
            "addr": "140e09803",
            "instruction": "mov r10d, 0"
          },
          {
            "addr": "140e09809",
            "instruction": "cmp rdx, 40h ; '@'"
          },
          {
            "addr": "140e0980d",
            "instruction": "jbe loc_140E09713",
            "refs": [
              {
                "addr": "0x140e09713",
                "name": "loc_140E09713"
              }
            ]
          },
          {
            "addr": "140e09813",
            "instruction": "jmp loc_140E09A16",
            "refs": [
              {
                "addr": "0x140e09a16",
                "name": "loc_140E09A16"
              }
            ]
          },
          {
            "addr": "140e09818",
            "instruction": "cmp bl, 5Dh ; ']'",
            "label": "loc_140E09818"
          },
          {
            "addr": "140e0981b",
            "instruction": "setz r10b"
          },
          {
            "addr": "140e0981f",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "140e09822",
            "instruction": "setnz r11b"
          },
          {
            "addr": "140e09826",
            "instruction": "and r11b, r10b"
          },
          {
            "addr": "140e09829",
            "instruction": "movzx r10d, r11b"
          },
          {
            "addr": "140e0982d",
            "instruction": "sub rdx, r10"
          },
          {
            "addr": "140e09830",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e09833",
            "instruction": "xor r11d, r11d",
            "label": "loc_140E09833"
          },
          {
            "addr": "140e09836",
            "instruction": "xor r10d, r10d"
          },
          {
            "addr": "140e09839",
            "instruction": "jmp loc_140E09713",
            "refs": [
              {
                "addr": "0x140e09713",
                "name": "loc_140E09713"
              }
            ]
          },
          {
            "addr": "140e0983e",
            "instruction": "xor r13d, r13d",
            "label": "loc_140E0983E"
          },
          {
            "addr": "140e09841",
            "instruction": "mov r11b, 1"
          },
          {
            "addr": "140e09844",
            "instruction": "xor r10d, r10d"
          },
          {
            "addr": "140e09847",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "140e0984a",
            "instruction": "jmp loc_140E09713",
            "refs": [
              {
                "addr": "0x140e09713",
                "name": "loc_140E09713"
              }
            ]
          },
          {
            "addr": "140e0984f",
            "instruction": "lea rdi, [rbp+140h+var_80]",
            "label": "loc_140E0984F"
          },
          {
            "addr": "140e09856",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e0985d",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e09860",
            "instruction": "call sub_140E06270",
            "refs": [
              {
                "addr": "0x140e06270",
                "name": "sub_140E06270"
              }
            ]
          },
          {
            "addr": "140e09865",
            "instruction": "nop"
          },
          {
            "addr": "140e09866",
            "instruction": "mov rax, [rbp+140h+var_68]",
            "label": "loc_140E09866"
          },
          {
            "addr": "140e0986d",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09871",
            "instruction": "mov rcx, qword ptr [rbp+140h+var_80]"
          },
          {
            "addr": "140e09878",
            "instruction": "mov rdx, [rbp+140h+var_70]"
          },
          {
            "addr": "140e0987f",
            "instruction": "cmovnb rdi, rcx"
          },
          {
            "addr": "140e09883",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "140e09886",
            "instruction": "jz loc_140E099D8",
            "refs": [
              {
                "addr": "0x140e099d8",
                "name": "loc_140E099D8"
              }
            ]
          },
          {
            "addr": "140e0988c",
            "instruction": "xor r9d, r9d"
          },
          {
            "addr": "140e0988f",
            "instruction": "xor r8d, r8d"
          },
          {
            "addr": "140e09892",
            "instruction": "xor r11d, r11d"
          },
          {
            "addr": "140e09895",
            "instruction": "xor esi, esi"
          },
          {
            "addr": "140e09897",
            "instruction": "xor r10d, r10d"
          },
          {
            "addr": "140e0989a",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e0989d",
            "instruction": "jmp short loc_140E098AF",
            "refs": [
              {
                "addr": "0x140e098af",
                "name": "loc_140E098AF"
              }
            ]
          },
          {
            "addr": "140e098a0",
            "instruction": "xor r10d, r10d",
            "label": "loc_140E098A0"
          },
          {
            "addr": "140e098a3",
            "instruction": "inc r9",
            "label": "loc_140E098A3"
          },
          {
            "addr": "140e098a6",
            "instruction": "cmp r9, rdx"
          },
          {
            "addr": "140e098a9",
            "instruction": "jnb loc_140E099D8",
            "refs": [
              {
                "addr": "0x140e099d8",
                "name": "loc_140E099D8"
              }
            ]
          },
          {
            "addr": "140e098af",
            "instruction": "movzx ebx, byte ptr [rdi+r9]",
            "label": "loc_140E098AF"
          },
          {
            "addr": "140e098b4",
            "instruction": "movzx r14d, bl"
          },
          {
            "addr": "140e098b8",
            "instruction": "test r13b, 1"
          },
          {
            "addr": "140e098bc",
            "instruction": "jz short loc_140E098E0",
            "refs": [
              {
                "addr": "0x140e098e0",
                "name": "loc_140E098E0"
              }
            ]
          },
          {
            "addr": "140e098be",
            "instruction": "mov r13b, 1"
          },
          {
            "addr": "140e098c1",
            "instruction": "test r10b, 1"
          },
          {
            "addr": "140e098c5",
            "instruction": "jnz short loc_140E098A0",
            "refs": [
              {
                "addr": "0x140e098a0",
                "name": "loc_140E098A0"
              }
            ]
          },
          {
            "addr": "140e098c7",
            "instruction": "cmp r14d, 5Ch ; '\\'"
          },
          {
            "addr": "140e098cb",
            "instruction": "jz loc_140E09971",
            "refs": [
              {
                "addr": "0x140e09971",
                "name": "loc_140E09971"
              }
            ]
          },
          {
            "addr": "140e098d1",
            "instruction": "cmp r14d, 22h ; '\"'"
          },
          {
            "addr": "140e098d5",
            "instruction": "jnz short loc_140E098A0",
            "refs": [
              {
                "addr": "0x140e098a0",
                "name": "loc_140E098A0"
              }
            ]
          },
          {
            "addr": "140e098d7",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e098da",
            "instruction": "jmp short loc_140E098A0",
            "refs": [
              {
                "addr": "0x140e098a0",
                "name": "loc_140E098A0"
              }
            ]
          },
          {
            "addr": "140e098e0",
            "instruction": "test sil, 1",
            "label": "loc_140E098E0"
          },
          {
            "addr": "140e098e4",
            "instruction": "jz short loc_140E09900",
            "refs": [
              {
                "addr": "0x140e09900",
                "name": "loc_140E09900"
              }
            ]
          },
          {
            "addr": "140e098e6",
            "instruction": "cmp r14d, 0Dh"
          },
          {
            "addr": "140e098ea",
            "instruction": "jz short loc_140E09930",
            "refs": [
              {
                "addr": "0x140e09930",
                "name": "loc_140E09930"
              }
            ]
          },
          {
            "addr": "140e098ec",
            "instruction": "cmp r14d, 0Ah"
          },
          {
            "addr": "140e098f0",
            "instruction": "jz short loc_140E09930",
            "refs": [
              {
                "addr": "0x140e09930",
                "name": "loc_140E09930"
              }
            ]
          },
          {
            "addr": "140e098f2",
            "instruction": "mov sil, 1"
          },
          {
            "addr": "140e098f5",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e098f8",
            "instruction": "jmp short loc_140E098A3",
            "refs": [
              {
                "addr": "0x140e098a3",
                "name": "loc_140E098A3"
              }
            ]
          },
          {
            "addr": "140e09900",
            "instruction": "test r11b, 1",
            "label": "loc_140E09900"
          },
          {
            "addr": "140e09904",
            "instruction": "jz short loc_140E0993A",
            "refs": [
              {
                "addr": "0x140e0993a",
                "name": "loc_140E0993A"
              }
            ]
          },
          {
            "addr": "140e09906",
            "instruction": "mov r11b, 1"
          },
          {
            "addr": "140e09909",
            "instruction": "cmp bl, 2Ah ; '*'"
          },
          {
            "addr": "140e0990c",
            "instruction": "jnz short loc_140E09930",
            "refs": [
              {
                "addr": "0x140e09930",
                "name": "loc_140E09930"
              }
            ]
          },
          {
            "addr": "140e0990e",
            "instruction": "lea rsi, [r9+1]"
          },
          {
            "addr": "140e09912",
            "instruction": "cmp rsi, rdx"
          },
          {
            "addr": "140e09915",
            "instruction": "jnb short loc_140E09930",
            "refs": [
              {
                "addr": "0x140e09930",
                "name": "loc_140E09930"
              }
            ]
          },
          {
            "addr": "140e09917",
            "instruction": "cmp byte ptr [rdi+r9+1], 2Fh ; '/'"
          },
          {
            "addr": "140e0991d",
            "instruction": "setnz r11b"
          },
          {
            "addr": "140e09921",
            "instruction": "cmovz r9, rsi"
          },
          {
            "addr": "140e09925",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "140e09930",
            "instruction": "xor r13d, r13d",
            "label": "loc_140E09930"
          },
          {
            "addr": "140e09933",
            "instruction": "xor esi, esi"
          },
          {
            "addr": "140e09935",
            "instruction": "jmp loc_140E098A3",
            "refs": [
              {
                "addr": "0x140e098a3",
                "name": "loc_140E098A3"
              }
            ]
          },
          {
            "addr": "140e0993a",
            "instruction": "cmp bl, 22h ; '\"'",
            "label": "loc_140E0993A"
          },
          {
            "addr": "140e0993d",
            "instruction": "jz short loc_140E09979",
            "refs": [
              {
                "addr": "0x140e09979",
                "name": "loc_140E09979"
              }
            ]
          },
          {
            "addr": "140e0993f",
            "instruction": "cmp r14d, 2Fh ; '/'"
          },
          {
            "addr": "140e09943",
            "instruction": "jnz short loc_140E0997E",
            "refs": [
              {
                "addr": "0x140e0997e",
                "name": "loc_140E0997E"
              }
            ]
          },
          {
            "addr": "140e09945",
            "instruction": "lea r14, [r9+1]"
          },
          {
            "addr": "140e09949",
            "instruction": "mov bl, 0Fh"
          },
          {
            "addr": "140e0994b",
            "instruction": "cmp r14, rdx"
          },
          {
            "addr": "140e0994e",
            "instruction": "jnb short loc_140E099A3",
            "refs": [
              {
                "addr": "0x140e099a3",
                "name": "loc_140E099A3"
              }
            ]
          },
          {
            "addr": "140e09950",
            "instruction": "movzx r11d, byte ptr [rdi+r14]"
          },
          {
            "addr": "140e09955",
            "instruction": "cmp r11d, 2Fh ; '/'"
          },
          {
            "addr": "140e09959",
            "instruction": "jz short loc_140E099C7",
            "refs": [
              {
                "addr": "0x140e099c7",
                "name": "loc_140E099C7"
              }
            ]
          },
          {
            "addr": "140e0995b",
            "instruction": "cmp r11d, 2Ah ; '*'"
          },
          {
            "addr": "140e0995f",
            "instruction": "jnz short loc_140E099A3",
            "refs": [
              {
                "addr": "0x140e099a3",
                "name": "loc_140E099A3"
              }
            ]
          },
          {
            "addr": "140e09961",
            "instruction": "mov r11b, 1"
          },
          {
            "addr": "140e09964",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e09967",
            "instruction": "xor esi, esi"
          },
          {
            "addr": "140e09969",
            "instruction": "mov r9, r14"
          },
          {
            "addr": "140e0996c",
            "instruction": "jmp loc_140E098A3",
            "refs": [
              {
                "addr": "0x140e098a3",
                "name": "loc_140E098A3"
              }
            ]
          },
          {
            "addr": "140e09971",
            "instruction": "mov r10b, 1",
            "label": "loc_140E09971"
          },
          {
            "addr": "140e09974",
            "instruction": "jmp loc_140E098A3",
            "refs": [
              {
                "addr": "0x140e098a3",
                "name": "loc_140E098A3"
              }
            ]
          },
          {
            "addr": "140e09979",
            "instruction": "mov r13b, 1",
            "label": "loc_140E09979"
          },
          {
            "addr": "140e0997c",
            "instruction": "jmp short loc_140E099BD",
            "refs": [
              {
                "addr": "0x140e099bd",
                "name": "loc_140E099BD"
              }
            ]
          },
          {
            "addr": "140e0997e",
            "instruction": "and bl, 0DFh",
            "label": "loc_140E0997E"
          },
          {
            "addr": "140e09981",
            "instruction": "cmp bl, 5Bh ; '['"
          },
          {
            "addr": "140e09984",
            "instruction": "jnz short loc_140E099A3",
            "refs": [
              {
                "addr": "0x140e099a3",
                "name": "loc_140E099A3"
              }
            ]
          },
          {
            "addr": "140e09986",
            "instruction": "inc r8"
          },
          {
            "addr": "140e09989",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e0998c",
            "instruction": "mov esi, 0"
          },
          {
            "addr": "140e09991",
            "instruction": "mov r11d, 0"
          },
          {
            "addr": "140e09997",
            "instruction": "cmp r8, 40h ; '@'"
          },
          {
            "addr": "140e0999b",
            "instruction": "jbe loc_140E098A3",
            "refs": [
              {
                "addr": "0x140e098a3",
                "name": "loc_140E098A3"
              }
            ]
          },
          {
            "addr": "140e099a1",
            "instruction": "jmp short loc_140E099DB",
            "refs": [
              {
                "addr": "0x140e099db",
                "name": "loc_140E099DB"
              }
            ]
          },
          {
            "addr": "140e099a3",
            "instruction": "cmp bl, 5Dh ; ']'",
            "label": "loc_140E099A3"
          },
          {
            "addr": "140e099a6",
            "instruction": "setz r11b"
          },
          {
            "addr": "140e099aa",
            "instruction": "test r8, r8"
          },
          {
            "addr": "140e099ad",
            "instruction": "setnz bl"
          },
          {
            "addr": "140e099b0",
            "instruction": "and bl, r11b"
          },
          {
            "addr": "140e099b3",
            "instruction": "movzx r11d, bl"
          },
          {
            "addr": "140e099b7",
            "instruction": "sub r8, r11"
          },
          {
            "addr": "140e099ba",
            "instruction": "xor r13d, r13d"
          },
          {
            "addr": "140e099bd",
            "instruction": "xor esi, esi",
            "label": "loc_140E099BD"
          },
          {
            "addr": "140e099bf",
            "instruction": "xor r11d, r11d"
          },
          {
            "addr": "140e099c2",
            "instruction": "jmp loc_140E098A3",
            "refs": [
              {
                "addr": "0x140e098a3",
                "name": "loc_140E098A3"
              }
            ]
          },
          {
            "addr": "140e099c7",
            "instruction": "xor r13d, r13d",
            "label": "loc_140E099C7"
          },
          {
            "addr": "140e099ca",
            "instruction": "mov sil, 1"
          },
          {
            "addr": "140e099cd",
            "instruction": "xor r11d, r11d"
          },
          {
            "addr": "140e099d0",
            "instruction": "mov r9, r14"
          },
          {
            "addr": "140e099d3",
            "instruction": "jmp loc_140E098A3",
            "refs": [
              {
                "addr": "0x140e098a3",
                "name": "loc_140E098A3"
              }
            ]
          },
          {
            "addr": "140e099d8",
            "instruction": "mov r13b, 1",
            "label": "loc_140E099D8"
          },
          {
            "addr": "140e099db",
            "instruction": "cmp rax, 10h",
            "label": "loc_140E099DB"
          },
          {
            "addr": "140e099df",
            "instruction": "jb short loc_140E09A12",
            "refs": [
              {
                "addr": "0x140e09a12",
                "name": "loc_140E09A12"
              }
            ]
          },
          {
            "addr": "140e099e1",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e099e5",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e099ec",
            "instruction": "jb short loc_140E09A0D",
            "refs": [
              {
                "addr": "0x140e09a0d",
                "name": "loc_140E09A0D"
              }
            ]
          },
          {
            "addr": "140e099ee",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e099f2",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e099f6",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e099f9",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e099fd",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09a03",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09a07",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09a0a",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09a0d",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09A0D",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09a12",
            "instruction": "mov rax, [rbp+140h+var_E8]",
            "label": "loc_140E09A12"
          },
          {
            "addr": "140e09a16",
            "instruction": "cmp rax, 10h",
            "label": "loc_140E09A16"
          },
          {
            "addr": "140e09a1a",
            "instruction": "jb short loc_140E09A51",
            "refs": [
              {
                "addr": "0x140e09a51",
                "name": "loc_140E09A51"
              }
            ]
          },
          {
            "addr": "140e09a1c",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e09a20",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09a24",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09a2b",
            "instruction": "jb short loc_140E09A4C",
            "refs": [
              {
                "addr": "0x140e09a4c",
                "name": "loc_140E09A4C"
              }
            ]
          },
          {
            "addr": "140e09a2d",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09a31",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09a35",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09a38",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09a3c",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09a42",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09a46",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09a49",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09a4c",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09A4C",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09a51",
            "instruction": "lea rdx, [rbp+140h+Buf1]",
            "label": "loc_140E09A51"
          },
          {
            "addr": "140e09a55",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e09a5c",
            "instruction": "call sub_140E06730",
            "refs": [
              {
                "addr": "0x140e06730",
                "name": "sub_140E06730"
              }
            ]
          },
          {
            "addr": "140e09a61",
            "instruction": "mov rax, [rbp+140h+var_F0]"
          },
          {
            "addr": "140e09a65",
            "instruction": "mov [rbp+140h+var_170], rax"
          },
          {
            "addr": "140e09a69",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e09a6d",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09a71",
            "instruction": "jb short loc_140E09AA8",
            "refs": [
              {
                "addr": "0x140e09aa8",
                "name": "loc_140E09AA8"
              }
            ]
          },
          {
            "addr": "140e09a73",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e09a77",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09a7b",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09a82",
            "instruction": "jb short loc_140E09AA3",
            "refs": [
              {
                "addr": "0x140e09aa3",
                "name": "loc_140E09AA3"
              }
            ]
          },
          {
            "addr": "140e09a84",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09a88",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09a8c",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09a8f",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09a93",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09a99",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09a9d",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09aa0",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09aa3",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09AA3",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09aa8",
            "instruction": "lea rdx, [rbp+140h+Buf1]",
            "label": "loc_140E09AA8"
          },
          {
            "addr": "140e09aac",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e09ab3",
            "instruction": "call sub_140E02340",
            "refs": [
              {
                "addr": "0x140e02340",
                "name": "sub_140E02340"
              }
            ]
          },
          {
            "addr": "140e09ab8",
            "instruction": "mov rax, [rbp+140h+var_F0]"
          },
          {
            "addr": "140e09abc",
            "instruction": "mov [rbp+140h+var_178], rax"
          },
          {
            "addr": "140e09ac0",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e09ac4",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09ac8",
            "instruction": "jb short loc_140E09AFF",
            "refs": [
              {
                "addr": "0x140e09aff",
                "name": "loc_140E09AFF"
              }
            ]
          },
          {
            "addr": "140e09aca",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e09ace",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09ad2",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09ad9",
            "instruction": "jb short loc_140E09AFA",
            "refs": [
              {
                "addr": "0x140e09afa",
                "name": "loc_140E09AFA"
              }
            ]
          },
          {
            "addr": "140e09adb",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09adf",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09ae3",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09ae6",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09aea",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09af0",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09af4",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09af7",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09afa",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09AFA",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09aff",
            "instruction": "mov [rbp+140h+var_F0], 0Fh",
            "label": "loc_140E09AFF"
          },
          {
            "addr": "140e09b07",
            "instruction": "mov [rbp+140h+var_E8], 0Fh"
          },
          {
            "addr": "140e09b0f",
            "instruction": "mov rsi, 67616D496E696B53h"
          },
          {
            "addr": "140e09b19",
            "instruction": "mov [rbp+140h+Buf1], rsi"
          },
          {
            "addr": "140e09b1d",
            "instruction": "mov r14, 7468676965486567h"
          },
          {
            "addr": "140e09b27",
            "instruction": "mov [rbp+140h+Buf1+7], r14"
          },
          {
            "addr": "140e09b2b",
            "instruction": "mov [rbp+140h+var_F1], 0"
          },
          {
            "addr": "140e09b2f",
            "instruction": "lea rdx, [rbp+140h+Buf1]",
            "label": "loc_140E09B2F"
          },
          {
            "addr": "140e09b33",
            "instruction": "mov rbx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e09b3a",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e09b3d",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e09b42",
            "instruction": "nop"
          },
          {
            "addr": "140e09b43",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "140e09b46",
            "instruction": "mov qword ptr [rbp+140h+var_80+8], 0"
          },
          {
            "addr": "140e09b51",
            "instruction": "mov [rbp+140h+var_70], 0Eh"
          },
          {
            "addr": "140e09b5c",
            "instruction": "mov [rbp+140h+var_68], 0Fh"
          },
          {
            "addr": "140e09b67",
            "instruction": "mov qword ptr [rbp+140h+var_80], rsi"
          },
          {
            "addr": "140e09b6e",
            "instruction": "mov r15, 6874646957656761h"
          },
          {
            "addr": "140e09b78",
            "instruction": "mov qword ptr [rbp+140h+var_80+6], r15"
          },
          {
            "addr": "140e09b7f",
            "instruction": "lea rdx, [rbp+140h+var_80]",
            "label": "loc_140E09B7F"
          },
          {
            "addr": "140e09b86",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e09b89",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e09b8e",
            "instruction": "nop"
          },
          {
            "addr": "140e09b8f",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "140e09b92",
            "instruction": "mov [rbp+140h+var_118], 0"
          },
          {
            "addr": "140e09b9a",
            "instruction": "mov [rbp+140h+var_110], 8"
          },
          {
            "addr": "140e09ba2",
            "instruction": "mov [rbp+140h+var_108], 0Fh"
          },
          {
            "addr": "140e09baa",
            "instruction": "mov rax, 617461446E696B53h"
          },
          {
            "addr": "140e09bb4",
            "instruction": "mov [rbp+140h+var_120], rax"
          },
          {
            "addr": "140e09bb8",
            "instruction": "lea rdx, [rbp+140h+var_120]",
            "label": "loc_140E09BB8"
          },
          {
            "addr": "140e09bbc",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e09bbf",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e09bc4",
            "instruction": "nop"
          },
          {
            "addr": "140e09bc5",
            "instruction": "mov bl, 1"
          },
          {
            "addr": "140e09bc7",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e09bca",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e09bcd",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "140e09bd0",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e09bd3",
            "instruction": "call sub_143564FF0",
            "refs": [
              {
                "addr": "0x143564ff0",
                "name": "sub_143564FF0"
              }
            ]
          },
          {
            "addr": "140e09bd8",
            "instruction": "nop"
          },
          {
            "addr": "140e09bd9",
            "instruction": "test al, al"
          },
          {
            "addr": "140e09bdb",
            "instruction": "jz loc_140E09D55",
            "refs": [
              {
                "addr": "0x140e09d55",
                "name": "loc_140E09D55"
              }
            ]
          },
          {
            "addr": "140e09be1",
            "instruction": "mov [rbp+140h+var_158], 0Fh"
          },
          {
            "addr": "140e09be9",
            "instruction": "mov [rbp+140h+var_150], 0Fh"
          },
          {
            "addr": "140e09bf1",
            "instruction": "mov rsi, 67616D4965706143h"
          },
          {
            "addr": "140e09bfb",
            "instruction": "mov qword ptr [rbp+140h+var_168], rsi"
          },
          {
            "addr": "140e09bff",
            "instruction": "mov qword ptr [rbp+140h+var_168+7], r14"
          },
          {
            "addr": "140e09c03",
            "instruction": "mov [rbp+140h+var_168+0Fh], 0"
          },
          {
            "addr": "140e09c07",
            "instruction": "lea rdx, [rbp+140h+var_168]",
            "label": "loc_140E09C07"
          },
          {
            "addr": "140e09c0b",
            "instruction": "mov rbx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e09c12",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e09c15",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e09c1a",
            "instruction": "nop"
          },
          {
            "addr": "140e09c1b",
            "instruction": "mov rdi, rax"
          },
          {
            "addr": "140e09c1e",
            "instruction": "mov qword ptr [rbp+140h+var_148+8], 0"
          },
          {
            "addr": "140e09c26",
            "instruction": "mov [rbp+140h+var_138], 0Eh"
          },
          {
            "addr": "140e09c2e",
            "instruction": "mov [rbp+140h+var_130], 0Fh"
          },
          {
            "addr": "140e09c36",
            "instruction": "mov qword ptr [rbp+140h+var_148], rsi"
          },
          {
            "addr": "140e09c3a",
            "instruction": "mov qword ptr [rbp+140h+var_148+6], r15"
          },
          {
            "addr": "140e09c3e",
            "instruction": "lea rdx, [rbp+140h+var_148]",
            "label": "loc_140E09C3E"
          },
          {
            "addr": "140e09c42",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e09c45",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e09c4a",
            "instruction": "nop"
          },
          {
            "addr": "140e09c4b",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "140e09c4e",
            "instruction": "mov [rbp+140h+var_190], 0"
          },
          {
            "addr": "140e09c56",
            "instruction": "mov [rbp+140h+var_188], 8"
          },
          {
            "addr": "140e09c5e",
            "instruction": "mov [rbp+140h+var_180], 0Fh"
          },
          {
            "addr": "140e09c66",
            "instruction": "mov rax, 6174614465706143h"
          },
          {
            "addr": "140e09c70",
            "instruction": "mov [rbp+140h+var_198], rax"
          },
          {
            "addr": "140e09c74",
            "instruction": "lea rdx, [rbp+140h+var_198]",
            "label": "loc_140E09C74"
          },
          {
            "addr": "140e09c78",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e09c7b",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e09c80",
            "instruction": "nop"
          },
          {
            "addr": "140e09c81",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e09c84",
            "instruction": "mov rdx, rsi"
          },
          {
            "addr": "140e09c87",
            "instruction": "mov r8, rdi"
          },
          {
            "addr": "140e09c8a",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e09c8d",
            "instruction": "call sub_143564FF0",
            "refs": [
              {
                "addr": "0x143564ff0",
                "name": "sub_143564FF0"
              }
            ]
          },
          {
            "addr": "140e09c92",
            "instruction": "nop"
          },
          {
            "addr": "140e09c93",
            "instruction": "mov ebx, eax",
            "label": "loc_140E09C93"
          },
          {
            "addr": "140e09c95",
            "instruction": "mov rax, [rbp+140h+var_180]"
          },
          {
            "addr": "140e09c99",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09c9d",
            "instruction": "jb short loc_140E09CD4",
            "refs": [
              {
                "addr": "0x140e09cd4",
                "name": "loc_140E09CD4"
              }
            ]
          },
          {
            "addr": "140e09c9f",
            "instruction": "mov rcx, [rbp+140h+var_198]"
          },
          {
            "addr": "140e09ca3",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09ca7",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09cae",
            "instruction": "jb short loc_140E09CCF",
            "refs": [
              {
                "addr": "0x140e09ccf",
                "name": "loc_140E09CCF"
              }
            ]
          },
          {
            "addr": "140e09cb0",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09cb4",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09cb8",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09cbb",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09cbf",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09cc5",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09cc9",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09ccc",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09ccf",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09CCF",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09cd4",
            "instruction": "mov rax, [rbp+140h+var_130]",
            "label": "loc_140E09CD4"
          },
          {
            "addr": "140e09cd8",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09cdc",
            "instruction": "jb short loc_140E09D13",
            "refs": [
              {
                "addr": "0x140e09d13",
                "name": "loc_140E09D13"
              }
            ]
          },
          {
            "addr": "140e09cde",
            "instruction": "mov rcx, qword ptr [rbp+140h+var_148]"
          },
          {
            "addr": "140e09ce2",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09ce6",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09ced",
            "instruction": "jb short loc_140E09D0E",
            "refs": [
              {
                "addr": "0x140e09d0e",
                "name": "loc_140E09D0E"
              }
            ]
          },
          {
            "addr": "140e09cef",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09cf3",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09cf7",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09cfa",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09cfe",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09d04",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09d08",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09d0b",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09d0e",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09D0E",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09d13",
            "instruction": "mov rax, [rbp+140h+var_150]",
            "label": "loc_140E09D13"
          },
          {
            "addr": "140e09d17",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09d1b",
            "instruction": "jb short loc_140E09D52",
            "refs": [
              {
                "addr": "0x140e09d52",
                "name": "loc_140E09D52"
              }
            ]
          },
          {
            "addr": "140e09d1d",
            "instruction": "mov rcx, qword ptr [rbp+140h+var_168]"
          },
          {
            "addr": "140e09d21",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09d25",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09d2c",
            "instruction": "jb short loc_140E09D4D",
            "refs": [
              {
                "addr": "0x140e09d4d",
                "name": "loc_140E09D4D"
              }
            ]
          },
          {
            "addr": "140e09d2e",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09d32",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09d36",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09d39",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09d3d",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09d43",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09d47",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09d4a",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09d4d",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09D4D",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09d52",
            "instruction": "xor bl, 1",
            "label": "loc_140E09D52"
          },
          {
            "addr": "140e09d55",
            "instruction": "mov rax, [rbp+140h+var_108]",
            "label": "loc_140E09D55"
          },
          {
            "addr": "140e09d59",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09d5d",
            "instruction": "jb short loc_140E09D94",
            "refs": [
              {
                "addr": "0x140e09d94",
                "name": "loc_140E09D94"
              }
            ]
          },
          {
            "addr": "140e09d5f",
            "instruction": "mov rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e09d63",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09d67",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09d6e",
            "instruction": "jb short loc_140E09D8F",
            "refs": [
              {
                "addr": "0x140e09d8f",
                "name": "loc_140E09D8F"
              }
            ]
          },
          {
            "addr": "140e09d70",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09d74",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09d78",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09d7b",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09d7f",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09d85",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09d89",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09d8c",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09d8f",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09D8F",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09d94",
            "instruction": "mov rax, [rbp+140h+var_68]",
            "label": "loc_140E09D94"
          },
          {
            "addr": "140e09d9b",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09d9f",
            "instruction": "jb short loc_140E09DD9",
            "refs": [
              {
                "addr": "0x140e09dd9",
                "name": "loc_140E09DD9"
              }
            ]
          },
          {
            "addr": "140e09da1",
            "instruction": "mov rcx, qword ptr [rbp+140h+var_80]"
          },
          {
            "addr": "140e09da8",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09dac",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09db3",
            "instruction": "jb short loc_140E09DD4",
            "refs": [
              {
                "addr": "0x140e09dd4",
                "name": "loc_140E09DD4"
              }
            ]
          },
          {
            "addr": "140e09db5",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09db9",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09dbd",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09dc0",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09dc4",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09dca",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09dce",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09dd1",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09dd4",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09DD4",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09dd9",
            "instruction": "mov rax, [rbp+140h+var_E8]",
            "label": "loc_140E09DD9"
          },
          {
            "addr": "140e09ddd",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09de1",
            "instruction": "jb short loc_140E09E18",
            "refs": [
              {
                "addr": "0x140e09e18",
                "name": "loc_140E09E18"
              }
            ]
          },
          {
            "addr": "140e09de3",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e09de7",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09deb",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09df2",
            "instruction": "jb short loc_140E09E13",
            "refs": [
              {
                "addr": "0x140e09e13",
                "name": "loc_140E09E13"
              }
            ]
          },
          {
            "addr": "140e09df4",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09df8",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09dfc",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09dff",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09e03",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09e09",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09e0d",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09e10",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09e13",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09E13",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09e18",
            "instruction": "test bl, bl",
            "label": "loc_140E09E18"
          },
          {
            "addr": "140e09e1a",
            "instruction": "jnz loc_140E0A57A",
            "refs": [
              {
                "addr": "0x140e0a57a",
                "name": "loc_140E0A57A"
              }
            ]
          },
          {
            "addr": "140e09e20",
            "instruction": "mov qword ptr [rbp+48h], 0"
          },
          {
            "addr": "140e09e28",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "140e09e2f",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "140e09e32",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "140e09e36",
            "instruction": "mov edx, 20h ; ' '"
          },
          {
            "addr": "140e09e3b",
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
            "addr": "140e09e41",
            "instruction": "test rax, rax"
          },
          {
            "addr": "140e09e44",
            "instruction": "jz loc_140E0A803",
            "refs": [
              {
                "addr": "0x140e0a803",
                "name": "loc_140E0A803"
              }
            ]
          },
          {
            "addr": "140e09e4a",
            "instruction": "mov [rbp+140h+Buf1], rax",
            "label": "loc_140E09E4A"
          },
          {
            "addr": "140e09e4e",
            "instruction": "mov [rbp+140h+var_F0], 11h"
          },
          {
            "addr": "140e09e56",
            "instruction": "mov [rbp+140h+var_E8], 1Fh"
          },
          {
            "addr": "140e09e5e",
            "instruction": "movups xmm6, cs:xmmword_15091F014",
            "refs": [
              {
                "addr": "0x15091f014",
                "name": "xmmword_15091F014"
              }
            ]
          },
          {
            "addr": "140e09e65",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "140e09e68",
            "instruction": "mov word ptr [rax+10h], 61h ; 'a'"
          },
          {
            "addr": "140e09e6e",
            "instruction": "lea rdx, [rbp+140h+Buf1]",
            "label": "loc_140E09E6E"
          },
          {
            "addr": "140e09e72",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e09e79",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e09e7e",
            "instruction": "nop"
          },
          {
            "addr": "140e09e7f",
            "instruction": "mov rdi, rax",
            "label": "loc_140E09E7F"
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
            "name": "var_198",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xb0",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_158",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xd0",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_138",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x100",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F1",
            "offset": "0x127",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F0",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x138",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x148",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x168",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x170",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x1c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x218",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x220",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 500
      }
    },
    {
      "addr": "0x140E09690",
      "asm": {
        "name": "sub_140E09690",
        "start_ea": "0x140e09690",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e09e82",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e09e86",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e09e8a",
            "instruction": "jb short loc_140E09EC1",
            "refs": [
              {
                "addr": "0x140e09ec1",
                "name": "loc_140E09EC1"
              }
            ]
          },
          {
            "addr": "140e09e8c",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e09e90",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e09e94",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e09e9b",
            "instruction": "jb short loc_140E09EBC",
            "refs": [
              {
                "addr": "0x140e09ebc",
                "name": "loc_140E09EBC"
              }
            ]
          },
          {
            "addr": "140e09e9d",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e09ea1",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e09ea5",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e09ea8",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e09eac",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e09eb2",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e09eb6",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e09eb9",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e09ebc",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E09EBC",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e09ec1",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E09EC1"
          },
          {
            "addr": "140e09ec4",
            "instruction": "call sub_1400023A0",
            "refs": [
              {
                "addr": "0x1400023a0",
                "name": "sub_1400023A0"
              }
            ]
          },
          {
            "addr": "140e09ec9",
            "instruction": "cmp eax, 3E7h"
          },
          {
            "addr": "140e09ece",
            "instruction": "ja loc_140E0A57A",
            "refs": [
              {
                "addr": "0x140e0a57a",
                "name": "loc_140E0A57A"
              }
            ]
          },
          {
            "addr": "140e09ed4",
            "instruction": "lea rdx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e09ed8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e09edb",
            "instruction": "call sub_140003820",
            "refs": [
              {
                "addr": "0x140003820",
                "name": "sub_140003820"
              }
            ]
          },
          {
            "addr": "140e09ee0",
            "instruction": "nop"
          },
          {
            "addr": "140e09ee1",
            "instruction": "lea rdx, [rbp+140h+var_80]",
            "label": "loc_140E09EE1"
          },
          {
            "addr": "140e09ee8",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e09eeb",
            "instruction": "call sub_140003870",
            "refs": [
              {
                "addr": "0x140003870",
                "name": "sub_140003870"
              }
            ]
          },
          {
            "addr": "140e09ef0",
            "instruction": "nop"
          },
          {
            "addr": "140e09ef1",
            "instruction": "lea rdi, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e09ef5",
            "instruction": "lea rbx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e09efc",
            "instruction": "nop dword ptr [rax+00h]"
          },
          {
            "addr": "140e09f00",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E09F00"
          },
          {
            "addr": "140e09f03",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e09f06",
            "instruction": "call sub_140001350",
            "refs": [
              {
                "addr": "0x140001350",
                "name": "sub_140001350"
              }
            ]
          },
          {
            "addr": "140e09f0b",
            "instruction": "nop"
          },
          {
            "addr": "140e09f0c",
            "instruction": "mov r12d, eax"
          },
          {
            "addr": "140e09f0f",
            "instruction": "test al, al"
          },
          {
            "addr": "140e09f11",
            "instruction": "jnz short loc_140E09F86",
            "refs": [
              {
                "addr": "0x140e09f86",
                "name": "loc_140E09F86"
              }
            ]
          },
          {
            "addr": "140e09f13",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e09f16",
            "instruction": "call sub_1400012C0",
            "refs": [
              {
                "addr": "0x1400012c0",
                "name": "sub_1400012C0"
              }
            ]
          },
          {
            "addr": "140e09f1b",
            "instruction": "nop"
          },
          {
            "addr": "140e09f1c",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "140e09f1f",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e09f22",
            "instruction": "call sub_140002440",
            "refs": [
              {
                "addr": "0x140002440",
                "name": "sub_140002440"
              }
            ]
          },
          {
            "addr": "140e09f27",
            "instruction": "nop"
          },
          {
            "addr": "140e09f28",
            "instruction": "test al, al"
          },
          {
            "addr": "140e09f2a",
            "instruction": "jz short loc_140E09F86",
            "refs": [
              {
                "addr": "0x140e09f86",
                "name": "loc_140E09F86"
              }
            ]
          },
          {
            "addr": "140e09f2c",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e09f2f",
            "instruction": "lea rdx, aImageheight; \"ImageHeight\"",
            "refs": [
              {
                "addr": "0x150814086",
                "name": "aImageheight",
                "string": "ImageHeight"
              }
            ]
          },
          {
            "addr": "140e09f36",
            "instruction": "call sub_140002B80",
            "refs": [
              {
                "addr": "0x140002b80",
                "name": "sub_140002B80"
              }
            ]
          },
          {
            "addr": "140e09f3b",
            "instruction": "nop"
          },
          {
            "addr": "140e09f3c",
            "instruction": "mov r14, rax"
          },
          {
            "addr": "140e09f3f",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e09f42",
            "instruction": "lea rdx, aImagewidth; \"ImageWidth\"",
            "refs": [
              {
                "addr": "0x1508a03f8",
                "name": "aImagewidth",
                "string": "ImageWidth"
              }
            ]
          },
          {
            "addr": "140e09f49",
            "instruction": "call sub_140002B80",
            "refs": [
              {
                "addr": "0x140002b80",
                "name": "sub_140002B80"
              }
            ]
          },
          {
            "addr": "140e09f4e",
            "instruction": "nop"
          },
          {
            "addr": "140e09f4f",
            "instruction": "mov r15, rax"
          },
          {
            "addr": "140e09f52",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e09f55",
            "instruction": "lea rdx, aImage; \"Image\"",
            "refs": [
              {
                "addr": "0x1508e0401",
                "name": "aImage",
                "string": "Image"
              }
            ]
          },
          {
            "addr": "140e09f5c",
            "instruction": "call sub_140002B80",
            "refs": [
              {
                "addr": "0x140002b80",
                "name": "sub_140002B80"
              }
            ]
          },
          {
            "addr": "140e09f61",
            "instruction": "nop"
          },
          {
            "addr": "140e09f62",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e09f65",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "140e09f68",
            "instruction": "mov r8, r14"
          },
          {
            "addr": "140e09f6b",
            "instruction": "mov r9b, 1"
          },
          {
            "addr": "140e09f6e",
            "instruction": "call sub_143564FF0",
            "refs": [
              {
                "addr": "0x143564ff0",
                "name": "sub_143564FF0"
              }
            ]
          },
          {
            "addr": "140e09f73",
            "instruction": "nop"
          },
          {
            "addr": "140e09f74",
            "instruction": "test al, al"
          },
          {
            "addr": "140e09f76",
            "instruction": "jz short loc_140E09F86",
            "refs": [
              {
                "addr": "0x140e09f86",
                "name": "loc_140E09F86"
              }
            ]
          },
          {
            "addr": "140e09f78",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e09f7b",
            "instruction": "call sub_1400012E0",
            "refs": [
              {
                "addr": "0x1400012e0",
                "name": "sub_1400012E0"
              }
            ]
          },
          {
            "addr": "140e09f80",
            "instruction": "nop"
          },
          {
            "addr": "140e09f81",
            "instruction": "jmp loc_140E09F00",
            "label": "loc_140E09F81",
            "refs": [
              {
                "addr": "0x140e09f00",
                "name": "loc_140E09F00"
              }
            ]
          },
          {
            "addr": "140e09f86",
            "instruction": "lea rcx, [rbp+140h+var_80]",
            "label": "loc_140E09F86"
          },
          {
            "addr": "140e09f8d",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e09f92",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e09f96",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e09f9b",
            "instruction": "xor eax, eax"
          },
          {
            "addr": "140e09f9d",
            "instruction": "cmp [rbp+140h+var_178], 30h ; '0'"
          },
          {
            "addr": "140e09fa2",
            "instruction": "ja loc_140E0A57C",
            "refs": [
              {
                "addr": "0x140e0a57c",
                "name": "loc_140E0A57C"
              }
            ]
          },
          {
            "addr": "140e09fa8",
            "instruction": "and r13b, r12b"
          },
          {
            "addr": "140e09fab",
            "instruction": "jz loc_140E0A57C",
            "refs": [
              {
                "addr": "0x140e0a57c",
                "name": "loc_140E0A57C"
              }
            ]
          },
          {
            "addr": "140e09fb1",
            "instruction": "cmp [rbp+140h+var_170], 2Ch ; ','"
          },
          {
            "addr": "140e09fb6",
            "instruction": "ja loc_140E0A57C",
            "refs": [
              {
                "addr": "0x140e0a57c",
                "name": "loc_140E0A57C"
              }
            ]
          },
          {
            "addr": "140e09fbc",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e09fc3",
            "instruction": "call sub_140E068C0",
            "refs": [
              {
                "addr": "0x140e068c0",
                "name": "sub_140E068C0"
              }
            ]
          },
          {
            "addr": "140e09fc8",
            "instruction": "mov ecx, eax"
          },
          {
            "addr": "140e09fca",
            "instruction": "xor eax, eax"
          },
          {
            "addr": "140e09fcc",
            "instruction": "inc ecx"
          },
          {
            "addr": "140e09fce",
            "instruction": "cmp ecx, 10h"
          },
          {
            "addr": "140e09fd1",
            "instruction": "ja loc_140E0A57C",
            "refs": [
              {
                "addr": "0x140e0a57c",
                "name": "loc_140E0A57C"
              }
            ]
          },
          {
            "addr": "140e09fd7",
            "instruction": "mov edx, 1763Dh"
          },
          {
            "addr": "140e09fdc",
            "instruction": "bt edx, ecx"
          },
          {
            "addr": "140e09fdf",
            "instruction": "jnb loc_140E0A57C",
            "refs": [
              {
                "addr": "0x140e0a57c",
                "name": "loc_140E0A57C"
              }
            ]
          },
          {
            "addr": "140e09fe5",
            "instruction": "mov qword ptr [rbp+48h], 0"
          },
          {
            "addr": "140e09fed",
            "instruction": "mov rcx, cs:off_1538E3BF8",
            "refs": [
              {
                "addr": "0x1538e3bf8",
                "name": "off_1538E3BF8"
              }
            ]
          },
          {
            "addr": "140e09ff4",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "140e09ff7",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "140e09ffb",
            "instruction": "mov edx, 20h ; ' '"
          },
          {
            "addr": "140e0a000",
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
            "addr": "140e0a006",
            "instruction": "test rax, rax"
          },
          {
            "addr": "140e0a009",
            "instruction": "jz loc_140E0A818",
            "refs": [
              {
                "addr": "0x140e0a818",
                "name": "loc_140E0A818"
              }
            ]
          },
          {
            "addr": "140e0a00f",
            "instruction": "mov [rbp+140h+Buf1], rax",
            "label": "loc_140E0A00F"
          },
          {
            "addr": "140e0a013",
            "instruction": "mov [rbp+140h+var_F0], 11h"
          },
          {
            "addr": "140e0a01b",
            "instruction": "mov [rbp+140h+var_E8], 1Fh"
          },
          {
            "addr": "140e0a023",
            "instruction": "movups xmmword ptr [rax], xmm6"
          },
          {
            "addr": "140e0a026",
            "instruction": "mov word ptr [rax+10h], 61h ; 'a'"
          },
          {
            "addr": "140e0a02c",
            "instruction": "lea rdx, [rbp+140h+Buf1]",
            "label": "loc_140E0A02C"
          },
          {
            "addr": "140e0a030",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e0a037",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e0a03c",
            "instruction": "nop"
          },
          {
            "addr": "140e0a03d",
            "instruction": "lea rcx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0a044",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a047",
            "instruction": "call sub_140001710",
            "refs": [
              {
                "addr": "0x140001710",
                "name": "sub_140001710"
              }
            ]
          },
          {
            "addr": "140e0a04c",
            "instruction": "nop"
          },
          {
            "addr": "140e0a04d",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e0a051",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0a055",
            "instruction": "jb short loc_140E0A08D",
            "refs": [
              {
                "addr": "0x140e0a08d",
                "name": "loc_140E0A08D"
              }
            ]
          },
          {
            "addr": "140e0a057",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a05b",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0a05f",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e0a066",
            "instruction": "jb short loc_140E0A087",
            "refs": [
              {
                "addr": "0x140e0a087",
                "name": "loc_140E0A087"
              }
            ]
          },
          {
            "addr": "140e0a068",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e0a06c",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0a070",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e0a073",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e0a077",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e0a07d",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0a081",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a084",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e0a087",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E0A087",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e0a08c",
            "instruction": "nop"
          },
          {
            "addr": "140e0a08d",
            "instruction": "lea rcx, [rbp+140h+var_80]",
            "label": "loc_140E0A08D"
          },
          {
            "addr": "140e0a094",
            "instruction": "lea rdx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a098",
            "instruction": "call sub_140003820",
            "refs": [
              {
                "addr": "0x140003820",
                "name": "sub_140003820"
              }
            ]
          },
          {
            "addr": "140e0a09d",
            "instruction": "nop"
          },
          {
            "addr": "140e0a09e",
            "instruction": "lea rcx, [rbp+140h+var_80]",
            "label": "loc_140E0A09E"
          },
          {
            "addr": "140e0a0a5",
            "instruction": "lea rdx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0a0a9",
            "instruction": "call sub_140003870",
            "refs": [
              {
                "addr": "0x140003870",
                "name": "sub_140003870"
              }
            ]
          },
          {
            "addr": "140e0a0ae",
            "instruction": "nop"
          },
          {
            "addr": "140e0a0af",
            "instruction": "lea rdi, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a0b3",
            "instruction": "lea rbx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0a0b7",
            "instruction": "lea r14, aType_3; \"Type\"",
            "refs": [
              {
                "addr": "0x1508c6608",
                "name": "aType_3",
                "string": "Type"
              }
            ]
          },
          {
            "addr": "140e0a0be",
            "instruction": "lea r15, aAnimationexpre; \"AnimationExpression\"",
            "refs": [
              {
                "addr": "0x15087b94b",
                "name": "aAnimationexpre",
                "string": "AnimationExpression"
              }
            ]
          },
          {
            "addr": "140e0a0c5",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "140e0a0d0",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E0A0D0"
          },
          {
            "addr": "140e0a0d3",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e0a0d6",
            "instruction": "call sub_140001350",
            "refs": [
              {
                "addr": "0x140001350",
                "name": "sub_140001350"
              }
            ]
          },
          {
            "addr": "140e0a0db",
            "instruction": "nop"
          },
          {
            "addr": "140e0a0dc",
            "instruction": "test al, al"
          },
          {
            "addr": "140e0a0de",
            "instruction": "jnz short loc_140E0A13E",
            "refs": [
              {
                "addr": "0x140e0a13e",
                "name": "loc_140E0A13E"
              }
            ]
          },
          {
            "addr": "140e0a0e0",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e0a0e3",
            "instruction": "call sub_1400012C0",
            "refs": [
              {
                "addr": "0x1400012c0",
                "name": "sub_1400012C0"
              }
            ]
          },
          {
            "addr": "140e0a0e8",
            "instruction": "nop"
          },
          {
            "addr": "140e0a0e9",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "140e0a0ec",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0a0ef",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e0a0f2",
            "instruction": "call sub_140002B80",
            "refs": [
              {
                "addr": "0x140002b80",
                "name": "sub_140002B80"
              }
            ]
          },
          {
            "addr": "140e0a0f7",
            "instruction": "nop"
          },
          {
            "addr": "140e0a0f8",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0a0fb",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e0a0fd",
            "instruction": "call sub_140001FD0",
            "refs": [
              {
                "addr": "0x140001fd0",
                "name": "sub_140001FD0"
              }
            ]
          },
          {
            "addr": "140e0a102",
            "instruction": "nop"
          },
          {
            "addr": "140e0a103",
            "instruction": "mov r12d, eax"
          },
          {
            "addr": "140e0a106",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e0a109",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "140e0a10c",
            "instruction": "call sub_140002B80",
            "refs": [
              {
                "addr": "0x140002b80",
                "name": "sub_140002B80"
              }
            ]
          },
          {
            "addr": "140e0a111",
            "instruction": "nop"
          },
          {
            "addr": "140e0a112",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0a115",
            "instruction": "xor edx, edx"
          },
          {
            "addr": "140e0a117",
            "instruction": "call sub_140001FD0",
            "refs": [
              {
                "addr": "0x140001fd0",
                "name": "sub_140001FD0"
              }
            ]
          },
          {
            "addr": "140e0a11c",
            "instruction": "nop"
          },
          {
            "addr": "140e0a11d",
            "instruction": "dec r12d"
          },
          {
            "addr": "140e0a120",
            "instruction": "cmp r12d, 2"
          },
          {
            "addr": "140e0a124",
            "instruction": "ja loc_140E0A343",
            "refs": [
              {
                "addr": "0x140e0a343",
                "name": "loc_140E0A343"
              }
            ]
          },
          {
            "addr": "140e0a12a",
            "instruction": "cmp eax, 1"
          },
          {
            "addr": "140e0a12d",
            "instruction": "ja loc_140E0A343",
            "refs": [
              {
                "addr": "0x140e0a343",
                "name": "loc_140E0A343"
              }
            ]
          },
          {
            "addr": "140e0a133",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e0a136",
            "instruction": "call sub_1400012E0",
            "refs": [
              {
                "addr": "0x1400012e0",
                "name": "sub_1400012E0"
              }
            ]
          },
          {
            "addr": "140e0a13b",
            "instruction": "nop"
          },
          {
            "addr": "140e0a13c",
            "instruction": "jmp short loc_140E0A0D0",
            "refs": [
              {
                "addr": "0x140e0a0d0",
                "name": "loc_140E0A0D0"
              }
            ]
          },
          {
            "addr": "140e0a13e",
            "instruction": "lea rcx, [rbp+140h+var_120]",
            "label": "loc_140E0A13E"
          },
          {
            "addr": "140e0a142",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a147",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a14b",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a150",
            "instruction": "lea rcx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0a157",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0a15c",
            "instruction": "mov qword ptr [rbp+48h], 0"
          },
          {
            "addr": "140e0a164",
            "instruction": "mov [rbp+140h+var_F0], 0Dh"
          },
          {
            "addr": "140e0a16c",
            "instruction": "mov [rbp+140h+var_E8], 0Fh"
          },
          {
            "addr": "140e0a174",
            "instruction": "mov rax, 50616E6F73726550h"
          },
          {
            "addr": "140e0a17e",
            "instruction": "mov [rbp+140h+Buf1], rax"
          },
          {
            "addr": "140e0a182",
            "instruction": "mov rax, 736563656950616Eh"
          },
          {
            "addr": "140e0a18c",
            "instruction": "mov [rbp+140h+Buf1+5], rax"
          },
          {
            "addr": "140e0a190",
            "instruction": "lea rdx, [rbp+140h+Buf1]",
            "label": "loc_140E0A190"
          },
          {
            "addr": "140e0a194",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e0a19b",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e0a1a0",
            "instruction": "nop"
          },
          {
            "addr": "140e0a1a1",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0a1a5",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a1a8",
            "instruction": "call sub_140001710",
            "refs": [
              {
                "addr": "0x140001710",
                "name": "sub_140001710"
              }
            ]
          },
          {
            "addr": "140e0a1ad",
            "instruction": "nop"
          },
          {
            "addr": "140e0a1ae",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e0a1b2",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0a1b6",
            "instruction": "jb short loc_140E0A1EE",
            "refs": [
              {
                "addr": "0x140e0a1ee",
                "name": "loc_140E0A1EE"
              }
            ]
          },
          {
            "addr": "140e0a1b8",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a1bc",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0a1c0",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e0a1c7",
            "instruction": "jb short loc_140E0A1E8",
            "refs": [
              {
                "addr": "0x140e0a1e8",
                "name": "loc_140E0A1E8"
              }
            ]
          },
          {
            "addr": "140e0a1c9",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e0a1cd",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0a1d1",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e0a1d4",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e0a1d8",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e0a1de",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0a1e2",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a1e5",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e0a1e8",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E0A1E8",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e0a1ed",
            "instruction": "nop"
          },
          {
            "addr": "140e0a1ee",
            "instruction": "lea rcx, [rbp+140h+var_120]",
            "label": "loc_140E0A1EE"
          },
          {
            "addr": "140e0a1f2",
            "instruction": "lea rdx, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0a1f6",
            "instruction": "call sub_140003820",
            "refs": [
              {
                "addr": "0x140003820",
                "name": "sub_140003820"
              }
            ]
          },
          {
            "addr": "140e0a1fb",
            "instruction": "nop"
          },
          {
            "addr": "140e0a1fc",
            "instruction": "lea rcx, [rbp+140h+var_120]",
            "label": "loc_140E0A1FC"
          },
          {
            "addr": "140e0a200",
            "instruction": "lea rdx, [rbp+140h+var_148]"
          },
          {
            "addr": "140e0a204",
            "instruction": "call sub_140003870",
            "refs": [
              {
                "addr": "0x140003870",
                "name": "sub_140003870"
              }
            ]
          },
          {
            "addr": "140e0a209",
            "instruction": "nop"
          },
          {
            "addr": "140e0a20a",
            "instruction": "lea rdi, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0a20e",
            "instruction": "lea rbx, [rbp+140h+var_148]"
          },
          {
            "addr": "140e0a212",
            "instruction": "lea r14, aPiecetype; \"PieceType\"",
            "refs": [
              {
                "addr": "0x1508c5f21",
                "name": "aPiecetype",
                "string": "PieceType"
              }
            ]
          },
          {
            "addr": "140e0a219",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "140e0a21c",
            "instruction": "lea r15, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a220",
            "instruction": "lea r12, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0a227",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "140e0a230",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E0A230"
          },
          {
            "addr": "140e0a233",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e0a236",
            "instruction": "call sub_140001350",
            "refs": [
              {
                "addr": "0x140001350",
                "name": "sub_140001350"
              }
            ]
          },
          {
            "addr": "140e0a23b",
            "instruction": "nop"
          },
          {
            "addr": "140e0a23c",
            "instruction": "test al, al"
          },
          {
            "addr": "140e0a23e",
            "instruction": "jnz loc_140E0A361",
            "refs": [
              {
                "addr": "0x140e0a361",
                "name": "loc_140E0A361"
              }
            ]
          },
          {
            "addr": "140e0a244",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e0a247",
            "instruction": "call sub_1400012C0",
            "refs": [
              {
                "addr": "0x1400012c0",
                "name": "sub_1400012C0"
              }
            ]
          },
          {
            "addr": "140e0a24c",
            "instruction": "nop"
          },
          {
            "addr": "140e0a24d",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0a250",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e0a253",
            "instruction": "call sub_140002B80",
            "refs": [
              {
                "addr": "0x140002b80",
                "name": "sub_140002B80"
              }
            ]
          },
          {
            "addr": "140e0a258",
            "instruction": "nop"
          },
          {
            "addr": "140e0a259",
            "instruction": "movaps [rbp+140h+var_80], xmm6"
          },
          {
            "addr": "140e0a260",
            "instruction": "mov [rbp+140h+var_70], 0"
          },
          {
            "addr": "140e0a26b",
            "instruction": "mov [rbp+140h+var_68], 0Fh"
          },
          {
            "addr": "140e0a276",
            "instruction": "mov rcx, rax",
            "label": "loc_140E0A276"
          },
          {
            "addr": "140e0a279",
            "instruction": "mov rdx, r15"
          },
          {
            "addr": "140e0a27c",
            "instruction": "mov r8, r12"
          },
          {
            "addr": "140e0a27f",
            "instruction": "call sub_140001DC0",
            "refs": [
              {
                "addr": "0x140001dc0",
                "name": "sub_140001DC0"
              }
            ]
          },
          {
            "addr": "140e0a284",
            "instruction": "nop"
          },
          {
            "addr": "140e0a285",
            "instruction": "mov rcx, r15; Buf1",
            "comments": [
              "Buf1"
            ]
          },
          {
            "addr": "140e0a288",
            "instruction": "call sub_1435575F0",
            "refs": [
              {
                "addr": "0x1435575f0",
                "name": "sub_1435575F0"
              }
            ]
          },
          {
            "addr": "140e0a28d",
            "instruction": "mov r13d, eax"
          },
          {
            "addr": "140e0a290",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e0a294",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0a298",
            "instruction": "jb short loc_140E0A2CF",
            "refs": [
              {
                "addr": "0x140e0a2cf",
                "name": "loc_140E0A2CF"
              }
            ]
          },
          {
            "addr": "140e0a29a",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a29e",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0a2a2",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e0a2a9",
            "instruction": "jb short loc_140E0A2CA",
            "refs": [
              {
                "addr": "0x140e0a2ca",
                "name": "loc_140E0A2CA"
              }
            ]
          },
          {
            "addr": "140e0a2ab",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e0a2af",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0a2b3",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e0a2b6",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e0a2ba",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e0a2c0",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0a2c4",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a2c7",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e0a2ca",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E0A2CA",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e0a2cf",
            "instruction": "mov [rbp+140h+var_F0], 0",
            "label": "loc_140E0A2CF"
          },
          {
            "addr": "140e0a2d7",
            "instruction": "mov [rbp+140h+var_E8], 0Fh"
          },
          {
            "addr": "140e0a2df",
            "instruction": "mov byte ptr [rbp+140h+Buf1], 0"
          },
          {
            "addr": "140e0a2e3",
            "instruction": "mov rax, [rbp+140h+var_68]"
          },
          {
            "addr": "140e0a2ea",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0a2ee",
            "instruction": "jb short loc_140E0A328",
            "refs": [
              {
                "addr": "0x140e0a328",
                "name": "loc_140E0A328"
              }
            ]
          },
          {
            "addr": "140e0a2f0",
            "instruction": "mov rcx, qword ptr [rbp+140h+var_80]"
          },
          {
            "addr": "140e0a2f7",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0a2fb",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e0a302",
            "instruction": "jb short loc_140E0A323",
            "refs": [
              {
                "addr": "0x140e0a323",
                "name": "loc_140E0A323"
              }
            ]
          },
          {
            "addr": "140e0a304",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e0a308",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0a30c",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e0a30f",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e0a313",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e0a319",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0a31d",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a320",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e0a323",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E0A323",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e0a328",
            "instruction": "dec r13d",
            "label": "loc_140E0A328"
          },
          {
            "addr": "140e0a32b",
            "instruction": "cmp r13d, 1Ch"
          },
          {
            "addr": "140e0a32f",
            "instruction": "jnb loc_140E0A55F",
            "refs": [
              {
                "addr": "0x140e0a55f",
                "name": "loc_140E0A55F"
              }
            ]
          },
          {
            "addr": "140e0a335",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E0A335"
          },
          {
            "addr": "140e0a338",
            "instruction": "call sub_1400012E0",
            "refs": [
              {
                "addr": "0x1400012e0",
                "name": "sub_1400012E0"
              }
            ]
          },
          {
            "addr": "140e0a33d",
            "instruction": "nop"
          },
          {
            "addr": "140e0a33e",
            "instruction": "jmp loc_140E0A230",
            "refs": [
              {
                "addr": "0x140e0a230",
                "name": "loc_140E0A230"
              }
            ]
          },
          {
            "addr": "140e0a343",
            "instruction": "lea rcx, [rbp+140h+var_120]",
            "label": "loc_140E0A343"
          },
          {
            "addr": "140e0a347",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a34c",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a350",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a355",
            "instruction": "lea rcx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0a35c",
            "instruction": "jmp loc_140E0A575",
            "refs": [
              {
                "addr": "0x140e0a575",
                "name": "loc_140E0A575"
              }
            ]
          },
          {
            "addr": "140e0a361",
            "instruction": "lea rcx, [rbp+140h+var_148]",
            "label": "loc_140E0A361"
          },
          {
            "addr": "140e0a365",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a36a",
            "instruction": "lea rcx, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0a36e",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a373",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0a377",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0a37c",
            "instruction": "mov [rbp+140h+var_F0], 0Fh"
          },
          {
            "addr": "140e0a384",
            "instruction": "mov [rbp+140h+var_E8], 0Fh"
          },
          {
            "addr": "140e0a38c",
            "instruction": "mov rax, 6E69546563656950h"
          },
          {
            "addr": "140e0a396",
            "instruction": "mov [rbp+140h+Buf1], rax"
          },
          {
            "addr": "140e0a39a",
            "instruction": "mov rax, 73726F6C6F43746Eh"
          },
          {
            "addr": "140e0a3a4",
            "instruction": "mov [rbp+140h+Buf1+7], rax"
          },
          {
            "addr": "140e0a3a8",
            "instruction": "mov [rbp+140h+var_F1], 0"
          },
          {
            "addr": "140e0a3ac",
            "instruction": "lea rdx, [rbp+140h+Buf1]",
            "label": "loc_140E0A3AC"
          },
          {
            "addr": "140e0a3b0",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e0a3b7",
            "instruction": "call sub_140E076A0",
            "refs": [
              {
                "addr": "0x140e076a0",
                "name": "sub_140E076A0"
              }
            ]
          },
          {
            "addr": "140e0a3bc",
            "instruction": "nop"
          },
          {
            "addr": "140e0a3bd",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0a3c1",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a3c4",
            "instruction": "call sub_140001710",
            "refs": [
              {
                "addr": "0x140001710",
                "name": "sub_140001710"
              }
            ]
          },
          {
            "addr": "140e0a3c9",
            "instruction": "nop"
          },
          {
            "addr": "140e0a3ca",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e0a3ce",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0a3d2",
            "instruction": "jb short loc_140E0A40A",
            "refs": [
              {
                "addr": "0x140e0a40a",
                "name": "loc_140E0A40A"
              }
            ]
          },
          {
            "addr": "140e0a3d4",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a3d8",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0a3dc",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e0a3e3",
            "instruction": "jb short loc_140E0A404",
            "refs": [
              {
                "addr": "0x140e0a404",
                "name": "loc_140E0A404"
              }
            ]
          },
          {
            "addr": "140e0a3e5",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e0a3e9",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0a3ed",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e0a3f0",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e0a3f4",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e0a3fa",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0a3fe",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a401",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e0a404",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E0A404",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e0a409",
            "instruction": "nop"
          },
          {
            "addr": "140e0a40a",
            "instruction": "lea rcx, [rbp+140h+var_120]",
            "label": "loc_140E0A40A"
          },
          {
            "addr": "140e0a40e",
            "instruction": "lea rdx, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0a412",
            "instruction": "call sub_140003820",
            "refs": [
              {
                "addr": "0x140003820",
                "name": "sub_140003820"
              }
            ]
          },
          {
            "addr": "140e0a417",
            "instruction": "nop"
          },
          {
            "addr": "140e0a418",
            "instruction": "lea rcx, [rbp+140h+var_120]",
            "label": "loc_140E0A418"
          },
          {
            "addr": "140e0a41c",
            "instruction": "lea rdx, [rbp+140h+var_148]"
          },
          {
            "addr": "140e0a420",
            "instruction": "call sub_140003870",
            "refs": [
              {
                "addr": "0x140003870",
                "name": "sub_140003870"
              }
            ]
          },
          {
            "addr": "140e0a425",
            "instruction": "nop"
          },
          {
            "addr": "140e0a426",
            "instruction": "lea rdi, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0a42a",
            "instruction": "lea rbx, [rbp+140h+var_148]"
          },
          {
            "addr": "140e0a42e",
            "instruction": "lea r14, aPiecetype; \"PieceType\"",
            "refs": [
              {
                "addr": "0x1508c5f21",
                "name": "aPiecetype",
                "string": "PieceType"
              }
            ]
          },
          {
            "addr": "140e0a435",
            "instruction": "xorps xmm6, xmm6"
          },
          {
            "addr": "140e0a438",
            "instruction": "lea r13, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a43c",
            "instruction": "lea r15, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0a443",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "140e0a450",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E0A450"
          },
          {
            "addr": "140e0a453",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e0a456",
            "instruction": "call sub_140001350",
            "refs": [
              {
                "addr": "0x140001350",
                "name": "sub_140001350"
              }
            ]
          },
          {
            "addr": "140e0a45b",
            "instruction": "nop"
          },
          {
            "addr": "140e0a45c",
            "instruction": "test al, al"
          },
          {
            "addr": "140e0a45e",
            "instruction": "jnz loc_140E0A597",
            "refs": [
              {
                "addr": "0x140e0a597",
                "name": "loc_140E0A597"
              }
            ]
          },
          {
            "addr": "140e0a464",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e0a467",
            "instruction": "call sub_1400012C0",
            "refs": [
              {
                "addr": "0x1400012c0",
                "name": "sub_1400012C0"
              }
            ]
          },
          {
            "addr": "140e0a46c",
            "instruction": "nop"
          },
          {
            "addr": "140e0a46d",
            "instruction": "mov rcx, rax"
          },
          {
            "addr": "140e0a470",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e0a473",
            "instruction": "call sub_140002B80",
            "refs": [
              {
                "addr": "0x140002b80",
                "name": "sub_140002B80"
              }
            ]
          },
          {
            "addr": "140e0a478",
            "instruction": "nop"
          },
          {
            "addr": "140e0a479",
            "instruction": "movaps [rbp+140h+var_80], xmm6"
          },
          {
            "addr": "140e0a480",
            "instruction": "mov [rbp+140h+var_70], 0"
          },
          {
            "addr": "140e0a48b",
            "instruction": "mov [rbp+140h+var_68], 0Fh"
          },
          {
            "addr": "140e0a496",
            "instruction": "mov rcx, rax",
            "label": "loc_140E0A496"
          },
          {
            "addr": "140e0a499",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "140e0a49c",
            "instruction": "mov r8, r15"
          },
          {
            "addr": "140e0a49f",
            "instruction": "call sub_140001DC0",
            "refs": [
              {
                "addr": "0x140001dc0",
                "name": "sub_140001DC0"
              }
            ]
          },
          {
            "addr": "140e0a4a4",
            "instruction": "nop"
          },
          {
            "addr": "140e0a4a5",
            "instruction": "mov rcx, r13; Buf1",
            "comments": [
              "Buf1"
            ]
          },
          {
            "addr": "140e0a4a8",
            "instruction": "call sub_1435575F0",
            "refs": [
              {
                "addr": "0x1435575f0",
                "name": "sub_1435575F0"
              }
            ]
          },
          {
            "addr": "140e0a4ad",
            "instruction": "mov r12d, eax"
          },
          {
            "addr": "140e0a4b0",
            "instruction": "mov rax, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e0a4b4",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0a4b8",
            "instruction": "jb short loc_140E0A4EF",
            "refs": [
              {
                "addr": "0x140e0a4ef",
                "name": "loc_140E0A4EF"
              }
            ]
          },
          {
            "addr": "140e0a4ba",
            "instruction": "mov rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a4be",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0a4c2",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e0a4c9",
            "instruction": "jb short loc_140E0A4EA",
            "refs": [
              {
                "addr": "0x140e0a4ea",
                "name": "loc_140E0A4EA"
              }
            ]
          },
          {
            "addr": "140e0a4cb",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e0a4cf",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0a4d3",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e0a4d6",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e0a4da",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e0a4e0",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0a4e4",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a4e7",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e0a4ea",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E0A4EA",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e0a4ef",
            "instruction": "mov [rbp+140h+var_F0], 0",
            "label": "loc_140E0A4EF"
          },
          {
            "addr": "140e0a4f7",
            "instruction": "mov [rbp+140h+var_E8], 0Fh"
          },
          {
            "addr": "140e0a4ff",
            "instruction": "mov byte ptr [rbp+140h+Buf1], 0"
          },
          {
            "addr": "140e0a503",
            "instruction": "mov rax, [rbp+140h+var_68]"
          },
          {
            "addr": "140e0a50a",
            "instruction": "cmp rax, 10h"
          },
          {
            "addr": "140e0a50e",
            "instruction": "jb short loc_140E0A548",
            "refs": [
              {
                "addr": "0x140e0a548",
                "name": "loc_140E0A548"
              }
            ]
          },
          {
            "addr": "140e0a510",
            "instruction": "mov rcx, qword ptr [rbp+140h+var_80]"
          },
          {
            "addr": "140e0a517",
            "instruction": "lea rdx, [rax+1]"
          },
          {
            "addr": "140e0a51b",
            "instruction": "cmp rdx, 1000h"
          },
          {
            "addr": "140e0a522",
            "instruction": "jb short loc_140E0A543",
            "refs": [
              {
                "addr": "0x140e0a543",
                "name": "loc_140E0A543"
              }
            ]
          },
          {
            "addr": "140e0a524",
            "instruction": "mov r8, [rcx-8]"
          },
          {
            "addr": "140e0a528",
            "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
          },
          {
            "addr": "140e0a52c",
            "instruction": "sub rcx, r8"
          },
          {
            "addr": "140e0a52f",
            "instruction": "cmp rcx, 20h ; ' '"
          },
          {
            "addr": "140e0a533",
            "instruction": "jnb loc_140E0A82D",
            "refs": [
              {
                "addr": "0x140e0a82d",
                "name": "loc_140E0A82D"
              }
            ]
          },
          {
            "addr": "140e0a539",
            "instruction": "add rax, 28h ; '('"
          },
          {
            "addr": "140e0a53d",
            "instruction": "mov rdx, rax"
          },
          {
            "addr": "140e0a540",
            "instruction": "mov rcx, r8"
          },
          {
            "addr": "140e0a543",
            "instruction": "call sub_1500BAE10",
            "label": "loc_140E0A543",
            "refs": [
              {
                "addr": "0x1500bae10",
                "name": "sub_1500BAE10"
              }
            ]
          },
          {
            "addr": "140e0a548",
            "instruction": "dec r12d",
            "label": "loc_140E0A548"
          },
          {
            "addr": "140e0a54b",
            "instruction": "cmp r12d, 1Ch"
          },
          {
            "addr": "140e0a54f",
            "instruction": "jnb short loc_140E0A55F",
            "refs": [
              {
                "addr": "0x140e0a55f",
                "name": "loc_140E0A55F"
              }
            ]
          },
          {
            "addr": "140e0a551",
            "instruction": "mov rcx, rdi",
            "label": "loc_140E0A551"
          },
          {
            "addr": "140e0a554",
            "instruction": "call sub_1400012E0",
            "refs": [
              {
                "addr": "0x1400012e0",
                "name": "sub_1400012E0"
              }
            ]
          },
          {
            "addr": "140e0a559",
            "instruction": "nop"
          },
          {
            "addr": "140e0a55a",
            "instruction": "jmp loc_140E0A450",
            "refs": [
              {
                "addr": "0x140e0a450",
                "name": "loc_140E0A450"
              }
            ]
          },
          {
            "addr": "140e0a55f",
            "instruction": "lea rcx, [rbp+140h+var_148]",
            "label": "loc_140E0A55F"
          },
          {
            "addr": "140e0a563",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a568",
            "instruction": "lea rcx, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0a56c",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a571",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0a575",
            "instruction": "call sub_1400010E0",
            "label": "loc_140E0A575",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0a57a",
            "instruction": "xor eax, eax",
            "label": "loc_140E0A57A"
          },
          {
            "addr": "140e0a57c",
            "instruction": "movaps xmm6, [rbp+140h+var_50]",
            "label": "loc_140E0A57C"
          },
          {
            "addr": "140e0a583",
            "instruction": "add rsp, 188h"
          },
          {
            "addr": "140e0a58a",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0a58b",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0a58c",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0a58d",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0a58f",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0a591",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0a593",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0a595",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0a596",
            "instruction": "retn"
          },
          {
            "addr": "140e0a597",
            "instruction": "lea rcx, [rbp+140h+var_148]",
            "label": "loc_140E0A597"
          },
          {
            "addr": "140e0a59b",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a5a0",
            "instruction": "lea rcx, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0a5a4",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0a5a9",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0a5ad",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0a5b2",
            "instruction": "mov [rbp+140h+var_128], r13"
          },
          {
            "addr": "140e0a5b6",
            "instruction": "mov rsi, [rbp+140h+var_60]",
            "label": "loc_140E0A5B6"
          },
          {
            "addr": "140e0a5bd",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e0a5c0",
            "instruction": "mov rdx, r13"
          },
          {
            "addr": "140e0a5c3",
            "instruction": "call sub_140E01EF0",
            "refs": [
              {
                "addr": "0x140e01ef0",
                "name": "sub_140E01EF0"
              }
            ]
          },
          {
            "addr": "140e0a5c8",
            "instruction": "nop"
          },
          {
            "addr": "140e0a5c9",
            "instruction": "lea r14, [rbp+140h+var_E0]"
          },
          {
            "addr": "140e0a5cd",
            "instruction": "mov [rbp+140h+var_128], r14"
          },
          {
            "addr": "140e0a5d1",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e0a5d4",
            "instruction": "mov rdx, r14"
          },
          {
            "addr": "140e0a5d7",
            "instruction": "call sub_140E021A0",
            "refs": [
              {
                "addr": "0x140e021a0",
                "name": "sub_140E021A0"
              }
            ]
          },
          {
            "addr": "140e0a5dc",
            "instruction": "nop"
          },
          {
            "addr": "140e0a5dd",
            "instruction": "lea rbx, [rbp+140h+var_C0]"
          },
          {
            "addr": "140e0a5e4",
            "instruction": "mov [rbp+140h+var_128], rbx"
          },
          {
            "addr": "140e0a5e8",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e0a5eb",
            "instruction": "mov rdx, rbx"
          },
          {
            "addr": "140e0a5ee",
            "instruction": "call sub_140E024E0",
            "refs": [
              {
                "addr": "0x140e024e0",
                "name": "sub_140E024E0"
              }
            ]
          },
          {
            "addr": "140e0a5f3",
            "instruction": "nop"
          },
          {
            "addr": "140e0a5f4",
            "instruction": "lea rdi, [rbp+140h+var_A0]"
          },
          {
            "addr": "140e0a5fb",
            "instruction": "mov [rbp+140h+var_128], rdi"
          },
          {
            "addr": "140e0a5ff",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e0a602",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "140e0a605",
            "instruction": "call sub_140E026B0",
            "refs": [
              {
                "addr": "0x140e026b0",
                "name": "sub_140E026B0"
              }
            ]
          },
          {
            "addr": "140e0a60a",
            "instruction": "nop"
          },
          {
            "addr": "140e0a60b",
            "instruction": "mov rax, [rbp+140h+Buf1]",
            "label": "loc_140E0A60B"
          },
          {
            "addr": "140e0a60f",
            "instruction": "mov r8, [rbp+140h+var_F0]"
          },
          {
            "addr": "140e0a613",
            "instruction": "mov rcx, [rbp+140h+var_E8]"
          },
          {
            "addr": "140e0a617",
            "instruction": "cmp rcx, 10h"
          },
          {
            "addr": "140e0a61b",
            "instruction": "lea rdx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a61f",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "140e0a622",
            "instruction": "cmovnb rsi, rax"
          },
          {
            "addr": "140e0a626",
            "instruction": "cmp r8, 0Dh"
          },
          {
            "addr": "140e0a62a",
            "instruction": "jnz short loc_140E0A64B",
            "refs": [
              {
                "addr": "0x140e0a64b",
                "name": "loc_140E0A64B"
              }
            ]
          },
          {
            "addr": "140e0a62c",
            "instruction": "mov r9, [rsi]"
          },
          {
            "addr": "140e0a62f",
            "instruction": "xor r9, qword ptr cs:xmmword_150384298",
            "refs": [
              {
                "addr": "0x150384298",
                "name": "xmmword_150384298"
              }
            ]
          },
          {
            "addr": "140e0a636",
            "instruction": "mov r8, [rsi+5]"
          },
          {
            "addr": "140e0a63a",
            "instruction": "xor r8, qword ptr cs:xmmword_150384298+5"
          },
          {
            "addr": "140e0a641",
            "instruction": "or r8, r9"
          },
          {
            "addr": "140e0a644",
            "instruction": "jnz short loc_140E0A651",
            "refs": [
              {
                "addr": "0x140e0a651",
                "name": "loc_140E0A651"
              }
            ]
          },
          {
            "addr": "140e0a646",
            "instruction": "jmp loc_140E0A7F5",
            "refs": [
              {
                "addr": "0x140e0a7f5",
                "name": "loc_140E0A7F5"
              }
            ]
          },
          {
            "addr": "140e0a64b",
            "instruction": "cmp r8, 7",
            "label": "loc_140E0A64B"
          },
          {
            "addr": "140e0a64f",
            "instruction": "jb short loc_140E0A67B",
            "refs": [
              {
                "addr": "0x140e0a67b",
                "name": "loc_140E0A67B"
              }
            ]
          },
          {
            "addr": "140e0a651",
            "instruction": "cmp rcx, 10h",
            "label": "loc_140E0A651"
          },
          {
            "addr": "140e0a655",
            "instruction": "cmovnb rdx, rax"
          },
          {
            "addr": "140e0a659",
            "instruction": "add rdx, 7"
          },
          {
            "addr": "140e0a65d",
            "instruction": "lea r8, aServer_0; \"server_\"",
            "refs": [
              {
                "addr": "0x150921c6f",
                "name": "aServer_0",
                "string": "server_"
              }
            ]
          },
          {
            "addr": "140e0a664",
            "instruction": "mov r9d, 7"
          },
          {
            "addr": "140e0a66a",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e0a66d",
            "instruction": "call sub_1500C2360",
            "refs": [
              {
                "addr": "0x1500c2360",
                "name": "sub_1500C2360"
              }
            ]
          },
          {
            "addr": "140e0a672",
            "instruction": "cmp rax, rsi"
          },
          {
            "addr": "140e0a675",
            "instruction": "jz loc_140E0A7F5",
            "refs": [
              {
                "addr": "0x140e0a7f5",
                "name": "loc_140E0A7F5"
              }
            ]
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
            "name": "var_198",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xb0",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_158",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xd0",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_138",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x100",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F1",
            "offset": "0x127",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F0",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x138",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x148",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x168",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x170",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x1c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x218",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x220",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 1000
      }
    },
    {
      "addr": "0x140E09690",
      "asm": {
        "name": "sub_140E09690",
        "start_ea": "0x140e09690",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e0a67b",
            "instruction": "mov rax, [rbp+140h+var_E0]",
            "label": "loc_140E0A67B"
          },
          {
            "addr": "140e0a67f",
            "instruction": "mov rdx, [rbp+140h+var_D0]"
          },
          {
            "addr": "140e0a683",
            "instruction": "mov rcx, [rbp+140h+var_C8]"
          },
          {
            "addr": "140e0a687",
            "instruction": "cmp rcx, 10h"
          },
          {
            "addr": "140e0a68b",
            "instruction": "cmovnb r14, rax"
          },
          {
            "addr": "140e0a68f",
            "instruction": "cmp rdx, 0Dh"
          },
          {
            "addr": "140e0a693",
            "instruction": "jnz short loc_140E0A6B4",
            "refs": [
              {
                "addr": "0x140e0a6b4",
                "name": "loc_140E0A6B4"
              }
            ]
          },
          {
            "addr": "140e0a695",
            "instruction": "mov rdx, [r14]"
          },
          {
            "addr": "140e0a698",
            "instruction": "xor rdx, qword ptr cs:xmmword_150384298",
            "refs": [
              {
                "addr": "0x150384298",
                "name": "xmmword_150384298"
              }
            ]
          },
          {
            "addr": "140e0a69f",
            "instruction": "mov r8, [r14+5]"
          },
          {
            "addr": "140e0a6a3",
            "instruction": "xor r8, qword ptr cs:xmmword_150384298+5"
          },
          {
            "addr": "140e0a6aa",
            "instruction": "or r8, rdx"
          },
          {
            "addr": "140e0a6ad",
            "instruction": "jnz short loc_140E0A6BA",
            "refs": [
              {
                "addr": "0x140e0a6ba",
                "name": "loc_140E0A6BA"
              }
            ]
          },
          {
            "addr": "140e0a6af",
            "instruction": "jmp loc_140E0A7F5",
            "refs": [
              {
                "addr": "0x140e0a7f5",
                "name": "loc_140E0A7F5"
              }
            ]
          },
          {
            "addr": "140e0a6b4",
            "instruction": "cmp rdx, 7",
            "label": "loc_140E0A6B4"
          },
          {
            "addr": "140e0a6b8",
            "instruction": "jb short loc_140E0A6E8",
            "refs": [
              {
                "addr": "0x140e0a6e8",
                "name": "loc_140E0A6E8"
              }
            ]
          },
          {
            "addr": "140e0a6ba",
            "instruction": "add rax, 7",
            "label": "loc_140E0A6BA"
          },
          {
            "addr": "140e0a6be",
            "instruction": "cmp rcx, 10h"
          },
          {
            "addr": "140e0a6c2",
            "instruction": "lea rdx, [rbp+140h+var_E0+7]"
          },
          {
            "addr": "140e0a6c6",
            "instruction": "cmovnb rdx, rax"
          },
          {
            "addr": "140e0a6ca",
            "instruction": "lea r8, aServer_0; \"server_\"",
            "refs": [
              {
                "addr": "0x150921c6f",
                "name": "aServer_0",
                "string": "server_"
              }
            ]
          },
          {
            "addr": "140e0a6d1",
            "instruction": "mov r9d, 7"
          },
          {
            "addr": "140e0a6d7",
            "instruction": "mov rcx, r14"
          },
          {
            "addr": "140e0a6da",
            "instruction": "call sub_1500C2360",
            "refs": [
              {
                "addr": "0x1500c2360",
                "name": "sub_1500C2360"
              }
            ]
          },
          {
            "addr": "140e0a6df",
            "instruction": "cmp rax, r14"
          },
          {
            "addr": "140e0a6e2",
            "instruction": "jz loc_140E0A7F5",
            "refs": [
              {
                "addr": "0x140e0a7f5",
                "name": "loc_140E0A7F5"
              }
            ]
          },
          {
            "addr": "140e0a6e8",
            "instruction": "mov rax, [rbp+140h+var_C0]",
            "label": "loc_140E0A6E8"
          },
          {
            "addr": "140e0a6ef",
            "instruction": "mov rdx, [rbp+140h+var_B0]"
          },
          {
            "addr": "140e0a6f6",
            "instruction": "mov rcx, [rbp+140h+var_A8]"
          },
          {
            "addr": "140e0a6fd",
            "instruction": "cmp rcx, 10h"
          },
          {
            "addr": "140e0a701",
            "instruction": "cmovnb rbx, rax"
          },
          {
            "addr": "140e0a705",
            "instruction": "cmp rdx, 0Dh"
          },
          {
            "addr": "140e0a709",
            "instruction": "jnz short loc_140E0A72A",
            "refs": [
              {
                "addr": "0x140e0a72a",
                "name": "loc_140E0A72A"
              }
            ]
          },
          {
            "addr": "140e0a70b",
            "instruction": "mov rdx, [rbx]"
          },
          {
            "addr": "140e0a70e",
            "instruction": "xor rdx, qword ptr cs:xmmword_150384298",
            "refs": [
              {
                "addr": "0x150384298",
                "name": "xmmword_150384298"
              }
            ]
          },
          {
            "addr": "140e0a715",
            "instruction": "mov r8, [rbx+5]"
          },
          {
            "addr": "140e0a719",
            "instruction": "xor r8, qword ptr cs:xmmword_150384298+5"
          },
          {
            "addr": "140e0a720",
            "instruction": "or r8, rdx"
          },
          {
            "addr": "140e0a723",
            "instruction": "jnz short loc_140E0A730",
            "refs": [
              {
                "addr": "0x140e0a730",
                "name": "loc_140E0A730"
              }
            ]
          },
          {
            "addr": "140e0a725",
            "instruction": "jmp loc_140E0A7F5",
            "refs": [
              {
                "addr": "0x140e0a7f5",
                "name": "loc_140E0A7F5"
              }
            ]
          },
          {
            "addr": "140e0a72a",
            "instruction": "cmp rdx, 7",
            "label": "loc_140E0A72A"
          },
          {
            "addr": "140e0a72e",
            "instruction": "jb short loc_140E0A761",
            "refs": [
              {
                "addr": "0x140e0a761",
                "name": "loc_140E0A761"
              }
            ]
          },
          {
            "addr": "140e0a730",
            "instruction": "add rax, 7",
            "label": "loc_140E0A730"
          },
          {
            "addr": "140e0a734",
            "instruction": "cmp rcx, 10h"
          },
          {
            "addr": "140e0a738",
            "instruction": "lea rdx, [rbp+140h+var_C0+7]"
          },
          {
            "addr": "140e0a73f",
            "instruction": "cmovnb rdx, rax"
          },
          {
            "addr": "140e0a743",
            "instruction": "lea r8, aServer_0; \"server_\"",
            "refs": [
              {
                "addr": "0x150921c6f",
                "name": "aServer_0",
                "string": "server_"
              }
            ]
          },
          {
            "addr": "140e0a74a",
            "instruction": "mov r9d, 7"
          },
          {
            "addr": "140e0a750",
            "instruction": "mov rcx, rbx"
          },
          {
            "addr": "140e0a753",
            "instruction": "call sub_1500C2360",
            "refs": [
              {
                "addr": "0x1500c2360",
                "name": "sub_1500C2360"
              }
            ]
          },
          {
            "addr": "140e0a758",
            "instruction": "cmp rax, rbx"
          },
          {
            "addr": "140e0a75b",
            "instruction": "jz loc_140E0A7F5",
            "refs": [
              {
                "addr": "0x140e0a7f5",
                "name": "loc_140E0A7F5"
              }
            ]
          },
          {
            "addr": "140e0a761",
            "instruction": "mov rax, [rbp+140h+var_A0]",
            "label": "loc_140E0A761"
          },
          {
            "addr": "140e0a768",
            "instruction": "mov rdx, [rbp+140h+var_90]"
          },
          {
            "addr": "140e0a76f",
            "instruction": "mov rcx, [rbp+140h+var_88]"
          },
          {
            "addr": "140e0a776",
            "instruction": "cmp rcx, 10h"
          },
          {
            "addr": "140e0a77a",
            "instruction": "cmovnb rdi, rax"
          },
          {
            "addr": "140e0a77e",
            "instruction": "cmp rdx, 0Dh"
          },
          {
            "addr": "140e0a782",
            "instruction": "jnz short loc_140E0A7A0",
            "refs": [
              {
                "addr": "0x140e0a7a0",
                "name": "loc_140E0A7A0"
              }
            ]
          },
          {
            "addr": "140e0a784",
            "instruction": "mov rdx, [rdi]"
          },
          {
            "addr": "140e0a787",
            "instruction": "xor rdx, qword ptr cs:xmmword_150384298",
            "refs": [
              {
                "addr": "0x150384298",
                "name": "xmmword_150384298"
              }
            ]
          },
          {
            "addr": "140e0a78e",
            "instruction": "mov r8, [rdi+5]"
          },
          {
            "addr": "140e0a792",
            "instruction": "xor r8, qword ptr cs:xmmword_150384298+5"
          },
          {
            "addr": "140e0a799",
            "instruction": "or r8, rdx"
          },
          {
            "addr": "140e0a79c",
            "instruction": "jnz short loc_140E0A7A6",
            "refs": [
              {
                "addr": "0x140e0a7a6",
                "name": "loc_140E0A7A6"
              }
            ]
          },
          {
            "addr": "140e0a79e",
            "instruction": "jmp short loc_140E0A7F5",
            "refs": [
              {
                "addr": "0x140e0a7f5",
                "name": "loc_140E0A7F5"
              }
            ]
          },
          {
            "addr": "140e0a7a0",
            "instruction": "cmp rdx, 7",
            "label": "loc_140E0A7A0"
          },
          {
            "addr": "140e0a7a4",
            "instruction": "jb short loc_140E0A7D3",
            "refs": [
              {
                "addr": "0x140e0a7d3",
                "name": "loc_140E0A7D3"
              }
            ]
          },
          {
            "addr": "140e0a7a6",
            "instruction": "add rax, 7",
            "label": "loc_140E0A7A6"
          },
          {
            "addr": "140e0a7aa",
            "instruction": "cmp rcx, 10h"
          },
          {
            "addr": "140e0a7ae",
            "instruction": "lea rdx, [rbp+140h+var_A0+7]"
          },
          {
            "addr": "140e0a7b5",
            "instruction": "cmovnb rdx, rax"
          },
          {
            "addr": "140e0a7b9",
            "instruction": "lea r8, aServer_0; \"server_\"",
            "refs": [
              {
                "addr": "0x150921c6f",
                "name": "aServer_0",
                "string": "server_"
              }
            ]
          },
          {
            "addr": "140e0a7c0",
            "instruction": "mov r9d, 7"
          },
          {
            "addr": "140e0a7c6",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "140e0a7c9",
            "instruction": "call sub_1500C2360",
            "refs": [
              {
                "addr": "0x1500c2360",
                "name": "sub_1500C2360"
              }
            ]
          },
          {
            "addr": "140e0a7ce",
            "instruction": "cmp rax, rdi"
          },
          {
            "addr": "140e0a7d1",
            "instruction": "jz short loc_140E0A7F5",
            "refs": [
              {
                "addr": "0x140e0a7f5",
                "name": "loc_140E0A7F5"
              }
            ]
          },
          {
            "addr": "140e0a7d3",
            "instruction": "lea rcx, [rbp+140h+Buf1]",
            "label": "loc_140E0A7D3"
          },
          {
            "addr": "140e0a7d7",
            "instruction": "call sub_140E0AF00",
            "refs": [
              {
                "addr": "0x140e0af00",
                "name": "sub_140E0AF00"
              }
            ]
          },
          {
            "addr": "140e0a7dc",
            "instruction": "mov rcx, [rbp+140h+var_60]"
          },
          {
            "addr": "140e0a7e3",
            "instruction": "mov rax, [rcx]"
          },
          {
            "addr": "140e0a7e6",
            "instruction": "mov rax, [rax+8]"
          },
          {
            "addr": "140e0a7ea",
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
            "addr": "140e0a7f0",
            "instruction": "jmp loc_140E0A57C",
            "refs": [
              {
                "addr": "0x140e0a57c",
                "name": "loc_140E0A57C"
              }
            ]
          },
          {
            "addr": "140e0a7f5",
            "instruction": "lea rcx, [rbp+140h+Buf1]",
            "label": "loc_140E0A7F5"
          },
          {
            "addr": "140e0a7f9",
            "instruction": "call sub_140E0AF00",
            "refs": [
              {
                "addr": "0x140e0af00",
                "name": "sub_140E0AF00"
              }
            ]
          },
          {
            "addr": "140e0a7fe",
            "instruction": "jmp loc_140E0A57A",
            "refs": [
              {
                "addr": "0x140e0a57a",
                "name": "loc_140E0A57A"
              }
            ]
          },
          {
            "addr": "140e0a803",
            "instruction": "mov ecx, 20h ; ' '",
            "label": "loc_140E0A803"
          },
          {
            "addr": "140e0a808",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "140e0a80b",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "140e0a810",
            "instruction": "mov rax, rsi"
          },
          {
            "addr": "140e0a813",
            "instruction": "jmp loc_140E09E4A",
            "refs": [
              {
                "addr": "0x140e09e4a",
                "name": "loc_140E09E4A"
              }
            ]
          },
          {
            "addr": "140e0a818",
            "instruction": "mov ecx, 20h ; ' '",
            "label": "loc_140E0A818"
          },
          {
            "addr": "140e0a81d",
            "instruction": "mov rsi, rax"
          },
          {
            "addr": "140e0a820",
            "instruction": "call sub_141320A60",
            "refs": [
              {
                "addr": "0x141320a60",
                "name": "sub_141320A60"
              }
            ]
          },
          {
            "addr": "140e0a825",
            "instruction": "mov rax, rsi"
          },
          {
            "addr": "140e0a828",
            "instruction": "jmp loc_140E0A00F",
            "refs": [
              {
                "addr": "0x140e0a00f",
                "name": "loc_140E0A00F"
              }
            ]
          },
          {
            "addr": "140e0a82d",
            "instruction": "mov [rsp+1C0h+Reserved], 0; Reserved",
            "label": "loc_140E0A82D",
            "comments": [
              "Reserved"
            ]
          },
          {
            "addr": "140e0a836",
            "instruction": "xor ecx, ecx; Expression",
            "comments": [
              "Expression"
            ]
          },
          {
            "addr": "140e0a838",
            "instruction": "xor edx, edx; FunctionName",
            "comments": [
              "FunctionName"
            ]
          },
          {
            "addr": "140e0a83a",
            "instruction": "xor r8d, r8d; FileName",
            "comments": [
              "FileName"
            ]
          },
          {
            "addr": "140e0a83d",
            "instruction": "xor r9d, r9d; LineNo",
            "comments": [
              "LineNo"
            ]
          },
          {
            "addr": "140e0a840",
            "instruction": "call cs:_invoke_watson",
            "refs": [
              {
                "addr": "0x150cce8d0",
                "name": "_invoke_watson"
              }
            ]
          },
          {
            "addr": "140e0a850",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0A850"
          },
          {
            "addr": "140e0a855",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0a856",
            "instruction": "push r15"
          },
          {
            "addr": "140e0a858",
            "instruction": "push r14"
          },
          {
            "addr": "140e0a85a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0a85c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0a85e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0a85f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0a860",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0a861",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0a865",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0a86c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0a871",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a875",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0a87a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0a87f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0a883",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0a884",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0a885",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0a886",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0a888",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0a88a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0a88c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0a88e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0a88f",
            "instruction": "retn"
          },
          {
            "addr": "140e0a890",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0A890"
          },
          {
            "addr": "140e0a895",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0a896",
            "instruction": "push r15"
          },
          {
            "addr": "140e0a898",
            "instruction": "push r14"
          },
          {
            "addr": "140e0a89a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0a89c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0a89e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0a89f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0a8a0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0a8a1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0a8a5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0a8ac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0a8b1",
            "instruction": "mov rsi, [rbp+140h+var_128]"
          },
          {
            "addr": "140e0a8b5",
            "instruction": "lea rax, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a8b9",
            "instruction": "cmp rax, rsi"
          },
          {
            "addr": "140e0a8bc",
            "instruction": "jz short loc_140E0A8D3",
            "refs": [
              {
                "addr": "0x140e0a8d3",
                "name": "loc_140E0A8D3"
              }
            ]
          },
          {
            "addr": "140e0a8be",
            "instruction": "add rsi, 0FFFFFFFFFFFFFFE0h",
            "label": "loc_140E0A8BE"
          },
          {
            "addr": "140e0a8c2",
            "instruction": "mov rcx, rsi"
          },
          {
            "addr": "140e0a8c5",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0a8ca",
            "instruction": "lea rax, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a8ce",
            "instruction": "cmp rsi, rax"
          },
          {
            "addr": "140e0a8d1",
            "instruction": "jnz short loc_140E0A8BE",
            "refs": [
              {
                "addr": "0x140e0a8be",
                "name": "loc_140E0A8BE"
              }
            ]
          },
          {
            "addr": "140e0a8d3",
            "instruction": "movaps xmm6, [rsp+70h+var_50]",
            "label": "loc_140E0A8D3"
          },
          {
            "addr": "140e0a8d8",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0a8dc",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0a8dd",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0a8de",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0a8df",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0a8e1",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0a8e3",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0a8e5",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0a8e7",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0a8e8",
            "instruction": "retn"
          },
          {
            "addr": "140e0a8f0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0A8F0"
          },
          {
            "addr": "140e0a8f5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0a8f6",
            "instruction": "push r15"
          },
          {
            "addr": "140e0a8f8",
            "instruction": "push r14"
          },
          {
            "addr": "140e0a8fa",
            "instruction": "push r13"
          },
          {
            "addr": "140e0a8fc",
            "instruction": "push r12"
          },
          {
            "addr": "140e0a8fe",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0a8ff",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0a900",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0a901",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0a905",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0a90c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0a911",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a915",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0a91a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0a91f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0a923",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0a924",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0a925",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0a926",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0a928",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0a92a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0a92c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0a92e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0a92f",
            "instruction": "retn"
          },
          {
            "addr": "140e0a930",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0A930"
          },
          {
            "addr": "140e0a935",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0a936",
            "instruction": "push r15"
          },
          {
            "addr": "140e0a938",
            "instruction": "push r14"
          },
          {
            "addr": "140e0a93a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0a93c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0a93e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0a93f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0a940",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0a941",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0a945",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0a94c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0a951",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a955",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0a95a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0a95f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0a963",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0a964",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0a965",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0a966",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0a968",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0a96a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0a96c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0a96e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0a96f",
            "instruction": "retn"
          },
          {
            "addr": "140e0a970",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0A970"
          },
          {
            "addr": "140e0a975",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0a976",
            "instruction": "push r15"
          },
          {
            "addr": "140e0a978",
            "instruction": "push r14"
          },
          {
            "addr": "140e0a97a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0a97c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0a97e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0a97f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0a980",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0a981",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0a985",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0a98c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0a991",
            "instruction": "lea rcx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0a998",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0a99d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0a9a2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0a9a6",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0a9a7",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0a9a8",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0a9a9",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0a9ab",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0a9ad",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0a9af",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0a9b1",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0a9b2",
            "instruction": "retn"
          },
          {
            "addr": "140e0a9c0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0A9C0"
          },
          {
            "addr": "140e0a9c5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0a9c6",
            "instruction": "push r15"
          },
          {
            "addr": "140e0a9c8",
            "instruction": "push r14"
          },
          {
            "addr": "140e0a9ca",
            "instruction": "push r13"
          },
          {
            "addr": "140e0a9cc",
            "instruction": "push r12"
          },
          {
            "addr": "140e0a9ce",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0a9cf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0a9d0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0a9d1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0a9d5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0a9dc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0a9e1",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0a9e5",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0a9ea",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0a9ef",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0a9f3",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0a9f4",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0a9f5",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0a9f6",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0a9f8",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0a9fa",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0a9fc",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0a9fe",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0a9ff",
            "instruction": "retn"
          },
          {
            "addr": "140e0aa00",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AA00"
          },
          {
            "addr": "140e0aa05",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0aa06",
            "instruction": "push r15"
          },
          {
            "addr": "140e0aa08",
            "instruction": "push r14"
          },
          {
            "addr": "140e0aa0a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0aa0c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0aa0e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0aa0f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0aa10",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0aa11",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0aa15",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0aa1c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0aa21",
            "instruction": "lea rcx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0aa28",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0aa2d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0aa32",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0aa36",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0aa37",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0aa38",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0aa39",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0aa3b",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0aa3d",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0aa3f",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0aa41",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0aa42",
            "instruction": "retn"
          },
          {
            "addr": "140e0aa50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AA50"
          },
          {
            "addr": "140e0aa55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0aa56",
            "instruction": "push r15"
          },
          {
            "addr": "140e0aa58",
            "instruction": "push r14"
          },
          {
            "addr": "140e0aa5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0aa5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0aa5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0aa5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0aa60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0aa61",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0aa65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0aa6c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0aa71",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0aa75",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0aa7a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0aa7f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0aa83",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0aa84",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0aa85",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0aa86",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0aa88",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0aa8a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0aa8c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0aa8e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0aa8f",
            "instruction": "retn"
          },
          {
            "addr": "140e0aa90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AA90"
          },
          {
            "addr": "140e0aa95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0aa96",
            "instruction": "push r15"
          },
          {
            "addr": "140e0aa98",
            "instruction": "push r14"
          },
          {
            "addr": "140e0aa9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0aa9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0aa9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0aa9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0aaa0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0aaa1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0aaa5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0aaac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0aab1",
            "instruction": "lea rcx, [rbp+140h+var_198]"
          },
          {
            "addr": "140e0aab5",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0aaba",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0aabf",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0aac3",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0aac4",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0aac5",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0aac6",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0aac8",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0aaca",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0aacc",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0aace",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0aacf",
            "instruction": "retn"
          },
          {
            "addr": "140e0aad0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AAD0"
          },
          {
            "addr": "140e0aad5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0aad6",
            "instruction": "push r15"
          },
          {
            "addr": "140e0aad8",
            "instruction": "push r14"
          },
          {
            "addr": "140e0aada",
            "instruction": "push r13"
          },
          {
            "addr": "140e0aadc",
            "instruction": "push r12"
          },
          {
            "addr": "140e0aade",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0aadf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0aae0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0aae1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0aae5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0aaec",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0aaf1",
            "instruction": "lea rcx, [rbp+140h+var_148]"
          },
          {
            "addr": "140e0aaf5",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0aafa",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0aaff",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ab03",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ab04",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ab05",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ab06",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ab08",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ab0a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ab0c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ab0e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ab0f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ab10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AB10"
          },
          {
            "addr": "140e0ab15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ab16",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ab18",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ab1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ab1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ab1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ab1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ab20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ab21",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ab25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0ab2c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ab31",
            "instruction": "lea rcx, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0ab35",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0ab3a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0ab3f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ab43",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ab44",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ab45",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ab46",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ab48",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ab4a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ab4c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ab4e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ab4f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ab50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AB50"
          },
          {
            "addr": "140e0ab55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ab56",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ab58",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ab5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ab5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ab5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ab5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ab60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ab61",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ab65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0ab6c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ab71",
            "instruction": "lea rcx, [rbp+140h+var_148]"
          },
          {
            "addr": "140e0ab75",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0ab7a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0ab7f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ab83",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ab84",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ab85",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ab86",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ab88",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ab8a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ab8c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ab8e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ab8f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ab90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AB90"
          },
          {
            "addr": "140e0ab95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ab96",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ab98",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ab9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ab9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ab9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ab9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0aba0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0aba1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0aba5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0abac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0abb1",
            "instruction": "lea rcx, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0abb5",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0abba",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0abbf",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0abc3",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0abc4",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0abc5",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0abc6",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0abc8",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0abca",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0abcc",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0abce",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0abcf",
            "instruction": "retn"
          },
          {
            "addr": "140e0abd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0ABD0"
          },
          {
            "addr": "140e0abd5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0abd6",
            "instruction": "push r15"
          },
          {
            "addr": "140e0abd8",
            "instruction": "push r14"
          },
          {
            "addr": "140e0abda",
            "instruction": "push r13"
          },
          {
            "addr": "140e0abdc",
            "instruction": "push r12"
          },
          {
            "addr": "140e0abde",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0abdf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0abe0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0abe1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0abe5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0abec",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0abf1",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0abf5",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0abfa",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0abff",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ac03",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ac04",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ac05",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ac06",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ac08",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ac0a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ac0c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ac0e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ac0f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ac10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AC10"
          },
          {
            "addr": "140e0ac15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ac16",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ac18",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ac1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ac1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ac1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ac1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ac20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ac21",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ac25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0ac2c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ac31",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0ac35",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0ac3a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0ac3f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ac43",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ac44",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ac45",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ac46",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ac48",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ac4a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ac4c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ac4e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ac4f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ac50",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AC50"
          },
          {
            "addr": "140e0ac55",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ac56",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ac58",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ac5a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ac5c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ac5e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ac5f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ac60",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ac61",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ac65",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0ac6c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ac71",
            "instruction": "lea rcx, [rbp+140h+var_148]"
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
            "name": "var_198",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xb0",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_158",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xd0",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_138",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x100",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F1",
            "offset": "0x127",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F0",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x138",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x148",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x168",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x170",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x1c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x218",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x220",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 500,
      "total_instructions": null,
      "cursor": {
        "next": 1500
      }
    },
    {
      "addr": "0x140E09690",
      "asm": {
        "name": "sub_140E09690",
        "start_ea": "0x140e09690",
        "segment": ".text",
        "lines": [
          {
            "addr": "140e0ac75",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0ac7a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0ac7f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ac83",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ac84",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ac85",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ac86",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ac88",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ac8a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ac8c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ac8e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ac8f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ac90",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AC90"
          },
          {
            "addr": "140e0ac95",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ac96",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ac98",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ac9a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ac9c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ac9e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ac9f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0aca0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0aca1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0aca5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0acac",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0acb1",
            "instruction": "lea rcx, [rbp+140h+var_168]"
          },
          {
            "addr": "140e0acb5",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0acba",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0acbf",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0acc3",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0acc4",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0acc5",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0acc6",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0acc8",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0acca",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0accc",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0acce",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0accf",
            "instruction": "retn"
          },
          {
            "addr": "140e0acd0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0ACD0"
          },
          {
            "addr": "140e0acd5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0acd6",
            "instruction": "push r15"
          },
          {
            "addr": "140e0acd8",
            "instruction": "push r14"
          },
          {
            "addr": "140e0acda",
            "instruction": "push r13"
          },
          {
            "addr": "140e0acdc",
            "instruction": "push r12"
          },
          {
            "addr": "140e0acde",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0acdf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ace0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ace1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ace5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0acec",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0acf1",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0acf5",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0acfa",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0acff",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ad03",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ad04",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ad05",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ad06",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ad08",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ad0a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ad0c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ad0e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ad0f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ad10",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AD10"
          },
          {
            "addr": "140e0ad15",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ad16",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ad18",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ad1a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ad1c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ad1e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ad1f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ad20",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ad21",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ad25",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0ad2c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ad31",
            "instruction": "lea rcx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0ad38",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0ad3d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0ad42",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ad46",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ad47",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ad48",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ad49",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ad4b",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ad4d",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ad4f",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ad51",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ad52",
            "instruction": "retn"
          },
          {
            "addr": "140e0ad60",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AD60"
          },
          {
            "addr": "140e0ad65",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ad66",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ad68",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ad6a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ad6c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ad6e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ad6f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ad70",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ad71",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ad75",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0ad7c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ad81",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0ad85",
            "instruction": "call sub_14002AF30",
            "refs": [
              {
                "addr": "0x14002af30",
                "name": "sub_14002AF30"
              }
            ]
          },
          {
            "addr": "140e0ad8a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0ad8f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ad93",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ad94",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ad95",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ad96",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ad98",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ad9a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ad9c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ad9e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ad9f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ada0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0ADA0"
          },
          {
            "addr": "140e0ada5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ada6",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ada8",
            "instruction": "push r14"
          },
          {
            "addr": "140e0adaa",
            "instruction": "push r13"
          },
          {
            "addr": "140e0adac",
            "instruction": "push r12"
          },
          {
            "addr": "140e0adae",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0adaf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0adb0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0adb1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0adb5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0adbc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0adc1",
            "instruction": "lea rcx, [rbp+140h+var_120]"
          },
          {
            "addr": "140e0adc5",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0adca",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0adcf",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0add3",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0add4",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0add5",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0add6",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0add8",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0adda",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0addc",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0adde",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0addf",
            "instruction": "retn"
          },
          {
            "addr": "140e0ade0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0ADE0"
          },
          {
            "addr": "140e0ade5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ade6",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ade8",
            "instruction": "push r14"
          },
          {
            "addr": "140e0adea",
            "instruction": "push r13"
          },
          {
            "addr": "140e0adec",
            "instruction": "push r12"
          },
          {
            "addr": "140e0adee",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0adef",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0adf0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0adf1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0adf5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0adfc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ae01",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0ae05",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0ae0a",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0ae0f",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ae13",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ae14",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ae15",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ae16",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ae18",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ae1a",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ae1c",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ae1e",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ae1f",
            "instruction": "retn"
          },
          {
            "addr": "140e0ae20",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AE20"
          },
          {
            "addr": "140e0ae25",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ae26",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ae28",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ae2a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ae2c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ae2e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ae2f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ae30",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ae31",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ae35",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0ae3c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ae41",
            "instruction": "lea rcx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0ae48",
            "instruction": "call sub_1400010E0",
            "refs": [
              {
                "addr": "0x1400010e0",
                "name": "sub_1400010E0"
              }
            ]
          },
          {
            "addr": "140e0ae4d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0ae52",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0ae56",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0ae57",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0ae58",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0ae59",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0ae5b",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0ae5d",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0ae5f",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0ae61",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0ae62",
            "instruction": "retn"
          },
          {
            "addr": "140e0ae70",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AE70"
          },
          {
            "addr": "140e0ae75",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0ae76",
            "instruction": "push r15"
          },
          {
            "addr": "140e0ae78",
            "instruction": "push r14"
          },
          {
            "addr": "140e0ae7a",
            "instruction": "push r13"
          },
          {
            "addr": "140e0ae7c",
            "instruction": "push r12"
          },
          {
            "addr": "140e0ae7e",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0ae7f",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0ae80",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0ae81",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0ae85",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0ae8c",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0ae91",
            "instruction": "lea rcx, [rbp+140h+var_80]"
          },
          {
            "addr": "140e0ae98",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0ae9d",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0aea2",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0aea6",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0aea7",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0aea8",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0aea9",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0aeab",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0aead",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0aeaf",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0aeb1",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0aeb2",
            "instruction": "retn"
          },
          {
            "addr": "140e0aec0",
            "instruction": "mov [rsp-8+arg_8], rdx",
            "label": "loc_140E0AEC0"
          },
          {
            "addr": "140e0aec5",
            "instruction": "push rbp"
          },
          {
            "addr": "140e0aec6",
            "instruction": "push r15"
          },
          {
            "addr": "140e0aec8",
            "instruction": "push r14"
          },
          {
            "addr": "140e0aeca",
            "instruction": "push r13"
          },
          {
            "addr": "140e0aecc",
            "instruction": "push r12"
          },
          {
            "addr": "140e0aece",
            "instruction": "push rsi"
          },
          {
            "addr": "140e0aecf",
            "instruction": "push rdi"
          },
          {
            "addr": "140e0aed0",
            "instruction": "push rbx"
          },
          {
            "addr": "140e0aed1",
            "instruction": "sub rsp, 38h"
          },
          {
            "addr": "140e0aed5",
            "instruction": "lea rbp, [rdx+80h]"
          },
          {
            "addr": "140e0aedc",
            "instruction": "movaps [rsp+70h+var_50], xmm6"
          },
          {
            "addr": "140e0aee1",
            "instruction": "lea rcx, [rbp+140h+Buf1]"
          },
          {
            "addr": "140e0aee5",
            "instruction": "call nullsub_1",
            "refs": [
              {
                "addr": "0x140001290",
                "name": "nullsub_1"
              }
            ]
          },
          {
            "addr": "140e0aeea",
            "instruction": "movaps xmm6, [rsp+70h+var_50]"
          },
          {
            "addr": "140e0aeef",
            "instruction": "add rsp, 38h"
          },
          {
            "addr": "140e0aef3",
            "instruction": "pop rbx"
          },
          {
            "addr": "140e0aef4",
            "instruction": "pop rdi"
          },
          {
            "addr": "140e0aef5",
            "instruction": "pop rsi"
          },
          {
            "addr": "140e0aef6",
            "instruction": "pop r12"
          },
          {
            "addr": "140e0aef8",
            "instruction": "pop r13"
          },
          {
            "addr": "140e0aefa",
            "instruction": "pop r14"
          },
          {
            "addr": "140e0aefc",
            "instruction": "pop r15"
          },
          {
            "addr": "140e0aefe",
            "instruction": "pop rbp"
          },
          {
            "addr": "140e0aeff",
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
            "name": "var_198",
            "offset": "0x80",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_190",
            "offset": "0x88",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_188",
            "offset": "0x90",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_180",
            "offset": "0x98",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_178",
            "offset": "0xa0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_170",
            "offset": "0xa8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_168",
            "offset": "0xb0",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_158",
            "offset": "0xc0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_150",
            "offset": "0xc8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_148",
            "offset": "0xd0",
            "size": "0x10",
            "type": "_BYTE[16]"
          },
          {
            "name": "var_138",
            "offset": "0xe0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_130",
            "offset": "0xe8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_128",
            "offset": "0xf0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_120",
            "offset": "0xf8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_118",
            "offset": "0x100",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_110",
            "offset": "0x108",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_108",
            "offset": "0x110",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "Buf1",
            "offset": "0x118",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_F1",
            "offset": "0x127",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_F0",
            "offset": "0x128",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E8",
            "offset": "0x130",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_E0",
            "offset": "0x138",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_D0",
            "offset": "0x148",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C8",
            "offset": "0x150",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_C0",
            "offset": "0x158",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_B0",
            "offset": "0x168",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A8",
            "offset": "0x170",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_A0",
            "offset": "0x178",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_90",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_88",
            "offset": "0x190",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_80",
            "offset": "0x198",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_70",
            "offset": "0x1a8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_68",
            "offset": "0x1b0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_60",
            "offset": "0x1b8",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_58",
            "offset": "0x1c0",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "var_50",
            "offset": "0x1c8",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "__saved_registers",
            "offset": "0x218",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x220",
            "size": "0x8",
            "type": "_UNKNOWN *"
          },
          {
            "name": "arg_8",
            "offset": "0x230",
            "size": "0x8",
            "type": "_QWORD"
          }
        ],
        "return_type": "__int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 237,
      "total_instructions": null,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
