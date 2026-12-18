# Sender constructor investigation

Windows Client 26.70.i64; session ab1c78d6; AMD64. Assembly intentionally bounded; pseudocode may be truncated.

```json
{
  "addr": "0x142AF68D0",
  "asm": {
    "name": "sub_142AF68D0",
    "start_ea": "0x142af68d0",
    "segment": ".text",
    "lines": [
      {
        "addr": "142af68d0",
        "instruction": "push rbp",
        "label": "sub_142AF68D0"
      },
      {
        "addr": "142af68d1",
        "instruction": "push r15"
      },
      {
        "addr": "142af68d3",
        "instruction": "push r14"
      },
      {
        "addr": "142af68d5",
        "instruction": "push r13"
      },
      {
        "addr": "142af68d7",
        "instruction": "push r12"
      },
      {
        "addr": "142af68d9",
        "instruction": "push rsi"
      },
      {
        "addr": "142af68da",
        "instruction": "push rdi"
      },
      {
        "addr": "142af68db",
        "instruction": "push rbx"
      },
      {
        "addr": "142af68dc",
        "instruction": "sub rsp, 6C8h"
      },
      {
        "addr": "142af68e3",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "142af68eb",
        "instruction": "movaps [rbp+680h+var_50], xmm6"
      },
      {
        "addr": "142af68f2",
        "instruction": "mov [rbp+680h+var_58], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142af68fd",
        "instruction": "mov r12, rdx"
      },
      {
        "addr": "142af6900",
        "instruction": "mov rdi, rcx"
      },
      {
        "addr": "142af6903",
        "instruction": "lea r13, off_150270BF0",
        "refs": [
          {
            "addr": "0x150270bf0",
            "name": "off_150270BF0"
          }
        ]
      },
      {
        "addr": "142af690a",
        "instruction": "mov [rcx], r13"
      },
      {
        "addr": "142af690d",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142af6914",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142af6917",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142af691b",
        "instruction": "mov edx, 18h"
      },
      {
        "addr": "142af6920",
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
        "addr": "142af6926",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142af6929",
        "instruction": "jz loc_142B02E0B",
        "refs": [
          {
            "addr": "0x142b02e0b",
            "name": "loc_142B02E0B"
          }
        ]
      },
      {
        "addr": "142af692f",
        "instruction": "mov r14, 100000001h",
        "label": "loc_142AF692F"
      },
      {
        "addr": "142af6939",
        "instruction": "mov [rax+8], r14"
      },
      {
        "addr": "142af693d",
        "instruction": "lea rsi, off_150270C00",
        "refs": [
          {
            "addr": "0x150270c00",
            "name": "off_150270C00"
          }
        ]
      },
      {
        "addr": "142af6944",
        "instruction": "mov [rax], rsi"
      },
      {
        "addr": "142af6947",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142af694a",
        "instruction": "add rcx, 10h"
      },
      {
        "addr": "142af694e",
        "instruction": "mov byte ptr [rax+10h], 1"
      },
      {
        "addr": "142af6952",
        "instruction": "mov [rdi+8], rcx"
      },
      {
        "addr": "142af6956",
        "instruction": "mov [rdi+10h], rax"
      },
      {
        "addr": "142af695a",
        "instruction": "lea rax, off_1503B94A0",
        "refs": [
          {
            "addr": "0x1503b94a0",
            "name": "off_1503B94A0"
          }
        ]
      },
      {
        "addr": "142af6961",
        "instruction": "mov [rdi], rax"
      },
      {
        "addr": "142af6964",
        "instruction": "lea rax, off_1503BA180",
        "refs": [
          {
            "addr": "0x1503ba180",
            "name": "off_1503BA180"
          }
        ]
      },
      {
        "addr": "142af696b",
        "instruction": "mov [rdi+18h], rax"
      },
      {
        "addr": "142af696f",
        "instruction": "lea rax, off_1503BA1D0",
        "refs": [
          {
            "addr": "0x1503ba1d0",
            "name": "off_1503BA1D0"
          }
        ]
      },
      {
        "addr": "142af6976",
        "instruction": "mov [rdi+20h], rax"
      },
      {
        "addr": "142af697a",
        "instruction": "pxor xmm0, xmm0"
      },
      {
        "addr": "142af697e",
        "instruction": "mov [rbp+680h+var_60], rdi"
      },
      {
        "addr": "142af6985",
        "instruction": "movdqu xmmword ptr [rdi+28h], xmm0"
      },
      {
        "addr": "142af698a",
        "instruction": "mov rax, [r12+8]"
      },
      {
        "addr": "142af698f",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142af6992",
        "instruction": "jz short loc_142AF699F",
        "refs": [
          {
            "addr": "0x142af699f",
            "name": "loc_142AF699F"
          }
        ]
      },
      {
        "addr": "142af6994",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "142af6998",
        "instruction": "mov rax, [r12+8]"
      },
      {
        "addr": "142af699d",
        "instruction": "jmp short loc_142AF69A1",
        "refs": [
          {
            "addr": "0x142af69a1",
            "name": "loc_142AF69A1"
          }
        ]
      },
      {
        "addr": "142af699f",
        "instruction": "xor eax, eax",
        "label": "loc_142AF699F"
      },
      {
        "addr": "142af69a1",
        "instruction": "mov rcx, [r12]",
        "label": "loc_142AF69A1"
      },
      {
        "addr": "142af69a5",
        "instruction": "mov rdx, [rbp+680h+var_60]"
      },
      {
        "addr": "142af69ac",
        "instruction": "mov [rdx+28h], rcx"
      },
      {
        "addr": "142af69b0",
        "instruction": "mov [rdx+30h], rax"
      },
      {
        "addr": "142af69b4",
        "instruction": "mov rax, [r12+10h]"
      },
      {
        "addr": "142af69b9",
        "instruction": "mov [rdx+38h], rax"
      },
      {
        "addr": "142af69bd",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "142af69c0",
        "instruction": "jz loc_142B02E06",
        "refs": [
          {
            "addr": "0x142b02e06",
            "name": "loc_142B02E06"
          }
        ]
      },
      {
        "addr": "142af69c6",
        "instruction": "cmp byte ptr [rcx], 0"
      },
      {
        "addr": "142af69c9",
        "instruction": "jz loc_142B02E06",
        "refs": [
          {
            "addr": "0x142b02e06",
            "name": "loc_142B02E06"
          }
        ]
      },
      {
        "addr": "142af69cf",
        "instruction": "mov rax, [rbp+680h+var_60]"
      },
      {
        "addr": "142af69d6",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142af69da",
        "instruction": "mov [rbp+680h+var_228], rax"
      },
      {
        "addr": "142af69e1",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142af69e8",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142af69eb",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142af69ef",
        "instruction": "mov edx, 80h",
        "label": "loc_142AF69EF"
      },
      {
        "addr": "142af69f4",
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
        "addr": "142af69fa",
        "instruction": "nop"
      },
      {
        "addr": "142af69fb",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "142af69fe",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142af6a01",
        "instruction": "jz loc_142B02E20",
        "refs": [
          {
            "addr": "0x142b02e20",
            "name": "loc_142B02E20"
          }
        ]
      },
      {
        "addr": "142af6a07",
        "instruction": "mov dword ptr [rbp+680h+SRWLock], 0",
        "label": "loc_142AF6A07"
      },
      {
        "addr": "142af6a11",
        "instruction": "lea rdx, [rbp+680h+SRWLock]",
        "label": "loc_142AF6A11"
      },
      {
        "addr": "142af6a18",
        "instruction": "lea r8, [rbp+680h+var_1C0]"
      },
      {
        "addr": "142af6a1f",
        "instruction": "mov rcx, rdi"
      },
      {
        "addr": "142af6a22",
        "instruction": "mov [rbp+680h+var_68], rdi"
      },
      {
        "addr": "142af6a29",
        "instruction": "call sub_141A63320",
        "refs": [
          {
            "addr": "0x141a63320",
            "name": "sub_141A63320"
          }
        ]
      },
      {
        "addr": "142af6a2e",
        "instruction": "nop"
      },
      {
        "addr": "142af6a2f",
        "instruction": "mov rax, [rbp+680h+var_68]"
      },
      {
        "addr": "142af6a36",
        "instruction": "lea rcx, [rax+40h]"
      },
      {
        "addr": "142af6a3a",
        "instruction": "mov [rbp+680h+var_80], rcx"
      },
      {
        "addr": "142af6a41",
        "instruction": "pxor xmm0, xmm0"
      },
      {
        "addr": "142af6a45",
        "instruction": "movdqu xmmword ptr [rax+60h], xmm0"
      },
      {
        "addr": "142af6a4a",
        "instruction": "movdqu xmmword ptr [rax+50h], xmm0"
      },
      {
        "addr": "142af6a4f",
        "instruction": "movdqu xmmword ptr [rax+40h], xmm0"
      },
      {
        "addr": "142af6a54",
        "instruction": "movdqa xmmword ptr [rbp+680h+var_1C0], xmm0"
      },
      {
        "addr": "142af6a5c",
        "instruction": "mov qword ptr [rbp+680h+var_1B0], 0"
      },
      {
        "addr": "142af6a67",
        "instruction": "movdqa [rbp+680h+var_100], xmm0"
      },
      {
        "addr": "142af6a6f",
        "instruction": "movdqa [rbp+680h+var_110], xmm0"
      },
      {
        "addr": "142af6a77",
        "instruction": "movdqa xmmword ptr [rbp+680h+SRWLock], xmm0"
      },
      {
        "addr": "142af6a7f",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142af6a82",
        "instruction": "add rcx, 58h ; 'X'"
      },
      {
        "addr": "142af6a86",
        "instruction": "lea r8, [rbp+680h+SRWLock]",
        "label": "loc_142AF6A86"
      },
      {
        "addr": "142af6a8d",
        "instruction": "mov [rbp+680h+var_138], rcx"
      },
      {
        "addr": "142af6a94",
        "instruction": "xor edx, edx"
      },
      {
        "addr": "142af6a96",
        "instruction": "call sub_141BFF680",
        "refs": [
          {
            "addr": "0x141bff680",
            "name": "sub_141BFF680"
          }
        ]
      },
      {
        "addr": "142af6a9b",
        "instruction": "nop"
      },
      {
        "addr": "142af6a9c",
        "instruction": "mov rbx, [rbp+680h+var_68]"
      },
      {
        "addr": "142af6aa3",
        "instruction": "mov qword ptr [rbx+70h], 0"
      },
      {
        "addr": "142af6aab",
        "instruction": "mov byte ptr [rbx+78h], 1"
      },
      {
        "addr": "142af6aaf",
        "instruction": "lea rcx, [rbp+680h+SRWLock]"
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x2850",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_6D8",
        "offset": "0x2858",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_6D0",
        "offset": "0x2860",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_6C8",
        "offset": "0x2868",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_6C0",
        "offset": "0x2870",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_6B8",
        "offset": "0x2878",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_6B0",
        "offset": "0x2880",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_6A8",
        "offset": "0x2888",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_6A0",
        "offset": "0x2890",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_698",
        "offset": "0x2898",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_690",
        "offset": "0x28a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_688",
        "offset": "0x28a8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_680",
        "offset": "0x28b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_678",
        "offset": "0x28b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_670",
        "offset": "0x28c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_668",
        "offset": "0x28c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_660",
        "offset": "0x28d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_658",
        "offset": "0x28d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_650",
        "offset": "0x28e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_648",
        "offset": "0x28e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_640",
        "offset": "0x28f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_638",
        "offset": "0x28f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_630",
        "offset": "0x2900",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_628",
        "offset": "0x2908",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_620",
        "offset": "0x2910",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_618",
        "offset": "0x2918",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_610",
        "offset": "0x2920",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_608",
        "offset": "0x2928",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_600",
        "offset": "0x2930",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5F8",
        "offset": "0x2938",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5F0",
        "offset": "0x2940",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5E8",
        "offset": "0x2948",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5E0",
        "offset": "0x2950",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5D8",
        "offset": "0x2958",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5D0",
        "offset": "0x2960",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5C8",
        "offset": "0x2968",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5C0",
        "offset": "0x2970",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5B8",
        "offset": "0x2978",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5B0",
        "offset": "0x2980",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5A8",
        "offset": "0x2988",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_5A0",
        "offset": "0x2990",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_598",
        "offset": "0x2998",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_590",
        "offset": "0x29a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_588",
        "offset": "0x29a8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_580",
        "offset": "0x29b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_578",
        "offset": "0x29b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_570",
        "offset": "0x29c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_568",
        "offset": "0x29c8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_560",
        "offset": "0x29d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_558",
        "offset": "0x29d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_550",
        "offset": "0x29e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_548",
        "offset": "0x29e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_540",
        "offset": "0x29f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_538",
        "offset": "0x29f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_530",
        "offset": "0x2a00",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_528",
        "offset": "0x2a08",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_520",
        "offset": "0x2a10",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_518",
        "offset": "0x2a18",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_510",
        "offset": "0x2a20",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_508",
        "offset": "0x2a28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_500",
        "offset": "0x2a30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4F8",
        "offset": "0x2a38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4F0",
        "offset": "0x2a40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4E8",
        "offset": "0x2a48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4E0",
        "offset": "0x2a50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4D8",
        "offset": "0x2a58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4D0",
        "offset": "0x2a60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4C8",
        "offset": "0x2a68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4C0",
        "offset": "0x2a70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4B8",
        "offset": "0x2a78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4B0",
        "offset": "0x2a80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4A8",
        "offset": "0x2a88",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_4A0",
        "offset": "0x2a90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_498",
        "offset": "0x2a98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_490",
        "offset": "0x2aa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_488",
        "offset": "0x2aa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_480",
        "offset": "0x2ab0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_478",
        "offset": "0x2ab8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_470",
        "offset": "0x2ac0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_468",
        "offset": "0x2ac8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_460",
        "offset": "0x2ad0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_458",
        "offset": "0x2ad8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_450",
        "offset": "0x2ae0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_440",
        "offset": "0x2af0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_430",
        "offset": "0x2b00",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_428",
        "offset": "0x2b08",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_420",
        "offset": "0x2b10",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_418",
        "offset": "0x2b18",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_410",
        "offset": "0x2b20",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_408",
        "offset": "0x2b28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_400",
        "offset": "0x2b30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3F8",
        "offset": "0x2b38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3F0",
        "offset": "0x2b40",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_3E0",
        "offset": "0x2b50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D8",
        "offset": "0x2b58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D0",
        "offset": "0x2b60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3C8",
        "offset": "0x2b68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3C0",
        "offset": "0x2b70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0x2b78",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B0",
        "offset": "0x2b80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3A8",
        "offset": "0x2b88",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3A0",
        "offset": "0x2b90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_398",
        "offset": "0x2b98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_390",
        "offset": "0x2ba0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_388",
        "offset": "0x2ba8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_380",
        "offset": "0x2bb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_378",
        "offset": "0x2bb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_370",
        "offset": "0x2bc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_368",
        "offset": "0x2bc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_360",
        "offset": "0x2bd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_358",
        "offset": "0x2bd8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_350",
        "offset": "0x2be0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_348",
        "offset": "0x2be8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_340",
        "offset": "0x2bf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_338",
        "offset": "0x2bf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_330",
        "offset": "0x2c00",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_328",
        "offset": "0x2c08",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_320",
        "offset": "0x2c10",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_318",
        "offset": "0x2c18",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_310",
        "offset": "0x2c20",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_308",
        "offset": "0x2c28",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_300",
        "offset": "0x2c30",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2F0",
        "offset": "0x2c40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2E0",
        "offset": "0x2c50",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D8",
        "offset": "0x2c58",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2D0",
        "offset": "0x2c60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2C8",
        "offset": "0x2c68",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2C0",
        "offset": "0x2c70",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_2B0",
        "offset": "0x2c80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_2A0",
        "offset": "0x2c90",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_290",
        "offset": "0x2ca0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_280",
        "offset": "0x2cb0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_270",
        "offset": "0x2cc0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_260",
        "offset": "0x2cd0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_258",
        "offset": "0x2cd8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_250",
        "offset": "0x2ce0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_240",
        "offset": "0x2cf0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_238",
        "offset": "0x2cf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_230",
        "offset": "0x2d00",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_228",
        "offset": "0x2d08",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_220",
        "offset": "0x2d10",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_210",
        "offset": "0x2d20",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_200",
        "offset": "0x2d30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x2d38",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0x2d40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0x2d48",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E0",
        "offset": "0x2d50",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1D0",
        "offset": "0x2d60",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x2d70",
        "size": "0x10",
        "type": "PSRWLOCK[2]"
      },
      {
        "name": "var_1B0",
        "offset": "0x2d80",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x2d90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_198",
        "offset": "0x2d98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x2da0",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_188",
        "offset": "0x2da8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_180",
        "offset": "0x2db0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_148",
        "offset": "0x2de8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_138",
        "offset": "0x2df8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_12A",
        "offset": "0x2e06",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_129",
        "offset": "0x2e07",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_128",
        "offset": "0x2e08",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "SRWLock",
        "offset": "0x2e10",
        "size": "0x10",
        "type": "PSRWLOCK[2]"
      },
      {
        "name": "var_110",
        "offset": "0x2e20",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_100",
        "offset": "0x2e30",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x2e40",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_E8",
        "offset": "0x2e48",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A8",
        "offset": "0x2e88",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x2e90",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_90",
        "offset": "0x2ea0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x2eb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x2eb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x2ec0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x2ec8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x2ed0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x2ed8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x2ee0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x2f30",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x2f38",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x2f48",
        "size": "0x8",
        "type": "_QWORD"
      }
    ]
  },
  "instruction_count": 100,
  "total_instructions": null,
  "cursor": {
    "next": 100
  }
}
```
