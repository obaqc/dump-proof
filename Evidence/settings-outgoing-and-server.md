# RequestNetworkSettings outgoing caller, primitive candidate and compatible server handler

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Output primitive is initially independent; a table/object connection is needed.

```json
{
  "outputPrimitive": {
    "addr": "0x141110A20",
    "code": "unsigned __int64 __fastcall sub_141110A20(_QWORD *a1, unsigned int a2)\n{\n  unsigned __int32 v3; // edx\n  _QWORD *v4; // rcx\n  __int64 v5; // rax\n  unsigned __int64 v6; // r8\n  _QWORD *v7; // rcx\n  __int64 v8; // rax\n  unsigned __int64 result; // rax\n  _BYTE v10[32]; // [rsp+0h] [rbp-48h] BYREF\n  unsigned __int32 v11; // [rsp+34h] [rbp-14h]\n  __int64 v12; // [rsp+38h] [rbp-10h]\n\n  v3 = _byteswap_ulong(a2); /*0x141110a37*/\n  v11 = v3; /*0x141110a39*/\n  v4 = (_QWORD *)a1[9]; /*0x141110a3d*/\n  v5 = v4[2]; /*0x141110a41*/\n  v6 = v4[3]; /*0x141110a45*/\n  if ( v6 - v5 >= 4 ) /*0x141110a53*/\n  {\n    v4[2] = v5 + 4; /*0x141110a73*/\n    if ( v6 >= 0x10 ) /*0x141110a7b*/\n      v4 = (_QWORD *)*v4; /*0x141110a7d*/\n    *(_DWORD *)((char *)v4 + v5) = v3; /*0x141110a80*/\n    *((_BYTE *)v4 + v5 + 4) = 0; /*0x141110a83*/\n  }\n  else\n  {\n    sub_1408D6BE0(v4, 4u); /*0x141110a68*/\n  }\n  v7 = (_QWORD *)a1[9]; /*0x141110a88*/\n  v8 = v7[2]; /*0x141110a8c*/\n  if ( v7[3] >= 0x10u ) /*0x141110a95*/\n    v7 = (_QWORD *)*v7; /*0x141110a97*/\n  a1[5] = v7; /*0x141110a9a*/\n  a1[6] = v8; /*0x141110a9e*/\n  result = (unsigned __int64)v10 ^ v12; /*0x141110aa7*/\n  if ( _security_cookie != ((unsigned __int64)v10 ^ v12) ) /*0x141110ab4*/\n    JUMPOUT(0x141110AC9LL); /*0x141110ac9*/\n  return result; /*0x141110ab6*/\n}",
    "refs": [
      {
        "addr": "0x1408d6be0",
        "name": "sub_1408D6BE0"
      },
      {
        "addr": "0x1538c5280",
        "name": "__security_cookie"
      }
    ]
  },
  "outputAssembly": {
    "addr": "0x141110A20",
    "asm": {
      "name": "sub_141110A20",
      "start_ea": "0x141110a20",
      "segment": ".text",
      "lines": [
        {
          "addr": "141110a20",
          "instruction": "push rsi",
          "label": "sub_141110A20"
        },
        {
          "addr": "141110a21",
          "instruction": "sub rsp, 40h"
        },
        {
          "addr": "141110a25",
          "instruction": "mov rsi, rcx"
        },
        {
          "addr": "141110a28",
          "instruction": "mov rax, cs:__security_cookie",
          "refs": [
            {
              "addr": "0x1538c5280",
              "name": "__security_cookie"
            }
          ]
        },
        {
          "addr": "141110a2f",
          "instruction": "xor rax, rsp"
        },
        {
          "addr": "141110a32",
          "instruction": "mov [rsp+48h+var_10], rax"
        },
        {
          "addr": "141110a37",
          "instruction": "bswap edx"
        },
        {
          "addr": "141110a39",
          "instruction": "mov [rsp+48h+var_14], edx"
        },
        {
          "addr": "141110a3d",
          "instruction": "mov rcx, [rcx+48h]; Src",
          "comments": [
            "Src"
          ]
        },
        {
          "addr": "141110a41",
          "instruction": "mov rax, [rcx+10h]"
        },
        {
          "addr": "141110a45",
          "instruction": "mov r8, [rcx+18h]"
        },
        {
          "addr": "141110a49",
          "instruction": "mov r9, r8"
        },
        {
          "addr": "141110a4c",
          "instruction": "sub r9, rax"
        },
        {
          "addr": "141110a4f",
          "instruction": "cmp r9, 4"
        },
        {
          "addr": "141110a53",
          "instruction": "jnb short loc_141110A6F",
          "refs": [
            {
              "addr": "0x141110a6f",
              "name": "loc_141110A6F"
            }
          ]
        },
        {
          "addr": "141110a55",
          "instruction": "mov [rsp+48h+Size], 4; Size",
          "comments": [
            "Size"
          ]
        },
        {
          "addr": "141110a5e",
          "instruction": "lea r9, [rsp+48h+var_14]"
        },
        {
          "addr": "141110a63",
          "instruction": "mov edx, 4"
        },
        {
          "addr": "141110a68",
          "instruction": "call sub_1408D6BE0",
          "refs": [
            {
              "addr": "0x1408d6be0",
              "name": "sub_1408D6BE0"
            }
          ]
        },
        {
          "addr": "141110a6d",
          "instruction": "jmp short loc_141110A88",
          "refs": [
            {
              "addr": "0x141110a88",
              "name": "loc_141110A88"
            }
          ]
        },
        {
          "addr": "141110a6f",
          "instruction": "lea r9, [rax+4]",
          "label": "loc_141110A6F"
        },
        {
          "addr": "141110a73",
          "instruction": "mov [rcx+10h], r9"
        },
        {
          "addr": "141110a77",
          "instruction": "cmp r8, 10h"
        },
        {
          "addr": "141110a7b",
          "instruction": "jb short loc_141110A80",
          "refs": [
            {
              "addr": "0x141110a80",
              "name": "loc_141110A80"
            }
          ]
        },
        {
          "addr": "141110a7d",
          "instruction": "mov rcx, [rcx]"
        },
        {
          "addr": "141110a80",
          "instruction": "mov [rcx+rax], edx",
          "label": "loc_141110A80"
        },
        {
          "addr": "141110a83",
          "instruction": "mov byte ptr [rcx+rax+4], 0"
        },
        {
          "addr": "141110a88",
          "instruction": "mov rcx, [rsi+48h]",
          "label": "loc_141110A88"
        },
        {
          "addr": "141110a8c",
          "instruction": "mov rax, [rcx+10h]"
        },
        {
          "addr": "141110a90",
          "instruction": "cmp qword ptr [rcx+18h], 10h"
        },
        {
          "addr": "141110a95",
          "instruction": "jb short loc_141110A9A",
          "refs": [
            {
              "addr": "0x141110a9a",
              "name": "loc_141110A9A"
            }
          ]
        },
        {
          "addr": "141110a97",
          "instruction": "mov rcx, [rcx]"
        },
        {
          "addr": "141110a9a",
          "instruction": "mov [rsi+28h], rcx",
          "label": "loc_141110A9A"
        },
        {
          "addr": "141110a9e",
          "instruction": "mov [rsi+30h], rax"
        },
        {
          "addr": "141110aa2",
          "instruction": "mov rax, [rsp+48h+var_10]"
        },
        {
          "addr": "141110aa7",
          "instruction": "xor rax, rsp"
        },
        {
          "addr": "141110aaa",
          "instruction": "mov rcx, cs:__security_cookie",
          "refs": [
            {
              "addr": "0x1538c5280",
              "name": "__security_cookie"
            }
          ]
        },
        {
          "addr": "141110ab1",
          "instruction": "cmp rcx, rax"
        },
        {
          "addr": "141110ab4",
          "instruction": "jnz short loc_141110ABC",
          "refs": [
            {
              "addr": "0x141110abc",
              "name": "loc_141110ABC"
            }
          ]
        },
        {
          "addr": "141110ab6",
          "instruction": "add rsp, 40h"
        },
        {
          "addr": "141110aba",
          "instruction": "pop rsi"
        },
        {
          "addr": "141110abb",
          "instruction": "retn"
        },
        {
          "addr": "141110abc",
          "instruction": "mov rcx, [rsp+48h+var_10]",
          "label": "loc_141110ABC"
        },
        {
          "addr": "141110ac1",
          "instruction": "xor rcx, rsp; StackCookie",
          "comments": [
            "StackCookie"
          ]
        },
        {
          "addr": "141110ac4",
          "instruction": "call __security_check_cookie",
          "refs": [
            {
              "addr": "0x1500c4870",
              "name": "__security_check_cookie"
            }
          ]
        }
      ],
      "stack_frame": [
        {
          "name": "Size",
          "offset": "0x20",
          "size": "0x8",
          "type": "size_t"
        },
        {
          "name": "var_14",
          "offset": "0x34",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_10",
          "offset": "0x38",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x48",
          "size": "0x8",
          "type": "_UNKNOWN *"
        }
      ],
      "return_type": "unsigned __int64",
      "arguments": [
        {
          "name": "arg0",
          "type": "_QWORD *"
        },
        {
          "name": "arg1",
          "type": "unsigned int"
        }
      ]
    },
    "instruction_count": 45,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "outputXrefs": {
    "result": [
      {
        "addr": "0x141110A20",
        "xrefs": [
          {
            "addr": "0x15031cd60",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x150be1324",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x153d4b2c8",
            "type": "data",
            "fn": null
          }
        ],
        "more": false,
        "xref_count": 3
      }
    ]
  },
  "outgoing": {
    "addr": "0x143EE1170",
    "code": "__int64 __fastcall sub_143EE1170(__int64 a1, __int64 a2)\n{\n  __int64 v4; // rax\n  __int64 v5; // rax\n  _QWORD v7[2]; // [rsp+28h] [rbp-180h] BYREF\n  __int16 v8; // [rsp+38h] [rbp-170h]\n  __int128 v9; // [rsp+40h] [rbp-168h]\n  int v10; // [rsp+50h] [rbp-158h]\n  __int64 v11; // [rsp+58h] [rbp-150h]\n  char v12; // [rsp+D8h] [rbp-D0h]\n  _BYTE v13[200]; // [rsp+E0h] [rbp-C8h] BYREF\n\n  *(_BYTE *)(a1 + 1072) = 1; /*0x143ee117f*/\n  v4 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 96) + 2128LL))(*(_QWORD *)(a1 + 96)); /*0x143ee1194*/\n  sub_140E12700(v4, v7); /*0x143ee11a2*/\n  if ( v12 == 1 ) /*0x143ee11af*/\n  {\n    v5 = (*(__int64 (__fastcall **)(_QWORD))(**(_QWORD **)(a1 + 96) + 2128LL))(*(_QWORD *)(a1 + 96)); /*0x143ee11bf*/\n    sub_140E12700(v5, v13); /*0x143ee11d0*/\n    if ( !v13[176] ) /*0x143ee11dd*/\n      sub_1409788D0(); /*0x143ee128c*/\n  }\n  *(_QWORD *)(a1 + 816) = *(_QWORD *)(a2 + 16); /*0x143ee11e7*/\n  *(_OWORD *)(a1 + 800) = *(_OWORD *)a2; /*0x143ee11f1*/\n  *(_QWORD *)(a1 + 824) = *(_QWORD *)(a2 + 24); /*0x143ee11fc*/\n  *(_WORD *)(a1 + 832) = *(_WORD *)(a2 + 32); /*0x143ee1207*/\n  memcpy((void *)(a1 + 840), (const void *)(a2 + 40), 0x84u); /*0x143ee1222*/\n  v7[1] = 0x100000002LL; /*0x143ee1231*/\n  v8 = 0; /*0x143ee1236*/\n  v9 = 0; /*0x143ee1240*/\n  v10 = 1; /*0x143ee1245*/\n  v7[0] = off_1505658F0; /*0x143ee1254*/\n  v11 = 0x1000008D3LL; /*0x143ee1263*/\n  return (*(__int64 (__fastcall **)(_QWORD, _QWORD *))(**(_QWORD **)(a1 + 128) + 16LL))(*(_QWORD *)(a1 + 128), v7); /*0x143ee1282*/\n}",
    "refs": [
      {
        "addr": "0x140e12700",
        "name": "sub_140E12700"
      },
      {
        "addr": "0x1409788d0",
        "name": "sub_1409788D0"
      },
      {
        "addr": "0x1500cbf30",
        "name": "memcpy"
      },
      {
        "addr": "0x1505658f0",
        "name": "off_1505658F0"
      }
    ]
  },
  "outgoingAssembly": {
    "addr": "0x143EE1170",
    "asm": {
      "name": "sub_143EE1170",
      "start_ea": "0x143ee1170",
      "segment": ".text",
      "lines": [
        {
          "addr": "143ee1170",
          "instruction": "push rsi",
          "label": "sub_143EE1170"
        },
        {
          "addr": "143ee1171",
          "instruction": "push rdi"
        },
        {
          "addr": "143ee1172",
          "instruction": "sub rsp, 198h"
        },
        {
          "addr": "143ee1179",
          "instruction": "mov rdi, rdx"
        },
        {
          "addr": "143ee117c",
          "instruction": "mov rsi, rcx"
        },
        {
          "addr": "143ee117f",
          "instruction": "mov byte ptr [rcx+430h], 1"
        },
        {
          "addr": "143ee1186",
          "instruction": "mov rcx, [rcx+60h]"
        },
        {
          "addr": "143ee118a",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "143ee118d",
          "instruction": "mov rax, [rax+850h]"
        },
        {
          "addr": "143ee1194",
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
          "addr": "143ee119a",
          "instruction": "lea rdx, [rsp+1A8h+var_180]"
        },
        {
          "addr": "143ee119f",
          "instruction": "mov rcx, rax"
        },
        {
          "addr": "143ee11a2",
          "instruction": "call sub_140E12700",
          "refs": [
            {
              "addr": "0x140e12700",
              "name": "sub_140E12700"
            }
          ]
        },
        {
          "addr": "143ee11a7",
          "instruction": "cmp [rsp+1A8h+var_D0], 1"
        },
        {
          "addr": "143ee11af",
          "instruction": "jnz short loc_143EE11E3",
          "refs": [
            {
              "addr": "0x143ee11e3",
              "name": "loc_143EE11E3"
            }
          ]
        },
        {
          "addr": "143ee11b1",
          "instruction": "mov rcx, [rsi+60h]"
        },
        {
          "addr": "143ee11b5",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "143ee11b8",
          "instruction": "mov rax, [rax+850h]"
        },
        {
          "addr": "143ee11bf",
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
          "addr": "143ee11c5",
          "instruction": "lea rdx, [rsp+1A8h+var_C8]"
        },
        {
          "addr": "143ee11cd",
          "instruction": "mov rcx, rax"
        },
        {
          "addr": "143ee11d0",
          "instruction": "call sub_140E12700",
          "refs": [
            {
              "addr": "0x140e12700",
              "name": "sub_140E12700"
            }
          ]
        },
        {
          "addr": "143ee11d5",
          "instruction": "cmp [rsp+1A8h+var_18], 0"
        },
        {
          "addr": "143ee11dd",
          "instruction": "jz loc_143EE128C",
          "refs": [
            {
              "addr": "0x143ee128c",
              "name": "loc_143EE128C"
            }
          ]
        },
        {
          "addr": "143ee11e3",
          "instruction": "mov rax, [rdi+10h]",
          "label": "loc_143EE11E3"
        },
        {
          "addr": "143ee11e7",
          "instruction": "mov [rsi+330h], rax"
        },
        {
          "addr": "143ee11ee",
          "instruction": "movups xmm0, xmmword ptr [rdi]"
        },
        {
          "addr": "143ee11f1",
          "instruction": "movups xmmword ptr [rsi+320h], xmm0"
        },
        {
          "addr": "143ee11f8",
          "instruction": "mov rax, [rdi+18h]"
        },
        {
          "addr": "143ee11fc",
          "instruction": "mov [rsi+338h], rax"
        },
        {
          "addr": "143ee1203",
          "instruction": "movzx eax, word ptr [rdi+20h]"
        },
        {
          "addr": "143ee1207",
          "instruction": "mov [rsi+340h], ax"
        },
        {
          "addr": "143ee120e",
          "instruction": "lea rcx, [rsi+348h]; void *",
          "comments": [
            "void *"
          ]
        },
        {
          "addr": "143ee1215",
          "instruction": "add rdi, 28h ; '('"
        },
        {
          "addr": "143ee1219",
          "instruction": "mov r8d, 84h; Size",
          "comments": [
            "Size"
          ]
        },
        {
          "addr": "143ee121f",
          "instruction": "mov rdx, rdi; Src",
          "comments": [
            "Src"
          ]
        },
        {
          "addr": "143ee1222",
          "instruction": "call memcpy",
          "refs": [
            {
              "addr": "0x1500cbf30",
              "name": "memcpy"
            }
          ]
        },
        {
          "addr": "143ee1227",
          "instruction": "mov rax, 100000002h"
        },
        {
          "addr": "143ee1231",
          "instruction": "mov [rsp+1A8h+var_178], rax"
        },
        {
          "addr": "143ee1236",
          "instruction": "mov [rsp+1A8h+var_170], 0"
        },
        {
          "addr": "143ee123d",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "143ee1240",
          "instruction": "movups [rsp+1A8h+var_168], xmm0"
        },
        {
          "addr": "143ee1245",
          "instruction": "mov [rsp+1A8h+var_158], 1"
        },
        {
          "addr": "143ee124d",
          "instruction": "lea rax, off_1505658F0",
          "refs": [
            {
              "addr": "0x1505658f0",
              "name": "off_1505658F0"
            }
          ]
        },
        {
          "addr": "143ee1254",
          "instruction": "mov [rsp+1A8h+var_180], rax"
        },
        {
          "addr": "143ee1259",
          "instruction": "mov rax, 1000008D3h"
        },
        {
          "addr": "143ee1263",
          "instruction": "mov [rsp+1A8h+var_150], rax"
        },
        {
          "addr": "143ee1268",
          "instruction": "mov rcx, [rsi+80h]"
        },
        {
          "addr": "143ee126f",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "143ee1272",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "143ee1276",
          "instruction": "lea rdx, [rsp+1A8h+var_180]"
        },
        {
          "addr": "143ee127b",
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
          "addr": "143ee1281",
          "instruction": "nop"
        },
        {
          "addr": "143ee1282",
          "instruction": "add rsp, 198h"
        },
        {
          "addr": "143ee1289",
          "instruction": "pop rdi"
        },
        {
          "addr": "143ee128a",
          "instruction": "pop rsi"
        },
        {
          "addr": "143ee128b",
          "instruction": "retn"
        },
        {
          "addr": "143ee128c",
          "instruction": "call sub_1409788D0",
          "label": "loc_143EE128C",
          "refs": [
            {
              "addr": "0x1409788d0",
              "name": "sub_1409788D0"
            }
          ]
        }
      ],
      "stack_frame": [
        {
          "name": "var_180",
          "offset": "0x28",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_178",
          "offset": "0x30",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_170",
          "offset": "0x38",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_168",
          "offset": "0x40",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_158",
          "offset": "0x50",
          "size": "0x4",
          "type": "_DWORD"
        },
        {
          "name": "var_150",
          "offset": "0x58",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_D0",
          "offset": "0xd8",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_C8",
          "offset": "0xe0",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_18",
          "offset": "0x190",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "__return_address",
          "offset": "0x1a8",
          "size": "0x8",
          "type": "_UNKNOWN *"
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
    "instruction_count": 58,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "handler": {
    "addr": "0x147653380",
    "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_147653380(__int64 a1, __int64 a2, __int64 a3)\n{\n  int v5; // edi\n  __int64 v6; // rcx\n  int v7; // ebx\n  __int64 v8; // rdi\n  __int16 v9; // r8\n  __int16 v10; // r14\n  char v11; // r15\n  char v12; // r12\n  int v13; // xmm6_4\n  char v14; // r13\n  unsigned __int64 v15; // rcx\n  __int64 result; // rax\n  __int64 v17; // rdx\n  unsigned __int64 v18; // rbx\n  __int64 v19; // rcx\n  __int64 v20; // r9\n  __int64 v21; // rcx\n  __int64 (__fastcall **v22)(); // r8\n  __int64 v23; // rdx\n  __int64 *v24; // rcx\n  __int64 v25; // r14\n  __int64 v26; // rcx\n  __int64 v27; // rcx\n  __int64 (__fastcall **v28)(); // [rsp+38h] [rbp-48h] BYREF\n  __int64 v29; // [rsp+40h] [rbp-40h]\n  __int16 v30; // [rsp+48h] [rbp-38h]\n  __int128 v31; // [rsp+50h] [rbp-30h]\n  int v32; // [rsp+60h] [rbp-20h]\n  int v33; // [rsp+68h] [rbp-18h]\n  int v34; // [rsp+6Ch] [rbp-14h]\n  int v35; // [rsp+70h] [rbp-10h]\n  char v36; // [rsp+74h] [rbp-Ch]\n  int v37; // [rsp+78h] [rbp-8h]\n  __int64 v38[3]; // [rsp+80h] [rbp+0h] BYREF\n  __int16 v39; // [rsp+98h] [rbp+18h]\n  __int16 v40; // [rsp+9Ah] [rbp+1Ah]\n  char v41; // [rsp+9Ch] [rbp+1Ch]\n  char v42; // [rsp+9Dh] [rbp+1Dh]\n  __int16 v43; // [rsp+9Eh] [rbp+1Eh]\n  int v44; // [rsp+A0h] [rbp+20h]\n  __int16 v45; // [rsp+A4h] [rbp+24h]\n  char v46; // [rsp+A6h] [rbp+26h]\n  int v47; // [rsp+A7h] [rbp+27h]\n  char v48; // [rsp+ABh] [rbp+2Bh]\n  __int64 *v49; // [rsp+B8h] [rbp+38h]\n  __int128 Src; // [rsp+C0h] [rbp+40h] BYREF\n  __int64 v51; // [rsp+D0h] [rbp+50h]\n  __int64 v52; // [rsp+D8h] [rbp+58h]\n  __int64 v53; // [rsp+E8h] [rbp+68h]\n  __int16 v54; // [rsp+F0h] [rbp+70h]\n  __int16 v55; // [rsp+F2h] [rbp+72h]\n  int v56; // [rsp+F4h] [rbp+74h]\n  __int64 v57; // [rsp+F8h] [rbp+78h]\n\n  v57 = -2; /*0x1476533a2*/\n  v5 = a1 - 16; /*0x1476533b0*/\n  v6 = *(_QWORD *)(a1 + 224); /*0x1476533b4*/\n  v7 = *(_DWORD *)(a3 + 48); /*0x1476533bb*/\n  if ( v7 != 2259 ) /*0x1476533cf*/\n  {\n    v29 = 0x100000002LL; /*0x147653512*/\n    v30 = 0; /*0x147653516*/\n    v31 = 0; /*0x14765351f*/\n    v32 = 0; /*0x147653523*/\n    v28 = &off_150448410; /*0x147653531*/\n    v33 = (v7 >= 2259) + 1; /*0x147653535*/\n    v34 = 1; /*0x147653538*/\n    (*(void (__fastcall **)(__int64, __int64, __int64 (__fastcall ***)(), _QWORD))(*(_QWORD *)v6 + 40LL))( /*0x147653550*/\n      v6,\n      a2,\n      &v28,\n      0);\n    LOBYTE(v44) = 0; /*0x14765355e*/\n    Src = 0; /*0x147653562*/\n    v51 = 0; /*0x147653566*/\n    v52 = 15; /*0x14765356e*/\n    if ( v7 > 2258 ) /*0x14765355c*/\n      return sub_1476353E0(v5, a2, 0, 34, &Src, (__int64)v38); /*0x1476535d9*/\n    else\n      return sub_1476353E0(v5, a2, 0, 35, &Src, (__int64)v38); /*0x147653596*/\n  }\n  v8 = *(_QWORD *)(a1 + 192); /*0x1476533d5*/\n  v9 = *(_WORD *)(v8 + 556); /*0x1476533dc*/\n  v10 = *(_WORD *)(v8 + 558); /*0x1476533e4*/\n  v11 = *(_BYTE *)(v8 + 560); /*0x1476533ec*/\n  v12 = *(_BYTE *)(v8 + 561); /*0x1476533f4*/\n  v54 = *(_WORD *)(v8 + 562); /*0x147653403*/\n  v13 = *(_DWORD *)(v8 + 564); /*0x147653407*/\n  v55 = *(_WORD *)(v8 + 568); /*0x147653416*/\n  v14 = *(_BYTE *)(v8 + 570); /*0x14765341a*/\n  BYTE4(Src) = *(_BYTE *)(v8 + 575); /*0x147653429*/\n  LODWORD(Src) = *(_DWORD *)(v8 + 571); /*0x147653432*/\n  v29 = 0x100000002LL; /*0x147653435*/\n  v30 = 0; /*0x147653439*/\n  v31 = 0; /*0x147653442*/\n  v32 = 1; /*0x147653446*/\n  v28 = off_150447F00; /*0x147653454*/\n  LOWORD(v53) = v9; /*0x147653458*/\n  LOWORD(v33) = v9; /*0x14765345d*/\n  HIWORD(v33) = v10; /*0x147653462*/\n  LOBYTE(v34) = v11; /*0x147653467*/\n  BYTE1(v34) = v12; /*0x14765346b*/\n  v35 = v13; /*0x14765346f*/\n  v36 = v14; /*0x147653474*/\n  v37 = 1; /*0x147653478*/\n  (*(void (__fastcall **)(__int64, __int64, __int64 (__fastcall ***)(), _QWORD))(*(_QWORD *)v6 + 40LL))(v6, a2, &v28, 0); /*0x147653490*/\n  result = *(_QWORD *)(v8 + 216); /*0x147653496*/\n  v17 = *(_QWORD *)(v8 + 224); /*0x14765349d*/\n  if ( v17 == result ) /*0x1476534a7*/\n    goto LABEL_15; /*0x1476534a7*/\n  v18 = 0; /*0x1476534ad*/\n  while ( 1 ) /*0x1476534d6*/\n  {\n    v19 = *(_QWORD *)(result + 8 * v18); /*0x1476534d6*/\n    if ( *(_DWORD *)(v19 + 168) == *(_DWORD *)(a2 + 168) ) /*0x1476534e8*/\n      break; /*0x1476534e8*/\nLABEL_4:\n    ++v18; /*0x1476534c0*/\n    v15 = (v17 - result) >> 3; /*0x1476534c9*/\n    if ( v18 >= v15 ) /*0x1476534d0*/\n      goto LABEL_15; /*0x1476534d0*/\n  }\n  if ( !(unsigned __int8)sub_142B644A0(v19, a2) ) /*0x1476534ed*/\n  {\n    result = *(_QWORD *)(v8 + 216); /*0x1476534fa*/\n    v17 = *(_QWORD *)(v8 + 224); /*0x147653501*/\n    goto LABEL_4; /*0x147653508*/\n  }\n  result = *(_QWORD *)(v8 + 216); /*0x1476535e4*/\n  v15 = *(_QWORD *)(result + 8 * v18); /*0x1476535eb*/\n  if ( v15 ) /*0x1476535f2*/\n  {\n    if ( !*(_BYTE *)(v15 + 409) ) /*0x1476535f4*/\n    {\n      v20 = *(_QWORD *)(v15 + 224); /*0x1476535fd*/\n      if ( v20 ) /*0x147653607*/\n      {\n        v21 = *(_QWORD *)(v15 + 216); /*0x147653609*/\n        _InterlockedIncrement((volatile signed __int32 *)(v20 + 12)); /*0x147653610*/\n        _InterlockedIncrement((volatile signed __int32 *)(v20 + 12)); /*0x147653615*/\n        result = *(_QWORD *)(v8 + 216); /*0x14765361a*/\n        v56 = 0; /*0x147653621*/\n        goto LABEL_16; /*0x147653628*/\n      }\n    }\n  }\nLABEL_15:\n  LOBYTE(v15) = 1; /*0x14765362a*/\n  v56 = v15; /*0x14765362c*/\n  v20 = 0; /*0x14765362f*/\n  v21 = 0; /*0x147653632*/\nLABEL_16:\n  v39 = v53; /*0x147653634*/\n  v40 = v10; /*0x14765363c*/\n  v41 = v11; /*0x147653641*/\n  v42 = v12; /*0x147653645*/\n  v43 = v54; /*0x14765364d*/\n  v44 = v13; /*0x147653651*/\n  v45 = v55; /*0x14765365a*/\n  v46 = v14; /*0x14765365e*/\n  v48 = BYTE4(Src); /*0x147653666*/\n  v47 = Src; /*0x14765366c*/\n  v22 = off_1505A66D0; /*0x14765366f*/\n  v38[0] = (__int64)off_1505A66D0; /*0x147653676*/\n  v38[1] = v21; /*0x14765367a*/\n  v53 = v20; /*0x14765367e*/\n  v38[2] = v20; /*0x147653682*/\n  v49 = v38; /*0x147653689*/\n  v23 = *(_QWORD *)(v8 + 224); /*0x14765368d*/\n  v24 = v38; /*0x147653694*/\n  if ( v23 == result ) /*0x14765369a*/\n    goto LABEL_27; /*0x14765369a*/\n  v25 = 0; /*0x1476536a0*/\n  while ( 2 ) /*0x1476536c2*/\n  {\n    v26 = *(_QWORD *)(result + 8 * v25); /*0x1476536c2*/\n    if ( *(_DWORD *)(v26 + 168) != *(_DWORD *)(a2 + 168) ) /*0x1476536d4*/\n    {\nLABEL_18:\n      if ( ++v25 >= (unsigned __int64)((v23 - result) >> 3) ) /*0x1476536c0*/\n        goto LABEL_25; /*0x1476536c0*/\n      continue; /*0x1476536c0*/\n    }\n    break;\n  }\n  if ( !(unsigned __int8)sub_142B644A0(v26, a2) ) /*0x1476536d9*/\n  {\n    result = *(_QWORD *)(v8 + 216); /*0x1476536e3*/\n    v23 = *(_QWORD *)(v8 + 224); /*0x1476536ea*/\n    goto LABEL_18; /*0x1476536f1*/\n  }\n  result = *(_QWORD *)(*(_QWORD *)(v8 + 216) + 8 * v25); /*0x1476536fa*/\n  if ( result && !*(_BYTE *)(result + 409) ) /*0x147653703*/\n    result = (*(__int64 (__fastcall **)(_QWORD, __int64 *))(**(_QWORD **)(result + 280) + 32LL))( /*0x14765371d*/\n               *(_QWORD *)(result + 280),\n               v38);\nLABEL_25:\n  v24 = v49; /*0x147653724*/\n  if ( v49 ) /*0x14765372b*/\n  {\n    v22 = (__int64 (__fastcall **)())*v49; /*0x14765372d*/\nLABEL_27:\n    LOBYTE(v23) = v24 != v38; /*0x147653730*/\n    result = ((__int64 (__fastcall *)(__int64 *, __int64))v22[4])(v24, v23); /*0x14765373a*/\n  }\n  v27 = v53; /*0x147653744*/\n  if ( !(_BYTE)v56 && !_InterlockedDecrement((volatile signed __int32 *)(v53 + 12)) ) /*0x14765374a*/\n    return (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v27 + 8LL))(v27); /*0x147653757*/\n  return result; /*0x14765375d*/\n}",
    "refs": [
      {
        "addr": "0x150448410",
        "name": "off_150448410"
      },
      {
        "addr": "0x1476353e0",
        "name": "sub_1476353E0"
      },
      {
        "addr": "0x150447f00",
        "name": "off_150447F00"
      },
      {
        "addr": "0x142b644a0",
        "name": "sub_142B644A0"
      },
      {
        "addr": "0x1505a66d0",
        "name": "off_1505A66D0"
      }
    ]
  },
  "handlerXrefs": {
    "result": [
      {
        "addr": "0x147653380",
        "xrefs": [
          {
            "addr": "0x1505a5c88",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x150c3b278",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x151f6ead4",
            "type": "data",
            "fn": null
          },
          {
            "addr": "0x1541d2da4",
            "type": "data",
            "fn": null
          }
        ],
        "more": false,
        "xref_count": 4
      }
    ]
  }
}
```
