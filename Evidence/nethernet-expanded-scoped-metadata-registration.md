# NetherNet scoped assembly: metadata-registration

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "result": [
    {
      "query": {
        "mnem": null,
        "op0": null,
        "op1": null,
        "op2": null,
        "op_any": null,
        "func": null,
        "segment": null,
        "start": "0x142312A40",
        "end": "0x142312C80",
        "offset": 0,
        "count": 220,
        "max_scan_insns": 240,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x142312a40",
          "end": "0x142312c80"
        }
      ],
      "matches": [
        {
          "addr": "0x142312a45",
          "disasm": "mov [rbp+270h+var_98], r15"
        },
        {
          "addr": "0x142312a4c",
          "disasm": "mov [rbp+270h+var_90], r12"
        },
        {
          "addr": "0x142312a53",
          "disasm": "mov [rbp+270h+var_88], r13"
        },
        {
          "addr": "0x142312a5a",
          "disasm": "lea rax, sub_1423826B0"
        },
        {
          "addr": "0x142312a61",
          "disasm": "mov [rbp+270h+var_80], rax"
        },
        {
          "addr": "0x142312a68",
          "disasm": "lea rax, sub_142382910"
        },
        {
          "addr": "0x142312a6f",
          "disasm": "mov [rbp+270h+var_78], rax"
        },
        {
          "addr": "0x142312a76",
          "disasm": "mov [rbp+270h+var_70], 0"
        },
        {
          "addr": "0x142312a80",
          "disasm": "movups [rbp+270h+var_68], xmm6"
        },
        {
          "addr": "0x142312a87",
          "disasm": "lea rdx, [rbp+270h+var_C0]"
        },
        {
          "addr": "0x142312a8e",
          "disasm": "call sub_1409B4D90"
        },
        {
          "addr": "0x142312a93",
          "disasm": "nop"
        },
        {
          "addr": "0x142312a94",
          "disasm": "lea rcx, [rbp+270h+var_1E0]"
        },
        {
          "addr": "0x142312a9b",
          "disasm": "call sub_1409AFFF0"
        },
        {
          "addr": "0x142312aa0",
          "disasm": "nop"
        },
        {
          "addr": "0x142312aa1",
          "disasm": "lea rcx, [rbp+270h+var_1C8]"
        },
        {
          "addr": "0x142312aa8",
          "disasm": "call sub_1409B5B60"
        },
        {
          "addr": "0x142312aad",
          "disasm": "mov rbx, [rsi+0F8h]"
        },
        {
          "addr": "0x142312ab4",
          "disasm": "lea rdi, [rbx+128h]"
        },
        {
          "addr": "0x142312abb",
          "disasm": "add rbx, 140h"
        },
        {
          "addr": "0x142312ac2",
          "disasm": "mov rcx, rbx"
        },
        {
          "addr": "0x142312ac5",
          "disasm": "call sub_1423713F0"
        },
        {
          "addr": "0x142312aca",
          "disasm": "cmp dword ptr [rax+60h], 0D4C25870h"
        },
        {
          "addr": "0x142312ad1",
          "disasm": "jnz short loc_142312AED"
        },
        {
          "addr": "0x142312ad3",
          "disasm": "mov rax, [rax+68h]"
        },
        {
          "addr": "0x142312ad7",
          "disasm": "test rax, rax"
        },
        {
          "addr": "0x142312ada",
          "disasm": "jz short loc_142312AED"
        },
        {
          "addr": "0x142312adc",
          "disasm": "mov rcx, [rax+28h]"
        },
        {
          "addr": "0x142312ae0",
          "disasm": "cmp qword ptr [rax+30h], 10h"
        },
        {
          "addr": "0x142312ae5",
          "disasm": "jb short loc_142312AF9"
        },
        {
          "addr": "0x142312ae7",
          "disasm": "mov rax, [rax+18h]"
        },
        {
          "addr": "0x142312aeb",
          "disasm": "jmp short loc_142312AFD"
        },
        {
          "addr": "0x142312aed",
          "disasm": "xorps xmm0, xmm0"
        },
        {
          "addr": "0x142312af0",
          "disasm": "movaps [rbp+270h+var_1E0], xmm0"
        },
        {
          "addr": "0x142312af7",
          "disasm": "jmp short loc_142312B0B"
        },
        {
          "addr": "0x142312af9",
          "disasm": "add rax, 18h"
        },
        {
          "addr": "0x142312afd",
          "disasm": "mov qword ptr [rbp+270h+var_1E0], rax"
        },
        {
          "addr": "0x142312b04",
          "disasm": "mov qword ptr [rbp+270h+var_1E0+8], rcx"
        },
        {
          "addr": "0x142312b0b",
          "disasm": "lea rcx, [rbp+270h+var_220]"
        },
        {
          "addr": "0x142312b0f",
          "disasm": "lea r8, [rbp+270h+var_1E0]"
        },
        {
          "addr": "0x142312b16",
          "disasm": "mov rdx, rdi"
        },
        {
          "addr": "0x142312b19",
          "disasm": "call sub_142382B40"
        },
        {
          "addr": "0x142312b1e",
          "disasm": "mov [rbp+270h+var_1E7], 1"
        },
        {
          "addr": "0x142312b25",
          "disasm": "cmp [rbp+270h+var_1E8], 0"
        },
        {
          "addr": "0x142312b2c",
          "disasm": "jnz loc_142313323"
        },
        {
          "addr": "0x142312b32",
          "disasm": "lea rcx, [rbp+270h+var_220]"
        },
        {
          "addr": "0x142312b36",
          "disasm": "call sub_142383760"
        },
        {
          "addr": "0x142312b3b",
          "disasm": "mov ecx, cs:dword_1539CBE80"
        },
        {
          "addr": "0x142312b41",
          "disasm": "mov edx, cs:TlsIndex"
        },
        {
          "addr": "0x142312b47",
          "disasm": "mov r8, gs:58h"
        },
        {
          "addr": "0x142312b50",
          "disasm": "mov rdx, [r8+rdx*8]"
        },
        {
          "addr": "0x142312b54",
          "disasm": "cmp ecx, [rdx+4]"
        },
        {
          "addr": "0x142312b5a",
          "disasm": "jg loc_142317A9F"
        },
        {
          "addr": "0x142312b60",
          "disasm": "mov r8d, cs:dword_1539CBE6C"
        },
        {
          "addr": "0x142312b67",
          "disasm": "mov dword ptr [rbp+270h+var_1E0], r8d"
        },
        {
          "addr": "0x142312b6e",
          "disasm": "lea rcx, sub_14237F940"
        },
        {
          "addr": "0x142312b75",
          "disasm": "mov qword ptr [rbp+270h+var_1E0+8], rcx"
        },
        {
          "addr": "0x142312b7c",
          "disasm": "lea rcx, sub_1400CA800"
        },
        {
          "addr": "0x142312b83",
          "disasm": "mov [rbp+270h+var_1D0], rcx"
        },
        {
          "addr": "0x142312b8a",
          "disasm": "mov byte ptr [rax+1Ch], 0"
        },
        {
          "addr": "0x142312b8e",
          "disasm": "mov rax, [rax+10h]"
        },
        {
          "addr": "0x142312b92",
          "disasm": "mov rcx, [rax+78h]"
        },
        {
          "addr": "0x142312b96",
          "disasm": "mov rax, [rcx+18h]"
        },
        {
          "addr": "0x142312b9a",
          "disasm": "mov rdx, [rcx+20h]"
        },
        {
          "addr": "0x142312b9e",
          "disasm": "cmp rax, rdx"
        },
        {
          "addr": "0x142312ba1",
          "disasm": "jz short loc_142312BBE"
        },
        {
          "addr": "0x142312ba3",
          "disasm": "nop word ptr [rax+rax+00000000h]"
        },
        {
          "addr": "0x142312bb0",
          "disasm": "cmp [rax], r8d"
        },
        {
          "addr": "0x142312bb3",
          "disasm": "jz short loc_142312BE0"
        },
        {
          "addr": "0x142312bb5",
          "disasm": "add rax, 18h"
        },
        {
          "addr": "0x142312bb9",
          "disasm": "cmp rax, rdx"
        },
        {
          "addr": "0x142312bbc",
          "disasm": "jnz short loc_142312BB0"
        },
        {
          "addr": "0x142312bbe",
          "disasm": "cmp rdx, [rcx+28h]"
        },
        {
          "addr": "0x142312bc2",
          "disasm": "jz short loc_142312BF7"
        },
        {
          "addr": "0x142312bc4",
          "disasm": "mov rax, [rbp+270h+var_1D0]"
        },
        {
          "addr": "0x142312bcb",
          "disasm": "mov [rdx+10h], rax"
        },
        {
          "addr": "0x142312bcf",
          "disasm": "movups xmm0, [rbp+270h+var_1E0]"
        },
        {
          "addr": "0x142312bd6",
          "disasm": "movups xmmword ptr [rdx], xmm0"
        },
        {
          "addr": "0x142312bd9",
          "disasm": "add qword ptr [rcx+20h], 18h"
        },
        {
          "addr": "0x142312bde",
          "disasm": "jmp short loc_142312C08"
        },
        {
          "addr": "0x142312be0",
          "disasm": "mov rcx, [rbp+270h+var_1D0]"
        },
        {
          "addr": "0x142312be7",
          "disasm": "mov [rax+10h], rcx"
        },
        {
          "addr": "0x142312beb",
          "disasm": "movups xmm0, [rbp+270h+var_1E0]"
        },
        {
          "addr": "0x142312bf2",
          "disasm": "movups xmmword ptr [rax], xmm0"
        },
        {
          "addr": "0x142312bf5",
          "disasm": "jmp short loc_142312C08"
        },
        {
          "addr": "0x142312bf7",
          "disasm": "add rcx, 18h"
        },
        {
          "addr": "0x142312bfb",
          "disasm": "lea r8, [rbp+270h+var_1E0]"
        },
        {
          "addr": "0x142312c02",
          "disasm": "call sub_141F3ABF0"
        },
        {
          "addr": "0x142312c07",
          "disasm": "nop"
        },
        {
          "addr": "0x142312c08",
          "disasm": "mov rcx, [rbp+270h+var_218]"
        },
        {
          "addr": "0x142312c0c",
          "disasm": "add rcx, 18h"
        },
        {
          "addr": "0x142312c10",
          "disasm": "call sub_14237F940"
        },
        {
          "addr": "0x142312c15",
          "disasm": "test byte ptr [rax+1Ah], 4"
        },
        {
          "addr": "0x142312c19",
          "disasm": "jnz short loc_142312C80"
        },
        {
          "addr": "0x142312c1b",
          "disasm": "mov r14, [rbp+270h+var_218]"
        },
        {
          "addr": "0x142312c1f",
          "disasm": "add r14, 18h"
        },
        {
          "addr": "0x142312c23",
          "disasm": "lea r15, [rbp+270h+var_1E0]"
        },
        {
          "addr": "0x142312c2a",
          "disasm": "mov rcx, r15"
        },
        {
          "addr": "0x142312c2d",
          "disasm": "call sub_1423714D0"
        },
        {
          "addr": "0x142312c32",
          "disasm": "nop"
        },
        {
          "addr": "0x142312c33",
          "disasm": "lea rcx, [rbp+270h+var_C0]"
        },
        {
          "addr": "0x142312c3a",
          "disasm": "mov rdx, r14"
        },
        {
          "addr": "0x142312c3d",
          "disasm": "mov r8, r15"
        },
        {
          "addr": "0x142312c40",
          "disasm": "mov r9d, 0EADCF076h"
        },
        {
          "addr": "0x142312c46",
          "disasm": "call sub_1409AE380"
        },
        {
          "addr": "0x142312c4b",
          "disasm": "nop"
        },
        {
          "addr": "0x142312c4c",
          "disasm": "movzx eax, byte ptr [rbp+270h+var_A8+4]"
        },
        {
          "addr": "0x142312c53",
          "disasm": "cmp eax, 2"
        },
        {
          "addr": "0x142312c56",
          "disasm": "jz loc_142312D22"
        },
        {
          "addr": "0x142312c5c",
          "disasm": "cmp eax, 1"
        },
        {
          "addr": "0x142312c5f",
          "disasm": "jz loc_142312CE5"
        },
        {
          "addr": "0x142312c65",
          "disasm": "test eax, eax"
        },
        {
          "addr": "0x142312c67",
          "disasm": "jnz loc_142312D6E"
        },
        {
          "addr": "0x142312c6d",
          "disasm": "mov rax, [rbp+270h+var_B0]"
        },
        {
          "addr": "0x142312c74",
          "disasm": "or dword ptr [rax+18h], 40000h"
        },
        {
          "addr": "0x142312c7b",
          "disasm": "jmp loc_142312D6E"
        }
      ],
      "count": 116,
      "cursor": {
        "done": true
      },
      "scanned": 117,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
