# NetherNet scoped assembly: identity-keys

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
        "start": "0x142966FA0",
        "end": "0x14296725A",
        "offset": 0,
        "count": 220,
        "max_scan_insns": 240,
        "allow_broad": false
      },
      "ranges": [
        {
          "start": "0x142966fa0",
          "end": "0x14296725a"
        }
      ],
      "matches": [
        {
          "addr": "0x142966fa0",
          "disasm": "lea rdx, [rbp+1C0h+var_80]"
        },
        {
          "addr": "0x142966fa5",
          "disasm": "call sub_14007FB40"
        },
        {
          "addr": "0x142966faa",
          "disasm": "nop"
        },
        {
          "addr": "0x142966fab",
          "disasm": "jmp loc_1429669FF"
        },
        {
          "addr": "0x142966fb0",
          "disasm": "lea r8, aV2iIdp+4; \"idp\""
        },
        {
          "addr": "0x142966fb7",
          "disasm": "lea rcx, [rbp+1C0h+var_E0]"
        },
        {
          "addr": "0x142966fbe",
          "disasm": "lea rdx, [rbp+1C0h+var_100]"
        },
        {
          "addr": "0x142966fc5",
          "disasm": "call sub_1427B0DD0"
        },
        {
          "addr": "0x142966fca",
          "disasm": "nop"
        },
        {
          "addr": "0x142966fcb",
          "disasm": "mov rax, qword ptr [rbp+1C0h+var_E0+8]"
        },
        {
          "addr": "0x142966fd2",
          "disasm": "and rax, rdi"
        },
        {
          "addr": "0x142966fd5",
          "disasm": "mov edx, dword ptr [rbp+1C0h+var_E0]"
        },
        {
          "addr": "0x142966fdb",
          "disasm": "shl rdx, 5"
        },
        {
          "addr": "0x142966fdf",
          "disasm": "add rdx, rax"
        },
        {
          "addr": "0x142966fe2",
          "disasm": "mov rcx, [rbp+1C0h+var_100]"
        },
        {
          "addr": "0x142966fe9",
          "disasm": "cmp rcx, rdx"
        },
        {
          "addr": "0x142966fec",
          "disasm": "jz loc_1429670B1"
        },
        {
          "addr": "0x142966ff2",
          "disasm": "cmp word ptr [rcx+1Eh], 3"
        },
        {
          "addr": "0x142966ff7",
          "disasm": "jnz loc_1429670B1"
        },
        {
          "addr": "0x142966ffd",
          "disasm": "add rcx, 10h"
        },
        {
          "addr": "0x142967001",
          "disasm": "lea r8, aDomain; \"domain\""
        },
        {
          "addr": "0x142967008",
          "disasm": "lea rdx, [rbp+1C0h+var_108]"
        },
        {
          "addr": "0x14296700f",
          "disasm": "call sub_1427B0DD0"
        },
        {
          "addr": "0x142967014",
          "disasm": "nop"
        },
        {
          "addr": "0x142967015",
          "disasm": "mov rcx, [rbp+1C0h+var_100]"
        },
        {
          "addr": "0x14296701c",
          "disasm": "mov rax, [rcx+18h]"
        },
        {
          "addr": "0x142967020",
          "disasm": "and rax, rdi"
        },
        {
          "addr": "0x142967023",
          "disasm": "mov edx, [rcx+10h]"
        },
        {
          "addr": "0x142967026",
          "disasm": "shl rdx, 5"
        },
        {
          "addr": "0x14296702a",
          "disasm": "add rdx, rax"
        },
        {
          "addr": "0x14296702d",
          "disasm": "mov rax, [rbp+1C0h+var_108]"
        },
        {
          "addr": "0x142967034",
          "disasm": "cmp rax, rdx"
        },
        {
          "addr": "0x142967037",
          "disasm": "jz short loc_142967043"
        },
        {
          "addr": "0x142967039",
          "disasm": "test byte ptr [rax+1Fh], 4"
        },
        {
          "addr": "0x14296703d",
          "disasm": "jnz loc_14296711F"
        },
        {
          "addr": "0x142967043",
          "disasm": "call sub_142965470"
        },
        {
          "addr": "0x142967048",
          "disasm": "nop"
        },
        {
          "addr": "0x142967049",
          "disasm": "test al, al"
        },
        {
          "addr": "0x14296704b",
          "disasm": "jnz loc_1429669FF"
        },
        {
          "addr": "0x142967051",
          "disasm": "lea rax, aDAWork1SHandhe_122; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/N\"..."
        },
        {
          "addr": "0x142967058",
          "disasm": "mov qword ptr [rbp+1C0h+var_80], rax"
        },
        {
          "addr": "0x14296705f",
          "disasm": "mov dword ptr [rbp+1C0h+var_80+8], 642h"
        },
        {
          "addr": "0x142967069",
          "disasm": "lea rcx, qword_1503B3B60"
        },
        {
          "addr": "0x142967070",
          "disasm": "lea r8, aIdentityAIdent_2; \"[Identity] a=identity envelope is missi\"..."
        },
        {
          "addr": "0x142967077",
          "disasm": "lea rdx, [rbp+1C0h+var_80]"
        },
        {
          "addr": "0x14296707e",
          "disasm": "call sub_14007FB40"
        },
        {
          "addr": "0x142967083",
          "disasm": "nop"
        },
        {
          "addr": "0x142967084",
          "disasm": "jmp loc_1429669FF"
        },
        {
          "addr": "0x142967089",
          "disasm": "mov ecx, 6; jumptable 0000000142966788 case 5"
        },
        {
          "addr": "0x14296708e",
          "disasm": "jmp loc_14296682C"
        },
        {
          "addr": "0x142967093",
          "disasm": "mov ecx, 5; jumptable 0000000142966788 case 4"
        },
        {
          "addr": "0x142967098",
          "disasm": "jmp loc_14296682C"
        },
        {
          "addr": "0x14296709d",
          "disasm": "mov ecx, 1; jumptable 0000000142966788 case 2"
        },
        {
          "addr": "0x1429670a2",
          "disasm": "jmp loc_14296682C"
        },
        {
          "addr": "0x1429670a7",
          "disasm": "mov ecx, 7; jumptable 0000000142966788 default case, cases 6,8-10"
        },
        {
          "addr": "0x1429670ac",
          "disasm": "jmp loc_14296682C"
        },
        {
          "addr": "0x1429670b1",
          "disasm": "call sub_14299C740"
        },
        {
          "addr": "0x1429670b6",
          "disasm": "nop"
        },
        {
          "addr": "0x1429670b7",
          "disasm": "test al, al"
        },
        {
          "addr": "0x1429670b9",
          "disasm": "jnz loc_1429669FF"
        },
        {
          "addr": "0x1429670bf",
          "disasm": "lea rax, aDAWork1SHandhe_122; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/N\"..."
        },
        {
          "addr": "0x1429670c6",
          "disasm": "mov qword ptr [rbp+1C0h+var_80], rax"
        },
        {
          "addr": "0x1429670cd",
          "disasm": "mov dword ptr [rbp+1C0h+var_80+8], 613h"
        },
        {
          "addr": "0x1429670d7",
          "disasm": "lea rcx, qword_1503B3B60"
        },
        {
          "addr": "0x1429670de",
          "disasm": "lea r8, aIdentityAIdent_3; \"[Identity] a=identity envelope is missi\"..."
        },
        {
          "addr": "0x1429670e5",
          "disasm": "lea rdx, [rbp+1C0h+var_80]"
        },
        {
          "addr": "0x1429670ec",
          "disasm": "call sub_14007FB40"
        },
        {
          "addr": "0x1429670f1",
          "disasm": "nop"
        },
        {
          "addr": "0x1429670f2",
          "disasm": "jmp loc_1429669FF"
        },
        {
          "addr": "0x1429670f7",
          "disasm": "mov ecx, 5; jumptable 00000001429667FE case 4"
        },
        {
          "addr": "0x1429670fc",
          "disasm": "jmp loc_142966821"
        },
        {
          "addr": "0x142967101",
          "disasm": "mov ecx, 1; jumptable 00000001429667FE case 2"
        },
        {
          "addr": "0x142967106",
          "disasm": "jmp loc_142966821"
        },
        {
          "addr": "0x14296710b",
          "disasm": "mov ecx, 6; jumptable 00000001429667FE case 5"
        },
        {
          "addr": "0x142967110",
          "disasm": "jmp loc_142966821"
        },
        {
          "addr": "0x142967115",
          "disasm": "mov ecx, 7; jumptable 00000001429667FE default case, cases 1,6,8-10"
        },
        {
          "addr": "0x14296711a",
          "disasm": "jmp loc_142966821"
        },
        {
          "addr": "0x14296711f",
          "disasm": "add rcx, 10h"
        },
        {
          "addr": "0x142967123",
          "disasm": "lea r8, aProtocol; \"protocol\""
        },
        {
          "addr": "0x14296712a",
          "disasm": "lea rdx, [rbp+1C0h+var_118]"
        },
        {
          "addr": "0x142967131",
          "disasm": "call sub_1427B0DD0"
        },
        {
          "addr": "0x142967136",
          "disasm": "nop"
        },
        {
          "addr": "0x142967137",
          "disasm": "mov rax, [rbp+1C0h+var_100]"
        },
        {
          "addr": "0x14296713e",
          "disasm": "mov rcx, [rax+18h]"
        },
        {
          "addr": "0x142967142",
          "disasm": "and rcx, rdi"
        },
        {
          "addr": "0x142967145",
          "disasm": "mov edx, [rax+10h]"
        },
        {
          "addr": "0x142967148",
          "disasm": "shl rdx, 5"
        },
        {
          "addr": "0x14296714c",
          "disasm": "add rdx, rcx"
        },
        {
          "addr": "0x14296714f",
          "disasm": "mov rax, [rbp+1C0h+var_118]"
        },
        {
          "addr": "0x142967156",
          "disasm": "cmp rax, rdx"
        },
        {
          "addr": "0x142967159",
          "disasm": "jz short loc_142967161"
        },
        {
          "addr": "0x14296715b",
          "disasm": "test byte ptr [rax+1Fh], 4"
        },
        {
          "addr": "0x14296715f",
          "disasm": "jnz short loc_1429671A7"
        },
        {
          "addr": "0x142967161",
          "disasm": "call sub_142965470"
        },
        {
          "addr": "0x142967166",
          "disasm": "nop"
        },
        {
          "addr": "0x142967167",
          "disasm": "test al, al"
        },
        {
          "addr": "0x142967169",
          "disasm": "jnz loc_1429669FF"
        },
        {
          "addr": "0x14296716f",
          "disasm": "lea rax, aDAWork1SHandhe_122; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\handheld/src-deps/N\"..."
        },
        {
          "addr": "0x142967176",
          "disasm": "mov qword ptr [rbp+1C0h+var_80], rax"
        },
        {
          "addr": "0x14296717d",
          "disasm": "mov dword ptr [rbp+1C0h+var_80+8], 672h"
        },
        {
          "addr": "0x142967187",
          "disasm": "lea rcx, qword_1503B3B60"
        },
        {
          "addr": "0x14296718e",
          "disasm": "lea r8, aIdentityAIdent_4; \"[Identity] a=identity envelope is missi\"..."
        },
        {
          "addr": "0x142967195",
          "disasm": "lea rdx, [rbp+1C0h+var_80]"
        },
        {
          "addr": "0x14296719c",
          "disasm": "call sub_14007FB40"
        },
        {
          "addr": "0x1429671a1",
          "disasm": "nop"
        },
        {
          "addr": "0x1429671a2",
          "disasm": "jmp loc_1429669FF"
        },
        {
          "addr": "0x1429671a7",
          "disasm": "movzx eax, word ptr [r14+1Eh]"
        },
        {
          "addr": "0x1429671ac",
          "disasm": "movsx ecx, byte ptr [r14+1Dh]"
        },
        {
          "addr": "0x1429671b1",
          "disasm": "mov r8d, 0Dh"
        },
        {
          "addr": "0x1429671b7",
          "disasm": "sub r8d, ecx"
        },
        {
          "addr": "0x1429671ba",
          "disasm": "mov rdx, [r14+18h]"
        },
        {
          "addr": "0x1429671be",
          "disasm": "and rdx, rdi"
        },
        {
          "addr": "0x1429671c1",
          "disasm": "test eax, 1000h"
        },
        {
          "addr": "0x1429671c6",
          "disasm": "cmovz r8d, [r14+10h]"
        },
        {
          "addr": "0x1429671cb",
          "disasm": "lea rax, [r14+10h]"
        },
        {
          "addr": "0x1429671cf",
          "disasm": "mov ebx, 0Dh"
        },
        {
          "addr": "0x1429671d4",
          "disasm": "cmovnz rdx, rax; Src"
        },
        {
          "addr": "0x1429671d8",
          "disasm": "mov rcx, rbp; void *"
        },
        {
          "addr": "0x1429671db",
          "disasm": "call sub_14299C750"
        },
        {
          "addr": "0x1429671e0",
          "disasm": "nop"
        },
        {
          "addr": "0x1429671e1",
          "disasm": "mov rax, [rbp+1C0h+var_108]"
        },
        {
          "addr": "0x1429671e8",
          "disasm": "movzx ecx, word ptr [rax+1Eh]"
        },
        {
          "addr": "0x1429671ec",
          "disasm": "movsx edx, byte ptr [rax+1Dh]"
        },
        {
          "addr": "0x1429671f0",
          "disasm": "sub ebx, edx"
        },
        {
          "addr": "0x1429671f2",
          "disasm": "mov rdx, [rax+18h]"
        },
        {
          "addr": "0x1429671f6",
          "disasm": "and rdx, rdi"
        },
        {
          "addr": "0x1429671f9",
          "disasm": "test ecx, 1000h"
        },
        {
          "addr": "0x1429671ff",
          "disasm": "cmovz ebx, [rax+10h]"
        },
        {
          "addr": "0x142967203",
          "disasm": "lea rax, [rax+10h]"
        },
        {
          "addr": "0x142967207",
          "disasm": "cmovnz rdx, rax; Src"
        },
        {
          "addr": "0x14296720b",
          "disasm": "lea rcx, [rbp+1C0h+var_1A0]; void *"
        },
        {
          "addr": "0x14296720f",
          "disasm": "mov r8, rbx"
        },
        {
          "addr": "0x142967212",
          "disasm": "call sub_14299C750"
        },
        {
          "addr": "0x142967217",
          "disasm": "nop"
        },
        {
          "addr": "0x142967218",
          "disasm": "mov rax, [rbp+1C0h+var_118]"
        },
        {
          "addr": "0x14296721f",
          "disasm": "movzx ecx, word ptr [rax+1Eh]"
        },
        {
          "addr": "0x142967223",
          "disasm": "movsx edx, byte ptr [rax+1Dh]"
        },
        {
          "addr": "0x142967227",
          "disasm": "mov r8d, 0Dh"
        },
        {
          "addr": "0x14296722d",
          "disasm": "sub r8d, edx"
        },
        {
          "addr": "0x142967230",
          "disasm": "and rdi, [rax+18h]"
        },
        {
          "addr": "0x142967234",
          "disasm": "test ecx, 1000h"
        },
        {
          "addr": "0x14296723a",
          "disasm": "cmovz r8d, [rax+10h]"
        },
        {
          "addr": "0x14296723f",
          "disasm": "lea rax, [rax+10h]"
        },
        {
          "addr": "0x142967243",
          "disasm": "cmovnz rdi, rax"
        },
        {
          "addr": "0x142967247",
          "disasm": "mov bl, 1"
        },
        {
          "addr": "0x142967249",
          "disasm": "mov rcx, r13; void *"
        },
        {
          "addr": "0x14296724c",
          "disasm": "mov rdx, rdi; Src"
        },
        {
          "addr": "0x14296724f",
          "disasm": "call sub_14299C750"
        },
        {
          "addr": "0x142967254",
          "disasm": "nop"
        },
        {
          "addr": "0x142967255",
          "disasm": "jmp loc_142966A01"
        }
      ],
      "count": 150,
      "cursor": {
        "done": true
      },
      "scanned": 150,
      "truncated": false,
      "next_start": null,
      "error": null
    }
  ]
}
```
