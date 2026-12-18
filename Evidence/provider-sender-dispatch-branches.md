# Provider sender dispatch branches

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18.

```json
{
  "decompilation": {
    "data": [
      {
        "addr": "0x142B4EF20",
        "code": "unsigned __int64 __fastcall sub_142B4EF20(unsigned __int64 a1, __int64 a2)\n{\n  _QWORD *v3; // rdi\n  __int128 **v4; // rax\n  __int128 *v5; // r12\n  char v6; // r15\n  __int64 v7; // r14\n  __int16 v8; // bp\n  int v9; // ebx\n  _BYTE *v10; // rax\n  _BYTE *v11; // rax\n  __int64 v12; // rax\n  unsigned __int64 result; // rax\n  _BYTE v14[36]; // [rsp+0h] [rbp-1C8h] BYREF\n  _BYTE v15[7]; // [rsp+24h] [rbp-1A4h]\n  int v16; // [rsp+2Ch] [rbp-19Ch]\n  _BYTE v17[134]; // [rsp+3Ah] [rbp-18Eh] BYREF\n  __int128 v18; // [rsp+C0h] [rbp-108h]\n  _BYTE Src[168]; // [rsp+D0h] [rbp-F8h] BYREF\n  int v20; // [rsp+178h] [rbp-50h]\n  int v21; // [rsp+17Ch] [rbp-4Ch]\n  __int64 v22; // [rsp+188h] [rbp-40h]\n\n  *(_BYTE *)(a2 + 16) = *(_BYTE *)(a1 + 24); /*0x142b4ef4a*/\n  if ( *(_BYTE *)(a1 + 40) ) /*0x142b4ef4d*/\n  {\n    *(_DWORD *)qword_1539BAA28 = -559038242; /*0x142b4ef5a*/\n    if ( *(_BYTE *)(a1 + 40) ) /*0x142b4ef60*/\nLABEL_22:\n      sub_1408D2AB0(a1); /*0x142b4f1b7*/\n  }\n  v3 = *(_QWORD **)(a1 + 32); /*0x142b4ef6a*/\n  v4 = (__int128 **)v3[28]; /*0x142b4ef6e*/\n  if ( v4 != (__int128 **)v3[29] ) /*0x142b4ef7c*/\n  {\n    v5 = *v4; /*0x142b4ef7e*/\n    v18 = **v4; /*0x142b4ef86*/\n    v6 = *((_BYTE *)v5 + 16); /*0x142b4ef8e*/\n    *(_DWORD *)&v15[3] = *((_DWORD *)v5 + 5); /*0x142b4ef99*/\n    *(_DWORD *)v15 = *(_DWORD *)((char *)v5 + 17); /*0x142b4efa2*/\n    v7 = *((_QWORD *)v5 + 3); /*0x142b4efa6*/\n    v8 = *((_WORD *)v5 + 16); /*0x142b4efab*/\n    memcpy(v17, (char *)v5 + 34, sizeof(v17)); /*0x142b4efc1*/\n    v9 = *((_DWORD *)v5 + 42); /*0x142b4efc6*/\n    v16 = *((_DWORD *)v5 + 43); /*0x142b4efd6*/\n    goto LABEL_17; /*0x142b4efda*/\n  }\n  v10 = (_BYTE *)v3[15]; /*0x142b4efdf*/\n  if ( v10 ) /*0x142b4efe6*/\n  {\n    if ( *v10 ) /*0x142b4efec*/\n      goto LABEL_8; /*0x142b4efef*/\n    goto LABEL_7; /*0x142b4efef*/\n  }\n  *(_DWORD *)qword_1539A8528 = -559038242; /*0x142b4f18f*/\n  if ( !*(_BYTE *)v3[15] ) /*0x142b4f19c*/\nLABEL_7:\n    *(_DWORD *)qword_1539A8530 = -559038242; /*0x142b4eff1*/\nLABEL_8:\n  if ( !*(_QWORD *)(v3[17] + 24LL) ) /*0x142b4f005*/\n    goto LABEL_15; /*0x142b4f005*/\n  v11 = (_BYTE *)v3[15]; /*0x142b4f00c*/\n  if ( !v11 ) /*0x142b4f013*/\n  {\n    *(_DWORD *)qword_1539A8528 = -559038242; /*0x142b4f01c*/\n    v11 = (_BYTE *)v3[15]; /*0x142b4f022*/\n  }\n  if ( !*v11 ) /*0x142b4f026*/\n    *(_DWORD *)qword_1539A8530 = -559038242; /*0x142b4f032*/\n  v12 = *(_QWORD *)(v3[17] + 24LL); /*0x142b4f03f*/\n  if ( !v12 || (v9 = 3, *(_DWORD *)(v12 + 24) != 2) ) /*0x142b4f051*/\nLABEL_15:\n    v9 = 0; /*0x142b4f053*/\n  v7 = xmmword_1539DF030; /*0x142b4f055*/\n  v8 = WORD4(xmmword_1539DF030); /*0x142b4f05c*/\n  *(_DWORD *)Src = *(_DWORD *)((char *)&xmmword_1539DF030 + 10); /*0x142b4f069*/\n  *(_WORD *)&Src[4] = HIWORD(xmmword_1539DF030); /*0x142b4f077*/\n  memset(&Src[6], 0, 128); /*0x142b4f082*/\n  memcpy(v17, Src, sizeof(v17)); /*0x142b4f0d5*/\n  v6 = 0; /*0x142b4f0da*/\nLABEL_17:\n  *(_OWORD *)Src = v18; /*0x142b4f0dd*/\n  Src[16] = v6; /*0x142b4f0ed*/\n  *(_DWORD *)&Src[17] = *(_DWORD *)v15; /*0x142b4f0fd*/\n  *(_DWORD *)&Src[20] = *(_DWORD *)&v15[3]; /*0x142b4f104*/\n  *(_QWORD *)&Src[24] = v7; /*0x142b4f10b*/\n  *(_WORD *)&Src[32] = v8; /*0x142b4f113*/\n  memcpy(&Src[34], v17, 0x86u); /*0x142b4f12e*/\n  v20 = v9; /*0x142b4f133*/\n  v21 = v16; /*0x142b4f13e*/\n  sub_142B4E820(v3 + 4, Src, a2, 0); /*0x142b4f15a*/\n  result = (unsigned __int64)v14 ^ v22; /*0x142b4f167*/\n  if ( _security_cookie != ((unsigned __int64)v14 ^ v22) ) /*0x142b4f174*/\n  {\n    a1 = (unsigned __int64)v14 ^ v22; /*0x142b4f1af*/\n    goto LABEL_22; /*0x142b4f1af*/\n  }\n  return result; /*0x142b4f176*/\n}",
        "refs": [
          {
            "addr": "0x1539baa28",
            "name": "qword_1539BAA28"
          },
          {
            "addr": "0x1408d2ab0",
            "name": "sub_1408D2AB0"
          },
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          },
          {
            "addr": "0x1539a8528",
            "name": "qword_1539A8528"
          },
          {
            "addr": "0x1539a8530",
            "name": "qword_1539A8530"
          },
          {
            "addr": "0x1539df030",
            "name": "xmmword_1539DF030"
          },
          {
            "addr": "0x142b4e820",
            "name": "sub_142B4E820"
          },
          {
            "addr": "0x1538c5280",
            "name": "__security_cookie"
          }
        ]
      },
      {
        "addr": "0x142B4F1C0",
        "code": "__int64 *__fastcall sub_142B4F1C0(_QWORD *a1, __int64 a2)\n{\n  __int64 *result; // rax\n  __int64 v4; // rdx\n  _QWORD *v5; // rdi\n  __int64 v6; // r14\n  __int64 v7; // r15\n  __int64 v8; // rdx\n  int v9; // eax\n  _QWORD *v10; // r10\n  __int64 v11; // r8\n  __int64 v12; // r9\n  __int64 v13; // r8\n  _QWORD *v14; // rdx\n  unsigned __int64 v15; // r9\n  __int64 v16; // r10\n  __int64 v17; // r9\n  unsigned int v18; // r8d\n  __int64 v19; // r12\n  _QWORD *v20; // rbp\n  __int64 v21; // rdx\n  _BYTE Src[248]; // [rsp+20h] [rbp-F8h] BYREF\n\n  result = (__int64 *)a1[9]; /*0x142b4f1d3*/\n  if ( result ) /*0x142b4f1da*/\n  {\n    v4 = a1[10]; /*0x142b4f1e3*/\n    if ( v4 != a1[11] ) /*0x142b4f1eb*/\n      a1[11] = v4; /*0x142b4f1ed*/\n    v5 = a1 + 10; /*0x142b4f1f1*/\n    v6 = *result; /*0x142b4f1f5*/\n    v7 = result[1]; /*0x142b4f1f8*/\n    if ( *result != v7 ) /*0x142b4f1ff*/\n    {\n      do /*0x142b4f227*/\n      {\n        v8 = *(_QWORD *)(v6 + 8); /*0x142b4f22d*/\n        v9 = *(_DWORD *)(v6 + 16); /*0x142b4f231*/\n        v10 = (_QWORD *)(*(_QWORD *)(v8 + 72) /*0x142b4f24e*/\n                       + 8LL * ((((*(_DWORD *)(v8 + 80) - (unsigned int)*(_QWORD *)(v8 + 72)) >> 3) - 1) & 0xB845379));\n        v11 = *(_QWORD *)(v8 + 104); /*0x142b4f252*/\n        while ( *v10 != -1 ) /*0x142b4f267*/\n        {\n          v12 = 32LL * *v10; /*0x142b4f269*/\n          v10 = (_QWORD *)(v11 + v12); /*0x142b4f26d*/\n          if ( *(_DWORD *)(v11 + v12 + 8) == 193221497 ) /*0x142b4f27a*/\n          {\n            v13 = v12 + v11; /*0x142b4f27c*/\n            if ( *(_QWORD *)(v8 + 112) != v13 ) /*0x142b4f283*/\n            {\n              v14 = *(_QWORD **)(v13 + 16); /*0x142b4f285*/\n              if ( v14 ) /*0x142b4f28c*/\n              {\n                v15 = (v9 & 0x3FFFFu) >> 11; /*0x142b4f29b*/\n                v16 = v14[1]; /*0x142b4f29f*/\n                if ( v15 < (v14[2] - v16) >> 3 ) /*0x142b4f2b1*/\n                {\n                  v17 = *(_QWORD *)(v16 + 8 * v15); /*0x142b4f2b7*/\n                  if ( v17 ) /*0x142b4f2be*/\n                  {\n                    v18 = *(_DWORD *)(v17 + 4LL * (v9 & 0x7FF)); /*0x142b4f2d0*/\n                    if ( (v18 ^ v9 & 0xFFFC0000) <= 0x3FFFE ) /*0x142b4f2dc*/\n                    {\n                      v19 = *(_QWORD *)(v14[10] + ((v18 >> 4) & 0x3FF8)); /*0x142b4f2f2*/\n                      if ( v19 ) /*0x142b4f2f9*/\n                      {\n                        v20 = a1; /*0x142b4f31b*/\n                        memcpy(Src, (const void *)(v19 + 592LL * (v18 & 0x7F)), 0xB1u); /*0x142b4f321*/\n                        v21 = v20[11]; /*0x142b4f336*/\n                        if ( v21 == v20[12] ) /*0x142b4f341*/\n                        {\n                          sub_142B86D10(v5, v21, Src); /*0x142b4f212*/\n                          a1 = v20; /*0x142b4f217*/\n                        }\n                        else\n                        {\n                          memcpy((void *)v20[11], Src, 0xB8u); /*0x142b4f353*/\n                          a1 = v20; /*0x142b4f358*/\n                          v20[11] += 184LL; /*0x142b4f35b*/\n                        }\n                      }\n                    }\n                  }\n                }\n              }\n            }\n            break; /*0x142b4f364*/\n          }\n        }\n        v6 += 32; /*0x142b4f220*/\n      }\n      while ( v6 != v7 ); /*0x142b4f227*/\n    }\n    return (__int64 *)(*(__int64 (__fastcall **)(_QWORD *, _QWORD *, __int64))(*a1 + 56LL))(a1, v5, a2); /*0x142b4f376*/\n  }\n  return result; /*0x142b4f37d*/\n}",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          },
          {
            "addr": "0x142b86d10",
            "name": "sub_142B86D10"
          }
        ]
      }
    ],
    "next_offset": null,
    "total": 2,
    "stop_reason": "complete"
  },
  "assembly": [
    {
      "addr": "0x142B4EF20",
      "asm": {
        "name": "sub_142B4EF20",
        "start_ea": "0x142b4ef20",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b4ef20",
            "instruction": "push r15",
            "label": "sub_142B4EF20"
          },
          {
            "addr": "142b4ef22",
            "instruction": "push r14"
          },
          {
            "addr": "142b4ef24",
            "instruction": "push r12"
          },
          {
            "addr": "142b4ef26",
            "instruction": "push rsi"
          },
          {
            "addr": "142b4ef27",
            "instruction": "push rdi"
          },
          {
            "addr": "142b4ef28",
            "instruction": "push rbp"
          },
          {
            "addr": "142b4ef29",
            "instruction": "push rbx"
          },
          {
            "addr": "142b4ef2a",
            "instruction": "sub rsp, 190h"
          },
          {
            "addr": "142b4ef31",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "142b4ef34",
            "instruction": "mov rax, cs:__security_cookie",
            "refs": [
              {
                "addr": "0x1538c5280",
                "name": "__security_cookie"
              }
            ]
          },
          {
            "addr": "142b4ef3b",
            "instruction": "xor rax, rsp"
          },
          {
            "addr": "142b4ef3e",
            "instruction": "mov [rsp+1C8h+var_40], rax"
          },
          {
            "addr": "142b4ef46",
            "instruction": "movzx eax, byte ptr [rcx+18h]"
          },
          {
            "addr": "142b4ef4a",
            "instruction": "mov [rdx+10h], al"
          },
          {
            "addr": "142b4ef4d",
            "instruction": "cmp byte ptr [rcx+28h], 0"
          },
          {
            "addr": "142b4ef51",
            "instruction": "jz short loc_142B4EF6A",
            "refs": [
              {
                "addr": "0x142b4ef6a",
                "name": "loc_142B4EF6A"
              }
            ]
          },
          {
            "addr": "142b4ef53",
            "instruction": "mov rax, cs:qword_1539BAA28",
            "refs": [
              {
                "addr": "0x1539baa28",
                "name": "qword_1539BAA28"
              }
            ]
          },
          {
            "addr": "142b4ef5a",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "142b4ef60",
            "instruction": "cmp byte ptr [rcx+28h], 0"
          },
          {
            "addr": "142b4ef64",
            "instruction": "jnz loc_142B4F1B7",
            "refs": [
              {
                "addr": "0x142b4f1b7",
                "name": "loc_142B4F1B7"
              }
            ]
          },
          {
            "addr": "142b4ef6a",
            "instruction": "mov rdi, [rcx+20h]",
            "label": "loc_142B4EF6A"
          },
          {
            "addr": "142b4ef6e",
            "instruction": "mov rax, [rdi+0E0h]"
          },
          {
            "addr": "142b4ef75",
            "instruction": "cmp rax, [rdi+0E8h]"
          },
          {
            "addr": "142b4ef7c",
            "instruction": "jz short loc_142B4EFDF",
            "refs": [
              {
                "addr": "0x142b4efdf",
                "name": "loc_142B4EFDF"
              }
            ]
          },
          {
            "addr": "142b4ef7e",
            "instruction": "mov r12, [rax]"
          },
          {
            "addr": "142b4ef81",
            "instruction": "movups xmm0, xmmword ptr [r12]"
          },
          {
            "addr": "142b4ef86",
            "instruction": "movaps [rsp+1C8h+var_108], xmm0"
          },
          {
            "addr": "142b4ef8e",
            "instruction": "movzx r15d, byte ptr [r12+10h]"
          },
          {
            "addr": "142b4ef94",
            "instruction": "mov eax, [r12+14h]"
          },
          {
            "addr": "142b4ef99",
            "instruction": "mov [rsp+1C8h+var_1A1], eax"
          },
          {
            "addr": "142b4ef9d",
            "instruction": "mov eax, [r12+11h]"
          },
          {
            "addr": "142b4efa2",
            "instruction": "mov [rsp+24h], eax"
          },
          {
            "addr": "142b4efa6",
            "instruction": "mov r14, [r12+18h]"
          },
          {
            "addr": "142b4efab",
            "instruction": "movzx ebp, word ptr [r12+20h]"
          },
          {
            "addr": "142b4efb1",
            "instruction": "lea rdx, [r12+22h]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b4efb6",
            "instruction": "lea rcx, [rsp+1C8h+var_18E]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b4efbb",
            "instruction": "mov r8d, 86h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b4efc1",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b4efc6",
            "instruction": "mov ebx, [r12+0A8h]"
          },
          {
            "addr": "142b4efce",
            "instruction": "mov eax, [r12+0ACh]"
          },
          {
            "addr": "142b4efd6",
            "instruction": "mov [rsp+1C8h+var_19C], eax"
          },
          {
            "addr": "142b4efda",
            "instruction": "jmp loc_142B4F0DD",
            "refs": [
              {
                "addr": "0x142b4f0dd",
                "name": "loc_142B4F0DD"
              }
            ]
          },
          {
            "addr": "142b4efdf",
            "instruction": "mov rax, [rdi+78h]",
            "label": "loc_142B4EFDF"
          },
          {
            "addr": "142b4efe3",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4efe6",
            "instruction": "jz loc_142B4F188",
            "refs": [
              {
                "addr": "0x142b4f188",
                "name": "loc_142B4F188"
              }
            ]
          },
          {
            "addr": "142b4efec",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "142b4efef",
            "instruction": "jnz short loc_142B4EFFE",
            "refs": [
              {
                "addr": "0x142b4effe",
                "name": "loc_142B4EFFE"
              }
            ]
          },
          {
            "addr": "142b4eff1",
            "instruction": "mov rax, cs:qword_1539A8530",
            "label": "loc_142B4EFF1",
            "refs": [
              {
                "addr": "0x1539a8530",
                "name": "qword_1539A8530"
              }
            ]
          },
          {
            "addr": "142b4eff8",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "142b4effe",
            "instruction": "mov rax, [rdi+88h]",
            "label": "loc_142B4EFFE"
          },
          {
            "addr": "142b4f005",
            "instruction": "cmp qword ptr [rax+18h], 0"
          },
          {
            "addr": "142b4f00a",
            "instruction": "jz short loc_142B4F053",
            "refs": [
              {
                "addr": "0x142b4f053",
                "name": "loc_142B4F053"
              }
            ]
          },
          {
            "addr": "142b4f00c",
            "instruction": "mov rax, [rdi+78h]"
          },
          {
            "addr": "142b4f010",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4f013",
            "instruction": "jnz short loc_142B4F026",
            "refs": [
              {
                "addr": "0x142b4f026",
                "name": "loc_142B4F026"
              }
            ]
          },
          {
            "addr": "142b4f015",
            "instruction": "mov rax, cs:qword_1539A8528",
            "refs": [
              {
                "addr": "0x1539a8528",
                "name": "qword_1539A8528"
              }
            ]
          },
          {
            "addr": "142b4f01c",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "142b4f022",
            "instruction": "mov rax, [rdi+78h]"
          },
          {
            "addr": "142b4f026",
            "instruction": "cmp byte ptr [rax], 0",
            "label": "loc_142B4F026"
          },
          {
            "addr": "142b4f029",
            "instruction": "jnz short loc_142B4F038",
            "refs": [
              {
                "addr": "0x142b4f038",
                "name": "loc_142B4F038"
              }
            ]
          },
          {
            "addr": "142b4f02b",
            "instruction": "mov rax, cs:qword_1539A8530",
            "refs": [
              {
                "addr": "0x1539a8530",
                "name": "qword_1539A8530"
              }
            ]
          },
          {
            "addr": "142b4f032",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "142b4f038",
            "instruction": "mov rax, [rdi+88h]",
            "label": "loc_142B4F038"
          },
          {
            "addr": "142b4f03f",
            "instruction": "mov rax, [rax+18h]"
          },
          {
            "addr": "142b4f043",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4f046",
            "instruction": "jz short loc_142B4F053",
            "refs": [
              {
                "addr": "0x142b4f053",
                "name": "loc_142B4F053"
              }
            ]
          },
          {
            "addr": "142b4f048",
            "instruction": "mov ebx, 3"
          },
          {
            "addr": "142b4f04d",
            "instruction": "cmp dword ptr [rax+18h], 2"
          },
          {
            "addr": "142b4f051",
            "instruction": "jz short loc_142B4F055",
            "refs": [
              {
                "addr": "0x142b4f055",
                "name": "loc_142B4F055"
              }
            ]
          },
          {
            "addr": "142b4f053",
            "instruction": "xor ebx, ebx",
            "label": "loc_142B4F053"
          },
          {
            "addr": "142b4f055",
            "instruction": "mov r14, qword ptr cs:xmmword_1539DF030",
            "label": "loc_142B4F055",
            "refs": [
              {
                "addr": "0x1539df030",
                "name": "xmmword_1539DF030"
              }
            ]
          },
          {
            "addr": "142b4f05c",
            "instruction": "movzx ebp, word ptr cs:xmmword_1539DF030+8"
          },
          {
            "addr": "142b4f063",
            "instruction": "mov eax, dword ptr cs:xmmword_1539DF030+0Ah"
          },
          {
            "addr": "142b4f069",
            "instruction": "mov dword ptr [rsp+1C8h+Src], eax"
          },
          {
            "addr": "142b4f070",
            "instruction": "movzx eax, word ptr cs:xmmword_1539DF030+0Eh"
          },
          {
            "addr": "142b4f077",
            "instruction": "mov word ptr [rsp+1C8h+Src+4], ax"
          },
          {
            "addr": "142b4f07f",
            "instruction": "xorps xmm0, xmm0"
          },
          {
            "addr": "142b4f082",
            "instruction": "movups [rsp+1C8h+Src+6], xmm0"
          },
          {
            "addr": "142b4f08a",
            "instruction": "movups [rsp+1C8h+var_E2], xmm0"
          },
          {
            "addr": "142b4f092",
            "instruction": "movups [rsp+1C8h+var_D2], xmm0"
          },
          {
            "addr": "142b4f09a",
            "instruction": "movups [rsp+1C8h+var_C2], xmm0"
          },
          {
            "addr": "142b4f0a2",
            "instruction": "movups [rsp+1C8h+var_B2], xmm0"
          },
          {
            "addr": "142b4f0aa",
            "instruction": "movups [rsp+1C8h+var_A2], xmm0"
          },
          {
            "addr": "142b4f0b2",
            "instruction": "movups [rsp+1C8h+var_92], xmm0"
          },
          {
            "addr": "142b4f0ba",
            "instruction": "movups [rsp+1C8h+var_82], xmm0"
          },
          {
            "addr": "142b4f0c2",
            "instruction": "lea rcx, [rsp+1C8h+var_18E]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b4f0c7",
            "instruction": "lea rdx, [rsp+1C8h+Src]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b4f0cf",
            "instruction": "mov r8d, 86h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b4f0d5",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b4f0da",
            "instruction": "xor r15d, r15d"
          },
          {
            "addr": "142b4f0dd",
            "instruction": "movaps xmm0, [rsp+1C8h+var_108]",
            "label": "loc_142B4F0DD"
          },
          {
            "addr": "142b4f0e5",
            "instruction": "movaps [rsp+1C8h+Src], xmm0"
          },
          {
            "addr": "142b4f0ed",
            "instruction": "mov [rsp+1C8h+var_E8], r15b"
          },
          {
            "addr": "142b4f0f5",
            "instruction": "mov eax, [rsp+24h]"
          },
          {
            "addr": "142b4f0f9",
            "instruction": "mov ecx, [rsp+1C8h+var_1A1]"
          },
          {
            "addr": "142b4f0fd",
            "instruction": "mov [rsp+1C8h+var_E7], eax"
          },
          {
            "addr": "142b4f104",
            "instruction": "mov [rsp+1C8h+var_E7+3], ecx"
          },
          {
            "addr": "142b4f10b",
            "instruction": "mov qword ptr [rsp+1C8h+var_E2+2], r14"
          },
          {
            "addr": "142b4f113",
            "instruction": "mov word ptr [rsp+1C8h+var_E2+0Ah], bp"
          },
          {
            "addr": "142b4f11b",
            "instruction": "lea rcx, [rsp+1C8h+var_E2+0Ch]; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b4f123",
            "instruction": "lea rdx, [rsp+1C8h+var_18E]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b4f128",
            "instruction": "mov r8d, 86h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b4f12e",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b4f133",
            "instruction": "mov [rsp+1C8h+var_50], ebx"
          },
          {
            "addr": "142b4f13a",
            "instruction": "mov eax, [rsp+1C8h+var_19C]"
          },
          {
            "addr": "142b4f13e",
            "instruction": "mov [rsp+1C8h+var_4C], eax"
          },
          {
            "addr": "142b4f145",
            "instruction": "add rdi, 20h ; ' '"
          },
          {
            "addr": "142b4f149",
            "instruction": "lea rdx, [rsp+1C8h+Src]"
          },
          {
            "addr": "142b4f151",
            "instruction": "mov rcx, rdi"
          },
          {
            "addr": "142b4f154",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4f157",
            "instruction": "xor r9d, r9d"
          },
          {
            "addr": "142b4f15a",
            "instruction": "call sub_142B4E820",
            "refs": [
              {
                "addr": "0x142b4e820",
                "name": "sub_142B4E820"
              }
            ]
          },
          {
            "addr": "142b4f15f",
            "instruction": "mov rax, [rsp+1C8h+var_40]"
          },
          {
            "addr": "142b4f167",
            "instruction": "xor rax, rsp"
          },
          {
            "addr": "142b4f16a",
            "instruction": "mov rcx, cs:__security_cookie",
            "refs": [
              {
                "addr": "0x1538c5280",
                "name": "__security_cookie"
              }
            ]
          },
          {
            "addr": "142b4f171",
            "instruction": "cmp rcx, rax"
          },
          {
            "addr": "142b4f174",
            "instruction": "jnz short loc_142B4F1A7",
            "refs": [
              {
                "addr": "0x142b4f1a7",
                "name": "loc_142B4F1A7"
              }
            ]
          },
          {
            "addr": "142b4f176",
            "instruction": "add rsp, 190h"
          },
          {
            "addr": "142b4f17d",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b4f17e",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b4f17f",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b4f180",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b4f181",
            "instruction": "pop r12"
          },
          {
            "addr": "142b4f183",
            "instruction": "pop r14"
          },
          {
            "addr": "142b4f185",
            "instruction": "pop r15"
          },
          {
            "addr": "142b4f187",
            "instruction": "retn"
          },
          {
            "addr": "142b4f188",
            "instruction": "mov rax, cs:qword_1539A8528",
            "label": "loc_142B4F188",
            "refs": [
              {
                "addr": "0x1539a8528",
                "name": "qword_1539A8528"
              }
            ]
          },
          {
            "addr": "142b4f18f",
            "instruction": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "142b4f195",
            "instruction": "mov rax, [rdi+78h]"
          },
          {
            "addr": "142b4f199",
            "instruction": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "142b4f19c",
            "instruction": "jz loc_142B4EFF1",
            "refs": [
              {
                "addr": "0x142b4eff1",
                "name": "loc_142B4EFF1"
              }
            ]
          },
          {
            "addr": "142b4f1a2",
            "instruction": "jmp loc_142B4EFFE",
            "refs": [
              {
                "addr": "0x142b4effe",
                "name": "loc_142B4EFFE"
              }
            ]
          },
          {
            "addr": "142b4f1a7",
            "instruction": "mov rcx, [rsp+1C8h+var_40]",
            "label": "loc_142B4F1A7"
          },
          {
            "addr": "142b4f1af",
            "instruction": "xor rcx, rsp; StackCookie",
            "comments": [
              "StackCookie"
            ]
          },
          {
            "addr": "142b4f1b2",
            "instruction": "call __security_check_cookie",
            "refs": [
              {
                "addr": "0x1500c4870",
                "name": "__security_check_cookie"
              }
            ]
          },
          {
            "addr": "142b4f1b7",
            "instruction": "call sub_1408D2AB0",
            "label": "loc_142B4F1B7",
            "refs": [
              {
                "addr": "0x1408d2ab0",
                "name": "sub_1408D2AB0"
              }
            ]
          }
        ],
        "stack_frame": [
          {
            "name": "var_1A1",
            "offset": "0x27",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_19C",
            "offset": "0x2c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_18E",
            "offset": "0x3a",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_108",
            "offset": "0xc0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "Src",
            "offset": "0xd0",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_E8",
            "offset": "0xe0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_E7",
            "offset": "0xe1",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_E2",
            "offset": "0xe6",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_D2",
            "offset": "0xf6",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_C2",
            "offset": "0x106",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_B2",
            "offset": "0x116",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_A2",
            "offset": "0x126",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_92",
            "offset": "0x136",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_82",
            "offset": "0x146",
            "size": "0x10",
            "type": "_OWORD"
          },
          {
            "name": "var_50",
            "offset": "0x178",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_4C",
            "offset": "0x17c",
            "size": "0x4",
            "type": "_DWORD"
          },
          {
            "name": "var_40",
            "offset": "0x188",
            "size": "0x8",
            "type": "_QWORD"
          },
          {
            "name": "__return_address",
            "offset": "0x1c8",
            "size": "0x8",
            "type": "_UNKNOWN *"
          }
        ],
        "return_type": "unsigned __int64",
        "arguments": [
          {
            "name": "arg0",
            "type": "unsigned __int64"
          },
          {
            "name": "arg1",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 136,
      "total_instructions": 136,
      "cursor": {
        "done": true
      }
    },
    {
      "addr": "0x142B4F1C0",
      "asm": {
        "name": "sub_142B4F1C0",
        "start_ea": "0x142b4f1c0",
        "segment": ".text",
        "lines": [
          {
            "addr": "142b4f1c0",
            "instruction": "push r15",
            "label": "sub_142B4F1C0"
          },
          {
            "addr": "142b4f1c2",
            "instruction": "push r14"
          },
          {
            "addr": "142b4f1c4",
            "instruction": "push r13"
          },
          {
            "addr": "142b4f1c6",
            "instruction": "push r12"
          },
          {
            "addr": "142b4f1c8",
            "instruction": "push rsi"
          },
          {
            "addr": "142b4f1c9",
            "instruction": "push rdi"
          },
          {
            "addr": "142b4f1ca",
            "instruction": "push rbp"
          },
          {
            "addr": "142b4f1cb",
            "instruction": "push rbx"
          },
          {
            "addr": "142b4f1cc",
            "instruction": "sub rsp, 0D8h"
          },
          {
            "addr": "142b4f1d3",
            "instruction": "mov rax, [rcx+48h]"
          },
          {
            "addr": "142b4f1d7",
            "instruction": "test rax, rax"
          },
          {
            "addr": "142b4f1da",
            "instruction": "jz loc_142B4F37D",
            "refs": [
              {
                "addr": "0x142b4f37d",
                "name": "loc_142B4F37D"
              }
            ]
          },
          {
            "addr": "142b4f1e0",
            "instruction": "mov rsi, rdx"
          },
          {
            "addr": "142b4f1e3",
            "instruction": "mov rdx, [rcx+50h]"
          },
          {
            "addr": "142b4f1e7",
            "instruction": "cmp rdx, [rcx+58h]"
          },
          {
            "addr": "142b4f1eb",
            "instruction": "jz short loc_142B4F1F1",
            "refs": [
              {
                "addr": "0x142b4f1f1",
                "name": "loc_142B4F1F1"
              }
            ]
          },
          {
            "addr": "142b4f1ed",
            "instruction": "mov [rcx+58h], rdx"
          },
          {
            "addr": "142b4f1f1",
            "instruction": "lea rdi, [rcx+50h]",
            "label": "loc_142B4F1F1"
          },
          {
            "addr": "142b4f1f5",
            "instruction": "mov r14, [rax]"
          },
          {
            "addr": "142b4f1f8",
            "instruction": "mov r15, [rax+8]"
          },
          {
            "addr": "142b4f1fc",
            "instruction": "cmp r14, r15"
          },
          {
            "addr": "142b4f1ff",
            "instruction": "jz loc_142B4F369",
            "refs": [
              {
                "addr": "0x142b4f369",
                "name": "loc_142B4F369"
              }
            ]
          },
          {
            "addr": "142b4f205",
            "instruction": "lea rbx, [rsp+118h+Src]"
          },
          {
            "addr": "142b4f20a",
            "instruction": "jmp short loc_142B4F22D",
            "refs": [
              {
                "addr": "0x142b4f22d",
                "name": "loc_142B4F22D"
              }
            ]
          },
          {
            "addr": "142b4f20c",
            "instruction": "mov rcx, rdi",
            "label": "loc_142B4F20C"
          },
          {
            "addr": "142b4f20f",
            "instruction": "mov r8, rbx"
          },
          {
            "addr": "142b4f212",
            "instruction": "call sub_142B86D10",
            "refs": [
              {
                "addr": "0x142b86d10",
                "name": "sub_142B86D10"
              }
            ]
          },
          {
            "addr": "142b4f217",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "142b4f21a",
            "instruction": "nop word ptr [rax+rax+00h]"
          },
          {
            "addr": "142b4f220",
            "instruction": "add r14, 20h ; ' '",
            "label": "loc_142B4F220"
          },
          {
            "addr": "142b4f224",
            "instruction": "cmp r14, r15"
          },
          {
            "addr": "142b4f227",
            "instruction": "jz loc_142B4F369",
            "refs": [
              {
                "addr": "0x142b4f369",
                "name": "loc_142B4F369"
              }
            ]
          },
          {
            "addr": "142b4f22d",
            "instruction": "mov rdx, [r14+8]",
            "label": "loc_142B4F22D"
          },
          {
            "addr": "142b4f231",
            "instruction": "mov eax, [r14+10h]"
          },
          {
            "addr": "142b4f235",
            "instruction": "mov r8d, [rdx+50h]"
          },
          {
            "addr": "142b4f239",
            "instruction": "mov r9, [rdx+48h]"
          },
          {
            "addr": "142b4f23d",
            "instruction": "sub r8d, r9d"
          },
          {
            "addr": "142b4f240",
            "instruction": "shr r8d, 3"
          },
          {
            "addr": "142b4f244",
            "instruction": "dec r8d"
          },
          {
            "addr": "142b4f247",
            "instruction": "and r8d, 0B845379h"
          },
          {
            "addr": "142b4f24e",
            "instruction": "lea r10, [r9+r8*8]"
          },
          {
            "addr": "142b4f252",
            "instruction": "mov r8, [rdx+68h]"
          },
          {
            "addr": "142b4f256",
            "instruction": "nop word ptr [rax+rax+00000000h]"
          },
          {
            "addr": "142b4f260",
            "instruction": "mov r9, [r10]",
            "label": "loc_142B4F260"
          },
          {
            "addr": "142b4f263",
            "instruction": "cmp r9, 0FFFFFFFFFFFFFFFFh"
          },
          {
            "addr": "142b4f267",
            "instruction": "jz short loc_142B4F220",
            "refs": [
              {
                "addr": "0x142b4f220",
                "name": "loc_142B4F220"
              }
            ]
          },
          {
            "addr": "142b4f269",
            "instruction": "shl r9, 5"
          },
          {
            "addr": "142b4f26d",
            "instruction": "lea r10, [r8+r9]"
          },
          {
            "addr": "142b4f271",
            "instruction": "cmp dword ptr [r8+r9+8], 0B845379h"
          },
          {
            "addr": "142b4f27a",
            "instruction": "jnz short loc_142B4F260",
            "refs": [
              {
                "addr": "0x142b4f260",
                "name": "loc_142B4F260"
              }
            ]
          },
          {
            "addr": "142b4f27c",
            "instruction": "add r8, r9"
          },
          {
            "addr": "142b4f27f",
            "instruction": "cmp [rdx+70h], r8"
          },
          {
            "addr": "142b4f283",
            "instruction": "jz short loc_142B4F220",
            "refs": [
              {
                "addr": "0x142b4f220",
                "name": "loc_142B4F220"
              }
            ]
          },
          {
            "addr": "142b4f285",
            "instruction": "mov rdx, [r8+10h]"
          },
          {
            "addr": "142b4f289",
            "instruction": "test rdx, rdx"
          },
          {
            "addr": "142b4f28c",
            "instruction": "jz short loc_142B4F220",
            "refs": [
              {
                "addr": "0x142b4f220",
                "name": "loc_142B4F220"
              }
            ]
          },
          {
            "addr": "142b4f28e",
            "instruction": "mov r8d, eax"
          },
          {
            "addr": "142b4f291",
            "instruction": "and r8d, 3FFFFh"
          },
          {
            "addr": "142b4f298",
            "instruction": "mov r9d, r8d"
          },
          {
            "addr": "142b4f29b",
            "instruction": "shr r9d, 0Bh"
          },
          {
            "addr": "142b4f29f",
            "instruction": "mov r10, [rdx+8]"
          },
          {
            "addr": "142b4f2a3",
            "instruction": "mov r11, [rdx+10h]"
          },
          {
            "addr": "142b4f2a7",
            "instruction": "sub r11, r10"
          },
          {
            "addr": "142b4f2aa",
            "instruction": "sar r11, 3"
          },
          {
            "addr": "142b4f2ae",
            "instruction": "cmp r9, r11"
          },
          {
            "addr": "142b4f2b1",
            "instruction": "jnb loc_142B4F220",
            "refs": [
              {
                "addr": "0x142b4f220",
                "name": "loc_142B4F220"
              }
            ]
          },
          {
            "addr": "142b4f2b7",
            "instruction": "mov r9, [r10+r9*8]"
          },
          {
            "addr": "142b4f2bb",
            "instruction": "test r9, r9"
          },
          {
            "addr": "142b4f2be",
            "instruction": "jz loc_142B4F220",
            "refs": [
              {
                "addr": "0x142b4f220",
                "name": "loc_142B4F220"
              }
            ]
          },
          {
            "addr": "142b4f2c4",
            "instruction": "and r8d, 7FFh"
          },
          {
            "addr": "142b4f2cb",
            "instruction": "and eax, 0FFFC0000h"
          },
          {
            "addr": "142b4f2d0",
            "instruction": "mov r8d, [r9+r8*4]"
          },
          {
            "addr": "142b4f2d4",
            "instruction": "xor eax, r8d"
          },
          {
            "addr": "142b4f2d7",
            "instruction": "cmp eax, 3FFFEh"
          },
          {
            "addr": "142b4f2dc",
            "instruction": "ja loc_142B4F220",
            "refs": [
              {
                "addr": "0x142b4f220",
                "name": "loc_142B4F220"
              }
            ]
          },
          {
            "addr": "142b4f2e2",
            "instruction": "mov rax, [rdx+50h]"
          },
          {
            "addr": "142b4f2e6",
            "instruction": "mov edx, r8d"
          },
          {
            "addr": "142b4f2e9",
            "instruction": "shr edx, 4"
          },
          {
            "addr": "142b4f2ec",
            "instruction": "and edx, 3FF8h"
          },
          {
            "addr": "142b4f2f2",
            "instruction": "mov r12, [rax+rdx]"
          },
          {
            "addr": "142b4f2f6",
            "instruction": "test r12, r12"
          },
          {
            "addr": "142b4f2f9",
            "instruction": "jz loc_142B4F220",
            "refs": [
              {
                "addr": "0x142b4f220",
                "name": "loc_142B4F220"
              }
            ]
          },
          {
            "addr": "142b4f2ff",
            "instruction": "and r8d, 3FFFFh"
          },
          {
            "addr": "142b4f306",
            "instruction": "and r8d, 7Fh"
          },
          {
            "addr": "142b4f30a",
            "instruction": "imul r13, r8, 250h"
          },
          {
            "addr": "142b4f311",
            "instruction": "lea rdx, [r12+r13]; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b4f315",
            "instruction": "mov r8d, 0B0h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b4f31b",
            "instruction": "mov rbp, rcx"
          },
          {
            "addr": "142b4f31e",
            "instruction": "mov rcx, rbx; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b4f321",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b4f326",
            "instruction": "movzx eax, byte ptr [r12+r13+0B0h]"
          },
          {
            "addr": "142b4f32f",
            "instruction": "mov [rsp+118h+var_48], al"
          },
          {
            "addr": "142b4f336",
            "instruction": "mov rdx, [rbp+58h]"
          },
          {
            "addr": "142b4f33a",
            "instruction": "mov r12, rbp"
          },
          {
            "addr": "142b4f33d",
            "instruction": "cmp rdx, [rbp+60h]"
          },
          {
            "addr": "142b4f341",
            "instruction": "jz loc_142B4F20C",
            "refs": [
              {
                "addr": "0x142b4f20c",
                "name": "loc_142B4F20C"
              }
            ]
          },
          {
            "addr": "142b4f347",
            "instruction": "mov r8d, 0B8h; Size",
            "comments": [
              "Size"
            ]
          },
          {
            "addr": "142b4f34d",
            "instruction": "mov rcx, rdx; void *",
            "comments": [
              "void *"
            ]
          },
          {
            "addr": "142b4f350",
            "instruction": "mov rdx, rbx; Src",
            "comments": [
              "Src"
            ]
          },
          {
            "addr": "142b4f353",
            "instruction": "call memcpy",
            "refs": [
              {
                "addr": "0x1500cbf30",
                "name": "memcpy"
              }
            ]
          },
          {
            "addr": "142b4f358",
            "instruction": "mov rcx, r12"
          },
          {
            "addr": "142b4f35b",
            "instruction": "add qword ptr [r12+58h], 0B8h"
          },
          {
            "addr": "142b4f364",
            "instruction": "jmp loc_142B4F220",
            "refs": [
              {
                "addr": "0x142b4f220",
                "name": "loc_142B4F220"
              }
            ]
          },
          {
            "addr": "142b4f369",
            "instruction": "mov rax, [rcx]",
            "label": "loc_142B4F369"
          },
          {
            "addr": "142b4f36c",
            "instruction": "mov rax, [rax+38h]"
          },
          {
            "addr": "142b4f370",
            "instruction": "mov rdx, rdi"
          },
          {
            "addr": "142b4f373",
            "instruction": "mov r8, rsi"
          },
          {
            "addr": "142b4f376",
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
            "addr": "142b4f37c",
            "instruction": "nop"
          },
          {
            "addr": "142b4f37d",
            "instruction": "add rsp, 0D8h",
            "label": "loc_142B4F37D"
          },
          {
            "addr": "142b4f384",
            "instruction": "pop rbx"
          },
          {
            "addr": "142b4f385",
            "instruction": "pop rbp"
          },
          {
            "addr": "142b4f386",
            "instruction": "pop rdi"
          },
          {
            "addr": "142b4f387",
            "instruction": "pop rsi"
          },
          {
            "addr": "142b4f388",
            "instruction": "pop r12"
          },
          {
            "addr": "142b4f38a",
            "instruction": "pop r13"
          },
          {
            "addr": "142b4f38c",
            "instruction": "pop r14"
          },
          {
            "addr": "142b4f38e",
            "instruction": "pop r15"
          },
          {
            "addr": "142b4f390",
            "instruction": "retn"
          }
        ],
        "stack_frame": [
          {
            "name": "Src",
            "offset": "0x20",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "var_48",
            "offset": "0xd0",
            "size": "0x1",
            "type": "_BYTE"
          },
          {
            "name": "__return_address",
            "offset": "0x118",
            "size": "0x8",
            "type": "_UNKNOWN *"
          }
        ],
        "return_type": "__int64 *",
        "arguments": [
          {
            "name": "arg0",
            "type": "_QWORD *"
          },
          {
            "name": "arg1",
            "type": "__int64"
          }
        ]
      },
      "instruction_count": 119,
      "total_instructions": 119,
      "cursor": {
        "done": true
      }
    }
  ]
}
```
