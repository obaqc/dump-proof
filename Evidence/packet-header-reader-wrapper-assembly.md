# Read-wrapper assembly prefix and input table

Windows Client 26.70.i64; AMD64; session ab1c78d6. Bounded first 65 instructions; compare live register arguments with recovered prototype.

```json
{
  "assembly": {
    "addr": "0x145224640",
    "asm": {
      "name": "sub_145224640",
      "start_ea": "0x145224640",
      "segment": ".text",
      "lines": [
        {
          "addr": "145224640",
          "instruction": "push rbp",
          "label": "sub_145224640"
        },
        {
          "addr": "145224641",
          "instruction": "push r14"
        },
        {
          "addr": "145224643",
          "instruction": "push rsi"
        },
        {
          "addr": "145224644",
          "instruction": "push rdi"
        },
        {
          "addr": "145224645",
          "instruction": "push rbx"
        },
        {
          "addr": "145224646",
          "instruction": "sub rsp, 170h"
        },
        {
          "addr": "14522464d",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "145224655",
          "instruction": "movaps [rbp+110h+var_30], xmm6"
        },
        {
          "addr": "14522465c",
          "instruction": "mov [rbp+110h+var_38], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "145224667",
          "instruction": "mov rdi, r8"
        },
        {
          "addr": "14522466a",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "14522466d",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "145224670",
          "instruction": "mov rax, [rax+80h]"
        },
        {
          "addr": "145224677",
          "instruction": "lea rdx, [rbp+110h+var_C8]"
        },
        {
          "addr": "14522467b",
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
          "addr": "145224681",
          "instruction": "movzx eax, [rbp+110h+var_88]"
        },
        {
          "addr": "145224688",
          "instruction": "mov [rbp+110h+var_40], al"
        },
        {
          "addr": "14522468e",
          "instruction": "test al, al"
        },
        {
          "addr": "145224690",
          "instruction": "jz short loc_1452246B3",
          "refs": [
            {
              "addr": "0x1452246b3",
              "name": "loc_1452246B3"
            }
          ]
        },
        {
          "addr": "145224692",
          "instruction": "cmp byte ptr [rdi+40h], 0"
        },
        {
          "addr": "145224696",
          "instruction": "jnz loc_145224804",
          "refs": [
            {
              "addr": "0x145224804",
              "name": "loc_145224804"
            }
          ]
        },
        {
          "addr": "14522469c",
          "instruction": "mov rax, [rdi+30h]"
        },
        {
          "addr": "1452246a0",
          "instruction": "cmp rax, [rdi+38h]"
        },
        {
          "addr": "1452246a4",
          "instruction": "jnz loc_145224804",
          "refs": [
            {
              "addr": "0x145224804",
              "name": "loc_145224804"
            }
          ]
        },
        {
          "addr": "1452246aa",
          "instruction": "mov byte ptr [rsi+40h], 1",
          "label": "loc_1452246AA"
        },
        {
          "addr": "1452246ae",
          "instruction": "jmp loc_1452247EC",
          "refs": [
            {
              "addr": "0x1452247ec",
              "name": "loc_1452247EC"
            }
          ]
        },
        {
          "addr": "1452246b3",
          "instruction": "movups xmm0, [rbp+110h+var_C8]",
          "label": "loc_1452246B3"
        },
        {
          "addr": "1452246b7",
          "instruction": "movups xmm1, [rbp+110h+var_B8]"
        },
        {
          "addr": "1452246bb",
          "instruction": "movups xmm2, [rbp+110h+var_A8]"
        },
        {
          "addr": "1452246bf",
          "instruction": "movups xmm3, [rbp+110h+var_98]"
        },
        {
          "addr": "1452246c3",
          "instruction": "movaps [rbp+110h+var_80], xmm0"
        },
        {
          "addr": "1452246ca",
          "instruction": "lea rcx, [rbp+110h+var_B8]"
        },
        {
          "addr": "1452246ce",
          "instruction": "movaps [rbp+110h+var_70], xmm1"
        },
        {
          "addr": "1452246d5",
          "instruction": "xorps xmm6, xmm6"
        },
        {
          "addr": "1452246d8",
          "instruction": "movups [rbp+110h+var_B8], xmm6"
        },
        {
          "addr": "1452246dc",
          "instruction": "movups [rbp+110h+var_A8], xmm6"
        },
        {
          "addr": "1452246e0",
          "instruction": "movaps [rbp+110h+var_60], xmm2"
        },
        {
          "addr": "1452246e7",
          "instruction": "movups [rbp+110h+var_98], xmm6"
        },
        {
          "addr": "1452246eb",
          "instruction": "movaps [rbp+110h+var_50], xmm3"
        },
        {
          "addr": "1452246f2",
          "instruction": "call sub_1408D8440",
          "refs": [
            {
              "addr": "0x1408d8440",
              "name": "sub_1408D8440"
            }
          ]
        },
        {
          "addr": "1452246f7",
          "instruction": "nop"
        },
        {
          "addr": "1452246f8",
          "instruction": "lea rcx, [rbp+110h+var_80]",
          "label": "loc_1452246F8"
        },
        {
          "addr": "1452246ff",
          "instruction": "call sub_1452249E0",
          "refs": [
            {
              "addr": "0x1452249e0",
              "name": "sub_1452249E0"
            }
          ]
        },
        {
          "addr": "145224704",
          "instruction": "nop"
        },
        {
          "addr": "145224705",
          "instruction": "movaps xmm0, [rbp+110h+var_80]"
        },
        {
          "addr": "14522470c",
          "instruction": "movaps xmm1, [rbp+110h+var_70]"
        },
        {
          "addr": "145224713",
          "instruction": "movaps xmm2, [rbp+110h+var_60]"
        },
        {
          "addr": "14522471a",
          "instruction": "movaps xmm3, [rbp+110h+var_50]"
        },
        {
          "addr": "145224721",
          "instruction": "movaps [rbp+110h+var_160], xmm0"
        },
        {
          "addr": "145224725",
          "instruction": "movaps [rbp+110h+var_150], xmm1"
        },
        {
          "addr": "145224729",
          "instruction": "movaps [rbp+110h+var_70], xmm6"
        },
        {
          "addr": "145224730",
          "instruction": "movaps [rbp+110h+var_60], xmm6"
        },
        {
          "addr": "145224737",
          "instruction": "movaps [rbp+110h+var_140], xmm2"
        },
        {
          "addr": "14522473b",
          "instruction": "movaps [rbp+110h+var_50], xmm6"
        },
        {
          "addr": "145224742",
          "instruction": "movaps [rbp+110h+var_130], xmm3"
        },
        {
          "addr": "145224746",
          "instruction": "lea rdx, [rbp+110h+var_160]"
        },
        {
          "addr": "14522474a",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "14522474d",
          "instruction": "call sub_1408AF940",
          "refs": [
            {
              "addr": "0x1408af940",
              "name": "sub_1408AF940"
            }
          ]
        },
        {
          "addr": "145224752",
          "instruction": "nop"
        },
        {
          "addr": "145224753",
          "instruction": "test [rbp+110h+var_40], 1",
          "label": "loc_145224753"
        },
        {
          "addr": "14522475a",
          "instruction": "jnz loc_1452247EC",
          "refs": [
            {
              "addr": "0x1452247ec",
              "name": "loc_1452247EC"
            }
          ]
        },
        {
          "addr": "145224760",
          "instruction": "mov rbx, qword ptr [rbp+110h+var_60+8]"
        },
        {
          "addr": "145224767",
          "instruction": "test rbx, rbx"
        },
        {
          "addr": "14522476a",
          "instruction": "jz short loc_1452247E0",
          "refs": [
            {
              "addr": "0x1452247e0",
              "name": "loc_1452247E0"
            }
          ]
        },
        {
          "addr": "14522476c",
          "instruction": "lea rdi, [rbp+110h+var_60+8]"
        }
      ],
      "stack_frame": [
        {
          "name": "Reserved",
          "offset": "0x68",
          "size": "0x8",
          "type": "uintptr_t"
        },
        {
          "name": "var_160",
          "offset": "0x78",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_150",
          "offset": "0x88",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_140",
          "offset": "0x98",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_130",
          "offset": "0xa8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_120",
          "offset": "0xb8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_110",
          "offset": "0xc8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_100",
          "offset": "0xd8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_F0",
          "offset": "0xe8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_E0",
          "offset": "0xf8",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_D8",
          "offset": "0x100",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_D0",
          "offset": "0x108",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_C8",
          "offset": "0x110",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_B8",
          "offset": "0x120",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_A8",
          "offset": "0x130",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_98",
          "offset": "0x140",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_88",
          "offset": "0x150",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_80",
          "offset": "0x158",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_70",
          "offset": "0x168",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_60",
          "offset": "0x178",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_50",
          "offset": "0x188",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_40",
          "offset": "0x198",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_38",
          "offset": "0x1a0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_30",
          "offset": "0x1a8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x1d8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x1e0",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x1f0",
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
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 65,
    "total_instructions": null,
    "cursor": {
      "next": 65
    }
  },
  "bytes": {
    "result": [
      {
        "addr": "0x150286938",
        "data": "0x90 0x41 0xc4 0x40 0x1 0x0 0x0 0x0 0xf0 0xf1 0x10 0x41 0x1 0x0 0x0 0x0 0xa0 0x3b 0x9a 0x53 0x1 0x0 0x0 0x0"
      }
    ]
  }
}
```
