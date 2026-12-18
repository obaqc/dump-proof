# Sender connection handoff assembly

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "addr": "0x142B713F0",
  "asm": {
    "name": "sub_142B713F0",
    "start_ea": "0x142b713f0",
    "segment": ".text",
    "lines": [
      {
        "addr": "142b713f0",
        "instruction": "push rbp",
        "label": "sub_142B713F0"
      },
      {
        "addr": "142b713f1",
        "instruction": "push r15"
      },
      {
        "addr": "142b713f3",
        "instruction": "push r14"
      },
      {
        "addr": "142b713f5",
        "instruction": "push r13"
      },
      {
        "addr": "142b713f7",
        "instruction": "push r12"
      },
      {
        "addr": "142b713f9",
        "instruction": "push rsi"
      },
      {
        "addr": "142b713fa",
        "instruction": "push rdi"
      },
      {
        "addr": "142b713fb",
        "instruction": "push rbx"
      },
      {
        "addr": "142b713fc",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142b71400",
        "instruction": "lea rbp, [rsp+50h]"
      },
      {
        "addr": "142b71405",
        "instruction": "mov [rbp+40h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142b7140d",
        "instruction": "mov rsi, r9"
      },
      {
        "addr": "142b71410",
        "instruction": "mov rdi, r8"
      },
      {
        "addr": "142b71413",
        "instruction": "mov rbx, rdx"
      },
      {
        "addr": "142b71416",
        "instruction": "mov r14, rcx"
      },
      {
        "addr": "142b71419",
        "instruction": "mov rax, [rcx+130h]"
      },
      {
        "addr": "142b71420",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142b71423",
        "instruction": "jz short loc_142B71448",
        "refs": [
          {
            "addr": "0x142b71448",
            "name": "loc_142B71448"
          }
        ]
      },
      {
        "addr": "142b71425",
        "instruction": "cmp byte ptr [rax], 1"
      },
      {
        "addr": "142b71428",
        "instruction": "jnz short loc_142B71448",
        "refs": [
          {
            "addr": "0x142b71448",
            "name": "loc_142B71448"
          }
        ]
      },
      {
        "addr": "142b7142a",
        "instruction": "mov rcx, [r14+140h]"
      },
      {
        "addr": "142b71431",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142b71434",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142b71438",
        "instruction": "mov r9d, [rsi+10h]"
      },
      {
        "addr": "142b7143c",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "142b7143f",
        "instruction": "mov r8, rdi"
      },
      {
        "addr": "142b71442",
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
        "addr": "142b71448",
        "instruction": "lea r12, stru_1539D87D0",
        "label": "loc_142B71448",
        "refs": [
          {
            "addr": "0x1539d87d0",
            "name": "stru_1539D87D0"
          }
        ]
      },
      {
        "addr": "142b7144f",
        "instruction": "mov rcx, r12; SRWLock",
        "comments": [
          "SRWLock"
        ]
      },
      {
        "addr": "142b71452",
        "instruction": "call AcquireSRWLockShared",
        "refs": [
          {
            "addr": "0x1500c3e08",
            "name": "AcquireSRWLockShared"
          }
        ]
      },
      {
        "addr": "142b71457",
        "instruction": "lock inc cs:qword_1539D8830",
        "refs": [
          {
            "addr": "0x1539d8830",
            "name": "qword_1539D8830"
          }
        ]
      },
      {
        "addr": "142b7145f",
        "instruction": "mov rcx, r12; SRWLock",
        "comments": [
          "SRWLock"
        ]
      },
      {
        "addr": "142b71462",
        "instruction": "call ReleaseSRWLockShared",
        "refs": [
          {
            "addr": "0x1500c3e2c",
            "name": "ReleaseSRWLockShared"
          }
        ]
      },
      {
        "addr": "142b71467",
        "instruction": "mov rax, qword ptr cs:xmmword_1539D8838",
        "refs": [
          {
            "addr": "0x1539d8838",
            "name": "xmmword_1539D8838"
          }
        ]
      },
      {
        "addr": "142b7146e",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142b71471",
        "instruction": "jz short loc_142B7149F",
        "refs": [
          {
            "addr": "0x142b7149f",
            "name": "loc_142B7149F"
          }
        ]
      },
      {
        "addr": "142b71473",
        "instruction": "cmp byte ptr [rax], 1"
      },
      {
        "addr": "142b71476",
        "instruction": "jnz short loc_142B7149F",
        "refs": [
          {
            "addr": "0x142b7149f",
            "name": "loc_142B7149F"
          }
        ]
      },
      {
        "addr": "142b71478",
        "instruction": "mov rcx, qword ptr cs:xmmword_1539D8838+8"
      },
      {
        "addr": "142b7147f",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "142b71482",
        "instruction": "jz loc_142B71568",
        "refs": [
          {
            "addr": "0x142b71568",
            "name": "loc_142B71568"
          }
        ]
      },
      {
        "addr": "142b71488",
        "instruction": "lock inc dword ptr [rcx+8]"
      },
      {
        "addr": "142b7148c",
        "instruction": "mov rax, qword ptr cs:xmmword_1539D8838",
        "refs": [
          {
            "addr": "0x1539d8838",
            "name": "xmmword_1539D8838"
          }
        ]
      },
      {
        "addr": "142b71493",
        "instruction": "mov r15, qword ptr cs:xmmword_1539D8838+8"
      },
      {
        "addr": "142b7149a",
        "instruction": "jmp loc_142B7156B",
        "refs": [
          {
            "addr": "0x142b7156b",
            "name": "loc_142B7156B"
          }
        ]
      },
      {
        "addr": "142b7149f",
        "instruction": "mov [rbp+40h+SRWLock], 0",
        "label": "loc_142B7149F"
      },
      {
        "addr": "142b714a7",
        "instruction": "mov [rbp+40h+var_60], 0"
      },
      {
        "addr": "142b714ab",
        "instruction": "lea rcx, stru_1539D87D0; SRWLock",
        "comments": [
          "SRWLock"
        ],
        "refs": [
          {
            "addr": "0x1539d87d0",
            "name": "stru_1539D87D0"
          }
        ]
      },
      {
        "addr": "142b714b2",
        "instruction": "call sub_140BA4320",
        "refs": [
          {
            "addr": "0x140ba4320",
            "name": "sub_140BA4320"
          }
        ]
      },
      {
        "addr": "142b714b7",
        "instruction": "mov [rbp+40h+var_70], rsi",
        "label": "loc_142B714B7"
      },
      {
        "addr": "142b714bb",
        "instruction": "cmp [rbp+40h+var_60], 1"
      },
      {
        "addr": "142b714bf",
        "instruction": "jnz short loc_142B714CA",
        "refs": [
          {
            "addr": "0x142b714ca",
            "name": "loc_142B714CA"
          }
        ]
      },
      {
        "addr": "142b714c1",
        "instruction": "mov rcx, [rbp+40h+SRWLock]; SRWLock",
        "comments": [
          "SRWLock"
        ]
      },
      {
        "addr": "142b714c5",
        "instruction": "call sub_140BA4320",
        "refs": [
          {
            "addr": "0x140ba4320",
            "name": "sub_140BA4320"
          }
        ]
      },
      {
        "addr": "142b714ca",
        "instruction": "mov r15, [r14+0C0h]",
        "label": "loc_142B714CA"
      },
      {
        "addr": "142b714d1",
        "instruction": "mov r12, [r14+0C8h]"
      },
      {
        "addr": "142b714d8",
        "instruction": "sub r12, r15"
      },
      {
        "addr": "142b714db",
        "instruction": "jz loc_142B71557",
        "refs": [
          {
            "addr": "0x142b71557",
            "name": "loc_142B71557"
          }
        ]
      },
      {
        "addr": "142b714e1",
        "instruction": "mov r13d, [rbx+0A8h]"
      },
      {
        "addr": "142b714e8",
        "instruction": "sar r12, 3"
      },
      {
        "addr": "142b714ec",
        "instruction": "xor esi, esi"
      },
      {
        "addr": "142b714ee",
        "instruction": "jmp short loc_142B714F8",
        "refs": [
          {
            "addr": "0x142b714f8",
            "name": "loc_142B714F8"
          }
        ]
      },
      {
        "addr": "142b714f0",
        "instruction": "inc rsi",
        "label": "loc_142B714F0"
      },
      {
        "addr": "142b714f3",
        "instruction": "cmp r12, rsi"
      },
      {
        "addr": "142b714f6",
        "instruction": "jz short loc_142B71557",
        "refs": [
          {
            "addr": "0x142b71557",
            "name": "loc_142B71557"
          }
        ]
      },
      {
        "addr": "142b714f8",
        "instruction": "mov r14, [r15+rsi*8]",
        "label": "loc_142B714F8"
      },
      {
        "addr": "142b714fc",
        "instruction": "cmp [r14+0A8h], r13d"
      },
      {
        "addr": "142b71503",
        "instruction": "jnz short loc_142B714F0",
        "refs": [
          {
            "addr": "0x142b714f0",
            "name": "loc_142B714F0"
          }
        ]
      },
      {
        "addr": "142b71505",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142b71508",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "142b7150b",
        "instruction": "call sub_142B644A0",
        "refs": [
          {
            "addr": "0x142b644a0",
            "name": "sub_142B644A0"
          }
        ]
      },
      {
        "addr": "142b71510",
        "instruction": "test al, al"
      },
      {
        "addr": "142b71512",
        "instruction": "jz short loc_142B714F0",
        "refs": [
          {
            "addr": "0x142b714f0",
            "name": "loc_142B714F0"
          }
        ]
      },
      {
        "addr": "142b71514",
        "instruction": "cmp byte ptr [r14+199h], 0"
      },
      {
        "addr": "142b7151c",
        "instruction": "jnz short loc_142B71557",
        "refs": [
          {
            "addr": "0x142b71557",
            "name": "loc_142B71557"
          }
        ]
      },
      {
        "addr": "142b7151e",
        "instruction": "mov rcx, [r14+118h]"
      },
      {
        "addr": "142b71525",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "142b71528",
        "instruction": "jz short loc_142B71557",
        "refs": [
          {
            "addr": "0x142b71557",
            "name": "loc_142B71557"
          }
        ]
      },
      {
        "addr": "142b7152a",
        "instruction": "mov r8d, [rdi+0Ch]"
      },
      {
        "addr": "142b7152e",
        "instruction": "mov r9d, [rdi+28h]"
      },
      {
        "addr": "142b71532",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142b71535",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142b71539",
        "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "142b71540",
        "instruction": "mov rdx, [rbp+40h+var_70]"
      },
      {
        "addr": "142b71544",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142b71548",
        "instruction": "pop rbx"
      },
      {
        "addr": "142b71549",
        "instruction": "pop rdi"
      },
      {
        "addr": "142b7154a",
        "instruction": "pop rsi"
      },
      {
        "addr": "142b7154b",
        "instruction": "pop r12"
      },
      {
        "addr": "142b7154d",
        "instruction": "pop r13"
      },
      {
        "addr": "142b7154f",
        "instruction": "pop r14"
      },
      {
        "addr": "142b71551",
        "instruction": "pop r15"
      },
      {
        "addr": "142b71553",
        "instruction": "pop rbp"
      },
      {
        "addr": "142b71554",
        "instruction": "jmp r10"
      },
      {
        "addr": "142b71557",
        "instruction": "add rsp, 58h",
        "label": "loc_142B71557"
      },
      {
        "addr": "142b7155b",
        "instruction": "pop rbx"
      },
      {
        "addr": "142b7155c",
        "instruction": "pop rdi"
      },
      {
        "addr": "142b7155d",
        "instruction": "pop rsi"
      },
      {
        "addr": "142b7155e",
        "instruction": "pop r12"
      },
      {
        "addr": "142b71560",
        "instruction": "pop r13"
      },
      {
        "addr": "142b71562",
        "instruction": "pop r14"
      },
      {
        "addr": "142b71564",
        "instruction": "pop r15"
      },
      {
        "addr": "142b71566",
        "instruction": "pop rbp"
      },
      {
        "addr": "142b71567",
        "instruction": "retn"
      },
      {
        "addr": "142b71568",
        "instruction": "xor r15d, r15d",
        "label": "loc_142B71568"
      },
      {
        "addr": "142b7156b",
        "instruction": "mov rcx, cs:qword_1539D8848",
        "label": "loc_142B7156B",
        "refs": [
          {
            "addr": "0x1539d8848",
            "name": "qword_1539D8848"
          }
        ]
      },
      {
        "addr": "142b71572",
        "instruction": "mov [rbp+40h+SRWLock], r12"
      },
      {
        "addr": "142b71576",
        "instruction": "mov [rbp+40h+var_60], 1"
      },
      {
        "addr": "142b7157a",
        "instruction": "mov [rbp+40h+var_58], rax"
      },
      {
        "addr": "142b7157e",
        "instruction": "mov [rbp+40h+var_50], r15"
      },
      {
        "addr": "142b71582",
        "instruction": "mov [rbp+40h+var_48], rcx"
      },
      {
        "addr": "142b71586",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142b71589",
        "instruction": "jz short loc_142B715A8",
        "refs": [
          {
            "addr": "0x142b715a8",
            "name": "loc_142B715A8"
          }
        ]
      },
      {
        "addr": "142b7158b",
        "instruction": "cmp byte ptr [rax], 1"
      },
      {
        "addr": "142b7158e",
        "instruction": "jnz short loc_142B715A8",
        "refs": [
          {
            "addr": "0x142b715a8",
            "name": "loc_142B715A8"
          }
        ]
      },
      {
        "addr": "142b71590",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142b71593",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142b71597",
        "instruction": "mov r9d, [rsi+10h]"
      },
      {
        "addr": "142b7159b",
        "instruction": "mov rdx, rbx",
        "label": "loc_142B7159B"
      },
      {
        "addr": "142b7159e",
        "instruction": "mov r8, rdi"
      },
      {
        "addr": "142b715a1",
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
        "addr": "142b715a7",
        "instruction": "nop"
      },
      {
        "addr": "142b715a8",
        "instruction": "lea rax, [rbp+40h+var_58]",
        "label": "loc_142B715A8"
      },
      {
        "addr": "142b715ac",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "142b715af",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "142b715b2",
        "instruction": "test r15, r15"
      },
      {
        "addr": "142b715b5",
        "instruction": "jz loc_142B714B7",
        "refs": [
          {
            "addr": "0x142b714b7",
            "name": "loc_142B714B7"
          }
        ]
      },
      {
        "addr": "142b715bb",
        "instruction": "lock dec dword ptr [r15+8]"
      },
      {
        "addr": "142b715c0",
        "instruction": "jnz short loc_142B715E8",
        "refs": [
          {
            "addr": "0x142b715e8",
            "name": "loc_142B715E8"
          }
        ]
      },
      {
        "addr": "142b715c2",
        "instruction": "mov rax, [r15]"
      },
      {
        "addr": "142b715c5",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142b715c8",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "142b715cb",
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
        "addr": "142b715d1",
        "instruction": "lock dec dword ptr [r15+0Ch]"
      },
      {
        "addr": "142b715d6",
        "instruction": "jnz short loc_142B715E8",
        "refs": [
          {
            "addr": "0x142b715e8",
            "name": "loc_142B715E8"
          }
        ]
      },
      {
        "addr": "142b715d8",
        "instruction": "mov rax, [r15]"
      },
      {
        "addr": "142b715db",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142b715df",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "142b715e2",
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
        "addr": "142b715e8",
        "instruction": "mov r15, [rbp+40h+var_50]",
        "label": "loc_142B715E8"
      },
      {
        "addr": "142b715ec",
        "instruction": "mov [rbp+40h+var_48], 0"
      },
      {
        "addr": "142b715f4",
        "instruction": "test r15, r15"
      },
      {
        "addr": "142b715f7",
        "instruction": "jz loc_142B714B7",
        "refs": [
          {
            "addr": "0x142b714b7",
            "name": "loc_142B714B7"
          }
        ]
      },
      {
        "addr": "142b715fd",
        "instruction": "lock dec dword ptr [r15+8]"
      },
      {
        "addr": "142b71602",
        "instruction": "jnz loc_142B714B7",
        "refs": [
          {
            "addr": "0x142b714b7",
            "name": "loc_142B714B7"
          }
        ]
      },
      {
        "addr": "142b71608",
        "instruction": "mov rax, [r15]"
      },
      {
        "addr": "142b7160b",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142b7160e",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "142b71611",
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
        "addr": "142b71617",
        "instruction": "lock dec dword ptr [r15+0Ch]"
      },
      {
        "addr": "142b7161c",
        "instruction": "jnz loc_142B714B7",
        "refs": [
          {
            "addr": "0x142b714b7",
            "name": "loc_142B714B7"
          }
        ]
      },
      {
        "addr": "142b71622",
        "instruction": "mov rax, [r15]"
      },
      {
        "addr": "142b71625",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142b71629",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "142b7162c",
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
        "addr": "142b71632",
        "instruction": "jmp loc_142B714B7",
        "refs": [
          {
            "addr": "0x142b714b7",
            "name": "loc_142B714B7"
          }
        ]
      },
      {
        "addr": "142b71640",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142B71640"
      },
      {
        "addr": "142b71645",
        "instruction": "push rbp"
      },
      {
        "addr": "142b71646",
        "instruction": "push r15"
      },
      {
        "addr": "142b71648",
        "instruction": "push r14"
      },
      {
        "addr": "142b7164a",
        "instruction": "push r13"
      },
      {
        "addr": "142b7164c",
        "instruction": "push r12"
      },
      {
        "addr": "142b7164e",
        "instruction": "push rsi"
      },
      {
        "addr": "142b7164f",
        "instruction": "push rdi"
      },
      {
        "addr": "142b71650",
        "instruction": "push rbx"
      },
      {
        "addr": "142b71651",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "142b71655",
        "instruction": "lea rbp, [rdx+50h]"
      },
      {
        "addr": "142b71659",
        "instruction": "lea rcx, [rbp+40h+SRWLock]"
      },
      {
        "addr": "142b7165d",
        "instruction": "call sub_1408ADF50",
        "refs": [
          {
            "addr": "0x1408adf50",
            "name": "sub_1408ADF50"
          }
        ]
      },
      {
        "addr": "142b71662",
        "instruction": "nop"
      },
      {
        "addr": "142b71663",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "142b71667",
        "instruction": "pop rbx"
      },
      {
        "addr": "142b71668",
        "instruction": "pop rdi"
      },
      {
        "addr": "142b71669",
        "instruction": "pop rsi"
      },
      {
        "addr": "142b7166a",
        "instruction": "pop r12"
      },
      {
        "addr": "142b7166c",
        "instruction": "pop r13"
      },
      {
        "addr": "142b7166e",
        "instruction": "pop r14"
      },
      {
        "addr": "142b71670",
        "instruction": "pop r15"
      },
      {
        "addr": "142b71672",
        "instruction": "pop rbp"
      },
      {
        "addr": "142b71673",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_70",
        "offset": "0x20",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "SRWLock",
        "offset": "0x28",
        "size": "0x8",
        "type": "PSRWLOCK"
      },
      {
        "name": "var_60",
        "offset": "0x30",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_58",
        "offset": "0x38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0x48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x98",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int128 *",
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
      },
      {
        "name": "arg3",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 180,
  "total_instructions": 180,
  "cursor": {
    "done": true
  }
}
```
