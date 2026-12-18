# RequestNetworkSettings writer assembly capture

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-17. Offset 0; inspect cursor for completeness.

```json
{
  "pseudocode": {
    "addr": "0x146C7D480",
    "code": "// Hidden C++ exception states: #wind=3\n__int64 __fastcall sub_146C7D480(__int64 a1, __int64 a2, __int64 a3)\n{\n  __int64 v6; // r14\n  volatile signed __int32 *v7; // rbx\n  __int64 v8; // rcx\n  __int128 v10; // [rsp+78h] [rbp-50h] BYREF\n  __int128 v11; // [rsp+88h] [rbp-40h] BYREF\n  __int128 v12; // [rsp+98h] [rbp-30h]\n  _OWORD v13[2]; // [rsp+A8h] [rbp-20h] BYREF\n  __int128 v14; // [rsp+C8h] [rbp+0h]\n  __int128 v15; // [rsp+D8h] [rbp+10h] BYREF\n  __int128 v16; // [rsp+E8h] [rbp+20h]\n  __int64 v17; // [rsp+100h] [rbp+38h]\n\n  v17 = -2; /*0x146c7d49b*/\n  v14 = 0; /*0x146c7d4b3*/\n  v16 = 0; /*0x146c7d4b7*/\n  v15 = 0; /*0x146c7d4bb*/\n  memset(v13, 0, sizeof(v13)); /*0x146c7d4c3*/\n  v12 = 0; /*0x146c7d4c7*/\n  v11 = 0; /*0x146c7d4cb*/\n  v10 = 0; /*0x146c7d4cf*/\n  DWORD2(v14) = 1063256064; /*0x146c7d4d3*/\n  sub_14092ADE0((char *)&v11 + 8, 8); /*0x146c7d4df*/\n  v15 = 0; /*0x146c7d4e5*/\n  *(_QWORD *)&v16 = 0; /*0x146c7d4e9*/\n  BYTE9(v16) = 0; /*0x146c7d4f1*/\n  *(_QWORD *)&v10 = &off_150270BF0; /*0x146c7d4fc*/\n  v6 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24); /*0x146c7d51a*/\n  if ( !v6 ) /*0x146c7d520*/\n    sub_141320A60(24); /*0x146c7d62b*/\n  *(_QWORD *)(v6 + 8) = 0x100000001LL; /*0x146c7d530*/\n  *(_QWORD *)v6 = off_150270C00; /*0x146c7d53b*/\n  *(_BYTE *)(v6 + 16) = 1; /*0x146c7d545*/\n  *((_QWORD *)&v10 + 1) = v6 + 16; /*0x146c7d54a*/\n  *(_QWORD *)&v11 = v6; /*0x146c7d54e*/\n  *(_QWORD *)&v10 = off_1502746F0; /*0x146c7d559*/\n  sub_146C7D370((__int64)&v10); /*0x146c7d561*/\n  (*(void (__fastcall **)(__int64, __int64, __int64, __int128 *))(*(_QWORD *)a1 + 128LL))(a1, a2, a3, &v10); /*0x146c7d57e*/\n  *(_QWORD *)&v10 = &off_150270BF0; /*0x146c7d589*/\n  **((_BYTE **)&v10 + 1) = 0; /*0x146c7d591*/\n  v7 = (volatile signed __int32 *)v11; /*0x146c7d594*/\n  if ( (_QWORD)v11 ) /*0x146c7d59b*/\n  {\n    if ( !_InterlockedDecrement((volatile signed __int32 *)(v11 + 8)) ) /*0x146c7d59d*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v7)(v7); /*0x146c7d5ac*/\n      if ( !_InterlockedDecrement(v7 + 3) ) /*0x146c7d5b2*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v7 + 8LL))(v7); /*0x146c7d5c2*/\n    }\n  }\n  sub_1409D9A90(&v15); /*0x146c7d5cb*/\n  sub_14092B110((char *)v13 + 8); /*0x146c7d5d4*/\n  v8 = *((_QWORD *)&v11 + 1); /*0x146c7d5d9*/\n  if ( *((_QWORD *)&v11 + 1) ) /*0x146c7d5e0*/\n  {\n    if ( *((_QWORD *)&v12 + 1) - *((_QWORD *)&v11 + 1) >= 0x1000u ) /*0x146c7d5f0*/\n    {\n      if ( (unsigned __int64)(*((_QWORD *)&v11 + 1) - 8LL - *(_QWORD *)(*((_QWORD *)&v11 + 1) - 8LL)) >= 0x20 ) /*0x146c7d601*/\n        invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x146c7d649*/\n      v8 = *(_QWORD *)(*((_QWORD *)&v11 + 1) - 8LL); /*0x146c7d607*/\n    }\n    sub_1500BAE10(v8); /*0x146c7d60a*/\n  }\n  return a2; /*0x146c7d612*/\n}",
    "refs": [
      {
        "addr": "0x14092ade0",
        "name": "sub_14092ADE0"
      },
      {
        "addr": "0x150270bf0",
        "name": "off_150270BF0"
      },
      {
        "addr": "0x1538e3bf8",
        "name": "off_1538E3BF8"
      },
      {
        "addr": "0x141320a60",
        "name": "sub_141320A60"
      },
      {
        "addr": "0x150270c00",
        "name": "off_150270C00"
      },
      {
        "addr": "0x1502746f0",
        "name": "off_1502746F0"
      },
      {
        "addr": "0x146c7d370",
        "name": "sub_146C7D370"
      },
      {
        "addr": "0x1409d9a90",
        "name": "sub_1409D9A90"
      },
      {
        "addr": "0x14092b110",
        "name": "sub_14092B110"
      },
      {
        "addr": "0x150cce8d0",
        "name": "_invoke_watson"
      },
      {
        "addr": "0x1500bae10",
        "name": "sub_1500BAE10"
      }
    ]
  },
  "assembly": {
    "addr": "0x146C7D480",
    "asm": {
      "name": "sub_146C7D480",
      "start_ea": "0x146c7d480",
      "segment": ".text",
      "lines": [
        {
          "addr": "146c7d480",
          "instruction": "push rbp",
          "label": "sub_146C7D480"
        },
        {
          "addr": "146c7d481",
          "instruction": "push r15"
        },
        {
          "addr": "146c7d483",
          "instruction": "push r14"
        },
        {
          "addr": "146c7d485",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7d486",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7d487",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7d488",
          "instruction": "sub rsp, 0D8h"
        },
        {
          "addr": "146c7d48f",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "146c7d497",
          "instruction": "movaps [rbp+80h+var_40], xmm6"
        },
        {
          "addr": "146c7d49b",
          "instruction": "mov [rbp+80h+var_48], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "146c7d4a3",
          "instruction": "mov rdi, r8"
        },
        {
          "addr": "146c7d4a6",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "146c7d4a9",
          "instruction": "mov rbx, rcx"
        },
        {
          "addr": "146c7d4ac",
          "instruction": "lea rcx, [rbp+80h+var_C0+8]"
        },
        {
          "addr": "146c7d4b0",
          "instruction": "xorps xmm6, xmm6"
        },
        {
          "addr": "146c7d4b3",
          "instruction": "movaps [rbp+80h+var_80], xmm6"
        },
        {
          "addr": "146c7d4b7",
          "instruction": "movaps [rbp+80h+var_60], xmm6"
        },
        {
          "addr": "146c7d4bb",
          "instruction": "movaps [rbp+80h+var_70], xmm6"
        },
        {
          "addr": "146c7d4bf",
          "instruction": "movaps [rbp+80h+var_90], xmm6"
        },
        {
          "addr": "146c7d4c3",
          "instruction": "movaps [rbp+80h+var_A0], xmm6"
        },
        {
          "addr": "146c7d4c7",
          "instruction": "movaps [rbp+80h+var_B0], xmm6"
        },
        {
          "addr": "146c7d4cb",
          "instruction": "movaps [rbp+80h+var_C0], xmm6"
        },
        {
          "addr": "146c7d4cf",
          "instruction": "movaps [rbp+80h+var_D0], xmm6"
        },
        {
          "addr": "146c7d4d3",
          "instruction": "mov dword ptr [rbp+80h+var_80+8], 3F600000h"
        },
        {
          "addr": "146c7d4da",
          "instruction": "mov edx, 8",
          "label": "loc_146C7D4DA"
        },
        {
          "addr": "146c7d4df",
          "instruction": "call sub_14092ADE0",
          "refs": [
            {
              "addr": "0x14092ade0",
              "name": "sub_14092ADE0"
            }
          ]
        },
        {
          "addr": "146c7d4e4",
          "instruction": "nop"
        },
        {
          "addr": "146c7d4e5",
          "instruction": "movaps [rbp+80h+var_70], xmm6"
        },
        {
          "addr": "146c7d4e9",
          "instruction": "mov qword ptr [rbp+80h+var_60], 0"
        },
        {
          "addr": "146c7d4f1",
          "instruction": "mov byte ptr [rbp+80h+var_60+9], 0"
        },
        {
          "addr": "146c7d4f5",
          "instruction": "lea r15, off_150270BF0",
          "refs": [
            {
              "addr": "0x150270bf0",
              "name": "off_150270BF0"
            }
          ]
        },
        {
          "addr": "146c7d4fc",
          "instruction": "mov qword ptr [rbp+80h+var_D0], r15"
        },
        {
          "addr": "146c7d500",
          "instruction": "mov rcx, cs:off_1538E3BF8",
          "refs": [
            {
              "addr": "0x1538e3bf8",
              "name": "off_1538E3BF8"
            }
          ]
        },
        {
          "addr": "146c7d507",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "146c7d50a",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "146c7d50e",
          "instruction": "mov edx, 18h",
          "label": "loc_146C7D50E"
        },
        {
          "addr": "146c7d513",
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
          "addr": "146c7d519",
          "instruction": "nop"
        },
        {
          "addr": "146c7d51a",
          "instruction": "mov r14, rax"
        },
        {
          "addr": "146c7d51d",
          "instruction": "test rax, rax"
        },
        {
          "addr": "146c7d520",
          "instruction": "jz loc_146C7D626",
          "refs": [
            {
              "addr": "0x146c7d626",
              "name": "loc_146C7D626"
            }
          ]
        },
        {
          "addr": "146c7d526",
          "instruction": "mov rax, 100000001h",
          "label": "loc_146C7D526"
        },
        {
          "addr": "146c7d530",
          "instruction": "mov [r14+8], rax"
        },
        {
          "addr": "146c7d534",
          "instruction": "lea rax, off_150270C00",
          "refs": [
            {
              "addr": "0x150270c00",
              "name": "off_150270C00"
            }
          ]
        },
        {
          "addr": "146c7d53b",
          "instruction": "mov [r14], rax"
        },
        {
          "addr": "146c7d53e",
          "instruction": "mov rax, r14"
        },
        {
          "addr": "146c7d541",
          "instruction": "add rax, 10h"
        },
        {
          "addr": "146c7d545",
          "instruction": "mov byte ptr [r14+10h], 1"
        },
        {
          "addr": "146c7d54a",
          "instruction": "mov qword ptr [rbp+80h+var_D0+8], rax"
        },
        {
          "addr": "146c7d54e",
          "instruction": "mov qword ptr [rbp+80h+var_C0], r14"
        },
        {
          "addr": "146c7d552",
          "instruction": "lea rax, off_1502746F0",
          "refs": [
            {
              "addr": "0x1502746f0",
              "name": "off_1502746F0"
            }
          ]
        },
        {
          "addr": "146c7d559",
          "instruction": "mov qword ptr [rbp+80h+var_D0], rax"
        },
        {
          "addr": "146c7d55d",
          "instruction": "lea rcx, [rbp+80h+var_D0]",
          "label": "loc_146C7D55D"
        },
        {
          "addr": "146c7d561",
          "instruction": "call sub_146C7D370",
          "refs": [
            {
              "addr": "0x146c7d370",
              "name": "sub_146C7D370"
            }
          ]
        },
        {
          "addr": "146c7d566",
          "instruction": "nop"
        },
        {
          "addr": "146c7d567",
          "instruction": "mov rax, [rbx]"
        },
        {
          "addr": "146c7d56a",
          "instruction": "mov rax, [rax+80h]"
        },
        {
          "addr": "146c7d571",
          "instruction": "lea r9, [rbp+80h+var_D0]"
        },
        {
          "addr": "146c7d575",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "146c7d578",
          "instruction": "mov rdx, rsi"
        },
        {
          "addr": "146c7d57b",
          "instruction": "mov r8, rdi"
        },
        {
          "addr": "146c7d57e",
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
          "addr": "146c7d584",
          "instruction": "nop"
        },
        {
          "addr": "146c7d585",
          "instruction": "lea rdi, [rbp+80h+var_70]",
          "label": "loc_146C7D585"
        },
        {
          "addr": "146c7d589",
          "instruction": "mov qword ptr [rbp+80h+var_D0], r15"
        },
        {
          "addr": "146c7d58d",
          "instruction": "mov rax, qword ptr [rbp+80h+var_D0+8]"
        },
        {
          "addr": "146c7d591",
          "instruction": "mov byte ptr [rax], 0"
        },
        {
          "addr": "146c7d594",
          "instruction": "mov rbx, qword ptr [rbp+80h+var_C0]"
        },
        {
          "addr": "146c7d598",
          "instruction": "test rbx, rbx"
        },
        {
          "addr": "146c7d59b",
          "instruction": "jz short loc_146C7D5C8",
          "refs": [
            {
              "addr": "0x146c7d5c8",
              "name": "loc_146C7D5C8"
            }
          ]
        },
        {
          "addr": "146c7d59d",
          "instruction": "lock dec dword ptr [rbx+8]"
        },
        {
          "addr": "146c7d5a1",
          "instruction": "jnz short loc_146C7D5C8",
          "refs": [
            {
              "addr": "0x146c7d5c8",
              "name": "loc_146C7D5C8"
            }
          ]
        },
        {
          "addr": "146c7d5a3",
          "instruction": "mov rax, [rbx]"
        },
        {
          "addr": "146c7d5a6",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "146c7d5a9",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "146c7d5ac",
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
          "addr": "146c7d5b2",
          "instruction": "lock dec dword ptr [rbx+0Ch]"
        },
        {
          "addr": "146c7d5b6",
          "instruction": "jnz short loc_146C7D5C8",
          "refs": [
            {
              "addr": "0x146c7d5c8",
              "name": "loc_146C7D5C8"
            }
          ]
        },
        {
          "addr": "146c7d5b8",
          "instruction": "mov rax, [rbx]"
        },
        {
          "addr": "146c7d5bb",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "146c7d5bf",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "146c7d5c2",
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
          "addr": "146c7d5c8",
          "instruction": "mov rcx, rdi",
          "label": "loc_146C7D5C8"
        },
        {
          "addr": "146c7d5cb",
          "instruction": "call sub_1409D9A90",
          "refs": [
            {
              "addr": "0x1409d9a90",
              "name": "sub_1409D9A90"
            }
          ]
        },
        {
          "addr": "146c7d5d0",
          "instruction": "lea rcx, [rbp+80h+var_A0+8]"
        },
        {
          "addr": "146c7d5d4",
          "instruction": "call sub_14092B110",
          "refs": [
            {
              "addr": "0x14092b110",
              "name": "sub_14092B110"
            }
          ]
        },
        {
          "addr": "146c7d5d9",
          "instruction": "mov rcx, qword ptr [rbp+80h+var_C0+8]"
        },
        {
          "addr": "146c7d5dd",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "146c7d5e0",
          "instruction": "jz short loc_146C7D60F",
          "refs": [
            {
              "addr": "0x146c7d60f",
              "name": "loc_146C7D60F"
            }
          ]
        },
        {
          "addr": "146c7d5e2",
          "instruction": "mov rdx, qword ptr [rbp+80h+var_B0+8]"
        },
        {
          "addr": "146c7d5e6",
          "instruction": "sub rdx, rcx"
        },
        {
          "addr": "146c7d5e9",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "146c7d5f0",
          "instruction": "jb short loc_146C7D60A",
          "refs": [
            {
              "addr": "0x146c7d60a",
              "name": "loc_146C7D60A"
            }
          ]
        },
        {
          "addr": "146c7d5f2",
          "instruction": "mov rax, [rcx-8]"
        },
        {
          "addr": "146c7d5f6",
          "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "146c7d5fa",
          "instruction": "sub rcx, rax"
        },
        {
          "addr": "146c7d5fd",
          "instruction": "cmp rcx, 20h ; ' '"
        },
        {
          "addr": "146c7d601",
          "instruction": "jnb short loc_146C7D636",
          "refs": [
            {
              "addr": "0x146c7d636",
              "name": "loc_146C7D636"
            }
          ]
        },
        {
          "addr": "146c7d603",
          "instruction": "add rdx, 27h ; '''"
        },
        {
          "addr": "146c7d607",
          "instruction": "mov rcx, rax"
        },
        {
          "addr": "146c7d60a",
          "instruction": "call sub_1500BAE10",
          "label": "loc_146C7D60A",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "146c7d60f",
          "instruction": "mov rax, rsi",
          "label": "loc_146C7D60F"
        },
        {
          "addr": "146c7d612",
          "instruction": "movaps xmm6, [rbp+80h+var_40]"
        },
        {
          "addr": "146c7d616",
          "instruction": "add rsp, 0D8h"
        },
        {
          "addr": "146c7d61d",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7d61e",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7d61f",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7d620",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7d622",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7d624",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7d625",
          "instruction": "retn"
        },
        {
          "addr": "146c7d626",
          "instruction": "mov ecx, 18h",
          "label": "loc_146C7D626"
        },
        {
          "addr": "146c7d62b",
          "instruction": "call sub_141320A60",
          "refs": [
            {
              "addr": "0x141320a60",
              "name": "sub_141320A60"
            }
          ]
        },
        {
          "addr": "146c7d630",
          "instruction": "nop"
        },
        {
          "addr": "146c7d631",
          "instruction": "jmp loc_146C7D526",
          "label": "loc_146C7D631",
          "refs": [
            {
              "addr": "0x146c7d526",
              "name": "loc_146C7D526"
            }
          ]
        },
        {
          "addr": "146c7d636",
          "instruction": "mov [rsp+100h+Reserved], 0; Reserved",
          "label": "loc_146C7D636",
          "comments": [
            "Reserved"
          ]
        },
        {
          "addr": "146c7d63f",
          "instruction": "xor ecx, ecx; Expression",
          "comments": [
            "Expression"
          ]
        },
        {
          "addr": "146c7d641",
          "instruction": "xor edx, edx; FunctionName",
          "comments": [
            "FunctionName"
          ]
        },
        {
          "addr": "146c7d643",
          "instruction": "xor r8d, r8d; FileName",
          "comments": [
            "FileName"
          ]
        },
        {
          "addr": "146c7d646",
          "instruction": "xor r9d, r9d; LineNo",
          "comments": [
            "LineNo"
          ]
        },
        {
          "addr": "146c7d649",
          "instruction": "call cs:_invoke_watson",
          "refs": [
            {
              "addr": "0x150cce8d0",
              "name": "_invoke_watson"
            }
          ]
        },
        {
          "addr": "146c7d650",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7D650"
        },
        {
          "addr": "146c7d655",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7d656",
          "instruction": "push r15"
        },
        {
          "addr": "146c7d658",
          "instruction": "push r14"
        },
        {
          "addr": "146c7d65a",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7d65b",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7d65c",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7d65d",
          "instruction": "sub rsp, 38h"
        },
        {
          "addr": "146c7d661",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7d668",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "146c7d66d",
          "instruction": "lea rcx, [rbp+80h+var_D0]"
        },
        {
          "addr": "146c7d671",
          "instruction": "call sub_140B35E10",
          "refs": [
            {
              "addr": "0x140b35e10",
              "name": "sub_140B35E10"
            }
          ]
        },
        {
          "addr": "146c7d676",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "146c7d67b",
          "instruction": "add rsp, 38h"
        },
        {
          "addr": "146c7d67f",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7d680",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7d681",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7d682",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7d684",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7d686",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7d687",
          "instruction": "retn"
        },
        {
          "addr": "146c7d690",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7D690"
        },
        {
          "addr": "146c7d695",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7d696",
          "instruction": "push r15"
        },
        {
          "addr": "146c7d698",
          "instruction": "push r14"
        },
        {
          "addr": "146c7d69a",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7d69b",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7d69c",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7d69d",
          "instruction": "sub rsp, 38h"
        },
        {
          "addr": "146c7d6a1",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7d6a8",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "146c7d6ad",
          "instruction": "lea rcx, [rbp+80h+var_A0+8]"
        },
        {
          "addr": "146c7d6b1",
          "instruction": "call sub_14092B110",
          "refs": [
            {
              "addr": "0x14092b110",
              "name": "sub_14092B110"
            }
          ]
        },
        {
          "addr": "146c7d6b6",
          "instruction": "lea rcx, [rbp+80h+var_C0+8]"
        },
        {
          "addr": "146c7d6ba",
          "instruction": "call sub_140079400",
          "refs": [
            {
              "addr": "0x140079400",
              "name": "sub_140079400"
            }
          ]
        },
        {
          "addr": "146c7d6bf",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "146c7d6c4",
          "instruction": "add rsp, 38h"
        },
        {
          "addr": "146c7d6c8",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7d6c9",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7d6ca",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7d6cb",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7d6cd",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7d6cf",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7d6d0",
          "instruction": "retn"
        },
        {
          "addr": "146c7d6e0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_146C7D6E0"
        },
        {
          "addr": "146c7d6e5",
          "instruction": "push rbp"
        },
        {
          "addr": "146c7d6e6",
          "instruction": "push r15"
        },
        {
          "addr": "146c7d6e8",
          "instruction": "push r14"
        },
        {
          "addr": "146c7d6ea",
          "instruction": "push rsi"
        },
        {
          "addr": "146c7d6eb",
          "instruction": "push rdi"
        },
        {
          "addr": "146c7d6ec",
          "instruction": "push rbx"
        },
        {
          "addr": "146c7d6ed",
          "instruction": "sub rsp, 38h"
        },
        {
          "addr": "146c7d6f1",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "146c7d6f8",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "146c7d6fd",
          "instruction": "lea rcx, [rbp+80h+var_C0+8]"
        },
        {
          "addr": "146c7d701",
          "instruction": "call sub_1409D9A10",
          "refs": [
            {
              "addr": "0x1409d9a10",
              "name": "sub_1409D9A10"
            }
          ]
        },
        {
          "addr": "146c7d706",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "146c7d70b",
          "instruction": "add rsp, 38h"
        },
        {
          "addr": "146c7d70f",
          "instruction": "pop rbx"
        },
        {
          "addr": "146c7d710",
          "instruction": "pop rdi"
        },
        {
          "addr": "146c7d711",
          "instruction": "pop rsi"
        },
        {
          "addr": "146c7d712",
          "instruction": "pop r14"
        },
        {
          "addr": "146c7d714",
          "instruction": "pop r15"
        },
        {
          "addr": "146c7d716",
          "instruction": "pop rbp"
        },
        {
          "addr": "146c7d717",
          "instruction": "retn"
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
          "name": "var_D0",
          "offset": "0x78",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_C0",
          "offset": "0x88",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_B0",
          "offset": "0x98",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_A0",
          "offset": "0xa8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_90",
          "offset": "0xb8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_80",
          "offset": "0xc8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_70",
          "offset": "0xd8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_60",
          "offset": "0xe8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_48",
          "offset": "0x100",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_40",
          "offset": "0x108",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x148",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x150",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x160",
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
    "instruction_count": 186,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  }
}
```
