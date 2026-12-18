# NetherNet assembly 0x142965E70 offset 720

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
        "addr": "142966bf8",
        "instruction": "movups xmmword ptr [r12+30h], xmm1"
      },
      {
        "addr": "142966bfe",
        "instruction": "movups xmmword ptr [r12+20h], xmm0"
      },
      {
        "addr": "142966c04",
        "instruction": "mov [rbp+1C0h+var_190], 0"
      },
      {
        "addr": "142966c0c",
        "instruction": "mov [rbp+1C0h+var_188], 0Fh"
      },
      {
        "addr": "142966c14",
        "instruction": "mov byte ptr [rbp+1C0h+var_1A0], 0"
      },
      {
        "addr": "142966c18",
        "instruction": "movups xmm0, xmmword ptr [r13+0]"
      },
      {
        "addr": "142966c1d",
        "instruction": "movups xmm1, xmmword ptr [r13+10h]"
      },
      {
        "addr": "142966c22",
        "instruction": "movups xmmword ptr [r12+50h], xmm1"
      },
      {
        "addr": "142966c28",
        "instruction": "movups xmmword ptr [r12+40h], xmm0"
      },
      {
        "addr": "142966c2e",
        "instruction": "mov [rbp+1C0h+var_170], 0"
      },
      {
        "addr": "142966c36",
        "instruction": "mov [rbp+1C0h+var_168], 0Fh"
      },
      {
        "addr": "142966c3e",
        "instruction": "mov byte ptr [rbp+1C0h+var_180], 0"
      },
      {
        "addr": "142966c42",
        "instruction": "movdqu xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "142966c46",
        "instruction": "movdqu xmm1, xmmword ptr [rax+10h]"
      },
      {
        "addr": "142966c4b",
        "instruction": "movdqu xmmword ptr [r12+70h], xmm1"
      },
      {
        "addr": "142966c52",
        "instruction": "movdqu xmmword ptr [r12+60h], xmm0"
      },
      {
        "addr": "142966c59",
        "instruction": "mov [rbp+1C0h+var_150], 0"
      },
      {
        "addr": "142966c61",
        "instruction": "mov [rbp+1C0h+var_148], 0Fh"
      },
      {
        "addr": "142966c69",
        "instruction": "mov byte ptr [rbp+1C0h+var_160], 0"
      },
      {
        "addr": "142966c6d",
        "instruction": "mov byte ptr [r12+80h], 1"
      },
      {
        "addr": "142966c76",
        "instruction": "jmp short loc_142966C81",
        "refs": [
          {
            "addr": "0x142966c81",
            "name": "loc_142966C81"
          }
        ]
      },
      {
        "addr": "142966c78",
        "instruction": "mov byte ptr [r12+80h], 0",
        "label": "loc_142966C78"
      },
      {
        "addr": "142966c81",
        "instruction": "mov rcx, rbp",
        "label": "loc_142966C81"
      },
      {
        "addr": "142966c84",
        "instruction": "call sub_140923AA0",
        "refs": [
          {
            "addr": "0x140923aa0",
            "name": "sub_140923AA0"
          }
        ]
      },
      {
        "addr": "142966c89",
        "instruction": "mov rax, r12"
      },
      {
        "addr": "142966c8c",
        "instruction": "add rsp, 208h"
      },
      {
        "addr": "142966c93",
        "instruction": "pop rbx"
      },
      {
        "addr": "142966c94",
        "instruction": "pop rdi"
      },
      {
        "addr": "142966c95",
        "instruction": "pop rsi"
      },
      {
        "addr": "142966c96",
        "instruction": "pop r12"
      },
      {
        "addr": "142966c98",
        "instruction": "pop r13"
      },
      {
        "addr": "142966c9a",
        "instruction": "pop r14"
      },
      {
        "addr": "142966c9c",
        "instruction": "pop r15"
      },
      {
        "addr": "142966c9e",
        "instruction": "pop rbp"
      },
      {
        "addr": "142966c9f",
        "instruction": "retn"
      },
      {
        "addr": "142966ca0",
        "instruction": "call sub_142965470",
        "label": "loc_142966CA0",
        "refs": [
          {
            "addr": "0x142965470",
            "name": "sub_142965470"
          }
        ]
      },
      {
        "addr": "142966ca5",
        "instruction": "nop"
      },
      {
        "addr": "142966ca6",
        "instruction": "test al, al"
      },
      {
        "addr": "142966ca8",
        "instruction": "jnz short loc_142966CDD",
        "refs": [
          {
            "addr": "0x142966cdd",
            "name": "loc_142966CDD"
          }
        ]
      },
      {
        "addr": "142966caa",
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
        "addr": "142966cb1",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rax"
      },
      {
        "addr": "142966cb8",
        "instruction": "mov dword ptr [rbp+1C0h+var_80+8], 812h"
      },
      {
        "addr": "142966cc2",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "142966cc9",
        "instruction": "lea r8, aIdentityRemote; \"[Identity] Remote SDP has no a=fingerpr\"...",
        "refs": [
          {
            "addr": "0x15086ec43",
            "name": "aIdentityRemote",
            "string": "[Identity] Remote SDP has no a=fingerprint lines; rejecting identity assertion"
          }
        ]
      },
      {
        "addr": "142966cd0",
        "instruction": "lea rdx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "142966cd7",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "142966cdc",
        "instruction": "nop"
      },
      {
        "addr": "142966cdd",
        "instruction": "mov byte ptr [r12+80h], 0",
        "label": "loc_142966CDD"
      },
      {
        "addr": "142966ce6",
        "instruction": "mov rax, [rbp+1C0h+Block+8]"
      },
      {
        "addr": "142966ced",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142966cf1",
        "instruction": "jb short loc_142966C81",
        "refs": [
          {
            "addr": "0x142966c81",
            "name": "loc_142966C81"
          }
        ]
      },
      {
        "addr": "142966cf3",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966cfa",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142966cfe",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142966d05",
        "instruction": "jb short loc_142966D26",
        "refs": [
          {
            "addr": "0x142966d26",
            "name": "loc_142966D26"
          }
        ]
      },
      {
        "addr": "142966d07",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142966d0b",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142966d0f",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142966d12",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142966d16",
        "instruction": "jnb loc_14296726A",
        "refs": [
          {
            "addr": "0x14296726a",
            "name": "loc_14296726A"
          }
        ]
      },
      {
        "addr": "142966d1c",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142966d20",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142966d23",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142966d26",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142966D26",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142966d2b",
        "instruction": "jmp loc_142966C81",
        "refs": [
          {
            "addr": "0x142966c81",
            "name": "loc_142966C81"
          }
        ]
      },
      {
        "addr": "142966d30",
        "instruction": "cmp rdi, 6000000h",
        "label": "loc_142966D30"
      },
      {
        "addr": "142966d37",
        "instruction": "jb short loc_142966D91",
        "refs": [
          {
            "addr": "0x142966d91",
            "name": "loc_142966D91"
          }
        ]
      },
      {
        "addr": "142966d39",
        "instruction": "mov [rsp+240h+Reserved], rdi",
        "label": "loc_142966D39"
      },
      {
        "addr": "142966d3e",
        "instruction": "mov [rsp+240h+var_218], 8000000h"
      },
      {
        "addr": "142966d47",
        "instruction": "lea r9, aJsonDocumentIs; \"JSON document is approaching the maximu\"...",
        "refs": [
          {
            "addr": "0x150b70474",
            "name": "aJsonDocumentIs",
            "string": "JSON document is approaching the maximum allowed size: %zu bytes loaded, %zu bytes maximum. Consider reducing or splitting the document where possible, or raise this issue if further increases in size are expected."
          }
        ]
      },
      {
        "addr": "142966d4e",
        "instruction": "mov cl, 1"
      },
      {
        "addr": "142966d50",
        "instruction": "mov edx, 2"
      },
      {
        "addr": "142966d55",
        "instruction": "mov r8d, 11h"
      },
      {
        "addr": "142966d5b",
        "instruction": "call sub_1425C1C80",
        "refs": [
          {
            "addr": "0x1425c1c80",
            "name": "sub_1425C1C80"
          }
        ]
      },
      {
        "addr": "142966d60",
        "instruction": "nop"
      },
      {
        "addr": "142966d61",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rsi"
      },
      {
        "addr": "142966d68",
        "instruction": "mov qword ptr [rbp+1C0h+var_80+8], rsi"
      },
      {
        "addr": "142966d6f",
        "instruction": "lea rax, [rsi+rdi]"
      },
      {
        "addr": "142966d73",
        "instruction": "mov [rbp+1C0h+var_70], rax"
      },
      {
        "addr": "142966d7a",
        "instruction": "mov qword ptr [rbp+1C0h+var_68], rdi"
      },
      {
        "addr": "142966d81",
        "instruction": "lea rcx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "142966d88",
        "instruction": "mov [rbp+1C0h+var_100], rcx"
      },
      {
        "addr": "142966d8f",
        "instruction": "jmp short loc_142966DC4",
        "refs": [
          {
            "addr": "0x142966dc4",
            "name": "loc_142966DC4"
          }
        ]
      },
      {
        "addr": "142966d91",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rsi",
        "label": "loc_142966D91"
      },
      {
        "addr": "142966d98",
        "instruction": "mov qword ptr [rbp+1C0h+var_80+8], rsi"
      },
      {
        "addr": "142966d9f",
        "instruction": "lea rax, [rsi+rdi]"
      },
      {
        "addr": "142966da3",
        "instruction": "mov [rbp+1C0h+var_70], rax"
      },
      {
        "addr": "142966daa",
        "instruction": "mov qword ptr [rbp+1C0h+var_68], rdi"
      },
      {
        "addr": "142966db1",
        "instruction": "lea rcx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "142966db8",
        "instruction": "mov [rbp+1C0h+var_100], rcx"
      },
      {
        "addr": "142966dbf",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "142966dc2",
        "instruction": "jz short loc_142966E10",
        "refs": [
          {
            "addr": "0x142966e10",
            "name": "loc_142966E10"
          }
        ]
      },
      {
        "addr": "142966dc4",
        "instruction": "movzx ecx, byte ptr [rsi]",
        "label": "loc_142966DC4"
      },
      {
        "addr": "142966dc7",
        "instruction": "cmp cl, 0EFh"
      },
      {
        "addr": "142966dca",
        "instruction": "jnz short loc_142966DEA",
        "refs": [
          {
            "addr": "0x142966dea",
            "name": "loc_142966DEA"
          }
        ]
      },
      {
        "addr": "142966dcc",
        "instruction": "cmp r15, 10h"
      },
      {
        "addr": "142966dd0",
        "instruction": "cmovnb r14, rbx"
      },
      {
        "addr": "142966dd4",
        "instruction": "mov rsi, r14"
      },
      {
        "addr": "142966dd7",
        "instruction": "inc rsi"
      },
      {
        "addr": "142966dda",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rsi"
      },
      {
        "addr": "142966de1",
        "instruction": "cmp rdi, 1"
      },
      {
        "addr": "142966de5",
        "instruction": "jz short loc_142966E10",
        "refs": [
          {
            "addr": "0x142966e10",
            "name": "loc_142966E10"
          }
        ]
      },
      {
        "addr": "142966de7",
        "instruction": "movzx ecx, byte ptr [rsi]"
      },
      {
        "addr": "142966dea",
        "instruction": "cmp cl, 0BBh",
        "label": "loc_142966DEA"
      },
      {
        "addr": "142966ded",
        "instruction": "jnz short loc_142966E01",
        "refs": [
          {
            "addr": "0x142966e01",
            "name": "loc_142966E01"
          }
        ]
      },
      {
        "addr": "142966def",
        "instruction": "inc rsi"
      },
      {
        "addr": "142966df2",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rsi"
      },
      {
        "addr": "142966df9",
        "instruction": "cmp rsi, rax"
      },
      {
        "addr": "142966dfc",
        "instruction": "jz short loc_142966E10",
        "refs": [
          {
            "addr": "0x142966e10",
            "name": "loc_142966E10"
          }
        ]
      },
      {
        "addr": "142966dfe",
        "instruction": "movzx ecx, byte ptr [rsi]"
      },
      {
        "addr": "142966e01",
        "instruction": "cmp cl, 0BFh",
        "label": "loc_142966E01"
      },
      {
        "addr": "142966e04",
        "instruction": "jnz short loc_142966E10",
        "refs": [
          {
            "addr": "0x142966e10",
            "name": "loc_142966E10"
          }
        ]
      },
      {
        "addr": "142966e06",
        "instruction": "inc rsi"
      },
      {
        "addr": "142966e09",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rsi"
      },
      {
        "addr": "142966e10",
        "instruction": "lea rcx, [rbp+1C0h+var_E0]",
        "label": "loc_142966E10"
      },
      {
        "addr": "142966e17",
        "instruction": "lea rdx, [rbp+1C0h+var_100]"
      },
      {
        "addr": "142966e1e",
        "instruction": "call sub_14299E200",
        "refs": [
          {
            "addr": "0x14299e200",
            "name": "sub_14299E200"
          }
        ]
      },
      {
        "addr": "142966e23",
        "instruction": "nop"
      },
      {
        "addr": "142966e24",
        "instruction": "cmp [rbp+1C0h+var_90], 0"
      },
      {
        "addr": "142966e2b",
        "instruction": "jnz loc_1429669C2",
        "refs": [
          {
            "addr": "0x1429669c2",
            "name": "loc_1429669C2"
          }
        ]
      },
      {
        "addr": "142966e31",
        "instruction": "cmp word ptr [rbp+1C0h+var_E0+0Eh], 3"
      },
      {
        "addr": "142966e39",
        "instruction": "jnz loc_1429669C2",
        "refs": [
          {
            "addr": "0x1429669c2",
            "name": "loc_1429669C2"
          }
        ]
      },
      {
        "addr": "142966e3f",
        "instruction": "pxor xmm0, xmm0"
      },
      {
        "addr": "142966e43",
        "instruction": "movdqa [rbp+1C0h+var_80], xmm0"
      },
      {
        "addr": "142966e4b",
        "instruction": "lea rax, aAssertion; \"assertion\"",
        "refs": [
          {
            "addr": "0x15086ecf9",
            "name": "aAssertion",
            "string": "assertion"
          }
        ]
      },
      {
        "addr": "142966e52",
        "instruction": "mov rcx, 405000000000000h"
      },
      {
        "addr": "142966e5c",
        "instruction": "or rcx, rax"
      },
      {
        "addr": "142966e5f",
        "instruction": "mov qword ptr [rbp+1C0h+var_80+8], rcx"
      },
      {
        "addr": "142966e66",
        "instruction": "mov dword ptr [rbp+1C0h+var_80], 9"
      },
      {
        "addr": "142966e70",
        "instruction": "mov rdi, 0FFFFFFFFFFFFh"
      },
      {
        "addr": "142966e7a",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_E0+8]"
      },
      {
        "addr": "142966e81",
        "instruction": "and rsi, rdi"
      },
      {
        "addr": "142966e84",
        "instruction": "mov r15d, dword ptr [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966e8b",
        "instruction": "mov r14, rsi"
      },
      {
        "addr": "142966e8e",
        "instruction": "test r15, r15"
      },
      {
        "addr": "142966e91",
        "instruction": "jz loc_142966F57",
        "refs": [
          {
            "addr": "0x142966f57",
            "name": "loc_142966F57"
          }
        ]
      },
      {
        "addr": "142966e97",
        "instruction": "mov r13, r12"
      },
      {
        "addr": "142966e9a",
        "instruction": "mov r12, r15"
      },
      {
        "addr": "142966e9d",
        "instruction": "shl r12, 5"
      },
      {
        "addr": "142966ea1",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142966ea4",
        "instruction": "shr rdx, 28h"
      },
      {
        "addr": "142966ea8",
        "instruction": "movsx edx, dl"
      },
      {
        "addr": "142966eab",
        "instruction": "mov r8d, 0Dh"
      },
      {
        "addr": "142966eb1",
        "instruction": "sub r8d, edx"
      },
      {
        "addr": "142966eb4",
        "instruction": "and rax, rdi"
      },
      {
        "addr": "142966eb7",
        "instruction": "bt rcx, 3Ch ; '<'"
      },
      {
        "addr": "142966ebc",
        "instruction": "mov ebx, 9"
      },
      {
        "addr": "142966ec1",
        "instruction": "cmovb ebx, r8d"
      },
      {
        "addr": "142966ec5",
        "instruction": "lea rcx, [rsi+r12]"
      },
      {
        "addr": "142966ec9",
        "instruction": "mov [rbp+1C0h+var_50], rcx"
      },
      {
        "addr": "142966ed0",
        "instruction": "mov rcx, [rbp+1C0h+Buf1]"
      },
      {
        "addr": "142966ed7",
        "instruction": "cmovnb rcx, rax"
      },
      {
        "addr": "142966edb",
        "instruction": "mov [rbp+1C0h+Buf1], rcx"
      },
      {
        "addr": "142966ee2",
        "instruction": "mov r14, rsi"
      },
      {
        "addr": "142966ee5",
        "instruction": "jmp short loc_142966EFA",
        "refs": [
          {
            "addr": "0x142966efa",
            "name": "loc_142966EFA"
          }
        ]
      },
      {
        "addr": "142966ef0",
        "instruction": "add r14, 20h ; ' '",
        "label": "loc_142966EF0"
      },
      {
        "addr": "142966ef4",
        "instruction": "add r12, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "142966ef8",
        "instruction": "jz short loc_142966F49",
        "refs": [
          {
            "addr": "0x142966f49",
            "name": "loc_142966F49"
          }
        ]
      },
      {
        "addr": "142966efa",
        "instruction": "movzx eax, word ptr [r14+0Eh]",
        "label": "loc_142966EFA"
      },
      {
        "addr": "142966eff",
        "instruction": "test eax, 1000h"
      },
      {
        "addr": "142966f04",
        "instruction": "jnz short loc_142966F0F",
        "refs": [
          {
            "addr": "0x142966f0f",
            "name": "loc_142966F0F"
          }
        ]
      },
      {
        "addr": "142966f06",
        "instruction": "mov ecx, [r14]"
      },
      {
        "addr": "142966f09",
        "instruction": "cmp ebx, ecx"
      },
      {
        "addr": "142966f0b",
        "instruction": "jnz short loc_142966EF0",
        "refs": [
          {
            "addr": "0x142966ef0",
            "name": "loc_142966EF0"
          }
        ]
      },
      {
        "addr": "142966f0d",
        "instruction": "jmp short loc_142966F1F",
        "refs": [
          {
            "addr": "0x142966f1f",
            "name": "loc_142966F1F"
          }
        ]
      },
      {
        "addr": "142966f0f",
        "instruction": "movsx edx, byte ptr [r14+0Dh]",
        "label": "loc_142966F0F"
      },
      {
        "addr": "142966f14",
        "instruction": "mov ecx, 0Dh"
      },
      {
        "addr": "142966f19",
        "instruction": "sub ecx, edx"
      },
      {
        "addr": "142966f1b",
        "instruction": "cmp ebx, ecx"
      },
      {
        "addr": "142966f1d",
        "instruction": "jnz short loc_142966EF0",
        "refs": [
          {
            "addr": "0x142966ef0",
            "name": "loc_142966EF0"
          }
        ]
      },
      {
        "addr": "142966f1f",
        "instruction": "mov rdx, [r14+8]",
        "label": "loc_142966F1F"
      },
      {
        "addr": "142966f23",
        "instruction": "and rdx, rdi"
      },
      {
        "addr": "142966f26",
        "instruction": "test eax, 1000h"
      },
      {
        "addr": "142966f2b",
        "instruction": "cmovnz rdx, r14; Buf2",
        "comments": [
          "Buf2"
        ]
      },
      {
        "addr": "142966f2f",
        "instruction": "mov rcx, [rbp+1C0h+Buf1]; Buf1",
        "comments": [
          "Buf1"
        ]
      },
      {
        "addr": "142966f36",
        "instruction": "cmp rcx, rdx"
      },
      {
        "addr": "142966f39",
        "instruction": "jz short loc_142966F50",
        "refs": [
          {
            "addr": "0x142966f50",
            "name": "loc_142966F50"
          }
        ]
      },
      {
        "addr": "142966f3b",
        "instruction": "mov r8, rbx; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142966f3e",
        "instruction": "call memcmp",
        "refs": [
          {
            "addr": "0x1500cbf20",
            "name": "memcmp"
          }
        ]
      },
      {
        "addr": "142966f43",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142966f45",
        "instruction": "jnz short loc_142966EF0",
        "refs": [
          {
            "addr": "0x142966ef0",
            "name": "loc_142966EF0"
          }
        ]
      },
      {
        "addr": "142966f47",
        "instruction": "jmp short loc_142966F50",
        "refs": [
          {
            "addr": "0x142966f50",
            "name": "loc_142966F50"
          }
        ]
      },
      {
        "addr": "142966f49",
        "instruction": "mov r14, [rbp+1C0h+var_50]",
        "label": "loc_142966F49"
      },
      {
        "addr": "142966f50",
        "instruction": "mov r12, r13",
        "label": "loc_142966F50"
      },
      {
        "addr": "142966f53",
        "instruction": "lea r13, [rbp+1C0h+var_180]"
      },
      {
        "addr": "142966f57",
        "instruction": "shl r15, 5",
        "label": "loc_142966F57"
      },
      {
        "addr": "142966f5b",
        "instruction": "add rsi, r15"
      },
      {
        "addr": "142966f5e",
        "instruction": "cmp r14, rsi"
      },
      {
        "addr": "142966f61",
        "instruction": "jz short loc_142966F6A",
        "refs": [
          {
            "addr": "0x142966f6a",
            "name": "loc_142966F6A"
          }
        ]
      },
      {
        "addr": "142966f63",
        "instruction": "test byte ptr [r14+1Fh], 4"
      },
      {
        "addr": "142966f68",
        "instruction": "jnz short loc_142966FB0",
        "refs": [
          {
            "addr": "0x142966fb0",
            "name": "loc_142966FB0"
          }
        ]
      },
      {
        "addr": "142966f6a",
        "instruction": "call sub_14299C740",
        "label": "loc_142966F6A",
        "refs": [
          {
            "addr": "0x14299c740",
            "name": "sub_14299C740"
          }
        ]
      },
      {
        "addr": "142966f6f",
        "instruction": "nop"
      },
      {
        "addr": "142966f70",
        "instruction": "test al, al"
      },
      {
        "addr": "142966f72",
        "instruction": "jnz loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "142966f78",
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
        "addr": "142966f7f",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rax"
      },
      {
        "addr": "142966f86",
        "instruction": "mov dword ptr [rbp+1C0h+var_80+8], 5E3h"
      },
      {
        "addr": "142966f90",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "142966f97",
        "instruction": "lea r8, aIdentityAIdent_1; \"[Identity] a=identity envelope is missi\"...",
        "refs": [
          {
            "addr": "0x1508f1db8",
            "name": "aIdentityAIdent_1",
            "string": "[Identity] a=identity envelope is missing string `assertion` field"
          }
        ]
      },
      {
        "addr": "142966f9e",
        "instruction": "lea rdx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "142966fa5",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "142966faa",
        "instruction": "nop"
      },
      {
        "addr": "142966fab",
        "instruction": "jmp loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "142966fb0",
        "instruction": "lea r8, aV2iIdp+4; \"idp\"",
        "label": "loc_142966FB0"
      },
      {
        "addr": "142966fb7",
        "instruction": "lea rcx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966fbe",
        "instruction": "lea rdx, [rbp+1C0h+var_100]"
      },
      {
        "addr": "142966fc5",
        "instruction": "call sub_1427B0DD0",
        "refs": [
          {
            "addr": "0x1427b0dd0",
            "name": "sub_1427B0DD0"
          }
        ]
      },
      {
        "addr": "142966fca",
        "instruction": "nop"
      },
      {
        "addr": "142966fcb",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_E0+8]"
      },
      {
        "addr": "142966fd2",
        "instruction": "and rax, rdi"
      },
      {
        "addr": "142966fd5",
        "instruction": "mov edx, dword ptr [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142966fdb",
        "instruction": "shl rdx, 5"
      },
      {
        "addr": "142966fdf",
        "instruction": "add rdx, rax"
      },
      {
        "addr": "142966fe2",
        "instruction": "mov rcx, [rbp+1C0h+var_100]"
      },
      {
        "addr": "142966fe9",
        "instruction": "cmp rcx, rdx"
      },
      {
        "addr": "142966fec",
        "instruction": "jz loc_1429670B1",
        "refs": [
          {
            "addr": "0x1429670b1",
            "name": "loc_1429670B1"
          }
        ]
      },
      {
        "addr": "142966ff2",
        "instruction": "cmp word ptr [rcx+1Eh], 3"
      },
      {
        "addr": "142966ff7",
        "instruction": "jnz loc_1429670B1",
        "refs": [
          {
            "addr": "0x1429670b1",
            "name": "loc_1429670B1"
          }
        ]
      },
      {
        "addr": "142966ffd",
        "instruction": "add rcx, 10h"
      },
      {
        "addr": "142967001",
        "instruction": "lea r8, aDomain; \"domain\"",
        "refs": [
          {
            "addr": "0x15087fa3f",
            "name": "aDomain",
            "string": "domain"
          }
        ]
      },
      {
        "addr": "142967008",
        "instruction": "lea rdx, [rbp+1C0h+var_108]"
      },
      {
        "addr": "14296700f",
        "instruction": "call sub_1427B0DD0",
        "refs": [
          {
            "addr": "0x1427b0dd0",
            "name": "sub_1427B0DD0"
          }
        ]
      },
      {
        "addr": "142967014",
        "instruction": "nop"
      },
      {
        "addr": "142967015",
        "instruction": "mov rcx, [rbp+1C0h+var_100]"
      },
      {
        "addr": "14296701c",
        "instruction": "mov rax, [rcx+18h]"
      },
      {
        "addr": "142967020",
        "instruction": "and rax, rdi"
      },
      {
        "addr": "142967023",
        "instruction": "mov edx, [rcx+10h]"
      },
      {
        "addr": "142967026",
        "instruction": "shl rdx, 5"
      },
      {
        "addr": "14296702a",
        "instruction": "add rdx, rax"
      },
      {
        "addr": "14296702d",
        "instruction": "mov rax, [rbp+1C0h+var_108]"
      },
      {
        "addr": "142967034",
        "instruction": "cmp rax, rdx"
      },
      {
        "addr": "142967037",
        "instruction": "jz short loc_142967043",
        "refs": [
          {
            "addr": "0x142967043",
            "name": "loc_142967043"
          }
        ]
      },
      {
        "addr": "142967039",
        "instruction": "test byte ptr [rax+1Fh], 4"
      },
      {
        "addr": "14296703d",
        "instruction": "jnz loc_14296711F",
        "refs": [
          {
            "addr": "0x14296711f",
            "name": "loc_14296711F"
          }
        ]
      },
      {
        "addr": "142967043",
        "instruction": "call sub_142965470",
        "label": "loc_142967043",
        "refs": [
          {
            "addr": "0x142965470",
            "name": "sub_142965470"
          }
        ]
      },
      {
        "addr": "142967048",
        "instruction": "nop"
      },
      {
        "addr": "142967049",
        "instruction": "test al, al"
      },
      {
        "addr": "14296704b",
        "instruction": "jnz loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "142967051",
        "instruction": "lea rax, aDAWork1SHandhe_122; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/N\"...",
        "refs": [
          {
            "addr": "0x150860033",
            "name": "aDAWork1SHandhe_122",
            "string": "D:\\a\\_work\\1\\s\\handheld/src-deps/NetherNet/src/IdentityAssertion.cpp"
          }
        ]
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
    "next": 960
  }
}
```
