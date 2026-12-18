# Concrete output navigation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Serialization helper offset 0; network constructor offset 300.

```json
{
  "packetSerialization": {
    "addr": "0x14203DE70",
    "code": "// Hidden C++ exception states: #wind=2\n__int64 __fastcall sub_14203DE70(_QWORD *a1, __int64 a2, _QWORD *a3, __int64 a4)\n{\n  _QWORD *v7; // rbx\n  _BYTE *v8; // rax\n  __int64 v9; // rax\n  _QWORD *v10; // rcx\n  __int64 v11; // rcx\n  _QWORD *v12; // rcx\n  __int64 v13; // r14\n  char v14; // al\n  __int64 v15; // r9\n  volatile signed __int32 *v16; // rdi\n  __int64 *v17; // rdx\n  __int64 result; // rax\n  __int64 v19; // rcx\n  char v20[16]; // [rsp+30h] [rbp-50h] BYREF\n  __int64 (__fastcall **v21)(); // [rsp+40h] [rbp-40h] BYREF\n  __int128 v22; // [rsp+48h] [rbp-38h]\n  __int64 v23; // [rsp+58h] [rbp-28h]\n  unsigned __int64 v24; // [rsp+60h] [rbp-20h]\n  _QWORD *v25; // [rsp+68h] [rbp-18h]\n  __int64 v26; // [rsp+70h] [rbp-10h]\n  __int64 v27; // [rsp+78h] [rbp-8h]\n  char v28; // [rsp+80h] [rbp+0h]\n  _QWORD *v29; // [rsp+88h] [rbp+8h]\n  _QWORD v30[2]; // [rsp+90h] [rbp+10h] BYREF\n  __int64 v31; // [rsp+A0h] [rbp+20h] BYREF\n  __int64 v32; // [rsp+A8h] [rbp+28h] BYREF\n  volatile signed __int32 *v33; // [rsp+B0h] [rbp+30h]\n  __int64 v34; // [rsp+B8h] [rbp+38h]\n\n  v34 = -2; /*0x14203de85*/\n  v7 = a1 + 42; /*0x14203de96*/\n  a1[44] = 0; /*0x14203de9d*/\n  v8 = a1 + 42; /*0x14203deb0*/\n  if ( a1[45] >= 0x10u ) /*0x14203deb3*/\n    v8 = (_BYTE *)a1[42]; /*0x14203deb5*/\n  *v8 = 0; /*0x14203debc*/\n  v9 = a1[44]; /*0x14203debf*/\n  v10 = a1 + 42; /*0x14203dece*/\n  if ( a1[45] >= 0x10u ) /*0x14203ded1*/\n    v10 = (_QWORD *)a1[42]; /*0x14203ded3*/\n  v22 = 0; /*0x14203dedd*/\n  v23 = 0; /*0x14203dee1*/\n  v24 = 15; /*0x14203dee9*/\n  v25 = v10; /*0x14203def1*/\n  v26 = v9; /*0x14203def5*/\n  v27 = 0; /*0x14203def9*/\n  v28 = 0; /*0x14203df01*/\n  v21 = &off_15031CD20; /*0x14203df0c*/\n  v29 = v7; /*0x14203df10*/\n  v30[0] = off_150318C00; /*0x14203df1b*/\n  v30[1] = &v21; /*0x14203df23*/\n  v11 = *(_QWORD *)(a4 + 56); /*0x14203df27*/\n  if ( !v11 ) /*0x14203df2e*/\n  {\n    std::_Xbad_function_call(); /*0x14203e05d*/\n    goto LABEL_22; /*0x14203e05d*/\n  }\n  (*(void (__fastcall **)(__int64, _QWORD *))(*(_QWORD *)v11 + 16LL))(v11, v30); /*0x14203df3f*/\n  v12 = v7; /*0x14203df55*/\n  if ( a1[45] >= 0x10u ) /*0x14203df58*/\n    v12 = (_QWORD *)a1[42]; /*0x14203df5a*/\n  v13 = sub_140B97A90(v12, a1[44], 0); /*0x14203df6a*/\n  v14 = *(_BYTE *)(a2 + 136); /*0x14203df6d*/\n  v31 = v13; /*0x14203df74*/\n  sub_14273B690(*a3, (unsigned int)&v32, v13, (_DWORD)v7, v14); /*0x14203df89*/\n  sub_14273BFA0(a3 + 23, v20, &v31, &v32); /*0x14203dfa5*/\n  v16 = v33; /*0x14203dfab*/\n  if ( v33 ) /*0x14203dfb2*/\n  {\n    if ( !_InterlockedDecrement(v33 + 2) ) /*0x14203dfb4*/\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v16)(v16); /*0x14203dfc3*/\n      if ( !_InterlockedDecrement(v16 + 3) ) /*0x14203dfc9*/\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v16 + 8LL))(v16); /*0x14203dfd9*/\n    }\n  }\n  v32 = v13; /*0x14203dfdf*/\n  v17 = *(__int64 **)(a2 + 88); /*0x14203dfe3*/\n  if ( v17 == *(__int64 **)(a2 + 96) ) /*0x14203dfeb*/\n  {\n    sub_1408DB590(a2 + 80, v17, &v32, v15); /*0x14203e002*/\n  }\n  else\n  {\n    *v17 = v13; /*0x14203dfed*/\n    *(_QWORD *)(a2 + 88) += 8LL; /*0x14203dff0*/\n  }\n  v21 = &off_150286938; /*0x14203e00f*/\n  result = v24; /*0x14203e013*/\n  if ( v24 >= 0x10 ) /*0x14203e01b*/\n  {\n    v19 = v22; /*0x14203e01d*/\n    if ( v24 + 1 < 0x1000 ) /*0x14203e02c*/\n      return sub_1500BAE10(v19); /*0x14203e049*/\n    if ( (unsigned __int64)(v22 - 8 - *(_QWORD *)(v22 - 8)) < 0x20 ) /*0x14203e03d*/\n    {\n      v19 = *(_QWORD *)(v22 - 8); /*0x14203e046*/\n      return sub_1500BAE10(v19); /*0x14203e046*/\n    }\nLABEL_22:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0); /*0x14203e063*/\n  }\n  return result; /*0x14203e04f*/\n}",
    "refs": [
      {
        "addr": "0x15031cd20",
        "name": "off_15031CD20"
      },
      {
        "addr": "0x150318c00",
        "name": "off_150318C00"
      },
      {
        "addr": "0x1500caa70",
        "name": "?_Xbad_function_call@std@@YAXXZ"
      },
      {
        "addr": "0x140b97a90",
        "name": "sub_140B97A90"
      },
      {
        "addr": "0x14273b690",
        "name": "sub_14273B690"
      },
      {
        "addr": "0x14273bfa0",
        "name": "sub_14273BFA0"
      },
      {
        "addr": "0x1408db590",
        "name": "sub_1408DB590"
      },
      {
        "addr": "0x150286938",
        "name": "off_150286938"
      },
      {
        "addr": "0x1500bae10",
        "name": "sub_1500BAE10"
      },
      {
        "addr": "0x150cce8d0",
        "name": "_invoke_watson"
      }
    ]
  },
  "packetSerializationAssembly": {
    "addr": "0x14203DE70",
    "asm": {
      "name": "sub_14203DE70",
      "start_ea": "0x14203de70",
      "segment": ".text",
      "lines": [
        {
          "addr": "14203de70",
          "instruction": "push rbp",
          "label": "sub_14203DE70"
        },
        {
          "addr": "14203de71",
          "instruction": "push r14"
        },
        {
          "addr": "14203de73",
          "instruction": "push rsi"
        },
        {
          "addr": "14203de74",
          "instruction": "push rdi"
        },
        {
          "addr": "14203de75",
          "instruction": "push rbx"
        },
        {
          "addr": "14203de76",
          "instruction": "sub rsp, 0C0h"
        },
        {
          "addr": "14203de7d",
          "instruction": "lea rbp, [rsp+80h]"
        },
        {
          "addr": "14203de85",
          "instruction": "mov [rbp+60h+var_28], 0FFFFFFFFFFFFFFFEh"
        },
        {
          "addr": "14203de8d",
          "instruction": "mov rdi, r8"
        },
        {
          "addr": "14203de90",
          "instruction": "mov rsi, rdx"
        },
        {
          "addr": "14203de93",
          "instruction": "mov r14, rcx"
        },
        {
          "addr": "14203de96",
          "instruction": "lea rbx, [rcx+150h]"
        },
        {
          "addr": "14203de9d",
          "instruction": "mov qword ptr [rcx+160h], 0"
        },
        {
          "addr": "14203dea8",
          "instruction": "cmp qword ptr [rcx+168h], 10h"
        },
        {
          "addr": "14203deb0",
          "instruction": "mov rax, rbx"
        },
        {
          "addr": "14203deb3",
          "instruction": "jb short loc_14203DEBC",
          "refs": [
            {
              "addr": "0x14203debc",
              "name": "loc_14203DEBC"
            }
          ]
        },
        {
          "addr": "14203deb5",
          "instruction": "mov rax, [r14+150h]"
        },
        {
          "addr": "14203debc",
          "instruction": "mov byte ptr [rax], 0",
          "label": "loc_14203DEBC"
        },
        {
          "addr": "14203debf",
          "instruction": "mov rax, [r14+160h]"
        },
        {
          "addr": "14203dec6",
          "instruction": "cmp qword ptr [r14+168h], 10h"
        },
        {
          "addr": "14203dece",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "14203ded1",
          "instruction": "jb short loc_14203DEDA",
          "refs": [
            {
              "addr": "0x14203deda",
              "name": "loc_14203DEDA"
            }
          ]
        },
        {
          "addr": "14203ded3",
          "instruction": "mov rcx, [r14+150h]"
        },
        {
          "addr": "14203deda",
          "instruction": "xorps xmm0, xmm0",
          "label": "loc_14203DEDA"
        },
        {
          "addr": "14203dedd",
          "instruction": "movups [rbp+60h+var_98], xmm0"
        },
        {
          "addr": "14203dee1",
          "instruction": "mov [rbp+60h+var_88], 0"
        },
        {
          "addr": "14203dee9",
          "instruction": "mov [rbp+60h+var_80], 0Fh"
        },
        {
          "addr": "14203def1",
          "instruction": "mov [rbp+60h+var_78], rcx"
        },
        {
          "addr": "14203def5",
          "instruction": "mov [rbp+60h+var_70], rax"
        },
        {
          "addr": "14203def9",
          "instruction": "mov [rbp+60h+var_68], 0"
        },
        {
          "addr": "14203df01",
          "instruction": "mov [rbp+60h+var_60], 0"
        },
        {
          "addr": "14203df05",
          "instruction": "lea rax, off_15031CD20",
          "refs": [
            {
              "addr": "0x15031cd20",
              "name": "off_15031CD20"
            }
          ]
        },
        {
          "addr": "14203df0c",
          "instruction": "mov [rbp+60h+var_A0], rax"
        },
        {
          "addr": "14203df10",
          "instruction": "mov [rbp+60h+var_58], rbx"
        },
        {
          "addr": "14203df14",
          "instruction": "lea rax, off_150318C00",
          "refs": [
            {
              "addr": "0x150318c00",
              "name": "off_150318C00"
            }
          ]
        },
        {
          "addr": "14203df1b",
          "instruction": "mov [rbp+60h+var_50], rax"
        },
        {
          "addr": "14203df1f",
          "instruction": "lea rax, [rbp+60h+var_A0]"
        },
        {
          "addr": "14203df23",
          "instruction": "mov [rbp+60h+var_48], rax"
        },
        {
          "addr": "14203df27",
          "instruction": "mov rcx, [r9+38h]"
        },
        {
          "addr": "14203df2b",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "14203df2e",
          "instruction": "jz loc_14203E05D",
          "refs": [
            {
              "addr": "0x14203e05d",
              "name": "loc_14203E05D"
            }
          ]
        },
        {
          "addr": "14203df34",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "14203df37",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "14203df3b",
          "instruction": "lea rdx, [rbp+60h+var_50]",
          "label": "loc_14203DF3B"
        },
        {
          "addr": "14203df3f",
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
          "addr": "14203df45",
          "instruction": "nop"
        },
        {
          "addr": "14203df46",
          "instruction": "mov rdx, [r14+160h]"
        },
        {
          "addr": "14203df4d",
          "instruction": "cmp qword ptr [r14+168h], 10h"
        },
        {
          "addr": "14203df55",
          "instruction": "mov rcx, rbx"
        },
        {
          "addr": "14203df58",
          "instruction": "jb short loc_14203DF61",
          "refs": [
            {
              "addr": "0x14203df61",
              "name": "loc_14203DF61"
            }
          ]
        },
        {
          "addr": "14203df5a",
          "instruction": "mov rcx, [r14+150h]"
        },
        {
          "addr": "14203df61",
          "instruction": "xor r8d, r8d",
          "label": "loc_14203DF61"
        },
        {
          "addr": "14203df64",
          "instruction": "call sub_140B97A90",
          "refs": [
            {
              "addr": "0x140b97a90",
              "name": "sub_140B97A90"
            }
          ]
        },
        {
          "addr": "14203df69",
          "instruction": "nop"
        },
        {
          "addr": "14203df6a",
          "instruction": "mov r14, rax"
        },
        {
          "addr": "14203df6d",
          "instruction": "movzx eax, byte ptr [rsi+88h]"
        },
        {
          "addr": "14203df74",
          "instruction": "mov [rbp+60h+var_40], r14"
        },
        {
          "addr": "14203df78",
          "instruction": "mov rcx, [rdi]"
        },
        {
          "addr": "14203df7b",
          "instruction": "mov byte ptr [rsp+0E0h+Reserved], al"
        },
        {
          "addr": "14203df7f",
          "instruction": "lea rdx, [rbp+60h+var_38]"
        },
        {
          "addr": "14203df83",
          "instruction": "mov r8, r14"
        },
        {
          "addr": "14203df86",
          "instruction": "mov r9, rbx"
        },
        {
          "addr": "14203df89",
          "instruction": "call sub_14273B690",
          "refs": [
            {
              "addr": "0x14273b690",
              "name": "sub_14273B690"
            }
          ]
        },
        {
          "addr": "14203df8e",
          "instruction": "nop"
        },
        {
          "addr": "14203df8f",
          "instruction": "add rdi, 0B8h"
        },
        {
          "addr": "14203df96",
          "instruction": "lea rdx, [rbp+60h+var_B0]",
          "label": "loc_14203DF96"
        },
        {
          "addr": "14203df9a",
          "instruction": "lea r8, [rbp+60h+var_40]"
        },
        {
          "addr": "14203df9e",
          "instruction": "lea r9, [rbp+60h+var_38]"
        },
        {
          "addr": "14203dfa2",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "14203dfa5",
          "instruction": "call sub_14273BFA0",
          "refs": [
            {
              "addr": "0x14273bfa0",
              "name": "sub_14273BFA0"
            }
          ]
        },
        {
          "addr": "14203dfaa",
          "instruction": "nop"
        },
        {
          "addr": "14203dfab",
          "instruction": "mov rdi, [rbp+60h+var_30]",
          "label": "loc_14203DFAB"
        },
        {
          "addr": "14203dfaf",
          "instruction": "test rdi, rdi"
        },
        {
          "addr": "14203dfb2",
          "instruction": "jz short loc_14203DFDF",
          "refs": [
            {
              "addr": "0x14203dfdf",
              "name": "loc_14203DFDF"
            }
          ]
        },
        {
          "addr": "14203dfb4",
          "instruction": "lock dec dword ptr [rdi+8]"
        },
        {
          "addr": "14203dfb8",
          "instruction": "jnz short loc_14203DFDF",
          "refs": [
            {
              "addr": "0x14203dfdf",
              "name": "loc_14203DFDF"
            }
          ]
        },
        {
          "addr": "14203dfba",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "14203dfbd",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "14203dfc0",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "14203dfc3",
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
          "addr": "14203dfc9",
          "instruction": "lock dec dword ptr [rdi+0Ch]"
        },
        {
          "addr": "14203dfcd",
          "instruction": "jnz short loc_14203DFDF",
          "refs": [
            {
              "addr": "0x14203dfdf",
              "name": "loc_14203DFDF"
            }
          ]
        },
        {
          "addr": "14203dfcf",
          "instruction": "mov rax, [rdi]"
        },
        {
          "addr": "14203dfd2",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "14203dfd6",
          "instruction": "mov rcx, rdi"
        },
        {
          "addr": "14203dfd9",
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
          "addr": "14203dfdf",
          "instruction": "mov [rbp+60h+var_38], r14",
          "label": "loc_14203DFDF"
        },
        {
          "addr": "14203dfe3",
          "instruction": "mov rdx, [rsi+58h]"
        },
        {
          "addr": "14203dfe7",
          "instruction": "cmp rdx, [rsi+60h]"
        },
        {
          "addr": "14203dfeb",
          "instruction": "jz short loc_14203DFF7",
          "refs": [
            {
              "addr": "0x14203dff7",
              "name": "loc_14203DFF7"
            }
          ]
        },
        {
          "addr": "14203dfed",
          "instruction": "mov [rdx], r14"
        },
        {
          "addr": "14203dff0",
          "instruction": "add qword ptr [rsi+58h], 8"
        },
        {
          "addr": "14203dff5",
          "instruction": "jmp short loc_14203E008",
          "refs": [
            {
              "addr": "0x14203e008",
              "name": "loc_14203E008"
            }
          ]
        },
        {
          "addr": "14203dff7",
          "instruction": "add rsi, 50h ; 'P'",
          "label": "loc_14203DFF7"
        },
        {
          "addr": "14203dffb",
          "instruction": "lea r8, [rbp+60h+var_38]",
          "label": "loc_14203DFFB"
        },
        {
          "addr": "14203dfff",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "14203e002",
          "instruction": "call sub_1408DB590",
          "refs": [
            {
              "addr": "0x1408db590",
              "name": "sub_1408DB590"
            }
          ]
        },
        {
          "addr": "14203e007",
          "instruction": "nop"
        },
        {
          "addr": "14203e008",
          "instruction": "lea rax, off_150286938",
          "label": "loc_14203E008",
          "refs": [
            {
              "addr": "0x150286938",
              "name": "off_150286938"
            }
          ]
        },
        {
          "addr": "14203e00f",
          "instruction": "mov [rbp+60h+var_A0], rax"
        },
        {
          "addr": "14203e013",
          "instruction": "mov rax, [rbp+60h+var_80]"
        },
        {
          "addr": "14203e017",
          "instruction": "cmp rax, 10h"
        },
        {
          "addr": "14203e01b",
          "instruction": "jb short loc_14203E04F",
          "refs": [
            {
              "addr": "0x14203e04f",
              "name": "loc_14203E04F"
            }
          ]
        },
        {
          "addr": "14203e01d",
          "instruction": "mov rcx, qword ptr [rbp+60h+var_98]"
        },
        {
          "addr": "14203e021",
          "instruction": "lea rdx, [rax+1]"
        },
        {
          "addr": "14203e025",
          "instruction": "cmp rdx, 1000h"
        },
        {
          "addr": "14203e02c",
          "instruction": "jb short loc_14203E049",
          "refs": [
            {
              "addr": "0x14203e049",
              "name": "loc_14203E049"
            }
          ]
        },
        {
          "addr": "14203e02e",
          "instruction": "mov r8, [rcx-8]"
        },
        {
          "addr": "14203e032",
          "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
        },
        {
          "addr": "14203e036",
          "instruction": "sub rcx, r8"
        },
        {
          "addr": "14203e039",
          "instruction": "cmp rcx, 20h ; ' '"
        },
        {
          "addr": "14203e03d",
          "instruction": "jnb short loc_14203E063",
          "refs": [
            {
              "addr": "0x14203e063",
              "name": "loc_14203E063"
            }
          ]
        },
        {
          "addr": "14203e03f",
          "instruction": "add rax, 28h ; '('"
        },
        {
          "addr": "14203e043",
          "instruction": "mov rdx, rax"
        },
        {
          "addr": "14203e046",
          "instruction": "mov rcx, r8"
        },
        {
          "addr": "14203e049",
          "instruction": "call sub_1500BAE10",
          "label": "loc_14203E049",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "14203e04e",
          "instruction": "nop"
        },
        {
          "addr": "14203e04f",
          "instruction": "add rsp, 0C0h",
          "label": "loc_14203E04F"
        },
        {
          "addr": "14203e056",
          "instruction": "pop rbx"
        },
        {
          "addr": "14203e057",
          "instruction": "pop rdi"
        },
        {
          "addr": "14203e058",
          "instruction": "pop rsi"
        },
        {
          "addr": "14203e059",
          "instruction": "pop r14"
        },
        {
          "addr": "14203e05b",
          "instruction": "pop rbp"
        },
        {
          "addr": "14203e05c",
          "instruction": "retn"
        },
        {
          "addr": "14203e05d",
          "instruction": "call ?_Xbad_function_call@std@@YAXXZ; std::_Xbad_function_call(void)",
          "label": "loc_14203E05D",
          "refs": [
            {
              "addr": "0x1500caa70",
              "name": "?_Xbad_function_call@std@@YAXXZ"
            }
          ]
        },
        {
          "addr": "14203e062",
          "instruction": "nop"
        },
        {
          "addr": "14203e063",
          "instruction": "mov [rsp+0E0h+Reserved], 0; Reserved",
          "label": "loc_14203E063",
          "comments": [
            "Reserved"
          ]
        },
        {
          "addr": "14203e06c",
          "instruction": "xor ecx, ecx; Expression",
          "comments": [
            "Expression"
          ]
        },
        {
          "addr": "14203e06e",
          "instruction": "xor edx, edx; FunctionName",
          "comments": [
            "FunctionName"
          ]
        },
        {
          "addr": "14203e070",
          "instruction": "xor r8d, r8d; FileName",
          "comments": [
            "FileName"
          ]
        },
        {
          "addr": "14203e073",
          "instruction": "xor r9d, r9d; LineNo",
          "comments": [
            "LineNo"
          ]
        },
        {
          "addr": "14203e076",
          "instruction": "call cs:_invoke_watson",
          "refs": [
            {
              "addr": "0x150cce8d0",
              "name": "_invoke_watson"
            }
          ]
        },
        {
          "addr": "14203e080",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_14203E080"
        },
        {
          "addr": "14203e085",
          "instruction": "push rbp"
        },
        {
          "addr": "14203e086",
          "instruction": "push r14"
        },
        {
          "addr": "14203e088",
          "instruction": "push rsi"
        },
        {
          "addr": "14203e089",
          "instruction": "push rdi"
        },
        {
          "addr": "14203e08a",
          "instruction": "push rbx"
        },
        {
          "addr": "14203e08b",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "14203e08f",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "14203e096",
          "instruction": "lea rcx, [rbp+60h+var_A0]"
        },
        {
          "addr": "14203e09a",
          "instruction": "call sub_140C42B60",
          "refs": [
            {
              "addr": "0x140c42b60",
              "name": "sub_140C42B60"
            }
          ]
        },
        {
          "addr": "14203e09f",
          "instruction": "nop"
        },
        {
          "addr": "14203e0a0",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "14203e0a4",
          "instruction": "pop rbx"
        },
        {
          "addr": "14203e0a5",
          "instruction": "pop rdi"
        },
        {
          "addr": "14203e0a6",
          "instruction": "pop rsi"
        },
        {
          "addr": "14203e0a7",
          "instruction": "pop r14"
        },
        {
          "addr": "14203e0a9",
          "instruction": "pop rbp"
        },
        {
          "addr": "14203e0aa",
          "instruction": "retn"
        },
        {
          "addr": "14203e0b0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_14203E0B0"
        },
        {
          "addr": "14203e0b5",
          "instruction": "push rbp"
        },
        {
          "addr": "14203e0b6",
          "instruction": "push r14"
        },
        {
          "addr": "14203e0b8",
          "instruction": "push rsi"
        },
        {
          "addr": "14203e0b9",
          "instruction": "push rdi"
        },
        {
          "addr": "14203e0ba",
          "instruction": "push rbx"
        },
        {
          "addr": "14203e0bb",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "14203e0bf",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "14203e0c6",
          "instruction": "lea rcx, [rbp+60h+var_38]"
        },
        {
          "addr": "14203e0ca",
          "instruction": "call sub_1408AF1B0",
          "refs": [
            {
              "addr": "0x1408af1b0",
              "name": "sub_1408AF1B0"
            }
          ]
        },
        {
          "addr": "14203e0cf",
          "instruction": "nop"
        },
        {
          "addr": "14203e0d0",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "14203e0d4",
          "instruction": "pop rbx"
        },
        {
          "addr": "14203e0d5",
          "instruction": "pop rdi"
        },
        {
          "addr": "14203e0d6",
          "instruction": "pop rsi"
        },
        {
          "addr": "14203e0d7",
          "instruction": "pop r14"
        },
        {
          "addr": "14203e0d9",
          "instruction": "pop rbp"
        },
        {
          "addr": "14203e0da",
          "instruction": "retn"
        }
      ],
      "stack_frame": [
        {
          "name": "Reserved",
          "offset": "0x20",
          "size": "0x8",
          "type": "uintptr_t"
        },
        {
          "name": "var_B0",
          "offset": "0x30",
          "size": "0x10",
          "type": "char[16]"
        },
        {
          "name": "var_A0",
          "offset": "0x40",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_98",
          "offset": "0x48",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_88",
          "offset": "0x58",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_80",
          "offset": "0x60",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_78",
          "offset": "0x68",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_70",
          "offset": "0x70",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0x78",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0x80",
          "size": "0x1",
          "type": "_BYTE"
        },
        {
          "name": "var_58",
          "offset": "0x88",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x90",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_48",
          "offset": "0x98",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_40",
          "offset": "0xa0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_38",
          "offset": "0xa8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_30",
          "offset": "0xb0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_28",
          "offset": "0xb8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0xe0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0xe8",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0xf8",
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
          "type": "_QWORD *"
        },
        {
          "name": "arg3",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 168,
    "total_instructions": null,
    "cursor": {
      "done": true
    }
  },
  "networkTables": {
    "result": [
      {
        "addr": "0x1503BC140",
        "data": "0x40 0xb2 0xb9 0x42 0x1 0x0 0x0 0x0 0x60 0x2 0xb7 0x42 0x1 0x0 0x0 0x0 0x40 0xa 0xb7 0x42 0x1 0x0 0x0 0x0 0xe0 0xfd 0xb6 0x42 0x1 0x0 0x0 0x0 0x20 0x67 0xb8 0x42 0x1 0x0 0x0 0x0 0x50 0xc5 0xb6 0x42 0x1 0x0 0x0 0x0 0x10 0xc7 0xb6 0x42 0x1 0x0 0x0 0x0 0x74 0x5 0x86 0x50 0x1 0x0 0x0 0x0 0x9f 0xb0 0xb8 0x50 0x1 0x0 0x0 0x0 0xb5 0x0 0x0 0x0 0x50 0x0 0x0 0x0 0x3c 0x0 0x0 0x0 0x2b 0x0 0x0 0x0 0x0 0x3 0x9 0x40 0x1 0x0 0x0 0x0 0x30 0x67 0xb8 0x42 0x1 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x50 0x4f 0xb8 0x42 0x1 0x0 0x0 0x0 0x0 0xd5 0x26 0x40 0x1 0x0 0x0 0x0"
      }
    ]
  },
  "networkConstructorTail": {
    "addr": "0x142B6B240",
    "asm": {
      "name": "sub_142B6B240",
      "start_ea": "0x142b6b240",
      "segment": ".text",
      "lines": [
        {
          "addr": "142b6b81c",
          "instruction": "jz short loc_142B6B831",
          "refs": [
            {
              "addr": "0x142b6b831",
              "name": "loc_142B6B831"
            }
          ]
        },
        {
          "addr": "142b6b81e",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "142b6b822",
          "instruction": "call cs:__guard_dispatch_icall_fptr",
          "label": "loc_142B6B822",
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
          "addr": "142b6b828",
          "instruction": "nop"
        },
        {
          "addr": "142b6b829",
          "instruction": "test al, al"
        },
        {
          "addr": "142b6b82b",
          "instruction": "mov r12, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6b82f",
          "instruction": "jnz short loc_142B6B850",
          "refs": [
            {
              "addr": "0x142b6b850",
              "name": "loc_142B6B850"
            }
          ]
        },
        {
          "addr": "142b6b831",
          "instruction": "mov rcx, [rbp+0C0h+var_70]",
          "label": "loc_142B6B831"
        },
        {
          "addr": "142b6b835",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b838",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6b83c",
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
          "addr": "142b6b842",
          "instruction": "nop"
        },
        {
          "addr": "142b6b843",
          "instruction": "mov r12, [rbp+0C0h+var_50]",
          "label": "loc_142B6B843"
        },
        {
          "addr": "142b6b847",
          "instruction": "mov dword ptr [r12+10h], 2"
        },
        {
          "addr": "142b6b850",
          "instruction": "mov rdi, [r12+0C0h]",
          "label": "loc_142B6B850"
        },
        {
          "addr": "142b6b858",
          "instruction": "mov rbx, [r12+0C8h]"
        },
        {
          "addr": "142b6b860",
          "instruction": "cmp rdi, rbx"
        },
        {
          "addr": "142b6b863",
          "instruction": "jz loc_142B6B90A",
          "refs": [
            {
              "addr": "0x142b6b90a",
              "name": "loc_142B6B90A"
            }
          ]
        },
        {
          "addr": "142b6b869",
          "instruction": "mov r14d, [r12+224h]"
        },
        {
          "addr": "142b6b871",
          "instruction": "add r14d, 0FFFFFFFEh"
        },
        {
          "addr": "142b6b875",
          "instruction": "lea r15, qword_1503105A8",
          "refs": [
            {
              "addr": "0x1503105a8",
              "name": "qword_1503105A8"
            }
          ]
        },
        {
          "addr": "142b6b87c",
          "instruction": "jmp short loc_142B6B88D",
          "refs": [
            {
              "addr": "0x142b6b88d",
              "name": "loc_142B6B88D"
            }
          ]
        },
        {
          "addr": "142b6b880",
          "instruction": "add rdi, 8",
          "label": "loc_142B6B880"
        },
        {
          "addr": "142b6b884",
          "instruction": "cmp rdi, rbx"
        },
        {
          "addr": "142b6b887",
          "instruction": "jz loc_142B6B90A",
          "refs": [
            {
              "addr": "0x142b6b90a",
              "name": "loc_142B6B90A"
            }
          ]
        },
        {
          "addr": "142b6b88d",
          "instruction": "mov rcx, [rdi]",
          "label": "loc_142B6B88D"
        },
        {
          "addr": "142b6b890",
          "instruction": "mov rdx, [rcx+100h]"
        },
        {
          "addr": "142b6b897",
          "instruction": "test rdx, rdx"
        },
        {
          "addr": "142b6b89a",
          "instruction": "jz short loc_142B6B880",
          "refs": [
            {
              "addr": "0x142b6b880",
              "name": "loc_142B6B880"
            }
          ]
        },
        {
          "addr": "142b6b89c",
          "instruction": "mov eax, [rdx+8]"
        },
        {
          "addr": "142b6b89f",
          "instruction": "nop"
        },
        {
          "addr": "142b6b8a0",
          "instruction": "test eax, eax",
          "label": "loc_142B6B8A0"
        },
        {
          "addr": "142b6b8a2",
          "instruction": "jz short loc_142B6B880",
          "refs": [
            {
              "addr": "0x142b6b880",
              "name": "loc_142B6B880"
            }
          ]
        },
        {
          "addr": "142b6b8a4",
          "instruction": "lea r8d, [rax+1]"
        },
        {
          "addr": "142b6b8a8",
          "instruction": "lock cmpxchg [rdx+8], r8d"
        },
        {
          "addr": "142b6b8ae",
          "instruction": "jnz short loc_142B6B8A0",
          "refs": [
            {
              "addr": "0x142b6b8a0",
              "name": "loc_142B6B8A0"
            }
          ]
        },
        {
          "addr": "142b6b8b0",
          "instruction": "mov rax, [rcx+0F8h]"
        },
        {
          "addr": "142b6b8b7",
          "instruction": "mov rsi, [rcx+100h]"
        },
        {
          "addr": "142b6b8be",
          "instruction": "test rax, rax"
        },
        {
          "addr": "142b6b8c1",
          "instruction": "jz short loc_142B6B8D5",
          "refs": [
            {
              "addr": "0x142b6b8d5",
              "name": "loc_142B6B8D5"
            }
          ]
        },
        {
          "addr": "142b6b8c3",
          "instruction": "cmp r14d, 3"
        },
        {
          "addr": "142b6b8c7",
          "instruction": "ja short loc_142B6B8CF",
          "refs": [
            {
              "addr": "0x142b6b8cf",
              "name": "loc_142B6B8CF"
            }
          ]
        },
        {
          "addr": "142b6b8c9",
          "instruction": "mov rcx, [r15+r14*8]"
        },
        {
          "addr": "142b6b8cd",
          "instruction": "jmp short loc_142B6B8D1",
          "refs": [
            {
              "addr": "0x142b6b8d1",
              "name": "loc_142B6B8D1"
            }
          ]
        },
        {
          "addr": "142b6b8cf",
          "instruction": "xor ecx, ecx",
          "label": "loc_142B6B8CF"
        },
        {
          "addr": "142b6b8d1",
          "instruction": "mov [rax+18h], rcx",
          "label": "loc_142B6B8D1"
        },
        {
          "addr": "142b6b8d5",
          "instruction": "test rsi, rsi",
          "label": "loc_142B6B8D5"
        },
        {
          "addr": "142b6b8d8",
          "instruction": "jz short loc_142B6B880",
          "refs": [
            {
              "addr": "0x142b6b880",
              "name": "loc_142B6B880"
            }
          ]
        },
        {
          "addr": "142b6b8da",
          "instruction": "lock dec dword ptr [rsi+8]"
        },
        {
          "addr": "142b6b8de",
          "instruction": "jnz short loc_142B6B880",
          "refs": [
            {
              "addr": "0x142b6b880",
              "name": "loc_142B6B880"
            }
          ]
        },
        {
          "addr": "142b6b8e0",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "142b6b8e3",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6b8e6",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "142b6b8e9",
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
          "addr": "142b6b8ef",
          "instruction": "lock dec dword ptr [rsi+0Ch]"
        },
        {
          "addr": "142b6b8f3",
          "instruction": "jnz short loc_142B6B880",
          "refs": [
            {
              "addr": "0x142b6b880",
              "name": "loc_142B6B880"
            }
          ]
        },
        {
          "addr": "142b6b8f5",
          "instruction": "mov rax, [rsi]"
        },
        {
          "addr": "142b6b8f8",
          "instruction": "mov rax, [rax+8]"
        },
        {
          "addr": "142b6b8fc",
          "instruction": "mov rcx, rsi"
        },
        {
          "addr": "142b6b8ff",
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
          "addr": "142b6b905",
          "instruction": "jmp loc_142B6B880",
          "refs": [
            {
              "addr": "0x142b6b880",
              "name": "loc_142B6B880"
            }
          ]
        },
        {
          "addr": "142b6b90a",
          "instruction": "mov rcx, cs:off_1538E3C00",
          "label": "loc_142B6B90A",
          "refs": [
            {
              "addr": "0x1538e3c00",
              "name": "off_1538E3C00"
            }
          ]
        },
        {
          "addr": "142b6b911",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6b914",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "142b6b918",
          "instruction": "movzx edx, byte ptr [rbp+0C0h+var_58]",
          "label": "loc_142B6B918"
        },
        {
          "addr": "142b6b91c",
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
          "addr": "142b6b922",
          "instruction": "nop"
        },
        {
          "addr": "142b6b923",
          "instruction": "mov rax, r12"
        },
        {
          "addr": "142b6b926",
          "instruction": "movaps xmm6, [rbp+0C0h+var_40]"
        },
        {
          "addr": "142b6b92d",
          "instruction": "add rsp, 110h"
        },
        {
          "addr": "142b6b934",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6b935",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6b936",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6b937",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6b939",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6b93b",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6b93d",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6b93e",
          "instruction": "retn"
        },
        {
          "addr": "142b6b93f",
          "instruction": "call sub_1408ADBD0",
          "label": "loc_142B6B93F",
          "refs": [
            {
              "addr": "0x1408adbd0",
              "name": "sub_1408ADBD0"
            }
          ]
        },
        {
          "addr": "142b6b945",
          "instruction": "mov ecx, 80h",
          "label": "loc_142B6B945"
        },
        {
          "addr": "142b6b94a",
          "instruction": "call sub_141320A60",
          "refs": [
            {
              "addr": "0x141320a60",
              "name": "sub_141320A60"
            }
          ]
        },
        {
          "addr": "142b6b94f",
          "instruction": "nop"
        },
        {
          "addr": "142b6b950",
          "instruction": "jmp loc_142B6B407",
          "refs": [
            {
              "addr": "0x142b6b407",
              "name": "loc_142B6B407"
            }
          ]
        },
        {
          "addr": "142b6b955",
          "instruction": "mov ecx, 80h",
          "label": "loc_142B6B955"
        },
        {
          "addr": "142b6b95a",
          "instruction": "call sub_141320A60",
          "refs": [
            {
              "addr": "0x141320a60",
              "name": "sub_141320A60"
            }
          ]
        },
        {
          "addr": "142b6b95f",
          "instruction": "nop"
        },
        {
          "addr": "142b6b960",
          "instruction": "jmp loc_142B6B61A",
          "refs": [
            {
              "addr": "0x142b6b61a",
              "name": "loc_142B6B61A"
            }
          ]
        },
        {
          "addr": "142b6b965",
          "instruction": "mov ecx, 18h",
          "label": "loc_142B6B965"
        },
        {
          "addr": "142b6b96a",
          "instruction": "call sub_141320A60",
          "refs": [
            {
              "addr": "0x141320a60",
              "name": "sub_141320A60"
            }
          ]
        },
        {
          "addr": "142b6b96f",
          "instruction": "nop"
        },
        {
          "addr": "142b6b970",
          "instruction": "jmp loc_142B6B69B",
          "refs": [
            {
              "addr": "0x142b6b69b",
              "name": "loc_142B6B69B"
            }
          ]
        },
        {
          "addr": "142b6b975",
          "instruction": "mov ecx, 150h",
          "label": "loc_142B6B975"
        },
        {
          "addr": "142b6b97a",
          "instruction": "call sub_141320A60",
          "refs": [
            {
              "addr": "0x141320a60",
              "name": "sub_141320A60"
            }
          ]
        },
        {
          "addr": "142b6b97f",
          "instruction": "nop"
        },
        {
          "addr": "142b6b980",
          "instruction": "jmp loc_142B6B79F",
          "label": "loc_142B6B980",
          "refs": [
            {
              "addr": "0x142b6b79f",
              "name": "loc_142B6B79F"
            }
          ]
        },
        {
          "addr": "142b6b985",
          "instruction": "lea rcx, dword_153A07C88",
          "label": "loc_142B6B985",
          "refs": [
            {
              "addr": "0x153a07c88",
              "name": "dword_153A07C88"
            }
          ]
        },
        {
          "addr": "142b6b98c",
          "instruction": "call sub_1500BE3C0",
          "refs": [
            {
              "addr": "0x1500be3c0",
              "name": "sub_1500BE3C0"
            }
          ]
        },
        {
          "addr": "142b6b991",
          "instruction": "cmp cs:dword_153A07C88, 0FFFFFFFFh",
          "refs": [
            {
              "addr": "0x153a07c88",
              "name": "dword_153A07C88"
            }
          ]
        },
        {
          "addr": "142b6b998",
          "instruction": "jnz loc_142B6B724",
          "refs": [
            {
              "addr": "0x142b6b724",
              "name": "loc_142B6B724"
            }
          ]
        },
        {
          "addr": "142b6b99e",
          "instruction": "lea rax, sub_143F09020",
          "refs": [
            {
              "addr": "0x143f09020",
              "name": "sub_143F09020"
            }
          ]
        },
        {
          "addr": "142b6b9a5",
          "instruction": "mov cs:qword_153A07C78, rax",
          "refs": [
            {
              "addr": "0x153a07c78",
              "name": "qword_153A07C78"
            }
          ]
        },
        {
          "addr": "142b6b9ac",
          "instruction": "lea rax, sub_143F09090",
          "refs": [
            {
              "addr": "0x143f09090",
              "name": "sub_143F09090"
            }
          ]
        },
        {
          "addr": "142b6b9b3",
          "instruction": "mov cs:qword_153A07C80, rax",
          "refs": [
            {
              "addr": "0x153a07c80",
              "name": "qword_153A07C80"
            }
          ]
        },
        {
          "addr": "142b6b9ba",
          "instruction": "lea rax, sub_143F08B70",
          "refs": [
            {
              "addr": "0x143f08b70",
              "name": "sub_143F08B70"
            }
          ]
        },
        {
          "addr": "142b6b9c1",
          "instruction": "mov cs:qword_153A07C68, rax",
          "refs": [
            {
              "addr": "0x153a07c68",
              "name": "qword_153A07C68"
            }
          ]
        },
        {
          "addr": "142b6b9c8",
          "instruction": "lea rax, sub_143F08D50",
          "refs": [
            {
              "addr": "0x143f08d50",
              "name": "sub_143F08D50"
            }
          ]
        },
        {
          "addr": "142b6b9cf",
          "instruction": "mov cs:qword_153A07C70, rax",
          "refs": [
            {
              "addr": "0x153a07c70",
              "name": "qword_153A07C70"
            }
          ]
        },
        {
          "addr": "142b6b9d6",
          "instruction": "lea rcx, dword_153A07C88",
          "refs": [
            {
              "addr": "0x153a07c88",
              "name": "dword_153A07C88"
            }
          ]
        },
        {
          "addr": "142b6b9dd",
          "instruction": "call _Init_thread_footer",
          "refs": [
            {
              "addr": "0x1500be480",
              "name": "_Init_thread_footer"
            }
          ]
        },
        {
          "addr": "142b6b9e2",
          "instruction": "jmp loc_142B6B724",
          "refs": [
            {
              "addr": "0x142b6b724",
              "name": "loc_142B6B724"
            }
          ]
        },
        {
          "addr": "142b6b9f0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6B9F0"
        },
        {
          "addr": "142b6b9f5",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6b9f6",
          "instruction": "push r15"
        },
        {
          "addr": "142b6b9f8",
          "instruction": "push r14"
        },
        {
          "addr": "142b6b9fa",
          "instruction": "push r12"
        },
        {
          "addr": "142b6b9fc",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6b9fd",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6b9fe",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6b9ff",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6ba03",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6ba0a",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6ba0f",
          "instruction": "mov rcx, [rbp+0C0h+var_60]"
        },
        {
          "addr": "142b6ba13",
          "instruction": "call sub_1409D9A10",
          "refs": [
            {
              "addr": "0x1409d9a10",
              "name": "sub_1409D9A10"
            }
          ]
        },
        {
          "addr": "142b6ba18",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "142b6ba1d",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6ba21",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6ba22",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6ba23",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6ba24",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6ba26",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6ba28",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6ba2a",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6ba2b",
          "instruction": "retn"
        },
        {
          "addr": "142b6ba30",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BA30"
        },
        {
          "addr": "142b6ba35",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6ba36",
          "instruction": "push r15"
        },
        {
          "addr": "142b6ba38",
          "instruction": "push r14"
        },
        {
          "addr": "142b6ba3a",
          "instruction": "push r12"
        },
        {
          "addr": "142b6ba3c",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6ba3d",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6ba3e",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6ba3f",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6ba43",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6ba4a",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6ba4f",
          "instruction": "mov edx, 80h"
        },
        {
          "addr": "142b6ba54",
          "instruction": "mov rcx, [rbp+0C0h+var_58]"
        },
        {
          "addr": "142b6ba58",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "142b6ba5d",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "142b6ba62",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6ba66",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6ba67",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6ba68",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6ba69",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6ba6b",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6ba6d",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6ba6f",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6ba70",
          "instruction": "retn"
        },
        {
          "addr": "142b6ba80",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BA80"
        },
        {
          "addr": "142b6ba85",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6ba86",
          "instruction": "push r15"
        },
        {
          "addr": "142b6ba88",
          "instruction": "push r14"
        },
        {
          "addr": "142b6ba8a",
          "instruction": "push r12"
        },
        {
          "addr": "142b6ba8c",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6ba8d",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6ba8e",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6ba8f",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6ba93",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6ba9a",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6ba9f",
          "instruction": "mov rcx, cs:off_1538E3C00",
          "refs": [
            {
              "addr": "0x1538e3c00",
              "name": "off_1538E3C00"
            }
          ]
        },
        {
          "addr": "142b6baa6",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6baa9",
          "instruction": "mov rax, [rax+10h]"
        },
        {
          "addr": "142b6baad",
          "instruction": "movzx edx, byte ptr [rbp+0C0h+var_58]"
        },
        {
          "addr": "142b6bab1",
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
          "addr": "142b6bab7",
          "instruction": "movaps xmm6, [rsp+60h+var_40]"
        },
        {
          "addr": "142b6babc",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6bac0",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6bac1",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6bac2",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6bac3",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6bac5",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6bac7",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6bac9",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6baca",
          "instruction": "retn"
        },
        {
          "addr": "142b6bad0",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BAD0"
        },
        {
          "addr": "142b6bad5",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6bad6",
          "instruction": "push r15"
        },
        {
          "addr": "142b6bad8",
          "instruction": "push r14"
        },
        {
          "addr": "142b6bada",
          "instruction": "push r12"
        },
        {
          "addr": "142b6badc",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6badd",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6bade",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6badf",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6bae3",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6baea",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6baef",
          "instruction": "mov rax, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6baf3",
          "instruction": "mov rcx, [rax+238h]"
        },
        {
          "addr": "142b6bafa",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bafd",
          "instruction": "jz short loc_142B6BB10",
          "refs": [
            {
              "addr": "0x142b6bb10",
              "name": "loc_142B6BB10"
            }
          ]
        },
        {
          "addr": "142b6baff",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6bb02",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6bb05",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "142b6bb0a",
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
          "addr": "142b6bb10",
          "instruction": "movaps xmm6, [rsp+60h+var_40]",
          "label": "loc_142B6BB10"
        },
        {
          "addr": "142b6bb15",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6bb19",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6bb1a",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6bb1b",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6bb1c",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6bb1e",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6bb20",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6bb22",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6bb23",
          "instruction": "retn"
        },
        {
          "addr": "142b6bb30",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BB30"
        },
        {
          "addr": "142b6bb35",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6bb36",
          "instruction": "push r15"
        },
        {
          "addr": "142b6bb38",
          "instruction": "push r14"
        },
        {
          "addr": "142b6bb3a",
          "instruction": "push r12"
        },
        {
          "addr": "142b6bb3c",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6bb3d",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6bb3e",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6bb3f",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6bb43",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6bb4a",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6bb4f",
          "instruction": "mov rax, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6bb53",
          "instruction": "mov rcx, [rax+230h]"
        },
        {
          "addr": "142b6bb5a",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bb5d",
          "instruction": "jz short loc_142B6BB70",
          "refs": [
            {
              "addr": "0x142b6bb70",
              "name": "loc_142B6BB70"
            }
          ]
        },
        {
          "addr": "142b6bb5f",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6bb62",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6bb65",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "142b6bb6a",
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
          "addr": "142b6bb70",
          "instruction": "movaps xmm6, [rsp+60h+var_40]",
          "label": "loc_142B6BB70"
        },
        {
          "addr": "142b6bb75",
          "instruction": "add rsp, 30h"
        },
        {
          "addr": "142b6bb79",
          "instruction": "pop rbx"
        },
        {
          "addr": "142b6bb7a",
          "instruction": "pop rdi"
        },
        {
          "addr": "142b6bb7b",
          "instruction": "pop rsi"
        },
        {
          "addr": "142b6bb7c",
          "instruction": "pop r12"
        },
        {
          "addr": "142b6bb7e",
          "instruction": "pop r14"
        },
        {
          "addr": "142b6bb80",
          "instruction": "pop r15"
        },
        {
          "addr": "142b6bb82",
          "instruction": "pop rbp"
        },
        {
          "addr": "142b6bb83",
          "instruction": "retn"
        },
        {
          "addr": "142b6bb90",
          "instruction": "mov [rsp-8+arg_8], rdx",
          "label": "loc_142B6BB90"
        },
        {
          "addr": "142b6bb95",
          "instruction": "push rbp"
        },
        {
          "addr": "142b6bb96",
          "instruction": "push r15"
        },
        {
          "addr": "142b6bb98",
          "instruction": "push r14"
        },
        {
          "addr": "142b6bb9a",
          "instruction": "push r12"
        },
        {
          "addr": "142b6bb9c",
          "instruction": "push rsi"
        },
        {
          "addr": "142b6bb9d",
          "instruction": "push rdi"
        },
        {
          "addr": "142b6bb9e",
          "instruction": "push rbx"
        },
        {
          "addr": "142b6bb9f",
          "instruction": "sub rsp, 30h"
        },
        {
          "addr": "142b6bba3",
          "instruction": "lea rbp, [rdx+80h]"
        },
        {
          "addr": "142b6bbaa",
          "instruction": "movaps [rsp+60h+var_40], xmm6"
        },
        {
          "addr": "142b6bbaf",
          "instruction": "mov rax, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6bbb3",
          "instruction": "mov rcx, [rax+208h]"
        },
        {
          "addr": "142b6bbba",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bbbd",
          "instruction": "jz short loc_142B6BBD0",
          "refs": [
            {
              "addr": "0x142b6bbd0",
              "name": "loc_142B6BBD0"
            }
          ]
        },
        {
          "addr": "142b6bbbf",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6bbc2",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6bbc5",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "142b6bbca",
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
          "addr": "142b6bbd0",
          "instruction": "mov rax, [rbp+0C0h+var_50]",
          "label": "loc_142B6BBD0"
        },
        {
          "addr": "142b6bbd4",
          "instruction": "mov rcx, [rax+1F8h]"
        },
        {
          "addr": "142b6bbdb",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bbde",
          "instruction": "jz short loc_142B6BBEA",
          "refs": [
            {
              "addr": "0x142b6bbea",
              "name": "loc_142B6BBEA"
            }
          ]
        },
        {
          "addr": "142b6bbe0",
          "instruction": "mov edx, 8"
        },
        {
          "addr": "142b6bbe5",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "142b6bbea",
          "instruction": "mov rax, [rbp+0C0h+var_50]",
          "label": "loc_142B6BBEA"
        },
        {
          "addr": "142b6bbee",
          "instruction": "mov rcx, [rax+1F0h]"
        },
        {
          "addr": "142b6bbf5",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bbf8",
          "instruction": "jz short loc_142B6BC04",
          "refs": [
            {
              "addr": "0x142b6bc04",
              "name": "loc_142B6BC04"
            }
          ]
        },
        {
          "addr": "142b6bbfa",
          "instruction": "mov edx, 8"
        },
        {
          "addr": "142b6bbff",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "142b6bc04",
          "instruction": "mov rax, [rbp+0C0h+var_50]",
          "label": "loc_142B6BC04"
        },
        {
          "addr": "142b6bc08",
          "instruction": "mov rcx, [rax+1E8h]"
        },
        {
          "addr": "142b6bc0f",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bc12",
          "instruction": "jz short loc_142B6BC1E",
          "refs": [
            {
              "addr": "0x142b6bc1e",
              "name": "loc_142B6BC1E"
            }
          ]
        },
        {
          "addr": "142b6bc14",
          "instruction": "mov edx, 8"
        },
        {
          "addr": "142b6bc19",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "142b6bc1e",
          "instruction": "mov rax, [rbp+0C0h+var_78]",
          "label": "loc_142B6BC1E"
        },
        {
          "addr": "142b6bc22",
          "instruction": "mov rcx, [rax]"
        },
        {
          "addr": "142b6bc25",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bc28",
          "instruction": "jz short loc_142B6BC34",
          "refs": [
            {
              "addr": "0x142b6bc34",
              "name": "loc_142B6BC34"
            }
          ]
        },
        {
          "addr": "142b6bc2a",
          "instruction": "mov edx, 8"
        },
        {
          "addr": "142b6bc2f",
          "instruction": "call sub_1500BAE10",
          "refs": [
            {
              "addr": "0x1500bae10",
              "name": "sub_1500BAE10"
            }
          ]
        },
        {
          "addr": "142b6bc34",
          "instruction": "mov rcx, [rbp+0C0h+var_80]",
          "label": "loc_142B6BC34"
        },
        {
          "addr": "142b6bc38",
          "instruction": "call sub_140C42B60",
          "refs": [
            {
              "addr": "0x140c42b60",
              "name": "sub_140C42B60"
            }
          ]
        },
        {
          "addr": "142b6bc3d",
          "instruction": "mov rcx, [rbp+0C0h+var_88]"
        },
        {
          "addr": "142b6bc41",
          "instruction": "call sub_14002AF30",
          "refs": [
            {
              "addr": "0x14002af30",
              "name": "sub_14002AF30"
            }
          ]
        },
        {
          "addr": "142b6bc46",
          "instruction": "mov rcx, [rbp+0C0h+var_90]"
        },
        {
          "addr": "142b6bc4a",
          "instruction": "call sub_14002AF30",
          "refs": [
            {
              "addr": "0x14002af30",
              "name": "sub_14002AF30"
            }
          ]
        },
        {
          "addr": "142b6bc4f",
          "instruction": "mov rcx, [rbp+0C0h+var_98]"
        },
        {
          "addr": "142b6bc53",
          "instruction": "call sub_1408AD9E0",
          "refs": [
            {
              "addr": "0x1408ad9e0",
              "name": "sub_1408AD9E0"
            }
          ]
        },
        {
          "addr": "142b6bc58",
          "instruction": "mov rax, [rbp+0C0h+var_50]"
        },
        {
          "addr": "142b6bc5c",
          "instruction": "mov rcx, [rax+128h]"
        },
        {
          "addr": "142b6bc63",
          "instruction": "test rcx, rcx"
        },
        {
          "addr": "142b6bc66",
          "instruction": "jz short loc_142B6BC79",
          "refs": [
            {
              "addr": "0x142b6bc79",
              "name": "loc_142B6BC79"
            }
          ]
        },
        {
          "addr": "142b6bc68",
          "instruction": "mov rax, [rcx]"
        },
        {
          "addr": "142b6bc6b",
          "instruction": "mov rax, [rax]"
        },
        {
          "addr": "142b6bc6e",
          "instruction": "mov edx, 1"
        },
        {
          "addr": "142b6bc73",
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
        }
      ],
      "stack_frame": [
        {
          "name": "var_120",
          "offset": "0x68",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "var_E0",
          "offset": "0xa8",
          "size": "0x10",
          "type": "_BYTE[16]"
        },
        {
          "name": "var_D0",
          "offset": "0xb8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_C8",
          "offset": "0xc0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_C0",
          "offset": "0xc8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B8",
          "offset": "0xd0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_B0",
          "offset": "0xd8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A8",
          "offset": "0xe0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_A0",
          "offset": "0xe8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_98",
          "offset": "0xf0",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_90",
          "offset": "0xf8",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_88",
          "offset": "0x100",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_80",
          "offset": "0x108",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_78",
          "offset": "0x110",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_70",
          "offset": "0x118",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_68",
          "offset": "0x120",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_60",
          "offset": "0x128",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_58",
          "offset": "0x130",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_50",
          "offset": "0x138",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_48",
          "offset": "0x140",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "var_40",
          "offset": "0x148",
          "size": "0x10",
          "type": "_OWORD"
        },
        {
          "name": "__saved_registers",
          "offset": "0x188",
          "size": "0x8",
          "type": "_QWORD"
        },
        {
          "name": "__return_address",
          "offset": "0x190",
          "size": "0x8",
          "type": "_UNKNOWN *"
        },
        {
          "name": "arg_8",
          "offset": "0x1a0",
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
          "type": "_QWORD *"
        },
        {
          "name": "arg2",
          "type": "__int64"
        }
      ]
    },
    "instruction_count": 300,
    "total_instructions": null,
    "cursor": {
      "next": 600
    }
  }
}
```
