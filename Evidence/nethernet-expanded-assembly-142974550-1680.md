# NetherNet assembly 0x142974550 offset 1680

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x142974550",
  "asm": {
    "name": "sub_142974550",
    "start_ea": "0x142974550",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429762ec",
        "instruction": "push r12"
      },
      {
        "addr": "1429762ee",
        "instruction": "push rsi"
      },
      {
        "addr": "1429762ef",
        "instruction": "push rdi"
      },
      {
        "addr": "1429762f0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429762f1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "1429762f5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429762fc",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976301",
        "instruction": "lea rcx, [rbp+3A0h+var_E0]"
      },
      {
        "addr": "142976308",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "14297630d",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142976314",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142976317",
        "instruction": "jz short loc_14297632A",
        "refs": [
          {
            "addr": "0x14297632a",
            "name": "loc_14297632A"
          }
        ]
      },
      {
        "addr": "142976319",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14297631d",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142976324",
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
        "addr": "14297632a",
        "instruction": "movaps xmm6, [rsp+90h+var_50]",
        "label": "loc_14297632A"
      },
      {
        "addr": "14297632f",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976333",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976334",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976335",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976336",
        "instruction": "pop r12"
      },
      {
        "addr": "142976338",
        "instruction": "pop r13"
      },
      {
        "addr": "14297633a",
        "instruction": "pop r14"
      },
      {
        "addr": "14297633c",
        "instruction": "pop r15"
      },
      {
        "addr": "14297633e",
        "instruction": "pop rbp"
      },
      {
        "addr": "14297633f",
        "instruction": "retn"
      },
      {
        "addr": "142976340",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976340"
      },
      {
        "addr": "142976345",
        "instruction": "push rbp"
      },
      {
        "addr": "142976346",
        "instruction": "push r15"
      },
      {
        "addr": "142976348",
        "instruction": "push r14"
      },
      {
        "addr": "14297634a",
        "instruction": "push r13"
      },
      {
        "addr": "14297634c",
        "instruction": "push r12"
      },
      {
        "addr": "14297634e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297634f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976350",
        "instruction": "push rbx"
      },
      {
        "addr": "142976351",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976355",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297635c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976361",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142976368",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "14297636d",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142976372",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976376",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976377",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976378",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976379",
        "instruction": "pop r12"
      },
      {
        "addr": "14297637b",
        "instruction": "pop r13"
      },
      {
        "addr": "14297637d",
        "instruction": "pop r14"
      },
      {
        "addr": "14297637f",
        "instruction": "pop r15"
      },
      {
        "addr": "142976381",
        "instruction": "pop rbp"
      },
      {
        "addr": "142976382",
        "instruction": "retn"
      },
      {
        "addr": "142976390",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976390"
      },
      {
        "addr": "142976395",
        "instruction": "push rbp"
      },
      {
        "addr": "142976396",
        "instruction": "push r15"
      },
      {
        "addr": "142976398",
        "instruction": "push r14"
      },
      {
        "addr": "14297639a",
        "instruction": "push r13"
      },
      {
        "addr": "14297639c",
        "instruction": "push r12"
      },
      {
        "addr": "14297639e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297639f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429763a0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429763a1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "1429763a5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429763ac",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "1429763b1",
        "instruction": "mov edx, 2E8h"
      },
      {
        "addr": "1429763b6",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "1429763bd",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429763c2",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "1429763c7",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "1429763cb",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429763cc",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429763cd",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429763ce",
        "instruction": "pop r12"
      },
      {
        "addr": "1429763d0",
        "instruction": "pop r13"
      },
      {
        "addr": "1429763d2",
        "instruction": "pop r14"
      },
      {
        "addr": "1429763d4",
        "instruction": "pop r15"
      },
      {
        "addr": "1429763d6",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429763d7",
        "instruction": "retn"
      },
      {
        "addr": "1429763e0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429763E0"
      },
      {
        "addr": "1429763e5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429763e6",
        "instruction": "push r15"
      },
      {
        "addr": "1429763e8",
        "instruction": "push r14"
      },
      {
        "addr": "1429763ea",
        "instruction": "push r13"
      },
      {
        "addr": "1429763ec",
        "instruction": "push r12"
      },
      {
        "addr": "1429763ee",
        "instruction": "push rsi"
      },
      {
        "addr": "1429763ef",
        "instruction": "push rdi"
      },
      {
        "addr": "1429763f0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429763f1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "1429763f5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429763fc",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976401",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "142976408",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "14297640d",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142976412",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976416",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976417",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976418",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976419",
        "instruction": "pop r12"
      },
      {
        "addr": "14297641b",
        "instruction": "pop r13"
      },
      {
        "addr": "14297641d",
        "instruction": "pop r14"
      },
      {
        "addr": "14297641f",
        "instruction": "pop r15"
      },
      {
        "addr": "142976421",
        "instruction": "pop rbp"
      },
      {
        "addr": "142976422",
        "instruction": "retn"
      },
      {
        "addr": "142976430",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976430"
      },
      {
        "addr": "142976435",
        "instruction": "push rbp"
      },
      {
        "addr": "142976436",
        "instruction": "push r15"
      },
      {
        "addr": "142976438",
        "instruction": "push r14"
      },
      {
        "addr": "14297643a",
        "instruction": "push r13"
      },
      {
        "addr": "14297643c",
        "instruction": "push r12"
      },
      {
        "addr": "14297643e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297643f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976440",
        "instruction": "push rbx"
      },
      {
        "addr": "142976441",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976445",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297644c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976451",
        "instruction": "mov rdi, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142976458",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "14297645b",
        "instruction": "mov rsi, [rbp+3A0h+var_70]"
      },
      {
        "addr": "142976462",
        "instruction": "jz short loc_142976488",
        "refs": [
          {
            "addr": "0x142976488",
            "name": "loc_142976488"
          }
        ]
      },
      {
        "addr": "142976464",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "142976470",
        "instruction": "mov rcx, rsi",
        "label": "loc_142976470"
      },
      {
        "addr": "142976473",
        "instruction": "call sub_140078AD0",
        "refs": [
          {
            "addr": "0x140078ad0",
            "name": "sub_140078AD0"
          }
        ]
      },
      {
        "addr": "142976478",
        "instruction": "add rsi, 0D0h"
      },
      {
        "addr": "14297647f",
        "instruction": "add rdi, 0FFFFFFFFFFFFFF30h"
      },
      {
        "addr": "142976486",
        "instruction": "jnz short loc_142976470",
        "refs": [
          {
            "addr": "0x142976470",
            "name": "loc_142976470"
          }
        ]
      },
      {
        "addr": "142976488",
        "instruction": "movaps xmm6, [rsp+90h+var_50]",
        "label": "loc_142976488"
      },
      {
        "addr": "14297648d",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976491",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976492",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976493",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976494",
        "instruction": "pop r12"
      },
      {
        "addr": "142976496",
        "instruction": "pop r13"
      },
      {
        "addr": "142976498",
        "instruction": "pop r14"
      },
      {
        "addr": "14297649a",
        "instruction": "pop r15"
      },
      {
        "addr": "14297649c",
        "instruction": "pop rbp"
      },
      {
        "addr": "14297649d",
        "instruction": "retn"
      },
      {
        "addr": "1429764a0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429764A0"
      },
      {
        "addr": "1429764a5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429764a6",
        "instruction": "push r15"
      },
      {
        "addr": "1429764a8",
        "instruction": "push r14"
      },
      {
        "addr": "1429764aa",
        "instruction": "push r13"
      },
      {
        "addr": "1429764ac",
        "instruction": "push r12"
      },
      {
        "addr": "1429764ae",
        "instruction": "push rsi"
      },
      {
        "addr": "1429764af",
        "instruction": "push rdi"
      },
      {
        "addr": "1429764b0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429764b1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "1429764b5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429764bc",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "1429764c1",
        "instruction": "mov rdi, [rbp+3A0h+var_60]"
      },
      {
        "addr": "1429764c8",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "1429764cb",
        "instruction": "mov rsi, [rbp+3A0h+var_80]"
      },
      {
        "addr": "1429764d2",
        "instruction": "jz short loc_1429764F8",
        "refs": [
          {
            "addr": "0x1429764f8",
            "name": "loc_1429764F8"
          }
        ]
      },
      {
        "addr": "1429764d4",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429764e0",
        "instruction": "mov rcx, rsi",
        "label": "loc_1429764E0"
      },
      {
        "addr": "1429764e3",
        "instruction": "call sub_140078AD0",
        "refs": [
          {
            "addr": "0x140078ad0",
            "name": "sub_140078AD0"
          }
        ]
      },
      {
        "addr": "1429764e8",
        "instruction": "add rsi, 0D0h"
      },
      {
        "addr": "1429764ef",
        "instruction": "add rdi, 0FFFFFFFFFFFFFF30h"
      },
      {
        "addr": "1429764f6",
        "instruction": "jnz short loc_1429764E0",
        "refs": [
          {
            "addr": "0x1429764e0",
            "name": "loc_1429764E0"
          }
        ]
      },
      {
        "addr": "1429764f8",
        "instruction": "movaps xmm6, [rsp+90h+var_50]",
        "label": "loc_1429764F8"
      },
      {
        "addr": "1429764fd",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976501",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976502",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976503",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976504",
        "instruction": "pop r12"
      },
      {
        "addr": "142976506",
        "instruction": "pop r13"
      },
      {
        "addr": "142976508",
        "instruction": "pop r14"
      },
      {
        "addr": "14297650a",
        "instruction": "pop r15"
      },
      {
        "addr": "14297650c",
        "instruction": "pop rbp"
      },
      {
        "addr": "14297650d",
        "instruction": "retn"
      },
      {
        "addr": "142976510",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976510"
      },
      {
        "addr": "142976515",
        "instruction": "push rbp"
      },
      {
        "addr": "142976516",
        "instruction": "push r15"
      },
      {
        "addr": "142976518",
        "instruction": "push r14"
      },
      {
        "addr": "14297651a",
        "instruction": "push r13"
      },
      {
        "addr": "14297651c",
        "instruction": "push r12"
      },
      {
        "addr": "14297651e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297651f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976520",
        "instruction": "push rbx"
      },
      {
        "addr": "142976521",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976525",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297652c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976531",
        "instruction": "mov rdi, [rbp+3A0h+var_60]"
      },
      {
        "addr": "142976538",
        "instruction": "test rdi, rdi"
      },
      {
        "addr": "14297653b",
        "instruction": "mov rsi, [rbp+3A0h+var_70]"
      },
      {
        "addr": "142976542",
        "instruction": "jz short loc_142976568",
        "refs": [
          {
            "addr": "0x142976568",
            "name": "loc_142976568"
          }
        ]
      },
      {
        "addr": "142976544",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "142976550",
        "instruction": "mov rcx, rsi",
        "label": "loc_142976550"
      },
      {
        "addr": "142976553",
        "instruction": "call sub_140078AD0",
        "refs": [
          {
            "addr": "0x140078ad0",
            "name": "sub_140078AD0"
          }
        ]
      },
      {
        "addr": "142976558",
        "instruction": "add rsi, 0D0h"
      },
      {
        "addr": "14297655f",
        "instruction": "add rdi, 0FFFFFFFFFFFFFF30h"
      },
      {
        "addr": "142976566",
        "instruction": "jnz short loc_142976550",
        "refs": [
          {
            "addr": "0x142976550",
            "name": "loc_142976550"
          }
        ]
      },
      {
        "addr": "142976568",
        "instruction": "movaps xmm6, [rsp+90h+var_50]",
        "label": "loc_142976568"
      },
      {
        "addr": "14297656d",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976571",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976572",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976573",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976574",
        "instruction": "pop r12"
      },
      {
        "addr": "142976576",
        "instruction": "pop r13"
      },
      {
        "addr": "142976578",
        "instruction": "pop r14"
      },
      {
        "addr": "14297657a",
        "instruction": "pop r15"
      },
      {
        "addr": "14297657c",
        "instruction": "pop rbp"
      },
      {
        "addr": "14297657d",
        "instruction": "retn"
      },
      {
        "addr": "142976580",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976580"
      },
      {
        "addr": "142976585",
        "instruction": "push rbp"
      },
      {
        "addr": "142976586",
        "instruction": "push r15"
      },
      {
        "addr": "142976588",
        "instruction": "push r14"
      },
      {
        "addr": "14297658a",
        "instruction": "push r13"
      },
      {
        "addr": "14297658c",
        "instruction": "push r12"
      },
      {
        "addr": "14297658e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297658f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976590",
        "instruction": "push rbx"
      },
      {
        "addr": "142976591",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976595",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297659c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "1429765a1",
        "instruction": "lea rcx, [rbp+3A0h+var_B8]"
      },
      {
        "addr": "1429765a8",
        "instruction": "call sub_1429A13A0",
        "refs": [
          {
            "addr": "0x1429a13a0",
            "name": "sub_1429A13A0"
          }
        ]
      },
      {
        "addr": "1429765ad",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "1429765b2",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "1429765b6",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429765b7",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429765b8",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429765b9",
        "instruction": "pop r12"
      },
      {
        "addr": "1429765bb",
        "instruction": "pop r13"
      },
      {
        "addr": "1429765bd",
        "instruction": "pop r14"
      },
      {
        "addr": "1429765bf",
        "instruction": "pop r15"
      },
      {
        "addr": "1429765c1",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429765c2",
        "instruction": "retn"
      },
      {
        "addr": "1429765d0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429765D0"
      },
      {
        "addr": "1429765d5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429765d6",
        "instruction": "push r15"
      },
      {
        "addr": "1429765d8",
        "instruction": "push r14"
      },
      {
        "addr": "1429765da",
        "instruction": "push r13"
      },
      {
        "addr": "1429765dc",
        "instruction": "push r12"
      },
      {
        "addr": "1429765de",
        "instruction": "push rsi"
      },
      {
        "addr": "1429765df",
        "instruction": "push rdi"
      },
      {
        "addr": "1429765e0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429765e1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "1429765e5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429765ec",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "1429765f1",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "1429765f8",
        "instruction": "call sub_140078AD0",
        "refs": [
          {
            "addr": "0x140078ad0",
            "name": "sub_140078AD0"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x78",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_3F8",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3F0",
        "offset": "0x88",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_3E8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3E0",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D0",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3C8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xc0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_380",
        "offset": "0xf8",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_270",
        "offset": "0x208",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_26C",
        "offset": "0x20c",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_266",
        "offset": "0x212",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_250",
        "offset": "0x228",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_248",
        "offset": "0x230",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_240",
        "offset": "0x238",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_238",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_230",
        "offset": "0x248",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_228",
        "offset": "0x250",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_220",
        "offset": "0x258",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x268",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0x278",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x280",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1D8",
        "offset": "0x2a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1B8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x2d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x2d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x338",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_130",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x370",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x390",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x398",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x3a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x3c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x3d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x3f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x400",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x408",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x410",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x420",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x428",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x478",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x480",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x490",
        "size": "0x8",
        "type": "_QWORD"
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
      },
      {
        "name": "arg3",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1944,
  "cursor": {
    "next": 1920
  }
}
```
