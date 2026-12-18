# NetherNet resumed assembly-14296cc60-0

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x14296CC60",
  "asm": {
    "name": "sub_14296CC60",
    "start_ea": "0x14296cc60",
    "segment": ".text",
    "lines": [
      {
        "addr": "14296cc60",
        "instruction": "push rbp",
        "label": "sub_14296CC60"
      },
      {
        "addr": "14296cc61",
        "instruction": "push rsi"
      },
      {
        "addr": "14296cc62",
        "instruction": "push rdi"
      },
      {
        "addr": "14296cc63",
        "instruction": "push rbx"
      },
      {
        "addr": "14296cc64",
        "instruction": "sub rsp, 0F8h"
      },
      {
        "addr": "14296cc6b",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14296cc73",
        "instruction": "mov [rbp+90h+var_20], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14296cc7b",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "14296cc7e",
        "instruction": "mov rcx, [rcx+278h]"
      },
      {
        "addr": "14296cc85",
        "instruction": "mov qword ptr [rsi+278h], 0"
      },
      {
        "addr": "14296cc90",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14296cc93",
        "instruction": "jz short loc_14296CCA6",
        "refs": [
          {
            "addr": "0x14296cca6",
            "name": "loc_14296CCA6"
          }
        ]
      },
      {
        "addr": "14296cc95",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14296cc98",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14296cc9b",
        "instruction": "mov edx, 1"
      },
      {
        "addr": "14296cca0",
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
        "addr": "14296cca6",
        "instruction": "lea rcx, [rsi+30h]",
        "label": "loc_14296CCA6"
      },
      {
        "addr": "14296ccaa",
        "instruction": "call sub_140052520",
        "refs": [
          {
            "addr": "0x140052520",
            "name": "sub_140052520"
          }
        ]
      },
      {
        "addr": "14296ccaf",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "14296ccb2",
        "instruction": "movzx r9d, word ptr [rsi+2E8h]"
      },
      {
        "addr": "14296ccba",
        "instruction": "mov r8, [rsi+2E0h]"
      },
      {
        "addr": "14296ccc1",
        "instruction": "lea rcx, [rbp+90h+var_C8]"
      },
      {
        "addr": "14296ccc5",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14296ccc8",
        "instruction": "call sub_14296D020",
        "refs": [
          {
            "addr": "0x14296d020",
            "name": "sub_14296D020"
          }
        ]
      },
      {
        "addr": "14296cccd",
        "instruction": "movzx eax, [rbp+90h+var_B8]"
      },
      {
        "addr": "14296ccd1",
        "instruction": "test al, al"
      },
      {
        "addr": "14296ccd3",
        "instruction": "jz loc_14296CDC1",
        "refs": [
          {
            "addr": "0x14296cdc1",
            "name": "loc_14296CDC1"
          }
        ]
      },
      {
        "addr": "14296ccd9",
        "instruction": "cmp al, 1"
      },
      {
        "addr": "14296ccdb",
        "instruction": "jnz loc_14296CF54",
        "refs": [
          {
            "addr": "0x14296cf54",
            "name": "loc_14296CF54"
          }
        ]
      },
      {
        "addr": "14296cce1",
        "instruction": "movups xmm0, [rbp+90h+var_C8]"
      },
      {
        "addr": "14296cce5",
        "instruction": "movaps [rbp+90h+var_40], xmm0"
      },
      {
        "addr": "14296cce9",
        "instruction": "mov dword ptr [rbp+90h+Src], 64h ; 'd'"
      },
      {
        "addr": "14296ccf0",
        "instruction": "lea rax, off_1502723F0",
        "refs": [
          {
            "addr": "0x1502723f0",
            "name": "off_1502723F0"
          }
        ]
      },
      {
        "addr": "14296ccf7",
        "instruction": "mov [rbp+90h+var_A8], rax"
      },
      {
        "addr": "14296ccfb",
        "instruction": "mov rcx, qword ptr [rbp+90h+var_40+8]"
      },
      {
        "addr": "14296ccff",
        "instruction": "mov edx, dword ptr [rbp+90h+var_40]"
      },
      {
        "addr": "14296cd02",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14296cd05",
        "instruction": "mov rax, [rax+28h]"
      },
      {
        "addr": "14296cd09",
        "instruction": "lea r8, [rbp+90h+Src]"
      },
      {
        "addr": "14296cd0d",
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
        "addr": "14296cd13",
        "instruction": "test al, al"
      },
      {
        "addr": "14296cd15",
        "instruction": "jnz short loc_14296CD38",
        "refs": [
          {
            "addr": "0x14296cd38",
            "name": "loc_14296CD38"
          }
        ]
      },
      {
        "addr": "14296cd17",
        "instruction": "mov rcx, [rbp+90h+var_A8]"
      },
      {
        "addr": "14296cd1b",
        "instruction": "mov r8d, dword ptr [rbp+90h+Src]"
      },
      {
        "addr": "14296cd1f",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14296cd22",
        "instruction": "mov rax, [rax+20h]"
      },
      {
        "addr": "14296cd26",
        "instruction": "lea rdx, [rbp+90h+var_40]"
      },
      {
        "addr": "14296cd2a",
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
        "addr": "14296cd30",
        "instruction": "test al, al"
      },
      {
        "addr": "14296cd32",
        "instruction": "jz loc_14296CF48",
        "refs": [
          {
            "addr": "0x14296cf48",
            "name": "loc_14296CF48"
          }
        ]
      },
      {
        "addr": "14296cd38",
        "instruction": "movzx eax, word ptr [rsi+2E8h]",
        "label": "loc_14296CD38"
      },
      {
        "addr": "14296cd3f",
        "instruction": "mov dword ptr [rbp+90h+var_60], eax"
      },
      {
        "addr": "14296cd42",
        "instruction": "mov [rbp+90h+Src], 2"
      },
      {
        "addr": "14296cd4a",
        "instruction": "lea rax, [rbp+90h+var_60]"
      },
      {
        "addr": "14296cd4e",
        "instruction": "mov [rbp+90h+var_A8], rax"
      },
      {
        "addr": "14296cd52",
        "instruction": "lea rax, aLanPortAlready; \"[LAN] port {} already occupied, trying \"...",
        "refs": [
          {
            "addr": "0x1508037e3",
            "name": "aLanPortAlready",
            "string": "[LAN] port {} already occupied, trying ephemeral port"
          }
        ]
      },
      {
        "addr": "14296cd59",
        "instruction": "mov [rbp+90h+var_50], rax"
      },
      {
        "addr": "14296cd5d",
        "instruction": "mov [rbp+90h+var_48], 35h ; '5'"
      },
      {
        "addr": "14296cd65",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "14296cd68",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "14296cd6c",
        "instruction": "mov r10, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "14296cd73",
        "instruction": "mov [rbp+90h+var_21], 0"
      },
      {
        "addr": "14296cd77",
        "instruction": "lea r8, [rbp+90h+var_50]",
        "label": "loc_14296CD77"
      },
      {
        "addr": "14296cd7b",
        "instruction": "lea r9, [rbp+90h+Src]"
      },
      {
        "addr": "14296cd7f",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14296cd82",
        "instruction": "mov edx, 3"
      },
      {
        "addr": "14296cd87",
        "instruction": "call r10 ; _guard_dispatch_icall_nop",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          }
        ]
      },
      {
        "addr": "14296cd8a",
        "instruction": "nop"
      },
      {
        "addr": "14296cd8b",
        "instruction": "mov r8, [rsi+2E0h]"
      },
      {
        "addr": "14296cd92",
        "instruction": "mov [rbp+90h+var_21], 0"
      },
      {
        "addr": "14296cd96",
        "instruction": "lea rcx, [rbp+90h+Src]"
      },
      {
        "addr": "14296cd9a",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "14296cd9d",
        "instruction": "xor r9d, r9d"
      },
      {
        "addr": "14296cda0",
        "instruction": "call sub_14296D020",
        "refs": [
          {
            "addr": "0x14296d020",
            "name": "sub_14296D020"
          }
        ]
      },
      {
        "addr": "14296cda5",
        "instruction": "nop"
      },
      {
        "addr": "14296cda6",
        "instruction": "movzx eax, byte ptr [rbp+90h+var_A0]"
      },
      {
        "addr": "14296cdaa",
        "instruction": "test eax, eax"
      },
      {
        "addr": "14296cdac",
        "instruction": "jz short loc_14296CDC7",
        "refs": [
          {
            "addr": "0x14296cdc7",
            "name": "loc_14296CDC7"
          }
        ]
      },
      {
        "addr": "14296cdae",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "14296cdb1",
        "instruction": "jz loc_14296CF48",
        "refs": [
          {
            "addr": "0x14296cf48",
            "name": "loc_14296CF48"
          }
        ]
      },
      {
        "addr": "14296cdb7",
        "instruction": "mov [rbp+90h+var_21], 0"
      },
      {
        "addr": "14296cdbb",
        "instruction": "call sub_1408D2AB0",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      },
      {
        "addr": "14296cdc1",
        "instruction": "mov rcx, qword ptr [rbp+90h+var_C8]",
        "label": "loc_14296CDC1"
      },
      {
        "addr": "14296cdc5",
        "instruction": "jmp short loc_14296CDCB",
        "refs": [
          {
            "addr": "0x14296cdcb",
            "name": "loc_14296CDCB"
          }
        ]
      },
      {
        "addr": "14296cdc7",
        "instruction": "mov rcx, [rbp+90h+Src]",
        "label": "loc_14296CDC7"
      },
      {
        "addr": "14296cdcb",
        "instruction": "mov qword ptr [rbp+90h+var_C8], 0",
        "label": "loc_14296CDCB"
      },
      {
        "addr": "14296cdd3",
        "instruction": "mov rdx, [rsi+278h]"
      },
      {
        "addr": "14296cdda",
        "instruction": "mov [rsi+278h], rcx"
      },
      {
        "addr": "14296cde1",
        "instruction": "test rdx, rdx"
      },
      {
        "addr": "14296cde4",
        "instruction": "jz short loc_14296CE01",
        "refs": [
          {
            "addr": "0x14296ce01",
            "name": "loc_14296CE01"
          }
        ]
      },
      {
        "addr": "14296cde6",
        "instruction": "mov rax, [rdx]"
      },
      {
        "addr": "14296cde9",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14296cdec",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "14296cdef",
        "instruction": "mov edx, 1"
      },
      {
        "addr": "14296cdf4",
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
        "addr": "14296cdfa",
        "instruction": "mov rcx, [rsi+278h]"
      },
      {
        "addr": "14296ce01",
        "instruction": "mov [rbp+90h+var_E8], rsi",
        "label": "loc_14296CE01"
      },
      {
        "addr": "14296ce05",
        "instruction": "lea rax, sub_1429A6370",
        "refs": [
          {
            "addr": "0x1429a6370",
            "name": "sub_1429A6370"
          }
        ]
      },
      {
        "addr": "14296ce0c",
        "instruction": "mov [rbp+90h+var_D0], rax"
      },
      {
        "addr": "14296ce10",
        "instruction": "lea rax, sub_1429A61F0",
        "refs": [
          {
            "addr": "0x1429a61f0",
            "name": "sub_1429A61F0"
          }
        ]
      },
      {
        "addr": "14296ce17",
        "instruction": "mov [rbp+90h+var_D8], rax"
      },
      {
        "addr": "14296ce1b",
        "instruction": "mov [rbp+90h+var_21], 1"
      },
      {
        "addr": "14296ce1f",
        "instruction": "lea r8, [rbp+90h+var_E8]",
        "label": "loc_14296CE1F"
      },
      {
        "addr": "14296ce23",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "14296ce26",
        "instruction": "call sub_140078170",
        "refs": [
          {
            "addr": "0x140078170",
            "name": "sub_140078170"
          }
        ]
      },
      {
        "addr": "14296ce2b",
        "instruction": "nop"
      },
      {
        "addr": "14296ce2c",
        "instruction": "mov rcx, [rsi+278h]"
      },
      {
        "addr": "14296ce33",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14296ce36",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14296ce3a",
        "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "14296ce41",
        "instruction": "mov [rbp+90h+var_21], 1"
      },
      {
        "addr": "14296ce45",
        "instruction": "lea rdx, [rbp+90h+Src]"
      },
      {
        "addr": "14296ce49",
        "instruction": "call r8 ; _guard_dispatch_icall_nop",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          }
        ]
      },
      {
        "addr": "14296ce4c",
        "instruction": "nop"
      },
      {
        "addr": "14296ce4d",
        "instruction": "lea rdi, [rsi+280h]"
      },
      {
        "addr": "14296ce54",
        "instruction": "lea rdx, [rbp+90h+Src]; Src",
        "label": "loc_14296CE54",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14296ce58",
        "instruction": "mov rcx, rdi; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296ce5b",
        "instruction": "call sub_14006F530",
        "refs": [
          {
            "addr": "0x14006f530",
            "name": "sub_14006F530"
          }
        ]
      },
      {
        "addr": "14296ce60",
        "instruction": "nop"
      },
      {
        "addr": "14296ce61",
        "instruction": "mov rax, [rbp+90h+var_98]"
      },
      {
        "addr": "14296ce65",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "14296ce69",
        "instruction": "jb short loc_14296CEA0",
        "refs": [
          {
            "addr": "0x14296cea0",
            "name": "loc_14296CEA0"
          }
        ]
      },
      {
        "addr": "14296ce6b",
        "instruction": "mov rcx, [rbp+90h+Src]"
      },
      {
        "addr": "14296ce6f",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "14296ce73",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "14296ce7a",
        "instruction": "jb short loc_14296CE9B",
        "refs": [
          {
            "addr": "0x14296ce9b",
            "name": "loc_14296CE9B"
          }
        ]
      },
      {
        "addr": "14296ce7c",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "14296ce80",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "14296ce84",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "14296ce87",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14296ce8b",
        "instruction": "jnb loc_14296CF5E",
        "refs": [
          {
            "addr": "0x14296cf5e",
            "name": "loc_14296CF5E"
          }
        ]
      },
      {
        "addr": "14296ce91",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "14296ce95",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14296ce98",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14296ce9b",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14296CE9B",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14296cea0",
        "instruction": "mov [rbp+90h+var_21], 1",
        "label": "loc_14296CEA0"
      },
      {
        "addr": "14296cea4",
        "instruction": "lea rbx, [rbp+90h+Src]",
        "label": "loc_14296CEA4"
      },
      {
        "addr": "14296cea8",
        "instruction": "mov rcx, rdi; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14296ceab",
        "instruction": "mov rdx, rbx; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296ceae",
        "instruction": "call sub_14006FCF0",
        "refs": [
          {
            "addr": "0x14006fcf0",
            "name": "sub_14006FCF0"
          }
        ]
      },
      {
        "addr": "14296ceb3",
        "instruction": "nop"
      },
      {
        "addr": "14296ceb4",
        "instruction": "mov rax, [rbp+90h+var_A0]"
      },
      {
        "addr": "14296ceb8",
        "instruction": "cmp [rbp+90h+var_98], 10h"
      },
      {
        "addr": "14296cebd",
        "instruction": "jb short loc_14296CEC3",
        "refs": [
          {
            "addr": "0x14296cec3",
            "name": "loc_14296CEC3"
          }
        ]
      },
      {
        "addr": "14296cebf",
        "instruction": "mov rbx, [rbp+90h+Src]"
      },
      {
        "addr": "14296cec3",
        "instruction": "mov [rbp+90h+var_50], rbx",
        "label": "loc_14296CEC3"
      },
      {
        "addr": "14296cec7",
        "instruction": "mov [rbp+90h+var_48], rax"
      },
      {
        "addr": "14296cecb",
        "instruction": "mov [rbp+90h+var_60], 0Dh"
      },
      {
        "addr": "14296ced3",
        "instruction": "lea rax, [rbp+90h+var_50]"
      },
      {
        "addr": "14296ced7",
        "instruction": "mov [rbp+90h+var_58], rax"
      },
      {
        "addr": "14296cedb",
        "instruction": "lea rax, aLanListeningOn; \"[LAN] listening on {}\"",
        "refs": [
          {
            "addr": "0x1507dd752",
            "name": "aLanListeningOn",
            "string": "[LAN] listening on {}"
          }
        ]
      },
      {
        "addr": "14296cee2",
        "instruction": "mov qword ptr [rbp+90h+var_40], rax"
      },
      {
        "addr": "14296cee6",
        "instruction": "mov qword ptr [rbp+90h+var_40+8], 15h"
      },
      {
        "addr": "14296ceee",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "14296cef1",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "14296cef5",
        "instruction": "lea r8, [rbp+90h+var_40]",
        "label": "loc_14296CEF5"
      },
      {
        "addr": "14296cef9",
        "instruction": "lea r9, [rbp+90h+var_60]"
      },
      {
        "addr": "14296cefd",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14296cf00",
        "instruction": "mov edx, 4"
      },
      {
        "addr": "14296cf05",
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
        "addr": "14296cf0b",
        "instruction": "nop"
      },
      {
        "addr": "14296cf0c",
        "instruction": "mov rax, [rbp+90h+var_98]"
      },
      {
        "addr": "14296cf10",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "14296cf14",
        "instruction": "jb short loc_14296CF48",
        "refs": [
          {
            "addr": "0x14296cf48",
            "name": "loc_14296CF48"
          }
        ]
      },
      {
        "addr": "14296cf16",
        "instruction": "mov rcx, [rbp+90h+Src]"
      },
      {
        "addr": "14296cf1a",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "14296cf1e",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "14296cf25",
        "instruction": "jb short loc_14296CF42",
        "refs": [
          {
            "addr": "0x14296cf42",
            "name": "loc_14296CF42"
          }
        ]
      },
      {
        "addr": "14296cf27",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "14296cf2b",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "14296cf2f",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "14296cf32",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14296cf36",
        "instruction": "jnb short loc_14296CF5E",
        "refs": [
          {
            "addr": "0x14296cf5e",
            "name": "loc_14296CF5E"
          }
        ]
      },
      {
        "addr": "14296cf38",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "14296cf3c",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14296cf3f",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14296cf42",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14296CF42",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14296cf47",
        "instruction": "nop"
      },
      {
        "addr": "14296cf48",
        "instruction": "add rsp, 0F8h",
        "label": "loc_14296CF48"
      },
      {
        "addr": "14296cf4f",
        "instruction": "pop rbx"
      },
      {
        "addr": "14296cf50",
        "instruction": "pop rdi"
      },
      {
        "addr": "14296cf51",
        "instruction": "pop rsi"
      },
      {
        "addr": "14296cf52",
        "instruction": "pop rbp"
      },
      {
        "addr": "14296cf53",
        "instruction": "retn"
      },
      {
        "addr": "14296cf54",
        "instruction": "mov [rbp+90h+var_21], 0",
        "label": "loc_14296CF54"
      },
      {
        "addr": "14296cf58",
        "instruction": "call sub_1408D2AB0",
        "label": "loc_14296CF58",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      },
      {
        "addr": "14296cf5e",
        "instruction": "mov [rsp+110h+Reserved], 0; Reserved",
        "label": "loc_14296CF5E",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "14296cf67",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "14296cf69",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "14296cf6b",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "14296cf6e",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "14296cf71",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "14296cf80",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14296CF80"
      },
      {
        "addr": "14296cf85",
        "instruction": "push rbp"
      },
      {
        "addr": "14296cf86",
        "instruction": "push rsi"
      },
      {
        "addr": "14296cf87",
        "instruction": "push rdi"
      },
      {
        "addr": "14296cf88",
        "instruction": "push rbx"
      },
      {
        "addr": "14296cf89",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "14296cf8d",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14296cf94",
        "instruction": "lea rcx, [rbp+90h+Src]"
      },
      {
        "addr": "14296cf98",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "14296cf9d",
        "instruction": "mov [rbp+90h+var_21], 1"
      },
      {
        "addr": "14296cfa1",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "14296cfa5",
        "instruction": "pop rbx"
      },
      {
        "addr": "14296cfa6",
        "instruction": "pop rdi"
      },
      {
        "addr": "14296cfa7",
        "instruction": "pop rsi"
      },
      {
        "addr": "14296cfa8",
        "instruction": "pop rbp"
      },
      {
        "addr": "14296cfa9",
        "instruction": "retn"
      },
      {
        "addr": "14296cfb0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14296CFB0"
      },
      {
        "addr": "14296cfb5",
        "instruction": "push rbp"
      },
      {
        "addr": "14296cfb6",
        "instruction": "push rsi"
      },
      {
        "addr": "14296cfb7",
        "instruction": "push rdi"
      },
      {
        "addr": "14296cfb8",
        "instruction": "push rbx"
      },
      {
        "addr": "14296cfb9",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "14296cfbd",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14296cfc4",
        "instruction": "lea rcx, [rbp+90h+Src]"
      },
      {
        "addr": "14296cfc8",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "14296cfcd",
        "instruction": "mov [rbp+90h+var_21], 1"
      },
      {
        "addr": "14296cfd1",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "14296cfd5",
        "instruction": "pop rbx"
      },
      {
        "addr": "14296cfd6",
        "instruction": "pop rdi"
      },
      {
        "addr": "14296cfd7",
        "instruction": "pop rsi"
      },
      {
        "addr": "14296cfd8",
        "instruction": "pop rbp"
      },
      {
        "addr": "14296cfd9",
        "instruction": "retn"
      },
      {
        "addr": "14296cfe0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_14296CFE0"
      },
      {
        "addr": "14296cfe5",
        "instruction": "push rbp"
      },
      {
        "addr": "14296cfe6",
        "instruction": "push rsi"
      },
      {
        "addr": "14296cfe7",
        "instruction": "push rdi"
      },
      {
        "addr": "14296cfe8",
        "instruction": "push rbx"
      },
      {
        "addr": "14296cfe9",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "14296cfed",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14296cff4",
        "instruction": "cmp [rbp+90h+var_21], 1"
      },
      {
        "addr": "14296cff8",
        "instruction": "jnz short loc_14296D015",
        "refs": [
          {
            "addr": "0x14296d015",
            "name": "loc_14296D015"
          }
        ]
      },
      {
        "addr": "14296cffa",
        "instruction": "mov rcx, qword ptr [rbp+90h+var_C8]"
      },
      {
        "addr": "14296cffe",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "14296d001",
        "instruction": "jz short loc_14296D015",
        "refs": [
          {
            "addr": "0x14296d015",
            "name": "loc_14296D015"
          }
        ]
      },
      {
        "addr": "14296d003",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "14296d006",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14296d009",
        "instruction": "mov edx, 1"
      },
      {
        "addr": "14296d00e",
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
        "name": "var_E8",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x48",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x58",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "Src",
        "offset": "0x60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0xc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_48",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0xd0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_21",
        "offset": "0xef",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_20",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x118",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x128",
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
  "instruction_count": 240,
  "total_instructions": 247,
  "cursor": {
    "next": 240
  }
}
```
