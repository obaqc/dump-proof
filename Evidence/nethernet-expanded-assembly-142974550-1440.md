# NetherNet assembly 0x142974550 offset 1440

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
        "addr": "142975fd8",
        "instruction": "pop rsi"
      },
      {
        "addr": "142975fd9",
        "instruction": "pop r12"
      },
      {
        "addr": "142975fdb",
        "instruction": "pop r13"
      },
      {
        "addr": "142975fdd",
        "instruction": "pop r14"
      },
      {
        "addr": "142975fdf",
        "instruction": "pop r15"
      },
      {
        "addr": "142975fe1",
        "instruction": "pop rbp"
      },
      {
        "addr": "142975fe2",
        "instruction": "retn"
      },
      {
        "addr": "142975ff0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142975FF0"
      },
      {
        "addr": "142975ff5",
        "instruction": "push rbp"
      },
      {
        "addr": "142975ff6",
        "instruction": "push r15"
      },
      {
        "addr": "142975ff8",
        "instruction": "push r14"
      },
      {
        "addr": "142975ffa",
        "instruction": "push r13"
      },
      {
        "addr": "142975ffc",
        "instruction": "push r12"
      },
      {
        "addr": "142975ffe",
        "instruction": "push rsi"
      },
      {
        "addr": "142975fff",
        "instruction": "push rdi"
      },
      {
        "addr": "142976000",
        "instruction": "push rbx"
      },
      {
        "addr": "142976001",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976005",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297600c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976011",
        "instruction": "mov rdi, [rbp+3A0h+var_90]"
      },
      {
        "addr": "142976018",
        "instruction": "mov rsi, [rbp+3A0h+var_68]"
      },
      {
        "addr": "14297601f",
        "instruction": "mov rax, [rbp+3A0h+var_80]"
      },
      {
        "addr": "142976026",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142976029",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14297602c",
        "instruction": "jz short loc_14297603F",
        "refs": [
          {
            "addr": "0x14297603f",
            "name": "loc_14297603F"
          }
        ]
      },
      {
        "addr": "14297602e",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142976032",
        "instruction": "mov rcx, [rbp+3A0h+var_80]"
      },
      {
        "addr": "142976039",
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
        "addr": "14297603f",
        "instruction": "mov rcx, rdi",
        "label": "loc_14297603F"
      },
      {
        "addr": "142976042",
        "instruction": "call sub_140D13430",
        "refs": [
          {
            "addr": "0x140d13430",
            "name": "sub_140D13430"
          }
        ]
      },
      {
        "addr": "142976047",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14297604a",
        "instruction": "call sub_142994BD0",
        "refs": [
          {
            "addr": "0x142994bd0",
            "name": "sub_142994BD0"
          }
        ]
      },
      {
        "addr": "14297604f",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142976054",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976058",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976059",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297605a",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297605b",
        "instruction": "pop r12"
      },
      {
        "addr": "14297605d",
        "instruction": "pop r13"
      },
      {
        "addr": "14297605f",
        "instruction": "pop r14"
      },
      {
        "addr": "142976061",
        "instruction": "pop r15"
      },
      {
        "addr": "142976063",
        "instruction": "pop rbp"
      },
      {
        "addr": "142976064",
        "instruction": "retn"
      },
      {
        "addr": "142976070",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976070"
      },
      {
        "addr": "142976075",
        "instruction": "push rbp"
      },
      {
        "addr": "142976076",
        "instruction": "push r15"
      },
      {
        "addr": "142976078",
        "instruction": "push r14"
      },
      {
        "addr": "14297607a",
        "instruction": "push r13"
      },
      {
        "addr": "14297607c",
        "instruction": "push r12"
      },
      {
        "addr": "14297607e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297607f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976080",
        "instruction": "push rbx"
      },
      {
        "addr": "142976081",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976085",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297608c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976091",
        "instruction": "mov edx, 68h ; 'h'"
      },
      {
        "addr": "142976096",
        "instruction": "mov rcx, [rbp+3A0h+var_60]"
      },
      {
        "addr": "14297609d",
        "instruction": "call sub_1500BAE10",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429760a2",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "1429760a7",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "1429760ab",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429760ac",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429760ad",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429760ae",
        "instruction": "pop r12"
      },
      {
        "addr": "1429760b0",
        "instruction": "pop r13"
      },
      {
        "addr": "1429760b2",
        "instruction": "pop r14"
      },
      {
        "addr": "1429760b4",
        "instruction": "pop r15"
      },
      {
        "addr": "1429760b6",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429760b7",
        "instruction": "retn"
      },
      {
        "addr": "1429760c0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429760C0"
      },
      {
        "addr": "1429760c5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429760c6",
        "instruction": "push r15"
      },
      {
        "addr": "1429760c8",
        "instruction": "push r14"
      },
      {
        "addr": "1429760ca",
        "instruction": "push r13"
      },
      {
        "addr": "1429760cc",
        "instruction": "push r12"
      },
      {
        "addr": "1429760ce",
        "instruction": "push rsi"
      },
      {
        "addr": "1429760cf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429760d0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429760d1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "1429760d5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429760dc",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "1429760e1",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "1429760e8",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429760eb",
        "instruction": "jz short loc_1429760FE",
        "refs": [
          {
            "addr": "0x1429760fe",
            "name": "loc_1429760FE"
          }
        ]
      },
      {
        "addr": "1429760ed",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429760f1",
        "instruction": "lea rcx, [rbp+3A0h+var_210]"
      },
      {
        "addr": "1429760f8",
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
        "addr": "1429760fe",
        "instruction": "movaps xmm6, [rsp+90h+var_50]",
        "label": "loc_1429760FE"
      },
      {
        "addr": "142976103",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976107",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976108",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976109",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297610a",
        "instruction": "pop r12"
      },
      {
        "addr": "14297610c",
        "instruction": "pop r13"
      },
      {
        "addr": "14297610e",
        "instruction": "pop r14"
      },
      {
        "addr": "142976110",
        "instruction": "pop r15"
      },
      {
        "addr": "142976112",
        "instruction": "pop rbp"
      },
      {
        "addr": "142976113",
        "instruction": "retn"
      },
      {
        "addr": "142976120",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976120"
      },
      {
        "addr": "142976125",
        "instruction": "push rbp"
      },
      {
        "addr": "142976126",
        "instruction": "push r15"
      },
      {
        "addr": "142976128",
        "instruction": "push r14"
      },
      {
        "addr": "14297612a",
        "instruction": "push r13"
      },
      {
        "addr": "14297612c",
        "instruction": "push r12"
      },
      {
        "addr": "14297612e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297612f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976130",
        "instruction": "push rbx"
      },
      {
        "addr": "142976131",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976135",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297613c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976141",
        "instruction": "mov rcx, [rbp+3A0h+var_88]"
      },
      {
        "addr": "142976148",
        "instruction": "call sub_141109F70",
        "refs": [
          {
            "addr": "0x141109f70",
            "name": "sub_141109F70"
          }
        ]
      },
      {
        "addr": "14297614d",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142976152",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976156",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976157",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976158",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976159",
        "instruction": "pop r12"
      },
      {
        "addr": "14297615b",
        "instruction": "pop r13"
      },
      {
        "addr": "14297615d",
        "instruction": "pop r14"
      },
      {
        "addr": "14297615f",
        "instruction": "pop r15"
      },
      {
        "addr": "142976161",
        "instruction": "pop rbp"
      },
      {
        "addr": "142976162",
        "instruction": "retn"
      },
      {
        "addr": "142976170",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976170"
      },
      {
        "addr": "142976175",
        "instruction": "push rbp"
      },
      {
        "addr": "142976176",
        "instruction": "push r15"
      },
      {
        "addr": "142976178",
        "instruction": "push r14"
      },
      {
        "addr": "14297617a",
        "instruction": "push r13"
      },
      {
        "addr": "14297617c",
        "instruction": "push r12"
      },
      {
        "addr": "14297617e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297617f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976180",
        "instruction": "push rbx"
      },
      {
        "addr": "142976181",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976185",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297618c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976191",
        "instruction": "mov rcx, [rbp+3A0h+var_70]"
      },
      {
        "addr": "142976198",
        "instruction": "call sub_142992AF0",
        "refs": [
          {
            "addr": "0x142992af0",
            "name": "sub_142992AF0"
          }
        ]
      },
      {
        "addr": "14297619d",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "1429761a2",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "1429761a6",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429761a7",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429761a8",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429761a9",
        "instruction": "pop r12"
      },
      {
        "addr": "1429761ab",
        "instruction": "pop r13"
      },
      {
        "addr": "1429761ad",
        "instruction": "pop r14"
      },
      {
        "addr": "1429761af",
        "instruction": "pop r15"
      },
      {
        "addr": "1429761b1",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429761b2",
        "instruction": "retn"
      },
      {
        "addr": "1429761c0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429761C0"
      },
      {
        "addr": "1429761c5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429761c6",
        "instruction": "push r15"
      },
      {
        "addr": "1429761c8",
        "instruction": "push r14"
      },
      {
        "addr": "1429761ca",
        "instruction": "push r13"
      },
      {
        "addr": "1429761cc",
        "instruction": "push r12"
      },
      {
        "addr": "1429761ce",
        "instruction": "push rsi"
      },
      {
        "addr": "1429761cf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429761d0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429761d1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "1429761d5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429761dc",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "1429761e1",
        "instruction": "mov rcx, [rbp+3A0h+var_108]"
      },
      {
        "addr": "1429761e8",
        "instruction": "call sub_1429A2840",
        "refs": [
          {
            "addr": "0x1429a2840",
            "name": "sub_1429A2840"
          }
        ]
      },
      {
        "addr": "1429761ed",
        "instruction": "mov rax, [rbp+3A0h+var_90]"
      },
      {
        "addr": "1429761f4",
        "instruction": "mov rcx, [rax]"
      },
      {
        "addr": "1429761f7",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429761fa",
        "instruction": "jz short loc_14297620D",
        "refs": [
          {
            "addr": "0x14297620d",
            "name": "loc_14297620D"
          }
        ]
      },
      {
        "addr": "1429761fc",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429761ff",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142976202",
        "instruction": "mov edx, 1"
      },
      {
        "addr": "142976207",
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
        "addr": "14297620d",
        "instruction": "mov rcx, [rbp+3A0h+var_68]",
        "label": "loc_14297620D"
      },
      {
        "addr": "142976214",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142976219",
        "instruction": "mov rcx, [rbp+3A0h+var_80]"
      },
      {
        "addr": "142976220",
        "instruction": "call sub_142969960",
        "refs": [
          {
            "addr": "0x142969960",
            "name": "sub_142969960"
          }
        ]
      },
      {
        "addr": "142976225",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "14297622a",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "14297622e",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297622f",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976230",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976231",
        "instruction": "pop r12"
      },
      {
        "addr": "142976233",
        "instruction": "pop r13"
      },
      {
        "addr": "142976235",
        "instruction": "pop r14"
      },
      {
        "addr": "142976237",
        "instruction": "pop r15"
      },
      {
        "addr": "142976239",
        "instruction": "pop rbp"
      },
      {
        "addr": "14297623a",
        "instruction": "retn"
      },
      {
        "addr": "142976240",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976240"
      },
      {
        "addr": "142976245",
        "instruction": "push rbp"
      },
      {
        "addr": "142976246",
        "instruction": "push r15"
      },
      {
        "addr": "142976248",
        "instruction": "push r14"
      },
      {
        "addr": "14297624a",
        "instruction": "push r13"
      },
      {
        "addr": "14297624c",
        "instruction": "push r12"
      },
      {
        "addr": "14297624e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297624f",
        "instruction": "push rdi"
      },
      {
        "addr": "142976250",
        "instruction": "push rbx"
      },
      {
        "addr": "142976251",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "142976255",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297625c",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "142976261",
        "instruction": "mov rcx, [rbp+3A0h+var_70]"
      },
      {
        "addr": "142976268",
        "instruction": "call sub_142963B40",
        "refs": [
          {
            "addr": "0x142963b40",
            "name": "sub_142963B40"
          }
        ]
      },
      {
        "addr": "14297626d",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "142976272",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "142976276",
        "instruction": "pop rbx"
      },
      {
        "addr": "142976277",
        "instruction": "pop rdi"
      },
      {
        "addr": "142976278",
        "instruction": "pop rsi"
      },
      {
        "addr": "142976279",
        "instruction": "pop r12"
      },
      {
        "addr": "14297627b",
        "instruction": "pop r13"
      },
      {
        "addr": "14297627d",
        "instruction": "pop r14"
      },
      {
        "addr": "14297627f",
        "instruction": "pop r15"
      },
      {
        "addr": "142976281",
        "instruction": "pop rbp"
      },
      {
        "addr": "142976282",
        "instruction": "retn"
      },
      {
        "addr": "142976290",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142976290"
      },
      {
        "addr": "142976295",
        "instruction": "push rbp"
      },
      {
        "addr": "142976296",
        "instruction": "push r15"
      },
      {
        "addr": "142976298",
        "instruction": "push r14"
      },
      {
        "addr": "14297629a",
        "instruction": "push r13"
      },
      {
        "addr": "14297629c",
        "instruction": "push r12"
      },
      {
        "addr": "14297629e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297629f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429762a0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429762a1",
        "instruction": "sub rsp, 58h"
      },
      {
        "addr": "1429762a5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429762ac",
        "instruction": "movaps [rsp+90h+var_50], xmm6"
      },
      {
        "addr": "1429762b1",
        "instruction": "lea rcx, [rbp+3A0h+var_130]"
      },
      {
        "addr": "1429762b8",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429762bd",
        "instruction": "movaps xmm6, [rsp+90h+var_50]"
      },
      {
        "addr": "1429762c2",
        "instruction": "add rsp, 58h"
      },
      {
        "addr": "1429762c6",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429762c7",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429762c8",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429762c9",
        "instruction": "pop r12"
      },
      {
        "addr": "1429762cb",
        "instruction": "pop r13"
      },
      {
        "addr": "1429762cd",
        "instruction": "pop r14"
      },
      {
        "addr": "1429762cf",
        "instruction": "pop r15"
      },
      {
        "addr": "1429762d1",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429762d2",
        "instruction": "retn"
      },
      {
        "addr": "1429762e0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429762E0"
      },
      {
        "addr": "1429762e5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429762e6",
        "instruction": "push r15"
      },
      {
        "addr": "1429762e8",
        "instruction": "push r14"
      },
      {
        "addr": "1429762ea",
        "instruction": "push r13"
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
    "next": 1680
  }
}
```
