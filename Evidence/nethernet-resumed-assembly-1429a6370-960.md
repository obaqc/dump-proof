# LAN dispatcher assembly 0x1429A6370 offset 960

Windows Client 26.70.i64; AMD64; IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x1429a6370",
  "asm": {
    "name": "sub_1429A6370",
    "start_ea": "0x1429a6370",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429a74d6",
        "instruction": "call sub_140073230",
        "refs": [
          {
            "addr": "0x140073230",
            "name": "sub_140073230"
          }
        ]
      },
      {
        "addr": "1429a74db",
        "instruction": "mov rcx, [rbp+2C0h+var_68]"
      },
      {
        "addr": "1429a74e2",
        "instruction": "mov ebx, eax"
      },
      {
        "addr": "1429a74e4",
        "instruction": "xor bl, 1"
      },
      {
        "addr": "1429a74e7",
        "instruction": "cmp rcx, [rsi+340h]",
        "label": "loc_1429A74E7"
      },
      {
        "addr": "1429a74ee",
        "instruction": "jnz short loc_1429A7515",
        "refs": [
          {
            "addr": "0x1429a7515",
            "name": "loc_1429A7515"
          }
        ]
      },
      {
        "addr": "1429a74f0",
        "instruction": "cmp byte ptr [r15+50h], 1"
      },
      {
        "addr": "1429a74f5",
        "instruction": "jnz short loc_1429A7515",
        "refs": [
          {
            "addr": "0x1429a7515",
            "name": "loc_1429A7515"
          }
        ]
      },
      {
        "addr": "1429a74f7",
        "instruction": "cmp r12, [r15+40h]"
      },
      {
        "addr": "1429a74fb",
        "instruction": "jnz short loc_1429A7515",
        "refs": [
          {
            "addr": "0x1429a7515",
            "name": "loc_1429A7515"
          }
        ]
      },
      {
        "addr": "1429a74fd",
        "instruction": "cmp byte ptr [r15+38h], 1"
      },
      {
        "addr": "1429a7502",
        "instruction": "jnz short loc_1429A7515",
        "refs": [
          {
            "addr": "0x1429a7515",
            "name": "loc_1429A7515"
          }
        ]
      },
      {
        "addr": "1429a7504",
        "instruction": "cmp r14, [r15+28h]"
      },
      {
        "addr": "1429a7508",
        "instruction": "setz al"
      },
      {
        "addr": "1429a750b",
        "instruction": "not bl"
      },
      {
        "addr": "1429a750d",
        "instruction": "test bl, al"
      },
      {
        "addr": "1429a750f",
        "instruction": "jnz loc_1429A77CF",
        "refs": [
          {
            "addr": "0x1429a77cf",
            "name": "loc_1429A77CF"
          }
        ]
      },
      {
        "addr": "1429a7515",
        "instruction": "mov [rbp+2C0h+var_170], 0",
        "label": "loc_1429A7515"
      },
      {
        "addr": "1429a751c",
        "instruction": "mov [rbp+2C0h+var_100], 0"
      },
      {
        "addr": "1429a7523",
        "instruction": "lea rax, aRejectingAckTh; \"rejecting ACK that does not match its p\"...",
        "refs": [
          {
            "addr": "0x1508de89b",
            "name": "aRejectingAckTh",
            "string": "rejecting ACK that does not match its pending message"
          }
        ]
      },
      {
        "addr": "1429a752a",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8], rax",
        "label": "loc_1429A752A"
      },
      {
        "addr": "1429a7531",
        "instruction": "mov qword ptr [rbp+2C0h+var_F8+8], 35h ; '5'"
      },
      {
        "addr": "1429a753c",
        "instruction": "mov ecx, 35h ; '5'"
      },
      {
        "addr": "1429a7541",
        "instruction": "jmp loc_1429A780D",
        "refs": [
          {
            "addr": "0x1429a780d",
            "name": "loc_1429A780D"
          }
        ]
      },
      {
        "addr": "1429a7546",
        "instruction": "xorps xmm0, xmm0",
        "label": "loc_1429A7546"
      },
      {
        "addr": "1429a7549",
        "instruction": "movaps [rbp+2C0h+var_C0], xmm0"
      },
      {
        "addr": "1429a7550",
        "instruction": "movaps [rbp+2C0h+var_D0], xmm0"
      },
      {
        "addr": "1429a7557",
        "instruction": "movaps [rbp+2C0h+var_E0], xmm0"
      },
      {
        "addr": "1429a755e",
        "instruction": "lea rdx, [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a7562",
        "instruction": "lea r8, [rbp+2C0h+var_218]"
      },
      {
        "addr": "1429a7569",
        "instruction": "lea r9, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a7570",
        "instruction": "lea rcx, [rsi+328h]"
      },
      {
        "addr": "1429a7577",
        "instruction": "call sub_1429A5250",
        "refs": [
          {
            "addr": "0x1429a5250",
            "name": "sub_1429A5250"
          }
        ]
      },
      {
        "addr": "1429a757c",
        "instruction": "mov r9, qword ptr [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a7580",
        "instruction": "mov [rbp+2C0h+var_220], r9"
      },
      {
        "addr": "1429a7587",
        "instruction": "mov rcx, [r9+58h]",
        "label": "loc_1429A7587"
      },
      {
        "addr": "1429a758b",
        "instruction": "mov rax, r15"
      },
      {
        "addr": "1429a758e",
        "instruction": "sub rax, rcx"
      },
      {
        "addr": "1429a7591",
        "instruction": "jbe short loc_1429A75B8",
        "refs": [
          {
            "addr": "0x1429a75b8",
            "name": "loc_1429A75B8"
          }
        ]
      },
      {
        "addr": "1429a7593",
        "instruction": "lea rcx, [r9+60h]"
      },
      {
        "addr": "1429a7597",
        "instruction": "cmp rax, 100h"
      },
      {
        "addr": "1429a759d",
        "instruction": "mov edx, 100h"
      },
      {
        "addr": "1429a75a2",
        "instruction": "cmovb rdx, rax"
      },
      {
        "addr": "1429a75a6",
        "instruction": "mov r14, r9"
      },
      {
        "addr": "1429a75a9",
        "instruction": "call sub_142968A40",
        "refs": [
          {
            "addr": "0x142968a40",
            "name": "sub_142968A40"
          }
        ]
      },
      {
        "addr": "1429a75ae",
        "instruction": "mov r9, r14"
      },
      {
        "addr": "1429a75b1",
        "instruction": "mov [r14+58h], r15"
      },
      {
        "addr": "1429a75b5",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "1429a75b8",
        "instruction": "sub rcx, r15",
        "label": "loc_1429A75B8"
      },
      {
        "addr": "1429a75bb",
        "instruction": "cmp rcx, 100h"
      },
      {
        "addr": "1429a75c2",
        "instruction": "jnb loc_1429A77B5",
        "refs": [
          {
            "addr": "0x1429a77b5",
            "name": "loc_1429A77B5"
          }
        ]
      },
      {
        "addr": "1429a75c8",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "1429a75cb",
        "instruction": "shr rax, 6"
      },
      {
        "addr": "1429a75cf",
        "instruction": "mov rdx, [r9+rax*8+60h]"
      },
      {
        "addr": "1429a75d4",
        "instruction": "mov r8d, 1"
      },
      {
        "addr": "1429a75da",
        "instruction": "shl r8, cl"
      },
      {
        "addr": "1429a75dd",
        "instruction": "mov [rbp+2C0h+var_278], r8"
      },
      {
        "addr": "1429a75e1",
        "instruction": "mov [rbp+2C0h+var_280], rdx"
      },
      {
        "addr": "1429a75e5",
        "instruction": "bts rdx, rcx"
      },
      {
        "addr": "1429a75e9",
        "instruction": "mov [r9+rax*8+60h], rdx"
      },
      {
        "addr": "1429a75ee",
        "instruction": "mov rax, [rbp+2C0h+var_60]"
      },
      {
        "addr": "1429a75f5",
        "instruction": "mov [r9+80h], rax"
      },
      {
        "addr": "1429a75fc",
        "instruction": "mov [rbp+2C0h+var_170], 0"
      },
      {
        "addr": "1429a7603",
        "instruction": "mov [rbp+2C0h+var_100], 0"
      },
      {
        "addr": "1429a760a",
        "instruction": "xorps xmm6, xmm6"
      },
      {
        "addr": "1429a760d",
        "instruction": "movups [rbp+2C0h+var_F8], xmm6"
      },
      {
        "addr": "1429a7614",
        "instruction": "mov rax, [rbp+2C0h+var_E8]"
      },
      {
        "addr": "1429a761b",
        "instruction": "mov [rbp+2C0h+var_2B8], rax"
      },
      {
        "addr": "1429a761f",
        "instruction": "mov [rbp+2C0h+var_2A8], 1"
      },
      {
        "addr": "1429a7623",
        "instruction": "mov [rbp+2C0h+var_2A0], r12"
      },
      {
        "addr": "1429a7627",
        "instruction": "mov [rbp+2C0h+var_290], 1"
      },
      {
        "addr": "1429a762b",
        "instruction": "mov [rsp+340h+var_320], r15",
        "label": "loc_1429A762B"
      },
      {
        "addr": "1429a7630",
        "instruction": "lea rcx, [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a7634",
        "instruction": "lea rdx, [rbp+2C0h+var_2B8]"
      },
      {
        "addr": "1429a7638",
        "instruction": "lea r8, [rbp+2C0h+var_2A0]"
      },
      {
        "addr": "1429a763c",
        "instruction": "mov r9, [rbp+2C0h+var_68]"
      },
      {
        "addr": "1429a7643",
        "instruction": "call sub_1429641A0",
        "refs": [
          {
            "addr": "0x1429641a0",
            "name": "sub_1429641A0"
          }
        ]
      },
      {
        "addr": "1429a7648",
        "instruction": "nop"
      },
      {
        "addr": "1429a7649",
        "instruction": "movaps [rbp+2C0h+var_D0], xmm6"
      },
      {
        "addr": "1429a7650",
        "instruction": "movaps [rbp+2C0h+var_E0], xmm6"
      },
      {
        "addr": "1429a7657",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429a765e",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429a7661",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429a7665",
        "instruction": "mov edx, 30h ; '0'"
      },
      {
        "addr": "1429a766a",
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
        "addr": "1429a7670",
        "instruction": "nop"
      },
      {
        "addr": "1429a7671",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "1429a7674",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429a7677",
        "instruction": "jz loc_1429A7847",
        "refs": [
          {
            "addr": "0x1429a7847",
            "name": "loc_1429A7847"
          }
        ]
      },
      {
        "addr": "1429a767d",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0], r14",
        "label": "loc_1429A767D"
      },
      {
        "addr": "1429a7684",
        "instruction": "mov qword ptr [rbp+2C0h+var_D0], 2Ch ; ','"
      },
      {
        "addr": "1429a768f",
        "instruction": "mov qword ptr [rbp+2C0h+var_D0+8], 2Fh ; '/'"
      },
      {
        "addr": "1429a769a",
        "instruction": "movups xmm0, [rbp+2C0h+var_270]"
      },
      {
        "addr": "1429a769e",
        "instruction": "movups xmm1, xmmword ptr [rbp+2C0h+var_260]"
      },
      {
        "addr": "1429a76a2",
        "instruction": "movups xmm2, xmmword ptr [rbp+2C0h+var_260+0Ch]"
      },
      {
        "addr": "1429a76a6",
        "instruction": "movups xmmword ptr [r14+1Ch], xmm2"
      },
      {
        "addr": "1429a76ab",
        "instruction": "movups xmmword ptr [r14+10h], xmm1"
      },
      {
        "addr": "1429a76b0",
        "instruction": "movups xmmword ptr [r14], xmm0"
      },
      {
        "addr": "1429a76b4",
        "instruction": "mov byte ptr [r14+2Ch], 0"
      },
      {
        "addr": "1429a76b9",
        "instruction": "lea rcx, [rbp+2C0h+var_C0]"
      },
      {
        "addr": "1429a76c0",
        "instruction": "mov rdx, rdi",
        "label": "loc_1429A76C0"
      },
      {
        "addr": "1429a76c3",
        "instruction": "call sub_14006F440",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "1429a76c8",
        "instruction": "nop"
      },
      {
        "addr": "1429a76c9",
        "instruction": "lea rcx, [rbp+2C0h+var_1E0]",
        "label": "loc_1429A76C9"
      },
      {
        "addr": "1429a76d0",
        "instruction": "lea rdx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a76d7",
        "instruction": "call sub_14299F170",
        "refs": [
          {
            "addr": "0x14299f170",
            "name": "sub_14299F170"
          }
        ]
      },
      {
        "addr": "1429a76dc",
        "instruction": "nop"
      },
      {
        "addr": "1429a76dd",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a76e4",
        "instruction": "call sub_14020EFF0",
        "refs": [
          {
            "addr": "0x14020eff0",
            "name": "sub_14020EFF0"
          }
        ]
      },
      {
        "addr": "1429a76e9",
        "instruction": "mov rax, [rbp+2C0h+var_278]"
      },
      {
        "addr": "1429a76ed",
        "instruction": "test [rbp+2C0h+var_280], rax"
      },
      {
        "addr": "1429a76f1",
        "instruction": "jnz loc_1429A77AC",
        "refs": [
          {
            "addr": "0x1429a77ac",
            "name": "loc_1429A77AC"
          }
        ]
      },
      {
        "addr": "1429a76f7",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429a76fa",
        "instruction": "movups [rbp+2C0h+var_B0], xmm0"
      },
      {
        "addr": "1429a7701",
        "instruction": "mov qword ptr [rbp+2C0h+var_A0], 0"
      },
      {
        "addr": "1429a770c",
        "instruction": "mov qword ptr [rbp+2C0h+var_A0+8], 0Fh"
      },
      {
        "addr": "1429a7717",
        "instruction": "movups [rbp+2C0h+var_90], xmm0"
      },
      {
        "addr": "1429a771e",
        "instruction": "mov [rbp+2C0h+var_80], 0"
      },
      {
        "addr": "1429a7729",
        "instruction": "mov qword ptr [rbp+2C0h+var_E0], r12"
      },
      {
        "addr": "1429a7730",
        "instruction": "mov byte ptr [rbp+2C0h+var_D0], 1"
      },
      {
        "addr": "1429a7737",
        "instruction": "mov rax, [rbp+2C0h+var_E8]"
      },
      {
        "addr": "1429a773e",
        "instruction": "mov qword ptr [rbp+2C0h+var_D0+8], rax"
      },
      {
        "addr": "1429a7745",
        "instruction": "mov byte ptr [rbp+2C0h+var_C0+8], 1"
      },
      {
        "addr": "1429a774c",
        "instruction": "lea rdx, [rbp+2C0h+var_308]; void *",
        "label": "loc_1429A774C",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429a7750",
        "instruction": "mov rcx, rdi; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429a7753",
        "instruction": "call sub_14006FCF0",
        "refs": [
          {
            "addr": "0x14006fcf0",
            "name": "sub_14006FCF0"
          }
        ]
      },
      {
        "addr": "1429a7758",
        "instruction": "nop"
      },
      {
        "addr": "1429a7759",
        "instruction": "lea rcx, [rbp+2C0h+var_B0]"
      },
      {
        "addr": "1429a7760",
        "instruction": "lea r14, [rbp+2C0h+var_90]"
      },
      {
        "addr": "1429a7767",
        "instruction": "lea r15, [rbp+2C0h+var_308]"
      },
      {
        "addr": "1429a776b",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "1429a776e",
        "instruction": "call sub_1408B1D90",
        "refs": [
          {
            "addr": "0x1408b1d90",
            "name": "sub_1408B1D90"
          }
        ]
      },
      {
        "addr": "1429a7773",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "1429a7776",
        "instruction": "call sub_14002AF30",
        "refs": [
          {
            "addr": "0x14002af30",
            "name": "sub_14002AF30"
          }
        ]
      },
      {
        "addr": "1429a777b",
        "instruction": "add rbx, r13"
      },
      {
        "addr": "1429a777e",
        "instruction": "lea rdx, [r13+4Ch]"
      },
      {
        "addr": "1429a7782",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "1429a7785",
        "instruction": "mov r8, rbx"
      },
      {
        "addr": "1429a7788",
        "instruction": "call sub_142968AF0",
        "refs": [
          {
            "addr": "0x142968af0",
            "name": "sub_142968AF0"
          }
        ]
      },
      {
        "addr": "1429a778d",
        "instruction": "nop"
      },
      {
        "addr": "1429a778e",
        "instruction": "lea rcx, [rbp+2C0h+var_168]"
      },
      {
        "addr": "1429a7795",
        "instruction": "lea rbx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a779c",
        "instruction": "mov rdx, rbx"
      },
      {
        "addr": "1429a779f",
        "instruction": "call sub_142968B80",
        "refs": [
          {
            "addr": "0x142968b80",
            "name": "sub_142968B80"
          }
        ]
      },
      {
        "addr": "1429a77a4",
        "instruction": "mov rcx, rbx"
      },
      {
        "addr": "1429a77a7",
        "instruction": "call sub_142968D50",
        "refs": [
          {
            "addr": "0x142968d50",
            "name": "sub_142968D50"
          }
        ]
      },
      {
        "addr": "1429a77ac",
        "instruction": "mov rcx, qword ptr [rbp+2C0h+var_F8+8]",
        "label": "loc_1429A77AC"
      },
      {
        "addr": "1429a77b3",
        "instruction": "jmp short loc_1429A780D",
        "refs": [
          {
            "addr": "0x1429a780d",
            "name": "loc_1429A780D"
          }
        ]
      },
      {
        "addr": "1429a77b5",
        "instruction": "mov [rbp+2C0h+var_170], 0",
        "label": "loc_1429A77B5"
      },
      {
        "addr": "1429a77bc",
        "instruction": "mov [rbp+2C0h+var_100], 0"
      },
      {
        "addr": "1429a77c3",
        "instruction": "lea rax, aRejectingRelia_0; \"rejecting reliable message outside the \"...",
        "refs": [
          {
            "addr": "0x1507f527b",
            "name": "aRejectingRelia_0",
            "string": "rejecting reliable message outside the receive window"
          }
        ]
      },
      {
        "addr": "1429a77ca",
        "instruction": "jmp loc_1429A752A",
        "refs": [
          {
            "addr": "0x1429a752a",
            "name": "loc_1429A752A"
          }
        ]
      },
      {
        "addr": "1429a77cf",
        "instruction": "mov rax, [r15+88h]",
        "label": "loc_1429A77CF"
      },
      {
        "addr": "1429a77d6",
        "instruction": "sub [rsi+338h], rax"
      },
      {
        "addr": "1429a77dd",
        "instruction": "lea rdx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a77e4",
        "instruction": "lea rcx, [rsi+318h]"
      },
      {
        "addr": "1429a77eb",
        "instruction": "mov r8, r15"
      },
      {
        "addr": "1429a77ee",
        "instruction": "call sub_1429688E0",
        "refs": [
          {
            "addr": "0x1429688e0",
            "name": "sub_1429688E0"
          }
        ]
      },
      {
        "addr": "1429a77f3",
        "instruction": "mov [rbp+2C0h+var_170], 0",
        "label": "loc_1429A77F3"
      },
      {
        "addr": "1429a77fa",
        "instruction": "mov [rbp+2C0h+var_100], 0"
      },
      {
        "addr": "1429a7801",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "1429a7804",
        "instruction": "movups [rbp+2C0h+var_F8], xmm0"
      },
      {
        "addr": "1429a780b",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "1429a780d",
        "instruction": "test rcx, rcx",
        "label": "loc_1429A780D"
      },
      {
        "addr": "1429a7810",
        "instruction": "jz loc_1429A6A82",
        "refs": [
          {
            "addr": "0x1429a6a82",
            "name": "loc_1429A6A82"
          }
        ]
      },
      {
        "addr": "1429a7816",
        "instruction": "mov rdx, qword ptr [rbp+2C0h+var_F8]"
      },
      {
        "addr": "1429a781d",
        "instruction": "jmp loc_1429A6A27",
        "refs": [
          {
            "addr": "0x1429a6a27",
            "name": "loc_1429A6A27"
          }
        ]
      },
      {
        "addr": "1429a7822",
        "instruction": "mov ecx, 50h ; 'P'",
        "label": "loc_1429A7822"
      },
      {
        "addr": "1429a7827",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429a782c",
        "instruction": "nop"
      },
      {
        "addr": "1429a782d",
        "instruction": "jmp loc_1429A663D",
        "label": "loc_1429A782D",
        "refs": [
          {
            "addr": "0x1429a663d",
            "name": "loc_1429A663D"
          }
        ]
      },
      {
        "addr": "1429a7832",
        "instruction": "mov ecx, 20h ; ' '",
        "label": "loc_1429A7832"
      },
      {
        "addr": "1429a7837",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "1429a783a",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429a783f",
        "instruction": "mov rax, r14"
      },
      {
        "addr": "1429a7842",
        "instruction": "jmp loc_1429A683C",
        "refs": [
          {
            "addr": "0x1429a683c",
            "name": "loc_1429A683C"
          }
        ]
      },
      {
        "addr": "1429a7847",
        "instruction": "mov ecx, 30h ; '0'",
        "label": "loc_1429A7847"
      },
      {
        "addr": "1429a784c",
        "instruction": "call sub_141320A60",
        "refs": [
          {
            "addr": "0x141320a60",
            "name": "sub_141320A60"
          }
        ]
      },
      {
        "addr": "1429a7851",
        "instruction": "nop"
      },
      {
        "addr": "1429a7852",
        "instruction": "jmp loc_1429A767D",
        "label": "loc_1429A7852",
        "refs": [
          {
            "addr": "0x1429a767d",
            "name": "loc_1429A767D"
          }
        ]
      },
      {
        "addr": "1429a7860",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7860"
      },
      {
        "addr": "1429a7865",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7866",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7868",
        "instruction": "push r14"
      },
      {
        "addr": "1429a786a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a786c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a786e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a786f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7870",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7871",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a7875",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a787c",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a7881",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a7888",
        "instruction": "call sub_142968D50",
        "refs": [
          {
            "addr": "0x142968d50",
            "name": "sub_142968D50"
          }
        ]
      },
      {
        "addr": "1429a788d",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a7892",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a7896",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a7897",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a7898",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a7899",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a789b",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a789d",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a789f",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a78a1",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a78a2",
        "instruction": "retn"
      },
      {
        "addr": "1429a78b0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A78B0"
      },
      {
        "addr": "1429a78b5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a78b6",
        "instruction": "push r15"
      },
      {
        "addr": "1429a78b8",
        "instruction": "push r14"
      },
      {
        "addr": "1429a78ba",
        "instruction": "push r13"
      },
      {
        "addr": "1429a78bc",
        "instruction": "push r12"
      },
      {
        "addr": "1429a78be",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a78bf",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a78c0",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a78c1",
        "instruction": "sub rsp, 48h"
      },
      {
        "addr": "1429a78c5",
        "instruction": "lea rbp, [rdx+80h]"
      },
      {
        "addr": "1429a78cc",
        "instruction": "movaps [rsp+80h+var_50], xmm6"
      },
      {
        "addr": "1429a78d1",
        "instruction": "lea rcx, [rbp+2C0h+var_E0]"
      },
      {
        "addr": "1429a78d8",
        "instruction": "call sub_14020EFF0",
        "refs": [
          {
            "addr": "0x14020eff0",
            "name": "sub_14020EFF0"
          }
        ]
      },
      {
        "addr": "1429a78dd",
        "instruction": "movaps xmm6, [rsp+80h+var_50]"
      },
      {
        "addr": "1429a78e2",
        "instruction": "add rsp, 48h"
      },
      {
        "addr": "1429a78e6",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429a78e7",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429a78e8",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429a78e9",
        "instruction": "pop r12"
      },
      {
        "addr": "1429a78eb",
        "instruction": "pop r13"
      },
      {
        "addr": "1429a78ed",
        "instruction": "pop r14"
      },
      {
        "addr": "1429a78ef",
        "instruction": "pop r15"
      },
      {
        "addr": "1429a78f1",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429a78f2",
        "instruction": "retn"
      },
      {
        "addr": "1429a7900",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429A7900"
      },
      {
        "addr": "1429a7905",
        "instruction": "push rbp"
      },
      {
        "addr": "1429a7906",
        "instruction": "push r15"
      },
      {
        "addr": "1429a7908",
        "instruction": "push r14"
      },
      {
        "addr": "1429a790a",
        "instruction": "push r13"
      },
      {
        "addr": "1429a790c",
        "instruction": "push r12"
      },
      {
        "addr": "1429a790e",
        "instruction": "push rsi"
      },
      {
        "addr": "1429a790f",
        "instruction": "push rdi"
      },
      {
        "addr": "1429a7910",
        "instruction": "push rbx"
      },
      {
        "addr": "1429a7911",
        "instruction": "sub rsp, 48h"
      }
    ],
    "stack_frame": [
      {
        "name": "var_320",
        "offset": "0x78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_318",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_308",
        "offset": "0x90",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0xc0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2D0",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0xd8",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2B8",
        "offset": "0xe0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2A8",
        "offset": "0xf0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2A0",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x108",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_288",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_280",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_278",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_270",
        "offset": "0x128",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_260",
        "offset": "0x138",
        "size": "0x1c",
        "type": "_BYTE[28]"
      },
      {
        "name": "var_240",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x168",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x188",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_208",
        "offset": "0x190",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_200",
        "offset": "0x198",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1F8",
        "offset": "0x1a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0x1b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1E0",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1D0",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0x1e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_190",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_180",
        "offset": "0x218",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_178",
        "offset": "0x220",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_170",
        "offset": "0x228",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_168",
        "offset": "0x230",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_138",
        "offset": "0x260",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x270",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_118",
        "offset": "0x280",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x290",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x298",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_F8",
        "offset": "0x2a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x2b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x2c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C0",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x2f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_90",
        "offset": "0x308",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_80",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x320",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_68",
        "offset": "0x330",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x338",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x340",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x398",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x3a0",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x3b0",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "void",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD **"
      },
      {
        "name": "arg1",
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "unsigned __int16 **"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1503,
  "cursor": {
    "next": 1200
  }
}
```
