# NetherNet assembly 0x142970920 offset 480

IDA session 5a58d8ce; 2026-12-18.

```json
{
  "addr": "0x142970920",
  "asm": {
    "name": "sub_142970920",
    "start_ea": "0x142970920",
    "segment": ".text",
    "lines": [
      {
        "addr": "1429712f9",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429712F9",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429712fe",
        "instruction": "mov rax, qword ptr [rbp+370h+var_128+8]",
        "label": "loc_1429712FE"
      },
      {
        "addr": "142971305",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142971309",
        "instruction": "jb short loc_142971343",
        "refs": [
          {
            "addr": "0x142971343",
            "name": "loc_142971343"
          }
        ]
      },
      {
        "addr": "14297130b",
        "instruction": "mov rcx, qword ptr [rbp+370h+Src]"
      },
      {
        "addr": "142971312",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142971316",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "14297131d",
        "instruction": "jb short loc_14297133E",
        "refs": [
          {
            "addr": "0x14297133e",
            "name": "loc_14297133E"
          }
        ]
      },
      {
        "addr": "14297131f",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142971323",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142971327",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "14297132a",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14297132e",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142971334",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142971338",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14297133b",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14297133e",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14297133E",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142971343",
        "instruction": "mov qword ptr [rbp+370h+var_128], 0",
        "label": "loc_142971343"
      },
      {
        "addr": "14297134e",
        "instruction": "mov qword ptr [rbp+370h+var_128+8], 0Fh"
      },
      {
        "addr": "142971359",
        "instruction": "mov byte ptr [rbp+370h+Src], 0"
      },
      {
        "addr": "142971360",
        "instruction": "mov rax, [rbp+370h+var_140]"
      },
      {
        "addr": "142971367",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "14297136b",
        "instruction": "jb short loc_1429713A5",
        "refs": [
          {
            "addr": "0x1429713a5",
            "name": "loc_1429713A5"
          }
        ]
      },
      {
        "addr": "14297136d",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_158]"
      },
      {
        "addr": "142971374",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "142971378",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "14297137f",
        "instruction": "jb short loc_1429713A0",
        "refs": [
          {
            "addr": "0x1429713a0",
            "name": "loc_1429713A0"
          }
        ]
      },
      {
        "addr": "142971381",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142971385",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142971389",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "14297138c",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142971390",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142971396",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "14297139a",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14297139d",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1429713a0",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429713A0",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429713a5",
        "instruction": "mov rax, qword ptr [rbp+370h+var_310+8]",
        "label": "loc_1429713A5"
      },
      {
        "addr": "1429713a9",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429713ad",
        "instruction": "jb short loc_1429713E4",
        "refs": [
          {
            "addr": "0x1429713e4",
            "name": "loc_1429713E4"
          }
        ]
      },
      {
        "addr": "1429713af",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_320]"
      },
      {
        "addr": "1429713b3",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1429713b7",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429713be",
        "instruction": "jb short loc_1429713DF",
        "refs": [
          {
            "addr": "0x1429713df",
            "name": "loc_1429713DF"
          }
        ]
      },
      {
        "addr": "1429713c0",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "1429713c4",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429713c8",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "1429713cb",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429713cf",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "1429713d5",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "1429713d9",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429713dc",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1429713df",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429713DF",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429713e4",
        "instruction": "mov rax, [rsi+18h]",
        "label": "loc_1429713E4"
      },
      {
        "addr": "1429713e8",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1429713ec",
        "instruction": "jb short loc_142971423",
        "refs": [
          {
            "addr": "0x142971423",
            "name": "loc_142971423"
          }
        ]
      },
      {
        "addr": "1429713ee",
        "instruction": "mov rcx, [rsi]"
      },
      {
        "addr": "1429713f1",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1429713f5",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429713fc",
        "instruction": "jb short loc_14297141D",
        "refs": [
          {
            "addr": "0x14297141d",
            "name": "loc_14297141D"
          }
        ]
      },
      {
        "addr": "1429713fe",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "142971402",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142971406",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142971409",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "14297140d",
        "instruction": "jnb loc_142972144",
        "refs": [
          {
            "addr": "0x142972144",
            "name": "loc_142972144"
          }
        ]
      },
      {
        "addr": "142971413",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142971417",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "14297141a",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "14297141d",
        "instruction": "call sub_1500BAE10",
        "label": "loc_14297141D",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "142971422",
        "instruction": "nop"
      },
      {
        "addr": "142971423",
        "instruction": "add rsp, 3B8h",
        "label": "loc_142971423"
      },
      {
        "addr": "14297142a",
        "instruction": "pop rbx"
      },
      {
        "addr": "14297142b",
        "instruction": "pop rdi"
      },
      {
        "addr": "14297142c",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297142d",
        "instruction": "pop r12"
      },
      {
        "addr": "14297142f",
        "instruction": "pop r13"
      },
      {
        "addr": "142971431",
        "instruction": "pop r14"
      },
      {
        "addr": "142971433",
        "instruction": "pop r15"
      },
      {
        "addr": "142971435",
        "instruction": "pop rbp"
      },
      {
        "addr": "142971436",
        "instruction": "retn"
      },
      {
        "addr": "142971437",
        "instruction": "mov r12, rax",
        "label": "loc_142971437"
      },
      {
        "addr": "14297143a",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "14297143d",
        "instruction": "or rdx, 0Fh"
      },
      {
        "addr": "142971441",
        "instruction": "cmp rdx, 17h"
      },
      {
        "addr": "142971445",
        "instruction": "mov r13d, 16h"
      },
      {
        "addr": "14297144b",
        "instruction": "cmovnb r13, rdx"
      },
      {
        "addr": "14297144f",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142971456",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142971459",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14297145d",
        "instruction": "cmp rdx, 0FFFh"
      },
      {
        "addr": "142971464",
        "instruction": "jb short loc_14297148E",
        "refs": [
          {
            "addr": "0x14297148e",
            "name": "loc_14297148E"
          }
        ]
      },
      {
        "addr": "142971466",
        "instruction": "lea rdx, [r13+28h]"
      },
      {
        "addr": "14297146a",
        "instruction": "call cs:__guard_dispatch_icall_fptr",
        "label": "loc_14297146A",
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
        "addr": "142971470",
        "instruction": "nop"
      },
      {
        "addr": "142971471",
        "instruction": "mov r14, rax"
      },
      {
        "addr": "142971474",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142971477",
        "instruction": "jz loc_1429720DB",
        "refs": [
          {
            "addr": "0x1429720db",
            "name": "loc_1429720DB"
          }
        ]
      },
      {
        "addr": "14297147d",
        "instruction": "mov rax, r14",
        "label": "loc_14297147D"
      },
      {
        "addr": "142971480",
        "instruction": "add r14, 27h ; '''"
      },
      {
        "addr": "142971484",
        "instruction": "and r14, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "142971488",
        "instruction": "mov [r14-8], rax"
      },
      {
        "addr": "14297148c",
        "instruction": "jmp short loc_1429714A9",
        "refs": [
          {
            "addr": "0x1429714a9",
            "name": "loc_1429714A9"
          }
        ]
      },
      {
        "addr": "14297148e",
        "instruction": "lea rdx, [r13+1]",
        "label": "loc_14297148E"
      },
      {
        "addr": "142971492",
        "instruction": "mov [rbp+370h+var_328], rdx"
      },
      {
        "addr": "142971496",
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
        "addr": "14297149c",
        "instruction": "nop"
      },
      {
        "addr": "14297149d",
        "instruction": "mov r14, rax",
        "label": "loc_14297149D"
      },
      {
        "addr": "1429714a0",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429714a3",
        "instruction": "jz loc_1429720EA",
        "refs": [
          {
            "addr": "0x1429720ea",
            "name": "loc_1429720EA"
          }
        ]
      },
      {
        "addr": "1429714a9",
        "instruction": "mov qword ptr [rbp+370h+var_290], r14",
        "label": "loc_1429714A9"
      },
      {
        "addr": "1429714b0",
        "instruction": "mov qword ptr [rbp+370h+var_280], r15"
      },
      {
        "addr": "1429714b7",
        "instruction": "mov qword ptr [rbp+370h+var_280+8], r13"
      },
      {
        "addr": "1429714be",
        "instruction": "inc r15"
      },
      {
        "addr": "1429714c1",
        "instruction": "mov rcx, r14; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "1429714c4",
        "instruction": "mov rdx, r12; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429714c7",
        "instruction": "mov r8, r15; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "1429714ca",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "1429714cf",
        "instruction": "mov rcx, [rbp+370h+var_78]"
      },
      {
        "addr": "1429714d6",
        "instruction": "mov r8, [rbp+370h+var_270]"
      },
      {
        "addr": "1429714dd",
        "instruction": "mov r9, [rbp+370h+var_50]"
      },
      {
        "addr": "1429714e4",
        "instruction": "mov r10, [rbp+370h+var_268]"
      },
      {
        "addr": "1429714eb",
        "instruction": "movzx r11d, [rbp+370h+var_42]"
      },
      {
        "addr": "1429714f3",
        "instruction": "movzx r14d, byte ptr [rbp+370h+var_90]"
      },
      {
        "addr": "1429714fb",
        "instruction": "mov [rbp+370h+var_2F8], rcx",
        "label": "loc_1429714FB"
      },
      {
        "addr": "1429714ff",
        "instruction": "mov [rbp+370h+var_2F0], r8"
      },
      {
        "addr": "142971506",
        "instruction": "mov [rbp+370h+var_2E8], r11b"
      },
      {
        "addr": "14297150d",
        "instruction": "mov eax, dword ptr [rbp+370h+var_88]"
      },
      {
        "addr": "142971513",
        "instruction": "mov ecx, dword ptr [rbp+370h+var_88+3]"
      },
      {
        "addr": "142971519",
        "instruction": "mov dword ptr [rbp+370h+var_2E7], eax"
      },
      {
        "addr": "14297151f",
        "instruction": "mov dword ptr [rbp+370h+var_2E7+3], ecx"
      },
      {
        "addr": "142971525",
        "instruction": "mov [rbp+370h+var_340], r9"
      },
      {
        "addr": "142971529",
        "instruction": "mov [rbp+370h+var_338], r10"
      },
      {
        "addr": "14297152d",
        "instruction": "mov [rbp+370h+var_330], r14b"
      },
      {
        "addr": "142971531",
        "instruction": "mov eax, dword ptr [rbp+370h+var_80]"
      },
      {
        "addr": "142971537",
        "instruction": "mov ecx, dword ptr [rbp+370h+var_80+3]"
      },
      {
        "addr": "14297153d",
        "instruction": "mov dword ptr [rbp+370h+var_32F], eax"
      },
      {
        "addr": "142971540",
        "instruction": "mov dword ptr [rbp+370h+var_32F+3], ecx"
      },
      {
        "addr": "142971543",
        "instruction": "lea r13, [rbp+370h+var_70]",
        "label": "loc_142971543"
      },
      {
        "addr": "14297154a",
        "instruction": "lea rdx, [rbp+370h+var_340]"
      },
      {
        "addr": "14297154e",
        "instruction": "lea r8, [rbp+370h+var_2F8]"
      },
      {
        "addr": "142971552",
        "instruction": "lea r9, [rbp+370h+var_290]"
      },
      {
        "addr": "142971559",
        "instruction": "mov rcx, r13"
      },
      {
        "addr": "14297155c",
        "instruction": "call sub_142963FC0",
        "refs": [
          {
            "addr": "0x142963fc0",
            "name": "sub_142963FC0"
          }
        ]
      },
      {
        "addr": "142971561",
        "instruction": "nop"
      },
      {
        "addr": "142971562",
        "instruction": "mov r12, [rdi+208h]"
      },
      {
        "addr": "142971569",
        "instruction": "mov r15, qword ptr [rbp+370h+var_60]"
      },
      {
        "addr": "142971570",
        "instruction": "mov rax, r15"
      },
      {
        "addr": "142971573",
        "instruction": "sub rax, 0FFFFFFFFFFFFFFD4h"
      },
      {
        "addr": "142971577",
        "instruction": "jnb short loc_1429715AB",
        "refs": [
          {
            "addr": "0x1429715ab",
            "name": "loc_1429715AB"
          }
        ]
      },
      {
        "addr": "142971579",
        "instruction": "mov rcx, qword ptr [rbp+370h+var_60+8]"
      },
      {
        "addr": "142971580",
        "instruction": "mov rdx, rcx"
      },
      {
        "addr": "142971583",
        "instruction": "sub rdx, r15"
      },
      {
        "addr": "142971586",
        "instruction": "cmp rdx, 2Ch ; ','"
      },
      {
        "addr": "14297158a",
        "instruction": "jnb short loc_1429715C5",
        "refs": [
          {
            "addr": "0x1429715c5",
            "name": "loc_1429715C5"
          }
        ]
      },
      {
        "addr": "14297158c",
        "instruction": "mov byte ptr [rsp+3F0h+Reserved], 0; char",
        "label": "loc_14297158C",
        "comments": [
          "char"
        ]
      },
      {
        "addr": "142971591",
        "instruction": "lea rcx, [rbp+370h+var_70]; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142971598",
        "instruction": "mov edx, 2Ch ; ','"
      },
      {
        "addr": "14297159d",
        "instruction": "mov r9d, 2Ch ; ','"
      },
      {
        "addr": "1429715a3",
        "instruction": "call sub_1409DB600",
        "refs": [
          {
            "addr": "0x1409db600",
            "name": "sub_1409DB600"
          }
        ]
      },
      {
        "addr": "1429715a8",
        "instruction": "nop"
      },
      {
        "addr": "1429715a9",
        "instruction": "jmp short loc_1429715F4",
        "refs": [
          {
            "addr": "0x1429715f4",
            "name": "loc_1429715F4"
          }
        ]
      },
      {
        "addr": "1429715ab",
        "instruction": "mov qword ptr [rbp+370h+var_60], rax",
        "label": "loc_1429715AB"
      },
      {
        "addr": "1429715b2",
        "instruction": "cmp qword ptr [rbp+370h+var_60+8], 10h"
      },
      {
        "addr": "1429715ba",
        "instruction": "jb short loc_1429715EE",
        "refs": [
          {
            "addr": "0x1429715ee",
            "name": "loc_1429715EE"
          }
        ]
      },
      {
        "addr": "1429715bc",
        "instruction": "mov r13, qword ptr [rbp+370h+var_70]"
      },
      {
        "addr": "1429715c3",
        "instruction": "jmp short loc_1429715EE",
        "refs": [
          {
            "addr": "0x1429715ee",
            "name": "loc_1429715EE"
          }
        ]
      },
      {
        "addr": "1429715c5",
        "instruction": "mov qword ptr [rbp+370h+var_60], rax",
        "label": "loc_1429715C5"
      },
      {
        "addr": "1429715cc",
        "instruction": "cmp rcx, 10h"
      },
      {
        "addr": "1429715d0",
        "instruction": "jb short loc_1429715D9",
        "refs": [
          {
            "addr": "0x1429715d9",
            "name": "loc_1429715D9"
          }
        ]
      },
      {
        "addr": "1429715d2",
        "instruction": "mov r13, qword ptr [rbp+370h+var_70]"
      },
      {
        "addr": "1429715d9",
        "instruction": "xorps xmm0, xmm0",
        "label": "loc_1429715D9"
      },
      {
        "addr": "1429715dc",
        "instruction": "movups xmmword ptr [r13+r15+1Ch], xmm0"
      },
      {
        "addr": "1429715e2",
        "instruction": "movups xmmword ptr [r13+r15+10h], xmm0"
      },
      {
        "addr": "1429715e8",
        "instruction": "movups xmmword ptr [r13+r15+0], xmm0"
      },
      {
        "addr": "1429715ee",
        "instruction": "mov byte ptr [r13+rax+0], 0",
        "label": "loc_1429715EE"
      },
      {
        "addr": "1429715f4",
        "instruction": "mov r13, qword ptr [rbp+370h+var_60]",
        "label": "loc_1429715F4"
      },
      {
        "addr": "1429715fb",
        "instruction": "test r15, r15"
      },
      {
        "addr": "1429715fe",
        "instruction": "jz short loc_14297164D",
        "refs": [
          {
            "addr": "0x14297164d",
            "name": "loc_14297164D"
          }
        ]
      },
      {
        "addr": "142971600",
        "instruction": "cmp r15, r13"
      },
      {
        "addr": "142971603",
        "instruction": "jz short loc_14297164D",
        "refs": [
          {
            "addr": "0x14297164d",
            "name": "loc_14297164D"
          }
        ]
      },
      {
        "addr": "142971605",
        "instruction": "cmp qword ptr [rbp+370h+var_60+8], 10h"
      },
      {
        "addr": "14297160d",
        "instruction": "jb short loc_142971618",
        "refs": [
          {
            "addr": "0x142971618",
            "name": "loc_142971618"
          }
        ]
      },
      {
        "addr": "14297160f",
        "instruction": "mov r14, qword ptr [rbp+370h+var_70]"
      },
      {
        "addr": "142971616",
        "instruction": "jmp short loc_14297161F",
        "refs": [
          {
            "addr": "0x14297161f",
            "name": "loc_14297161F"
          }
        ]
      },
      {
        "addr": "142971618",
        "instruction": "lea r14, [rbp+370h+var_70]",
        "label": "loc_142971618"
      },
      {
        "addr": "14297161f",
        "instruction": "add r13, r14",
        "label": "loc_14297161F"
      },
      {
        "addr": "142971622",
        "instruction": "add r15, r14"
      },
      {
        "addr": "142971625",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142971628",
        "instruction": "mov rdx, r15"
      },
      {
        "addr": "14297162b",
        "instruction": "call sub_1500BE5D0",
        "refs": [
          {
            "addr": "0x1500be5d0",
            "name": "sub_1500BE5D0"
          }
        ]
      },
      {
        "addr": "142971630",
        "instruction": "mov rcx, r15"
      },
      {
        "addr": "142971633",
        "instruction": "mov rdx, r13"
      },
      {
        "addr": "142971636",
        "instruction": "call sub_1500BE5D0",
        "refs": [
          {
            "addr": "0x1500be5d0",
            "name": "sub_1500BE5D0"
          }
        ]
      },
      {
        "addr": "14297163b",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "14297163e",
        "instruction": "mov rdx, r13"
      },
      {
        "addr": "142971641",
        "instruction": "call sub_1500BE5D0",
        "refs": [
          {
            "addr": "0x1500be5d0",
            "name": "sub_1500BE5D0"
          }
        ]
      },
      {
        "addr": "142971646",
        "instruction": "mov r13, qword ptr [rbp+370h+var_60]"
      },
      {
        "addr": "14297164d",
        "instruction": "mov rax, qword ptr [rbp+370h+var_70]",
        "label": "loc_14297164D"
      },
      {
        "addr": "142971654",
        "instruction": "mov rdx, qword ptr [rbp+370h+var_60+8]"
      },
      {
        "addr": "14297165b",
        "instruction": "cmp rdx, 10h"
      },
      {
        "addr": "14297165f",
        "instruction": "lea rcx, [rbp+370h+var_70]"
      },
      {
        "addr": "142971666",
        "instruction": "mov r8, rcx"
      },
      {
        "addr": "142971669",
        "instruction": "cmovnb r8, rax"
      },
      {
        "addr": "14297166d",
        "instruction": "mov [r8], r13w"
      },
      {
        "addr": "142971671",
        "instruction": "mov word ptr [r8+2], 3"
      },
      {
        "addr": "142971678",
        "instruction": "cmp byte ptr [rbp+370h+var_90], 1"
      },
      {
        "addr": "14297167f",
        "instruction": "mov r9, [rbp+370h+var_A0]"
      },
      {
        "addr": "142971686",
        "instruction": "jnz loc_142972164",
        "refs": [
          {
            "addr": "0x142972164",
            "name": "loc_142972164"
          }
        ]
      },
      {
        "addr": "14297168c",
        "instruction": "cmp rdx, 10h"
      },
      {
        "addr": "142971690",
        "instruction": "mov r8, rcx"
      },
      {
        "addr": "142971693",
        "instruction": "cmovnb r8, rax"
      },
      {
        "addr": "142971697",
        "instruction": "mov r10, [rbp+370h+var_50]"
      },
      {
        "addr": "14297169e",
        "instruction": "mov [r8+4], r10"
      },
      {
        "addr": "1429716a2",
        "instruction": "mov qword ptr [r8+0Ch], 1"
      },
      {
        "addr": "1429716aa",
        "instruction": "cmp [rbp+370h+var_42], 1"
      },
      {
        "addr": "1429716b1",
        "instruction": "jnz loc_142972177",
        "refs": [
          {
            "addr": "0x142972177",
            "name": "loc_142972177"
          }
        ]
      },
      {
        "addr": "1429716b7",
        "instruction": "cmp rdx, 10h"
      },
      {
        "addr": "1429716bb",
        "instruction": "cmovnb rcx, rax"
      },
      {
        "addr": "1429716bf",
        "instruction": "mov rax, [rbp+370h+var_78]"
      },
      {
        "addr": "1429716c6",
        "instruction": "mov [rcx+14h], rax"
      },
      {
        "addr": "1429716ca",
        "instruction": "mov [rcx+1Ch], r12"
      },
      {
        "addr": "1429716ce",
        "instruction": "mov [rcx+24h], r9"
      },
      {
        "addr": "1429716d2",
        "instruction": "movups xmm0, [rbp+370h+var_70]"
      },
      {
        "addr": "1429716d9",
        "instruction": "movups xmm1, [rbp+370h+var_60]"
      },
      {
        "addr": "1429716e0",
        "instruction": "movaps [rbp+370h+var_100], xmm1"
      },
      {
        "addr": "1429716e7",
        "instruction": "movaps xmmword ptr [rbp+370h+var_110], xmm0"
      },
      {
        "addr": "1429716ee",
        "instruction": "lea r12, [rbp+370h+var_F0]"
      },
      {
        "addr": "1429716f5",
        "instruction": "lea rdx, [rbp+370h+var_3B8]",
        "label": "loc_1429716F5"
      },
      {
        "addr": "1429716f9",
        "instruction": "mov rcx, r12"
      },
      {
        "addr": "1429716fc",
        "instruction": "call sub_14006F440",
        "refs": [
          {
            "addr": "0x14006f440",
            "name": "sub_14006F440"
          }
        ]
      },
      {
        "addr": "142971701",
        "instruction": "nop"
      },
      {
        "addr": "142971702",
        "instruction": "mov r13, qword ptr [rbp+370h+var_100]"
      },
      {
        "addr": "142971709",
        "instruction": "mov rax, [rdi+200h]"
      },
      {
        "addr": "142971710",
        "instruction": "add rax, r13"
      },
      {
        "addr": "142971713",
        "instruction": "cmp rax, 40001h"
      },
      {
        "addr": "142971719",
        "instruction": "jb short loc_14297173A",
        "refs": [
          {
            "addr": "0x14297173a",
            "name": "loc_14297173A"
          }
        ]
      },
      {
        "addr": "14297171b",
        "instruction": "mov dword ptr [rbp+370h+var_260], 77h ; 'w'"
      },
      {
        "addr": "142971725",
        "instruction": "lea rax, off_1502723F0",
        "refs": [
          {
            "addr": "0x1502723f0",
            "name": "off_1502723F0"
          }
        ]
      },
      {
        "addr": "14297172c",
        "instruction": "mov qword ptr [rbp+370h+var_260+8], rax"
      },
      {
        "addr": "142971733",
        "instruction": "mov al, 1"
      },
      {
        "addr": "142971735",
        "instruction": "jmp loc_142971C72",
        "refs": [
          {
            "addr": "0x142971c72",
            "name": "loc_142971C72"
          }
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x88",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_3C8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3A0",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_368",
        "offset": "0xf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_360",
        "offset": "0xf8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_350",
        "offset": "0x108",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_348",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_340",
        "offset": "0x118",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_338",
        "offset": "0x120",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_330",
        "offset": "0x128",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_32F",
        "offset": "0x129",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_328",
        "offset": "0x130",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_320",
        "offset": "0x138",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_310",
        "offset": "0x148",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_300",
        "offset": "0x158",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F8",
        "offset": "0x160",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2F0",
        "offset": "0x168",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2E8",
        "offset": "0x170",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_2E7",
        "offset": "0x171",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_2E0",
        "offset": "0x178",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0x180",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D0",
        "offset": "0x188",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0x198",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2B0",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2A0",
        "offset": "0x1b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_290",
        "offset": "0x1c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_280",
        "offset": "0x1d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_270",
        "offset": "0x1e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_268",
        "offset": "0x1f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_260",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_250",
        "offset": "0x208",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_240",
        "offset": "0x218",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_230",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_220",
        "offset": "0x238",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_210",
        "offset": "0x248",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0x268",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_1A0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_198",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x2c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_180",
        "offset": "0x2d8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0x2e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_160",
        "offset": "0x2f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0x300",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_148",
        "offset": "0x310",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x318",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Src",
        "offset": "0x320",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_128",
        "offset": "0x330",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_110",
        "offset": "0x348",
        "size": "0x10",
        "type": "void *[2]"
      },
      {
        "name": "var_100",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x368",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_D8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_C8",
        "offset": "0x390",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3a0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x3b0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_A0",
        "offset": "0x3b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3d0",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_80",
        "offset": "0x3d8",
        "size": "0x7",
        "type": "_BYTE[7]"
      },
      {
        "name": "var_78",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x3e8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_60",
        "offset": "0x3f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x408",
        "size": "0x8",
        "type": "void *"
      },
      {
        "name": "var_42",
        "offset": "0x416",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_41",
        "offset": "0x417",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_40",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x458",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x460",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x470",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "unsigned __int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "__int128 *"
      },
      {
        "name": "arg2",
        "type": "__int128 *"
      },
      {
        "name": "arg3",
        "type": "_OWORD *"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1739,
  "cursor": {
    "next": 720
  }
}
```
