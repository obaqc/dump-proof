# IDA assembly capture

Database: Windows Client 26.70.i64; session ab1c78d6; AMD64. Inspect cursor for completeness.

```json
{
  "addr": "0x143564FF0",
  "asm": {
    "name": "sub_143564FF0",
    "start_ea": "0x143564ff0",
    "segment": ".text",
    "lines": [
      {
        "addr": "143564ff0",
        "instruction": "push rbp",
        "label": "sub_143564FF0"
      },
      {
        "addr": "143564ff1",
        "instruction": "push r15"
      },
      {
        "addr": "143564ff3",
        "instruction": "push r14"
      },
      {
        "addr": "143564ff5",
        "instruction": "push r13"
      },
      {
        "addr": "143564ff7",
        "instruction": "push r12"
      },
      {
        "addr": "143564ff9",
        "instruction": "push rsi"
      },
      {
        "addr": "143564ffa",
        "instruction": "push rdi"
      },
      {
        "addr": "143564ffb",
        "instruction": "push rbx"
      },
      {
        "addr": "143564ffc",
        "instruction": "sub rsp, 98h"
      },
      {
        "addr": "143565003",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14356500b",
        "instruction": "mov [rbp+50h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "143565013",
        "instruction": "mov esi, r9d"
      },
      {
        "addr": "143565016",
        "instruction": "mov rbx, r8"
      },
      {
        "addr": "143565019",
        "instruction": "mov rdi, rdx"
      },
      {
        "addr": "14356501c",
        "instruction": "mov r14, rcx"
      },
      {
        "addr": "14356501f",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "143565022",
        "instruction": "call sub_140001A00",
        "refs": [
          {
            "addr": "0x140001a00",
            "name": "sub_140001A00"
          }
        ]
      },
      {
        "addr": "143565027",
        "instruction": "cmp al, 2"
      },
      {
        "addr": "143565029",
        "instruction": "jnz short loc_143565037",
        "refs": [
          {
            "addr": "0x143565037",
            "name": "loc_143565037"
          }
        ]
      },
      {
        "addr": "14356502b",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14356502e",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "143565030",
        "instruction": "call sub_140002030",
        "refs": [
          {
            "addr": "0x140002030",
            "name": "sub_140002030"
          }
        ]
      },
      {
        "addr": "143565035",
        "instruction": "jmp short loc_14356505F",
        "refs": [
          {
            "addr": "0x14356505f",
            "name": "loc_14356505F"
          }
        ]
      },
      {
        "addr": "143565037",
        "instruction": "mov rcx, rdi",
        "label": "loc_143565037"
      },
      {
        "addr": "14356503a",
        "instruction": "call sub_140001A00",
        "refs": [
          {
            "addr": "0x140001a00",
            "name": "sub_140001A00"
          }
        ]
      },
      {
        "addr": "14356503f",
        "instruction": "xor r15d, r15d"
      },
      {
        "addr": "143565042",
        "instruction": "cmp al, 1"
      },
      {
        "addr": "143565044",
        "instruction": "jnz short loc_143565067",
        "refs": [
          {
            "addr": "0x143565067",
            "name": "loc_143565067"
          }
        ]
      },
      {
        "addr": "143565046",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "143565049",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "14356504b",
        "instruction": "call sub_140002000",
        "refs": [
          {
            "addr": "0x140002000",
            "name": "sub_140002000"
          }
        ]
      },
      {
        "addr": "143565050",
        "instruction": "test rax, rax"
      },
      {
        "addr": "143565053",
        "instruction": "js short loc_143565067",
        "refs": [
          {
            "addr": "0x143565067",
            "name": "loc_143565067"
          }
        ]
      },
      {
        "addr": "143565055",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "143565058",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "14356505a",
        "instruction": "call sub_140002000",
        "refs": [
          {
            "addr": "0x140002000",
            "name": "sub_140002000"
          }
        ]
      },
      {
        "addr": "14356505f",
        "instruction": "mov rdi, rax",
        "label": "loc_14356505F"
      },
      {
        "addr": "143565062",
        "instruction": "mov r15b, 1"
      },
      {
        "addr": "143565065",
        "instruction": "jmp short $+2",
        "refs": [
          {
            "addr": "0x143565067",
            "name": "loc_143565067"
          }
        ]
      },
      {
        "addr": "143565067",
        "instruction": "mov rcx, rbx",
        "label": "loc_143565067"
      },
      {
        "addr": "14356506a",
        "instruction": "call sub_140001A00",
        "refs": [
          {
            "addr": "0x140001a00",
            "name": "sub_140001A00"
          }
        ]
      },
      {
        "addr": "14356506f",
        "instruction": "cmp al, 2"
      },
      {
        "addr": "143565071",
        "instruction": "jnz short loc_14356507F",
        "refs": [
          {
            "addr": "0x14356507f",
            "name": "loc_14356507F"
          }
        ]
      },
      {
        "addr": "143565073",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "143565076",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "143565078",
        "instruction": "call sub_140002030",
        "refs": [
          {
            "addr": "0x140002030",
            "name": "sub_140002030"
          }
        ]
      },
      {
        "addr": "14356507d",
        "instruction": "jmp short loc_1435650AC",
        "refs": [
          {
            "addr": "0x1435650ac",
            "name": "loc_1435650AC"
          }
        ]
      },
      {
        "addr": "14356507f",
        "instruction": "mov rcx, rbx",
        "label": "loc_14356507F"
      },
      {
        "addr": "143565082",
        "instruction": "call sub_140001A00",
        "refs": [
          {
            "addr": "0x140001a00",
            "name": "sub_140001A00"
          }
        ]
      },
      {
        "addr": "143565087",
        "instruction": "cmp al, 1"
      },
      {
        "addr": "143565089",
        "instruction": "jnz loc_143565231",
        "refs": [
          {
            "addr": "0x143565231",
            "name": "loc_143565231"
          }
        ]
      },
      {
        "addr": "14356508f",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "143565092",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "143565094",
        "instruction": "call sub_140002000",
        "refs": [
          {
            "addr": "0x140002000",
            "name": "sub_140002000"
          }
        ]
      },
      {
        "addr": "143565099",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14356509c",
        "instruction": "js loc_143565231",
        "refs": [
          {
            "addr": "0x143565231",
            "name": "loc_143565231"
          }
        ]
      },
      {
        "addr": "1435650a2",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1435650a5",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "1435650a7",
        "instruction": "call sub_140002000",
        "refs": [
          {
            "addr": "0x140002000",
            "name": "sub_140002000"
          }
        ]
      },
      {
        "addr": "1435650ac",
        "instruction": "mov rbx, rax",
        "label": "loc_1435650AC"
      },
      {
        "addr": "1435650af",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "1435650b2",
        "instruction": "call sub_140003690",
        "refs": [
          {
            "addr": "0x140003690",
            "name": "sub_140003690"
          }
        ]
      },
      {
        "addr": "1435650b7",
        "instruction": "and r15b, al"
      },
      {
        "addr": "1435650ba",
        "instruction": "cmp r15b, 1"
      },
      {
        "addr": "1435650be",
        "instruction": "jnz loc_143565239",
        "refs": [
          {
            "addr": "0x143565239",
            "name": "loc_143565239"
          }
        ]
      },
      {
        "addr": "1435650c4",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1435650c7",
        "instruction": "movaps [rbp+50h+var_60], xmm0"
      },
      {
        "addr": "1435650cb",
        "instruction": "mov [rbp+50h+var_50], 0"
      },
      {
        "addr": "1435650d3",
        "instruction": "mov [rbp+50h+var_48], 0Fh"
      },
      {
        "addr": "1435650db",
        "instruction": "lea rdx, [rbp+50h+Buf2]",
        "label": "loc_1435650DB"
      },
      {
        "addr": "1435650df",
        "instruction": "lea r8, [rbp+50h+var_60]"
      },
      {
        "addr": "1435650e3",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "1435650e6",
        "instruction": "call sub_140001DC0",
        "refs": [
          {
            "addr": "0x140001dc0",
            "name": "sub_140001DC0"
          }
        ]
      },
      {
        "addr": "1435650eb",
        "instruction": "nop"
      },
      {
        "addr": "1435650ec",
        "instruction": "mov rax, [rbp+50h+var_48]"
      },
      {
        "addr": "1435650f0",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1435650f4",
        "instruction": "jb short loc_14356512B",
        "refs": [
          {
            "addr": "0x14356512b",
            "name": "loc_14356512B"
          }
        ]
      },
      {
        "addr": "1435650f6",
        "instruction": "mov rcx, qword ptr [rbp+50h+var_60]"
      },
      {
        "addr": "1435650fa",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1435650fe",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "143565105",
        "instruction": "jb short loc_143565126",
        "refs": [
          {
            "addr": "0x143565126",
            "name": "loc_143565126"
          }
        ]
      },
      {
        "addr": "143565107",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "14356510b",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "14356510f",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "143565112",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "143565116",
        "instruction": "jnb loc_1435652F7",
        "refs": [
          {
            "addr": "0x1435652f7",
            "name": "loc_1435652F7"
          }
        ]
      },
      {
        "addr": "14356511c",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "143565120",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "143565123",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "143565126",
        "instruction": "call sub_1500BAE10",
        "label": "loc_143565126",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14356512b",
        "instruction": "mov rax, [rbp+50h+Size]",
        "label": "loc_14356512B"
      },
      {
        "addr": "14356512f",
        "instruction": "cmp rax, 0A00001h"
      },
      {
        "addr": "143565135",
        "instruction": "setb cl"
      },
      {
        "addr": "143565138",
        "instruction": "test al, 3"
      },
      {
        "addr": "14356513a",
        "instruction": "setz al"
      },
      {
        "addr": "14356513d",
        "instruction": "test cl, al"
      },
      {
        "addr": "14356513f",
        "instruction": "jz loc_143565251",
        "refs": [
          {
            "addr": "0x143565251",
            "name": "loc_143565251"
          }
        ]
      },
      {
        "addr": "143565145",
        "instruction": "lea r14, [rbp+50h+var_60]",
        "label": "loc_143565145"
      },
      {
        "addr": "143565149",
        "instruction": "lea r15, [rbp+50h+Buf2]"
      },
      {
        "addr": "14356514d",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "143565150",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "143565153",
        "instruction": "call sub_141DC6820",
        "refs": [
          {
            "addr": "0x141dc6820",
            "name": "sub_141DC6820"
          }
        ]
      },
      {
        "addr": "143565158",
        "instruction": "nop"
      },
      {
        "addr": "143565159",
        "instruction": "mov r8, [rbp+50h+var_50]"
      },
      {
        "addr": "14356515d",
        "instruction": "cmp r8, 4000000h"
      },
      {
        "addr": "143565164",
        "instruction": "ja loc_143565255",
        "refs": [
          {
            "addr": "0x143565255",
            "name": "loc_143565255"
          }
        ]
      },
      {
        "addr": "14356516a",
        "instruction": "cmp [rbp+50h+var_48], 10h"
      },
      {
        "addr": "14356516f",
        "instruction": "jb short loc_143565175",
        "refs": [
          {
            "addr": "0x143565175",
            "name": "loc_143565175"
          }
        ]
      },
      {
        "addr": "143565171",
        "instruction": "mov r14, qword ptr [rbp+50h+var_60]"
      },
      {
        "addr": "143565175",
        "instruction": "lea r12, [rbp+50h+Buf1]",
        "label": "loc_143565175"
      },
      {
        "addr": "143565179",
        "instruction": "mov rcx, r12"
      },
      {
        "addr": "14356517c",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "14356517f",
        "instruction": "mov r9b, 1"
      },
      {
        "addr": "143565182",
        "instruction": "call sub_141DC6360",
        "refs": [
          {
            "addr": "0x141dc6360",
            "name": "sub_141DC6360"
          }
        ]
      },
      {
        "addr": "143565187",
        "instruction": "nop"
      },
      {
        "addr": "143565188",
        "instruction": "mov r8, [rbp+50h+Size]; Size",
        "label": "loc_143565188",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "14356518c",
        "instruction": "cmp [rbp+50h+var_68], 10h"
      },
      {
        "addr": "143565191",
        "instruction": "jb short loc_143565197",
        "refs": [
          {
            "addr": "0x143565197",
            "name": "loc_143565197"
          }
        ]
      },
      {
        "addr": "143565193",
        "instruction": "mov r15, [rbp+50h+Buf2]"
      },
      {
        "addr": "143565197",
        "instruction": "mov r14, [rbp+50h+Buf1]",
        "label": "loc_143565197"
      },
      {
        "addr": "14356519b",
        "instruction": "mov r13, [rbp+50h+var_88]"
      },
      {
        "addr": "14356519f",
        "instruction": "cmp r13, 10h"
      },
      {
        "addr": "1435651a3",
        "instruction": "cmovnb r12, r14"
      },
      {
        "addr": "1435651a7",
        "instruction": "cmp [rbp+50h+var_90], r8"
      },
      {
        "addr": "1435651ab",
        "instruction": "jnz short loc_1435651F3",
        "refs": [
          {
            "addr": "0x1435651f3",
            "name": "loc_1435651F3"
          }
        ]
      },
      {
        "addr": "1435651ad",
        "instruction": "test r8, r8"
      },
      {
        "addr": "1435651b0",
        "instruction": "jz short loc_1435651C1",
        "refs": [
          {
            "addr": "0x1435651c1",
            "name": "loc_1435651C1"
          }
        ]
      },
      {
        "addr": "1435651b2",
        "instruction": "mov rcx, r12; Buf1",
        "comments": [
          "Buf1"
        ]
      },
      {
        "addr": "1435651b5",
        "instruction": "mov rdx, r15; Buf2",
        "comments": [
          "Buf2"
        ]
      },
      {
        "addr": "1435651b8",
        "instruction": "call memcmp",
        "refs": [
          {
            "addr": "0x1500cbf20",
            "name": "memcmp"
          }
        ]
      },
      {
        "addr": "1435651bd",
        "instruction": "test eax, eax"
      },
      {
        "addr": "1435651bf",
        "instruction": "jnz short loc_1435651F3",
        "refs": [
          {
            "addr": "0x1435651f3",
            "name": "loc_1435651F3"
          }
        ]
      },
      {
        "addr": "1435651c1",
        "instruction": "mov rax, [rbp+50h+var_50]",
        "label": "loc_1435651C1"
      },
      {
        "addr": "1435651c5",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "1435651c8",
        "instruction": "jz loc_1435652D2",
        "refs": [
          {
            "addr": "0x1435652d2",
            "name": "loc_1435652D2"
          }
        ]
      },
      {
        "addr": "1435651ce",
        "instruction": "test rbx, rbx"
      },
      {
        "addr": "1435651d1",
        "instruction": "jz loc_1435652D2",
        "refs": [
          {
            "addr": "0x1435652d2",
            "name": "loc_1435652D2"
          }
        ]
      },
      {
        "addr": "1435651d7",
        "instruction": "cmp rdi, 1001h"
      },
      {
        "addr": "1435651de",
        "instruction": "setnb cl"
      },
      {
        "addr": "1435651e1",
        "instruction": "cmp rbx, 1001h"
      },
      {
        "addr": "1435651e8",
        "instruction": "setnb dl"
      },
      {
        "addr": "1435651eb",
        "instruction": "or dl, cl"
      },
      {
        "addr": "1435651ed",
        "instruction": "jz loc_1435652E3",
        "refs": [
          {
            "addr": "0x1435652e3",
            "name": "loc_1435652E3"
          }
        ]
      },
      {
        "addr": "1435651f3",
        "instruction": "xor esi, esi",
        "label": "loc_1435651F3"
      },
      {
        "addr": "1435651f5",
        "instruction": "cmp r13, 10h",
        "label": "loc_1435651F5"
      },
      {
        "addr": "1435651f9",
        "instruction": "jb short loc_143565257",
        "refs": [
          {
            "addr": "0x143565257",
            "name": "loc_143565257"
          }
        ]
      },
      {
        "addr": "1435651fb",
        "instruction": "lea rdx, [r13+1]"
      },
      {
        "addr": "1435651ff",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "143565206",
        "instruction": "jb short loc_143565227",
        "refs": [
          {
            "addr": "0x143565227",
            "name": "loc_143565227"
          }
        ]
      },
      {
        "addr": "143565208",
        "instruction": "mov rax, [r14-8]"
      },
      {
        "addr": "14356520c",
        "instruction": "add r14, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "143565210",
        "instruction": "sub r14, rax"
      },
      {
        "addr": "143565213",
        "instruction": "cmp r14, 20h ; ' '"
      },
      {
        "addr": "143565217",
        "instruction": "jnb loc_1435652F7",
        "refs": [
          {
            "addr": "0x1435652f7",
            "name": "loc_1435652F7"
          }
        ]
      },
      {
        "addr": "14356521d",
        "instruction": "add r13, 28h ; '('"
      },
      {
        "addr": "143565221",
        "instruction": "mov rdx, r13"
      },
      {
        "addr": "143565224",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "143565227",
        "instruction": "mov rcx, r14",
        "label": "loc_143565227"
      },
      {
        "addr": "14356522a",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14356522f",
        "instruction": "jmp short loc_143565257",
        "refs": [
          {
            "addr": "0x143565257",
            "name": "loc_143565257"
          }
        ]
      },
      {
        "addr": "143565231",
        "instruction": "mov rcx, r14",
        "label": "loc_143565231"
      },
      {
        "addr": "143565234",
        "instruction": "call sub_140003690",
        "refs": [
          {
            "addr": "0x140003690",
            "name": "sub_140003690"
          }
        ]
      },
      {
        "addr": "143565239",
        "instruction": "xor esi, esi",
        "label": "loc_143565239"
      },
      {
        "addr": "14356523b",
        "instruction": "mov eax, esi",
        "label": "loc_14356523B"
      },
      {
        "addr": "14356523d",
        "instruction": "add rsp, 98h"
      },
      {
        "addr": "143565244",
        "instruction": "pop rbx"
      },
      {
        "addr": "143565245",
        "instruction": "pop rdi"
      },
      {
        "addr": "143565246",
        "instruction": "pop rsi"
      },
      {
        "addr": "143565247",
        "instruction": "pop r12"
      },
      {
        "addr": "143565249",
        "instruction": "pop r13"
      },
      {
        "addr": "14356524b",
        "instruction": "pop r14"
      },
      {
        "addr": "14356524d",
        "instruction": "pop r15"
      },
      {
        "addr": "14356524f",
        "instruction": "pop rbp"
      },
      {
        "addr": "143565250",
        "instruction": "retn"
      },
      {
        "addr": "143565251",
        "instruction": "xor esi, esi",
        "label": "loc_143565251"
      },
      {
        "addr": "143565253",
        "instruction": "jmp short loc_143565292",
        "refs": [
          {
            "addr": "0x143565292",
            "name": "loc_143565292"
          }
        ]
      },
      {
        "addr": "143565255",
        "instruction": "xor esi, esi",
        "label": "loc_143565255"
      },
      {
        "addr": "143565257",
        "instruction": "mov rax, [rbp+50h+var_48]",
        "label": "loc_143565257"
      },
      {
        "addr": "14356525b",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "14356525f",
        "instruction": "jb short loc_143565292",
        "refs": [
          {
            "addr": "0x143565292",
            "name": "loc_143565292"
          }
        ]
      },
      {
        "addr": "143565261",
        "instruction": "mov rcx, qword ptr [rbp+50h+var_60]"
      },
      {
        "addr": "143565265",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "143565269",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "143565270",
        "instruction": "jb short loc_14356528D",
        "refs": [
          {
            "addr": "0x14356528d",
            "name": "loc_14356528D"
          }
        ]
      },
      {
        "addr": "143565272",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "143565276",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "14356527a",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "14356527d",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "143565281",
        "instruction": "jnb short loc_1435652F7",
        "refs": [
          {
            "addr": "0x1435652f7",
            "name": "loc_1435652F7"
          }
        ]
      },
      {
        "addr": "143565283",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "143565287",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14356528a",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14356528d",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14356528D",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "143565292",
        "instruction": "mov rax, [rbp+50h+var_68]",
        "label": "loc_143565292"
      },
      {
        "addr": "143565296",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "14356529a",
        "instruction": "jb short loc_14356523B",
        "refs": [
          {
            "addr": "0x14356523b",
            "name": "loc_14356523B"
          }
        ]
      },
      {
        "addr": "14356529c",
        "instruction": "mov rcx, [rbp+50h+Buf2]"
      },
      {
        "addr": "1435652a0",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1435652a4",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1435652ab",
        "instruction": "jb short loc_1435652C8",
        "refs": [
          {
            "addr": "0x1435652c8",
            "name": "loc_1435652C8"
          }
        ]
      },
      {
        "addr": "1435652ad",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "1435652b1",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1435652b5",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "1435652b8",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1435652bc",
        "instruction": "jnb short loc_1435652F7",
        "refs": [
          {
            "addr": "0x1435652f7",
            "name": "loc_1435652F7"
          }
        ]
      },
      {
        "addr": "1435652be",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "1435652c2",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1435652c5",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1435652c8",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1435652C8",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1435652cd",
        "instruction": "jmp loc_14356523B",
        "refs": [
          {
            "addr": "0x14356523b",
            "name": "loc_14356523B"
          }
        ]
      },
      {
        "addr": "1435652d2",
        "instruction": "or rbx, rdi",
        "label": "loc_1435652D2"
      },
      {
        "addr": "1435652d5",
        "instruction": "or rbx, rax"
      },
      {
        "addr": "1435652d8",
        "instruction": "setz al"
      },
      {
        "addr": "1435652db",
        "instruction": "and sil, al"
      },
      {
        "addr": "1435652de",
        "instruction": "jmp loc_1435651F5",
        "refs": [
          {
            "addr": "0x1435651f5",
            "name": "loc_1435651F5"
          }
        ]
      },
      {
        "addr": "1435652e3",
        "instruction": "imul rdi, rbx",
        "label": "loc_1435652E3"
      },
      {
        "addr": "1435652e7",
        "instruction": "shl rdi, 2"
      },
      {
        "addr": "1435652eb",
        "instruction": "cmp rdi, rax"
      },
      {
        "addr": "1435652ee",
        "instruction": "setz sil"
      },
      {
        "addr": "1435652f2",
        "instruction": "jmp loc_1435651F5",
        "refs": [
          {
            "addr": "0x1435651f5",
            "name": "loc_1435651F5"
          }
        ]
      },
      {
        "addr": "1435652f7",
        "instruction": "mov [rsp+0D0h+Reserved], 0; Reserved",
        "label": "loc_1435652F7",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "143565300",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "143565302",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "143565304",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "143565307",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "14356530a",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "143565320",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_143565320"
      },
      {
        "addr": "143565325",
        "instruction": "push rbp"
      },
      {
        "addr": "143565326",
        "instruction": "push r15"
      },
      {
        "addr": "143565328",
        "instruction": "push r14"
      },
      {
        "addr": "14356532a",
        "instruction": "push r13"
      },
      {
        "addr": "14356532c",
        "instruction": "push r12"
      },
      {
        "addr": "14356532e",
        "instruction": "push rsi"
      },
      {
        "addr": "14356532f",
        "instruction": "push rdi"
      },
      {
        "addr": "143565330",
        "instruction": "push rbx"
      },
      {
        "addr": "143565331",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "143565335",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14356533c",
        "instruction": "lea rcx, [rbp+50h+var_60]"
      },
      {
        "addr": "143565340",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "143565345",
        "instruction": "nop"
      },
      {
        "addr": "143565346",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "14356534a",
        "instruction": "pop rbx"
      },
      {
        "addr": "14356534b",
        "instruction": "pop rdi"
      },
      {
        "addr": "14356534c",
        "instruction": "pop rsi"
      },
      {
        "addr": "14356534d",
        "instruction": "pop r12"
      },
      {
        "addr": "14356534f",
        "instruction": "pop r13"
      },
      {
        "addr": "143565351",
        "instruction": "pop r14"
      },
      {
        "addr": "143565353",
        "instruction": "pop r15"
      },
      {
        "addr": "143565355",
        "instruction": "pop rbp"
      },
      {
        "addr": "143565356",
        "instruction": "retn"
      },
      {
        "addr": "143565360",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_143565360"
      },
      {
        "addr": "143565365",
        "instruction": "push rbp"
      },
      {
        "addr": "143565366",
        "instruction": "push r15"
      },
      {
        "addr": "143565368",
        "instruction": "push r14"
      },
      {
        "addr": "14356536a",
        "instruction": "push r13"
      },
      {
        "addr": "14356536c",
        "instruction": "push r12"
      },
      {
        "addr": "14356536e",
        "instruction": "push rsi"
      },
      {
        "addr": "14356536f",
        "instruction": "push rdi"
      },
      {
        "addr": "143565370",
        "instruction": "push rbx"
      },
      {
        "addr": "143565371",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "143565375",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14356537c",
        "instruction": "lea rcx, [rbp+50h+Buf2]"
      },
      {
        "addr": "143565380",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "143565385",
        "instruction": "nop"
      },
      {
        "addr": "143565386",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "14356538a",
        "instruction": "pop rbx"
      },
      {
        "addr": "14356538b",
        "instruction": "pop rdi"
      },
      {
        "addr": "14356538c",
        "instruction": "pop rsi"
      },
      {
        "addr": "14356538d",
        "instruction": "pop r12"
      },
      {
        "addr": "14356538f",
        "instruction": "pop r13"
      },
      {
        "addr": "143565391",
        "instruction": "pop r14"
      },
      {
        "addr": "143565393",
        "instruction": "pop r15"
      },
      {
        "addr": "143565395",
        "instruction": "pop rbp"
      },
      {
        "addr": "143565396",
        "instruction": "retn"
      },
      {
        "addr": "1435653a0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1435653A0"
      },
      {
        "addr": "1435653a5",
        "instruction": "push rbp"
      },
      {
        "addr": "1435653a6",
        "instruction": "push r15"
      },
      {
        "addr": "1435653a8",
        "instruction": "push r14"
      },
      {
        "addr": "1435653aa",
        "instruction": "push r13"
      },
      {
        "addr": "1435653ac",
        "instruction": "push r12"
      },
      {
        "addr": "1435653ae",
        "instruction": "push rsi"
      },
      {
        "addr": "1435653af",
        "instruction": "push rdi"
      },
      {
        "addr": "1435653b0",
        "instruction": "push rbx"
      },
      {
        "addr": "1435653b1",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "1435653b5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1435653bc",
        "instruction": "lea rcx, [rbp+50h+var_60]"
      },
      {
        "addr": "1435653c0",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1435653c5",
        "instruction": "nop"
      },
      {
        "addr": "1435653c6",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "1435653ca",
        "instruction": "pop rbx"
      },
      {
        "addr": "1435653cb",
        "instruction": "pop rdi"
      },
      {
        "addr": "1435653cc",
        "instruction": "pop rsi"
      },
      {
        "addr": "1435653cd",
        "instruction": "pop r12"
      },
      {
        "addr": "1435653cf",
        "instruction": "pop r13"
      },
      {
        "addr": "1435653d1",
        "instruction": "pop r14"
      },
      {
        "addr": "1435653d3",
        "instruction": "pop r15"
      },
      {
        "addr": "1435653d5",
        "instruction": "pop rbp"
      },
      {
        "addr": "1435653d6",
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
        "name": "Buf1",
        "offset": "0x30",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_90",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Buf2",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Size",
        "offset": "0x60",
        "size": "0x8",
        "type": "size_t"
      },
      {
        "name": "var_68",
        "offset": "0x68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x70",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0x88",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xd8",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xe8",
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
        "type": "unsigned __int64"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "unsigned int"
      }
    ]
  },
  "instruction_count": 298,
  "total_instructions": null,
  "cursor": {
    "done": true
  }
}
```
