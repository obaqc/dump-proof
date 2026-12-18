# NetherNet resumed assembly-1429683b0-0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x1429683B0",
  "asm": {
    "name": "sub_1429683B0",
    "start_ea": "0x1429683b0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429683b0",
        "instruction": "push r15",
        "label": "sub_1429683B0"
      },
      {
        "addr": "1429683b2",
        "instruction": "push r14"
      },
      {
        "addr": "1429683b4",
        "instruction": "push r13"
      },
      {
        "addr": "1429683b6",
        "instruction": "push r12"
      },
      {
        "addr": "1429683b8",
        "instruction": "push rsi"
      },
      {
        "addr": "1429683b9",
        "instruction": "push rdi"
      },
      {
        "addr": "1429683ba",
        "instruction": "push rbp"
      },
      {
        "addr": "1429683bb",
        "instruction": "push rbx"
      },
      {
        "addr": "1429683bc",
        "instruction": "sub rsp, 0C8h"
      },
      {
        "addr": "1429683c3",
        "instruction": "mov r15, r8"
      },
      {
        "addr": "1429683c6",
        "instruction": "mov rsi, rdx"
      },
      {
        "addr": "1429683c9",
        "instruction": "mov rbx, rcx"
      },
      {
        "addr": "1429683cc",
        "instruction": "mov rax, cs:__security_cookie",
        "refs": [
          {
            "addr": "0x1538c5280",
            "name": "__security_cookie"
          }
        ]
      },
      {
        "addr": "1429683d3",
        "instruction": "xor rax, rsp"
      },
      {
        "addr": "1429683d6",
        "instruction": "mov [rsp+108h+var_48], rax"
      },
      {
        "addr": "1429683de",
        "instruction": "call sub_1400574A0",
        "refs": [
          {
            "addr": "0x1400574a0",
            "name": "sub_1400574A0"
          }
        ]
      },
      {
        "addr": "1429683e3",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429683e6",
        "instruction": "call sub_14005E7C0",
        "refs": [
          {
            "addr": "0x14005e7c0",
            "name": "sub_14005E7C0"
          }
        ]
      },
      {
        "addr": "1429683eb",
        "instruction": "movsxd rdi, eax"
      },
      {
        "addr": "1429683ee",
        "instruction": "cmp [r15+8], rdi"
      },
      {
        "addr": "1429683f2",
        "instruction": "jb loc_14296855C",
        "refs": [
          {
            "addr": "0x14296855c",
            "name": "loc_14296855C"
          }
        ]
      },
      {
        "addr": "1429683f8",
        "instruction": "mov rcx, [rbx+8]"
      },
      {
        "addr": "1429683fc",
        "instruction": "call sub_140062040",
        "refs": [
          {
            "addr": "0x140062040",
            "name": "sub_140062040"
          }
        ]
      },
      {
        "addr": "142968401",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "142968404",
        "instruction": "jnz loc_14296855C",
        "refs": [
          {
            "addr": "0x14296855c",
            "name": "loc_14296855C"
          }
        ]
      },
      {
        "addr": "14296840a",
        "instruction": "mov r14, [rbx+10h]"
      },
      {
        "addr": "14296840e",
        "instruction": "call sub_140069E40",
        "refs": [
          {
            "addr": "0x140069e40",
            "name": "sub_140069E40"
          }
        ]
      },
      {
        "addr": "142968413",
        "instruction": "mov rcx, [rbx+8]; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142968417",
        "instruction": "mov [rsp+108h+var_E8], r14; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296841c",
        "instruction": "mov rdx, rax; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "14296841f",
        "instruction": "xor r8d, r8d; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142968422",
        "instruction": "mov r9, r14; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142968425",
        "instruction": "call sub_140063CA0",
        "refs": [
          {
            "addr": "0x140063ca0",
            "name": "sub_140063CA0"
          }
        ]
      },
      {
        "addr": "14296842a",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "14296842d",
        "instruction": "jnz loc_14296855C",
        "refs": [
          {
            "addr": "0x14296855c",
            "name": "loc_14296855C"
          }
        ]
      },
      {
        "addr": "142968433",
        "instruction": "mov rdx, [r15]; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142968436",
        "instruction": "lea rcx, [rsp+108h+var_88]; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296843e",
        "instruction": "mov r8, rdi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142968441",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "142968446",
        "instruction": "lea r14, [rbx+28h]"
      },
      {
        "addr": "14296844a",
        "instruction": "mov rdx, [r15+8]"
      },
      {
        "addr": "14296844e",
        "instruction": "mov rax, [rbx+28h]"
      },
      {
        "addr": "142968452",
        "instruction": "mov rcx, [rbx+30h]; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142968456",
        "instruction": "mov r9, rcx"
      },
      {
        "addr": "142968459",
        "instruction": "sub r9, rax"
      },
      {
        "addr": "14296845c",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "14296845f",
        "instruction": "sub r8, r9; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142968462",
        "instruction": "jnb short loc_14296846D",
        "refs": [
          {
            "addr": "0x14296846d",
            "name": "loc_14296846D"
          }
        ]
      },
      {
        "addr": "142968464",
        "instruction": "add rax, rdx"
      },
      {
        "addr": "142968467",
        "instruction": "mov [rbx+30h], rax"
      },
      {
        "addr": "14296846b",
        "instruction": "jmp short loc_142968499",
        "refs": [
          {
            "addr": "0x142968499",
            "name": "loc_142968499"
          }
        ]
      },
      {
        "addr": "14296846d",
        "instruction": "jbe short loc_142968499",
        "label": "loc_14296846D",
        "refs": [
          {
            "addr": "0x142968499",
            "name": "loc_142968499"
          }
        ]
      },
      {
        "addr": "14296846f",
        "instruction": "mov r9, [rbx+38h]"
      },
      {
        "addr": "142968473",
        "instruction": "sub r9, rax"
      },
      {
        "addr": "142968476",
        "instruction": "cmp rdx, r9"
      },
      {
        "addr": "142968479",
        "instruction": "jbe short loc_14296848A",
        "refs": [
          {
            "addr": "0x14296848a",
            "name": "loc_14296848A"
          }
        ]
      },
      {
        "addr": "14296847b",
        "instruction": "lea r8, [rsp+108h+var_C8]"
      },
      {
        "addr": "142968480",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142968483",
        "instruction": "call sub_140BA0200",
        "refs": [
          {
            "addr": "0x140ba0200",
            "name": "sub_140BA0200"
          }
        ]
      },
      {
        "addr": "142968488",
        "instruction": "jmp short loc_142968499",
        "refs": [
          {
            "addr": "0x142968499",
            "name": "loc_142968499"
          }
        ]
      },
      {
        "addr": "14296848a",
        "instruction": "lea r12, [rcx+r8]",
        "label": "loc_14296848A"
      },
      {
        "addr": "14296848e",
        "instruction": "xor edx, edx; Val",
        "comments": [
          "Val"
        ]
      },
      {
        "addr": "142968490",
        "instruction": "call memset",
        "refs": [
          {
            "addr": "0x1500cbf40",
            "name": "memset"
          }
        ]
      },
      {
        "addr": "142968495",
        "instruction": "mov [rbx+30h], r12"
      },
      {
        "addr": "142968499",
        "instruction": "mov r9, [r15]",
        "label": "loc_142968499"
      },
      {
        "addr": "14296849c",
        "instruction": "add r9, rdi"
      },
      {
        "addr": "14296849f",
        "instruction": "mov eax, [r15+8]"
      },
      {
        "addr": "1429684a3",
        "instruction": "mov [rsp+108h+var_C8], 0"
      },
      {
        "addr": "1429684ab",
        "instruction": "sub eax, edi"
      },
      {
        "addr": "1429684ad",
        "instruction": "mov rcx, [rbx+8]"
      },
      {
        "addr": "1429684b1",
        "instruction": "mov rdx, [rbx+28h]"
      },
      {
        "addr": "1429684b5",
        "instruction": "mov dword ptr [rsp+108h+var_E8], eax"
      },
      {
        "addr": "1429684b9",
        "instruction": "lea r8, [rsp+108h+var_C8]"
      },
      {
        "addr": "1429684be",
        "instruction": "call sub_140063090",
        "refs": [
          {
            "addr": "0x140063090",
            "name": "sub_140063090"
          }
        ]
      },
      {
        "addr": "1429684c3",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "1429684c6",
        "instruction": "jnz loc_14296855C",
        "refs": [
          {
            "addr": "0x14296855c",
            "name": "loc_14296855C"
          }
        ]
      },
      {
        "addr": "1429684cc",
        "instruction": "movsxd r12, [rsp+108h+var_C8]"
      },
      {
        "addr": "1429684d1",
        "instruction": "mov [rsp+108h+var_C8], 0"
      },
      {
        "addr": "1429684d9",
        "instruction": "mov rdx, [rbx+28h]"
      },
      {
        "addr": "1429684dd",
        "instruction": "add rdx, r12"
      },
      {
        "addr": "1429684e0",
        "instruction": "mov rcx, [rbx+8]"
      },
      {
        "addr": "1429684e4",
        "instruction": "lea r15, [rsp+108h+var_C8]"
      },
      {
        "addr": "1429684e9",
        "instruction": "mov r8, r15"
      },
      {
        "addr": "1429684ec",
        "instruction": "call sub_1400637D0",
        "refs": [
          {
            "addr": "0x1400637d0",
            "name": "sub_1400637D0"
          }
        ]
      },
      {
        "addr": "1429684f1",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "1429684f4",
        "instruction": "jnz short loc_14296855C",
        "refs": [
          {
            "addr": "0x14296855c",
            "name": "loc_14296855C"
          }
        ]
      },
      {
        "addr": "1429684f6",
        "instruction": "movsxd r13, [rsp+108h+var_C8]"
      },
      {
        "addr": "1429684fb",
        "instruction": "add r13, r12"
      },
      {
        "addr": "1429684fe",
        "instruction": "mov r12, [rbx+28h]"
      },
      {
        "addr": "142968502",
        "instruction": "call sub_140069E40",
        "refs": [
          {
            "addr": "0x140069e40",
            "name": "sub_140069E40"
          }
        ]
      },
      {
        "addr": "142968507",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "14296850a",
        "instruction": "call sub_14005E5C0",
        "refs": [
          {
            "addr": "0x14005e5c0",
            "name": "sub_14005E5C0"
          }
        ]
      },
      {
        "addr": "14296850f",
        "instruction": "mov ebp, eax"
      },
      {
        "addr": "142968511",
        "instruction": "mov rbx, [rbx+10h]"
      },
      {
        "addr": "142968515",
        "instruction": "call sub_1400574A0",
        "refs": [
          {
            "addr": "0x1400574a0",
            "name": "sub_1400574A0"
          }
        ]
      },
      {
        "addr": "14296851a",
        "instruction": "mov [rsp+108h+var_E0], r15"
      },
      {
        "addr": "14296851f",
        "instruction": "mov [rsp+108h+var_E8], r13"
      },
      {
        "addr": "142968524",
        "instruction": "mov [rsp+108h+var_D8], 0"
      },
      {
        "addr": "14296852d",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142968530",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "142968533",
        "instruction": "mov r8d, ebp"
      },
      {
        "addr": "142968536",
        "instruction": "mov r9, r12"
      },
      {
        "addr": "142968539",
        "instruction": "call sub_140072BA0",
        "refs": [
          {
            "addr": "0x140072ba0",
            "name": "sub_140072BA0"
          }
        ]
      },
      {
        "addr": "14296853e",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142968541",
        "instruction": "jz short loc_14296855C",
        "refs": [
          {
            "addr": "0x14296855c",
            "name": "loc_14296855C"
          }
        ]
      },
      {
        "addr": "142968543",
        "instruction": "lea rcx, [rsp+108h+var_88]"
      },
      {
        "addr": "14296854b",
        "instruction": "lea rdx, [rsp+108h+var_C8]"
      },
      {
        "addr": "142968550",
        "instruction": "mov r8, rdi"
      },
      {
        "addr": "142968553",
        "instruction": "call sub_140072FB0",
        "refs": [
          {
            "addr": "0x140072fb0",
            "name": "sub_140072FB0"
          }
        ]
      },
      {
        "addr": "142968558",
        "instruction": "test eax, eax"
      },
      {
        "addr": "14296855a",
        "instruction": "jz short loc_1429685A0",
        "refs": [
          {
            "addr": "0x1429685a0",
            "name": "loc_1429685A0"
          }
        ]
      },
      {
        "addr": "14296855c",
        "instruction": "call sub_140068F30",
        "label": "loc_14296855C",
        "refs": [
          {
            "addr": "0x140068f30",
            "name": "sub_140068F30"
          }
        ]
      },
      {
        "addr": "142968561",
        "instruction": "mov [rsi], eax"
      },
      {
        "addr": "142968563",
        "instruction": "lea rax, off_1538F9C90",
        "refs": [
          {
            "addr": "0x1538f9c90",
            "name": "off_1538F9C90"
          }
        ]
      },
      {
        "addr": "14296856a",
        "instruction": "mov [rsi+8], rax"
      },
      {
        "addr": "14296856e",
        "instruction": "mov byte ptr [rsi+10h], 1"
      },
      {
        "addr": "142968572",
        "instruction": "mov rax, [rsp+108h+var_48]",
        "label": "loc_142968572"
      },
      {
        "addr": "14296857a",
        "instruction": "xor rax, rsp"
      },
      {
        "addr": "14296857d",
        "instruction": "mov rcx, cs:__security_cookie",
        "refs": [
          {
            "addr": "0x1538c5280",
            "name": "__security_cookie"
          }
        ]
      },
      {
        "addr": "142968584",
        "instruction": "cmp rcx, rax"
      },
      {
        "addr": "142968587",
        "instruction": "jnz short loc_1429685B0",
        "refs": [
          {
            "addr": "0x1429685b0",
            "name": "loc_1429685B0"
          }
        ]
      },
      {
        "addr": "142968589",
        "instruction": "mov rax, rsi"
      },
      {
        "addr": "14296858c",
        "instruction": "add rsp, 0C8h"
      },
      {
        "addr": "142968593",
        "instruction": "pop rbx"
      },
      {
        "addr": "142968594",
        "instruction": "pop rbp"
      },
      {
        "addr": "142968595",
        "instruction": "pop rdi"
      },
      {
        "addr": "142968596",
        "instruction": "pop rsi"
      },
      {
        "addr": "142968597",
        "instruction": "pop r12"
      },
      {
        "addr": "142968599",
        "instruction": "pop r13"
      },
      {
        "addr": "14296859b",
        "instruction": "pop r14"
      },
      {
        "addr": "14296859d",
        "instruction": "pop r15"
      },
      {
        "addr": "14296859f",
        "instruction": "retn"
      },
      {
        "addr": "1429685a0",
        "instruction": "mov rax, [r14]",
        "label": "loc_1429685A0"
      },
      {
        "addr": "1429685a3",
        "instruction": "mov [rsi], rax"
      },
      {
        "addr": "1429685a6",
        "instruction": "mov [rsi+8], r13"
      },
      {
        "addr": "1429685aa",
        "instruction": "mov byte ptr [rsi+10h], 0"
      },
      {
        "addr": "1429685ae",
        "instruction": "jmp short loc_142968572",
        "refs": [
          {
            "addr": "0x142968572",
            "name": "loc_142968572"
          }
        ]
      },
      {
        "addr": "1429685b0",
        "instruction": "mov rcx, [rsp+108h+var_48]",
        "label": "loc_1429685B0"
      },
      {
        "addr": "1429685b8",
        "instruction": "xor rcx, rsp; StackCookie",
        "comments": [
          "StackCookie"
        ]
      },
      {
        "addr": "1429685bb",
        "instruction": "call __security_check_cookie",
        "refs": [
          {
            "addr": "0x1500c4870",
            "name": "__security_check_cookie"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "var_E8",
        "offset": "0x20",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_E0",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x40",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_88",
        "offset": "0x80",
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
        "name": "__return_address",
        "offset": "0x108",
        "size": "0x8",
        "type": "_UNKNOWN *"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD *"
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
  "instruction_count": 140,
  "total_instructions": 140,
  "cursor": {
    "done": true
  }
}
```
