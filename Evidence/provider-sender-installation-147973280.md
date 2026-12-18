# Provider member +0x200 installation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

ROLE CORRECTION: the filename records an exploratory hypothesis. The captured body processes observer/state inputs using a secondary-interface adjustment of `-0x90`; its `+0x200` reference is not an installation into primary provider member `+0x200`. No sender installation is established by this capture.

```json
{
  "pseudocode": {
    "addr": "0x147973280",
    "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_147973280(__int64 a1, __int64 a2)\n{\n  __int64 v4; // rdx\n  volatile signed __int32 *v5; // rcx\n  __int64 v6; // rsi\n  __int64 result; // rax\n  volatile signed __int32 *v8; // rsi\n  __int128 *i; // r14\n  __int128 *v10; // r15\n  __int64 v11; // rcx\n  signed __int32 v12; // eax\n  signed __int32 v13; // ett\n  __int64 v14; // rcx\n  volatile signed __int32 *v15; // rbx\n  __int128 v16; // [rsp+68h] [rbp-60h] BYREF\n  __int128 v17; // [rsp+78h] [rbp-50h]\n  _BYTE v18[512]; // [rsp+88h] [rbp-40h] BYREF\n  char v19; // [rsp+288h] [rbp+1C0h]\n  __int64 v20; // [rsp+290h] [rbp+1C8h] BYREF\n  __int128 v21; // [rsp+298h] [rbp+1D0h] BYREF\n  __int64 v22; // [rsp+2B0h] [rbp+1E8h]\n\n  v22 = -2; /*0x14797329e*/\n  sub_1416DE670(&v16, a1 + 488); /*0x1479732ba*/\n  if ( BYTE8(v17) ) /*0x1479732c3*/\n  {\n    LOBYTE(v4) = 1; /*0x1479732c9*/\n    if ( a2 == sub_14339E570(&v16, v4) ) /*0x1479732d3*/\n    {\n      v5 = *(volatile signed __int32 **)(a1 + 496); /*0x1479732d8*/\n      *(_OWORD *)(a1 + 488) = 0; /*0x1479732df*/\n      if ( v5 && !_InterlockedDecrement(v5 + 3) ) /*0x1479732eb*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v5 + 8LL))(v5); /*0x1479732f8*/\n      *(_DWORD *)(a1 + 504) = -1; /*0x1479732fe*/\n    }\n  }\n  v6 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)(a1 - 144) + 104LL))(a1 - 144); /*0x147973327*/\n  v19 = 0; /*0x14797332a*/\n  v16 = 0; /*0x147973334*/\n  v17 = 0; /*0x147973338*/\n  if ( (unsigned __int8)sub_141049CF0(&v16, a1 + 512) ) /*0x147973343*/\n  {\n    if ( (_QWORD)v16 ) /*0x147973354*/\n    {\n      *(_QWORD *)&v21 = v6; /*0x14797335a*/\n      (*(void (__fastcall **)(__int64, __int128 *))(*(_QWORD *)(v16 + 64) + 16LL))(v16 + 64, &v21); /*0x147973374*/\n    }\n    else\n    {\n      v10 = *((__int128 **)&v17 + 1); /*0x1479733e5*/\n      for ( i = (__int128 *)v17; i != v10; ++i ) /*0x1479733ec*/\n      {\n        v21 = 0; /*0x14797340d*/\n        v11 = *((_QWORD *)i + 1); /*0x147973414*/\n        if ( v11 ) /*0x14797341b*/\n        {\n          v12 = *(_DWORD *)(v11 + 8); /*0x14797341d*/\n          while ( v12 ) /*0x147973422*/\n          {\n            v13 = v12; /*0x147973427*/\n            v12 = _InterlockedCompareExchange((volatile signed __int32 *)(v11 + 8), v12 + 1, v12); /*0x147973427*/\n            if ( v13 == v12 ) /*0x14797342c*/\n            {\n              v21 = *i; /*0x147973435*/\n              v14 = v21; /*0x147973432*/\n              if ( !(_QWORD)v21 ) /*0x14797343f*/\n                goto LABEL_26; /*0x14797343f*/\n              goto LABEL_25; /*0x14797343f*/\n            }\n          }\n          v14 = v21; /*0x147973450*/\n          if ( !(_QWORD)v21 ) /*0x14797345a*/\n            goto LABEL_26; /*0x14797345a*/\nLABEL_25:\n          v20 = v6; /*0x14797345c*/\n          (*(void (__fastcall **)(__int64, __int64 *))(*(_QWORD *)(v14 + 64) + 16LL))(v14 + 64, &v20); /*0x147973472*/\nLABEL_26:\n          v15 = *((volatile signed __int32 **)&v21 + 1); /*0x147973479*/\n          if ( *((_QWORD *)&v21 + 1) ) /*0x147973483*/\n          {\n            if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v21 + 1) + 8LL)) ) /*0x147973489*/\n            {\n              (**(void (__fastcall ***)(volatile signed __int32 *))v15)(v15); /*0x14797349c*/\n              if ( !_InterlockedDecrement(v15 + 3) ) /*0x1479734a2*/\n                (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v15 + 8LL))(v15); /*0x1479734b6*/\n            }\n          }\n        }\n      }\n    }\n  }\n  result = sub_1408EAB90(v19 + 1LL, &v21, v18); /*0x147973391*/\n  v8 = *((volatile signed __int32 **)&v16 + 1); /*0x147973396*/\n  if ( *((_QWORD *)&v16 + 1) && !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v16 + 1) + 8LL)) ) /*0x14797339f*/\n  {\n    result = (**(__int64 (__fastcall ***)(volatile signed __int32 *))v8)(v8); /*0x1479733ae*/\n    if ( !_InterlockedDecrement(v8 + 3) ) /*0x1479733b4*/\n      return (*(__int64 (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v8 + 8LL))(v8); /*0x1479733c4*/\n  }\n  return result; /*0x1479733ca*/\n}",
    "refs": [
      {
        "addr": "0x1416de670",
        "name": "sub_1416DE670"
      },
      {
        "addr": "0x14339e570",
        "name": "sub_14339E570"
      },
      {
        "addr": "0x141049cf0",
        "name": "sub_141049CF0"
      },
      {
        "addr": "0x1408eab90",
        "name": "sub_1408EAB90"
      }
    ]
  },
  "assembly": {
    "addr": "0x147973280",
    "asm": {
      "name": "sub_147973280",
      "start_ea": "0x147973280",
      "segment": ".text",
      "lines": [
        {
          "addr": "147973280",
          "instruction": "push rbp",
          "label": "sub_147973280"
        },
        {
          "addr": "147973281",
          "instruction": "push r15"
        },
        {
          "addr": "147973283",
          "instruction": "push r14"
        },
        {
          "addr": "147973285",
          "instruction": "push rsi"
        },
        {
          "addr": "147973286",
          "instruction": "push rdi"
        },
        {
          "addr": "147973287",
          "instruction": "push rbx"
        },
        {
          "addr": "147973288",
          "instruction": "sub rsp, 288h"
        },
        {
          "addr": "14797328f",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "147973297",
          "instruction": "movaps [rbp+230h+var_40], xmm6"
        },
        {
          "addr": "14797329e",
          "instruction": "mov [rbp+230h+var_48], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "1479732a9",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "1479732ac",
          "instruction": "mov rdi, rcx"
        },
        {
          "addr": "1479732af",
          "instruction": "lea rdx, [rcx+1E8h]"
        },
        {
          "addr": "1479732b6",
          "instruction": "lea rcx, [rbp+230h+var_290]"
        },
        {
          "addr": "1479732ba",
          "instruction": "call sub_1416DE670",
          "refs": [
            {
              "addr": "0x1416de670",
              "name": "sub_1416DE670"
            }
          ]
        },
        {
          "addr": "1479732bf",
          "instruction": "cmp byte ptr [rbp+230h+var_280+8], 0"
        },
        {
          "addr": "1479732c3",
          "instruction": "jz short loc_147973308",
          "refs": [
            {
              "addr": "0x147973308",
              "name": "loc_147973308"
            }
          ]
        },
        {
          "addr": "1479732c5",
          "instruction": "lea rcx, [rbp+230h+var_290]"
        },
        {
          "addr": "1479732c9",
          "instruction": "mov dl, 1"
        },
        {
          "addr": "1479732cb",
          "instruction": "call sub_14339E570",
          "refs": [
            {
              "addr": "0x14339e570",
              "name": "sub_14339E570"
            }
          ]
        },
        {
          "addr": "1479732d0",
          "instruction": "cmp rsi, rax"
        },
        {
          "addr": "1479732d3",
          "instruction": "jnz short loc_147973308",
          "refs": [
            {
              "addr": "0x147973308",
              "name": "loc_147973308"
            }
          ]
        },
        {
          "addr": "1479732d5",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "1479732d8",
          "instruction": "mov rcx, [rdi+1F0h]"
        },
        {
          "addr": "1479732df",
          "instruction": "movups xmmword ptr [rdi+1E8h], xmm0"
        },
        {
          "addr": "1479732e6",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "1479732e9",
          "instruction": "jz short loc_1479732FE",
          "refs": [
            {
              "addr": "0x1479732fe",
              "name": "loc_1479732FE"
            }
          ]
        },
        {
          "addr": "1479732eb",
          "instruction": "lock dec dword ptr [rcx+0Ch]"
        },
        {
          "addr": "1479732ef",
          "instruction": "jnz short loc_1479732FE",
          "refs": [
            {
              "addr": "0x1479732fe",
              "name": "loc_1479732FE"
            }
          ]
        },
        {
          "addr": "1479732f1",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "1479732f4",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "1479732f8",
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
          "addr": "1479732fe",
          "instruction": "mov dword ptr [rdi+1F8h], 0FFFFFFFFh",
          "label": "loc_1479732FE"
        },
        {
          "addr": "147973308",
          "instruction": "lea rcx, [rdi-90h]",
          "label": "loc_147973308"
        },
        {
          "addr": "14797330f",
          "instruction": "mov rax, [rdi-90h]"
        },
        {
          "addr": "147973316",
          "instruction": "add rdi, 200h"
        },
        {
          "addr": "14797331d",
          "instruction": "mov rax, [rax+68h]"
        },
        {
          "addr": "147973321",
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
          "addr": "147973327",
          "instruction": "mov rsi, rax"
        },
        {
          "addr": "14797332a",
          "instruction": "mov [rbp+230h+var_70], 0"
        },
        {
          "addr": "147973331",
          "instruction": "xorps xmm0, xmm0"
        },
        {
          "addr": "147973334",
          "instruction": "movaps [rbp+230h+var_290], xmm0"
        },
        {
          "addr": "147973338",
          "instruction": "movaps [rbp+230h+var_280], xmm0"
        },
        {
          "addr": "14797333c",
          "instruction": "lea rcx, [rbp+230h+var_290]",
          "label": "loc_14797333C"
        },
        {
          "addr": "147973340",
          "instruction": "mov rdx, rdi"
        },
        {
          "addr": "147973343",
          "instruction": "call sub_141049CF0",
          "refs": [
            {
              "addr": "0x141049cf0",
              "name": "sub_141049CF0"
            }
          ]
        },
        {
          "addr": "147973348",
          "instruction": "nop"
        },
        {
          "addr": "147973349",
          "instruction": "test al, al"
        },
        {
          "addr": "14797334b",
          "instruction": "jz short loc_14797337B",
          "refs": [
            {
              "addr": "0x14797337b",
              "name": "loc_14797337B"
            }
          ]
        },
        {
          "addr": "14797334d",
          "instruction": "mov rcx, qword ptr [rbp+230h+var_290]"
        },
        {
          "addr": "147973351",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "147973354",
          "instruction": "jz loc_1479733E1",
          "refs": [
            {
              "addr": "0x1479733e1",
              "name": "loc_1479733E1"
            }
          ]
        },
        {
          "addr": "14797335a",
          "instruction": "mov qword ptr [rbp+230h+var_60], rsi"
        },
        {
          "addr": "147973361",
          "instruction": "mov rax, [rcx+40h]"
        },
        {
          "addr": "147973365",
          "instruction": "add rcx, 40h ; '@'"
        },
        {
          "addr": "147973369",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "14797336d",
          "instruction": "lea rdx, [rbp+230h+var_60]"
        },
        {
          "addr": "147973374",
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
          "addr": "14797337a",
          "instruction": "nop"
        },
        {
          "addr": "14797337b",
          "instruction": "lea r8, [rbp+230h+var_270]",
          "label": "loc_14797337B"
        },
        {
          "addr": "14797337f",
          "instruction": "movsx rcx, [rbp+230h+var_70]"
        },
        {
          "addr": "147973387",
          "instruction": "inc rcx"
        },
        {
          "addr": "14797338a",
          "instruction": "lea rdx, [rbp+230h+var_60]"
        },
        {
          "addr": "147973391",
          "instruction": "call sub_1408EAB90",
          "refs": [
            {
              "addr": "0x1408eab90",
              "name": "sub_1408EAB90"
            }
          ]
        },
        {
          "addr": "147973396",
          "instruction": "mov rsi, qword ptr [rbp+230h+var_290+8]"
        },
        {
          "addr": "14797339a",
          "instruction": "test rsi, rsi"
        },
        {
          "addr": "14797339d",
          "instruction": "jz short loc_1479733CA",
          "refs": [
            {
              "addr": "0x1479733ca",
              "name": "loc_1479733CA"
            }
          ]
        },
        {
          "addr": "14797339f",
          "instruction": "lock dec dword ptr [rsi+8]"
        },
        {
          "addr": "1479733a3",
          "instruction": "jnz short loc_1479733CA",
          "refs": [
            {
              "addr": "0x1479733ca",
              "name": "loc_1479733CA"
            }
          ]
        },
        {
          "addr": "1479733a5",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "1479733a8",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "1479733ab",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "1479733ae",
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
          "addr": "1479733b4",
          "instruction": "lock dec dword ptr [rsi+0Ch]"
        },
        {
          "addr": "1479733b8",
          "instruction": "jnz short loc_1479733CA",
          "refs": [
            {
              "addr": "0x1479733ca",
              "name": "loc_1479733CA"
            }
          ]
        },
        {
          "addr": "1479733ba",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "1479733bd",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "1479733c1",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "1479733c4",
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
          "addr": "1479733ca",
          "instruction": "movaps xmm6, [rbp+230h+var_40]",
          "label": "loc_1479733CA"
        },
        {
          "addr": "1479733d1",
          "instruction": "add rsp, 288h"
        },
        {
          "addr": "1479733d8",
          "instruction": "pop rbx"
        },
        {
          "addr": "1479733d9",
          "instruction": "pop rdi"
        },
        {
          "addr": "1479733da",
          "instruction": "pop rsi"
        },
        {
          "addr": "1479733db",
          "instruction": "pop r14"
        },
        {
          "addr": "1479733dd",
          "instruction": "pop r15"
        },
        {
          "addr": "1479733df",
          "instruction": "pop rbp"
        },
        {
          "addr": "1479733e0",
          "instruction": "retn"
        },
        {
          "addr": "1479733e1",
          "instruction": "mov r14, qword ptr [rbp+230h+var_280]",
          "label": "loc_1479733E1"
        },
        {
          "addr": "1479733e5",
          "instruction": "mov r15, qword ptr [rbp+230h+var_280+8]"
        },
        {
          "addr": "1479733e9",
          "instruction": "cmp r14, r15"
        },
        {
          "addr": "1479733ec",
          "instruction": "jz short loc_14797337B",
          "refs": [
            {
              "addr": "0x14797337b",
              "name": "loc_14797337B"
            }
          ]
        },
        {
          "addr": "1479733ee",
          "instruction": "xorps xmm6, xmm6"
        },
        {
          "addr": "1479733f1",
          "instruction": "lea rdi, [rbp+230h+var_68]"
        },
        {
          "addr": "1479733f8",
          "instruction": "jmp short loc_14797340D",
          "refs": [
            {
              "addr": "0x14797340d",
              "name": "loc_14797340D"
            }
          ]
        },
        {
          "addr": "147973400",
          "instruction": "add r14, 10h",
          "label": "loc_147973400"
        },
        {
          "addr": "147973404",
          "instruction": "cmp r14, r15"
        },
        {
          "addr": "147973407",
          "instruction": "jz loc_14797337B",
          "refs": [
            {
              "addr": "0x14797337b",
              "name": "loc_14797337B"
            }
          ]
        },
        {
          "addr": "14797340d",
          "instruction": "movaps [rbp+230h+var_60], xmm6",
          "label": "loc_14797340D"
        },
        {
          "addr": "147973414",
          "instruction": "mov rcx, [r14+8]"
        },
        {
          "addr": "147973418",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "14797341b",
          "instruction": "jz short loc_147973400",
          "refs": [
            {
              "addr": "0x147973400",
              "name": "loc_147973400"
            }
          ]
        },
        {
          "addr": "14797341d",
          "instruction": "mov eax, [rcx+8]"
        },
        {
          "addr": "147973420",
          "instruction": "test eax, eax",
          "label": "loc_147973420"
        },
        {
          "addr": "147973422",
          "instruction": "jz short loc_147973450",
          "refs": [
            {
              "addr": "0x147973450",
              "name": "loc_147973450"
            }
          ]
        },
        {
          "addr": "147973424",
          "instruction": "lea edx, [rax+1]"
        },
        {
          "addr": "147973427",
          "instruction": "lock cmpxchg [rcx+8], edx"
        },
        {
          "addr": "14797342c",
          "instruction": "jnz short loc_147973420",
          "refs": [
            {
              "addr": "0x147973420",
              "name": "loc_147973420"
            }
          ]
        },
        {
          "addr": "14797342e",
          "instruction": "movups xmm0, xmmword ptr [r14]"
        },
        {
          "addr": "147973432",
          "instruction": "mov rcx, [r14]"
        },
        {
          "addr": "147973435",
          "instruction": "movaps [rbp+230h+var_60], xmm0"
        },
        {
          "addr": "14797343c",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "14797343f",
          "instruction": "jnz short loc_14797345C",
          "refs": [
            {
              "addr": "0x14797345c",
              "name": "loc_14797345C"
            }
          ]
        },
        {
          "addr": "147973441",
          "instruction": "jmp short loc_147973479",
          "refs": [
            {
              "addr": "0x147973479",
              "name": "loc_147973479"
            }
          ]
        },
        {
          "addr": "147973450",
          "instruction": "mov rcx, qword ptr [rbp+230h+var_60]",
          "label": "loc_147973450"
        },
        {
          "addr": "147973457",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "14797345a",
          "instruction": "jz short loc_147973479",
          "refs": [
            {
              "addr": "0x147973479",
              "name": "loc_147973479"
            }
          ]
        },
        {
          "addr": "14797345c",
          "instruction": "mov [rbp+230h+var_68], rsi",
          "label": "loc_14797345C"
        },
        {
          "addr": "147973463",
          "instruction": "mov rax, [rcx+40h]"
        },
        {
          "addr": "147973467",
          "instruction": "add rcx, 40h ; '@'"
        },
        {
          "addr": "14797346b",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "14797346f",
          "instruction": "mov rdx, rdi",
          "label": "loc_14797346F"
        },
        {
          "addr": "147973472",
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
          "addr": "147973478",
          "instruction": "nop"
        },
        {
          "addr": "147973479",
          "instruction": "mov rbx, qword ptr [rbp+230h+var_60+8]",
          "label": "loc_147973479"
        },
        {
          "addr": "147973480",
          "instruction": "test rbx, rbx"
        },
        {
          "addr": "147973483",
          "instruction": "jz loc_147973400",
          "refs": [
            {
              "addr": "0x147973400",
              "name": "loc_147973400"
            }
          ]
        },
        {
          "addr": "147973489",
          "instruction": "lock dec dword ptr [rbx+8]"
        },
        {
          "addr": "14797348d",
          "instruction": "jnz loc_147973400",
          "refs": [
            {
              "addr": "0x147973400",
              "name": "loc_147973400"
            }
          ]
        },
        {
          "addr": "147973493",
          "instruction": "mov rax, [rbx]"
        },
        {
          "addr": "147973496",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "147973499",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "14797349c",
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
          "addr": "1479734a2",
          "instruction": "lock dec dword ptr [rbx+0Ch]"
        },
        {
          "addr": "1479734a6",
          "instruction": "jnz loc_147973400",
          "refs": [
            {
              "addr": "0x147973400",
              "name": "loc_147973400"
            }
          ]
        },
        {
          "addr": "1479734ac",
          "instruction": "mov rax, [rbx]"
        },
        {
          "addr": "1479734af",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "1479734b3",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "1479734b6",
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
          "addr": "1479734bc",
          "instruction": "jmp loc_147973400",
          "refs": [
            {
              "addr": "0x147973400",
              "name": "loc_147973400"
            }
          ]
        },
        {
          "addr": "1479734d0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_1479734D0"
        },
        {
          "addr": "1479734d5",
          "instruction": "push rbp"
        },
        {
          "addr": "1479734d6",
          "instruction": "push r15"
        },
        {
          "addr": "1479734d8",
          "instruction": "push r14"
        },
        {
          "addr": "1479734da",
          "instruction": "push rsi"
        },
        {
          "addr": "1479734db",
          "instruction": "push rdi"
        },
        {
          "addr": "1479734dc",
          "instruction": "push rbx"
        },
        {
          "addr": "1479734dd",
          "instruction": "sub rsp, 38h"
        },
        {
          "addr": "1479734e1",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "1479734e8",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "1479734ed",
          "instruction": "lea rcx, [rbp+230h+var_60]"
        },
        {
          "addr": "1479734f4",
          "instruction": "call sub_1408AF1B0",
          "refs": [
            {
              "addr": "0x1408af1b0",
              "name": "sub_1408AF1B0"
            }
          ]
        },
        {
          "addr": "1479734f9",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "1479734fe",
          "instruction": "add rsp, 38h"
        },
        {
          "addr": "147973502",
          "instruction": "pop rbx"
        },
        {
          "addr": "147973503",
          "instruction": "pop rdi"
        },
        {
          "addr": "147973504",
          "instruction": "pop rsi"
        },
        {
          "addr": "147973505",
          "instruction": "pop r14"
        },
        {
          "addr": "147973507",
          "instruction": "pop r15"
        },
        {
          "addr": "147973509",
          "instruction": "pop rbp"
        },
        {
          "addr": "14797350a",
          "instruction": "retn"
        },
        {
          "addr": "147973510",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_147973510"
        },
        {
          "addr": "147973515",
          "instruction": "push rbp"
        },
        {
          "addr": "147973516",
          "instruction": "push r15"
        },
        {
          "addr": "147973518",
          "instruction": "push r14"
        },
        {
          "addr": "14797351a",
          "instruction": "push rsi"
        },
        {
          "addr": "14797351b",
          "instruction": "push rdi"
        },
        {
          "addr": "14797351c",
          "instruction": "push rbx"
        },
        {
          "addr": "14797351d",
          "instruction": "sub rsp, 38h"
        },
        {
          "addr": "147973521",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "147973528",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "14797352d",
          "instruction": "lea rcx, [rbp+230h+var_290]"
        },
        {
          "addr": "147973531",
          "instruction": "call sub_1408EAB00",
          "refs": [
            {
              "addr": "0x1408eab00",
              "name": "sub_1408EAB00"
            }
          ]
        },
        {
          "addr": "147973536",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "14797353b",
          "instruction": "add rsp, 38h"
        },
        {
          "addr": "14797353f",
          "instruction": "pop rbx"
        },
        {
          "addr": "147973540",
          "instruction": "pop rdi"
        },
        {
          "addr": "147973541",
          "instruction": "pop rsi"
        },
        {
          "addr": "147973542",
          "instruction": "pop r14"
        },
        {
          "addr": "147973544",
          "instruction": "pop r15"
        },
        {
          "addr": "147973546",
          "instruction": "pop rbp"
        },
        {
          "addr": "147973547",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "var_290",
          "offset": "0x68",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_280",
          "offset": "0x78",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_270",
          "offset": "0x88",
          "size": "0x200",
          "type": "_BYTE[512]"
        },
        {
          "name": "var_70",
          "offset": "0x288",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_68",
          "offset": "0x290",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0x298",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_48",
          "offset": "0x2b0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_40",
          "offset": "0x2b8",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x2f8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x300",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x310",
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
        }
      ]
    },
    "instruction_count": 182,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "xrefs": {
    "result": [
      {
        "target": "0x147973280",
        "resolved_addr": "0x147973280",
        "direction": "to",
        "xref_type": "any",
        "data": [
          {
            "direction": "to",
            "addr": "0x1505b3e28",
            "from": "0x1505b3e28",
            "to": "0x147973280",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x150c3d98c",
            "from": "0x150c3d98c",
            "to": "0x147973280",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x151feed34",
            "from": "0x151feed34",
            "to": "0x147973280",
            "type": "data",
            "fn": null
          },
          {
            "direction": "to",
            "addr": "0x1541f45cc",
            "from": "0x1541f45cc",
            "to": "0x147973280",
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
