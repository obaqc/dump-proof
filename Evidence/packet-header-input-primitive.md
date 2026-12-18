# Concrete header-input read primitive

Windows Client 26.70.i64; AMD64; session ab1c78d6. Assembly bounded to 130 instructions; consult cursor.

```json
{
  "pseudocode": {
    "addr": "0x14110F1F0",
    "code": "// Hidden C++ exception states: #wind=1\n__int64 __fastcall sub_14110F1F0(__int64 a1, __int64 a2, void *a3, size_t a4)\n{\n  size_t v5; // rax\n  __int64 v6; // rdx\n  size_t v7; // rax\n  _BYTE v12[64]; // [rsp+20h] [rbp-60h] BYREF\n  _BYTE v13[64]; // [rsp+60h] [rbp-20h] BYREF\n  _BYTE v14[32]; // [rsp+A0h] [rbp+20h] BYREF\n  __int64 v15; // [rsp+C0h] [rbp+40h]\n  size_t *v16; // [rsp+C8h] [rbp+48h]\n  const char *v17; // [rsp+D0h] [rbp+50h]\n  __int64 v18; // [rsp+D8h] [rbp+58h]\n  size_t v19; // [rsp+E0h] [rbp+60h] BYREF\n  __int64 (__fastcall ***v20)(); // [rsp+E8h] [rbp+68h]\n  __int64 v21; // [rsp+F0h] [rbp+70h]\n  size_t v22; // [rsp+100h] [rbp+80h]\n  __int64 v23; // [rsp+110h] [rbp+90h]\n\n  v23 = -2; /*0x14110f203*/\n  if ( *(_BYTE *)(a1 + 64) == 1 ) /*0x14110f215*/\n  {\n    LODWORD(v19) = 29; /*0x14110f32f*/\n    v20 = &off_1502723F0; /*0x14110f33d*/\n    LOBYTE(v21) = 1; /*0x14110f341*/\n    sub_14110F3A0(v12, &v19); /*0x14110f350*/\n    sub_1408AF940(a2, v12); /*0x14110f35b*/\n    return a2; /*0x14110f360*/\n  }\n  if ( a4 ) /*0x14110f21e*/\n  {\n    v5 = *(_QWORD *)(a1 + 48); /*0x14110f220*/\n    v6 = *(_QWORD *)(a1 + 56); /*0x14110f224*/\n    if ( __CFADD__(a4, v6) || v6 + a4 > v5 ) /*0x14110f23e*/\n    {\n      v19 = a4 + v6; /*0x14110f298*/\n      v21 = v6; /*0x14110f29c*/\n      v22 = v5; /*0x14110f2a0*/\n      v15 = 1092; /*0x14110f2a7*/\n      v16 = &v19; /*0x14110f2b3*/\n      v17 = \"BinaryStream read() overflow checkedNumber = {}, mReadPointer = {}, buffer Length is = {} bytes\"; /*0x14110f2be*/\n      v18 = 95; /*0x14110f2c2*/\n      sub_140005C70(v14); /*0x14110f2dc*/\n      *(_BYTE *)(a1 + 64) = 1; /*0x14110f2e1*/\n      *(_QWORD *)(a1 + 56) = *(_QWORD *)(a1 + 48); /*0x14110f2e9*/\n      LODWORD(v19) = 29; /*0x14110f2ed*/\n      v20 = &off_1502723F0; /*0x14110f2fb*/\n      LOBYTE(v21) = 1; /*0x14110f2ff*/\n      sub_14110F510(v13, &v19, v14); /*0x14110f30e*/\n      sub_1408AF940(a2, v13); /*0x14110f31b*/\n      sub_14002AF30(v14); /*0x14110f325*/\n      return a2; /*0x14110f32a*/\n    }\n    v7 = v5 - v6; /*0x14110f240*/\n    if ( v7 >= a4 ) /*0x14110f246*/\n      v7 = a4; /*0x14110f246*/\n    memcpy(a3, (const void *)(*(_QWORD *)(a1 + 40) + v6), v7); /*0x14110f25a*/\n    *(_QWORD *)(a1 + 56) += a4; /*0x14110f25f*/\n  }\n  *(_OWORD *)(a2 + 48) = 0; /*0x14110f266*/\n  *(_OWORD *)(a2 + 32) = 0; /*0x14110f26a*/\n  *(_OWORD *)(a2 + 16) = 0; /*0x14110f26e*/\n  *(_OWORD *)a2 = 0; /*0x14110f272*/\n  *(_QWORD *)(a2 + 64) = 0; /*0x14110f275*/\n  *(_BYTE *)(a2 + 64) = 1; /*0x14110f27d*/\n  return a2; /*0x14110f284*/\n}",
    "refs": [
      {
        "addr": "0x1502723f0",
        "name": "off_1502723F0"
      },
      {
        "addr": "0x14110f3a0",
        "name": "sub_14110F3A0"
      },
      {
        "addr": "0x1408af940",
        "name": "sub_1408AF940"
      },
      {
        "addr": "0x1508353aa",
        "name": "aBinarystreamRe",
        "string": "BinaryStream read() overflow checkedNumber = {}, mReadPointer = {}, buffer Length is = {} bytes"
      },
      {
        "addr": "0x140005c70",
        "name": "sub_140005C70"
      },
      {
        "addr": "0x14110f510",
        "name": "sub_14110F510"
      },
      {
        "addr": "0x14002af30",
        "name": "sub_14002AF30"
      },
      {
        "addr": "0x1500cbf30",
        "name": "memcpy"
      }
    ]
  },
  "assembly": {
    "addr": "0x14110F1F0",
    "asm": {
      "name": "sub_14110F1F0",
      "start_ea": "0x14110f1f0",
      "segment": ".text",
      "lines": [
        {
          "addr": "14110f1f0",
          "instruction": "push rbp",
          "label": "sub_14110F1F0"
        },
        {
          "addr": "14110f1f1",
          "instruction": "push rsi"
        },
        {
          "addr": "14110f1f2",
          "instruction": "push rdi"
        },
        {
          "addr": "14110f1f3",
          "instruction": "push rbx"
        },
        {
          "addr": "14110f1f4",
          "instruction": "sub rsp, 118h"
        },
        {
          "addr": "14110f1fb",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "14110f203",
          "instruction": "mov [rbp+0B0h+var_20], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "14110f20e",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "14110f211",
          "instruction": "cmp byte ptr [rcx+40h], 1"
        },
        {
          "addr": "14110f215",
          "instruction": "jz loc_14110F32F",
          "refs": [
            {
              "addr": "0x14110f32f",
              "name": "loc_14110F32F"
            }
          ]
        },
        {
          "addr": "14110f21b",
          "instruction": "test r9, r9"
        },
        {
          "addr": "14110f21e",
          "instruction": "jz short loc_14110F263",
          "refs": [
            {
              "addr": "0x14110f263",
              "name": "loc_14110F263"
            }
          ]
        },
        {
          "addr": "14110f220",
          "instruction": "mov rax, [rcx+30h]"
        },
        {
          "addr": "14110f224",
          "instruction": "mov rdx, [rcx+38h]"
        },
        {
          "addr": "14110f228",
          "instruction": "lea r10, [rdx+r9]"
        },
        {
          "addr": "14110f22c",
          "instruction": "cmp r10, rax"
        },
        {
          "addr": "14110f22f",
          "instruction": "setnbe r11b"
        },
        {
          "addr": "14110f233",
          "instruction": "mov r10, rdx"
        },
        {
          "addr": "14110f236",
          "instruction": "add r10, r9"
        },
        {
          "addr": "14110f239",
          "instruction": "jb short loc_14110F290",
          "refs": [
            {
              "addr": "0x14110f290",
              "name": "loc_14110F290"
            }
          ]
        },
        {
          "addr": "14110f23b",
          "instruction": "test r11b, r11b"
        },
        {
          "addr": "14110f23e",
          "instruction": "jnz short loc_14110F298",
          "refs": [
            {
              "addr": "0x14110f298",
              "name": "loc_14110F298"
            }
          ]
        },
        {
          "addr": "14110f240",
          "instruction": "sub rax, rdx",
          "label": "loc_14110F240"
        },
        {
          "addr": "14110f243",
          "instruction": "cmp rax, r9"
        },
        {
          "addr": "14110f246",
          "instruction": "cmovnb rax, r9"
        },
        {
          "addr": "14110f24a",
          "instruction": "add rdx, [rcx+28h]; Src",
          "comments": [
            "Src"
          ]
        },
        {
          "addr": "14110f24e",
          "instruction": "mov rdi, rcx"
        },
        {
          "addr": "14110f251",
          "instruction": "mov rcx, r8; void *",
          "comments": [
            "void *"
          ]
        },
        {
          "addr": "14110f254",
          "instruction": "mov r8, rax; Size",
          "comments": [
            "Size"
          ]
        },
        {
          "addr": "14110f257",
          "instruction": "mov rbx, r9"
        },
        {
          "addr": "14110f25a",
          "instruction": "call memcpy",
          "refs": [
            {
              "addr": "0x1500cbf30",
              "name": "memcpy"
            }
          ]
        },
        {
          "addr": "14110f25f",
          "instruction": "add [rdi+38h], rbx"
        },
        {
          "addr": "14110f263",
          "instruction": "xorps xmm0, xmm0",
          "label": "loc_14110F263"
        },
        {
          "addr": "14110f266",
          "instruction": "movups xmmword ptr [rsi+30h], xmm0"
        },
        {
          "addr": "14110f26a",
          "instruction": "movups xmmword ptr [rsi+20h], xmm0"
        },
        {
          "addr": "14110f26e",
          "instruction": "movups xmmword ptr [rsi+10h], xmm0"
        },
        {
          "addr": "14110f272",
          "instruction": "movups xmmword ptr [rsi], xmm0"
        },
        {
          "addr": "14110f275",
          "instruction": "mov qword ptr [rsi+40h], 0"
        },
        {
          "addr": "14110f27d",
          "instruction": "mov byte ptr [rsi+40h], 1"
        },
        {
          "addr": "14110f281",
          "instruction": "mov rax, rsi",
          "label": "loc_14110F281"
        },
        {
          "addr": "14110f284",
          "instruction": "add rsp, 118h"
        },
        {
          "addr": "14110f28b",
          "instruction": "pop rbx"
        },
        {
          "addr": "14110f28c",
          "instruction": "pop rdi"
        },
        {
          "addr": "14110f28d",
          "instruction": "pop rsi"
        },
        {
          "addr": "14110f28e",
          "instruction": "pop rbp"
        },
        {
          "addr": "14110f28f",
          "instruction": "retn"
        },
        {
          "addr": "14110f290",
          "instruction": "mov r11b, 1",
          "label": "loc_14110F290"
        },
        {
          "addr": "14110f293",
          "instruction": "test r11b, r11b"
        },
        {
          "addr": "14110f296",
          "instruction": "jz short loc_14110F240",
          "refs": [
            {
              "addr": "0x14110f240",
              "name": "loc_14110F240"
            }
          ]
        },
        {
          "addr": "14110f298",
          "instruction": "mov [rbp+0B0h+var_50], r10",
          "label": "loc_14110F298"
        },
        {
          "addr": "14110f29c",
          "instruction": "mov [rbp+0B0h+var_40], rdx"
        },
        {
          "addr": "14110f2a0",
          "instruction": "mov [rbp+0B0h+var_30], rax"
        },
        {
          "addr": "14110f2a7",
          "instruction": "mov [rbp+0B0h+var_70], 444h"
        },
        {
          "addr": "14110f2af",
          "instruction": "lea rax, [rbp+0B0h+var_50]"
        },
        {
          "addr": "14110f2b3",
          "instruction": "mov [rbp+0B0h+var_68], rax"
        },
        {
          "addr": "14110f2b7",
          "instruction": "lea rax, aBinarystreamRe; \"BinaryStream read() overflow checkedNum\"...",
          "refs": [
            {
              "addr": "0x1508353aa",
              "name": "aBinarystreamRe",
              "string": "BinaryStream read() overflow checkedNumber = {}, mReadPointer = {}, buffer Length is = {} bytes"
            }
          ]
        },
        {
          "addr": "14110f2be",
          "instruction": "mov [rbp+0B0h+var_60], rax"
        },
        {
          "addr": "14110f2c2",
          "instruction": "mov [rbp+0B0h+var_58], 5Fh ; '_'"
        },
        {
          "addr": "14110f2ca",
          "instruction": "lea rdi, [rbp+0B0h+var_90]"
        },
        {
          "addr": "14110f2ce",
          "instruction": "lea rdx, [rbp+0B0h+var_60]"
        },
        {
          "addr": "14110f2d2",
          "instruction": "lea r8, [rbp+0B0h+var_70]"
        },
        {
          "addr": "14110f2d6",
          "instruction": "mov rbx, rcx"
        },
        {
          "addr": "14110f2d9",
          "instruction": "mov rcx, rdi; void *",
          "comments": [
            "void *"
          ]
        },
        {
          "addr": "14110f2dc",
          "instruction": "call sub_140005C70",
          "refs": [
            {
              "addr": "0x140005c70",
              "name": "sub_140005C70"
            }
          ]
        },
        {
          "addr": "14110f2e1",
          "instruction": "mov byte ptr [rbx+40h], 1"
        },
        {
          "addr": "14110f2e5",
          "instruction": "mov rax, [rbx+30h]"
        },
        {
          "addr": "14110f2e9",
          "instruction": "mov [rbx+38h], rax"
        },
        {
          "addr": "14110f2ed",
          "instruction": "mov dword ptr [rbp+0B0h+var_50], 1Dh"
        },
        {
          "addr": "14110f2f4",
          "instruction": "lea rax, off_1502723F0",
          "refs": [
            {
              "addr": "0x1502723f0",
              "name": "off_1502723F0"
            }
          ]
        },
        {
          "addr": "14110f2fb",
          "instruction": "mov [rbp+0B0h+var_48], rax"
        },
        {
          "addr": "14110f2ff",
          "instruction": "mov byte ptr [rbp+0B0h+var_40], 1"
        },
        {
          "addr": "14110f303",
          "instruction": "lea rcx, [rbp+0B0h+var_D0]",
          "label": "loc_14110F303"
        },
        {
          "addr": "14110f307",
          "instruction": "lea rdx, [rbp+0B0h+var_50]"
        },
        {
          "addr": "14110f30b",
          "instruction": "mov r8, rdi"
        },
        {
          "addr": "14110f30e",
          "instruction": "call sub_14110F510",
          "refs": [
            {
              "addr": "0x14110f510",
              "name": "sub_14110F510"
            }
          ]
        },
        {
          "addr": "14110f313",
          "instruction": "nop"
        },
        {
          "addr": "14110f314",
          "instruction": "lea rdx, [rbp+0B0h+var_D0]"
        },
        {
          "addr": "14110f318",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "14110f31b",
          "instruction": "call sub_1408AF940",
          "refs": [
            {
              "addr": "0x1408af940",
              "name": "sub_1408AF940"
            }
          ]
        },
        {
          "addr": "14110f320",
          "instruction": "nop"
        },
        {
          "addr": "14110f321",
          "instruction": "lea rcx, [rbp+0B0h+var_90]",
          "label": "loc_14110F321"
        },
        {
          "addr": "14110f325",
          "instruction": "call sub_14002AF30",
          "refs": [
            {
              "addr": "0x14002af30",
              "name": "sub_14002AF30"
            }
          ]
        },
        {
          "addr": "14110f32a",
          "instruction": "jmp loc_14110F281",
          "refs": [
            {
              "addr": "0x14110f281",
              "name": "loc_14110F281"
            }
          ]
        },
        {
          "addr": "14110f32f",
          "instruction": "mov dword ptr [rbp+0B0h+var_50], 1Dh",
          "label": "loc_14110F32F"
        },
        {
          "addr": "14110f336",
          "instruction": "lea rax, off_1502723F0",
          "refs": [
            {
              "addr": "0x1502723f0",
              "name": "off_1502723F0"
            }
          ]
        },
        {
          "addr": "14110f33d",
          "instruction": "mov [rbp+0B0h+var_48], rax"
        },
        {
          "addr": "14110f341",
          "instruction": "mov byte ptr [rbp+0B0h+var_40], 1"
        },
        {
          "addr": "14110f345",
          "instruction": "lea rdi, [rbp+0B0h+var_110]"
        },
        {
          "addr": "14110f349",
          "instruction": "lea rdx, [rbp+0B0h+var_50]"
        },
        {
          "addr": "14110f34d",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "14110f350",
          "instruction": "call sub_14110F3A0",
          "refs": [
            {
              "addr": "0x14110f3a0",
              "name": "sub_14110F3A0"
            }
          ]
        },
        {
          "addr": "14110f355",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "14110f358",
          "instruction": "mov rdx, rdi"
        },
        {
          "addr": "14110f35b",
          "instruction": "call sub_1408AF940",
          "refs": [
            {
              "addr": "0x1408af940",
              "name": "sub_1408AF940"
            }
          ]
        },
        {
          "addr": "14110f360",
          "instruction": "jmp loc_14110F281",
          "refs": [
            {
              "addr": "0x14110f281",
              "name": "loc_14110F281"
            }
          ]
        },
        {
          "addr": "14110f370",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_14110F370"
        },
        {
          "addr": "14110f375",
          "instruction": "push rbp"
        },
        {
          "addr": "14110f376",
          "instruction": "push rsi"
        },
        {
          "addr": "14110f377",
          "instruction": "push rdi"
        },
        {
          "addr": "14110f378",
          "instruction": "push rbx"
        },
        {
          "addr": "14110f379",
          "instruction": "sub rsp, 28h"
        },
        {
          "addr": "14110f37d",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "14110f384",
          "instruction": "lea rcx, [rbp+0B0h+var_90]"
        },
        {
          "addr": "14110f388",
          "instruction": "call sub_14002AF30",
          "refs": [
            {
              "addr": "0x14002af30",
              "name": "sub_14002AF30"
            }
          ]
        },
        {
          "addr": "14110f38d",
          "instruction": "nop"
        },
        {
          "addr": "14110f38e",
          "instruction": "add rsp, 28h"
        },
        {
          "addr": "14110f392",
          "instruction": "pop rbx"
        },
        {
          "addr": "14110f393",
          "instruction": "pop rdi"
        },
        {
          "addr": "14110f394",
          "instruction": "pop rsi"
        },
        {
          "addr": "14110f395",
          "instruction": "pop rbp"
        },
        {
          "addr": "14110f396",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "var_110",
          "offset": "0x20",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_D0",
          "offset": "0x60",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_90",
          "offset": "0xa0",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_70",
          "offset": "0xc0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0xc8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0xd0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_58",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0xe0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_48",
          "offset": "0xe8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_40",
          "offset": "0xf0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_30",
          "offset": "0x100",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_20",
          "offset": "0x110",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x130",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x138",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x148",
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
          "type": "void *"
        },
        {
          "name": "arg3",
          "type": "size_t"
        }
      ]
    },
    "instruction_count": 111,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  }
}
```
