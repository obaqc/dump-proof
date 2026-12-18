# NetherNet assembly 0x1429AD2F0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 220; declared 220.

```json
{
  "addr": "0x1429AD2F0",
  "asm": {
    "name": "sub_1429AD2F0",
    "start_ea": "0x1429ad2f0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429ad2f0",
        "instruction": "push rbp",
        "label": "sub_1429AD2F0"
      },
      {
        "addr": "1429ad2f1",
        "instruction": "push r15"
      },
      {
        "addr": "1429ad2f3",
        "instruction": "push r14"
      },
      {
        "addr": "1429ad2f5",
        "instruction": "push rsi"
      },
      {
        "addr": "1429ad2f6",
        "instruction": "push rdi"
      },
      {
        "addr": "1429ad2f7",
        "instruction": "push rbx"
      },
      {
        "addr": "1429ad2f8",
        "instruction": "sub rsp, 78h"
      },
      {
        "addr": "1429ad2fc",
        "instruction": "lea rbp, [rsp+70h]"
      },
      {
        "addr": "1429ad301",
        "instruction": "mov [rbp+30h+var_30], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "1429ad309",
        "instruction": "mov rsi, [rcx+8]"
      },
      {
        "addr": "1429ad30d",
        "instruction": "mov r9, [r8]"
      },
      {
        "addr": "1429ad310",
        "instruction": "cmp r9, 1"
      },
      {
        "addr": "1429ad314",
        "instruction": "ja loc_1429AD3E4",
        "refs": [
          {
            "addr": "0x1429ad3e4",
            "name": "loc_1429AD3E4"
          }
        ]
      },
      {
        "addr": "1429ad31a",
        "instruction": "mov [rbp+30h+var_58], r9"
      },
      {
        "addr": "1429ad31e",
        "instruction": "mov [rbp+30h+var_78], 4"
      },
      {
        "addr": "1429ad326",
        "instruction": "lea rax, [rbp+30h+var_58]"
      },
      {
        "addr": "1429ad32a",
        "instruction": "mov [rbp+30h+var_70], rax"
      },
      {
        "addr": "1429ad32e",
        "instruction": "lea rax, aReceivedMalfor; \"Received malformed ordered packet with \"...",
        "refs": [
          {
            "addr": "0x15087b443",
            "name": "aReceivedMalfor",
            "string": "Received malformed ordered packet with size {}, closing session"
          }
        ]
      },
      {
        "addr": "1429ad335",
        "instruction": "mov [rbp+30h+var_48], rax"
      },
      {
        "addr": "1429ad339",
        "instruction": "mov [rbp+30h+var_40], 3Fh ; '?'"
      },
      {
        "addr": "1429ad341",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1429ad344",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429ad348",
        "instruction": "lea r8, [rbp+30h+var_48]"
      },
      {
        "addr": "1429ad34c",
        "instruction": "lea r9, [rbp+30h+var_78]"
      },
      {
        "addr": "1429ad350",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429ad353",
        "instruction": "mov edx, 2"
      },
      {
        "addr": "1429ad358",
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
        "addr": "1429ad35e",
        "instruction": "cmp byte ptr [rsi+110h], 1"
      },
      {
        "addr": "1429ad365",
        "instruction": "jnz short loc_1429AD3BF",
        "refs": [
          {
            "addr": "0x1429ad3bf",
            "name": "loc_1429AD3BF"
          }
        ]
      },
      {
        "addr": "1429ad367",
        "instruction": "lea rdi, [rsi+0F0h]"
      },
      {
        "addr": "1429ad36e",
        "instruction": "mov rcx, [rdi]",
        "label": "loc_1429AD36E"
      },
      {
        "addr": "1429ad371",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429ad374",
        "instruction": "jz short loc_1429AD3B8",
        "refs": [
          {
            "addr": "0x1429ad3b8",
            "name": "loc_1429AD3B8"
          }
        ]
      },
      {
        "addr": "1429ad376",
        "instruction": "mov rdx, [rsi+100h]"
      },
      {
        "addr": "1429ad37d",
        "instruction": "sub rdx, rcx"
      },
      {
        "addr": "1429ad380",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429ad387",
        "instruction": "jb short loc_1429AD3A5",
        "refs": [
          {
            "addr": "0x1429ad3a5",
            "name": "loc_1429AD3A5"
          }
        ]
      },
      {
        "addr": "1429ad389",
        "instruction": "mov rax, [rcx-8]"
      },
      {
        "addr": "1429ad38d",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429ad391",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1429ad394",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429ad398",
        "instruction": "jnb loc_1429AD64B",
        "refs": [
          {
            "addr": "0x1429ad64b",
            "name": "loc_1429AD64B"
          }
        ]
      },
      {
        "addr": "1429ad39e",
        "instruction": "add rdx, 27h ; '''"
      },
      {
        "addr": "1429ad3a2",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429ad3a5",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429AD3A5",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429ad3aa",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429ad3ad",
        "instruction": "movups xmmword ptr [rdi], xmm0"
      },
      {
        "addr": "1429ad3b0",
        "instruction": "mov qword ptr [rdi+10h], 0"
      },
      {
        "addr": "1429ad3b8",
        "instruction": "mov byte ptr [rsi+110h], 0",
        "label": "loc_1429AD3B8"
      },
      {
        "addr": "1429ad3bf",
        "instruction": "mov rcx, [rsi+200h]",
        "label": "loc_1429AD3BF"
      },
      {
        "addr": "1429ad3c6",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429ad3c9",
        "instruction": "jz loc_1429AD5B5",
        "refs": [
          {
            "addr": "0x1429ad5b5",
            "name": "loc_1429AD5B5"
          }
        ]
      },
      {
        "addr": "1429ad3cf",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429ad3d2",
        "instruction": "mov rax, [rax+0B0h]"
      },
      {
        "addr": "1429ad3d9",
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
        "addr": "1429ad3df",
        "instruction": "jmp loc_1429AD5B5",
        "refs": [
          {
            "addr": "0x1429ad5b5",
            "name": "loc_1429AD5B5"
          }
        ]
      },
      {
        "addr": "1429ad3e4",
        "instruction": "mov r8, [rdx]",
        "label": "loc_1429AD3E4"
      },
      {
        "addr": "1429ad3e7",
        "instruction": "movzx ebx, byte ptr [r8]"
      },
      {
        "addr": "1429ad3eb",
        "instruction": "lea rdi, [rsi+0F0h]"
      },
      {
        "addr": "1429ad3f2",
        "instruction": "cmp byte ptr [rsi+110h], 1"
      },
      {
        "addr": "1429ad3f9",
        "instruction": "jnz short loc_1429AD413",
        "refs": [
          {
            "addr": "0x1429ad413",
            "name": "loc_1429AD413"
          }
        ]
      },
      {
        "addr": "1429ad3fb",
        "instruction": "movzx eax, byte ptr [rsi+108h]"
      },
      {
        "addr": "1429ad402",
        "instruction": "cmp bl, al"
      },
      {
        "addr": "1429ad404",
        "instruction": "jnz loc_1429AD5C2",
        "refs": [
          {
            "addr": "0x1429ad5c2",
            "name": "loc_1429AD5C2"
          }
        ]
      },
      {
        "addr": "1429ad40a",
        "instruction": "mov rdx, [rsi+0F8h]"
      },
      {
        "addr": "1429ad411",
        "instruction": "jmp short loc_1429AD42C",
        "refs": [
          {
            "addr": "0x1429ad42c",
            "name": "loc_1429AD42C"
          }
        ]
      },
      {
        "addr": "1429ad413",
        "instruction": "xorps xmm0, xmm0",
        "label": "loc_1429AD413"
      },
      {
        "addr": "1429ad416",
        "instruction": "movups xmmword ptr [rdi+10h], xmm0"
      },
      {
        "addr": "1429ad41a",
        "instruction": "movups xmmword ptr [rdi], xmm0"
      },
      {
        "addr": "1429ad41d",
        "instruction": "mov byte ptr [rsi+110h], 1"
      },
      {
        "addr": "1429ad424",
        "instruction": "mov [rsi+108h], bl"
      },
      {
        "addr": "1429ad42a",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "1429ad42c",
        "instruction": "inc r8",
        "label": "loc_1429AD42C"
      },
      {
        "addr": "1429ad42f",
        "instruction": "dec r9"
      },
      {
        "addr": "1429ad432",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "1429ad435",
        "instruction": "call sub_1429A1E00",
        "refs": [
          {
            "addr": "0x1429a1e00",
            "name": "sub_1429A1E00"
          }
        ]
      },
      {
        "addr": "1429ad43a",
        "instruction": "test bl, bl"
      },
      {
        "addr": "1429ad43c",
        "instruction": "jz short loc_1429AD449",
        "refs": [
          {
            "addr": "0x1429ad449",
            "name": "loc_1429AD449"
          }
        ]
      },
      {
        "addr": "1429ad43e",
        "instruction": "dec byte ptr [rsi+108h]"
      },
      {
        "addr": "1429ad444",
        "instruction": "jmp loc_1429AD5B5",
        "refs": [
          {
            "addr": "0x1429ad5b5",
            "name": "loc_1429AD5B5"
          }
        ]
      },
      {
        "addr": "1429ad449",
        "instruction": "lea rbx, [rsi+38h]",
        "label": "loc_1429AD449"
      },
      {
        "addr": "1429ad44d",
        "instruction": "mov rcx, rbx; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429ad450",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "1429ad455",
        "instruction": "test eax, eax"
      },
      {
        "addr": "1429ad457",
        "instruction": "jnz loc_1429AD62D",
        "refs": [
          {
            "addr": "0x1429ad62d",
            "name": "loc_1429AD62D"
          }
        ]
      },
      {
        "addr": "1429ad45d",
        "instruction": "cmp dword ptr [rsi+84h], 7FFFFFFFh"
      },
      {
        "addr": "1429ad467",
        "instruction": "jz loc_1429AD637",
        "refs": [
          {
            "addr": "0x1429ad637",
            "name": "loc_1429AD637"
          }
        ]
      },
      {
        "addr": "1429ad46d",
        "instruction": "mov r14, [rsi+98h]"
      },
      {
        "addr": "1429ad474",
        "instruction": "mov rax, [rsi+0A8h]"
      },
      {
        "addr": "1429ad47b",
        "instruction": "lea rcx, [rax+1]"
      },
      {
        "addr": "1429ad47f",
        "instruction": "cmp r14, rcx"
      },
      {
        "addr": "1429ad482",
        "instruction": "ja short loc_1429AD4A7",
        "refs": [
          {
            "addr": "0x1429ad4a7",
            "name": "loc_1429AD4A7"
          }
        ]
      },
      {
        "addr": "1429ad484",
        "instruction": "mov [rbp+30h+var_38], rbx"
      },
      {
        "addr": "1429ad488",
        "instruction": "lea rcx, [rsi+88h]"
      },
      {
        "addr": "1429ad48f",
        "instruction": "call sub_140C13CE0",
        "label": "loc_1429AD48F",
        "refs": [
          {
            "addr": "0x140c13ce0",
            "name": "sub_140C13CE0"
          }
        ]
      },
      {
        "addr": "1429ad494",
        "instruction": "nop"
      },
      {
        "addr": "1429ad495",
        "instruction": "mov r14, [rsi+98h]"
      },
      {
        "addr": "1429ad49c",
        "instruction": "mov rax, [rsi+0A8h]"
      },
      {
        "addr": "1429ad4a3",
        "instruction": "lea rbx, [rsi+38h]"
      },
      {
        "addr": "1429ad4a7",
        "instruction": "dec r14",
        "label": "loc_1429AD4A7"
      },
      {
        "addr": "1429ad4aa",
        "instruction": "mov r15, [rsi+0A0h]"
      },
      {
        "addr": "1429ad4b1",
        "instruction": "and r15, r14"
      },
      {
        "addr": "1429ad4b4",
        "instruction": "mov [rsi+0A0h], r15"
      },
      {
        "addr": "1429ad4bb",
        "instruction": "add r15, rax"
      },
      {
        "addr": "1429ad4be",
        "instruction": "and r14, r15"
      },
      {
        "addr": "1429ad4c1",
        "instruction": "mov rax, [rsi+90h]"
      },
      {
        "addr": "1429ad4c8",
        "instruction": "mov rax, [rax+r14*8]"
      },
      {
        "addr": "1429ad4cc",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429ad4cf",
        "instruction": "jnz short loc_1429AD522",
        "refs": [
          {
            "addr": "0x1429ad522",
            "name": "loc_1429AD522"
          }
        ]
      },
      {
        "addr": "1429ad4d1",
        "instruction": "mov [rbp+30h+var_38], rbx"
      },
      {
        "addr": "1429ad4d5",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429ad4dc",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429ad4df",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429ad4e3",
        "instruction": "mov edx, 18h"
      },
      {
        "addr": "1429ad4e8",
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
        "addr": "1429ad4ee",
        "instruction": "nop"
      },
      {
        "addr": "1429ad4ef",
        "instruction": "mov rbx, rax",
        "label": "loc_1429AD4EF"
      },
      {
        "addr": "1429ad4f2",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429ad4f5",
        "instruction": "jz loc_1429AD61D",
        "refs": [
          {
            "addr": "0x1429ad61d",
            "name": "loc_1429AD61D"
          }
        ]
      },
      {
        "addr": "1429ad4fb",
        "instruction": "mov rax, [rsi+90h]",
        "label": "loc_1429AD4FB"
      },
      {
        "addr": "1429ad502",
        "instruction": "mov [rax+r14*8], rbx"
      },
      {
        "addr": "1429ad506",
        "instruction": "mov rax, [rsi+90h]"
      },
      {
        "addr": "1429ad50d",
        "instruction": "mov rcx, [rsi+98h]"
      },
      {
        "addr": "1429ad514",
        "instruction": "dec rcx"
      },
      {
        "addr": "1429ad517",
        "instruction": "and rcx, r15"
      },
      {
        "addr": "1429ad51a",
        "instruction": "mov rax, [rax+rcx*8]"
      },
      {
        "addr": "1429ad51e",
        "instruction": "lea rbx, [rsi+38h]"
      },
      {
        "addr": "1429ad522",
        "instruction": "mov rcx, [rsi+100h]",
        "label": "loc_1429AD522"
      },
      {
        "addr": "1429ad529",
        "instruction": "mov qword ptr [rsi+100h], 0"
      },
      {
        "addr": "1429ad534",
        "instruction": "movups xmm0, xmmword ptr [rsi+0F0h]"
      },
      {
        "addr": "1429ad53b",
        "instruction": "xorps xmm1, xmm1"
      },
      {
        "addr": "1429ad53e",
        "instruction": "movups xmmword ptr [rsi+0F0h], xmm1"
      },
      {
        "addr": "1429ad545",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "1429ad548",
        "instruction": "mov [rax+10h], rcx"
      },
      {
        "addr": "1429ad54c",
        "instruction": "inc qword ptr [rsi+0A8h]"
      },
      {
        "addr": "1429ad553",
        "instruction": "mov rcx, rbx; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429ad556",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "1429ad55b",
        "instruction": "cmp byte ptr [rsi+110h], 1"
      },
      {
        "addr": "1429ad562",
        "instruction": "jnz short loc_1429AD5B5",
        "refs": [
          {
            "addr": "0x1429ad5b5",
            "name": "loc_1429AD5B5"
          }
        ]
      },
      {
        "addr": "1429ad564",
        "instruction": "mov rcx, [rdi]"
      },
      {
        "addr": "1429ad567",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429ad56a",
        "instruction": "jz short loc_1429AD5AE",
        "refs": [
          {
            "addr": "0x1429ad5ae",
            "name": "loc_1429AD5AE"
          }
        ]
      },
      {
        "addr": "1429ad56c",
        "instruction": "mov rdx, [rsi+100h]"
      },
      {
        "addr": "1429ad573",
        "instruction": "sub rdx, rcx"
      },
      {
        "addr": "1429ad576",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429ad57d",
        "instruction": "jb short loc_1429AD59B",
        "refs": [
          {
            "addr": "0x1429ad59b",
            "name": "loc_1429AD59B"
          }
        ]
      },
      {
        "addr": "1429ad57f",
        "instruction": "mov rax, [rcx-8]"
      },
      {
        "addr": "1429ad583",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429ad587",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1429ad58a",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429ad58e",
        "instruction": "jnb loc_1429AD64B",
        "refs": [
          {
            "addr": "0x1429ad64b",
            "name": "loc_1429AD64B"
          }
        ]
      },
      {
        "addr": "1429ad594",
        "instruction": "add rdx, 27h ; '''"
      },
      {
        "addr": "1429ad598",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429ad59b",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429AD59B",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429ad5a0",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429ad5a3",
        "instruction": "movups xmmword ptr [rdi], xmm0"
      },
      {
        "addr": "1429ad5a6",
        "instruction": "mov qword ptr [rdi+10h], 0"
      },
      {
        "addr": "1429ad5ae",
        "instruction": "mov byte ptr [rsi+110h], 0",
        "label": "loc_1429AD5AE"
      },
      {
        "addr": "1429ad5b5",
        "instruction": "add rsp, 78h",
        "label": "loc_1429AD5B5"
      },
      {
        "addr": "1429ad5b9",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429ad5ba",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429ad5bb",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429ad5bc",
        "instruction": "pop r14"
      },
      {
        "addr": "1429ad5be",
        "instruction": "pop r15"
      },
      {
        "addr": "1429ad5c0",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429ad5c1",
        "instruction": "retn"
      },
      {
        "addr": "1429ad5c2",
        "instruction": "movzx ecx, bl",
        "label": "loc_1429AD5C2"
      },
      {
        "addr": "1429ad5c5",
        "instruction": "mov dword ptr [rbp+30h+var_78], ecx"
      },
      {
        "addr": "1429ad5c8",
        "instruction": "mov [rbp+30h+var_68], eax"
      },
      {
        "addr": "1429ad5cb",
        "instruction": "mov [rbp+30h+var_58], 11h"
      },
      {
        "addr": "1429ad5d3",
        "instruction": "lea rax, [rbp+30h+var_78]"
      },
      {
        "addr": "1429ad5d7",
        "instruction": "mov [rbp+30h+var_50], rax"
      },
      {
        "addr": "1429ad5db",
        "instruction": "lea rax, byte_15087B483",
        "refs": [
          {
            "addr": "0x15087b483",
            "name": "byte_15087B483"
          }
        ]
      },
      {
        "addr": "1429ad5e2",
        "instruction": "mov [rbp+30h+var_48], rax"
      },
      {
        "addr": "1429ad5e6",
        "instruction": "mov [rbp+30h+var_40], 3Eh ; '>'"
      },
      {
        "addr": "1429ad5ee",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1429ad5f1",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429ad5f5",
        "instruction": "lea r8, [rbp+30h+var_48]"
      },
      {
        "addr": "1429ad5f9",
        "instruction": "lea r9, [rbp+30h+var_58]"
      },
      {
        "addr": "1429ad5fd",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1429ad600",
        "instruction": "mov edx, 2"
      },
      {
        "addr": "1429ad605",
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
        "addr": "1429ad60b",
        "instruction": "cmp byte ptr [rsi+110h], 1"
      },
      {
        "addr": "1429ad612",
        "instruction": "jz loc_1429AD36E",
        "refs": [
          {
            "addr": "0x1429ad36e",
            "name": "loc_1429AD36E"
          }
        ]
      },
      {
        "addr": "1429ad618",
        "instruction": "jmp loc_1429AD3BF",
        "refs": [
          {
            "addr": "0x1429ad3bf",
            "name": "loc_1429AD3BF"
          }
        ]
      },
      {
        "addr": "1429ad61d",
        "instruction": "mov ecx, 18h",
        "label": "loc_1429AD61D"
      },
      {
        "addr": "1429ad622",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429ad627",
        "instruction": "nop"
      },
      {
        "addr": "1429ad628",
        "instruction": "jmp loc_1429AD4FB",
        "label": "loc_1429AD628",
        "refs": [
          {
            "addr": "0x1429ad4fb",
            "name": "loc_1429AD4FB"
          }
        ]
      },
      {
        "addr": "1429ad62d",
        "instruction": "mov ecx, 5; int",
        "label": "loc_1429AD62D",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429ad632",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "1429ad637",
        "instruction": "mov dword ptr [rsi+84h], 7FFFFFFEh",
        "label": "loc_1429AD637"
      },
      {
        "addr": "1429ad641",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429ad646",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "1429ad64b",
        "instruction": "mov [rsp+0A0h+Reserved], 0; Reserved",
        "label": "loc_1429AD64B",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "1429ad654",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "1429ad656",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "1429ad658",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "1429ad65b",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "1429ad65e",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "1429ad670",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429AD670"
      },
      {
        "addr": "1429ad675",
        "instruction": "push rbp"
      },
      {
        "addr": "1429ad676",
        "instruction": "push r15"
      },
      {
        "addr": "1429ad678",
        "instruction": "push r14"
      },
      {
        "addr": "1429ad67a",
        "instruction": "push rsi"
      },
      {
        "addr": "1429ad67b",
        "instruction": "push rdi"
      },
      {
        "addr": "1429ad67c",
        "instruction": "push rbx"
      },
      {
        "addr": "1429ad67d",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "1429ad681",
        "instruction": "lea rbp, [rdx+70h]"
      },
      {
        "addr": "1429ad685",
        "instruction": "mov rcx, [rbp+30h+var_38]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429ad689",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "1429ad68e",
        "instruction": "nop"
      },
      {
        "addr": "1429ad68f",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "1429ad693",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429ad694",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429ad695",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429ad696",
        "instruction": "pop r14"
      },
      {
        "addr": "1429ad698",
        "instruction": "pop r15"
      },
      {
        "addr": "1429ad69a",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429ad69b",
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
        "name": "var_78",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x38",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_58",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0x58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_38",
        "offset": "0x68",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_30",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "int",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "unsigned __int8 **"
      },
      {
        "name": "arg2",
        "type": "__int64 *"
      }
    ]
  },
  "instruction_count": 220,
  "total_instructions": 220,
  "cursor": {
    "done": true
  }
}
```
