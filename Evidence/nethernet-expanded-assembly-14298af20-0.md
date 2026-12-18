# NetherNet assembly 0x14298AF20 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x14298AF20",
  "asm": {
    "name": "sub_14298AF20",
    "start_ea": "0x14298af20",
    "segment": ".text",
    "lines": [
      {
        "addr": "14298af20",
        "instruction": "push rbp",
        "label": "sub_14298AF20"
      },
      {
        "addr": "14298af21",
        "instruction": "push r15"
      },
      {
        "addr": "14298af23",
        "instruction": "push r14"
      },
      {
        "addr": "14298af25",
        "instruction": "push r13"
      },
      {
        "addr": "14298af27",
        "instruction": "push r12"
      },
      {
        "addr": "14298af29",
        "instruction": "push rsi"
      },
      {
        "addr": "14298af2a",
        "instruction": "push rdi"
      },
      {
        "addr": "14298af2b",
        "instruction": "push rbx"
      },
      {
        "addr": "14298af2c",
        "instruction": "sub rsp, 0A8h"
      },
      {
        "addr": "14298af33",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14298af3b",
        "instruction": "mov [rbp+60h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14298af43",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14298af46",
        "instruction": "mov rcx, [rcx+0E8h]"
      },
      {
        "addr": "14298af4d",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298af50",
        "instruction": "jz loc_14298B24C",
        "refs": [
          {
            "addr": "0x14298b24c",
            "name": "loc_14298B24C"
          }
        ]
      },
      {
        "addr": "14298af56",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298af59",
        "instruction": "mov rax, [rax+70h]"
      },
      {
        "addr": "14298af5d",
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
        "addr": "14298af63",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "14298af66",
        "instruction": "jnz loc_14298B24C",
        "refs": [
          {
            "addr": "0x14298b24c",
            "name": "loc_14298B24C"
          }
        ]
      },
      {
        "addr": "14298af6c",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14298af6f",
        "instruction": "movups [rbp+60h+var_78], xmm0"
      },
      {
        "addr": "14298af73",
        "instruction": "movups [rbp+60h+var_88], xmm0"
      },
      {
        "addr": "14298af77",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "14298af7e",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298af81",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298af85",
        "instruction": "mov edx, 10h"
      },
      {
        "addr": "14298af8a",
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
        "addr": "14298af90",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298af93",
        "instruction": "jz loc_14298B260",
        "refs": [
          {
            "addr": "0x14298b260",
            "name": "loc_14298B260"
          }
        ]
      },
      {
        "addr": "14298af99",
        "instruction": "mov qword ptr [rax+8], 0",
        "label": "loc_14298AF99"
      },
      {
        "addr": "14298afa1",
        "instruction": "mov [rbp+60h+var_90], rax"
      },
      {
        "addr": "14298afa5",
        "instruction": "lea r14, [rbp+60h+var_90]"
      },
      {
        "addr": "14298afa9",
        "instruction": "mov [rax], r14"
      },
      {
        "addr": "14298afac",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "14298afb3",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298afb6",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14298afba",
        "instruction": "mov edx, 10h",
        "label": "loc_14298AFBA"
      },
      {
        "addr": "14298afbf",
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
        "addr": "14298afc5",
        "instruction": "nop"
      },
      {
        "addr": "14298afc6",
        "instruction": "mov rbx, rax"
      },
      {
        "addr": "14298afc9",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298afcc",
        "instruction": "jz loc_14298B275",
        "refs": [
          {
            "addr": "0x14298b275",
            "name": "loc_14298B275"
          }
        ]
      },
      {
        "addr": "14298afd2",
        "instruction": "lea rdi, [rsi+0B8h]",
        "label": "loc_14298AFD2"
      },
      {
        "addr": "14298afd9",
        "instruction": "mov qword ptr [rbx+8], 0"
      },
      {
        "addr": "14298afe1",
        "instruction": "lea r12, [rbp+60h+var_68]"
      },
      {
        "addr": "14298afe5",
        "instruction": "mov [rbx], r12"
      },
      {
        "addr": "14298afe8",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298afeb",
        "instruction": "mov [rbp+60h+var_68], rax"
      },
      {
        "addr": "14298afef",
        "instruction": "mov [rdi], rbx"
      },
      {
        "addr": "14298aff2",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298aff5",
        "instruction": "jz short loc_14298B002",
        "refs": [
          {
            "addr": "0x14298b002",
            "name": "loc_14298B002"
          }
        ]
      },
      {
        "addr": "14298aff7",
        "instruction": "mov [rax], r12"
      },
      {
        "addr": "14298affa",
        "instruction": "mov rbx, [rdi]"
      },
      {
        "addr": "14298affd",
        "instruction": "test rbx, rbx"
      },
      {
        "addr": "14298b000",
        "instruction": "jz short loc_14298B005",
        "refs": [
          {
            "addr": "0x14298b005",
            "name": "loc_14298B005"
          }
        ]
      },
      {
        "addr": "14298b002",
        "instruction": "mov [rbx], rdi",
        "label": "loc_14298B002"
      },
      {
        "addr": "14298b005",
        "instruction": "mov rax, [rsi+0C0h]",
        "label": "loc_14298B005"
      },
      {
        "addr": "14298b00c",
        "instruction": "mov [rbp+60h+var_60], rax"
      },
      {
        "addr": "14298b010",
        "instruction": "movups xmm0, xmmword ptr [rsi+0C8h]"
      },
      {
        "addr": "14298b017",
        "instruction": "movups [rbp+60h+var_58], xmm0"
      },
      {
        "addr": "14298b01b",
        "instruction": "mov rax, [rsi+0D8h]"
      },
      {
        "addr": "14298b022",
        "instruction": "mov [rbp+60h+var_48], rax"
      },
      {
        "addr": "14298b026",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14298b029",
        "instruction": "movups xmmword ptr [rsi+0D0h], xmm0"
      },
      {
        "addr": "14298b030",
        "instruction": "movups xmmword ptr [rsi+0C0h], xmm0"
      },
      {
        "addr": "14298b037",
        "instruction": "cmp rdi, r14"
      },
      {
        "addr": "14298b03a",
        "instruction": "jz short loc_14298B095",
        "refs": [
          {
            "addr": "0x14298b095",
            "name": "loc_14298B095"
          }
        ]
      },
      {
        "addr": "14298b03c",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298b03f",
        "instruction": "call sub_1429AD9A0",
        "refs": [
          {
            "addr": "0x1429ad9a0",
            "name": "sub_1429AD9A0"
          }
        ]
      },
      {
        "addr": "14298b044",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298b047",
        "instruction": "mov rcx, [rbp+60h+var_90]"
      },
      {
        "addr": "14298b04b",
        "instruction": "mov [rdi], rcx"
      },
      {
        "addr": "14298b04e",
        "instruction": "mov [rbp+60h+var_90], rax"
      },
      {
        "addr": "14298b052",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298b055",
        "instruction": "jz short loc_14298B05E",
        "refs": [
          {
            "addr": "0x14298b05e",
            "name": "loc_14298B05E"
          }
        ]
      },
      {
        "addr": "14298b057",
        "instruction": "mov [rcx], rdi"
      },
      {
        "addr": "14298b05a",
        "instruction": "mov rax, [rbp+60h+var_90]"
      },
      {
        "addr": "14298b05e",
        "instruction": "lea rcx, [rbp+60h+var_88]",
        "label": "loc_14298B05E"
      },
      {
        "addr": "14298b062",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14298b065",
        "instruction": "jz short loc_14298B06A",
        "refs": [
          {
            "addr": "0x14298b06a",
            "name": "loc_14298B06A"
          }
        ]
      },
      {
        "addr": "14298b067",
        "instruction": "mov [rax], r14"
      },
      {
        "addr": "14298b06a",
        "instruction": "mov rax, qword ptr [rbp+60h+var_88]",
        "label": "loc_14298B06A"
      },
      {
        "addr": "14298b06e",
        "instruction": "mov [rsi+0C0h], rax"
      },
      {
        "addr": "14298b075",
        "instruction": "movups xmm0, [rbp+60h+var_88+8]"
      },
      {
        "addr": "14298b079",
        "instruction": "movups xmmword ptr [rsi+0C8h], xmm0"
      },
      {
        "addr": "14298b080",
        "instruction": "mov rax, qword ptr [rbp+60h+var_78+8]"
      },
      {
        "addr": "14298b084",
        "instruction": "mov [rsi+0D8h], rax"
      },
      {
        "addr": "14298b08b",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14298b08e",
        "instruction": "movups xmmword ptr [rcx+10h], xmm0"
      },
      {
        "addr": "14298b092",
        "instruction": "movups xmmword ptr [rcx], xmm0"
      },
      {
        "addr": "14298b095",
        "instruction": "lea rbx, [rbp+60h+var_90]",
        "label": "loc_14298B095"
      },
      {
        "addr": "14298b099",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "14298b09c",
        "instruction": "call sub_1429AD9A0",
        "refs": [
          {
            "addr": "0x1429ad9a0",
            "name": "sub_1429AD9A0"
          }
        ]
      },
      {
        "addr": "14298b0a1",
        "instruction": "mov rcx, [rbp+60h+var_90]"
      },
      {
        "addr": "14298b0a5",
        "instruction": "mov [rbp+60h+var_90], 0"
      },
      {
        "addr": "14298b0ad",
        "instruction": "mov edx, 10h"
      },
      {
        "addr": "14298b0b2",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14298b0b7",
        "instruction": "lea r14, [rbp+60h+var_B8]"
      },
      {
        "addr": "14298b0bb",
        "instruction": "xor r13d, r13d"
      },
      {
        "addr": "14298b0be",
        "instruction": "cmp [rbp+60h+var_48], 0"
      },
      {
        "addr": "14298b0c3",
        "instruction": "jz loc_14298B1CE",
        "refs": [
          {
            "addr": "0x14298b1ce",
            "name": "loc_14298B1CE"
          }
        ]
      },
      {
        "addr": "14298b0c9",
        "instruction": "nop dword ptr [rax+00000000h]"
      },
      {
        "addr": "14298b0d0",
        "instruction": "call sub_14007BE10",
        "label": "loc_14298B0D0",
        "refs": [
          {
            "addr": "0x14007be10",
            "name": "sub_14007BE10"
          }
        ]
      },
      {
        "addr": "14298b0d5",
        "instruction": "nop"
      },
      {
        "addr": "14298b0d6",
        "instruction": "mov r15, rax"
      },
      {
        "addr": "14298b0d9",
        "instruction": "mov rcx, [rsi+0E8h]"
      },
      {
        "addr": "14298b0e0",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14298b0e3",
        "instruction": "mov rax, [rax+0A8h]"
      },
      {
        "addr": "14298b0ea",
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
        "addr": "14298b0f0",
        "instruction": "nop"
      },
      {
        "addr": "14298b0f1",
        "instruction": "mov rcx, [rbp+60h+var_60]"
      },
      {
        "addr": "14298b0f5",
        "instruction": "mov rdx, qword ptr [rbp+60h+var_58]"
      },
      {
        "addr": "14298b0f9",
        "instruction": "dec rdx"
      },
      {
        "addr": "14298b0fc",
        "instruction": "and rdx, qword ptr [rbp+60h+var_58+8]"
      },
      {
        "addr": "14298b100",
        "instruction": "mov rdx, [rcx+rdx*8]"
      },
      {
        "addr": "14298b104",
        "instruction": "mov rcx, [rdx+10h]"
      },
      {
        "addr": "14298b108",
        "instruction": "add rax, rcx"
      },
      {
        "addr": "14298b10b",
        "instruction": "cmp r15, rax"
      },
      {
        "addr": "14298b10e",
        "instruction": "jb short loc_14298B18E",
        "refs": [
          {
            "addr": "0x14298b18e",
            "name": "loc_14298B18E"
          }
        ]
      },
      {
        "addr": "14298b110",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "14298b113",
        "instruction": "call sub_14007B630",
        "refs": [
          {
            "addr": "0x14007b630",
            "name": "sub_14007B630"
          }
        ]
      },
      {
        "addr": "14298b118",
        "instruction": "mov rax, [rbp+60h+var_60]"
      },
      {
        "addr": "14298b11c",
        "instruction": "mov rcx, qword ptr [rbp+60h+var_58]"
      },
      {
        "addr": "14298b120",
        "instruction": "dec rcx"
      },
      {
        "addr": "14298b123",
        "instruction": "and rcx, qword ptr [rbp+60h+var_58+8]"
      },
      {
        "addr": "14298b127",
        "instruction": "mov rcx, [rax+rcx*8]"
      },
      {
        "addr": "14298b12b",
        "instruction": "call sub_14007B7D0",
        "refs": [
          {
            "addr": "0x14007b7d0",
            "name": "sub_14007B7D0"
          }
        ]
      },
      {
        "addr": "14298b130",
        "instruction": "mov rax, qword ptr [rbp+60h+var_58+8]"
      },
      {
        "addr": "14298b134",
        "instruction": "inc rax"
      },
      {
        "addr": "14298b137",
        "instruction": "dec [rbp+60h+var_48]"
      },
      {
        "addr": "14298b13b",
        "instruction": "cmovz rax, r13"
      },
      {
        "addr": "14298b13f",
        "instruction": "mov qword ptr [rbp+60h+var_58+8], rax"
      },
      {
        "addr": "14298b143",
        "instruction": "mov r15, [rsi+0E8h]"
      },
      {
        "addr": "14298b14a",
        "instruction": "mov rcx, rbx",
        "label": "loc_14298B14A"
      },
      {
        "addr": "14298b14d",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "14298b150",
        "instruction": "call sub_14007B600",
        "refs": [
          {
            "addr": "0x14007b600",
            "name": "sub_14007B600"
          }
        ]
      },
      {
        "addr": "14298b155",
        "instruction": "nop"
      },
      {
        "addr": "14298b156",
        "instruction": "mov byte ptr [rbp+60h+var_78], 1"
      },
      {
        "addr": "14298b15a",
        "instruction": "mov rax, [r15]"
      },
      {
        "addr": "14298b15d",
        "instruction": "mov rax, [rax+0B8h]"
      },
      {
        "addr": "14298b164",
        "instruction": "mov rcx, r15",
        "label": "loc_14298B164"
      },
      {
        "addr": "14298b167",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "14298b16a",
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
        "addr": "14298b170",
        "instruction": "nop"
      },
      {
        "addr": "14298b171",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "14298b174",
        "instruction": "call sub_14007B7D0",
        "refs": [
          {
            "addr": "0x14007b7d0",
            "name": "sub_14007B7D0"
          }
        ]
      },
      {
        "addr": "14298b179",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "14298b17c",
        "instruction": "call sub_14007B7D0",
        "refs": [
          {
            "addr": "0x14007b7d0",
            "name": "sub_14007B7D0"
          }
        ]
      },
      {
        "addr": "14298b181",
        "instruction": "cmp [rbp+60h+var_48], 0"
      },
      {
        "addr": "14298b186",
        "instruction": "jnz loc_14298B0D0",
        "refs": [
          {
            "addr": "0x14298b0d0",
            "name": "loc_14298B0D0"
          }
        ]
      },
      {
        "addr": "14298b18c",
        "instruction": "jmp short loc_14298B1CE",
        "refs": [
          {
            "addr": "0x14298b1ce",
            "name": "loc_14298B1CE"
          }
        ]
      },
      {
        "addr": "14298b18e",
        "instruction": "mov [rbp+60h+var_B8], ecx",
        "label": "loc_14298B18E"
      },
      {
        "addr": "14298b191",
        "instruction": "mov [rbp+60h+var_90], 1"
      },
      {
        "addr": "14298b199",
        "instruction": "mov qword ptr [rbp+60h+var_88], r14"
      },
      {
        "addr": "14298b19d",
        "instruction": "lea rax, aSendQueueIsFul; \"Send queue is full, will retry sending \"...",
        "refs": [
          {
            "addr": "0x1507dddb2",
            "name": "aSendQueueIsFul",
            "string": "Send queue is full, will retry sending packet of size {}"
          }
        ]
      },
      {
        "addr": "14298b1a4",
        "instruction": "mov [rbp+60h+var_A0], rax"
      },
      {
        "addr": "14298b1a8",
        "instruction": "mov [rbp+60h+var_98], 38h ; '8'"
      },
      {
        "addr": "14298b1b0",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "14298b1b3",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "14298b1b7",
        "instruction": "lea r8, [rbp+60h+var_A0]",
        "label": "loc_14298B1B7"
      },
      {
        "addr": "14298b1bb",
        "instruction": "lea r9, [rbp+60h+var_90]"
      },
      {
        "addr": "14298b1bf",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14298b1c2",
        "instruction": "mov edx, 3"
      },
      {
        "addr": "14298b1c7",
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
        "addr": "14298b1cd",
        "instruction": "nop"
      },
      {
        "addr": "14298b1ce",
        "instruction": "cmp rdi, r12",
        "label": "loc_14298B1CE"
      },
      {
        "addr": "14298b1d1",
        "instruction": "jz short loc_14298B22C",
        "refs": [
          {
            "addr": "0x14298b22c",
            "name": "loc_14298B22C"
          }
        ]
      },
      {
        "addr": "14298b1d3",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "14298b1d6",
        "instruction": "call sub_1429AD9A0",
        "refs": [
          {
            "addr": "0x1429ad9a0",
            "name": "sub_1429AD9A0"
          }
        ]
      },
      {
        "addr": "14298b1db",
        "instruction": "mov rax, [rdi]"
      },
      {
        "addr": "14298b1de",
        "instruction": "mov rcx, [rbp+60h+var_68]"
      },
      {
        "addr": "14298b1e2",
        "instruction": "mov [rdi], rcx"
      },
      {
        "addr": "14298b1e5",
        "instruction": "mov [rbp+60h+var_68], rax"
      },
      {
        "addr": "14298b1e9",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14298b1ec",
        "instruction": "jz short loc_14298B1F5",
        "refs": [
          {
            "addr": "0x14298b1f5",
            "name": "loc_14298B1F5"
          }
        ]
      },
      {
        "addr": "14298b1ee",
        "instruction": "mov [rcx], rdi"
      },
      {
        "addr": "14298b1f1",
        "instruction": "mov rax, [rbp+60h+var_68]"
      },
      {
        "addr": "14298b1f5",
        "instruction": "test rax, rax",
        "label": "loc_14298B1F5"
      },
      {
        "addr": "14298b1f8",
        "instruction": "jz short loc_14298B1FD",
        "refs": [
          {
            "addr": "0x14298b1fd",
            "name": "loc_14298B1FD"
          }
        ]
      },
      {
        "addr": "14298b1fa",
        "instruction": "mov [rax], r12"
      },
      {
        "addr": "14298b1fd",
        "instruction": "mov rax, [rbp+60h+var_60]",
        "label": "loc_14298B1FD"
      },
      {
        "addr": "14298b201",
        "instruction": "mov [rsi+0C0h], rax"
      },
      {
        "addr": "14298b208",
        "instruction": "movups xmm0, [rbp+60h+var_58]"
      },
      {
        "addr": "14298b20c",
        "instruction": "movups xmmword ptr [rsi+0C8h], xmm0"
      },
      {
        "addr": "14298b213",
        "instruction": "mov rax, [rbp+60h+var_48]"
      },
      {
        "addr": "14298b217",
        "instruction": "mov [rsi+0D8h], rax"
      },
      {
        "addr": "14298b21e",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14298b221",
        "instruction": "lea rax, [rbp+60h+var_60]"
      },
      {
        "addr": "14298b225",
        "instruction": "movups xmmword ptr [rax+10h], xmm0"
      },
      {
        "addr": "14298b229",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "14298b22c",
        "instruction": "lea rcx, [rbp+60h+var_68]",
        "label": "loc_14298B22C"
      },
      {
        "addr": "14298b230",
        "instruction": "call sub_1429AD9A0",
        "refs": [
          {
            "addr": "0x1429ad9a0",
            "name": "sub_1429AD9A0"
          }
        ]
      },
      {
        "addr": "14298b235",
        "instruction": "mov rcx, [rbp+60h+var_68]"
      },
      {
        "addr": "14298b239",
        "instruction": "mov [rbp+60h+var_68], 0"
      },
      {
        "addr": "14298b241",
        "instruction": "mov edx, 10h"
      },
      {
        "addr": "14298b246",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14298b24b",
        "instruction": "nop"
      },
      {
        "addr": "14298b24c",
        "instruction": "add rsp, 0A8h",
        "label": "loc_14298B24C"
      },
      {
        "addr": "14298b253",
        "instruction": "pop rbx"
      },
      {
        "addr": "14298b254",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298b255",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298b256",
        "instruction": "pop r12"
      },
      {
        "addr": "14298b258",
        "instruction": "pop r13"
      },
      {
        "addr": "14298b25a",
        "instruction": "pop r14"
      },
      {
        "addr": "14298b25c",
        "instruction": "pop r15"
      },
      {
        "addr": "14298b25e",
        "instruction": "pop rbp"
      },
      {
        "addr": "14298b25f",
        "instruction": "retn"
      },
      {
        "addr": "14298b260",
        "instruction": "mov ecx, 10h",
        "label": "loc_14298B260"
      },
      {
        "addr": "14298b265",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "14298b268",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14298b26d",
        "instruction": "mov rax, rdi"
      },
      {
        "addr": "14298b270",
        "instruction": "jmp loc_14298AF99",
        "refs": [
          {
            "addr": "0x14298af99",
            "name": "loc_14298AF99"
          }
        ]
      },
      {
        "addr": "14298b275",
        "instruction": "mov ecx, 10h",
        "label": "loc_14298B275"
      },
      {
        "addr": "14298b27a",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14298b27f",
        "instruction": "nop"
      },
      {
        "addr": "14298b280",
        "instruction": "jmp loc_14298AFD2",
        "label": "loc_14298B280",
        "refs": [
          {
            "addr": "0x14298afd2",
            "name": "loc_14298AFD2"
          }
        ]
      },
      {
        "addr": "14298b290",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14298B290"
      },
      {
        "addr": "14298b295",
        "instruction": "push rbp"
      },
      {
        "addr": "14298b296",
        "instruction": "push r15"
      },
      {
        "addr": "14298b298",
        "instruction": "push r14"
      },
      {
        "addr": "14298b29a",
        "instruction": "push r13"
      },
      {
        "addr": "14298b29c",
        "instruction": "push r12"
      },
      {
        "addr": "14298b29e",
        "instruction": "push rsi"
      },
      {
        "addr": "14298b29f",
        "instruction": "push rdi"
      },
      {
        "addr": "14298b2a0",
        "instruction": "push rbx"
      },
      {
        "addr": "14298b2a1",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "14298b2a5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14298b2ac",
        "instruction": "lea rcx, [rbp+60h+var_90]"
      },
      {
        "addr": "14298b2b0",
        "instruction": "call sub_14298ACA0",
        "refs": [
          {
            "addr": "0x14298aca0",
            "name": "sub_14298ACA0"
          }
        ]
      },
      {
        "addr": "14298b2b5",
        "instruction": "nop"
      },
      {
        "addr": "14298b2b6",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "14298b2ba",
        "instruction": "pop rbx"
      },
      {
        "addr": "14298b2bb",
        "instruction": "pop rdi"
      },
      {
        "addr": "14298b2bc",
        "instruction": "pop rsi"
      },
      {
        "addr": "14298b2bd",
        "instruction": "pop r12"
      },
      {
        "addr": "14298b2bf",
        "instruction": "pop r13"
      },
      {
        "addr": "14298b2c1",
        "instruction": "pop r14"
      },
      {
        "addr": "14298b2c3",
        "instruction": "pop r15"
      },
      {
        "addr": "14298b2c5",
        "instruction": "pop rbp"
      }
    ],
    "stack_frame": [
      {
        "name": "var_B8",
        "offset": "0x28",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x58",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_78",
        "offset": "0x68",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_68",
        "offset": "0x78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x88",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_48",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xe0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xe8",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "void",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 313,
  "cursor": {
    "next": 240
  }
}
```
