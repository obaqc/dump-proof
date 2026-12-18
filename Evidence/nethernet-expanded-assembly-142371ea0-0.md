# NetherNet assembly 0x142371EA0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 131; declared 131.

```json
{
  "addr": "0x142371EA0",
  "asm": {
    "name": "sub_142371EA0",
    "start_ea": "0x142371ea0",
    "segment": ".text",
    "lines": [
      {
        "addr": "142371ea0",
        "instruction": "push rbp",
        "label": "sub_142371EA0"
      },
      {
        "addr": "142371ea1",
        "instruction": "push rsi"
      },
      {
        "addr": "142371ea2",
        "instruction": "push rdi"
      },
      {
        "addr": "142371ea3",
        "instruction": "sub rsp, 540h"
      },
      {
        "addr": "142371eaa",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "142371eb2",
        "instruction": "mov [rbp+4D0h+var_18], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142371ebd",
        "instruction": "mov rsi, rdx"
      },
      {
        "addr": "142371ec0",
        "instruction": "mov [rbp+4D0h+var_100], 68h ; 'h'"
      },
      {
        "addr": "142371eca",
        "instruction": "mov [rbp+4D0h+var_F0], 0"
      },
      {
        "addr": "142371ed5",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142371edc",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142371edf",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142371ee3",
        "instruction": "mov edx, 20h ; ' '"
      },
      {
        "addr": "142371ee8",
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
        "addr": "142371eee",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142371ef1",
        "instruction": "jz loc_142371FFF",
        "refs": [
          {
            "addr": "0x142371fff",
            "name": "loc_142371FFF"
          }
        ]
      },
      {
        "addr": "142371ef7",
        "instruction": "mov [rbp+4D0h+var_F8], rax",
        "label": "loc_142371EF7"
      },
      {
        "addr": "142371efe",
        "instruction": "mov [rbp+4D0h+var_E8], 1Bh"
      },
      {
        "addr": "142371f09",
        "instruction": "mov [rbp+4D0h+var_E0], 1Fh"
      },
      {
        "addr": "142371f14",
        "instruction": "movups xmm0, cs:xmmword_1508769E2+0Bh"
      },
      {
        "addr": "142371f1b",
        "instruction": "movups xmmword ptr [rax+0Bh], xmm0"
      },
      {
        "addr": "142371f1f",
        "instruction": "movups xmm0, cs:xmmword_1508769E2",
        "refs": [
          {
            "addr": "0x1508769e2",
            "name": "xmmword_1508769E2"
          }
        ]
      },
      {
        "addr": "142371f26",
        "instruction": "movups xmmword ptr [rax], xmm0"
      },
      {
        "addr": "142371f29",
        "instruction": "mov byte ptr [rax+1Bh], 0"
      },
      {
        "addr": "142371f2d",
        "instruction": "mov [rbp+4D0h+var_28], 0"
      },
      {
        "addr": "142371f34",
        "instruction": "lea rdi, [rbp+4D0h+var_528]"
      },
      {
        "addr": "142371f38",
        "instruction": "lea rdx, [rbp+4D0h+var_100]"
      },
      {
        "addr": "142371f3f",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142371f42",
        "instruction": "call sub_142362FE0",
        "refs": [
          {
            "addr": "0x142362fe0",
            "name": "sub_142362FE0"
          }
        ]
      },
      {
        "addr": "142371f47",
        "instruction": "nop"
      },
      {
        "addr": "142371f48",
        "instruction": "lea rcx, [rbp+4D0h+var_440]",
        "label": "loc_142371F48"
      },
      {
        "addr": "142371f4f",
        "instruction": "lea r8, [rbp+4D0h+var_19]"
      },
      {
        "addr": "142371f56",
        "instruction": "mov rdx, rdi"
      },
      {
        "addr": "142371f59",
        "instruction": "call sub_142367600",
        "refs": [
          {
            "addr": "0x142367600",
            "name": "sub_142367600"
          }
        ]
      },
      {
        "addr": "142371f5e",
        "instruction": "nop"
      },
      {
        "addr": "142371f5f",
        "instruction": "lea rcx, [rbp+4D0h+var_330]",
        "label": "loc_142371F5F"
      },
      {
        "addr": "142371f66",
        "instruction": "lea rdx, [rbp+4D0h+var_440]"
      },
      {
        "addr": "142371f6d",
        "instruction": "call sub_142364250",
        "refs": [
          {
            "addr": "0x142364250",
            "name": "sub_142364250"
          }
        ]
      },
      {
        "addr": "142371f72",
        "instruction": "nop"
      },
      {
        "addr": "142371f73",
        "instruction": "mov [rbp+4D0h+var_108], 0"
      },
      {
        "addr": "142371f7a",
        "instruction": "lea rcx, [rbp+4D0h+var_218]",
        "label": "loc_142371F7A"
      },
      {
        "addr": "142371f81",
        "instruction": "lea rdx, [rbp+4D0h+var_330]"
      },
      {
        "addr": "142371f88",
        "instruction": "call sub_142342BE0",
        "refs": [
          {
            "addr": "0x142342be0",
            "name": "sub_142342BE0"
          }
        ]
      },
      {
        "addr": "142371f8d",
        "instruction": "nop"
      },
      {
        "addr": "142371f8e",
        "instruction": "lea rcx, [rbp+4D0h+var_330]"
      },
      {
        "addr": "142371f95",
        "instruction": "call sub_1423419F0",
        "refs": [
          {
            "addr": "0x1423419f0",
            "name": "sub_1423419F0"
          }
        ]
      },
      {
        "addr": "142371f9a",
        "instruction": "lea rcx, [rbp+4D0h+var_440]"
      },
      {
        "addr": "142371fa1",
        "instruction": "call sub_1423419F0",
        "refs": [
          {
            "addr": "0x1423419f0",
            "name": "sub_1423419F0"
          }
        ]
      },
      {
        "addr": "142371fa6",
        "instruction": "nop"
      },
      {
        "addr": "142371fa7",
        "instruction": "lea rcx, [rbp+4D0h+var_330]",
        "label": "loc_142371FA7"
      },
      {
        "addr": "142371fae",
        "instruction": "lea rdx, [rbp+4D0h+var_218]"
      },
      {
        "addr": "142371fb5",
        "instruction": "call sub_142373970",
        "refs": [
          {
            "addr": "0x142373970",
            "name": "sub_142373970"
          }
        ]
      },
      {
        "addr": "142371fba",
        "instruction": "nop"
      },
      {
        "addr": "142371fbb",
        "instruction": "movaps xmm0, [rbp+4D0h+var_330]",
        "label": "loc_142371FBB"
      },
      {
        "addr": "142371fc2",
        "instruction": "movups xmmword ptr [rsi], xmm0"
      },
      {
        "addr": "142371fc5",
        "instruction": "cmp [rbp+4D0h+var_108], 1"
      },
      {
        "addr": "142371fcc",
        "instruction": "jnz short loc_142371FDC",
        "refs": [
          {
            "addr": "0x142371fdc",
            "name": "loc_142371FDC"
          }
        ]
      },
      {
        "addr": "142371fce",
        "instruction": "lea rcx, [rbp+4D0h+var_218]"
      },
      {
        "addr": "142371fd5",
        "instruction": "call sub_1400010E0",
        "refs": [
          {
            "addr": "0x1400010e0",
            "name": "sub_1400010E0"
          }
        ]
      },
      {
        "addr": "142371fda",
        "instruction": "jmp short loc_142371FE8",
        "refs": [
          {
            "addr": "0x142371fe8",
            "name": "loc_142371FE8"
          }
        ]
      },
      {
        "addr": "142371fdc",
        "instruction": "lea rcx, [rbp+4D0h+var_218]",
        "label": "loc_142371FDC"
      },
      {
        "addr": "142371fe3",
        "instruction": "call sub_1423419F0",
        "refs": [
          {
            "addr": "0x1423419f0",
            "name": "sub_1423419F0"
          }
        ]
      },
      {
        "addr": "142371fe8",
        "instruction": "lea rcx, [rbp+4D0h+var_528]",
        "label": "loc_142371FE8"
      },
      {
        "addr": "142371fec",
        "instruction": "call sub_142364390",
        "refs": [
          {
            "addr": "0x142364390",
            "name": "sub_142364390"
          }
        ]
      },
      {
        "addr": "142371ff1",
        "instruction": "mov rax, rsi"
      },
      {
        "addr": "142371ff4",
        "instruction": "add rsp, 540h"
      },
      {
        "addr": "142371ffb",
        "instruction": "pop rdi"
      },
      {
        "addr": "142371ffc",
        "instruction": "pop rsi"
      },
      {
        "addr": "142371ffd",
        "instruction": "pop rbp"
      },
      {
        "addr": "142371ffe",
        "instruction": "retn"
      },
      {
        "addr": "142371fff",
        "instruction": "mov ecx, 20h ; ' '",
        "label": "loc_142371FFF"
      },
      {
        "addr": "142372004",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "142372007",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "14237200c",
        "instruction": "mov rax, rdi"
      },
      {
        "addr": "14237200f",
        "instruction": "jmp loc_142371EF7",
        "refs": [
          {
            "addr": "0x142371ef7",
            "name": "loc_142371EF7"
          }
        ]
      },
      {
        "addr": "142372020",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142372020"
      },
      {
        "addr": "142372025",
        "instruction": "push rbp"
      },
      {
        "addr": "142372026",
        "instruction": "push rsi"
      },
      {
        "addr": "142372027",
        "instruction": "push rdi"
      },
      {
        "addr": "142372028",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "14237202c",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142372033",
        "instruction": "lea rcx, [rbp+4D0h+var_330]"
      },
      {
        "addr": "14237203a",
        "instruction": "call sub_1423419F0",
        "refs": [
          {
            "addr": "0x1423419f0",
            "name": "sub_1423419F0"
          }
        ]
      },
      {
        "addr": "14237203f",
        "instruction": "nop"
      },
      {
        "addr": "142372040",
        "instruction": "add rsp, 20h"
      },
      {
        "addr": "142372044",
        "instruction": "pop rdi"
      },
      {
        "addr": "142372045",
        "instruction": "pop rsi"
      },
      {
        "addr": "142372046",
        "instruction": "pop rbp"
      },
      {
        "addr": "142372047",
        "instruction": "retn"
      },
      {
        "addr": "142372050",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142372050"
      },
      {
        "addr": "142372055",
        "instruction": "push rbp"
      },
      {
        "addr": "142372056",
        "instruction": "push rsi"
      },
      {
        "addr": "142372057",
        "instruction": "push rdi"
      },
      {
        "addr": "142372058",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "14237205c",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142372063",
        "instruction": "lea rcx, [rbp+4D0h+var_440]"
      },
      {
        "addr": "14237206a",
        "instruction": "call sub_1423419F0",
        "refs": [
          {
            "addr": "0x1423419f0",
            "name": "sub_1423419F0"
          }
        ]
      },
      {
        "addr": "14237206f",
        "instruction": "nop"
      },
      {
        "addr": "142372070",
        "instruction": "add rsp, 20h"
      },
      {
        "addr": "142372074",
        "instruction": "pop rdi"
      },
      {
        "addr": "142372075",
        "instruction": "pop rsi"
      },
      {
        "addr": "142372076",
        "instruction": "pop rbp"
      },
      {
        "addr": "142372077",
        "instruction": "retn"
      },
      {
        "addr": "142372080",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142372080"
      },
      {
        "addr": "142372085",
        "instruction": "push rbp"
      },
      {
        "addr": "142372086",
        "instruction": "push rsi"
      },
      {
        "addr": "142372087",
        "instruction": "push rdi"
      },
      {
        "addr": "142372088",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "14237208c",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "142372093",
        "instruction": "lea rcx, [rbp+4D0h+var_218]"
      },
      {
        "addr": "14237209a",
        "instruction": "call sub_142373D90",
        "refs": [
          {
            "addr": "0x142373d90",
            "name": "sub_142373D90"
          }
        ]
      },
      {
        "addr": "14237209f",
        "instruction": "nop"
      },
      {
        "addr": "1423720a0",
        "instruction": "add rsp, 20h"
      },
      {
        "addr": "1423720a4",
        "instruction": "pop rdi"
      },
      {
        "addr": "1423720a5",
        "instruction": "pop rsi"
      },
      {
        "addr": "1423720a6",
        "instruction": "pop rbp"
      },
      {
        "addr": "1423720a7",
        "instruction": "retn"
      },
      {
        "addr": "1423720b0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1423720B0"
      },
      {
        "addr": "1423720b5",
        "instruction": "push rbp"
      },
      {
        "addr": "1423720b6",
        "instruction": "push rsi"
      },
      {
        "addr": "1423720b7",
        "instruction": "push rdi"
      },
      {
        "addr": "1423720b8",
        "instruction": "sub rsp, 20h"
      },
      {
        "addr": "1423720bc",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1423720c3",
        "instruction": "lea rcx, [rbp+4D0h+var_528]"
      },
      {
        "addr": "1423720c7",
        "instruction": "call sub_142364390",
        "refs": [
          {
            "addr": "0x142364390",
            "name": "sub_142364390"
          }
        ]
      },
      {
        "addr": "1423720cc",
        "instruction": "nop"
      },
      {
        "addr": "1423720cd",
        "instruction": "add rsp, 20h"
      },
      {
        "addr": "1423720d1",
        "instruction": "pop rdi"
      },
      {
        "addr": "1423720d2",
        "instruction": "pop rsi"
      },
      {
        "addr": "1423720d3",
        "instruction": "pop rbp"
      },
      {
        "addr": "1423720d4",
        "instruction": "retn"
      }
    ],
    "stack_frame": [
      {
        "name": "var_528",
        "offset": "0x28",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_440",
        "offset": "0x110",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_330",
        "offset": "0x220",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_218",
        "offset": "0x338",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_108",
        "offset": "0x448",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_100",
        "offset": "0x450",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x458",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x460",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x468",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x470",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_28",
        "offset": "0x528",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_19",
        "offset": "0x537",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_18",
        "offset": "0x538",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x550",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x558",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x568",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "_OWORD *",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "_OWORD *"
      }
    ]
  },
  "instruction_count": 131,
  "total_instructions": 131,
  "cursor": {
    "done": true
  }
}
```
