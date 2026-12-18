# NetherNet assembly 0x142965E70 offset 960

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
        "addr": "142967058",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rax"
      },
      {
        "addr": "14296705f",
        "instruction": "mov dword ptr [rbp+1C0h+var_80+8], 642h"
      },
      {
        "addr": "142967069",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "142967070",
        "instruction": "lea r8, aIdentityAIdent_2; \"[Identity] a=identity envelope is missi\"...",
        "refs": [
          {
            "addr": "0x1508f1dfb",
            "name": "aIdentityAIdent_2",
            "string": "[Identity] a=identity envelope is missing string `idp.domain` field"
          }
        ]
      },
      {
        "addr": "142967077",
        "instruction": "lea rdx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "14296707e",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "142967083",
        "instruction": "nop"
      },
      {
        "addr": "142967084",
        "instruction": "jmp loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "142967089",
        "instruction": "mov ecx, 6; jumptable 0000000142966788 case 5",
        "label": "loc_142967089",
        "comments": [
          "jumptable 0000000142966788 case 5"
        ]
      },
      {
        "addr": "14296708e",
        "instruction": "jmp loc_14296682C",
        "refs": [
          {
            "addr": "0x14296682c",
            "name": "loc_14296682C"
          }
        ]
      },
      {
        "addr": "142967093",
        "instruction": "mov ecx, 5; jumptable 0000000142966788 case 4",
        "label": "loc_142967093",
        "comments": [
          "jumptable 0000000142966788 case 4"
        ]
      },
      {
        "addr": "142967098",
        "instruction": "jmp loc_14296682C",
        "refs": [
          {
            "addr": "0x14296682c",
            "name": "loc_14296682C"
          }
        ]
      },
      {
        "addr": "14296709d",
        "instruction": "mov ecx, 1; jumptable 0000000142966788 case 2",
        "label": "loc_14296709D",
        "comments": [
          "jumptable 0000000142966788 case 2"
        ]
      },
      {
        "addr": "1429670a2",
        "instruction": "jmp loc_14296682C",
        "refs": [
          {
            "addr": "0x14296682c",
            "name": "loc_14296682C"
          }
        ]
      },
      {
        "addr": "1429670a7",
        "instruction": "mov ecx, 7; jumptable 0000000142966788 default case, cases 6,8-10",
        "label": "def_142966788",
        "comments": [
          "jumptable 0000000142966788 default case, cases 6,8-10"
        ]
      },
      {
        "addr": "1429670ac",
        "instruction": "jmp loc_14296682C",
        "refs": [
          {
            "addr": "0x14296682c",
            "name": "loc_14296682C"
          }
        ]
      },
      {
        "addr": "1429670b1",
        "instruction": "call sub_14299C740",
        "label": "loc_1429670B1",
        "refs": [
          {
            "addr": "0x14299c740",
            "name": "sub_14299C740"
          }
        ]
      },
      {
        "addr": "1429670b6",
        "instruction": "nop"
      },
      {
        "addr": "1429670b7",
        "instruction": "test al, al"
      },
      {
        "addr": "1429670b9",
        "instruction": "jnz loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "1429670bf",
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
        "addr": "1429670c6",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rax"
      },
      {
        "addr": "1429670cd",
        "instruction": "mov dword ptr [rbp+1C0h+var_80+8], 613h"
      },
      {
        "addr": "1429670d7",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "1429670de",
        "instruction": "lea r8, aIdentityAIdent_3; \"[Identity] a=identity envelope is missi\"...",
        "refs": [
          {
            "addr": "0x1508f1d7b",
            "name": "aIdentityAIdent_3",
            "string": "[Identity] a=identity envelope is missing object `idp` field"
          }
        ]
      },
      {
        "addr": "1429670e5",
        "instruction": "lea rdx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "1429670ec",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "1429670f1",
        "instruction": "nop"
      },
      {
        "addr": "1429670f2",
        "instruction": "jmp loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "1429670f7",
        "instruction": "mov ecx, 5; jumptable 00000001429667FE case 4",
        "label": "loc_1429670F7",
        "comments": [
          "jumptable 00000001429667FE case 4"
        ]
      },
      {
        "addr": "1429670fc",
        "instruction": "jmp loc_142966821",
        "refs": [
          {
            "addr": "0x142966821",
            "name": "loc_142966821"
          }
        ]
      },
      {
        "addr": "142967101",
        "instruction": "mov ecx, 1; jumptable 00000001429667FE case 2",
        "label": "loc_142967101",
        "comments": [
          "jumptable 00000001429667FE case 2"
        ]
      },
      {
        "addr": "142967106",
        "instruction": "jmp loc_142966821",
        "refs": [
          {
            "addr": "0x142966821",
            "name": "loc_142966821"
          }
        ]
      },
      {
        "addr": "14296710b",
        "instruction": "mov ecx, 6; jumptable 00000001429667FE case 5",
        "label": "loc_14296710B",
        "comments": [
          "jumptable 00000001429667FE case 5"
        ]
      },
      {
        "addr": "142967110",
        "instruction": "jmp loc_142966821",
        "refs": [
          {
            "addr": "0x142966821",
            "name": "loc_142966821"
          }
        ]
      },
      {
        "addr": "142967115",
        "instruction": "mov ecx, 7; jumptable 00000001429667FE default case, cases 1,6,8-10",
        "label": "def_1429667FE",
        "comments": [
          "jumptable 00000001429667FE default case, cases 1,6,8-10"
        ]
      },
      {
        "addr": "14296711a",
        "instruction": "jmp loc_142966821",
        "refs": [
          {
            "addr": "0x142966821",
            "name": "loc_142966821"
          }
        ]
      },
      {
        "addr": "14296711f",
        "instruction": "add rcx, 10h",
        "label": "loc_14296711F"
      },
      {
        "addr": "142967123",
        "instruction": "lea r8, aProtocol; \"protocol\"",
        "refs": [
          {
            "addr": "0x15088f546",
            "name": "aProtocol",
            "string": "protocol"
          }
        ]
      },
      {
        "addr": "14296712a",
        "instruction": "lea rdx, [rbp+1C0h+var_118]"
      },
      {
        "addr": "142967131",
        "instruction": "call sub_1427B0DD0",
        "refs": [
          {
            "addr": "0x1427b0dd0",
            "name": "sub_1427B0DD0"
          }
        ]
      },
      {
        "addr": "142967136",
        "instruction": "nop"
      },
      {
        "addr": "142967137",
        "instruction": "mov rax, [rbp+1C0h+var_100]"
      },
      {
        "addr": "14296713e",
        "instruction": "mov rcx, [rax+18h]"
      },
      {
        "addr": "142967142",
        "instruction": "and rcx, rdi"
      },
      {
        "addr": "142967145",
        "instruction": "mov edx, [rax+10h]"
      },
      {
        "addr": "142967148",
        "instruction": "shl rdx, 5"
      },
      {
        "addr": "14296714c",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "14296714f",
        "instruction": "mov rax, [rbp+1C0h+var_118]"
      },
      {
        "addr": "142967156",
        "instruction": "cmp rax, rdx"
      },
      {
        "addr": "142967159",
        "instruction": "jz short loc_142967161",
        "refs": [
          {
            "addr": "0x142967161",
            "name": "loc_142967161"
          }
        ]
      },
      {
        "addr": "14296715b",
        "instruction": "test byte ptr [rax+1Fh], 4"
      },
      {
        "addr": "14296715f",
        "instruction": "jnz short loc_1429671A7",
        "refs": [
          {
            "addr": "0x1429671a7",
            "name": "loc_1429671A7"
          }
        ]
      },
      {
        "addr": "142967161",
        "instruction": "call sub_142965470",
        "label": "loc_142967161",
        "refs": [
          {
            "addr": "0x142965470",
            "name": "sub_142965470"
          }
        ]
      },
      {
        "addr": "142967166",
        "instruction": "nop"
      },
      {
        "addr": "142967167",
        "instruction": "test al, al"
      },
      {
        "addr": "142967169",
        "instruction": "jnz loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "14296716f",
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
        "addr": "142967176",
        "instruction": "mov qword ptr [rbp+1C0h+var_80], rax"
      },
      {
        "addr": "14296717d",
        "instruction": "mov dword ptr [rbp+1C0h+var_80+8], 672h"
      },
      {
        "addr": "142967187",
        "instruction": "lea rcx, qword_1503B3B60",
        "refs": [
          {
            "addr": "0x1503b3b60",
            "name": "qword_1503B3B60"
          }
        ]
      },
      {
        "addr": "14296718e",
        "instruction": "lea r8, aIdentityAIdent_4; \"[Identity] a=identity envelope is missi\"...",
        "refs": [
          {
            "addr": "0x1508f1e3f",
            "name": "aIdentityAIdent_4",
            "string": "[Identity] a=identity envelope is missing string `idp.protocol` field"
          }
        ]
      },
      {
        "addr": "142967195",
        "instruction": "lea rdx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "14296719c",
        "instruction": "call sub_14007FB40",
        "refs": [
          {
            "addr": "0x14007fb40",
            "name": "sub_14007FB40"
          }
        ]
      },
      {
        "addr": "1429671a1",
        "instruction": "nop"
      },
      {
        "addr": "1429671a2",
        "instruction": "jmp loc_1429669FF",
        "refs": [
          {
            "addr": "0x1429669ff",
            "name": "loc_1429669FF"
          }
        ]
      },
      {
        "addr": "1429671a7",
        "instruction": "movzx eax, word ptr [r14+1Eh]",
        "label": "loc_1429671A7"
      },
      {
        "addr": "1429671ac",
        "instruction": "movsx ecx, byte ptr [r14+1Dh]"
      },
      {
        "addr": "1429671b1",
        "instruction": "mov r8d, 0Dh"
      },
      {
        "addr": "1429671b7",
        "instruction": "sub r8d, ecx"
      },
      {
        "addr": "1429671ba",
        "instruction": "mov rdx, [r14+18h]"
      },
      {
        "addr": "1429671be",
        "instruction": "and rdx, rdi"
      },
      {
        "addr": "1429671c1",
        "instruction": "test eax, 1000h"
      },
      {
        "addr": "1429671c6",
        "instruction": "cmovz r8d, [r14+10h]"
      },
      {
        "addr": "1429671cb",
        "instruction": "lea rax, [r14+10h]"
      },
      {
        "addr": "1429671cf",
        "instruction": "mov ebx, 0Dh"
      },
      {
        "addr": "1429671d4",
        "instruction": "cmovnz rdx, rax; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429671d8",
        "instruction": "mov rcx, rbp; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429671db",
        "instruction": "call sub_14299C750",
        "refs": [
          {
            "addr": "0x14299c750",
            "name": "sub_14299C750"
          }
        ]
      },
      {
        "addr": "1429671e0",
        "instruction": "nop"
      },
      {
        "addr": "1429671e1",
        "instruction": "mov rax, [rbp+1C0h+var_108]"
      },
      {
        "addr": "1429671e8",
        "instruction": "movzx ecx, word ptr [rax+1Eh]"
      },
      {
        "addr": "1429671ec",
        "instruction": "movsx edx, byte ptr [rax+1Dh]"
      },
      {
        "addr": "1429671f0",
        "instruction": "sub ebx, edx"
      },
      {
        "addr": "1429671f2",
        "instruction": "mov rdx, [rax+18h]"
      },
      {
        "addr": "1429671f6",
        "instruction": "and rdx, rdi"
      },
      {
        "addr": "1429671f9",
        "instruction": "test ecx, 1000h"
      },
      {
        "addr": "1429671ff",
        "instruction": "cmovz ebx, [rax+10h]"
      },
      {
        "addr": "142967203",
        "instruction": "lea rax, [rax+10h]"
      },
      {
        "addr": "142967207",
        "instruction": "cmovnz rdx, rax; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14296720b",
        "instruction": "lea rcx, [rbp+1C0h+var_1A0]; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296720f",
        "instruction": "mov r8, rbx"
      },
      {
        "addr": "142967212",
        "instruction": "call sub_14299C750",
        "refs": [
          {
            "addr": "0x14299c750",
            "name": "sub_14299C750"
          }
        ]
      },
      {
        "addr": "142967217",
        "instruction": "nop"
      },
      {
        "addr": "142967218",
        "instruction": "mov rax, [rbp+1C0h+var_118]"
      },
      {
        "addr": "14296721f",
        "instruction": "movzx ecx, word ptr [rax+1Eh]"
      },
      {
        "addr": "142967223",
        "instruction": "movsx edx, byte ptr [rax+1Dh]"
      },
      {
        "addr": "142967227",
        "instruction": "mov r8d, 0Dh"
      },
      {
        "addr": "14296722d",
        "instruction": "sub r8d, edx"
      },
      {
        "addr": "142967230",
        "instruction": "and rdi, [rax+18h]"
      },
      {
        "addr": "142967234",
        "instruction": "test ecx, 1000h"
      },
      {
        "addr": "14296723a",
        "instruction": "cmovz r8d, [rax+10h]"
      },
      {
        "addr": "14296723f",
        "instruction": "lea rax, [rax+10h]"
      },
      {
        "addr": "142967243",
        "instruction": "cmovnz rdi, rax"
      },
      {
        "addr": "142967247",
        "instruction": "mov bl, 1"
      },
      {
        "addr": "142967249",
        "instruction": "mov rcx, r13; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14296724c",
        "instruction": "mov rdx, rdi; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14296724f",
        "instruction": "call sub_14299C750",
        "refs": [
          {
            "addr": "0x14299c750",
            "name": "sub_14299C750"
          }
        ]
      },
      {
        "addr": "142967254",
        "instruction": "nop"
      },
      {
        "addr": "142967255",
        "instruction": "jmp loc_142966A01",
        "refs": [
          {
            "addr": "0x142966a01",
            "name": "loc_142966A01"
          }
        ]
      },
      {
        "addr": "14296725a",
        "instruction": "mov ecx, 28h ; '('",
        "label": "loc_14296725A"
      },
      {
        "addr": "14296725f",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142967264",
        "instruction": "nop"
      },
      {
        "addr": "142967265",
        "instruction": "jmp loc_142966964",
        "label": "loc_142967265",
        "refs": [
          {
            "addr": "0x142966964",
            "name": "loc_142966964"
          }
        ]
      },
      {
        "addr": "14296726a",
        "instruction": "mov [rsp+240h+Reserved], 0; Reserved",
        "label": "loc_14296726A",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "142967273",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "142967275",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "142967277",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "14296727a",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "14296727d",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "142967290",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142967290"
      },
      {
        "addr": "142967295",
        "instruction": "push rbp"
      },
      {
        "addr": "142967296",
        "instruction": "push r15"
      },
      {
        "addr": "142967298",
        "instruction": "push r14"
      },
      {
        "addr": "14296729a",
        "instruction": "push r13"
      },
      {
        "addr": "14296729c",
        "instruction": "push r12"
      },
      {
        "addr": "14296729e",
        "instruction": "push rsi"
      },
      {
        "addr": "14296729f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429672a0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429672a1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429672a5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429672ac",
        "instruction": "lea rcx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "1429672b3",
        "instruction": "call sub_1408AA4F0",
        "refs": [
          {
            "addr": "0x1408aa4f0",
            "name": "sub_1408AA4F0"
          }
        ]
      },
      {
        "addr": "1429672b8",
        "instruction": "nop"
      },
      {
        "addr": "1429672b9",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429672bd",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429672be",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429672bf",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429672c0",
        "instruction": "pop r12"
      },
      {
        "addr": "1429672c2",
        "instruction": "pop r13"
      },
      {
        "addr": "1429672c4",
        "instruction": "pop r14"
      },
      {
        "addr": "1429672c6",
        "instruction": "pop r15"
      },
      {
        "addr": "1429672c8",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429672c9",
        "instruction": "retn"
      },
      {
        "addr": "1429672d0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429672D0"
      },
      {
        "addr": "1429672d5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429672d6",
        "instruction": "push r15"
      },
      {
        "addr": "1429672d8",
        "instruction": "push r14"
      },
      {
        "addr": "1429672da",
        "instruction": "push r13"
      },
      {
        "addr": "1429672dc",
        "instruction": "push r12"
      },
      {
        "addr": "1429672de",
        "instruction": "push rsi"
      },
      {
        "addr": "1429672df",
        "instruction": "push rdi"
      },
      {
        "addr": "1429672e0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429672e1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429672e5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429672ec",
        "instruction": "lea rcx, [rbp+1C0h+var_C0]"
      },
      {
        "addr": "1429672f3",
        "instruction": "call sub_14103D420",
        "refs": [
          {
            "addr": "0x14103d420",
            "name": "sub_14103D420"
          }
        ]
      },
      {
        "addr": "1429672f8",
        "instruction": "nop"
      },
      {
        "addr": "1429672f9",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429672fd",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429672fe",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429672ff",
        "instruction": "pop rsi"
      },
      {
        "addr": "142967300",
        "instruction": "pop r12"
      },
      {
        "addr": "142967302",
        "instruction": "pop r13"
      },
      {
        "addr": "142967304",
        "instruction": "pop r14"
      },
      {
        "addr": "142967306",
        "instruction": "pop r15"
      },
      {
        "addr": "142967308",
        "instruction": "pop rbp"
      },
      {
        "addr": "142967309",
        "instruction": "retn"
      },
      {
        "addr": "142967310",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142967310"
      },
      {
        "addr": "142967315",
        "instruction": "push rbp"
      },
      {
        "addr": "142967316",
        "instruction": "push r15"
      },
      {
        "addr": "142967318",
        "instruction": "push r14"
      },
      {
        "addr": "14296731a",
        "instruction": "push r13"
      },
      {
        "addr": "14296731c",
        "instruction": "push r12"
      },
      {
        "addr": "14296731e",
        "instruction": "push rsi"
      },
      {
        "addr": "14296731f",
        "instruction": "push rdi"
      },
      {
        "addr": "142967320",
        "instruction": "push rbx"
      },
      {
        "addr": "142967321",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142967325",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14296732c",
        "instruction": "lea rcx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142967333",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142967338",
        "instruction": "nop"
      },
      {
        "addr": "142967339",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "14296733d",
        "instruction": "pop rbx"
      },
      {
        "addr": "14296733e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14296733f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142967340",
        "instruction": "pop r12"
      },
      {
        "addr": "142967342",
        "instruction": "pop r13"
      },
      {
        "addr": "142967344",
        "instruction": "pop r14"
      },
      {
        "addr": "142967346",
        "instruction": "pop r15"
      },
      {
        "addr": "142967348",
        "instruction": "pop rbp"
      },
      {
        "addr": "142967349",
        "instruction": "retn"
      },
      {
        "addr": "142967350",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142967350"
      },
      {
        "addr": "142967355",
        "instruction": "push rbp"
      },
      {
        "addr": "142967356",
        "instruction": "push r15"
      },
      {
        "addr": "142967358",
        "instruction": "push r14"
      },
      {
        "addr": "14296735a",
        "instruction": "push r13"
      },
      {
        "addr": "14296735c",
        "instruction": "push r12"
      },
      {
        "addr": "14296735e",
        "instruction": "push rsi"
      },
      {
        "addr": "14296735f",
        "instruction": "push rdi"
      },
      {
        "addr": "142967360",
        "instruction": "push rbx"
      },
      {
        "addr": "142967361",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142967365",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14296736c",
        "instruction": "lea rcx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "142967373",
        "instruction": "call sub_1409DA440",
        "refs": [
          {
            "addr": "0x1409da440",
            "name": "sub_1409DA440"
          }
        ]
      },
      {
        "addr": "142967378",
        "instruction": "nop"
      },
      {
        "addr": "142967379",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "14296737d",
        "instruction": "pop rbx"
      },
      {
        "addr": "14296737e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14296737f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142967380",
        "instruction": "pop r12"
      },
      {
        "addr": "142967382",
        "instruction": "pop r13"
      },
      {
        "addr": "142967384",
        "instruction": "pop r14"
      },
      {
        "addr": "142967386",
        "instruction": "pop r15"
      },
      {
        "addr": "142967388",
        "instruction": "pop rbp"
      },
      {
        "addr": "142967389",
        "instruction": "retn"
      },
      {
        "addr": "142967390",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142967390"
      },
      {
        "addr": "142967395",
        "instruction": "push rbp"
      },
      {
        "addr": "142967396",
        "instruction": "push r15"
      },
      {
        "addr": "142967398",
        "instruction": "push r14"
      },
      {
        "addr": "14296739a",
        "instruction": "push r13"
      },
      {
        "addr": "14296739c",
        "instruction": "push r12"
      },
      {
        "addr": "14296739e",
        "instruction": "push rsi"
      },
      {
        "addr": "14296739f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429673a0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429673a1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429673a5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429673ac",
        "instruction": "mov rax, [rbp+1C0h+Block]"
      },
      {
        "addr": "1429673b3",
        "instruction": "mov [rbp+1C0h+Block+8], rax"
      },
      {
        "addr": "1429673ba",
        "instruction": "lea rcx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "1429673c1",
        "instruction": "call sub_14299C7B0",
        "refs": [
          {
            "addr": "0x14299c7b0",
            "name": "sub_14299C7B0"
          }
        ]
      },
      {
        "addr": "1429673c6",
        "instruction": "lea rcx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "1429673cd",
        "instruction": "call sub_14103D420",
        "refs": [
          {
            "addr": "0x14103d420",
            "name": "sub_14103D420"
          }
        ]
      },
      {
        "addr": "1429673d2",
        "instruction": "nop"
      },
      {
        "addr": "1429673d3",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429673d7",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429673d8",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429673d9",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429673da",
        "instruction": "pop r12"
      },
      {
        "addr": "1429673dc",
        "instruction": "pop r13"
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
    "next": 1200
  }
}
```
