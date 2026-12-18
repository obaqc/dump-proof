# Provider callable identity assembly and decompilation

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Bounded ranges are explicitly scoped; address-free decompilation remains subject to tool truncation.

```json
{
  "callableInstallation": {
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
          "start": "0x1411C167F",
          "end": "0x1411C1793",
          "offset": 0,
          "count": 100,
          "max_scan_insns": 100,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x1411c167f",
            "end": "0x1411c1793"
          }
        ],
        "matches": [
          {
            "addr": "0x1411c167f",
            "disasm": "mov [rbp+310h+var_238], 0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c168a",
            "disasm": "lea rax, off_1503232C0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1691",
            "disasm": "mov [rbp+310h+var_240], rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1698",
            "disasm": "mov rcx, cs:off_1538E3BF8",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c169f",
            "disasm": "mov rax, [rcx]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16a2",
            "disasm": "mov rax, [rax+8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16a6",
            "disasm": "mov edx, 50h ; 'P'",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16ab",
            "disasm": "call cs:__guard_dispatch_icall_fptr",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16b1",
            "disasm": "nop",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16b2",
            "disasm": "mov r14, rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16b5",
            "disasm": "test rax, rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16b8",
            "disasm": "jz loc_1411C2645",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16be",
            "disasm": "movaps xmm0, [rbp+310h+var_110]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16c5",
            "disasm": "movups xmmword ptr [r14], xmm0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16c9",
            "disasm": "xorps xmm0, xmm0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16cc",
            "disasm": "movaps [rbp+310h+var_110], xmm0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16d3",
            "disasm": "mov rax, [rbp+310h+var_100]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16da",
            "disasm": "mov [r14+10h], rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16de",
            "disasm": "mov [rbp+310h+var_100], 0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16e9",
            "disasm": "movups xmmword ptr [r14+18h], xmm0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16ee",
            "disasm": "mov rax, qword ptr [rbp+310h+var_F8+8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16f5",
            "disasm": "test rax, rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16f8",
            "disasm": "jz short loc_1411C1707",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16fa",
            "disasm": "lock inc dword ptr [rax+8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c16fe",
            "disasm": "mov rax, qword ptr [rbp+310h+var_F8+8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1705",
            "disasm": "jmp short loc_1411C1709",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1707",
            "disasm": "xor eax, eax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1709",
            "disasm": "mov rcx, qword ptr [rbp+310h+var_F8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1710",
            "disasm": "mov [r14+18h], rcx",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1714",
            "disasm": "mov [r14+20h], rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1718",
            "disasm": "mov rax, [rbp+310h+var_E8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c171f",
            "disasm": "mov [r14+28h], rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1723",
            "disasm": "test rcx, rcx",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1726",
            "disasm": "jz loc_1411C261F",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c172c",
            "disasm": "cmp byte ptr [rcx], 0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c172f",
            "disasm": "jz loc_1411C261F",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1735",
            "disasm": "mov rax, [rbp+310h+var_E0]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c173c",
            "disasm": "mov [r14+30h], rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1740",
            "disasm": "movups xmmword ptr [r14+38h], xmm0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1745",
            "disasm": "mov rax, qword ptr [rbp+310h+var_D8+8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c174c",
            "disasm": "test rax, rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c174f",
            "disasm": "jz short loc_1411C175E",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1751",
            "disasm": "lock inc dword ptr [rax+8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1755",
            "disasm": "mov rax, qword ptr [rbp+310h+var_D8+8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c175c",
            "disasm": "jmp short loc_1411C1760",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c175e",
            "disasm": "xor eax, eax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1760",
            "disasm": "mov rcx, qword ptr [rbp+310h+var_D8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1767",
            "disasm": "mov [r14+38h], rcx",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c176b",
            "disasm": "mov [r14+40h], rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c176f",
            "disasm": "mov rax, [rbp+310h+var_C8]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1776",
            "disasm": "mov [r14+48h], rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c177a",
            "disasm": "test rcx, rcx",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c177d",
            "disasm": "jz loc_1411C261F",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1783",
            "disasm": "cmp byte ptr [rcx], 0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1786",
            "disasm": "jz loc_1411C261F",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c178c",
            "disasm": "mov [rbp+310h+var_238], r14",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          }
        ],
        "count": 56,
        "cursor": {
          "done": true
        },
        "scanned": 56,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  },
  "providerConstruction": {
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
          "start": "0x1411C1A64",
          "end": "0x1411C1AB1",
          "offset": 0,
          "count": 100,
          "max_scan_insns": 100,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x1411c1a64",
            "end": "0x1411c1ab1"
          }
        ],
        "matches": [
          {
            "addr": "0x1411c1a64",
            "disasm": "mov rdi, rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a67",
            "disasm": "test rax, rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a6a",
            "disasm": "jz loc_1411C2665",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a70",
            "disasm": "mov r13, 100000001h",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a7a",
            "disasm": "mov [rdi+8], r13",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a7e",
            "disasm": "lea rax, off_150311E10",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a85",
            "disasm": "mov [rdi], rax",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a88",
            "disasm": "mov r12, rdi",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a8b",
            "disasm": "add r12, 10h",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a8f",
            "disasm": "lea rdx, [rbp+310h+var_358]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a93",
            "disasm": "mov rcx, r12",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a96",
            "disasm": "mov [rbp+310h+var_1C0], rdi",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1a9d",
            "disasm": "call sub_14793EDC0",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1aa2",
            "disasm": "nop",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1aa3",
            "disasm": "mov [rbx], r12",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1aa6",
            "disasm": "mov rdx, [rbp+310h+var_1C0]",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          },
          {
            "addr": "0x1411c1aad",
            "disasm": "mov [rbx+8], rdx",
            "fn": {
              "addr": "0x1411c0e80",
              "name": "sub_1411C0E80",
              "size": "0x1815"
            }
          }
        ],
        "count": 17,
        "cursor": {
          "done": true
        },
        "scanned": 17,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  },
  "callableTransfer": {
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
          "start": "0x14793EFB0",
          "end": "0x14793EFFE",
          "offset": 0,
          "count": 100,
          "max_scan_insns": 100,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x14793efb0",
            "end": "0x14793effe"
          }
        ],
        "matches": [
          {
            "addr": "0x14793efb0",
            "disasm": "lea rdx, [r13+140h]",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efb7",
            "disasm": "movups xmmword ptr [r13+140h], xmm6",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efbf",
            "disasm": "mov rax, [rsi+118h]",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efc6",
            "disasm": "test rax, rax",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efc9",
            "disasm": "mov [rbp+770h+var_D0], rdx",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efd0",
            "disasm": "jz short loc_14793EFEA",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efd2",
            "disasm": "lea rdi, [rsi+118h]",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efd9",
            "disasm": "mov rax, [rax]",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efdc",
            "disasm": "mov rcx, rdi",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efdf",
            "disasm": "call cs:__guard_dispatch_icall_fptr",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efe5",
            "disasm": "mov rax, [rdi]",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efe8",
            "disasm": "jmp short loc_14793EFEC",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efea",
            "disasm": "xor eax, eax",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793efec",
            "disasm": "mov qword ptr [rsi+118h], 0",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          },
          {
            "addr": "0x14793eff7",
            "disasm": "mov [r13+140h], rax",
            "fn": {
              "addr": "0x14793edc0",
              "name": "sub_14793EDC0",
              "size": "0x258c"
            }
          }
        ],
        "count": 15,
        "cursor": {
          "done": true
        },
        "scanned": 15,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  },
  "decompilation": [
    {
      "addr": "0x14793EDC0",
      "code": "// Hidden C++ exception states: #wind=44\n__int64 __fastcall sub_14793EDC0(__int64 a1, _QWORD *a2)\n{\n  __int64 v4; // rax\n  __int64 *v5; // rcx\n  __int64 v6; // r8\n  void (__fastcall **v7)(__int64); // rax\n  __int64 v8; // rax\n  void (__fastcall **v9)(__int64); // rax\n  __int64 v10; // rax\n  _QWORD *ThreadLocalStoragePointer; // rdx\n  void (__fastcall **v12)(__int64); // rax\n  __int64 v13; // rax\n  __int64 v14; // rbx\n  __int64 v15; // rax\n  volatile signed __int32 *v16; // rdi\n  _BYTE *v17; // rax\n  __int64 v18; // rax\n  __int64 v19; // rax\n  __int64 v20; // rdi\n  __int64 v21; // rcx\n  _QWORD *v22; // rdi\n  _QWORD *v23; // rdi\n  __int64 v24; // rbx\n  __int64 v25; // rdi\n  __int64 v26; // rax\n  __int64 *v27; // rcx\n  __int64 v28; // rdi\n  __int64 v29; // rbx\n  __int128 v30; // rax\n  __int64 v31; // rcx\n  int v32; // edi\n  _QWORD *v33; // rbx\n  __int64 v34; // rbx\n  _QWORD *v35; // rcx\n  _QWORD *v36; // r13\n  __int64 v37; // rbx\n  volatile signed __int32 *v38; // rdi\n  volatile signed __int32 *v39; // rdi\n  __int64 v40; // rdi\n  _QWORD *v41; // rdi\n  __int64 v42; // rdi\n  _QWORD *v43; // rcx\n  __int64 v44; // rax\n  __int64 v45; // rdi\n  __int64 v46; // rbx\n  __int64 v47; // r8\n  void (__fastcall *v48)(__int64, _QWORD *); // rax\n  __int64 v49; // rcx\n  _QWORD *v50; // rdi\n  __int64 v51; // rax\n  _QWORD *v52; // rcx\n  _QWORD *v53; // rdi\n  __int64 v54; // rcx\n  _QWORD *v55; // rax\n  _OWORD *v56; // rdi\n  _OWORD *v57; // rax\n  __int64 v58; // rcx\n  _QWORD *v59; // rax\n  __int64 v60; // rdx\n  unsigned int v61; // ebx\n  __int128 v62; // rax\n  __int64 v63; // r8\n  __int64 v64; // r15\n  volatile signed __int32 *v65; // rdi\n  volatile signed __int32 *v66; // rdi\n  volatile signed __int32 *v67; // rdi\n  volatile signed __int32 *v68; // rdi\n  _OWORD *v69; // rdi\n  _QWORD *v70; // rdi\n  _QWORD *v71; // rax\n  _QWORD *v72; // rcx\n  _QWORD *v73; // rbx\n  _QWORD *v74; // r12\n  __int64 v75; // rcx\n  unsigned __int64 v76; // rdx\n  _QWORD *v77; // r15\n  __int64 v78; // rax\n  __int64 v79; // rdi\n  PSRWLOCK v80; // rax\n  __int64 v81; // r15\n  __int64 v82; // rax\n  __int64 v83; // rcx\n  __int64 v84; // rcx\n  volatile signed __int32 *v85; // rbx\n  volatile signed __int32 *v86; // rcx\n  volatile signed __int32 *v87; // rdi\n  volatile signed __int32 *v88; // rdi\n  __int64 v89; // rax\n  __int64 v90; // rax\n  __int64 v91; // rax\n  __int64 v92; // rax\n  __int64 v93; // rax\n  __int64 v94; // rax\n  __int64 v95; // rax\n  __int64 v96; // rax\n  __int64 v97; // rsi\n  __int64 v98; // rbx\n  __int64 *v99; // rax\n  volatile signed __int32 *v100; // rsi\n  _BYTE *v101; // rax\n  __int64 v102; // r8\n  __int64 v103; // rsi\n  _QWORD *v104; // rsi\n  __int64 v105; // rdx\n  __int64 v106; // rax\n  _QWORD *v107; // rcx\n  __int64 v108; // rcx\n  volatile signed __int32 *v109; // rsi\n  __int64 v110; // rsi\n  __int64 *v111; // rsi\n  void (__fastcall ***v112)(_QWORD, __int64); // rcx\n  __int64 v113; // rax\n  _BYTE *v114; // rax\n  __int64 v115; // rcx\n  __int64 v116; // rdx\n  __int64 v117; // rcx\n  _QWORD *v118; // rsi\n  __int64 v119; // r9\n  __int64 v120; // rcx\n  __int64 v121; // rcx\n  volatile signed __int32 *v122; // rsi\n  volatile signed __int32 *v123; // rsi\n  unsigned __int64 v124; // rax\n  __int64 v125; // rdx\n  __int64 v126; // rax\n  int v127; // ecx\n  __int64 v128; // rcx\n  __int64 v129; // rsi\n  PSRWLOCK v130; // rcx\n  __int64 v131; // rax\n  __int64 **v132; // r8\n  __int64 **v133; // rdx\n  __int64 v134; // r9\n  __int64 **v135; // r8\n  __int64 **v136; // rdx\n  PSRWLOCK SRWLock[2]; // [rsp+98h] [rbp-40h] BYREF\n  __int128 v139; // [rsp+A8h] [rbp-30h]\n  __int64 v140; // [rsp+B8h] [rbp-20h]\n  __int64 v141; // [rsp+498h] [rbp+3C0h]\n  _QWORD v142[8]; // [rsp+4A0h] [rbp+3C8h] BYREF\n  _QWORD v143[8]; // [rsp+4E0h] [rbp+408h] BYREF\n  _QWORD v144[3]; // [rsp+520h] [rbp+448h] BYREF\n  unsigned __int64 v145; // [rsp+538h] [rbp+460h]\n  _QWORD v146[2]; // [rsp+540h] [rbp+468h] BYREF\n  _QWORD v147[2]; // [rsp+550h] [rbp+478h] BYREF\n  _QWORD v148[51]; // [rsp+560h] [rbp+488h] BYREF\n  __int128 v149; // [rsp+6F8h] [rbp+620h] BYREF\n  const char *v150; // [rsp+708h] [rbp+630h]\n  __int64 v151; // [rsp+710h] [rbp+638h]\n  _QWORD v152[2]; // [rsp+748h] [rbp+670h] BYREF\n  __int64 v153; // [rsp+758h] [rbp+680h]\n  unsigned __int64 v154; // [rsp+760h] [rbp+688h]\n  __int64 v155; // [rsp+768h] [rbp+690h]\n  __int64 v156; // [rsp+770h] [rbp+698h]\n  __int64 v157; // [rsp+778h] [rbp+6A0h]\n  __int64 v158; // [rsp+780h] [rbp+6A8h]\n  __int64 v159; // [rsp+788h] [rbp+6B0h]\n  _OWORD *v160; // [rsp+790h] [rbp+6B8h]\n  PSRWLOCK v161; // [rsp+798h] [rbp+6C0h]\n  char v162; // [rsp+7A0h] [rbp+6C8h]\n  __int128 v163; // [rsp+7A8h] [rbp+6D0h]\n  __int64 v164; // [rsp+7B8h] [rbp+6E0h]\n  _QWORD *v165; // [rsp+7C0h] [rbp+6E8h]\n  PSRWLOCK *v166; // [rsp+7C8h] [rbp+6F0h]\n  __int64 *v167; // [rsp+7D0h] [rbp+6F8h]\n  __int64 v168; // [rsp+7D8h] [rbp+700h]\n  _QWORD *v169; // [rsp+7E0h] [rbp+708h]\n  __int64 v170; // [rsp+7E8h] [rbp+710h]\n  __int64 v171; // [rsp+7F0h] [rbp+718h]\n\n  v171 = -2;\n  *(_QWORD *)a1 = &off_150270BF0;\n  v4 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24);\n  if ( !v4 )\n  {\n    sub_141320A60(24);\n    v4 = 0;\n  }\n  *(_QWORD *)(v4 + 8) = 0x100000001LL;\n  *(_QWORD *)v4 = off_150270C00;\n  *(_BYTE *)(v4 + 16) = 1;\n  *(_QWORD *)(a1 + 8) = v4 + 16;\n  *(_QWORD *)(a1 + 16) = v4;\n  *(_QWORD *)a1 = &off_1505B3FA0;\n  *(_QWORD *)(a1 + 24) = &off_1505B4B78;\n  *(_QWORD *)(a1 + 32) = &off_15031D600;\n  *(_OWORD *)(a1 + 64) = 0;\n  *(_OWORD *)(a1 + 80) = 0;\n  *(_OWORD *)(a1 + 96) = 0;\n  *(_OWORD *)(a1 + 112) = 0;\n  *(_QWORD *)(a1 + 128) = 0;\n  *(_OWORD *)(a1 + 40) = 0;\n  *(_DWORD *)(a1 + 56) = 0;\n  Mtx_init_in_situ((_Mtx_t)(a1 + 56), 2);\n  *(_OWORD *)(a1 + 168) = 0;\n  *(_QWORD *)a1 = off_1505B31B0;\n  *(_QWORD *)(a1 + 24) = off_1505B3D88;\n  *(_QWORD *)(a1 + 32) = &off_1505B3D90;\n  *(_QWORD *)(a1 + 136) = off_1505B3DC0;\n  *(_QWORD *)(a1 + 144) = off_1505B3E10;\n  *(_QWORD *)(a1 + 152) = &off_1505B3E30;\n  *(_QWORD *)(a1 + 160) = off_1505B3E50;\n  *(_DWORD *)(a1 + 184) = 0;\n  *(_OWORD *)(a1 + 192) = 0;\n  v7 = (void (__fastcall **)(__int64))a2[19];\n  v155 = a1 + 192;\n  if ( v7 )\n  {\n    (*v7)((__int64)(a2 + 19));\n    v8 = a2[19];\n  }\n  else\n  {\n    v8 = 0;\n  }\n  a2[19] = 0;\n  *(_QWORD *)(a1 + 192) = v8;\n  *(_OWORD *)(a1 + 256) = 0;\n  v9 = (void (__fastcall **)(__int64))a2[27];\n  v156 = a1 + 256;\n  if ( v9 )\n  {\n    (*v9)((__int64)(a2 + 27));\n    v10 = a2[27];\n  }\n  else\n  {\n    v10 = 0;\n  }\n  a2[27] = 0;\n  *(_QWORD *)(a1 + 256) = v10;\n  ThreadLocalStoragePointer = (_QWORD *)(a1 + 320);\n  *(_OWORD *)(a1 + 320) = 0;\n  v12 = (void (__fastcall **)(__int64))a2[35];\n  v157 = a1 + 320;\n  if ( v12 )\n  {\n    (*v12)((__int64)(a2 + 35));\n    v13 = a2[35];\n  }\n  else\n  {\n    v13 = 0;\n  }\n  a2[35] = 0;\n  *(_QWORD *)(a1 + 320) = v13;\n  *(_OWORD *)(a1 + 384) = 0;\n  *(_QWORD *)(a1 + 400) = 0;\n  v148[1] = a1 + 408;\n  v14 = a2[2];\n  *(_OWORD *)(a1 + 408) = 0;\n  *(_QWORD *)(a1 + 424) = 0;\n  v15 = *(_QWORD *)(v14 + 16);\n  if ( v15 )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v15 + 8));\n    v16 = *(volatile signed __int32 **)(a1 + 416);\n    v17 = *(_BYTE **)(v14 + 8);\n    *(_OWORD *)(a1 + 408) = *(_OWORD *)(v14 + 8);\n    if ( v16 )\n    {\n      if ( !_InterlockedDecrement(v16 + 2) )\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v16)(v16);\n        if ( !_InterlockedDecrement(v16 + 3) )\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v16 + 8LL))(v16);\n      }\n      v17 = *(_BYTE **)(a1 + 408);\n    }\n  }\n  else\n  {\n    v17 = *(_BYTE **)(v14 + 8);\n    *(_QWORD *)(a1 + 408) = v17;\n    *(_QWORD *)(a1 + 416) = 0;\n  }\n  if ( !v17 )\n    goto LABEL_263;\n  *(_QWORD *)(a1 + 424) = v14;\n  if ( !*v17 )\n    goto LABEL_263;\n  *(_QWORD *)(a1 + 432) = a2[3];\n  *(_OWORD *)(a1 + 440) = 0;\n  v18 = a2[5];\n  if ( v18 )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v18 + 8));\n    v19 = a2[5];\n  }\n  else\n  {\n    v19 = 0;\n  }\n  v5 = (__int64 *)a2[4];\n  *(_QWORD *)(a1 + 440) = v5;\n  *(_QWORD *)(a1 + 448) = v19;\n  *(_QWORD *)(a1 + 456) = a2[6];\n  if ( !v5 || !*(_BYTE *)v5 )\n    goto LABEL_263;\n  v148[2] = a1 + 32;\n  v148[3] = a1 + 384;\n  v148[4] = a1 + 440;\n  *(_QWORD *)(a1 + 464) = *a2;\n  *(_QWORD *)(a1 + 472) = a2[1];\n  *(_QWORD *)(a1 + 480) = 0;\n  *(_BYTE *)(a1 + 488) = 0;\n  v148[5] = a1 + 496;\n  v148[6] = a1 + 504;\n  v148[7] = a1 + 528;\n  *(_OWORD *)(a1 + 496) = 0;\n  *(_OWORD *)(a1 + 512) = 0;\n  v170 = a1;\n  *(_QWORD *)(a1 + 528) = 0;\n  v20 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 160);\n  if ( !v20 )\n    sub_141320A60(160);\n  *(_QWORD *)v20 = &off_15032E180;\n  *(_BYTE *)(v20 + 8) = 0;\n  *(_BYTE *)(v20 + 9) &= 0xF8u;\n  *(_DWORD *)(v20 + 12) = 0;\n  *(_QWORD *)(v20 + 72) = 0;\n  *(_QWORD *)(v20 + 136) = 0;\n  v21 = v170;\n  *(_QWORD *)(v20 + 144) = v170;\n  *(_WORD *)(v20 + 152) = 0;\n  *(_DWORD *)(v20 + 156) = 0;\n  *(_QWORD *)(v21 + 536) = v20;\n  v148[8] = v21 + 544;\n  v148[9] = v21 + 552;\n  v148[10] = v21 + 576;\n  *(_OWORD *)(v21 + 544) = 0;\n  *(_OWORD *)(v21 + 560) = 0;\n  *(_OWORD *)(v21 + 576) = 0;\n  *(_QWORD *)(v21 + 592) = 0;\n  *(_DWORD *)(v21 + 600) = -1;\n  *(_OWORD *)(v21 + 608) = 0;\n  *(_DWORD *)(v21 + 624) = -1;\n  *(_OWORD *)(v21 + 632) = 0;\n  *(_DWORD *)(v21 + 648) = -1;\n  v148[11] = v21 + 656;\n  *(_QWORD *)(v21 + 664) = v21 + 664;\n  *(_QWORD *)(v21 + 672) = v21 + 664;\n  *(_DWORD *)(v21 + 680) = 0;\n  *(_QWORD *)(v21 + 656) = off_150272218;\n  *(_QWORD *)(v21 + 696) = &off_150275D10;\n  v148[12] = v21 + 704;\n  v148[13] = v21 + 728;\n  *(_OWORD *)(v21 + 728) = 0;\n  *(_QWORD *)(v21 + 744) = 0;\n  *(_OWORD *)(v21 + 704) = 0;\n  *(_DWORD *)(v21 + 720) = 0;\n  *(_WORD *)(v21 + 752) = 1;\n  *(_QWORD *)(v21 + 760) = off_150271E50;\n  v148[27] = v21 + 760;\n  *(_QWORD *)(v21 + 816) = v21 + 760;\n  *(_OWORD *)(v21 + 836) = 0;\n  *(_OWORD *)(v21 + 824) = 0;\n  *(_DWORD *)(v21 + 852) = 1065353216;\n  v158 = v21 + 864;\n  *(_OWORD *)(v21 + 856) = 0;\n  *(_QWORD *)(v21 + 872) = 0;\n  v22 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    72);\n  if ( !v22 )\n    sub_141320A60(72);\n  v22[1] = 0x100000001LL;\n  *v22 = off_15036F860;\n  v169 = v22;\n  v23 = v22 + 2;\n  SRWLock[0] = (PSRWLOCK)xmmword_150277450;\n  SRWLock[1] = nullptr;\n  sub_140FE4E40(v23, SRWLock);\n  v24 = v170;\n  *(_QWORD *)(v170 + 880) = v23;\n  *(_QWORD *)(v24 + 888) = v169;\n  *(_QWORD *)(v24 + 896) = 0;\n  v159 = v24 + 904;\n  ((void (*)(void))sub_144B81480)();\n  v169 = (_QWORD *)(v24 + 968);\n  ((void (*)(void))sub_144B81480)();\n  sub_144B81480(v24 + 1032);\n  *(_DWORD *)(v24 + 1096) = 1065353216;\n  *(_OWORD *)(v24 + 1100) = 0;\n  *(_DWORD *)(v24 + 1116) = 1065353216;\n  *(_OWORD *)(v24 + 1120) = 0;\n  *(_DWORD *)(v24 + 1136) = 1065353216;\n  *(_OWORD *)(v24 + 1140) = 0;\n  *(_DWORD *)(v24 + 1156) = 1065353216;\n  *(_OWORD *)(v24 + 1160) = 0;\n  *(_OWORD *)(v24 + 1176) = 0;\n  *(_OWORD *)(v24 + 1192) = 0;\n  *(_OWORD *)(v24 + 1208) = 0;\n  *(_OWORD *)(v24 + 1224) = 0;\n  *(_OWORD *)(v24 + 1240) = 0;\n  *(_OWORD *)(v24 + 1256) = 0;\n  *(_OWORD *)(v24 + 1272) = 0;\n  *(_OWORD *)(v24 + 1288) = 0;\n  *(_OWORD *)(v24 + 1304) = 0;\n  *(_OWORD *)(v24 + 1320) = 0;\n  *(_OWORD *)(v24 + 1336) = 0;\n  *(_OWORD *)(v24 + 1352) = 0;\n  *(_OWORD *)(v24 + 1368) = 0;\n  *(_OWORD *)(v24 + 1384) = 0;\n  *(_OWORD *)(v24 + 1400) = 0;\n  *(_OWORD *)(v24 + 1416) = xmmword_150282040;\n  *(_BYTE *)(v24 + 1432) = 0;\n  *(_OWORD *)(v24 + 1436) = xmmword_150282040;\n  *(_BYTE *)(v24 + 1452) = 0;\n  *(_QWORD *)(v24 + 1456) = 0;\n  *(_DWORD *)(v24 + 1464) = 0;\n  *(_OWORD *)(v24 + 1472) = 0;\n  v25 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 32);\n  if ( !v25 )\n    sub_141320A60(32);\n  v26 = v170;\n  v27 = (__int64 *)(v170 + 1472);\n  v148[14] = v170 + 1472;\n  *(_QWORD *)v25 = v25;\n  *(_QWORD *)(v25 + 8) = v25;\n  *(_QWORD *)(v25 + 16) = v25;\n  *(_WORD *)(v25 + 24) = 257;\n  *v27 = v25;\n  *(_BYTE *)(v26 + 1488) = 0;\n  *(_OWORD *)(v26 + 1492) = 0;\n  *(_OWORD *)(v26 + 1504) = 0;\n  v28 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 40);\n  if ( !v28 )\n    sub_141320A60(40);\n  *(_QWORD *)v28 = v28;\n  *(_QWORD *)(v28 + 8) = v28;\n  *(_QWORD *)(v28 + 16) = v28;\n  *(_WORD *)(v28 + 24) = 257;\n  v29 = v170;\n  *(_QWORD *)(v170 + 1504) = v28;\n  *(_DWORD *)(v29 + 1520) = -1;\n  *(_OWORD *)(v29 + 1528) = 0;\n  *(_OWORD *)(v29 + 1544) = 0;\n  *(_OWORD *)(v29 + 1560) = 0;\n  *(_OWORD *)(v29 + 1576) = 0;\n  *(_OWORD *)(v29 + 1592) = 0;\n  *(_OWORD *)(v29 + 1608) = 0;\n  *(_OWORD *)(v29 + 1624) = 0;\n  *(_OWORD *)(v29 + 1640) = 0;\n  *(_OWORD *)(v29 + 1656) = 0;\n  *(_OWORD *)(v29 + 1672) = 0;\n  *(_QWORD *)(v29 + 1688) = 0;\n  *(_BYTE *)(v29 + 1696) = *((_BYTE *)a2 + 56);\n  AcquireSRWLockShared(&stru_153958C80);\n  _InterlockedIncrement64(&qword_153958CE0);\n  ReleaseSRWLockShared(&stru_153958C80);\n  *(_QWORD *)&v30 = xmmword_153958CE8;\n  if ( !(_QWORD)xmmword_153958CE8 || *(_BYTE *)xmmword_153958CE8 != 1 )\n  {\n    sub_140BA4320(&stru_153958C80);\n    __debugbreak();\n  }\n  if ( *((_QWORD *)&xmmword_153958CE8 + 1) )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_153958CE8 + 1) + 8LL));\n    v30 = xmmword_153958CE8;\n  }\n  else\n  {\n    *((_QWORD *)&v30 + 1) = 0;\n  }\n  v31 = qword_153958CF8;\n  SRWLock[0] = &stru_153958C80;\n  LOBYTE(SRWLock[1]) = 1;\n  v139 = v30;\n  v140 = qword_153958CF8;\n  if ( (_QWORD)v30 && !*(_BYTE *)v30 )\n  {\n    *(_DWORD *)qword_153958D00 = -559038242;\n    v31 = v140;\n  }\n  v148[15] = v29 + 1504;\n  v148[16] = v29 + 1528;\n  v148[17] = v29 + 1536;\n  v148[18] = v29 + 1552;\n  v148[19] = v29 + 1568;\n  v148[20] = v29 + 1592;\n  v148[21] = v29 + 1600;\n  v148[22] = v29 + 1608;\n  v148[23] = v29 + 1624;\n  v148[24] = v29 + 1664;\n  v148[25] = v29 + 1672;\n  v148[26] = v29 + 1680;\n  v32 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v31 + 784LL))(v31);\n  v33 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    200);\n  if ( !v33 )\n    sub_141320A60(200);\n  v169 = v33;\n  *v33 = &off_150270BF0;\n  v34 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24);\n  if ( !v34 )\n    sub_141320A60(24);\n  *(_QWORD *)(v34 + 8) = 0x100000001LL;\n  *(_QWORD *)v34 = off_150270C00;\n  *(_BYTE *)(v34 + 16) = 1;\n  v35 = v169;\n  v169[1] = v34 + 16;\n  v35[2] = v34;\n  v35[3] = off_15027FCF0;\n  *((_OWORD *)v35 + 2) = 0;\n  *((_BYTE *)v35 + 48) = 0;\n  if ( v32 )\n  {\n    v166 = (PSRWLOCK *)(v169 + 4);\n    sub_140B283A0(v169 + 3);\n  }\n  v36 = v169;\n  *v169 = &off_1502720A0;\n  v36[3] = off_1502720B0;\n  *(_OWORD *)(v36 + 7) = 0;\n  v36[9] = 0;\n  v36[10] = 15;\n  *((_DWORD *)v36 + 22) = v32;\n  *((_OWORD *)v36 + 8) = 0;\n  *((_OWORD *)v36 + 9) = 0;\n  *((_OWORD *)v36 + 10) = 0;\n  *((_OWORD *)v36 + 11) = 0;\n  v36[24] = 0;\n  *((_OWORD *)v36 + 6) = 0;\n  *(_OWORD *)((char *)v36 + 108) = 0;\n  Mtx_init_in_situ((_Mtx_t)(v36 + 15), 2);\n  v37 = v170;\n  *(_QWORD *)(v170 + 1704) = v36;\n  v38 = *((volatile signed __int32 **)&v139 + 1);\n  v139 = 0;\n  if ( v38 )\n  {\n    if ( !_InterlockedDecrement(v38 + 2) )\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v38)(v38);\n      if ( !_InterlockedDecrement(v38 + 3) )\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v38 + 8LL))(v38);\n    }\n    v39 = *((volatile signed __int32 **)&v139 + 1);\n    v140 = 0;\n    if ( *((_QWORD *)&v139 + 1) )\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v139 + 1) + 8LL)) )\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v39)(v39);\n        if ( !_InterlockedDecrement(v39 + 3) )\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v39 + 8LL))(v39);\n      }\n    }\n  }\n  if ( LOBYTE(SRWLock[1]) == 1 )\n    sub_140BA4320(SRWLock[0]);\n  v148[28] = v37 + 1712;\n  v148[29] = v37 + 1728;\n  *(_OWORD *)(v37 + 1712) = 0;\n  *(_QWORD *)(v37 + 1728) = 0;\n  v40 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 232);\n  if ( !v40 )\n    sub_141320A60(232);\n  v169 = (_QWORD *)v40;\n  sub_1462829D0(v40);\n  *(_QWORD *)(v170 + 1736) = v169;\n  v41 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    56);\n  if ( !v41 )\n    sub_141320A60(56);\n  v169 = v41;\n  *v41 = &off_150270BF0;\n  v42 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 24);\n  if ( !v42 )\n    sub_141320A60(24);\n  *(_QWORD *)(v42 + 8) = 0x100000001LL;\n  *(_QWORD *)v42 = off_150270C00;\n  *(_BYTE *)(v42 + 16) = 1;\n  v43 = v169;\n  v169[1] = v42 + 16;\n  v43[2] = v42;\n  *v43 = &off_1503B4C20;\n  *(_OWORD *)(v43 + 3) = 0;\n  v43[5] = 0;\n  v43[6] = qword_153A86968;\n  v44 = v170;\n  *(_QWORD *)(v170 + 1744) = v43;\n  *(_BYTE *)(v44 + 1752) = 0;\n  v45 = a2[2];\n  v46 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 392);\n  if ( !v46 )\n    sub_141320A60(392);\n  v169 = (_QWORD *)v46;\n  sub_1464191F0(v46, v45 + 48);\n  v47 = v170;\n  *(_QWORD *)(v170 + 1760) = v169;\n  *(_QWORD *)(v47 + 1768) = 0;\n  v48 = *(void (__fastcall **)(__int64, _QWORD *))(a2[43] + 16LL);\n  v148[30] = v47 + 1776;\n  v48(v47 + 1776, a2 + 43);\n  v49 = v170;\n  v148[38] = v170 + 1800;\n  *(_BYTE *)(v170 + 2576) = 0;\n  *(_BYTE *)(v49 + 2584) = 0;\n  *(_BYTE *)(v49 + 2585) = 0;\n  *(_DWORD *)(v49 + 2588) = 0;\n  *(_BYTE *)(v49 + 2592) = 0;\n  *(_QWORD *)(v49 + 2600) = 0;\n  *(_QWORD *)(v49 + 1792) = 0;\n  *(_QWORD *)(v49 + 2608) = -1;\n  *(_OWORD *)(v49 + 2616) = 0;\n  *(_OWORD *)(v49 + 2632) = 0;\n  *(_QWORD *)(v49 + 2648) = 0;\n  v50 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    16);\n  if ( !v50 )\n    sub_141320A60(16);\n  v51 = v170;\n  v52 = (_QWORD *)(v170 + 2616);\n  v50[1] = 0;\n  *v52 = v50;\n  v148[31] = v52;\n  *v50 = v52;\n  *(_OWORD *)(v51 + 2672) = 0;\n  *(_OWORD *)(v51 + 2656) = 0;\n  *(_QWORD *)(v51 + 2688) = 0;\n  v53 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    16);\n  if ( !v53 )\n    sub_141320A60(16);\n  v54 = v170;\n  v55 = (_QWORD *)(v170 + 2656);\n  v53[1] = 0;\n  *v55 = v53;\n  v148[32] = v55;\n  *v53 = v55;\n  v148[33] = v54 + 2696;\n  *(_OWORD *)(v54 + 2696) = 0;\n  *(_QWORD *)(v54 + 2712) = off_150271E50;\n  v148[39] = v54 + 2712;\n  *(_QWORD *)(v54 + 2768) = v54 + 2712;\n  v148[34] = v54 + 2776;\n  *(_OWORD *)(v54 + 2776) = 0;\n  v56 = (_OWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    96);\n  if ( !v56 )\n    sub_141320A60(96);\n  *v56 = 0;\n  v56[5] = 0;\n  v56[4] = 0;\n  v56[3] = 0;\n  v56[2] = 0;\n  v56[1] = 0;\n  *(_QWORD *)v56 = &off_150288560;\n  *(_QWORD *)(v170 + 2792) = v56;\n  v160 = v56;\n  v57 = (_OWORD *)_guard_dispatch_icall_fptr();\n  if ( !v57 )\n  {\n    v160 = v56;\n    sub_141320A60(96);\n    v57 = nullptr;\n  }\n  *v57 = 0;\n  v57[5] = 0;\n  v57[4] = 0;\n  v57[3] = 0;\n  v57[2] = 0;\n  v57[1] = 0;\n  *(_QWORD *)v57 = &off_150288560;\n  v58 = v170;\n  *(_QWORD *)(v170 + 2800) = v57;\n  *(_OWORD *)(v58 + 2808) = 0;\n  *(_OWORD *)(v58 + 2824) = 0;\n  *(_QWORD *)(v58 + 2840) = 0;\n  *(_DWORD *)(v58 + 2848) = 1065353216;\n  *(_QWORD *)(v58 + 2856) = a2[9];\n  *(_QWORD *)(v58 + 2864) = 0;\n  v59 = (_QWORD *)a2[8];\n  *(_OWORD *)(v58 + 2872) = 0;\n  v60 = v59[1];\n  if ( v60 )\n    _InterlockedIncrement((volatile signed __int32 *)(v60 + 8));\n  v166 = (PSRWLOCK *)(v58 + 2808);\n  v148[35] = v58 + 2872;\n  *(_QWORD *)(v58 + 2872) = *v59;\n  *(_QWORD *)(v58 + 2880) = v59[1];\n  *(_QWORD *)(v58 + 2888) = v59[2];\n  v148[36] = v58 + 2896;\n  *(_OWORD *)(v58 + 2896) = 0;\n  v61 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v58 + 1088LL))(v58);\n  AcquireSRWLockShared(&stru_153958C80);\n  _InterlockedIncrement64(&qword_153958CE0);\n  ReleaseSRWLockShared(&stru_153958C80);\n  *(_QWORD *)&v62 = xmmword_153958CE8;\n  if ( !(_QWORD)xmmword_153958CE8 || *(_BYTE *)xmmword_153958CE8 != 1 )\n  {\n    SRWLock[0] = nullptr;\n    LOBYTE(SRWLock[1]) = 0;\n    v139 = 0;\n    v140 = 0;\n    sub_140BA4320(&stru_153958C80);\n    v149 = 0;\n    v150 = nullptr;\n    v63 = v170;\nLABEL_81:\n    *(_DWORD *)qword_1539592D0 = -559038242;\n    *(_QWORD *)&v62 = v149;\n    goto LABEL_82;\n  }\n  v63 = v170;\n  if ( *((_QWORD *)&xmmword_153958CE8 + 1) )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_153958CE8 + 1) + 8LL));\n    v62 = xmmword_153958CE8;\n  }\n  else\n  {\n    *((_QWORD *)&v62 + 1) = 0;\n  }\n  v117 = qword_153958CF8;\n  SRWLock[0] = &stru_153958C80;\n  LOBYTE(SRWLock[1]) = 1;\n  v139 = v62;\n  v140 = qword_153958CF8;\n  v149 = 0;\n  if ( *((_QWORD *)&v62 + 1) )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&v62 + 1) + 8LL));\n    v62 = v139;\n    v117 = v140;\n  }\n  else\n  {\n    *((_QWORD *)&v62 + 1) = 0;\n  }\n  v149 = v62;\n  v150 = (const char *)v117;\n  if ( !(_QWORD)v62 )\n    goto LABEL_81;\nLABEL_82:\n  v64 = v63 + 2912;\n  if ( !*(_BYTE *)v62 )\n    *(_DWORD *)qword_1539592D8 = -559038242;\n  sub_148C4F9C0(v63 + 2912, v150, v61);\n  *(_QWORD *)(v170 + 2920) = 0;\n  v65 = *((volatile signed __int32 **)&v149 + 1);\n  v149 = 0;\n  if ( v65 )\n  {\n    if ( !_InterlockedDecrement(v65 + 2) )\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v65)(v65);\n      if ( !_InterlockedDecrement(v65 + 3) )\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v65 + 8LL))(v65);\n    }\n    v66 = *((volatile signed __int32 **)&v149 + 1);\n    v150 = nullptr;\n    if ( *((_QWORD *)&v149 + 1) )\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v149 + 1) + 8LL)) )\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v66)(v66);\n        if ( !_InterlockedDecrement(v66 + 3) )\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v66 + 8LL))(v66);\n      }\n    }\n  }\n  else\n  {\n    v150 = nullptr;\n  }\n  v67 = *((volatile signed __int32 **)&v139 + 1);\n  v139 = 0;\n  if ( v67 )\n  {\n    if ( !_InterlockedDecrement(v67 + 2) )\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v67)(v67);\n      if ( !_InterlockedDecrement(v67 + 3) )\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v67 + 8LL))(v67);\n    }\n    v68 = *((volatile signed __int32 **)&v139 + 1);\n    v140 = 0;\n    if ( *((_QWORD *)&v139 + 1) )\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v139 + 1) + 8LL)) )\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v68)(v68);\n        if ( !_InterlockedDecrement(v68 + 3) )\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v68 + 8LL))(v68);\n      }\n    }\n  }\n  else\n  {\n    v140 = 0;\n  }\n  v148[37] = v64;\n  if ( LOBYTE(SRWLock[1]) == 1 )\n    sub_140BA4320(SRWLock[0]);\n  v69 = (_OWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    64);\n  if ( !v69 )\n    sub_141320A60(64);\n  v69[3] = 0;\n  v69[2] = 0;\n  v69[1] = 0;\n  v169 = v69;\n  *v69 = 0;\n  v70 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    192);\n  if ( !v70 )\n    sub_141320A60(192);\n  v71 = v169;\n  v72 = v169 + 1;\n  v165 = v169 + 1;\n  *v70 = v70;\n  v70[1] = v70;\n  *v72 = v70;\n  v167 = v71 + 3;\n  *(_OWORD *)(v71 + 3) = 0;\n  v71[5] = 0;\n  v71[6] = 7;\n  v71[7] = 8;\n  *(_DWORD *)v71 = 1065353216;\n  v73 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                    off_1538E3BF8[0],\n                    128);\n  if ( !v73 )\n    sub_141320A60(128);\n  v74 = v169;\n  v75 = v169[3];\n  v76 = v169[5] - v75;\n  v77 = (_QWORD *)v170;\n  if ( v76 )\n  {\n    if ( v76 >= 0x1000 )\n    {\n      if ( (unsigned __int64)(v75 - 8 - *(_QWORD *)(v75 - 8)) >= 0x20 )\n        goto LABEL_268;\n      v75 = *(_QWORD *)(v75 - 8);\n    }\n    sub_1500BAE10(v75);\n  }\n  v148[40] = v77 + 366;\n  v74[3] = v73;\n  v74[4] = v73 + 16;\n  v74[5] = v73 + 16;\n  *v73 = v70;\n  v73[1] = v70;\n  v73[2] = v70;\n  v73[3] = v70;\n  v73[4] = v70;\n  v73[5] = v70;\n  v73[6] = v70;\n  v73[7] = v70;\n  v73[8] = v70;\n  v73[9] = v70;\n  v73[10] = v70;\n  v73[11] = v70;\n  v73[12] = v70;\n  v73[13] = v70;\n  v73[14] = v70;\n  v73[15] = v70;\n  v77[366] = v74;\n  v78 = a2[2];\n  v77[367] = off_15057A660;\n  v77[368] = v77;\n  v77[369] = v78;\n  (*(void (__fastcall **)(_QWORD, PSRWLOCK *))(*(_QWORD *)*a2 + 1040LL))(*a2, SRWLock);\n  v79 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 104);\n  if ( !v79 )\n    sub_141320A60(104);\n  *(_QWORD *)(v79 + 8) = 0x100000001LL;\n  *(_QWORD *)v79 = off_1503A0560;\n  *(_OWORD *)(v79 + 24) = 0;\n  *(_QWORD *)(v79 + 16) = &off_15036ECB0;\n  v80 = SRWLock[0];\n  if ( !SRWLock[0] )\n  {\n    *(_DWORD *)qword_153959168 = -559038242;\n    v80 = SRWLock[0];\n  }\n  v81 = v170;\n  if ( !LOBYTE(v80->Ptr) )\n    *(_DWORD *)qword_153959170 = -559038242;\n  v82 = v79 + 16;\n  ThreadLocalStoragePointer = (_QWORD *)v139;\n  *(_OWORD *)(v79 + 40) = 0;\n  v83 = ThreadLocalStoragePointer[33];\n  if ( v83 )\n  {\n    ThreadLocalStoragePointer = (_QWORD *)ThreadLocalStoragePointer[32];\n    *(_QWORD *)(v79 + 40) = ThreadLocalStoragePointer;\n    *(_QWORD *)(v79 + 48) = v83;\n    _InterlockedIncrement((volatile signed __int32 *)(v83 + 12));\n  }\n  *(_BYTE *)(v79 + 56) = 0;\n  *(_OWORD *)(v79 + 64) = 0;\n  *(_OWORD *)(v79 + 80) = 0;\n  *(_QWORD *)(v79 + 96) = 0;\n  *(_QWORD *)(v81 + 2960) = v82;\n  *(_QWORD *)(v81 + 2968) = v79;\n  v84 = *(_QWORD *)(v79 + 32);\n  if ( !v84 || !*(_DWORD *)(v84 + 8) )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v79 + 8));\n    v85 = *(volatile signed __int32 **)(v81 + 2968);\n    if ( v85 )\n      _InterlockedIncrement(v85 + 3);\n    else\n      v82 = 0;\n    *(_QWORD *)(v79 + 24) = v82;\n    v86 = *(volatile signed __int32 **)(v79 + 32);\n    *(_QWORD *)(v79 + 32) = v85;\n    if ( v86 && !_InterlockedDecrement(v86 + 3) )\n      (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v86 + 8LL))(v86);\n    if ( v85 )\n    {\n      if ( !_InterlockedDecrement(v85 + 2) )\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v85)(v85);\n        if ( !_InterlockedDecrement(v85 + 3) )\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v85 + 8LL))(v85);\n      }\n    }\n  }\n  v87 = (volatile signed __int32 *)SRWLock[1];\n  *(_OWORD *)SRWLock = 0;\n  if ( v87 )\n  {\n    if ( !_InterlockedDecrement(v87 + 2) )\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v87)(v87);\n      if ( !_InterlockedDecrement(v87 + 3) )\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v87 + 8LL))(v87);\n    }\n    v88 = (volatile signed __int32 *)SRWLock[1];\n    *(_QWORD *)&v139 = 0;\n    if ( SRWLock[1] )\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)&SRWLock[1][1]) )\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v88)(v88);\n        if ( !_InterlockedDecrement(v88 + 3) )\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v88 + 8LL))(v88);\n      }\n    }\n  }\n  *(_BYTE *)(v81 + 3488) = 0;\n  *(_WORD *)(v81 + 3496) = 0;\n  *(_OWORD *)(v81 + 2976) = 0;\n  *(_QWORD *)(v81 + 2989) = 0;\n  *(_QWORD *)(v81 + 3504) = v81;\n  *(_OWORD *)(v81 + 3512) = 0;\n  v89 = a2[11];\n  if ( v89 )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v89 + 8));\n    v90 = a2[11];\n  }\n  else\n  {\n    v90 = 0;\n  }\n  v5 = (__int64 *)a2[10];\n  *(_QWORD *)(v81 + 3512) = v5;\n  *(_QWORD *)(v81 + 3520) = v90;\n  *(_QWORD *)(v81 + 3528) = a2[12];\n  if ( !v5 || !*(_BYTE *)v5 )\n    goto LABEL_263;\n  *(_OWORD *)(v81 + 3552) = 0;\n  *(_OWORD *)(v81 + 3536) = 0;\n  *(_QWORD *)(v81 + 3568) = 0;\n  v91 = a2[11];\n  if ( v91 )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v91 + 8));\n    v92 = a2[11];\n  }\n  else\n  {\n    v92 = 0;\n  }\n  v5 = (__int64 *)a2[10];\n  *(_QWORD *)(v81 + 3560) = v5;\n  *(_QWORD *)(v81 + 3568) = v92;\n  *(_QWORD *)(v81 + 3576) = a2[12];\n  if ( !v5 || !*(_BYTE *)v5 )\n    goto LABEL_263;\n  *(_OWORD *)(v81 + 3584) = 0;\n  v93 = a2[14];\n  if ( v93 )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v93 + 8));\n    v94 = a2[14];\n  }\n  else\n  {\n    v94 = 0;\n  }\n  v5 = (__int64 *)a2[13];\n  *(_QWORD *)(v81 + 3584) = v5;\n  *(_QWORD *)(v81 + 3592) = v94;\n  *(_QWORD *)(v81 + 3600) = a2[15];\n  if ( !v5 || !*(_BYTE *)v5 )\n    goto LABEL_263;\n  *(_OWORD *)(v81 + 3608) = 0;\n  v95 = a2[17];\n  if ( v95 )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(v95 + 8));\n    v96 = a2[17];\n  }\n  else\n  {\n    v96 = 0;\n  }\n  v5 = (__int64 *)a2[16];\n  *(_QWORD *)(v81 + 3608) = v5;\n  *(_QWORD *)(v81 + 3616) = v96;\n  *(_QWORD *)(v81 + 3624) = a2[18];\n  if ( !v5 || !*(_BYTE *)v5 )\n    goto LABEL_263;\n  v165 = (_QWORD *)(v81 + 2960);\n  v167 = (__int64 *)(v81 + 2976);\n  v148[41] = v81 + 2992;\n  v148[42] = v81 + 3560;\n  v148[43] = v81 + 3584;\n  v148[44] = v81 + 3608;\n  *(_BYTE *)(v81 + 3632) = 0;\n  *(_QWORD *)(v81 + 3636) = 0;\n  v148[45] = v81 + 3648;\n  *(_OWORD *)(v81 + 3672) = 0;\n  *(_OWORD *)(v81 + 3688) = 0;\n  *(_OWORD *)(v81 + 3704) = 0;\n  *(_OWORD *)(v81 + 3720) = 0;\n  *(_QWORD *)(v81 + 3736) = 0;\n  *(_OWORD *)(v81 + 3648) = 0;\n  *(_DWORD *)(v81 + 3664) = 0;\n  Mtx_init_in_situ((_Mtx_t)(v81 + 3664), 2);\n  v148[46] = v81 + 3744;\n  v148[47] = v81 + 3760;\n  *(_OWORD *)(v81 + 3760) = 0;\n  *(_OWORD *)(v81 + 3744) = 0;\n  v97 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 72);\n  if ( !v97 )\n    sub_141320A60(72);\n  v98 = v170;\n  v99 = (__int64 *)(v170 + 3776);\n  v148[48] = v170 + 3776;\n  *(_OWORD *)(v97 + 48) = 0;\n  *(_OWORD *)(v97 + 32) = 0;\n  *(_OWORD *)(v97 + 16) = 0;\n  *(_OWORD *)v97 = 0;\n  *(_QWORD *)(v97 + 64) = 0;\n  *v99 = v97;\n  ThreadLocalStoragePointer = NtCurrentTeb()->ThreadLocalStoragePointer;\n  v5 = (__int64 *)ThreadLocalStoragePointer[TlsIndex];\n  if ( dword_1539DB640 > *((_DWORD *)v5 + 1) )\n  {\n    sub_1500BE3C0(&dword_1539DB640);\n    if ( dword_1539DB640 == -1 )\n    {\n      sub_142C74A10(&qword_1539DB5C0);\n      atexit(sub_142C74B70);\n      Init_thread_footer(&dword_1539DB640);\n      v98 = v170;\n    }\n  }\n  *(_OWORD *)(v98 + 3784) = 0;\n  v169 = (_QWORD *)(v98 + 3784);\n  *(_QWORD *)(v98 + 3800) = 0;\n  if ( *((_QWORD *)&xmmword_1539DB5C8 + 1) )\n  {\n    _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_1539DB5C8 + 1) + 8LL));\n    v100 = *(volatile signed __int32 **)(v98 + 3792);\n    v101 = (_BYTE *)xmmword_1539DB5C8;\n    *(_OWORD *)(v98 + 3784) = xmmword_1539DB5C8;\n    if ( v100 )\n    {\n      if ( !_InterlockedDecrement(v100 + 2) )\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *))v100)(v100);\n        if ( !_InterlockedDecrement(v100 + 3) )\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v100 + 8LL))(v100);\n      }\n      v101 = *(_BYTE **)(v98 + 3784);\n    }\n  }\n  else\n  {\n    v101 = (_BYTE *)xmmword_1539DB5C8;\n    *(_QWORD *)(v98 + 3784) = xmmword_1539DB5C8;\n    *(_QWORD *)(v98 + 3792) = 0;\n  }\n  if ( !v101 || (v5 = &qword_1539DB5C0, *(_QWORD *)(v98 + 3800) = &qword_1539DB5C0, !*v101) )\nLABEL_263:\n    sub_1408ADBD0(v5, ThreadLocalStoragePointer, v6);\n  v148[49] = v98 + 3816;\n  v148[50] = v98 + 3832;\n  *(_OWORD *)(v98 + 3824) = 0;\n  *(_OWORD *)(v98 + 3808) = 0;\n  v142[0] = off_150270DC0;\n  v142[1] = sub_143012DA0;\n  v142[7] = v142;\n  sub_143012A40(v98 + 3840);\n  v143[0] = off_150270DC0;\n  v143[1] = sub_143012DA0;\n  v143[7] = v143;\n  sub_143012A40(v98 + 3952);\n  if ( !(*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)v170 + 1088LL))(v170) )\n    goto LABEL_231;\n  v103 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 288);\n  if ( !v103 )\n    sub_141320A60(288);\n  *(_QWORD *)(v103 + 8) = 0x100000001LL;\n  *(_QWORD *)v103 = off_150388230;\n  *(_QWORD *)(v103 + 16) = &off_15045BE70;\n  *(_BYTE *)(v103 + 24) = 0;\n  *(_OWORD *)(v103 + 32) = 0;\n  *(_OWORD *)(v103 + 48) = 0;\n  v168 = v103;\n  *(_QWORD *)(v103 + 64) = 0;\n  v104 = (_QWORD *)(*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n                     off_1538E3BF8[0],\n                     16);\n  if ( !v104 )\n    sub_141320A60(16);\n  v105 = v168;\n  v106 = v168 + 16;\n  v107 = (_QWORD *)(v168 + 32);\n  v104[1] = 0;\n  *v107 = v104;\n  *v104 = v107;\n  *(_BYTE *)(v105 + 184) = 0;\n  *(_QWORD *)(v105 + 200) = v105 + 200;\n  *(_QWORD *)(v105 + 208) = v105 + 200;\n  *(_DWORD *)(v105 + 216) = 0;\n  *(_QWORD *)(v105 + 192) = off_150272218;\n  *(_QWORD *)(v105 + 232) = &off_150272228;\n  *(_QWORD *)(v105 + 248) = v105 + 248;\n  *(_QWORD *)(v105 + 256) = v105 + 248;\n  *(_DWORD *)(v105 + 264) = 0;\n  *(_QWORD *)(v105 + 240) = off_150272218;\n  *(_QWORD *)(v105 + 280) = &off_150275D10;\n  v108 = v170;\n  *(_QWORD *)(v170 + 2696) = v106;\n  v109 = *(volatile signed __int32 **)(v108 + 2704);\n  *(_QWORD *)(v108 + 2704) = v105;\n  if ( v109 )\n  {\n    if ( !_InterlockedDecrement(v109 + 2) )\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *))v109)(v109);\n      if ( !_InterlockedDecrement(v109 + 3) )\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v109 + 8LL))(v109);\n    }\n  }\n  v110 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(\n           off_1538E3BF8[0],\n           1480);\n  if ( !v110 )\n    sub_141320A60(1480);\n  v168 = v110;\n  sub_1409389A0(v110);\n  v111 = v167;\n  v112 = (void (__fastcall ***)(_QWORD, __int64))*v167;\n  v113 = v168;\n  *v167 = v168;\n  if ( v112 )\n  {\n    (**v112)(v112, 1);\n    v113 = *v111;\n  }\n  sub_14093D560(v113);\n  AcquireSRWLockShared(&stru_153958C80);\n  _InterlockedIncrement64(&qword_153958CE0);\n  ReleaseSRWLockShared(&stru_153958C80);\n  v114 = (_BYTE *)xmmword_153958CE8;\n  if ( (_QWORD)xmmword_153958CE8 && *(_BYTE *)xmmword_153958CE8 == 1 )\n  {\n    v102 = v170;\n    if ( *((_QWORD *)&xmmword_153958CE8 + 1) )\n    {\n      _InterlockedIncrement((volatile signed __int32 *)(*((_QWORD *)&xmmword_153958CE8 + 1) + 8LL));\n      v115 = *((_QWORD *)&xmmword_153958CE8 + 1);\n      v114 = (_BYTE *)xmmword_153958CE8;\n    }\n    else\n    {\n      v115 = 0;\n    }\n    v116 = qword_153958CF8;\n    v161 = &stru_153958C80;\n    v162 = 1;\n    *(_QWORD *)&v163 = v114;\n    *((_QWORD *)&v163 + 1) = v115;\n    v164 = qword_153958CF8;\n    if ( v114 )\n      goto LABEL_202;\n  }\n  else\n  {\n    v161 = nullptr;\n    v162 = 0;\n    v163 = 0;\n    v164 = 0;\n    sub_140BA4320(&stru_153958C80);\n    v114 = (_BYTE *)v163;\n    v102 = v170;\n    if ( (_QWORD)v163 )\n    {\nLABEL_202:\n      if ( *v114 == 1\n        && (*(unsigned __int8 (__fastcall **)(__int64))(*(_QWORD *)(*(_QWORD *)(v102 + 464) + 24LL) + 56LL))(*(_QWORD *)(v102 + 464) + 24LL) )\n      {\n        if ( (_QWORD)v163 && !*(_BYTE *)v163 )\n          *(_DWORD *)qword_153958D00 = -559038242;\n        v118 = v152;\n        (*(void (__fastcall **)(__int64, _QWORD *))(*(_QWORD *)v164 + 312LL))(v164, v152);\n        if ( v154 >= 0x10 )\n          v118 = (_QWORD *)v152[0];\n        *(_QWORD *)&v149 = v118;\n        *((_QWORD *)&v149 + 1) = v153;\n        v150 = \"definitions/disconnection_errors/disconnection_error_messaging_edu.json\";\n        v151 = 71;\n        LOBYTE(v119) = 47;\n        sub_1408EAD40(SRWLock, &v149, 2, v119);\n        if ( v154 >= 0x10 )\n        {\n          v120 = v152[0];\n          if ( v154 + 1 >= 0x1000 )\n          {\n            if ( (unsigned __int64)(v152[0] - 8LL - *(_QWORD *)(v152[0] - 8LL)) >= 0x20 )\n              goto LABEL_268;\n            v120 = *(_QWORD *)(v152[0] - 8LL);\n          }\n          sub_1500BAE10(v120);\n        }\n        if ( dword_1539A6CE0 > *(_DWORD *)(*((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex)\n                                         + 4LL) )\n        {\n          sub_1500BE3C0(&dword_1539A6CE0);\n          if ( dword_1539A6CE0 == -1 )\n          {\n            sub_140D3C0D0(&qword_1539A6CC0);\n            atexit(sub_140D3C2F0);\n            Init_thread_footer(&dword_1539A6CE0);\n          }\n        }\n        v147[0] = SRWLock;\n        v147[1] = v141;\n        (*(void (__fastcall **)(__int64 *, __int128 *, _QWORD *))(qword_1539A6CC0 + 88))(&qword_1539A6CC0, &v149, v147);\n        v152[0] = 0xFADB5485153C30BBuLL;\n        v152[1] = \"-\";\n        v153 = 1;\n        LODWORD(v154) = 482;\n        v146[0] = sub_1408E3B90;\n        v146[1] = sub_140CE7750;\n        v148[0] = &Src;\n        sub_14097B3A0(&v149, v144, v148, 2, 45, v146, v152);\n        sub_140CE9260(&v149);\n        sub_14093E870(*v167, v144);\n        if ( v145 >= 0x10 )\n        {\n          v121 = v144[0];\n          if ( v145 + 1 >= 0x1000 )\n          {\n            if ( (unsigned __int64)(v144[0] - 8LL - *(_QWORD *)(v144[0] - 8LL)) >= 0x20 )\n              goto LABEL_268;\n            v121 = *(_QWORD *)(v144[0] - 8LL);\n          }\n          sub_1500BAE10(v121);\n        }\n      }\n    }\n  }\n  v122 = *((volatile signed __int32 **)&v163 + 1);\n  v163 = 0;\n  if ( v122 )\n  {\n    if ( !_InterlockedDecrement(v122 + 2) )\n    {\n      (**(void (__fastcall ***)(volatile signed __int32 *, __int64, __int64))v122)(v122, v116, v102);\n      if ( !_InterlockedDecrement(v122 + 3) )\n        (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v122 + 8LL))(v122);\n    }\n    v123 = *((volatile signed __int32 **)&v163 + 1);\n    v164 = 0;\n    if ( *((_QWORD *)&v163 + 1) )\n    {\n      if ( !_InterlockedDecrement((volatile signed __int32 *)(*((_QWORD *)&v163 + 1) + 8LL)) )\n      {\n        (**(void (__fastcall ***)(volatile signed __int32 *, __int64, __int64))v123)(v123, v116, v102);\n        if ( !_InterlockedDecrement(v123 + 3) )\n          (*(void (__fastcall **)(volatile signed __int32 *))(*(_QWORD *)v123 + 8LL))(v123);\n      }\n    }\n  }\n  else\n  {\n    v164 = 0;\n  }\n  if ( v162 == 1 )\n    sub_140BA4320(v161);\nLABEL_231:\n  SRWLock[0] = (PSRWLOCK)0x1E001D001C001BLL;\n  v124 = *(unsigned __int8 *)(v170 + 1696);\n  if ( v124 > 3 )\n    v125 = 0;\n  else\n    v125 = *((unsigned __int16 *)SRWLock + v124);\n  LOWORD(v102) = 66;\n  sub_140CE59E0(SRWLock, v125, v102);\n  if ( Mtx_lock((_Mtx_t)&dword_1539A5478) )\n  {\n    std::_Throw_Cpp_error(5);\n    goto LABEL_267;\n  }\n  if ( dword_1539A54C4 == 0x7FFFFFFF )\n  {\nLABEL_267:\n    dword_1539A54C4 = 2147483646;\n    std::_Throw_Cpp_error(6);\nLABEL_268:\n    invoke_watson(nullptr, nullptr, nullptr, 0, 0);\n  }\n  v126 = qword_1539A5470;\n  if ( qword_1539A5470 )\n  {\n    v127 = *(_DWORD *)(qword_1539A5470 + 3960) + 1;\n    *(_DWORD *)(qword_1539A5470 + 3960) = v127;\n    v128 = 3LL * (v127 & 0xFFF);\n    *(_DWORD *)(v126 + 4 * v128 + 3976) = SRWLock[1];\n    *(PSRWLOCK *)(v126 + 4 * v128 + 3968) = SRWLock[0];\n  }\n  Mtx_unlock((_Mtx_t)&dword_1539A5478);\n  sub_141C6E7D0(*v165);\n  v129 = (*((__int64 (__fastcall **)(__int64 (__fastcall ***)(), __int64))*off_1538E3BF8[0] + 1))(off_1538E3BF8[0], 144);\n  if ( !v129 )\n    sub_141320A60(144);\n  *(_QWORD *)v129 = &off_150289610;\n  *(_OWORD *)(v129 + 8) = 0;\n  *(_QWORD *)(v129 + 24) = 0;\n  *(_DWORD *)(v129 + 32) = 3;\n  *(_BYTE *)(v129 + 36) = 0;\n  *(_OWORD *)(v129 + 72) = 0;\n  *(_OWORD *)(v129 + 40) = 0;\n  *(_OWORD *)(v129 + 56) = 0;\n  *(_DWORD *)(v129 + 80) = -1;\n  *(_QWORD *)(v129 + 88) = 0x7F7FFFFF7F7FFFFFLL;\n  *(_DWORD *)(v129 + 96) = 2139095039;\n  *(_QWORD *)(v129 + 100) = 0xFF7FFFFFFF7FFFFFuLL;\n  *(_DWORD *)(v129 + 108) = -8388609;\n  *(_WORD *)(v129 + 112) = 0;\n  *(_OWORD *)(v129 + 125) = 0;\n  *(_OWORD *)(v129 + 116) = 0;\n  v130 = *v166;\n  *v166 = (PSRWLOCK)v129;\n  if ( v130 )\n    (*(void (__fastcall **)(PSRWLOCK, __int64))v130->Ptr)(v130, 1);\n  v131 = (*(__int64 (__fastcall **)(__int64))(*(_QWORD *)v170 + 2712LL))(v170);\n  v5 = (__int64 *)*v166;\n  if ( !*v166 )\n    goto LABEL_263;\n  v132 = *(__int64 ***)(v131 + 8);\n  v133 = *(__int64 ***)(v131 + 16);\n  v134 = v170;\n  if ( v132 == v133 )\n  {\nLABEL_246:\n    if ( *(_QWORD *)(v131 + 32) == *(_QWORD *)(v131 + 40) )\n    {\n      SRWLock[0] = *v166;\n      if ( v133 == *(__int64 ***)(v131 + 24) )\n      {\n        sub_1408DB590(v131 + 8, v133, SRWLock, v170);\n      }\n      else\n      {\n        *v133 = v5;\n        *(_QWORD *)(v131 + 16) += 8LL;\n      }\n    }\n    else\n    {\n      v135 = *(__int64 ***)(v131 + 56);\n      v136 = *(__int64 ***)(v131 + 64);\n      if ( v135 != v136 )\n      {\n        while ( *v135 != v5 )\n        {\n          if ( ++v135 == v136 )\n            goto LABEL_250;\n        }\n        goto LABEL_257;\n      }\nLABEL_250:\n      *(_BYTE *)(v131 + 80) = 1;\n      SRWLock[0] = (PSRWLOCK)v5;\n      if ( v136 == *(__int64 ***)(v131 + 72) )\n      {\n        sub_1408DB590(v131 + 56, v136, SRWLock, v134);\n      }\n      else\n      {\n        *v136 = v5;\n        *(_QWORD *)(v131 + 64) += 8LL;\n      }\n    }\n    v134 = v170;\n    goto LABEL_257;\n  }\n  while ( *v132 != v5 )\n  {\n    if ( ++v132 == v133 )\n      goto LABEL_246;\n  }\nLABEL_257:\n  if ( !*v169 )\n  {\n    *(_DWORD *)qword_1539A4768 = -559038242;\n    if ( *(_BYTE *)*v169 )\n      goto LABEL_260;\n    goto LABEL_259;\n  }\n  if ( !*(_BYTE *)*v169 )\nLABEL_259:\n    *(_DWORD *)qword_1539A4770 = -559038242;\nLABEL_260:\n  sub_1462747A0(*(_QWORD *)(v134 + 3800));\n  return v170;\n}",
      "refs": [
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
          "addr": "0x1505b3fa0",
          "name": "off_1505B3FA0"
        },
        {
          "addr": "0x1505b4b78",
          "name": "off_1505B4B78"
        },
        {
          "addr": "0x15031d600",
          "name": "off_15031D600"
        },
        {
          "addr": "0x1500ca900",
          "name": "_Mtx_init_in_situ"
        },
        {
          "addr": "0x1505b31b0",
          "name": "off_1505B31B0"
        },
        {
          "addr": "0x1505b3d88",
          "name": "off_1505B3D88"
        },
        {
          "addr": "0x1505b3d90",
          "name": "off_1505B3D90"
        },
        {
          "addr": "0x1505b3dc0",
          "name": "off_1505B3DC0"
        },
        {
          "addr": "0x1505b3e10",
          "name": "off_1505B3E10"
        },
        {
          "addr": "0x1505b3e30",
          "name": "off_1505B3E30"
        },
        {
          "addr": "0x1505b3e50",
          "name": "off_1505B3E50"
        },
        {
          "addr": "0x15032e180",
          "name": "off_15032E180"
        },
        {
          "addr": "0x150272218",
          "name": "off_150272218"
        },
        {
          "addr": "0x150275d10",
          "name": "off_150275D10"
        },
        {
          "addr": "0x150271e50",
          "name": "off_150271E50"
        },
        {
          "addr": "0x15036f860",
          "name": "off_15036F860"
        },
        {
          "addr": "0x150277450",
          "name": "xmmword_150277450"
        },
        {
          "addr": "0x140fe4e40",
          "name": "sub_140FE4E40"
        },
        {
          "addr": "0x144b81480",
          "name": "sub_144B81480"
        },
        {
          "addr": "0x150282040",
          "name": "xmmword_150282040"
        },
        {
          "addr": "0x1500c3e08",
          "name": "AcquireSRWLockShared"
        },
        {
          "addr": "0x153958c80",
          "name": "stru_153958C80"
        },
        {
          "addr": "0x153958ce0",
          "name": "qword_153958CE0"
        },
        {
          "addr": "0x1500c3e2c",
          "name": "ReleaseSRWLockShared"
        },
        {
          "addr": "0x153958ce8",
          "name": "xmmword_153958CE8"
        },
        {
          "addr": "0x140ba4320",
          "name": "sub_140BA4320"
        },
        {
          "addr": "0x153958cf8",
          "name": "qword_153958CF8"
        },
        {
          "addr": "0x153958d00",
          "name": "qword_153958D00"
        },
        {
          "addr": "0x15027fcf0",
          "name": "off_15027FCF0"
        },
        {
          "addr": "0x140b283a0",
          "name": "sub_140B283A0"
        },
        {
          "addr": "0x1502720a0",
          "name": "off_1502720A0"
        },
        {
          "addr": "0x1502720b0",
          "name": "off_1502720B0"
        },
        {
          "addr": "0x1462829d0",
          "name": "sub_1462829D0"
        },
        {
          "addr": "0x1503b4c20",
          "name": "off_1503B4C20"
        },
        {
          "addr": "0x153a86968",
          "name": "qword_153A86968"
        },
        {
          "addr": "0x1464191f0",
          "name": "sub_1464191F0"
        },
        {
          "addr": "0x150288560",
          "name": "off_150288560"
        },
        {
          "addr": "0x150cc7010",
          "name": "__guard_dispatch_icall_fptr"
        },
        {
          "addr": "0x1539592d0",
          "name": "qword_1539592D0"
        },
        {
          "addr": "0x1539592d8",
          "name": "qword_1539592D8"
        },
        {
          "addr": "0x148c4f9c0",
          "name": "sub_148C4F9C0"
        },
        {
          "addr": "0x1500bae10",
          "name": "sub_1500BAE10"
        },
        {
          "addr": "0x15057a660",
          "name": "off_15057A660"
        },
        {
          "addr": "0x1503a0560",
          "name": "off_1503A0560"
        },
        {
          "addr": "0x15036ecb0",
          "name": "off_15036ECB0"
        },
        {
          "addr": "0x153959168",
          "name": "qword_153959168"
        },
        {
          "addr": "0x153959170",
          "name": "qword_153959170"
        },
        {
          "addr": "0x153910ee8",
          "name": "TlsIndex"
        },
        {
          "addr": "0x1500be3c0",
          "name": "sub_1500BE3C0"
        },
        {
          "addr": "0x1539db640",
          "name": "dword_1539DB640"
        },
        {
          "addr": "0x142c74a10",
          "name": "sub_142C74A10"
        },
        {
          "addr": "0x1539db5c0",
          "name": "qword_1539DB5C0"
        },
        {
          "addr": "0x1500bae50",
          "name": "atexit"
        },
        {
          "addr": "0x142c74b70",
          "name": "sub_142C74B70"
        },
        {
          "addr": "0x1500be480",
          "name": "_Init_thread_footer"
        },
        {
          "addr": "0x1539db5c8",
          "name": "xmmword_1539DB5C8"
        },
        {
          "addr": "0x1408adbd0",
          "name": "sub_1408ADBD0"
        },
        {
          "addr": "0x150270dc0",
          "name": "off_150270DC0"
        },
        {
          "addr": "0x143012da0",
          "name": "sub_143012DA0"
        },
        {
          "addr": "0x143012a40",
          "name": "sub_143012A40"
        },
        {
          "addr": "0x150388230",
          "name": "off_150388230"
        },
        {
          "addr": "0x15045be70",
          "name": "off_15045BE70"
        },
        {
          "addr": "0x150272228",
          "name": "off_150272228"
        },
        {
          "addr": "0x1409389a0",
          "name": "sub_1409389A0"
        },
        {
          "addr": "0x14093d560",
          "name": "sub_14093D560"
        },
        {
          "addr": "0x15086c5ee",
          "name": "aDefinitionsDis_0",
          "string": "definitions/disconnection_errors/disconnection_error_messaging_edu.json"
        },
        {
          "addr": "0x1408ead40",
          "name": "sub_1408EAD40"
        },
        {
          "addr": "0x1539a6ce0",
          "name": "dword_1539A6CE0"
        },
        {
          "addr": "0x140d3c0d0",
          "name": "sub_140D3C0D0"
        },
        {
          "addr": "0x1539a6cc0",
          "name": "qword_1539A6CC0"
        },
        {
          "addr": "0x140d3c2f0",
          "name": "sub_140D3C2F0"
        },
        {
          "addr": "0x150b8482d",
          "name": "asc_150B8482D",
          "string": "----------------"
        },
        {
          "addr": "0x1408e3b90",
          "name": "sub_1408E3B90"
        },
        {
          "addr": "0x140ce7750",
          "name": "sub_140CE7750"
        },
        {
          "addr": "0x150bbc481",
          "name": "Src"
        },
        {
          "addr": "0x14097b3a0",
          "name": "sub_14097B3A0"
        },
        {
          "addr": "0x140ce9260",
          "name": "sub_140CE9260"
        },
        {
          "addr": "0x14093e870",
          "name": "sub_14093E870"
        },
        {
          "addr": "0x140ce59e0",
          "name": "sub_140CE59E0"
        },
        {
          "addr": "0x1500caa90",
          "name": "?_Throw_Cpp_error@std@@YAXH@Z"
        },
        {
          "addr": "0x1500caa80",
          "name": "_Mtx_lock"
        },
        {
          "addr": "0x1539a5478",
          "name": "dword_1539A5478"
        },
        {
          "addr": "0x1539a54c4",
          "name": "dword_1539A54C4"
        },
        {
          "addr": "0x150cce8d0",
          "name": "_invoke_watson"
        },
        {
          "addr": "0x1539a5470",
          "name": "qword_1539A5470"
        },
        {
          "addr": "0x1500caaa0",
          "name": "_Mtx_unlock"
        },
        {
          "addr": "0x141c6e7d0",
          "name": "sub_141C6E7D0"
        },
        {
          "addr": "0x150289610",
          "name": "off_150289610"
        },
        {
          "addr": "0x1408db590",
          "name": "sub_1408DB590"
        },
        {
          "addr": "0x1539a4768",
          "name": "qword_1539A4768"
        },
        {
          "addr": "0x1539a4770",
          "name": "qword_1539A4770"
        },
        {
          "addr": "0x1462747a0",
          "name": "sub_1462747A0"
        }
      ]
    },
    {
      "addr": "0x141285B90",
      "code": "// Hidden C++ exception states: #wind=40\n__int64 *__fastcall sub_141285B90(__int64 *a1, __int64 a2, _QWORD *a3)\n{\n  _QWORD *v4; // rsi\n  _QWORD *v5; // rax\n  __int64 v6; // rcx\n  __int64 v7; // rcx\n  volatile signed __int32 *v8; // r14\n  __int64 v9; // rbx\n  volatile signed __int32 *v10; // r14\n  __int64 v11; // r14\n  __int64 v12; // rax\n  volatile signed __int32 *v13; // r14\n  __int64 v14; // rax\n  volatile signed __int32 *v15; // rbx\n  _BYTE *v16; // rax\n  volatile signed __int32 *v17; // rbx\n  __int64 v18; // rax\n  _BYTE *v19; // rax\n  _BYTE *v20; // rax\n  volatile signed __int32 *v21; // rdx\n  volatile signed __int32 *v22; // rcx\n  __int128 *v23; // r8\n  __int64 v24; // r14\n  __int64 v25; // rax\n  volatile signed __int32 *v26; // rbx\n  _BYTE *v27; // rax\n  __int64 v28; // rbx\n  char v29; // r14\n  char v30; // r15\n  __int64 v31; // rcx\n  signed __int32 v32; // eax\n  signed __int32 v33; // ett\n  volatile signed __int32 *v34; // r14\n  __int64 v35; // r8\n  __int64 v36; // r8\n  __int64 ... [53381 chars total]",
      "refs": [
        {
          "addr": "0x1539b4c90",
          "name": "qword_1539B4C90"
        },
        {
          "addr": "0x1539a8a98",
          "name": "qword_1539A8A98"
        },
        {
          "addr": "0x1539a8aa0",
          "name": "qword_1539A8AA0"
        },
        {
          "addr": "0x153959168",
          "name": "qword_153959168"
        },
        {
          "addr": "0x153959170",
          "name": "qword_153959170"
        },
        {
          "addr": "0x1479c4620",
          "name": "sub_1479C4620"
        },
        {
          "addr": "0x153a78b28",
          "name": "dword_153A78B28"
        },
        {
          "addr": "0x153958a68",
          "name": "qword_153958A68"
        },
        {
          "addr": "0x153958a70",
          "name": "qword_153958A70"
        },
        {
          "addr": "0x141207ab0",
          "name": "sub_141207AB0"
        }
      ]
    }
  ],
  "entryBytes": {
    "result": [
      {
        "addr": "0x147952F40",
        "data": "0x55 0x41 0x56 0x56 0x57 0x53 0x48 0x81 0xec 0xc0 0x0 0x0 0x0 0x48 0x8d 0xac 0x24 0x80 0x0 0x0 0x0 0x48 0xc7 0x45 0x38 0xfe 0xff 0xff 0xff 0x4c 0x89 0xc3"
      },
      {
        "addr": "0x1408AC860",
        "data": "0x48 0x8b 0x41 0x8 0x48 0x89 0x42 0x8 0xc3"
      }
    ]
  }
}
```
