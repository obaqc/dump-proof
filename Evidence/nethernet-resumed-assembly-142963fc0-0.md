# NetherNet resumed assembly-142963fc0-0

IDA session 5a58d8ce; Windows Client 26.70.i64; AMD64; 2026-12-18.

```json
{
  "addr": "0x142963FC0",
  "asm": {
    "name": "sub_142963FC0",
    "start_ea": "0x142963fc0",
    "segment": ".text",
    "lines": [
      {
        "addr": "142963fc0",
        "instruction": "push rbp",
        "label": "sub_142963FC0"
      },
      {
        "addr": "142963fc1",
        "instruction": "push r15"
      },
      {
        "addr": "142963fc3",
        "instruction": "push r14"
      },
      {
        "addr": "142963fc5",
        "instruction": "push r13"
      },
      {
        "addr": "142963fc7",
        "instruction": "push r12"
      },
      {
        "addr": "142963fc9",
        "instruction": "push rsi"
      },
      {
        "addr": "142963fca",
        "instruction": "push rdi"
      },
      {
        "addr": "142963fcb",
        "instruction": "push rbx"
      },
      {
        "addr": "142963fcc",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142963fd0",
        "instruction": "lea rbp, [rsp+30h]"
      },
      {
        "addr": "142963fd5",
        "instruction": "mov [rbp+40h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142963fdd",
        "instruction": "mov rbx, r8"
      },
      {
        "addr": "142963fe0",
        "instruction": "mov rdi, rdx"
      },
      {
        "addr": "142963fe3",
        "instruction": "mov rsi, rcx"
      },
      {
        "addr": "142963fe6",
        "instruction": "mov r14, [r9+10h]"
      },
      {
        "addr": "142963fea",
        "instruction": "mov r13d, r14d"
      },
      {
        "addr": "142963fed",
        "instruction": "lea r15d, [r13+20h]"
      },
      {
        "addr": "142963ff1",
        "instruction": "mov r8, r15"
      },
      {
        "addr": "142963ff4",
        "instruction": "sub r8, r14; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142963ff7",
        "instruction": "mov [rbp+40h+var_48], r9"
      },
      {
        "addr": "142963ffb",
        "instruction": "jbe short loc_142964022",
        "refs": [
          {
            "addr": "0x142964022",
            "name": "loc_142964022"
          }
        ]
      },
      {
        "addr": "142963ffd",
        "instruction": "mov rax, [r9+18h]"
      },
      {
        "addr": "142964001",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142964004",
        "instruction": "sub rcx, r14"
      },
      {
        "addr": "142964007",
        "instruction": "cmp r8, rcx"
      },
      {
        "addr": "14296400a",
        "instruction": "jbe short loc_142964039",
        "refs": [
          {
            "addr": "0x142964039",
            "name": "loc_142964039"
          }
        ]
      },
      {
        "addr": "14296400c",
        "instruction": "mov [rsp+70h+var_50], 0; char",
        "label": "loc_14296400C",
        "comments": [
          "char"
        ]
      },
      {
        "addr": "142964011",
        "instruction": "mov rcx, r9; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142964014",
        "instruction": "mov rdx, r8"
      },
      {
        "addr": "142964017",
        "instruction": "mov r9, r8"
      },
      {
        "addr": "14296401a",
        "instruction": "call sub_1409DB600",
        "refs": [
          {
            "addr": "0x1409db600",
            "name": "sub_1409DB600"
          }
        ]
      },
      {
        "addr": "14296401f",
        "instruction": "nop"
      },
      {
        "addr": "142964020",
        "instruction": "jmp short loc_14296405D",
        "label": "loc_142964020",
        "refs": [
          {
            "addr": "0x14296405d",
            "name": "loc_14296405D"
          }
        ]
      },
      {
        "addr": "142964022",
        "instruction": "mov [r9+10h], r15",
        "label": "loc_142964022"
      },
      {
        "addr": "142964026",
        "instruction": "cmp qword ptr [r9+18h], 10h"
      },
      {
        "addr": "14296402b",
        "instruction": "mov r12, r9"
      },
      {
        "addr": "14296402e",
        "instruction": "jb short loc_142964058",
        "refs": [
          {
            "addr": "0x142964058",
            "name": "loc_142964058"
          }
        ]
      },
      {
        "addr": "142964030",
        "instruction": "mov rax, [rbp+40h+var_48]"
      },
      {
        "addr": "142964034",
        "instruction": "mov r12, [rax]"
      },
      {
        "addr": "142964037",
        "instruction": "jmp short loc_142964058",
        "refs": [
          {
            "addr": "0x142964058",
            "name": "loc_142964058"
          }
        ]
      },
      {
        "addr": "142964039",
        "instruction": "mov [r9+10h], r15",
        "label": "loc_142964039"
      },
      {
        "addr": "14296403d",
        "instruction": "mov r12, r9"
      },
      {
        "addr": "142964040",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142964044",
        "instruction": "jb short loc_14296404D",
        "refs": [
          {
            "addr": "0x14296404d",
            "name": "loc_14296404D"
          }
        ]
      },
      {
        "addr": "142964046",
        "instruction": "mov rax, [rbp+40h+var_48]"
      },
      {
        "addr": "14296404a",
        "instruction": "mov r12, [rax]"
      },
      {
        "addr": "14296404d",
        "instruction": "lea rcx, [r12+r14]; void *",
        "label": "loc_14296404D",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142964051",
        "instruction": "xor edx, edx; Val",
        "comments": [
          "Val"
        ]
      },
      {
        "addr": "142964053",
        "instruction": "call memset",
        "refs": [
          {
            "addr": "0x1500cbf40",
            "name": "memset"
          }
        ]
      },
      {
        "addr": "142964058",
        "instruction": "mov byte ptr [r12+r15], 0",
        "label": "loc_142964058"
      },
      {
        "addr": "14296405d",
        "instruction": "mov eax, 0FFFFFFFFh",
        "label": "loc_14296405D"
      },
      {
        "addr": "142964062",
        "instruction": "and r14, rax"
      },
      {
        "addr": "142964065",
        "instruction": "mov r12, [rbp+40h+var_48]"
      },
      {
        "addr": "142964069",
        "instruction": "jz short loc_1429640AF",
        "refs": [
          {
            "addr": "0x1429640af",
            "name": "loc_1429640AF"
          }
        ]
      },
      {
        "addr": "14296406b",
        "instruction": "mov r15, [r12+10h]"
      },
      {
        "addr": "142964070",
        "instruction": "cmp r14, r15"
      },
      {
        "addr": "142964073",
        "instruction": "jz short loc_1429640AF",
        "refs": [
          {
            "addr": "0x1429640af",
            "name": "loc_1429640AF"
          }
        ]
      },
      {
        "addr": "142964075",
        "instruction": "cmp qword ptr [r12+18h], 10h"
      },
      {
        "addr": "14296407b",
        "instruction": "jb short loc_142964084",
        "refs": [
          {
            "addr": "0x142964084",
            "name": "loc_142964084"
          }
        ]
      },
      {
        "addr": "14296407d",
        "instruction": "mov rax, [rbp+40h+var_48]"
      },
      {
        "addr": "142964081",
        "instruction": "mov r12, [rax]"
      },
      {
        "addr": "142964084",
        "instruction": "add r15, r12",
        "label": "loc_142964084"
      },
      {
        "addr": "142964087",
        "instruction": "add r14, r12"
      },
      {
        "addr": "14296408a",
        "instruction": "mov rcx, r12"
      },
      {
        "addr": "14296408d",
        "instruction": "mov rdx, r14"
      },
      {
        "addr": "142964090",
        "instruction": "call sub_1500BE5D0",
        "refs": [
          {
            "addr": "0x1500be5d0",
            "name": "sub_1500BE5D0"
          }
        ]
      },
      {
        "addr": "142964095",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142964098",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "14296409b",
        "instruction": "call sub_1500BE5D0",
        "refs": [
          {
            "addr": "0x1500be5d0",
            "name": "sub_1500BE5D0"
          }
        ]
      },
      {
        "addr": "1429640a0",
        "instruction": "mov rcx, r12"
      },
      {
        "addr": "1429640a3",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "1429640a6",
        "instruction": "call sub_1500BE5D0",
        "refs": [
          {
            "addr": "0x1500be5d0",
            "name": "sub_1500BE5D0"
          }
        ]
      },
      {
        "addr": "1429640ab",
        "instruction": "mov r12, [rbp+40h+var_48]"
      },
      {
        "addr": "1429640af",
        "instruction": "cmp r13d, 474h",
        "label": "loc_1429640AF"
      },
      {
        "addr": "1429640b6",
        "instruction": "mov eax, 474h"
      },
      {
        "addr": "1429640bb",
        "instruction": "cmovb eax, r13d"
      },
      {
        "addr": "1429640bf",
        "instruction": "cmp qword ptr [r12+18h], 10h"
      },
      {
        "addr": "1429640c5",
        "instruction": "mov rcx, r12"
      },
      {
        "addr": "1429640c8",
        "instruction": "jb short loc_1429640CE",
        "refs": [
          {
            "addr": "0x1429640ce",
            "name": "loc_1429640CE"
          }
        ]
      },
      {
        "addr": "1429640ca",
        "instruction": "mov rcx, [r12]"
      },
      {
        "addr": "1429640ce",
        "instruction": "mov rdx, [rbx]",
        "label": "loc_1429640CE"
      },
      {
        "addr": "1429640d1",
        "instruction": "movzx r8d, byte ptr [rbx+10h]"
      },
      {
        "addr": "1429640d6",
        "instruction": "mov r9, [rdi]"
      },
      {
        "addr": "1429640d9",
        "instruction": "movzx r10d, byte ptr [rdi+10h]"
      },
      {
        "addr": "1429640de",
        "instruction": "lea r11d, [rax+20h]"
      },
      {
        "addr": "1429640e2",
        "instruction": "mov [rcx], r11w"
      },
      {
        "addr": "1429640e6",
        "instruction": "mov word ptr [rcx+2], 2"
      },
      {
        "addr": "1429640ec",
        "instruction": "cmp r10b, 1"
      },
      {
        "addr": "1429640f0",
        "instruction": "jnz short loc_142964131",
        "refs": [
          {
            "addr": "0x142964131",
            "name": "loc_142964131"
          }
        ]
      },
      {
        "addr": "1429640f2",
        "instruction": "mov [rcx+4], r9"
      },
      {
        "addr": "1429640f6",
        "instruction": "mov qword ptr [rcx+0Ch], 1"
      },
      {
        "addr": "1429640fe",
        "instruction": "cmp r8b, 1"
      },
      {
        "addr": "142964102",
        "instruction": "jnz short loc_142964144",
        "refs": [
          {
            "addr": "0x142964144",
            "name": "loc_142964144"
          }
        ]
      },
      {
        "addr": "142964104",
        "instruction": "mov [rcx+14h], rdx"
      },
      {
        "addr": "142964108",
        "instruction": "mov [rcx+1Ch], eax"
      },
      {
        "addr": "14296410b",
        "instruction": "movups xmm0, xmmword ptr [r12]"
      },
      {
        "addr": "142964110",
        "instruction": "movups xmm1, xmmword ptr [r12+10h]"
      },
      {
        "addr": "142964116",
        "instruction": "movups xmmword ptr [rsi+10h], xmm1"
      },
      {
        "addr": "14296411a",
        "instruction": "movups xmmword ptr [rsi], xmm0"
      },
      {
        "addr": "14296411d",
        "instruction": "mov rax, rsi"
      },
      {
        "addr": "142964120",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "142964124",
        "instruction": "pop rbx"
      },
      {
        "addr": "142964125",
        "instruction": "pop rdi"
      },
      {
        "addr": "142964126",
        "instruction": "pop rsi"
      },
      {
        "addr": "142964127",
        "instruction": "pop r12"
      },
      {
        "addr": "142964129",
        "instruction": "pop r13"
      },
      {
        "addr": "14296412b",
        "instruction": "pop r14"
      },
      {
        "addr": "14296412d",
        "instruction": "pop r15"
      },
      {
        "addr": "14296412f",
        "instruction": "pop rbp"
      },
      {
        "addr": "142964130",
        "instruction": "retn"
      },
      {
        "addr": "142964131",
        "instruction": "mov rax, cs:qword_1539D6320",
        "label": "loc_142964131",
        "refs": [
          {
            "addr": "0x1539d6320",
            "name": "qword_1539D6320"
          }
        ]
      },
      {
        "addr": "142964138",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "14296413e",
        "instruction": "call sub_1408D2AB0",
        "label": "loc_14296413E",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      },
      {
        "addr": "142964144",
        "instruction": "mov rax, cs:qword_1539D6320",
        "label": "loc_142964144",
        "refs": [
          {
            "addr": "0x1539d6320",
            "name": "qword_1539D6320"
          }
        ]
      },
      {
        "addr": "14296414b",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142964151",
        "instruction": "call sub_1408D2AB0",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      },
      {
        "addr": "142964160",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142964160"
      },
      {
        "addr": "142964165",
        "instruction": "push rbp"
      },
      {
        "addr": "142964166",
        "instruction": "push r15"
      },
      {
        "addr": "142964168",
        "instruction": "push r14"
      },
      {
        "addr": "14296416a",
        "instruction": "push r13"
      },
      {
        "addr": "14296416c",
        "instruction": "push r12"
      },
      {
        "addr": "14296416e",
        "instruction": "push rsi"
      },
      {
        "addr": "14296416f",
        "instruction": "push rdi"
      },
      {
        "addr": "142964170",
        "instruction": "push rbx"
      },
      {
        "addr": "142964171",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "142964175",
        "instruction": "lea rbp, [rdx+30h]"
      },
      {
        "addr": "142964179",
        "instruction": "mov rcx, [rbp+40h+var_48]"
      },
      {
        "addr": "14296417d",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142964182",
        "instruction": "nop"
      },
      {
        "addr": "142964183",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "142964187",
        "instruction": "pop rbx"
      },
      {
        "addr": "142964188",
        "instruction": "pop rdi"
      },
      {
        "addr": "142964189",
        "instruction": "pop rsi"
      },
      {
        "addr": "14296418a",
        "instruction": "pop r12"
      },
      {
        "addr": "14296418c",
        "instruction": "pop r13"
      },
      {
        "addr": "14296418e",
        "instruction": "pop r14"
      },
      {
        "addr": "142964190",
        "instruction": "pop r15"
      },
      {
        "addr": "142964192",
        "instruction": "pop rbp"
      },
      {
        "addr": "142964193",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_50",
        "offset": "0x20",
        "size": "0x1",
        "type": "char"
      },
      {
        "name": "var_48",
        "offset": "0x28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_40",
        "offset": "0x30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x78",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x88",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "_OWORD *",
    "arguments": [
      {
        "name": "arg0",
        "type": "_OWORD *"
      },
      {
        "name": "arg1",
        "type": "__int64 *"
      },
      {
        "name": "arg2",
        "type": "__int64 *"
      },
      {
        "name": "arg3",
        "type": "_QWORD *"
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
