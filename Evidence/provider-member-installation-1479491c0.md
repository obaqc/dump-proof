# Provider member +0x200 concrete installation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

ROLE CORRECTION: the filename records an exploratory hypothesis. The byte-search hit is a store into stack storage, not provider member `+0x200`. The function follows cancellation/state processing; it is not an established sender installer.

```json
{
  "pseudocode": {
    "addr": "0x1479491C0",
    "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_1479491C0(__int64 a1)\n{\n  __int64 v2; // rax\n  __int64 v3; // rcx\n  volatile signed __int32 *v4; // rdi\n  __int64 v5; // rbx\n  char v6; // r15\n  __int16 v7; // r14\n  __int64 result; // rax\n  char v9; // bl\n  _DWORD *v10; // rsi\n  _WORD v11[244]; // [rsp+40h] [rbp-40h] BYREF\n  char v12; // [rsp+228h] [rbp+1A8h]\n  __int128 v13; // [rsp+230h] [rbp+1B0h] BYREF\n  __int64 v14; // [rsp+240h] [rbp+1C0h]\n  __int64 v15; // [rsp+248h] [rbp+1C8h]\n  __int128 v16; // [rsp+250h] [rbp+1D0h] BYREF\n  __int64 v17; // [rsp+260h] [rbp+1E0h]\n  __int64 v18; // [rsp+268h] [rbp+1E8h]\n  _QWORD v19[2]; // [rsp+270h] [rbp+1F0h] BYREF\n  _QWORD v20[2]; // [rsp+280h] [rbp+200h] BYREF\n  _QWORD v21[2]; // [rsp+290h] [rbp+210h] BYREF\n  __int128 v22; // [rsp+2A0h] [rbp+220h] BYREF\n  __int64 v23; // [rsp+2B0h] [rbp+230h]\n  __int64 v24; // [rsp+2B8h] [rbp+238h]\n  __int64 v25; // [rsp+2C0h] [rbp+240h]\n\n  v25 = -2; /*0x1479491d7*/\n  *(_BYTE *)(a1 + 1799) = 1; /*0x1479491e5*/\n  (*(void (__fastcall **)(__int64, _QWORD))(*(_QWORD *)(*(_QWORD *)(a1 + 464) + 64LL) + 32LL))( /*0x147949201*/\n    *(_QWORD *)(a1 + 464) + 64LL,\n    0);\n  v12 = 0; /*0x147949207*/\n  if ( *(_BYTE *)(a1 + 3488) == 1 ) /*0x147949215*/\n  {\n    sub_142114A90(v11, a1 + 3000); /*0x147949222*/\n    v12 = 1; /*0x147949228*/\n  }\n  if ( (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 1088LL))(a1) /*0x147949258*/\n    && (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)a1 + 480LL))(a1) )\n  {\n    v2 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)a1 + 472LL))(a1); /*0x147949274*/\n    v3 = *(_QWORD *)(v2 + 112); /*0x14794927b*/\n    if ( v3 ) /*0x147949282*/\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(v3 + 8)); /*0x147949284*/\n      v4 = *(volatile signed __int32 **)(v2 + 112); /*0x147949288*/\n    }\n    else\n    {\n      v4 = nullptr; /*0x14794928e*/\n    }\n    v5 = *(_QWORD *)(v2 + 104); /*0x147949290*/\n    if ( v5 ) /*0x147949297*/\n    {\n      v6 = v12; /*0x147949299*/\n      v7 = v11[0]; /*0x1479492a1*/\n      if ( *(_BYTE *)(v5 + 760) == 1 ) /*0x1479492ad*/\n      {\n        sub_140A41B10(v5 + 200); /*0x1479492b6*/\n        *(_BYTE *)(v5 + 760) = 0; /*0x1479492bb*/\n      }\n      if ( v6 ) /*0x1479492c5*/\n      {\n        if ( *(_BYTE *)(v5 + 770) ) /*0x1479492c7*/\n        {\n          if ( *(_WORD *)(v5 + 768) == v7 ) /*0x1479492d8*/\n          {\n            *(_BYTE *)(v5 + 770) = 0; /*0x1479492da*/\n            if ( *(_BYTE *)(v5 + 1336) == 1 ) /*0x1479492e8*/\n            {\n              sub_140A41B10(v5 + 776); /*0x1479492f1*/\n              *(_BYTE *)(v5 + 1336) = 0; /*0x1479492f6*/\n            }\n          }\n        }\n      }\n    }\n    if ( v4 ) /*0x147949300*/\n    {\n      if ( !_InterlockedDecrement(v4 + 2) ) /*0x147949302*/\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v4)(v4); /*0x147949311*/\n        if ( !_InterlockedDecrement(v4 + 3) ) /*0x147949317*/\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v4 + 8LL))(v4); /*0x147949327*/\n      }\n    }\n  }\n  result = sub_147948F80(a1); /*0x147949331*/\n  if ( *(_BYTE *)(a1 + 2996) == 1 ) /*0x14794933e*/\n  {\n    *(_BYTE *)(a1 + 2996) = 0; /*0x147949340*/\n  }\n  else\n  {\n    v9 = result; /*0x14794934c*/\n    v10 = (_DWORD *)(a1 + 2992); /*0x14794934e*/\n    v19[0] = \"Connecting\"; /*0x14794935c*/\n    v19[1] = 10; /*0x147949363*/\n    v20[0] = \"onConnectingResultCanceled\"; /*0x147949375*/\n    v20[1] = 26; /*0x14794937c*/\n    *(_QWORD *)&v22 = 0x100000002LL; /*0x147949391*/\n    v21[0] = &v22; /*0x14794939f*/\n    v21[1] = (char *)&v22 + 8; /*0x1479493ad*/\n    sub_1420E8900(v10, v21, v20, v19); /*0x1479493cc*/\n    *v10 = 0; /*0x1479493d2*/\n    v22 = 0; /*0x1479493db*/\n    v23 = 0; /*0x1479493e2*/\n    v24 = 15; /*0x1479493ed*/\n    v13 = 0; /*0x1479493f8*/\n    v14 = 0; /*0x1479493ff*/\n    v15 = 15; /*0x14794940a*/\n    v16 = 0; /*0x147949415*/\n    v17 = 0; /*0x14794941c*/\n    v18 = 15; /*0x147949427*/\n    result = sub_1420E6F40((_DWORD)v10, 5, 14, v9, 0, (__int64)&v16, (__int64)&v13, (__int64)&v22); /*0x147949465*/\n  }\n  if ( v12 == 1 ) /*0x147949472*/\n    return sub_140AC1670(v11); /*0x147949478*/\n  return result; /*0x14794947e*/\n}",
    "refs": [
      {
        "addr": "0x142114a90",
        "name": "sub_142114A90"
      },
      {
        "addr": "0x140a41b10",
        "name": "sub_140A41B10"
      },
      {
        "addr": "0x147948f80",
        "name": "sub_147948F80"
      },
      {
        "addr": "0x1508a6a6b",
        "name": "aKconnecting",
        "string": "kConnecting"
      },
      {
        "addr": "0x1508fe0df",
        "name": "aOnconnectingre",
        "string": "onConnectingResultCanceled"
      },
      {
        "addr": "0x1420e8900",
        "name": "sub_1420E8900"
      },
      {
        "addr": "0x1420e6f40",
        "name": "sub_1420E6F40"
      },
      {
        "addr": "0x140ac1670",
        "name": "sub_140AC1670"
      }
    ]
  },
  "assembly": {
    "addr": "0x1479491C0",
    "asm": {
      "name": "sub_1479491C0",
      "start_ea": "0x1479491c0",
      "segment": ".text",
      "lines": [
        {
          "addr": "1479491c0",
          "instruction": "push rbp",
          "label": "sub_1479491C0"
        },
        {
          "addr": "1479491c1",
          "instruction": "push r15"
        },
        {
          "addr": "1479491c3",
          "instruction": "push r14"
        },
        {
          "addr": "1479491c5",
          "instruction": "push rsi"
        },
        {
          "addr": "1479491c6",
          "instruction": "push rdi"
        },
        {
          "addr": "1479491c7",
          "instruction": "push rbx"
        },
        {
          "addr": "1479491c8",
          "instruction": "sub rsp, 2C8h"
        },
        {
          "addr": "1479491cf",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "1479491d7",
          "instruction": "mov [rbp+270h+var_30], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "1479491e2",
          "instruction": "mov rsi, rcx"
        },
        {
          "addr": "1479491e5",
          "instruction": "mov byte ptr [rcx+707h], 1"
        },
        {
          "addr": "1479491ec",
          "instruction": "mov rcx, [rcx+1D0h]"
        },
        {
          "addr": "1479491f3",
          "instruction": "mov rax, [rcx+40h]"
        },
        {
          "addr": "1479491f7",
          "instruction": "add rcx, 40h ; '@'"
        },
        {
          "addr": "1479491fb",
          "instruction": "mov rax, [rax+20h]"
        },
        {
          "addr": "1479491ff",
          "instruction": "xor edx, edx"
        },
        {
          "addr": "147949201",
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
          "addr": "147949207",
          "instruction": "mov [rbp+270h+var_C8], 0"
        },
        {
          "addr": "14794920e",
          "instruction": "cmp byte ptr [rsi+0DA0h], 1"
        },
        {
          "addr": "147949215",
          "instruction": "jnz short loc_14794922F",
          "refs": [
            {
              "addr": "0x14794922f",
              "name": "loc_14794922F"
            }
          ]
        },
        {
          "addr": "147949217",
          "instruction": "lea rdx, [rsi+0BB8h]"
        },
        {
          "addr": "14794921e",
          "instruction": "lea rcx, [rbp+270h+var_2B0]",
          "label": "loc_14794921E"
        },
        {
          "addr": "147949222",
          "instruction": "call sub_142114A90",
          "refs": [
            {
              "addr": "0x142114a90",
              "name": "sub_142114A90"
            }
          ]
        },
        {
          "addr": "147949227",
          "instruction": "nop"
        },
        {
          "addr": "147949228",
          "instruction": "mov [rbp+270h+var_C8], 1"
        },
        {
          "addr": "14794922f",
          "instruction": "mov rax, [rsi]",
          "label": "loc_14794922F"
        },
        {
          "addr": "147949232",
          "instruction": "mov rax, [rax+440h]"
        },
        {
          "addr": "147949239",
          "instruction": "mov rcx, rsi",
          "label": "loc_147949239"
        },
        {
          "addr": "14794923c",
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
          "addr": "147949242",
          "instruction": "nop"
        },
        {
          "addr": "147949243",
          "instruction": "test al, al"
        },
        {
          "addr": "147949245",
          "instruction": "jz loc_14794932E",
          "refs": [
            {
              "addr": "0x14794932e",
              "name": "loc_14794932E"
            }
          ]
        },
        {
          "addr": "14794924b",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "14794924e",
          "instruction": "mov rax, [rax+1E0h]"
        },
        {
          "addr": "147949255",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "147949258",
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
          "addr": "14794925e",
          "instruction": "nop"
        },
        {
          "addr": "14794925f",
          "instruction": "test al, al"
        },
        {
          "addr": "147949261",
          "instruction": "jz loc_14794932E",
          "refs": [
            {
              "addr": "0x14794932e",
              "name": "loc_14794932E"
            }
          ]
        },
        {
          "addr": "147949267",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "14794926a",
          "instruction": "mov rax, [rax+1D8h]"
        },
        {
          "addr": "147949271",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "147949274",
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
          "addr": "14794927a",
          "instruction": "nop"
        },
        {
          "addr": "14794927b",
          "instruction": "mov rcx, [rax+70h]",
          "label": "loc_14794927B"
        },
        {
          "addr": "14794927f",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "147949282",
          "instruction": "jz short loc_14794928E",
          "refs": [
            {
              "addr": "0x14794928e",
              "name": "loc_14794928E"
            }
          ]
        },
        {
          "addr": "147949284",
          "instruction": "lock inc dword ptr [rcx+8]"
        },
        {
          "addr": "147949288",
          "instruction": "mov rdi, [rax+70h]"
        },
        {
          "addr": "14794928c",
          "instruction": "jmp short loc_147949290",
          "refs": [
            {
              "addr": "0x147949290",
              "name": "loc_147949290"
            }
          ]
        },
        {
          "addr": "14794928e",
          "instruction": "xor edi, edi",
          "label": "loc_14794928E"
        },
        {
          "addr": "147949290",
          "instruction": "mov rbx, [rax+68h]",
          "label": "loc_147949290"
        },
        {
          "addr": "147949294",
          "instruction": "test rbx, rbx"
        },
        {
          "addr": "147949297",
          "instruction": "jz short loc_1479492FD",
          "refs": [
            {
              "addr": "0x1479492fd",
              "name": "loc_1479492FD"
            }
          ]
        },
        {
          "addr": "147949299",
          "instruction": "movzx r15d, [rbp+270h+var_C8]"
        },
        {
          "addr": "1479492a1",
          "instruction": "movzx r14d, [rbp+270h+var_2B0]"
        },
        {
          "addr": "1479492a6",
          "instruction": "cmp byte ptr [rbx+2F8h], 1"
        },
        {
          "addr": "1479492ad",
          "instruction": "jnz short loc_1479492C2",
          "refs": [
            {
              "addr": "0x1479492c2",
              "name": "loc_1479492C2"
            }
          ]
        },
        {
          "addr": "1479492af",
          "instruction": "lea rcx, [rbx+0C8h]"
        },
        {
          "addr": "1479492b6",
          "instruction": "call sub_140A41B10",
          "refs": [
            {
              "addr": "0x140a41b10",
              "name": "sub_140A41B10"
            }
          ]
        },
        {
          "addr": "1479492bb",
          "instruction": "mov byte ptr [rbx+2F8h], 0"
        },
        {
          "addr": "1479492c2",
          "instruction": "test r15b, r15b",
          "label": "loc_1479492C2"
        },
        {
          "addr": "1479492c5",
          "instruction": "jz short loc_1479492FD",
          "refs": [
            {
              "addr": "0x1479492fd",
              "name": "loc_1479492FD"
            }
          ]
        },
        {
          "addr": "1479492c7",
          "instruction": "cmp byte ptr [rbx+302h], 0"
        },
        {
          "addr": "1479492ce",
          "instruction": "jz short loc_1479492FD",
          "refs": [
            {
              "addr": "0x1479492fd",
              "name": "loc_1479492FD"
            }
          ]
        },
        {
          "addr": "1479492d0",
          "instruction": "cmp [rbx+300h], r14w"
        },
        {
          "addr": "1479492d8",
          "instruction": "jnz short loc_1479492FD",
          "refs": [
            {
              "addr": "0x1479492fd",
              "name": "loc_1479492FD"
            }
          ]
        },
        {
          "addr": "1479492da",
          "instruction": "mov byte ptr [rbx+302h], 0"
        },
        {
          "addr": "1479492e1",
          "instruction": "cmp byte ptr [rbx+538h], 1"
        },
        {
          "addr": "1479492e8",
          "instruction": "jnz short loc_1479492FD",
          "refs": [
            {
              "addr": "0x1479492fd",
              "name": "loc_1479492FD"
            }
          ]
        },
        {
          "addr": "1479492ea",
          "instruction": "lea rcx, [rbx+308h]"
        },
        {
          "addr": "1479492f1",
          "instruction": "call sub_140A41B10",
          "refs": [
            {
              "addr": "0x140a41b10",
              "name": "sub_140A41B10"
            }
          ]
        },
        {
          "addr": "1479492f6",
          "instruction": "mov byte ptr [rbx+538h], 0"
        },
        {
          "addr": "1479492fd",
          "instruction": "test rdi, rdi",
          "label": "loc_1479492FD"
        },
        {
          "addr": "147949300",
          "instruction": "jz short loc_14794932E",
          "refs": [
            {
              "addr": "0x14794932e",
              "name": "loc_14794932E"
            }
          ]
        },
        {
          "addr": "147949302",
          "instruction": "lock dec dword ptr [rdi+8]"
        },
        {
          "addr": "147949306",
          "instruction": "jnz short loc_14794932E",
          "refs": [
            {
              "addr": "0x14794932e",
              "name": "loc_14794932E"
            }
          ]
        },
        {
          "addr": "147949308",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "14794930b",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "14794930e",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "147949311",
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
          "addr": "147949317",
          "instruction": "lock dec dword ptr [rdi+0Ch]"
        },
        {
          "addr": "14794931b",
          "instruction": "jnz short loc_14794932E",
          "refs": [
            {
              "addr": "0x14794932e",
              "name": "loc_14794932E"
            }
          ]
        },
        {
          "addr": "14794931d",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "147949320",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "147949324",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "147949327",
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
          "addr": "14794932d",
          "instruction": "nop"
        },
        {
          "addr": "14794932e",
          "instruction": "mov rcx, rsi",
          "label": "loc_14794932E"
        },
        {
          "addr": "147949331",
          "instruction": "call sub_147948F80",
          "refs": [
            {
              "addr": "0x147948f80",
              "name": "sub_147948F80"
            }
          ]
        },
        {
          "addr": "147949336",
          "instruction": "nop"
        },
        {
          "addr": "147949337",
          "instruction": "cmp byte ptr [rsi+0BB4h], 1"
        },
        {
          "addr": "14794933e",
          "instruction": "jnz short loc_14794934C",
          "refs": [
            {
              "addr": "0x14794934c",
              "name": "loc_14794934C"
            }
          ]
        },
        {
          "addr": "147949340",
          "instruction": "mov byte ptr [rsi+0BB4h], 0"
        },
        {
          "addr": "147949347",
          "instruction": "jmp loc_14794946B",
          "refs": [
            {
              "addr": "0x14794946b",
              "name": "loc_14794946B"
            }
          ]
        },
        {
          "addr": "14794934c",
          "instruction": "mov bl, al",
          "label": "loc_14794934C"
        },
        {
          "addr": "14794934e",
          "instruction": "add rsi, 0BB0h"
        },
        {
          "addr": "147949355",
          "instruction": "lea rax, aKconnecting+1; \"Connecting\""
        },
        {
          "addr": "14794935c",
          "instruction": "mov [rbp+270h+var_80], rax"
        },
        {
          "addr": "147949363",
          "instruction": "mov [rbp+270h+var_78], 0Ah"
        },
        {
          "addr": "14794936e",
          "instruction": "lea rax, aOnconnectingre; \"onConnectingResultCanceled\"",
          "refs": [
            {
              "addr": "0x1508fe0df",
              "name": "aOnconnectingre",
              "string": "onConnectingResultCanceled"
            }
          ]
        },
        {
          "addr": "147949375",
          "instruction": "mov [rbp+270h+var_70], rax"
        },
        {
          "addr": "14794937c",
          "instruction": "mov [rbp+270h+var_68], 1Ah"
        },
        {
          "addr": "147949387",
          "instruction": "mov rax, 100000002h"
        },
        {
          "addr": "147949391",
          "instruction": "mov qword ptr [rbp+270h+var_50], rax"
        },
        {
          "addr": "147949398",
          "instruction": "lea rdi, [rbp+270h+var_50]"
        },
        {
          "addr": "14794939f",
          "instruction": "mov [rbp+270h+var_60], rdi"
        },
        {
          "addr": "1479493a6",
          "instruction": "lea rax, [rbp+270h+var_50+8]"
        },
        {
          "addr": "1479493ad",
          "instruction": "mov [rbp+270h+var_58], rax"
        },
        {
          "addr": "1479493b4",
          "instruction": "lea rdx, [rbp+270h+var_60]"
        },
        {
          "addr": "1479493bb",
          "instruction": "lea r8, [rbp+270h+var_70]"
        },
        {
          "addr": "1479493c2",
          "instruction": "lea r9, [rbp+270h+var_80]"
        },
        {
          "addr": "1479493c9",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "1479493cc",
          "instruction": "call sub_1420E8900",
          "refs": [
            {
              "addr": "0x1420e8900",
              "name": "sub_1420E8900"
            }
          ]
        },
        {
          "addr": "1479493d1",
          "instruction": "nop"
        },
        {
          "addr": "1479493d2",
          "instruction": "mov dword ptr [rsi], 0"
        },
        {
          "addr": "1479493d8",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "1479493db",
          "instruction": "movaps [rbp+270h+var_50], xmm0"
        },
        {
          "addr": "1479493e2",
          "instruction": "mov [rbp+270h+var_40], 0"
        },
        {
          "addr": "1479493ed",
          "instruction": "mov [rbp+270h+var_38], 0Fh"
        },
        {
          "addr": "1479493f8",
          "instruction": "movaps [rbp+270h+var_C0], xmm0"
        },
        {
          "addr": "1479493ff",
          "instruction": "mov [rbp+270h+var_B0], 0"
        },
        {
          "addr": "14794940a",
          "instruction": "mov [rbp+270h+var_A8], 0Fh"
        },
        {
          "addr": "147949415",
          "instruction": "movaps [rbp+270h+var_A0], xmm0"
        },
        {
          "addr": "14794941c",
          "instruction": "mov [rbp+270h+var_90], 0"
        },
        {
          "addr": "147949427",
          "instruction": "mov [rbp+270h+var_88], 0Fh"
        },
        {
          "addr": "147949432",
          "instruction": "mov [rsp+2F0h+var_2B8], rdi"
        },
        {
          "addr": "147949437",
          "instruction": "lea rax, [rbp+270h+var_C0]"
        },
        {
          "addr": "14794943e",
          "instruction": "mov [rsp+2F0h+var_2C0], rax"
        },
        {
          "addr": "147949443",
          "instruction": "lea rax, [rbp+270h+var_A0]"
        },
        {
          "addr": "14794944a",
          "instruction": "mov [rsp+2F0h+var_2C8], rax"
        },
        {
          "addr": "14794944f",
          "instruction": "mov [rsp+2F0h+var_2D0], 0"
        },
        {
          "addr": "147949454",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "147949457",
          "instruction": "mov edx, 5"
        },
        {
          "addr": "14794945c",
          "instruction": "mov r8d, 0Eh"
        },
        {
          "addr": "147949462",
          "instruction": "mov r9d, ebx"
        },
        {
          "addr": "147949465",
          "instruction": "call sub_1420E6F40",
          "refs": [
            {
              "addr": "0x1420e6f40",
              "name": "sub_1420E6F40"
            }
          ]
        },
        {
          "addr": "14794946a",
          "instruction": "nop"
        },
        {
          "addr": "14794946b",
          "instruction": "cmp [rbp+270h+var_C8], 1",
          "label": "loc_14794946B"
        },
        {
          "addr": "147949472",
          "instruction": "jnz short loc_14794947E",
          "refs": [
            {
              "addr": "0x14794947e",
              "name": "loc_14794947E"
            }
          ]
        },
        {
          "addr": "147949474",
          "instruction": "lea rcx, [rbp+270h+var_2B0]"
        },
        {
          "addr": "147949478",
          "instruction": "call sub_140AC1670",
          "refs": [
            {
              "addr": "0x140ac1670",
              "name": "sub_140AC1670"
            }
          ]
        },
        {
          "addr": "14794947d",
          "instruction": "nop"
        },
        {
          "addr": "14794947e",
          "instruction": "add rsp, 2C8h",
          "label": "loc_14794947E"
        },
        {
          "addr": "147949485",
          "instruction": "pop rbx"
        },
        {
          "addr": "147949486",
          "instruction": "pop rdi"
        },
        {
          "addr": "147949487",
          "instruction": "pop rsi"
        },
        {
          "addr": "147949488",
          "instruction": "pop r14"
        },
        {
          "addr": "14794948a",
          "instruction": "pop r15"
        },
        {
          "addr": "14794948c",
          "instruction": "pop rbp"
        },
        {
          "addr": "14794948d",
          "instruction": "retn"
        },
        {
          "addr": "147949490",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_147949490"
        },
        {
          "addr": "147949495",
          "instruction": "push rbp"
        },
        {
          "addr": "147949496",
          "instruction": "push r15"
        },
        {
          "addr": "147949498",
          "instruction": "push r14"
        },
        {
          "addr": "14794949a",
          "instruction": "push rsi"
        },
        {
          "addr": "14794949b",
          "instruction": "push rdi"
        },
        {
          "addr": "14794949c",
          "instruction": "push rbx"
        },
        {
          "addr": "14794949d",
          "instruction": "sub rsp, 48h"
        },
        {
          "addr": "1479494a1",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "1479494a8",
          "instruction": "cmp [rbp+270h+var_C8], 1"
        },
        {
          "addr": "1479494af",
          "instruction": "jnz short loc_1479494BB",
          "refs": [
            {
              "addr": "0x1479494bb",
              "name": "loc_1479494BB"
            }
          ]
        },
        {
          "addr": "1479494b1",
          "instruction": "lea rcx, [rbp+270h+var_2B0]"
        },
        {
          "addr": "1479494b5",
          "instruction": "call sub_140AC1670",
          "refs": [
            {
              "addr": "0x140ac1670",
              "name": "sub_140AC1670"
            }
          ]
        },
        {
          "addr": "1479494ba",
          "instruction": "nop"
        },
        {
          "addr": "1479494bb",
          "instruction": "add rsp, 48h",
          "label": "loc_1479494BB"
        },
        {
          "addr": "1479494bf",
          "instruction": "pop rbx"
        },
        {
          "addr": "1479494c0",
          "instruction": "pop rdi"
        },
        {
          "addr": "1479494c1",
          "instruction": "pop rsi"
        },
        {
          "addr": "1479494c2",
          "instruction": "pop r14"
        },
        {
          "addr": "1479494c4",
          "instruction": "pop r15"
        },
        {
          "addr": "1479494c6",
          "instruction": "pop rbp"
        },
        {
          "addr": "1479494c7",
          "instruction": "retn"
        },
        {
          "addr": "1479494d0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_1479494D0"
        },
        {
          "addr": "1479494d5",
          "instruction": "push rbp"
        },
        {
          "addr": "1479494d6",
          "instruction": "push r15"
        },
        {
          "addr": "1479494d8",
          "instruction": "push r14"
        },
        {
          "addr": "1479494da",
          "instruction": "push rsi"
        },
        {
          "addr": "1479494db",
          "instruction": "push rdi"
        },
        {
          "addr": "1479494dc",
          "instruction": "push rbx"
        },
        {
          "addr": "1479494dd",
          "instruction": "sub rsp, 48h"
        },
        {
          "addr": "1479494e1",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "1479494e8",
          "instruction": "cmp [rbp+270h+var_C8], 1"
        },
        {
          "addr": "1479494ef",
          "instruction": "jnz short loc_1479494FB",
          "refs": [
            {
              "addr": "0x1479494fb",
              "name": "loc_1479494FB"
            }
          ]
        },
        {
          "addr": "1479494f1",
          "instruction": "lea rcx, [rbp+270h+var_2B0]"
        },
        {
          "addr": "1479494f5",
          "instruction": "call sub_140AC1670",
          "refs": [
            {
              "addr": "0x140ac1670",
              "name": "sub_140AC1670"
            }
          ]
        },
        {
          "addr": "1479494fa",
          "instruction": "nop"
        },
        {
          "addr": "1479494fb",
          "instruction": "add rsp, 48h",
          "label": "loc_1479494FB"
        },
        {
          "addr": "1479494ff",
          "instruction": "pop rbx"
        },
        {
          "addr": "147949500",
          "instruction": "pop rdi"
        },
        {
          "addr": "147949501",
          "instruction": "pop rsi"
        },
        {
          "addr": "147949502",
          "instruction": "pop r14"
        },
        {
          "addr": "147949504",
          "instruction": "pop r15"
        },
        {
          "addr": "147949506",
          "instruction": "pop rbp"
        },
        {
          "addr": "147949507",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "var_2D0",
          "offset": "0x20",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_2C8",
          "offset": "0x28",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_2C0",
          "offset": "0x30",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_2B8",
          "offset": "0x38",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_2B0",
          "offset": "0x40",
          "size": "0x2",
          "type": "_WORD"
        },
        {
          "name": "var_C8",
          "offset": "0x228",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_C0",
          "offset": "0x230",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_B0",
          "offset": "0x240",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A8",
          "offset": "0x248",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A0",
          "offset": "0x250",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_90",
          "offset": "0x260",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_88",
          "offset": "0x268",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_80",
          "offset": "0x270",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_78",
          "offset": "0x278",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_70",
          "offset": "0x280",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0x288",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0x290",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_58",
          "offset": "0x298",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x2a0",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_40",
          "offset": "0x2b0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_38",
          "offset": "0x2b8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_30",
          "offset": "0x2c0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x2f0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x2f8",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x308",
          "size": "0x8",
          "type": "_QWORD"
        }
      ],
      "return_type": "__int64",
      "arguments": [
        {
          "name": "arg0",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 195,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "xrefs": {
    "result": [
      {
        "target": "0x1479491C0",
        "resolved_addr": "0x1479491c0",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1505b31d0",
            "from": "0x1505b31d0",
            "to": "0x1479491c0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c3d490",
            "from": "0x150c3d490",
            "to": "0x1479491c0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x151fe773c",
            "from": "0x151fe773c",
            "to": "0x1479491c0",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x1541f25e0",
            "from": "0x1541f25e0",
            "to": "0x1479491c0",
            "type": "data",
            "fn": null
          }
        ],
        "next_offset": null,
        "total": 4,
        "error": null
      }
    ]
  }
}
```
