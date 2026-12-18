# NetherNet assembly 0x142970920 offset 1440

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x142970920",
  "asm": {
    "name": "sub_142970920",
    "start_ea": "0x142970920",
    "segment": ".text",
    "lines": [
      {
        "addr": "14297236d",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297236e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297236f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142972370",
        "instruction": "pop r12"
      },
      {
        "addr": "142972372",
        "instruction": "pop r13"
      },
      {
        "addr": "142972374",
        "instruction": "pop r14"
      },
      {
        "addr": "142972376",
        "instruction": "pop r15"
      },
      {
        "addr": "142972378",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972379",
        "instruction": "retn"
      },
      {
        "addr": "142972380",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972380"
      },
      {
        "addr": "142972385",
        "instruction": "push rbp"
      },
      {
        "addr": "142972386",
        "instruction": "push r15"
      },
      {
        "addr": "142972388",
        "instruction": "push r14"
      },
      {
        "addr": "14297238a",
        "instruction": "push r13"
      },
      {
        "addr": "14297238c",
        "instruction": "push r12"
      },
      {
        "addr": "14297238e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297238f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972390",
        "instruction": "push rbx"
      },
      {
        "addr": "142972391",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972395",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297239c",
        "instruction": "lea rcx, [rbp+370h+var_260]"
      },
      {
        "addr": "1429723a3",
        "instruction": "call sub_142968710",
        "refs": [
          {
            "addr": "0x142968710",
            "name": "sub_142968710"
          }
        ]
      },
      {
        "addr": "1429723a8",
        "instruction": "mov [rbp+370h+var_41], 0"
      },
      {
        "addr": "1429723af",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429723b3",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429723b4",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429723b5",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429723b6",
        "instruction": "pop r12"
      },
      {
        "addr": "1429723b8",
        "instruction": "pop r13"
      },
      {
        "addr": "1429723ba",
        "instruction": "pop r14"
      },
      {
        "addr": "1429723bc",
        "instruction": "pop r15"
      },
      {
        "addr": "1429723be",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429723bf",
        "instruction": "retn"
      },
      {
        "addr": "1429723c0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429723C0"
      },
      {
        "addr": "1429723c5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429723c6",
        "instruction": "push r15"
      },
      {
        "addr": "1429723c8",
        "instruction": "push r14"
      },
      {
        "addr": "1429723ca",
        "instruction": "push r13"
      },
      {
        "addr": "1429723cc",
        "instruction": "push r12"
      },
      {
        "addr": "1429723ce",
        "instruction": "push rsi"
      },
      {
        "addr": "1429723cf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429723d0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429723d1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429723d5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429723dc",
        "instruction": "cmp [rbp+370h+var_41], 1"
      },
      {
        "addr": "1429723e3",
        "instruction": "jnz short loc_1429723F2",
        "refs": [
          {
            "addr": "0x1429723f2",
            "name": "loc_1429723F2"
          }
        ]
      },
      {
        "addr": "1429723e5",
        "instruction": "lea rcx, [rbp+370h+var_230]"
      },
      {
        "addr": "1429723ec",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429723f1",
        "instruction": "nop"
      },
      {
        "addr": "1429723f2",
        "instruction": "add rsp, 38h",
        "label": "loc_1429723F2"
      },
      {
        "addr": "1429723f6",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429723f7",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429723f8",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429723f9",
        "instruction": "pop r12"
      },
      {
        "addr": "1429723fb",
        "instruction": "pop r13"
      },
      {
        "addr": "1429723fd",
        "instruction": "pop r14"
      },
      {
        "addr": "1429723ff",
        "instruction": "pop r15"
      },
      {
        "addr": "142972401",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972402",
        "instruction": "retn"
      },
      {
        "addr": "142972410",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972410"
      },
      {
        "addr": "142972415",
        "instruction": "push rbp"
      },
      {
        "addr": "142972416",
        "instruction": "push r15"
      },
      {
        "addr": "142972418",
        "instruction": "push r14"
      },
      {
        "addr": "14297241a",
        "instruction": "push r13"
      },
      {
        "addr": "14297241c",
        "instruction": "push r12"
      },
      {
        "addr": "14297241e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297241f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972420",
        "instruction": "push rbx"
      },
      {
        "addr": "142972421",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972425",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297242c",
        "instruction": "lea rcx, [rbp+370h+var_110]"
      },
      {
        "addr": "142972433",
        "instruction": "call sub_14020EFF0",
        "refs": [
          {
            "addr": "0x14020eff0",
            "name": "sub_14020EFF0"
          }
        ]
      },
      {
        "addr": "142972438",
        "instruction": "nop"
      },
      {
        "addr": "142972439",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "14297243d",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297243e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297243f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142972440",
        "instruction": "pop r12"
      },
      {
        "addr": "142972442",
        "instruction": "pop r13"
      },
      {
        "addr": "142972444",
        "instruction": "pop r14"
      },
      {
        "addr": "142972446",
        "instruction": "pop r15"
      },
      {
        "addr": "142972448",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972449",
        "instruction": "retn"
      },
      {
        "addr": "142972450",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972450"
      },
      {
        "addr": "142972455",
        "instruction": "push rbp"
      },
      {
        "addr": "142972456",
        "instruction": "push r15"
      },
      {
        "addr": "142972458",
        "instruction": "push r14"
      },
      {
        "addr": "14297245a",
        "instruction": "push r13"
      },
      {
        "addr": "14297245c",
        "instruction": "push r12"
      },
      {
        "addr": "14297245e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297245f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972460",
        "instruction": "push rbx"
      },
      {
        "addr": "142972461",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972465",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297246c",
        "instruction": "movsx rcx, [rbp+370h+var_A8]"
      },
      {
        "addr": "142972474",
        "instruction": "inc rcx"
      },
      {
        "addr": "142972477",
        "instruction": "lea rdx, [rbp+370h+var_110]"
      },
      {
        "addr": "14297247e",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "142972483",
        "instruction": "nop"
      },
      {
        "addr": "142972484",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "142972488",
        "instruction": "pop rbx"
      },
      {
        "addr": "142972489",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297248a",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297248b",
        "instruction": "pop r12"
      },
      {
        "addr": "14297248d",
        "instruction": "pop r13"
      },
      {
        "addr": "14297248f",
        "instruction": "pop r14"
      },
      {
        "addr": "142972491",
        "instruction": "pop r15"
      },
      {
        "addr": "142972493",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972494",
        "instruction": "retn"
      },
      {
        "addr": "1429724a0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429724A0"
      },
      {
        "addr": "1429724a5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429724a6",
        "instruction": "push r15"
      },
      {
        "addr": "1429724a8",
        "instruction": "push r14"
      },
      {
        "addr": "1429724aa",
        "instruction": "push r13"
      },
      {
        "addr": "1429724ac",
        "instruction": "push r12"
      },
      {
        "addr": "1429724ae",
        "instruction": "push rsi"
      },
      {
        "addr": "1429724af",
        "instruction": "push rdi"
      },
      {
        "addr": "1429724b0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429724b1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429724b5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429724bc",
        "instruction": "movsx rcx, [rbp+370h+var_1F0]"
      },
      {
        "addr": "1429724c4",
        "instruction": "inc rcx"
      },
      {
        "addr": "1429724c7",
        "instruction": "lea rdx, [rbp+370h+var_260]"
      },
      {
        "addr": "1429724ce",
        "instruction": "call sub_1429A02C0",
        "refs": [
          {
            "addr": "0x1429a02c0",
            "name": "sub_1429A02C0"
          }
        ]
      },
      {
        "addr": "1429724d3",
        "instruction": "nop"
      },
      {
        "addr": "1429724d4",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429724d8",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429724d9",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429724da",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429724db",
        "instruction": "pop r12"
      },
      {
        "addr": "1429724dd",
        "instruction": "pop r13"
      },
      {
        "addr": "1429724df",
        "instruction": "pop r14"
      },
      {
        "addr": "1429724e1",
        "instruction": "pop r15"
      },
      {
        "addr": "1429724e3",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429724e4",
        "instruction": "retn"
      },
      {
        "addr": "1429724f0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429724F0"
      },
      {
        "addr": "1429724f5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429724f6",
        "instruction": "push r15"
      },
      {
        "addr": "1429724f8",
        "instruction": "push r14"
      },
      {
        "addr": "1429724fa",
        "instruction": "push r13"
      },
      {
        "addr": "1429724fc",
        "instruction": "push r12"
      },
      {
        "addr": "1429724fe",
        "instruction": "push rsi"
      },
      {
        "addr": "1429724ff",
        "instruction": "push rdi"
      },
      {
        "addr": "142972500",
        "instruction": "push rbx"
      },
      {
        "addr": "142972501",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972505",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297250c",
        "instruction": "lea rcx, [rbp+370h+var_3B8]"
      },
      {
        "addr": "142972510",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142972515",
        "instruction": "nop"
      },
      {
        "addr": "142972516",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "14297251a",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297251b",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297251c",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297251d",
        "instruction": "pop r12"
      },
      {
        "addr": "14297251f",
        "instruction": "pop r13"
      },
      {
        "addr": "142972521",
        "instruction": "pop r14"
      },
      {
        "addr": "142972523",
        "instruction": "pop r15"
      },
      {
        "addr": "142972525",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972526",
        "instruction": "retn"
      },
      {
        "addr": "142972530",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972530"
      },
      {
        "addr": "142972535",
        "instruction": "push rbp"
      },
      {
        "addr": "142972536",
        "instruction": "push r15"
      },
      {
        "addr": "142972538",
        "instruction": "push r14"
      },
      {
        "addr": "14297253a",
        "instruction": "push r13"
      },
      {
        "addr": "14297253c",
        "instruction": "push r12"
      },
      {
        "addr": "14297253e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297253f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972540",
        "instruction": "push rbx"
      },
      {
        "addr": "142972541",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972545",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297254c",
        "instruction": "lea rcx, [rbp+370h+var_180]"
      },
      {
        "addr": "142972553",
        "instruction": "call sub_142972BB0",
        "refs": [
          {
            "addr": "0x142972bb0",
            "name": "sub_142972BB0"
          }
        ]
      },
      {
        "addr": "142972558",
        "instruction": "lea rcx, [rbp+370h+var_320]"
      },
      {
        "addr": "14297255c",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142972561",
        "instruction": "nop"
      },
      {
        "addr": "142972562",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "142972566",
        "instruction": "pop rbx"
      },
      {
        "addr": "142972567",
        "instruction": "pop rdi"
      },
      {
        "addr": "142972568",
        "instruction": "pop rsi"
      },
      {
        "addr": "142972569",
        "instruction": "pop r12"
      },
      {
        "addr": "14297256b",
        "instruction": "pop r13"
      },
      {
        "addr": "14297256d",
        "instruction": "pop r14"
      },
      {
        "addr": "14297256f",
        "instruction": "pop r15"
      },
      {
        "addr": "142972571",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972572",
        "instruction": "retn"
      },
      {
        "addr": "142972580",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972580"
      },
      {
        "addr": "142972585",
        "instruction": "push rbp"
      },
      {
        "addr": "142972586",
        "instruction": "push r15"
      },
      {
        "addr": "142972588",
        "instruction": "push r14"
      },
      {
        "addr": "14297258a",
        "instruction": "push r13"
      },
      {
        "addr": "14297258c",
        "instruction": "push r12"
      },
      {
        "addr": "14297258e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297258f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972590",
        "instruction": "push rbx"
      },
      {
        "addr": "142972591",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972595",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297259c",
        "instruction": "mov rcx, [rbp+370h+var_98]"
      },
      {
        "addr": "1429725a3",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429725a8",
        "instruction": "nop"
      },
      {
        "addr": "1429725a9",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429725ad",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429725ae",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429725af",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429725b0",
        "instruction": "pop r12"
      },
      {
        "addr": "1429725b2",
        "instruction": "pop r13"
      },
      {
        "addr": "1429725b4",
        "instruction": "pop r14"
      },
      {
        "addr": "1429725b6",
        "instruction": "pop r15"
      },
      {
        "addr": "1429725b8",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429725b9",
        "instruction": "retn"
      },
      {
        "addr": "1429725c0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429725C0"
      },
      {
        "addr": "1429725c5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429725c6",
        "instruction": "push r15"
      },
      {
        "addr": "1429725c8",
        "instruction": "push r14"
      },
      {
        "addr": "1429725ca",
        "instruction": "push r13"
      },
      {
        "addr": "1429725cc",
        "instruction": "push r12"
      },
      {
        "addr": "1429725ce",
        "instruction": "push rsi"
      },
      {
        "addr": "1429725cf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429725d0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429725d1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429725d5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429725dc",
        "instruction": "call __std_terminate",
        "refs": [
          {
            "addr": "0x1500cbed0",
            "name": "__std_terminate"
          }
        ]
      },
      {
        "addr": "1429725e1",
        "instruction": "int 3; Trap to Debugger",
        "comments": [
          "Trap to Debugger"
        ]
      },
      {
        "addr": "1429725f0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429725F0"
      },
      {
        "addr": "1429725f5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429725f6",
        "instruction": "push r15"
      },
      {
        "addr": "1429725f8",
        "instruction": "push r14"
      },
      {
        "addr": "1429725fa",
        "instruction": "push r13"
      },
      {
        "addr": "1429725fc",
        "instruction": "push r12"
      },
      {
        "addr": "1429725fe",
        "instruction": "push rsi"
      },
      {
        "addr": "1429725ff",
        "instruction": "push rdi"
      },
      {
        "addr": "142972600",
        "instruction": "push rbx"
      },
      {
        "addr": "142972601",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972605",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297260c",
        "instruction": "lea rcx, [rbp+370h+var_210]"
      },
      {
        "addr": "142972613",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142972618",
        "instruction": "mov [rbp+370h+var_41], 1"
      },
      {
        "addr": "14297261f",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "142972623",
        "instruction": "pop rbx"
      },
      {
        "addr": "142972624",
        "instruction": "pop rdi"
      },
      {
        "addr": "142972625",
        "instruction": "pop rsi"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x88",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_3C8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3A0",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_368",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_360",
        "offset": "0xf8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_350",
        "offset": "0x108",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_348",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_340",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_338",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_330",
        "offset": "0x128",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_32F",
        "offset": "0x129",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_328",
        "offset": "0x130",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_320",
        "offset": "0x138",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_310",
        "offset": "0x148",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_300",
        "offset": "0x158",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F8",
        "offset": "0x160",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F0",
        "offset": "0x168",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2E8",
        "offset": "0x170",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E7",
        "offset": "0x171",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_2E0",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D0",
        "offset": "0x188",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0x198",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2B0",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2A0",
        "offset": "0x1b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_280",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_270",
        "offset": "0x1e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_268",
        "offset": "0x1f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_260",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_250",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_240",
        "offset": "0x218",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x238",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_210",
        "offset": "0x248",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0x268",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1A0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_198",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x2c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_180",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_160",
        "offset": "0x2f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0x300",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_148",
        "offset": "0x310",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Src",
        "offset": "0x320",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x330",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_110",
        "offset": "0x348",
        "size": "0x10",
        "type": "void *[2]"
      },
      {
        "name": "var_100",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x368",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x390",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x3b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_A0",
        "offset": "0x3b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3d0",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_80",
        "offset": "0x3d8",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_78",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x3e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_60",
        "offset": "0x3f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x408",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_42",
        "offset": "0x416",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_41",
        "offset": "0x417",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_40",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x458",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x460",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x470",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "unsigned __int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "__int128 *"
      },
      {
        "name": "arg2",
        "type": "__int128 *"
      },
      {
        "name": "arg3",
        "type": "_OWORD *"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1739,
  "cursor": {
    "next": 1680
  }
}
```
