# Concrete provider sender installation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Bounded assembly and exact table bytes.

```json
{
  "tables": {
    "result": [
      {
        "addr": "0x1503BBC40",
        "data": "0x10 0x9a 0xb9 0x42 0x1 0x0 0x0 0x0 0xb0 0xf9 0xb 0x41 0x1 0x0 0x0 0x0 0x50 0xe7 0xb4 0x42 0x1 0x0 0x0 0x0 0x90 0xe7 0xb4 0x42 0x1 0x0 0x0 0x0 0x20 0xef 0xb4 0x42 0x1 0x0 0x0 0x0 0xe0 0xe7 0xb4 0x42 0x1 0x0 0x0 0x0 0x40 0xec 0xb4 0x42 0x1 0x0 0x0 0x0 0x90 0xec 0xb4 0x42 0x1 0x0 0x0 0x0 0xa0 0xf3 0xb4 0x42 0x1 0x0 0x0 0x0 0xc0 0xf1 0xb4 0x42 0x1 0x0 0x0 0x0 0xd0 0xf5 0xb4 0x42 0x1 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0 0x0"
      },
      {
        "addr": "0x1505B3E50",
        "data": "0x90 0x7b 0x97 0x47 0x1 0x0 0x0 0x0 0xd0 0x2f 0x94 0x47 0x1 0x0 0x0 0x0 0x90 0x63 0x95 0x47 0x1 0x0 0x0 0x0 0xc0 0x36 0xb2 0x42 0x1 0x0 0x0 0x0"
      }
    ]
  },
  "assembly": {
    "result": [
      {
        "query": {
          "mnem": null,
          "op0": null,
          "op1": null,
          "op2": null,
          "op_any": null,
          "func": null,
          "segment": null,
          "start": "0x1411C1ED4",
          "end": "0x1411C2218",
          "offset": 0,
          "count": 240,
          "max_scan_insns": 240,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x1411c1ed4",
            "end": "0x1411c2218"
          }
        ],
        "matches": [
          {
            "addr": "0x1411c1ed4",
            "disasm": "mov rax, qword ptr [rbp+310h+var_110]"
          },
          {
            "addr": "0x1411c1edb",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c1ede",
            "disasm": "jz short loc_1411C1EE7"
          },
          {
            "addr": "0x1411c1ee0",
            "disasm": "mov [rbp+310h+var_100], rdi"
          },
          {
            "addr": "0x1411c1ee7",
            "disasm": "mov r14d, 0A0h"
          },
          {
            "addr": "0x1411c1eed",
            "disasm": "add r14, [rbx]"
          },
          {
            "addr": "0x1411c1ef0",
            "disasm": "mov rax, [rsi]"
          },
          {
            "addr": "0x1411c1ef3",
            "disasm": "mov rax, [rax+198h]"
          },
          {
            "addr": "0x1411c1efa",
            "disasm": "lea r15, [rbp+310h+var_150]"
          },
          {
            "addr": "0x1411c1f01",
            "disasm": "mov rcx, rsi"
          },
          {
            "addr": "0x1411c1f04",
            "disasm": "mov rdx, r15"
          },
          {
            "addr": "0x1411c1f07",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x1411c1f0d",
            "disasm": "nop"
          },
          {
            "addr": "0x1411c1f0e",
            "disasm": "mov [rbp+310h+var_358], r15"
          },
          {
            "addr": "0x1411c1f12",
            "disasm": "mov rdi, [rsi+7C8h]"
          },
          {
            "addr": "0x1411c1f19",
            "disasm": "test rdi, rdi"
          },
          {
            "addr": "0x1411c1f1c",
            "disasm": "jz loc_1411C261F"
          },
          {
            "addr": "0x1411c1f22",
            "disasm": "xorps xmm0, xmm0"
          },
          {
            "addr": "0x1411c1f25",
            "disasm": "movaps [rbp+310h+var_A0], xmm0"
          },
          {
            "addr": "0x1411c1f2c",
            "disasm": "mov [rbp+310h+var_90], 0"
          },
          {
            "addr": "0x1411c1f37",
            "disasm": "mov rax, [rdi+10h]"
          },
          {
            "addr": "0x1411c1f3b",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c1f3e",
            "disasm": "jz short loc_1411C1FB9"
          },
          {
            "addr": "0x1411c1f40",
            "disasm": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "0x1411c1f44",
            "disasm": "mov r15, qword ptr [rbp+310h+var_A0+8]"
          },
          {
            "addr": "0x1411c1f4b",
            "disasm": "movups xmm0, xmmword ptr [rdi+8]"
          },
          {
            "addr": "0x1411c1f4f",
            "disasm": "mov rax, [rdi+8]"
          },
          {
            "addr": "0x1411c1f53",
            "disasm": "movaps [rbp+310h+var_A0], xmm0"
          },
          {
            "addr": "0x1411c1f5a",
            "disasm": "test r15, r15"
          },
          {
            "addr": "0x1411c1f5d",
            "disasm": "jz short loc_1411C1FCF"
          },
          {
            "addr": "0x1411c1f5f",
            "disasm": "lock dec dword ptr [r15+8]"
          },
          {
            "addr": "0x1411c1f64",
            "disasm": "jnz short loc_1411C1F8C"
          },
          {
            "addr": "0x1411c1f66",
            "disasm": "mov rax, [r15]"
          },
          {
            "addr": "0x1411c1f69",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c1f6c",
            "disasm": "mov rcx, r15"
          },
          {
            "addr": "0x1411c1f6f",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x1411c1f75",
            "disasm": "lock dec dword ptr [r15+0Ch]"
          },
          {
            "addr": "0x1411c1f7a",
            "disasm": "jnz short loc_1411C1F8C"
          },
          {
            "addr": "0x1411c1f7c",
            "disasm": "mov rax, [r15]"
          },
          {
            "addr": "0x1411c1f7f",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1f83",
            "disasm": "mov rcx, r15"
          },
          {
            "addr": "0x1411c1f86",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x1411c1f8c",
            "disasm": "mov rax, qword ptr [rbp+310h+var_A0]"
          },
          {
            "addr": "0x1411c1f93",
            "disasm": "jmp short loc_1411C1FCF"
          },
          {
            "addr": "0x1411c1f95",
            "disasm": "mov rax, [rdi+8]"
          },
          {
            "addr": "0x1411c1f99",
            "disasm": "mov qword ptr [rbp+310h+var_110], rax"
          },
          {
            "addr": "0x1411c1fa0",
            "disasm": "mov qword ptr [rbp+310h+var_110+8], 0"
          },
          {
            "addr": "0x1411c1fab",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c1fae",
            "disasm": "jnz loc_1411C1EE0"
          },
          {
            "addr": "0x1411c1fb4",
            "disasm": "jmp loc_1411C1EE7"
          },
          {
            "addr": "0x1411c1fb9",
            "disasm": "mov rax, [rdi+8]"
          },
          {
            "addr": "0x1411c1fbd",
            "disasm": "mov qword ptr [rbp+310h+var_A0], rax"
          },
          {
            "addr": "0x1411c1fc4",
            "disasm": "mov qword ptr [rbp+310h+var_A0+8], 0"
          },
          {
            "addr": "0x1411c1fcf",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c1fd2",
            "disasm": "jz loc_1411C261F"
          },
          {
            "addr": "0x1411c1fd8",
            "disasm": "mov [rbp+310h+var_90], rdi"
          },
          {
            "addr": "0x1411c1fdf",
            "disasm": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "0x1411c1fe2",
            "disasm": "jz loc_1411C261F"
          },
          {
            "addr": "0x1411c1fe8",
            "disasm": "lea rax, [rbp+310h+var_A0]"
          },
          {
            "addr": "0x1411c1fef",
            "disasm": "mov [rbp+310h+var_350], rax"
          },
          {
            "addr": "0x1411c1ff3",
            "disasm": "mov eax, dword ptr [rbp+310h+var_128]"
          },
          {
            "addr": "0x1411c1ff9",
            "disasm": "mov dword ptr [rbp+310h+var_348], eax"
          },
          {
            "addr": "0x1411c1ffc",
            "disasm": "lea rcx, [rsi+30h]"
          },
          {
            "addr": "0x1411c2000",
            "disasm": "mov rax, [rsi+30h]"
          },
          {
            "addr": "0x1411c2004",
            "disasm": "mov rax, [rax+48h]"
          },
          {
            "addr": "0x1411c2008",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x1411c200e",
            "disasm": "nop"
          },
          {
            "addr": "0x1411c200f",
            "disasm": "mov rdi, rax"
          },
          {
            "addr": "0x1411c2012",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x1411c2019",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x1411c201c",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c2020",
            "disasm": "mov edx, 68h ; 'h'"
          },
          {
            "addr": "0x1411c2025",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x1411c202b",
            "disasm": "nop"
          },
          {
            "addr": "0x1411c202c",
            "disasm": "mov rbx, rax"
          },
          {
            "addr": "0x1411c202f",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c2032",
            "disasm": "jz loc_1411C2675"
          },
          {
            "addr": "0x1411c2038",
            "disasm": "lea rax, off_150270BF0"
          },
          {
            "addr": "0x1411c203f",
            "disasm": "mov [rbp+310h+var_128], rbx"
          },
          {
            "addr": "0x1411c2046",
            "disasm": "mov [rbx], rax"
          },
          {
            "addr": "0x1411c2049",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x1411c2050",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x1411c2053",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c2057",
            "disasm": "mov edx, 18h"
          },
          {
            "addr": "0x1411c205c",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x1411c2062",
            "disasm": "nop"
          },
          {
            "addr": "0x1411c2063",
            "disasm": "mov r15, rax"
          },
          {
            "addr": "0x1411c2066",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c2069",
            "disasm": "jz loc_1411C2685"
          },
          {
            "addr": "0x1411c206f",
            "disasm": "mov [r15+8], r13"
          },
          {
            "addr": "0x1411c2073",
            "disasm": "lea rax, off_150270C00"
          },
          {
            "addr": "0x1411c207a",
            "disasm": "mov [r15], rax"
          },
          {
            "addr": "0x1411c207d",
            "disasm": "mov rax, r15"
          },
          {
            "addr": "0x1411c2080",
            "disasm": "add rax, 10h"
          },
          {
            "addr": "0x1411c2084",
            "disasm": "mov byte ptr [r15+10h], 1"
          },
          {
            "addr": "0x1411c2089",
            "disasm": "mov rcx, [rbp+310h+var_128]"
          },
          {
            "addr": "0x1411c2090",
            "disasm": "mov [rcx+8], rax"
          },
          {
            "addr": "0x1411c2094",
            "disasm": "mov [rcx+10h], r15"
          },
          {
            "addr": "0x1411c2098",
            "disasm": "mov [rcx+18h], r12b"
          },
          {
            "addr": "0x1411c209c",
            "disasm": "lea rax, off_1503BBC40"
          },
          {
            "addr": "0x1411c20a3",
            "disasm": "mov [rcx], rax"
          },
          {
            "addr": "0x1411c20a6",
            "disasm": "mov [rcx+20h], rdi"
          },
          {
            "addr": "0x1411c20aa",
            "disasm": "mov byte ptr [rcx+28h], 0"
          },
          {
            "addr": "0x1411c20ae",
            "disasm": "movups xmmword ptr [rcx+30h], xmm6"
          },
          {
            "addr": "0x1411c20b2",
            "disasm": "movups xmmword ptr [rcx+40h], xmm6"
          },
          {
            "addr": "0x1411c20b6",
            "disasm": "movups xmmword ptr [rcx+50h], xmm6"
          },
          {
            "addr": "0x1411c20ba",
            "disasm": "mov qword ptr [rcx+60h], 0"
          },
          {
            "addr": "0x1411c20c2",
            "disasm": "mov [rbp+310h+var_340], rcx"
          },
          {
            "addr": "0x1411c20c6",
            "disasm": "mov rax, [rsi]"
          },
          {
            "addr": "0x1411c20c9",
            "disasm": "mov rax, [rax+6B0h]"
          },
          {
            "addr": "0x1411c20d0",
            "disasm": "mov rdx, cs:__guard_dispatch_icall_fptr"
          },
          {
            "addr": "0x1411c20d7",
            "disasm": "mov [rbp+310h+var_5D], 1"
          },
          {
            "addr": "0x1411c20de",
            "disasm": "mov rcx, rsi"
          },
          {
            "addr": "0x1411c20e1",
            "disasm": "call rdx ; _guard_dispatch_icall_nop"
          },
          {
            "addr": "0x1411c20e3",
            "disasm": "nop"
          },
          {
            "addr": "0x1411c20e4",
            "disasm": "mov qword ptr [rbp+310h+var_338], rax"
          },
          {
            "addr": "0x1411c20e8",
            "disasm": "movaps [rbp+310h+var_1B0], xmm6"
          },
          {
            "addr": "0x1411c20ef",
            "disasm": "mov rax, qword ptr [rbp+310h+var_80+8]"
          },
          {
            "addr": "0x1411c20f6",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c20f9",
            "disasm": "jz short loc_1411C2108"
          },
          {
            "addr": "0x1411c20fb",
            "disasm": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "0x1411c20ff",
            "disasm": "mov rax, qword ptr [rbp+310h+var_80+8]"
          },
          {
            "addr": "0x1411c2106",
            "disasm": "jmp short loc_1411C210A"
          },
          {
            "addr": "0x1411c2108",
            "disasm": "xor eax, eax"
          },
          {
            "addr": "0x1411c210a",
            "disasm": "mov rcx, qword ptr [rbp+310h+var_80]"
          },
          {
            "addr": "0x1411c2111",
            "disasm": "mov rdx, [rbp+310h+var_70]"
          },
          {
            "addr": "0x1411c2118",
            "disasm": "mov qword ptr [rbp+310h+var_1B0], rcx"
          },
          {
            "addr": "0x1411c211f",
            "disasm": "mov qword ptr [rbp+310h+var_1B0+8], rax"
          },
          {
            "addr": "0x1411c2126",
            "disasm": "mov [rbp+310h+var_1A0], rdx"
          },
          {
            "addr": "0x1411c212d",
            "disasm": "mov byte ptr [rbp+310h+var_198], r12b"
          },
          {
            "addr": "0x1411c2134",
            "disasm": "xorps xmm0, xmm0"
          },
          {
            "addr": "0x1411c2137",
            "disasm": "movaps [rbp+310h+var_190], xmm0"
          },
          {
            "addr": "0x1411c213e",
            "disasm": "mov rax, qword ptr [rbp+310h+var_110+8]"
          },
          {
            "addr": "0x1411c2145",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c2148",
            "disasm": "jz short loc_1411C2157"
          },
          {
            "addr": "0x1411c214a",
            "disasm": "lock inc dword ptr [rax+8]"
          },
          {
            "addr": "0x1411c214e",
            "disasm": "mov rax, qword ptr [rbp+310h+var_110+8]"
          },
          {
            "addr": "0x1411c2155",
            "disasm": "jmp short loc_1411C2159"
          },
          {
            "addr": "0x1411c2157",
            "disasm": "xor eax, eax"
          },
          {
            "addr": "0x1411c2159",
            "disasm": "mov rcx, qword ptr [rbp+310h+var_110]"
          },
          {
            "addr": "0x1411c2160",
            "disasm": "mov rdx, [rbp+310h+var_100]"
          },
          {
            "addr": "0x1411c2167",
            "disasm": "mov qword ptr [rbp+310h+var_190], rcx"
          },
          {
            "addr": "0x1411c216e",
            "disasm": "mov qword ptr [rbp+310h+var_190+8], rax"
          },
          {
            "addr": "0x1411c2175",
            "disasm": "mov qword ptr [rbp+310h+var_180], rdx"
          },
          {
            "addr": "0x1411c217c",
            "disasm": "lea rax, sub_141235730"
          },
          {
            "addr": "0x1411c2183",
            "disasm": "mov qword ptr [rbp+310h+var_338+8], rax"
          },
          {
            "addr": "0x1411c2187",
            "disasm": "lea rax, [rbp+310h+var_1B0]"
          },
          {
            "addr": "0x1411c218e",
            "disasm": "mov [rbp+310h+var_328], rax"
          },
          {
            "addr": "0x1411c2192",
            "disasm": "mov rax, [rsi+740h]"
          },
          {
            "addr": "0x1411c2199",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c219c",
            "disasm": "jz loc_1411C261F"
          },
          {
            "addr": "0x1411c21a2",
            "disasm": "mov rcx, [rax+10h]"
          },
          {
            "addr": "0x1411c21a6",
            "disasm": "test rcx, rcx"
          },
          {
            "addr": "0x1411c21a9",
            "disasm": "jz short loc_1411C21B5"
          },
          {
            "addr": "0x1411c21ab",
            "disasm": "lock inc dword ptr [rcx+8]"
          },
          {
            "addr": "0x1411c21af",
            "disasm": "mov rcx, [rax+10h]"
          },
          {
            "addr": "0x1411c21b3",
            "disasm": "jmp short loc_1411C21B7"
          },
          {
            "addr": "0x1411c21b5",
            "disasm": "xor ecx, ecx"
          },
          {
            "addr": "0x1411c21b7",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c21bb",
            "disasm": "mov rdx, rax"
          },
          {
            "addr": "0x1411c21be",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c21c1",
            "disasm": "jz short loc_1411C21CA"
          },
          {
            "addr": "0x1411c21c3",
            "disasm": "mov rdx, [rsi+748h]"
          },
          {
            "addr": "0x1411c21ca",
            "disasm": "mov qword ptr [rbp+310h+var_C0], rax"
          },
          {
            "addr": "0x1411c21d1",
            "disasm": "mov qword ptr [rbp+310h+var_C0+8], rcx"
          },
          {
            "addr": "0x1411c21d8",
            "disasm": "mov [rbp+310h+var_B0], rdx"
          },
          {
            "addr": "0x1411c21df",
            "disasm": "jz loc_1411C261F"
          },
          {
            "addr": "0x1411c21e5",
            "disasm": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "0x1411c21e8",
            "disasm": "jz loc_1411C261F"
          },
          {
            "addr": "0x1411c21ee",
            "disasm": "lea rax, sub_141236860"
          },
          {
            "addr": "0x1411c21f5",
            "disasm": "mov [rbp+310h+var_320], rax"
          },
          {
            "addr": "0x1411c21f9",
            "disasm": "lea rax, [rbp+310h+var_C0]"
          },
          {
            "addr": "0x1411c2200",
            "disasm": "mov [rbp+310h+var_318], rax"
          },
          {
            "addr": "0x1411c2204",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c2207",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c220b",
            "disasm": "lea rdx, [rbp+310h+var_358]"
          },
          {
            "addr": "0x1411c220f",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c2212",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          }
        ],
        "count": 178,
        "cursor": {
          "done": true
        },
        "scanned": 178,
        "truncated": false,
        "next_start": null,
        "error": null
      },
      {
        "query": {
          "mnem": null,
          "op0": null,
          "op1": null,
          "op2": null,
          "op_any": null,
          "func": null,
          "segment": null,
          "start": "0x147942FD0",
          "end": "0x147943050",
          "offset": 0,
          "count": 50,
          "max_scan_insns": 50,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x147942fd0",
            "end": "0x147943050"
          }
        ],
        "matches": [
          {
            "addr": "0x147942fd0",
            "disasm": "push rbp"
          },
          {
            "addr": "0x147942fd1",
            "disasm": "push r15"
          },
          {
            "addr": "0x147942fd3",
            "disasm": "push r14"
          },
          {
            "addr": "0x147942fd5",
            "disasm": "push r13"
          },
          {
            "addr": "0x147942fd7",
            "disasm": "push r12"
          },
          {
            "addr": "0x147942fd9",
            "disasm": "push rsi"
          },
          {
            "addr": "0x147942fda",
            "disasm": "push rdi"
          },
          {
            "addr": "0x147942fdb",
            "disasm": "push rbx"
          },
          {
            "addr": "0x147942fdc",
            "disasm": "sub rsp, 7B8h"
          },
          {
            "addr": "0x147942fe3",
            "disasm": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "0x147942feb",
            "disasm": "movaps [rbp+770h+var_50], xmm6"
          },
          {
            "addr": "0x147942ff2",
            "disasm": "mov [rbp+770h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "0x147942ffd",
            "disasm": "mov [rbp+770h+var_70], rdx"
          },
          {
            "addr": "0x147943004",
            "disasm": "mov rsi, rcx"
          },
          {
            "addr": "0x147943007",
            "disasm": "mov rax, [rcx+0A98h]"
          },
          {
            "addr": "0x14794300e",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x147943011",
            "disasm": "jz loc_14794386C"
          },
          {
            "addr": "0x147943017",
            "disasm": "cmp byte ptr [rax], 0"
          },
          {
            "addr": "0x14794301a",
            "disasm": "jnz short loc_147943029"
          },
          {
            "addr": "0x14794301c",
            "disasm": "mov rax, cs:qword_153959D98"
          },
          {
            "addr": "0x147943023",
            "disasm": "mov dword ptr [rax], 0DEADC0DEh"
          },
          {
            "addr": "0x147943029",
            "disasm": "mov rcx, [rsi+0AA8h]"
          },
          {
            "addr": "0x147943030",
            "disasm": "lea rax, off_150288BD0"
          },
          {
            "addr": "0x147943037",
            "disasm": "mov qword ptr [rbp+770h+Src], rax"
          },
          {
            "addr": "0x14794303e",
            "disasm": "lea rax, [rsi-0A0h]"
          },
          {
            "addr": "0x147943045",
            "disasm": "mov qword ptr [rbp+770h+Src+8], rax"
          },
          {
            "addr": "0x14794304c",
            "disasm": "lea rdx, [rbp+770h+Src]"
          }
        ],
        "count": 27,
        "cursor": {
          "done": true
        },
        "scanned": 27,
        "truncated": false,
        "next_start": null,
        "error": null
      },
      {
        "query": {
          "mnem": null,
          "op0": null,
          "op1": null,
          "op2": null,
          "op_any": null,
          "func": null,
          "segment": null,
          "start": "0x14794360F",
          "end": "0x147943646",
          "offset": 0,
          "count": 40,
          "max_scan_insns": 40,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x14794360f",
            "end": "0x147943646"
          }
        ],
        "matches": [
          {
            "addr": "0x14794360f",
            "disasm": "mov rcx, [rbp+770h+var_70]"
          },
          {
            "addr": "0x147943616",
            "disasm": "mov rax, [rcx+18h]"
          },
          {
            "addr": "0x14794361a",
            "disasm": "mov qword ptr [rcx+18h], 0"
          },
          {
            "addr": "0x147943622",
            "disasm": "mov rcx, [rsi+160h]"
          },
          {
            "addr": "0x147943629",
            "disasm": "mov [rsi+160h], rax"
          },
          {
            "addr": "0x147943630",
            "disasm": "test rcx, rcx"
          },
          {
            "addr": "0x147943633",
            "disasm": "jz short loc_147943646"
          },
          {
            "addr": "0x147943635",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x147943638",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x14794363b",
            "disasm": "mov edx, 1"
          },
          {
            "addr": "0x147943640",
            "disasm": "call cs:__guard_dispatch_icall_fptr"
          }
        ],
        "count": 11,
        "cursor": {
          "done": true
        },
        "scanned": 11,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  }
}
```
