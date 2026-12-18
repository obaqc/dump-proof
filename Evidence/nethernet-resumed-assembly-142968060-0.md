# NetherNet resumed assembly-142968060-0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x142968060",
  "asm": {
    "name": "sub_142968060",
    "start_ea": "0x142968060",
    "segment": ".text",
    "lines": [
      {
        "addr": "142968060",
        "instruction": "push r15",
        "label": "sub_142968060"
      },
      {
        "addr": "142968062",
        "instruction": "push r14"
      },
      {
        "addr": "142968064",
        "instruction": "push r13"
      },
      {
        "addr": "142968066",
        "instruction": "push r12"
      },
      {
        "addr": "142968068",
        "instruction": "push rsi"
      },
      {
        "addr": "142968069",
        "instruction": "push rdi"
      },
      {
        "addr": "14296806a",
        "instruction": "push rbp"
      },
      {
        "addr": "14296806b",
        "instruction": "push rbx"
      },
      {
        "addr": "14296806c",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142968070",
        "instruction": "mov rbx, r8"
      },
      {
        "addr": "142968073",
        "instruction": "mov rsi, rdx"
      },
      {
        "addr": "142968076",
        "instruction": "mov rdi, rcx"
      },
      {
        "addr": "142968079",
        "instruction": "mov rax, cs:__security_cookie",
        "refs": [
          {
            "addr": "0x1538c5280",
            "name": "__security_cookie"
          }
        ]
      },
      {
        "addr": "142968080",
        "instruction": "xor rax, rsp"
      },
      {
        "addr": "142968083",
        "instruction": "mov [rsp+98h+var_48], rax"
      },
      {
        "addr": "142968088",
        "instruction": "mov rcx, [rcx+8]"
      },
      {
        "addr": "14296808c",
        "instruction": "call sub_140062040",
        "refs": [
          {
            "addr": "0x140062040",
            "name": "sub_140062040"
          }
        ]
      },
      {
        "addr": "142968091",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "142968094",
        "instruction": "jnz loc_142968216",
        "refs": [
          {
            "addr": "0x142968216",
            "name": "loc_142968216"
          }
        ]
      },
      {
        "addr": "14296809a",
        "instruction": "mov r14, [rdi+10h]"
      },
      {
        "addr": "14296809e",
        "instruction": "call sub_140069E40",
        "refs": [
          {
            "addr": "0x140069e40",
            "name": "sub_140069E40"
          }
        ]
      },
      {
        "addr": "1429680a3",
        "instruction": "mov rcx, [rdi+8]; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429680a7",
        "instruction": "mov [rsp+98h+var_78], r14; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429680ac",
        "instruction": "mov rdx, rax; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429680af",
        "instruction": "xor r8d, r8d; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429680b2",
        "instruction": "mov r9, r14; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429680b5",
        "instruction": "call sub_140063C30",
        "refs": [
          {
            "addr": "0x140063c30",
            "name": "sub_140063C30"
          }
        ]
      },
      {
        "addr": "1429680ba",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "1429680bd",
        "instruction": "jnz loc_142968216",
        "refs": [
          {
            "addr": "0x142968216",
            "name": "loc_142968216"
          }
        ]
      },
      {
        "addr": "1429680c3",
        "instruction": "call sub_1400574A0",
        "refs": [
          {
            "addr": "0x1400574a0",
            "name": "sub_1400574A0"
          }
        ]
      },
      {
        "addr": "1429680c8",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429680cb",
        "instruction": "call sub_14005E7C0",
        "refs": [
          {
            "addr": "0x14005e7c0",
            "name": "sub_14005E7C0"
          }
        ]
      },
      {
        "addr": "1429680d0",
        "instruction": "mov [rsp+98h+var_5C], eax"
      },
      {
        "addr": "1429680d4",
        "instruction": "lea r14, [rdi+28h]"
      },
      {
        "addr": "1429680d8",
        "instruction": "mov r15, [rbx+8]"
      },
      {
        "addr": "1429680dc",
        "instruction": "call sub_1400574A0",
        "refs": [
          {
            "addr": "0x1400574a0",
            "name": "sub_1400574A0"
          }
        ]
      },
      {
        "addr": "1429680e1",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1429680e4",
        "instruction": "call sub_14005E7C0",
        "refs": [
          {
            "addr": "0x14005e7c0",
            "name": "sub_14005E7C0"
          }
        ]
      },
      {
        "addr": "1429680e9",
        "instruction": "movsxd r12, eax"
      },
      {
        "addr": "1429680ec",
        "instruction": "add r12, r15"
      },
      {
        "addr": "1429680ef",
        "instruction": "mov rcx, [rdi+8]"
      },
      {
        "addr": "1429680f3",
        "instruction": "call sub_14005E230",
        "refs": [
          {
            "addr": "0x14005e230",
            "name": "sub_14005E230"
          }
        ]
      },
      {
        "addr": "1429680f8",
        "instruction": "cdqe"
      },
      {
        "addr": "1429680fa",
        "instruction": "lea rdx, [r12+rax*2]"
      },
      {
        "addr": "1429680fe",
        "instruction": "mov rax, [rdi+28h]"
      },
      {
        "addr": "142968102",
        "instruction": "mov rcx, [rdi+30h]; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142968106",
        "instruction": "mov r9, rcx"
      },
      {
        "addr": "142968109",
        "instruction": "sub r9, rax"
      },
      {
        "addr": "14296810c",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "14296810f",
        "instruction": "sub r8, r9; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142968112",
        "instruction": "jnb short loc_14296811D",
        "refs": [
          {
            "addr": "0x14296811d",
            "name": "loc_14296811D"
          }
        ]
      },
      {
        "addr": "142968114",
        "instruction": "add rax, rdx"
      },
      {
        "addr": "142968117",
        "instruction": "mov [rdi+30h], rax"
      },
      {
        "addr": "14296811b",
        "instruction": "jmp short loc_142968149",
        "refs": [
          {
            "addr": "0x142968149",
            "name": "loc_142968149"
          }
        ]
      },
      {
        "addr": "14296811d",
        "instruction": "jbe short loc_142968149",
        "label": "loc_14296811D",
        "refs": [
          {
            "addr": "0x142968149",
            "name": "loc_142968149"
          }
        ]
      },
      {
        "addr": "14296811f",
        "instruction": "mov r9, [rdi+38h]"
      },
      {
        "addr": "142968123",
        "instruction": "sub r9, rax"
      },
      {
        "addr": "142968126",
        "instruction": "cmp rdx, r9"
      },
      {
        "addr": "142968129",
        "instruction": "jbe short loc_14296813A",
        "refs": [
          {
            "addr": "0x14296813a",
            "name": "loc_14296813A"
          }
        ]
      },
      {
        "addr": "14296812b",
        "instruction": "lea r8, [rsp+98h+var_4C]"
      },
      {
        "addr": "142968130",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142968133",
        "instruction": "call sub_140BA0200",
        "refs": [
          {
            "addr": "0x140ba0200",
            "name": "sub_140BA0200"
          }
        ]
      },
      {
        "addr": "142968138",
        "instruction": "jmp short loc_142968149",
        "refs": [
          {
            "addr": "0x142968149",
            "name": "loc_142968149"
          }
        ]
      },
      {
        "addr": "14296813a",
        "instruction": "lea r15, [rcx+r8]",
        "label": "loc_14296813A"
      },
      {
        "addr": "14296813e",
        "instruction": "xor edx, edx; Val",
        "comments": [
          "Val"
        ]
      },
      {
        "addr": "142968140",
        "instruction": "call memset",
        "refs": [
          {
            "addr": "0x1500cbf40",
            "name": "memset"
          }
        ]
      },
      {
        "addr": "142968145",
        "instruction": "mov [rdi+30h], r15"
      },
      {
        "addr": "142968149",
        "instruction": "mov [rsp+98h+var_58], r14",
        "label": "loc_142968149"
      },
      {
        "addr": "14296814e",
        "instruction": "mov r14, [rdi+28h]"
      },
      {
        "addr": "142968152",
        "instruction": "mov r15, [rbx]"
      },
      {
        "addr": "142968155",
        "instruction": "mov rbp, [rbx+8]"
      },
      {
        "addr": "142968159",
        "instruction": "call sub_140069E40",
        "refs": [
          {
            "addr": "0x140069e40",
            "name": "sub_140069E40"
          }
        ]
      },
      {
        "addr": "14296815e",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142968161",
        "instruction": "call sub_14005E5C0",
        "refs": [
          {
            "addr": "0x14005e5c0",
            "name": "sub_14005E5C0"
          }
        ]
      },
      {
        "addr": "142968166",
        "instruction": "mov r12d, eax"
      },
      {
        "addr": "142968169",
        "instruction": "mov r13, [rdi+10h]"
      },
      {
        "addr": "14296816d",
        "instruction": "call sub_1400574A0",
        "refs": [
          {
            "addr": "0x1400574a0",
            "name": "sub_1400574A0"
          }
        ]
      },
      {
        "addr": "142968172",
        "instruction": "mov [rsp+98h+var_70], r14"
      },
      {
        "addr": "142968177",
        "instruction": "mov [rsp+98h+var_78], rbp"
      },
      {
        "addr": "14296817c",
        "instruction": "mov [rsp+98h+var_68], 0"
      },
      {
        "addr": "142968185",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142968188",
        "instruction": "mov rdx, r13"
      },
      {
        "addr": "14296818b",
        "instruction": "mov r8d, r12d"
      },
      {
        "addr": "14296818e",
        "instruction": "mov r9, r15"
      },
      {
        "addr": "142968191",
        "instruction": "call sub_140072BA0",
        "refs": [
          {
            "addr": "0x140072ba0",
            "name": "sub_140072BA0"
          }
        ]
      },
      {
        "addr": "142968196",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142968199",
        "instruction": "jz short loc_142968216",
        "refs": [
          {
            "addr": "0x142968216",
            "name": "loc_142968216"
          }
        ]
      },
      {
        "addr": "14296819b",
        "instruction": "movsxd r15, [rsp+98h+var_5C]"
      },
      {
        "addr": "1429681a0",
        "instruction": "mov [rsp+98h+var_4C], 0"
      },
      {
        "addr": "1429681a8",
        "instruction": "mov eax, [rbx+8]"
      },
      {
        "addr": "1429681ab",
        "instruction": "mov r9, [rbx]"
      },
      {
        "addr": "1429681ae",
        "instruction": "mov rdx, [rdi+28h]"
      },
      {
        "addr": "1429681b2",
        "instruction": "add rdx, r15"
      },
      {
        "addr": "1429681b5",
        "instruction": "mov rcx, [rdi+8]"
      },
      {
        "addr": "1429681b9",
        "instruction": "mov dword ptr [rsp+98h+var_78], eax"
      },
      {
        "addr": "1429681bd",
        "instruction": "lea r8, [rsp+98h+var_4C]"
      },
      {
        "addr": "1429681c2",
        "instruction": "call sub_140062E70",
        "refs": [
          {
            "addr": "0x140062e70",
            "name": "sub_140062E70"
          }
        ]
      },
      {
        "addr": "1429681c7",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "1429681ca",
        "instruction": "jnz short loc_142968216",
        "refs": [
          {
            "addr": "0x142968216",
            "name": "loc_142968216"
          }
        ]
      },
      {
        "addr": "1429681cc",
        "instruction": "movsxd rbx, [rsp+98h+var_4C]"
      },
      {
        "addr": "1429681d1",
        "instruction": "mov [rsp+98h+var_4C], 0"
      },
      {
        "addr": "1429681d9",
        "instruction": "mov rdx, [rdi+28h]"
      },
      {
        "addr": "1429681dd",
        "instruction": "add rdx, r15"
      },
      {
        "addr": "1429681e0",
        "instruction": "add rdx, rbx"
      },
      {
        "addr": "1429681e3",
        "instruction": "mov rcx, [rdi+8]"
      },
      {
        "addr": "1429681e7",
        "instruction": "lea r8, [rsp+98h+var_4C]"
      },
      {
        "addr": "1429681ec",
        "instruction": "call sub_140063520",
        "refs": [
          {
            "addr": "0x140063520",
            "name": "sub_140063520"
          }
        ]
      },
      {
        "addr": "1429681f1",
        "instruction": "cmp eax, 1"
      },
      {
        "addr": "1429681f4",
        "instruction": "jnz short loc_142968216",
        "refs": [
          {
            "addr": "0x142968216",
            "name": "loc_142968216"
          }
        ]
      },
      {
        "addr": "1429681f6",
        "instruction": "movsxd rax, [rsp+98h+var_4C]"
      },
      {
        "addr": "1429681fb",
        "instruction": "add rax, rbx"
      },
      {
        "addr": "1429681fe",
        "instruction": "mov rcx, [rsp+98h+var_58]"
      },
      {
        "addr": "142968203",
        "instruction": "mov rcx, [rcx]"
      },
      {
        "addr": "142968206",
        "instruction": "add rax, r15"
      },
      {
        "addr": "142968209",
        "instruction": "mov [rsi], rcx"
      },
      {
        "addr": "14296820c",
        "instruction": "mov [rsi+8], rax"
      },
      {
        "addr": "142968210",
        "instruction": "mov byte ptr [rsi+10h], 0"
      },
      {
        "addr": "142968214",
        "instruction": "jmp short loc_14296822C",
        "refs": [
          {
            "addr": "0x14296822c",
            "name": "loc_14296822C"
          }
        ]
      },
      {
        "addr": "142968216",
        "instruction": "call sub_140068F30",
        "label": "loc_142968216",
        "refs": [
          {
            "addr": "0x140068f30",
            "name": "sub_140068F30"
          }
        ]
      },
      {
        "addr": "14296821b",
        "instruction": "mov [rsi], eax"
      },
      {
        "addr": "14296821d",
        "instruction": "lea rax, off_1538F9C90",
        "refs": [
          {
            "addr": "0x1538f9c90",
            "name": "off_1538F9C90"
          }
        ]
      },
      {
        "addr": "142968224",
        "instruction": "mov [rsi+8], rax"
      },
      {
        "addr": "142968228",
        "instruction": "mov byte ptr [rsi+10h], 1"
      },
      {
        "addr": "14296822c",
        "instruction": "mov rax, [rsp+98h+var_48]",
        "label": "loc_14296822C"
      },
      {
        "addr": "142968231",
        "instruction": "xor rax, rsp"
      },
      {
        "addr": "142968234",
        "instruction": "mov rcx, cs:__security_cookie",
        "refs": [
          {
            "addr": "0x1538c5280",
            "name": "__security_cookie"
          }
        ]
      },
      {
        "addr": "14296823b",
        "instruction": "cmp rcx, rax"
      },
      {
        "addr": "14296823e",
        "instruction": "jnz short loc_142968254",
        "refs": [
          {
            "addr": "0x142968254",
            "name": "loc_142968254"
          }
        ]
      },
      {
        "addr": "142968240",
        "instruction": "mov rax, rsi"
      },
      {
        "addr": "142968243",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142968247",
        "instruction": "pop rbx"
      },
      {
        "addr": "142968248",
        "instruction": "pop rbp"
      },
      {
        "addr": "142968249",
        "instruction": "pop rdi"
      },
      {
        "addr": "14296824a",
        "instruction": "pop rsi"
      },
      {
        "addr": "14296824b",
        "instruction": "pop r12"
      },
      {
        "addr": "14296824d",
        "instruction": "pop r13"
      },
      {
        "addr": "14296824f",
        "instruction": "pop r14"
      },
      {
        "addr": "142968251",
        "instruction": "pop r15"
      },
      {
        "addr": "142968253",
        "instruction": "retn"
      },
      {
        "addr": "142968254",
        "instruction": "mov rcx, [rsp+98h+var_48]",
        "label": "loc_142968254"
      },
      {
        "addr": "142968259",
        "instruction": "xor rcx, rsp; StackCookie",
        "comments": [
          "StackCookie"
        ]
      },
      {
        "addr": "14296825c",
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
        "name": "var_78",
        "offset": "0x20",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_70",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5C",
        "offset": "0x3c",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_58",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4C",
        "offset": "0x4c",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_48",
        "offset": "0x50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x98",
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
        "type": "_QWORD *"
      }
    ]
  },
  "instruction_count": 142,
  "total_instructions": 142,
  "cursor": {
    "done": true
  }
}
```
