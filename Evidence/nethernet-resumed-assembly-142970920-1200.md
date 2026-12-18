# NetherNet assembly 0x142970920 offset 1200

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
        "addr": "14297205a",
        "instruction": "mov rdx, [rcx+8]"
      },
      {
        "addr": "14297205e",
        "instruction": "mov rdx, [rdx+8]"
      },
      {
        "addr": "142972062",
        "instruction": "mov byte ptr [rdx+18h], 0"
      },
      {
        "addr": "142972066",
        "instruction": "mov rdx, [rcx+8]"
      },
      {
        "addr": "14297206a",
        "instruction": "mov rdx, [rdx+8]"
      },
      {
        "addr": "14297206e",
        "instruction": "mov r8, [rdx]"
      },
      {
        "addr": "142972071",
        "instruction": "mov r9, [r8+10h]"
      },
      {
        "addr": "142972075",
        "instruction": "mov [rdx], r9"
      },
      {
        "addr": "142972078",
        "instruction": "cmp byte ptr [r9+19h], 0"
      },
      {
        "addr": "14297207d",
        "instruction": "jnz short loc_142972083",
        "refs": [
          {
            "addr": "0x142972083",
            "name": "loc_142972083"
          }
        ]
      },
      {
        "addr": "14297207f",
        "instruction": "mov [r9+8], rdx"
      },
      {
        "addr": "142972083",
        "instruction": "mov r9, [rdx+8]",
        "label": "loc_142972083"
      },
      {
        "addr": "142972087",
        "instruction": "mov [r8+8], r9"
      },
      {
        "addr": "14297208b",
        "instruction": "mov r10, [rdi+1E0h]"
      },
      {
        "addr": "142972092",
        "instruction": "cmp rdx, [r10+8]"
      },
      {
        "addr": "142972096",
        "instruction": "jz short loc_1429720A7",
        "refs": [
          {
            "addr": "0x1429720a7",
            "name": "loc_1429720A7"
          }
        ]
      },
      {
        "addr": "142972098",
        "instruction": "cmp rdx, [r9+10h]"
      },
      {
        "addr": "14297209c",
        "instruction": "jz short loc_1429720B1",
        "refs": [
          {
            "addr": "0x1429720b1",
            "name": "loc_1429720B1"
          }
        ]
      },
      {
        "addr": "14297209e",
        "instruction": "mov [r9], r8"
      },
      {
        "addr": "1429720a1",
        "instruction": "mov [r8+10h], rdx"
      },
      {
        "addr": "1429720a5",
        "instruction": "jmp short loc_14297203D",
        "refs": [
          {
            "addr": "0x14297203d",
            "name": "loc_14297203D"
          }
        ]
      },
      {
        "addr": "1429720a7",
        "instruction": "mov [r10+8], r8",
        "label": "loc_1429720A7"
      },
      {
        "addr": "1429720ab",
        "instruction": "mov [r8+10h], rdx"
      },
      {
        "addr": "1429720af",
        "instruction": "jmp short loc_14297203D",
        "refs": [
          {
            "addr": "0x14297203d",
            "name": "loc_14297203D"
          }
        ]
      },
      {
        "addr": "1429720b1",
        "instruction": "mov [r9+10h], r8",
        "label": "loc_1429720B1"
      },
      {
        "addr": "1429720b5",
        "instruction": "mov [r8+10h], rdx"
      },
      {
        "addr": "1429720b9",
        "instruction": "jmp short loc_14297203D",
        "refs": [
          {
            "addr": "0x14297203d",
            "name": "loc_14297203D"
          }
        ]
      },
      {
        "addr": "1429720bb",
        "instruction": "mov ecx, 58h ; 'X'",
        "label": "loc_1429720BB"
      },
      {
        "addr": "1429720c0",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429720c5",
        "instruction": "nop"
      },
      {
        "addr": "1429720c6",
        "instruction": "jmp loc_142970D4B",
        "refs": [
          {
            "addr": "0x142970d4b",
            "name": "loc_142970D4B"
          }
        ]
      },
      {
        "addr": "1429720cb",
        "instruction": "mov ecx, 100h",
        "label": "loc_1429720CB"
      },
      {
        "addr": "1429720d0",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429720d5",
        "instruction": "nop"
      },
      {
        "addr": "1429720d6",
        "instruction": "jmp loc_142971ABE",
        "refs": [
          {
            "addr": "0x142971abe",
            "name": "loc_142971ABE"
          }
        ]
      },
      {
        "addr": "1429720db",
        "instruction": "lea rcx, [r13+28h]",
        "label": "loc_1429720DB"
      },
      {
        "addr": "1429720df",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429720e4",
        "instruction": "nop"
      },
      {
        "addr": "1429720e5",
        "instruction": "jmp loc_14297147D",
        "refs": [
          {
            "addr": "0x14297147d",
            "name": "loc_14297147D"
          }
        ]
      },
      {
        "addr": "1429720ea",
        "instruction": "mov rcx, [rbp+370h+var_328]",
        "label": "loc_1429720EA"
      },
      {
        "addr": "1429720ee",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429720f3",
        "instruction": "nop"
      },
      {
        "addr": "1429720f4",
        "instruction": "lea rcx, [r14+28h]",
        "label": "loc_1429720F4"
      },
      {
        "addr": "1429720f8",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429720fd",
        "instruction": "nop"
      },
      {
        "addr": "1429720fe",
        "instruction": "jmp loc_142971864",
        "refs": [
          {
            "addr": "0x142971864",
            "name": "loc_142971864"
          }
        ]
      },
      {
        "addr": "142972103",
        "instruction": "lea rcx, [r14+1]",
        "label": "loc_142972103"
      },
      {
        "addr": "142972107",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14297210c",
        "instruction": "nop"
      },
      {
        "addr": "14297210d",
        "instruction": "xor r13d, r13d"
      },
      {
        "addr": "142972110",
        "instruction": "jmp loc_14297188C",
        "refs": [
          {
            "addr": "0x14297188c",
            "name": "loc_14297188C"
          }
        ]
      },
      {
        "addr": "142972115",
        "instruction": "mov [rbp+370h+var_41], 1",
        "label": "loc_142972115"
      },
      {
        "addr": "14297211c",
        "instruction": "lea rcx, [r14+28h]",
        "label": "loc_14297211C"
      },
      {
        "addr": "142972120",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "142972125",
        "instruction": "nop"
      },
      {
        "addr": "142972126",
        "instruction": "jmp loc_142971973",
        "refs": [
          {
            "addr": "0x142971973",
            "name": "loc_142971973"
          }
        ]
      },
      {
        "addr": "14297212b",
        "instruction": "mov [rbp+370h+var_41], 1",
        "label": "loc_14297212B"
      },
      {
        "addr": "142972132",
        "instruction": "lea rcx, [r14+1]"
      },
      {
        "addr": "142972136",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14297213b",
        "instruction": "nop"
      },
      {
        "addr": "14297213c",
        "instruction": "xor r15d, r15d"
      },
      {
        "addr": "14297213f",
        "instruction": "jmp loc_1429719A6",
        "refs": [
          {
            "addr": "0x1429719a6",
            "name": "loc_1429719A6"
          }
        ]
      },
      {
        "addr": "142972144",
        "instruction": "mov [rsp+3F0h+Reserved], 0; Reserved",
        "label": "loc_142972144",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "14297214d",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "14297214f",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "142972151",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "142972154",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "142972157",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "14297215e",
        "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
        "label": "loc_14297215E",
        "refs": [
          {
            "addr": "0x1408aa060",
            "name": "unknown_libname_5"
          }
        ]
      },
      {
        "addr": "142972164",
        "instruction": "mov rax, cs:qword_1539D6320",
        "label": "loc_142972164",
        "refs": [
          {
            "addr": "0x1539d6320",
            "name": "qword_1539D6320"
          }
        ]
      },
      {
        "addr": "14297216b",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142972171",
        "instruction": "call sub_1408D2AB0",
        "label": "loc_142972171",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      },
      {
        "addr": "142972177",
        "instruction": "mov rax, cs:qword_1539D6320",
        "label": "loc_142972177",
        "refs": [
          {
            "addr": "0x1539d6320",
            "name": "qword_1539D6320"
          }
        ]
      },
      {
        "addr": "14297217e",
        "instruction": "mov dword ptr [rax], 0DEADC0DEh"
      },
      {
        "addr": "142972184",
        "instruction": "call sub_1408D2AB0",
        "refs": [
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          }
        ]
      },
      {
        "addr": "14297218a",
        "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
        "label": "loc_14297218A",
        "refs": [
          {
            "addr": "0x1408aa060",
            "name": "unknown_libname_5"
          }
        ]
      },
      {
        "addr": "142972190",
        "instruction": "mov [rbp+370h+var_41], 1",
        "label": "loc_142972190"
      },
      {
        "addr": "142972197",
        "instruction": "call unknown_libname_5; Microsoft VisualC v14 64bit runtime",
        "label": "loc_142972197",
        "refs": [
          {
            "addr": "0x1408aa060",
            "name": "unknown_libname_5"
          }
        ]
      },
      {
        "addr": "14297219d",
        "instruction": "call unknown_libname_7; Microsoft VisualC v14 64bit runtime",
        "label": "loc_14297219D",
        "refs": [
          {
            "addr": "0x1408db570",
            "name": "unknown_libname_7"
          }
        ]
      },
      {
        "addr": "1429721b0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429721B0"
      },
      {
        "addr": "1429721b5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429721b6",
        "instruction": "push r15"
      },
      {
        "addr": "1429721b8",
        "instruction": "push r14"
      },
      {
        "addr": "1429721ba",
        "instruction": "push r13"
      },
      {
        "addr": "1429721bc",
        "instruction": "push r12"
      },
      {
        "addr": "1429721be",
        "instruction": "push rsi"
      },
      {
        "addr": "1429721bf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429721c0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429721c1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429721c5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429721cc",
        "instruction": "lea rcx, [rbp+370h+var_70]"
      },
      {
        "addr": "1429721d3",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429721d8",
        "instruction": "nop"
      },
      {
        "addr": "1429721d9",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429721dd",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429721de",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429721df",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429721e0",
        "instruction": "pop r12"
      },
      {
        "addr": "1429721e2",
        "instruction": "pop r13"
      },
      {
        "addr": "1429721e4",
        "instruction": "pop r14"
      },
      {
        "addr": "1429721e6",
        "instruction": "pop r15"
      },
      {
        "addr": "1429721e8",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429721e9",
        "instruction": "retn"
      },
      {
        "addr": "1429721f0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429721F0"
      },
      {
        "addr": "1429721f5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429721f6",
        "instruction": "push r15"
      },
      {
        "addr": "1429721f8",
        "instruction": "push r14"
      },
      {
        "addr": "1429721fa",
        "instruction": "push r13"
      },
      {
        "addr": "1429721fc",
        "instruction": "push r12"
      },
      {
        "addr": "1429721fe",
        "instruction": "push rsi"
      },
      {
        "addr": "1429721ff",
        "instruction": "push rdi"
      },
      {
        "addr": "142972200",
        "instruction": "push rbx"
      },
      {
        "addr": "142972201",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972205",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297220c",
        "instruction": "lea rcx, [rbp+370h+var_110]"
      },
      {
        "addr": "142972213",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142972218",
        "instruction": "nop"
      },
      {
        "addr": "142972219",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "14297221d",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297221e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297221f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142972220",
        "instruction": "pop r12"
      },
      {
        "addr": "142972222",
        "instruction": "pop r13"
      },
      {
        "addr": "142972224",
        "instruction": "pop r14"
      },
      {
        "addr": "142972226",
        "instruction": "pop r15"
      },
      {
        "addr": "142972228",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972229",
        "instruction": "retn"
      },
      {
        "addr": "142972230",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972230"
      },
      {
        "addr": "142972235",
        "instruction": "push rbp"
      },
      {
        "addr": "142972236",
        "instruction": "push r15"
      },
      {
        "addr": "142972238",
        "instruction": "push r14"
      },
      {
        "addr": "14297223a",
        "instruction": "push r13"
      },
      {
        "addr": "14297223c",
        "instruction": "push r12"
      },
      {
        "addr": "14297223e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297223f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972240",
        "instruction": "push rbx"
      },
      {
        "addr": "142972241",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972245",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297224c",
        "instruction": "movsx rcx, byte ptr [rbp+370h+var_1F8]"
      },
      {
        "addr": "142972254",
        "instruction": "inc rcx"
      },
      {
        "addr": "142972257",
        "instruction": "lea rdx, [rbp+370h+var_260]"
      },
      {
        "addr": "14297225e",
        "instruction": "call sub_14299FC80",
        "refs": [
          {
            "addr": "0x14299fc80",
            "name": "sub_14299FC80"
          }
        ]
      },
      {
        "addr": "142972263",
        "instruction": "nop"
      },
      {
        "addr": "142972264",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "142972268",
        "instruction": "pop rbx"
      },
      {
        "addr": "142972269",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297226a",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297226b",
        "instruction": "pop r12"
      },
      {
        "addr": "14297226d",
        "instruction": "pop r13"
      },
      {
        "addr": "14297226f",
        "instruction": "pop r14"
      },
      {
        "addr": "142972271",
        "instruction": "pop r15"
      },
      {
        "addr": "142972273",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972274",
        "instruction": "retn"
      },
      {
        "addr": "142972280",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972280"
      },
      {
        "addr": "142972285",
        "instruction": "push rbp"
      },
      {
        "addr": "142972286",
        "instruction": "push r15"
      },
      {
        "addr": "142972288",
        "instruction": "push r14"
      },
      {
        "addr": "14297228a",
        "instruction": "push r13"
      },
      {
        "addr": "14297228c",
        "instruction": "push r12"
      },
      {
        "addr": "14297228e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297228f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972290",
        "instruction": "push rbx"
      },
      {
        "addr": "142972291",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972295",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297229c",
        "instruction": "lea rcx, [rbp+370h+var_110]"
      },
      {
        "addr": "1429722a3",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429722a8",
        "instruction": "nop"
      },
      {
        "addr": "1429722a9",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429722ad",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429722ae",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429722af",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429722b0",
        "instruction": "pop r12"
      },
      {
        "addr": "1429722b2",
        "instruction": "pop r13"
      },
      {
        "addr": "1429722b4",
        "instruction": "pop r14"
      },
      {
        "addr": "1429722b6",
        "instruction": "pop r15"
      },
      {
        "addr": "1429722b8",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429722b9",
        "instruction": "retn"
      },
      {
        "addr": "1429722c0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429722C0"
      },
      {
        "addr": "1429722c5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429722c6",
        "instruction": "push r15"
      },
      {
        "addr": "1429722c8",
        "instruction": "push r14"
      },
      {
        "addr": "1429722ca",
        "instruction": "push r13"
      },
      {
        "addr": "1429722cc",
        "instruction": "push r12"
      },
      {
        "addr": "1429722ce",
        "instruction": "push rsi"
      },
      {
        "addr": "1429722cf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429722d0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429722d1",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "1429722d5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429722dc",
        "instruction": "lea rcx, [rbp+370h+var_70]"
      },
      {
        "addr": "1429722e3",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429722e8",
        "instruction": "nop"
      },
      {
        "addr": "1429722e9",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "1429722ed",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429722ee",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429722ef",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429722f0",
        "instruction": "pop r12"
      },
      {
        "addr": "1429722f2",
        "instruction": "pop r13"
      },
      {
        "addr": "1429722f4",
        "instruction": "pop r14"
      },
      {
        "addr": "1429722f6",
        "instruction": "pop r15"
      },
      {
        "addr": "1429722f8",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429722f9",
        "instruction": "retn"
      },
      {
        "addr": "142972300",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972300"
      },
      {
        "addr": "142972305",
        "instruction": "push rbp"
      },
      {
        "addr": "142972306",
        "instruction": "push r15"
      },
      {
        "addr": "142972308",
        "instruction": "push r14"
      },
      {
        "addr": "14297230a",
        "instruction": "push r13"
      },
      {
        "addr": "14297230c",
        "instruction": "push r12"
      },
      {
        "addr": "14297230e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297230f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972310",
        "instruction": "push rbx"
      },
      {
        "addr": "142972311",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972315",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297231c",
        "instruction": "lea rcx, [rbp+370h+var_110]"
      },
      {
        "addr": "142972323",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142972328",
        "instruction": "nop"
      },
      {
        "addr": "142972329",
        "instruction": "add rsp, 38h"
      },
      {
        "addr": "14297232d",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297232e",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297232f",
        "instruction": "pop rsi"
      },
      {
        "addr": "142972330",
        "instruction": "pop r12"
      },
      {
        "addr": "142972332",
        "instruction": "pop r13"
      },
      {
        "addr": "142972334",
        "instruction": "pop r14"
      },
      {
        "addr": "142972336",
        "instruction": "pop r15"
      },
      {
        "addr": "142972338",
        "instruction": "pop rbp"
      },
      {
        "addr": "142972339",
        "instruction": "retn"
      },
      {
        "addr": "142972340",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142972340"
      },
      {
        "addr": "142972345",
        "instruction": "push rbp"
      },
      {
        "addr": "142972346",
        "instruction": "push r15"
      },
      {
        "addr": "142972348",
        "instruction": "push r14"
      },
      {
        "addr": "14297234a",
        "instruction": "push r13"
      },
      {
        "addr": "14297234c",
        "instruction": "push r12"
      },
      {
        "addr": "14297234e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297234f",
        "instruction": "push rdi"
      },
      {
        "addr": "142972350",
        "instruction": "push rbx"
      },
      {
        "addr": "142972351",
        "instruction": "sub rsp, 38h"
      },
      {
        "addr": "142972355",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "14297235c",
        "instruction": "lea rcx, [rbp+370h+var_260]"
      },
      {
        "addr": "142972363",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "142972368",
        "instruction": "nop"
      },
      {
        "addr": "142972369",
        "instruction": "add rsp, 38h"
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
    "next": 1440
  }
}
```
