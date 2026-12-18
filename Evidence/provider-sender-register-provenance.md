# Provider sender register provenance

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Scoped listing search and constructor/output instructions.

```json
[
  {
    "n": 5,
    "hits": [
      {
        "addr": "0x147942ffd",
        "matches": [
          {
            "kind": "disasm",
            "text": ".text:0000000147942FFD                 mov     [rbp+770h+var_70], rdx"
          }
        ],
        "function": "sub_147942FD0",
        "segment": ".text"
      },
      {
        "addr": "0x147943004",
        "matches": [
          {
            "kind": "disasm",
            "text": ".text:0000000147943004                 mov     rsi, rcx"
          }
        ],
        "function": "sub_147942FD0",
        "segment": ".text"
      },
      {
        "addr": "0x14794305f",
        "matches": [
          {
            "kind": "disasm",
            "text": ".text:000000014794305F                 mov     rax, [rbp+770h+var_70]"
          }
        ],
        "function": "sub_147942FD0",
        "segment": ".text"
      },
      {
        "addr": "0x1479430d9",
        "matches": [
          {
            "kind": "disasm",
            "text": ".text:00000001479430D9                 mov     rax, [rbp+770h+var_70]"
          }
        ],
        "function": "sub_147942FD0",
        "segment": ".text"
      },
      {
        "addr": "0x14794360f",
        "matches": [
          {
            "kind": "disasm",
            "text": ".text:000000014794360F                 mov     rcx, [rbp+770h+var_70]"
          }
        ],
        "function": "sub_147942FD0",
        "segment": ".text"
      }
    ],
    "cursor": {
      "done": true
    }
  },
  {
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
          "start": "0x1411C0E80",
          "end": "0x1411C0ED0",
          "offset": 0,
          "count": 40,
          "max_scan_insns": 40,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x1411c0e80",
            "end": "0x1411c0ed0"
          }
        ],
        "matches": [
          {
            "addr": "0x1411c0e80",
            "disasm": "push rbp"
          },
          {
            "addr": "0x1411c0e81",
            "disasm": "push r15"
          },
          {
            "addr": "0x1411c0e83",
            "disasm": "push r14"
          },
          {
            "addr": "0x1411c0e85",
            "disasm": "push r13"
          },
          {
            "addr": "0x1411c0e87",
            "disasm": "push r12"
          },
          {
            "addr": "0x1411c0e89",
            "disasm": "push rsi"
          },
          {
            "addr": "0x1411c0e8a",
            "disasm": "push rdi"
          },
          {
            "addr": "0x1411c0e8b",
            "disasm": "push rbx"
          },
          {
            "addr": "0x1411c0e8c",
            "disasm": "sub rsp, 358h"
          },
          {
            "addr": "0x1411c0e93",
            "disasm": "lea rbp, [rsp+80h]"
          },
          {
            "addr": "0x1411c0e9b",
            "disasm": "movaps [rbp+310h+var_50], xmm6"
          },
          {
            "addr": "0x1411c0ea2",
            "disasm": "mov [rbp+310h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "0x1411c0ead",
            "disasm": "mov r13d, r9d"
          },
          {
            "addr": "0x1411c0eb0",
            "disasm": "mov r12d, r8d"
          },
          {
            "addr": "0x1411c0eb3",
            "disasm": "mov rbx, rdx"
          },
          {
            "addr": "0x1411c0eb6",
            "disasm": "mov rsi, rcx"
          },
          {
            "addr": "0x1411c0eb9",
            "disasm": "xorps xmm6, xmm6"
          },
          {
            "addr": "0x1411c0ebc",
            "disasm": "movaps [rbp+310h+var_120], xmm6"
          },
          {
            "addr": "0x1411c0ec3",
            "disasm": "mov rax, [rcx+1D80h]"
          },
          {
            "addr": "0x1411c0eca",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c0ecd",
            "disasm": "jz short loc_1411C0F38"
          },
          {
            "addr": "0x1411c0ecf",
            "disasm": "mov rcx, [rax+20h]"
          }
        ],
        "count": 22,
        "cursor": {
          "done": true
        },
        "scanned": 22,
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
          "start": "0x1411C1A64",
          "end": "0x1411C1AD0",
          "offset": 0,
          "count": 40,
          "max_scan_insns": 40,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x1411c1a64",
            "end": "0x1411c1ad0"
          }
        ],
        "matches": [
          {
            "addr": "0x1411c1a64",
            "disasm": "mov rdi, rax"
          },
          {
            "addr": "0x1411c1a67",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c1a6a",
            "disasm": "jz loc_1411C2665"
          },
          {
            "addr": "0x1411c1a70",
            "disasm": "mov r13, 100000001h"
          },
          {
            "addr": "0x1411c1a7a",
            "disasm": "mov [rdi+8], r13"
          },
          {
            "addr": "0x1411c1a7e",
            "disasm": "lea rax, off_150311E10"
          },
          {
            "addr": "0x1411c1a85",
            "disasm": "mov [rdi], rax"
          },
          {
            "addr": "0x1411c1a88",
            "disasm": "mov r12, rdi"
          },
          {
            "addr": "0x1411c1a8b",
            "disasm": "add r12, 10h"
          },
          {
            "addr": "0x1411c1a8f",
            "disasm": "lea rdx, [rbp+310h+var_358]"
          },
          {
            "addr": "0x1411c1a93",
            "disasm": "mov rcx, r12"
          },
          {
            "addr": "0x1411c1a96",
            "disasm": "mov [rbp+310h+var_1C0], rdi"
          },
          {
            "addr": "0x1411c1a9d",
            "disasm": "call sub_14793EDC0"
          },
          {
            "addr": "0x1411c1aa2",
            "disasm": "nop"
          },
          {
            "addr": "0x1411c1aa3",
            "disasm": "mov [rbx], r12"
          },
          {
            "addr": "0x1411c1aa6",
            "disasm": "mov rdx, [rbp+310h+var_1C0]"
          },
          {
            "addr": "0x1411c1aad",
            "disasm": "mov [rbx+8], rdx"
          },
          {
            "addr": "0x1411c1ab1",
            "disasm": "mov rax, [rdx+0C0h]"
          },
          {
            "addr": "0x1411c1ab8",
            "disasm": "test rax, rax"
          },
          {
            "addr": "0x1411c1abb",
            "disasm": "jz short loc_1411C1AC3"
          },
          {
            "addr": "0x1411c1abd",
            "disasm": "cmp dword ptr [rax+8], 0"
          },
          {
            "addr": "0x1411c1ac1",
            "disasm": "jnz short loc_1411C1B39"
          },
          {
            "addr": "0x1411c1ac3",
            "disasm": "lock inc dword ptr [rdx+8]"
          },
          {
            "addr": "0x1411c1ac7",
            "disasm": "mov r15, [rbx+8]"
          },
          {
            "addr": "0x1411c1acb",
            "disasm": "test r15, r15"
          },
          {
            "addr": "0x1411c1ace",
            "disasm": "jz short loc_1411C1AD7"
          }
        ],
        "count": 26,
        "cursor": {
          "done": true
        },
        "scanned": 26,
        "truncated": false,
        "next_start": null,
        "error": null
      },
      {
        "query": {
          "mnem": "mov",
          "op0": null,
          "op1": null,
          "op2": null,
          "op_any": null,
          "func": null,
          "segment": null,
          "start": "0x1411C0E80",
          "end": "0x1411C1EEE",
          "offset": 0,
          "count": 300,
          "max_scan_insns": 2000,
          "allow_broad": false
        },
        "ranges": [
          {
            "start": "0x1411c0e80",
            "end": "0x1411c1eee"
          }
        ],
        "matches": [
          {
            "addr": "0x1411c0ea2",
            "disasm": "mov [rbp+310h+var_58], 0FFFFFFFFFFFFFFFEh"
          },
          {
            "addr": "0x1411c0ead",
            "disasm": "mov r13d, r9d"
          },
          {
            "addr": "0x1411c0eb0",
            "disasm": "mov r12d, r8d"
          },
          {
            "addr": "0x1411c0eb3",
            "disasm": "mov rbx, rdx"
          },
          {
            "addr": "0x1411c0eb6",
            "disasm": "mov rsi, rcx"
          },
          {
            "addr": "0x1411c0ec3",
            "disasm": "mov rax, [rcx+1D80h]"
          },
          {
            "addr": "0x1411c0ecf",
            "disasm": "mov rcx, [rax+20h]"
          },
          {
            "addr": "0x1411c0edc",
            "disasm": "mov r14, qword ptr [rbp+310h+var_120+8]"
          },
          {
            "addr": "0x1411c0efa",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c0efd",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c0f00",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c0f10",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c0f13",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c0f17",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c0f22",
            "disasm": "mov rax, [rax+18h]"
          },
          {
            "addr": "0x1411c0f26",
            "disasm": "mov qword ptr [rbp+310h+var_120], rax"
          },
          {
            "addr": "0x1411c0f2d",
            "disasm": "mov qword ptr [rbp+310h+var_120+8], 0"
          },
          {
            "addr": "0x1411c0f3f",
            "disasm": "mov [rbp+310h+var_70], 0"
          },
          {
            "addr": "0x1411c0f4a",
            "disasm": "mov rax, [rsi+10h]"
          },
          {
            "addr": "0x1411c0f5b",
            "disasm": "mov r14, qword ptr [rbp+310h+var_80+8]"
          },
          {
            "addr": "0x1411c0f66",
            "disasm": "mov rax, [rsi+8]"
          },
          {
            "addr": "0x1411c0f7d",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c0f80",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c0f83",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c0f93",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c0f96",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c0f9a",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c0fa3",
            "disasm": "mov rax, qword ptr [rbp+310h+var_80]"
          },
          {
            "addr": "0x1411c0faf",
            "disasm": "mov [rbp+310h+var_70], rsi"
          },
          {
            "addr": "0x1411c0fb6",
            "disasm": "mov rax, [rsi+900h]"
          },
          {
            "addr": "0x1411c0fc2",
            "disasm": "mov rcx, [rax+1C0h]"
          },
          {
            "addr": "0x1411c0fc9",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x1411c0fcc",
            "disasm": "mov rax, [rax+0F8h]"
          },
          {
            "addr": "0x1411c0fda",
            "disasm": "mov r14d, eax"
          },
          {
            "addr": "0x1411c0fdf",
            "disasm": "mov rax, [rsi+8]"
          },
          {
            "addr": "0x1411c0fe3",
            "disasm": "mov qword ptr [rbp+310h+var_80], rax"
          },
          {
            "addr": "0x1411c0fea",
            "disasm": "mov qword ptr [rbp+310h+var_80+8], 0"
          },
          {
            "addr": "0x1411c0fff",
            "disasm": "mov rcx, [rsi+8D0h]"
          },
          {
            "addr": "0x1411c1006",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x1411c1009",
            "disasm": "mov rax, [rax+278h]"
          },
          {
            "addr": "0x1411c101b",
            "disasm": "mov rax, [rbp+310h+var_358]"
          },
          {
            "addr": "0x1411c1024",
            "disasm": "mov [rax+6A0h], r14b"
          },
          {
            "addr": "0x1411c102b",
            "disasm": "mov r14, [rbp+310h+var_350]"
          },
          {
            "addr": "0x1411c103b",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c103e",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c1041",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1051",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c1054",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1058",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1061",
            "disasm": "mov [rbp+310h+var_358], rsi"
          },
          {
            "addr": "0x1411c1069",
            "disasm": "mov [rbp+310h+var_350], rax"
          },
          {
            "addr": "0x1411c106d",
            "disasm": "mov rax, [rsi]"
          },
          {
            "addr": "0x1411c1070",
            "disasm": "mov rax, [rax+210h]"
          },
          {
            "addr": "0x1411c1077",
            "disasm": "mov rcx, rsi"
          },
          {
            "addr": "0x1411c1081",
            "disasm": "mov [rbp+310h+var_348], rax"
          },
          {
            "addr": "0x1411c108c",
            "disasm": "mov [rbp+310h+var_340], rax"
          },
          {
            "addr": "0x1411c1090",
            "disasm": "mov rdi, [rsi+228h]"
          },
          {
            "addr": "0x1411c10aa",
            "disasm": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "0x1411c10b2",
            "disasm": "mov rax, [rdi+18h]"
          },
          {
            "addr": "0x1411c10bf",
            "disasm": "mov r14, qword ptr [rbp+310h+var_338+8]"
          },
          {
            "addr": "0x1411c10c7",
            "disasm": "mov rax, [rdi+10h]"
          },
          {
            "addr": "0x1411c10db",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c10de",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c10e1",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c10f1",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c10f4",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c10f8",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1101",
            "disasm": "mov rax, qword ptr [rbp+310h+var_338]"
          },
          {
            "addr": "0x1411c1107",
            "disasm": "mov rax, [rdi+10h]"
          },
          {
            "addr": "0x1411c110b",
            "disasm": "mov qword ptr [rbp+310h+var_338], rax"
          },
          {
            "addr": "0x1411c110f",
            "disasm": "mov qword ptr [rbp+310h+var_338+8], 0"
          },
          {
            "addr": "0x1411c1124",
            "disasm": "mov [rbp+310h+var_328], rdi"
          },
          {
            "addr": "0x1411c1131",
            "disasm": "mov byte ptr [rbp+310h+var_320], r12b"
          },
          {
            "addr": "0x1411c1135",
            "disasm": "mov rax, [rsi+6B0h]"
          },
          {
            "addr": "0x1411c1145",
            "disasm": "mov rcx, [rax+10h]"
          },
          {
            "addr": "0x1411c1152",
            "disasm": "mov rcx, [rax+10h]"
          },
          {
            "addr": "0x1411c115a",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c115e",
            "disasm": "mov rdx, rax"
          },
          {
            "addr": "0x1411c1166",
            "disasm": "mov rdx, [rsi+6B8h]"
          },
          {
            "addr": "0x1411c116d",
            "disasm": "mov qword ptr [rbp+310h+var_A0], rax"
          },
          {
            "addr": "0x1411c1174",
            "disasm": "mov qword ptr [rbp+310h+var_A0+8], rcx"
          },
          {
            "addr": "0x1411c117b",
            "disasm": "mov [rbp+310h+var_90], rdx"
          },
          {
            "addr": "0x1411c1198",
            "disasm": "mov [rbp+310h+var_318], rax"
          },
          {
            "addr": "0x1411c119c",
            "disasm": "mov [rbp+310h+var_310], 0"
          },
          {
            "addr": "0x1411c11a4",
            "disasm": "mov rdi, [rsi+870h]"
          },
          {
            "addr": "0x1411c11be",
            "disasm": "mov qword ptr [rax+10h], 0"
          },
          {
            "addr": "0x1411c11c6",
            "disasm": "mov rax, [rdi+10h]"
          },
          {
            "addr": "0x1411c11d3",
            "disasm": "mov r14, qword ptr [rbp+310h+var_308+8]"
          },
          {
            "addr": "0x1411c11db",
            "disasm": "mov rax, [rdi+8]"
          },
          {
            "addr": "0x1411c11ef",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c11f2",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c11f5",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1205",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c1208",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c120c",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1215",
            "disasm": "mov rax, qword ptr [rbp+310h+var_308]"
          },
          {
            "addr": "0x1411c121b",
            "disasm": "mov rax, [rdi+8]"
          },
          {
            "addr": "0x1411c121f",
            "disasm": "mov qword ptr [rbp+310h+var_308], rax"
          },
          {
            "addr": "0x1411c1223",
            "disasm": "mov qword ptr [rbp+310h+var_308+8], 0"
          },
          {
            "addr": "0x1411c1234",
            "disasm": "mov [rbp+310h+var_2F8], rdi"
          },
          {
            "addr": "0x1411c1248",
            "disasm": "mov [rbp+310h+var_2E0], 0"
          },
          {
            "addr": "0x1411c1250",
            "disasm": "mov rax, [rsi+930h]"
          },
          {
            "addr": "0x1411c1260",
            "disasm": "mov r14, qword ptr [rbp+310h+var_2F0+8]"
          },
          {
            "addr": "0x1411c126b",
            "disasm": "mov rax, [rsi+928h]"
          },
          {
            "addr": "0x1411c1282",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c1285",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c1288",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1298",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c129b",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c129f",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c12a8",
            "disasm": "mov rax, qword ptr [rbp+310h+var_2F0]"
          },
          {
            "addr": "0x1411c12ae",
            "disasm": "mov rax, [rsi+928h]"
          },
          {
            "addr": "0x1411c12b5",
            "disasm": "mov qword ptr [rbp+310h+var_2F0], rax"
          },
          {
            "addr": "0x1411c12b9",
            "disasm": "mov qword ptr [rbp+310h+var_2F0+8], 0"
          },
          {
            "addr": "0x1411c12d1",
            "disasm": "mov [rbp+310h+var_2E0], rcx"
          },
          {
            "addr": "0x1411c12e5",
            "disasm": "mov [rbp+310h+var_2C8], 0"
          },
          {
            "addr": "0x1411c12ed",
            "disasm": "mov rax, [rsi+960h]"
          },
          {
            "addr": "0x1411c12fd",
            "disasm": "mov rcx, [rax+10h]"
          },
          {
            "addr": "0x1411c130a",
            "disasm": "mov r14, qword ptr [rbp+310h+var_2D8+8]"
          },
          {
            "addr": "0x1411c1312",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1326",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c1329",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c132c",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c133c",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c133f",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1343",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c134c",
            "disasm": "mov rax, qword ptr [rbp+310h+var_2D8]"
          },
          {
            "addr": "0x1411c1352",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1356",
            "disasm": "mov qword ptr [rbp+310h+var_2D8], rax"
          },
          {
            "addr": "0x1411c135a",
            "disasm": "mov qword ptr [rbp+310h+var_2D8+8], 0"
          },
          {
            "addr": "0x1411c136b",
            "disasm": "mov rcx, [rsi+968h]"
          },
          {
            "addr": "0x1411c1372",
            "disasm": "mov [rbp+310h+var_2C8], rcx"
          },
          {
            "addr": "0x1411c1389",
            "disasm": "mov rax, qword ptr [rbp+310h+var_80+8]"
          },
          {
            "addr": "0x1411c1399",
            "disasm": "mov rax, qword ptr [rbp+310h+var_80+8]"
          },
          {
            "addr": "0x1411c13a4",
            "disasm": "mov rcx, qword ptr [rbp+310h+var_80]"
          },
          {
            "addr": "0x1411c13ab",
            "disasm": "mov rdx, [rbp+310h+var_70]"
          },
          {
            "addr": "0x1411c13b2",
            "disasm": "mov qword ptr [rbp+310h+var_150], rcx"
          },
          {
            "addr": "0x1411c13b9",
            "disasm": "mov qword ptr [rbp+310h+var_150+8], rax"
          },
          {
            "addr": "0x1411c13c0",
            "disasm": "mov [rbp+310h+var_140], rdx"
          },
          {
            "addr": "0x1411c13ce",
            "disasm": "mov rax, qword ptr [rbp+310h+var_120+8]"
          },
          {
            "addr": "0x1411c13de",
            "disasm": "mov rdi, qword ptr [rbp+310h+var_120+8]"
          },
          {
            "addr": "0x1411c13e9",
            "disasm": "mov r15, qword ptr [rbp+310h+var_120]"
          },
          {
            "addr": "0x1411c13f0",
            "disasm": "mov qword ptr [rbp+310h+var_138], r15"
          },
          {
            "addr": "0x1411c13f7",
            "disasm": "mov qword ptr [rbp+310h+var_138+8], rdi"
          },
          {
            "addr": "0x1411c13fe",
            "disasm": "mov [rbp+310h+var_2B8], 0"
          },
          {
            "addr": "0x1411c140d",
            "disasm": "mov [rbp+310h+var_2C0], rax"
          },
          {
            "addr": "0x1411c1411",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x1411c1418",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x1411c141b",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c141f",
            "disasm": "mov edx, 28h ; '('"
          },
          {
            "addr": "0x1411c142b",
            "disasm": "mov r14, rax"
          },
          {
            "addr": "0x1411c1437",
            "disasm": "mov [rbp+310h+var_5E], r12b"
          },
          {
            "addr": "0x1411c145a",
            "disasm": "mov rcx, [rbp+310h+var_140]"
          },
          {
            "addr": "0x1411c1461",
            "disasm": "mov [r14+10h], rcx"
          },
          {
            "addr": "0x1411c1465",
            "disasm": "mov [rbp+310h+var_140], 0"
          },
          {
            "addr": "0x1411c1470",
            "disasm": "mov [r14+18h], r15"
          },
          {
            "addr": "0x1411c1474",
            "disasm": "mov [r14+20h], rdi"
          },
          {
            "addr": "0x1411c147b",
            "disasm": "mov [rbp+310h+var_2B8], r14"
          },
          {
            "addr": "0x1411c1486",
            "disasm": "mov rax, qword ptr [rbp+310h+var_80+8]"
          },
          {
            "addr": "0x1411c1496",
            "disasm": "mov r12, qword ptr [rbp+310h+var_80+8]"
          },
          {
            "addr": "0x1411c14a2",
            "disasm": "mov rdi, qword ptr [rbp+310h+var_80]"
          },
          {
            "addr": "0x1411c14a9",
            "disasm": "mov r15, [rbp+310h+var_70]"
          },
          {
            "addr": "0x1411c14b0",
            "disasm": "mov qword ptr [rbp+310h+var_C0+8], r12"
          },
          {
            "addr": "0x1411c14b7",
            "disasm": "mov [rbp+310h+var_B0], r15"
          },
          {
            "addr": "0x1411c14be",
            "disasm": "mov [rbp+310h+var_278], 0"
          },
          {
            "addr": "0x1411c14d0",
            "disasm": "mov [rbp+310h+var_280], rax"
          },
          {
            "addr": "0x1411c14d7",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x1411c14de",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x1411c14e1",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c14e5",
            "disasm": "mov edx, 18h"
          },
          {
            "addr": "0x1411c14f1",
            "disasm": "mov r14, rax"
          },
          {
            "addr": "0x1411c14fd",
            "disasm": "mov [r14], rdi"
          },
          {
            "addr": "0x1411c1500",
            "disasm": "mov [r14+8], r12"
          },
          {
            "addr": "0x1411c150e",
            "disasm": "mov [r14+10h], r15"
          },
          {
            "addr": "0x1411c1512",
            "disasm": "mov [rbp+310h+var_B0], 0"
          },
          {
            "addr": "0x1411c151d",
            "disasm": "mov [rbp+310h+var_278], r14"
          },
          {
            "addr": "0x1411c1536",
            "disasm": "mov rdi, qword ptr [rbp+310h+var_80]"
          },
          {
            "addr": "0x1411c153d",
            "disasm": "mov rax, qword ptr [rbp+310h+var_80+8]"
          },
          {
            "addr": "0x1411c1544",
            "disasm": "mov r15, [rbp+310h+var_70]"
          },
          {
            "addr": "0x1411c154f",
            "disasm": "mov qword ptr [rbp+310h+var_110], rdi"
          },
          {
            "addr": "0x1411c1556",
            "disasm": "mov qword ptr [rbp+310h+var_110+8], rax"
          },
          {
            "addr": "0x1411c155d",
            "disasm": "mov [rbp+310h+var_100], r15"
          },
          {
            "addr": "0x1411c156b",
            "disasm": "mov rax, [rsi+1FE8h]"
          },
          {
            "addr": "0x1411c157b",
            "disasm": "mov rax, [rsi+1FE8h]"
          },
          {
            "addr": "0x1411c1586",
            "disasm": "mov rcx, [rsi+1FE0h]"
          },
          {
            "addr": "0x1411c158d",
            "disasm": "mov qword ptr [rbp+310h+var_F8], rcx"
          },
          {
            "addr": "0x1411c1594",
            "disasm": "mov qword ptr [rbp+310h+var_F8+8], rax"
          },
          {
            "addr": "0x1411c159b",
            "disasm": "mov rax, [rsi+1FF0h]"
          },
          {
            "addr": "0x1411c15a2",
            "disasm": "mov [rbp+310h+var_E8], rax"
          },
          {
            "addr": "0x1411c15bb",
            "disasm": "mov rax, [rsi+1FC0h]"
          },
          {
            "addr": "0x1411c15c2",
            "disasm": "mov [rbp+310h+var_E0], rax"
          },
          {
            "addr": "0x1411c15d0",
            "disasm": "mov [rbp+310h+var_C8], 0"
          },
          {
            "addr": "0x1411c15db",
            "disasm": "mov rax, [rsi+798h]"
          },
          {
            "addr": "0x1411c15eb",
            "disasm": "mov rcx, [rax+10h]"
          },
          {
            "addr": "0x1411c15f8",
            "disasm": "mov r14, qword ptr [rbp+310h+var_D8+8]"
          },
          {
            "addr": "0x1411c1603",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c161a",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c161d",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c1620",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1630",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c1633",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1637",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1640",
            "disasm": "mov rax, qword ptr [rbp+310h+var_D8]"
          },
          {
            "addr": "0x1411c1649",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c164d",
            "disasm": "mov qword ptr [rbp+310h+var_D8], rax"
          },
          {
            "addr": "0x1411c1654",
            "disasm": "mov qword ptr [rbp+310h+var_D8+8], 0"
          },
          {
            "addr": "0x1411c1668",
            "disasm": "mov rcx, [rsi+7A0h]"
          },
          {
            "addr": "0x1411c166f",
            "disasm": "mov [rbp+310h+var_C8], rcx"
          },
          {
            "addr": "0x1411c167f",
            "disasm": "mov [rbp+310h+var_238], 0"
          },
          {
            "addr": "0x1411c1691",
            "disasm": "mov [rbp+310h+var_240], rax"
          },
          {
            "addr": "0x1411c1698",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x1411c169f",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x1411c16a2",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c16a6",
            "disasm": "mov edx, 50h ; 'P'"
          },
          {
            "addr": "0x1411c16b2",
            "disasm": "mov r14, rax"
          },
          {
            "addr": "0x1411c16d3",
            "disasm": "mov rax, [rbp+310h+var_100]"
          },
          {
            "addr": "0x1411c16da",
            "disasm": "mov [r14+10h], rax"
          },
          {
            "addr": "0x1411c16de",
            "disasm": "mov [rbp+310h+var_100], 0"
          },
          {
            "addr": "0x1411c16ee",
            "disasm": "mov rax, qword ptr [rbp+310h+var_F8+8]"
          },
          {
            "addr": "0x1411c16fe",
            "disasm": "mov rax, qword ptr [rbp+310h+var_F8+8]"
          },
          {
            "addr": "0x1411c1709",
            "disasm": "mov rcx, qword ptr [rbp+310h+var_F8]"
          },
          {
            "addr": "0x1411c1710",
            "disasm": "mov [r14+18h], rcx"
          },
          {
            "addr": "0x1411c1714",
            "disasm": "mov [r14+20h], rax"
          },
          {
            "addr": "0x1411c1718",
            "disasm": "mov rax, [rbp+310h+var_E8]"
          },
          {
            "addr": "0x1411c171f",
            "disasm": "mov [r14+28h], rax"
          },
          {
            "addr": "0x1411c1735",
            "disasm": "mov rax, [rbp+310h+var_E0]"
          },
          {
            "addr": "0x1411c173c",
            "disasm": "mov [r14+30h], rax"
          },
          {
            "addr": "0x1411c1745",
            "disasm": "mov rax, qword ptr [rbp+310h+var_D8+8]"
          },
          {
            "addr": "0x1411c1755",
            "disasm": "mov rax, qword ptr [rbp+310h+var_D8+8]"
          },
          {
            "addr": "0x1411c1760",
            "disasm": "mov rcx, qword ptr [rbp+310h+var_D8]"
          },
          {
            "addr": "0x1411c1767",
            "disasm": "mov [r14+38h], rcx"
          },
          {
            "addr": "0x1411c176b",
            "disasm": "mov [r14+40h], rax"
          },
          {
            "addr": "0x1411c176f",
            "disasm": "mov rax, [rbp+310h+var_C8]"
          },
          {
            "addr": "0x1411c1776",
            "disasm": "mov [r14+48h], rax"
          },
          {
            "addr": "0x1411c178c",
            "disasm": "mov [rbp+310h+var_238], r14"
          },
          {
            "addr": "0x1411c179a",
            "disasm": "mov rax, [rsi+180h]"
          },
          {
            "addr": "0x1411c17aa",
            "disasm": "mov rax, [rsi+180h]"
          },
          {
            "addr": "0x1411c17b5",
            "disasm": "mov rcx, [rsi+178h]"
          },
          {
            "addr": "0x1411c17bc",
            "disasm": "mov qword ptr [rbp+310h+var_1B0], rcx"
          },
          {
            "addr": "0x1411c17c3",
            "disasm": "mov qword ptr [rbp+310h+var_1B0+8], rax"
          },
          {
            "addr": "0x1411c17ca",
            "disasm": "mov rax, [rsi+188h]"
          },
          {
            "addr": "0x1411c17d1",
            "disasm": "mov [rbp+310h+var_1A0], rax"
          },
          {
            "addr": "0x1411c17ea",
            "disasm": "mov r15, [rsi+1D80h]"
          },
          {
            "addr": "0x1411c17f1",
            "disasm": "mov rax, [r15]"
          },
          {
            "addr": "0x1411c17f4",
            "disasm": "mov rcx, [rax+8]"
          },
          {
            "addr": "0x1411c17fb",
            "disasm": "mov dword ptr [rbp+310h+var_128], r13d"
          },
          {
            "addr": "0x1411c1808",
            "disasm": "mov r12, [rax]"
          },
          {
            "addr": "0x1411c1814",
            "disasm": "mov r14, [rax+8]"
          },
          {
            "addr": "0x1411c182d",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c1830",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c1833",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1841",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c1844",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1848",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1860",
            "disasm": "mov r13b, 1"
          },
          {
            "addr": "0x1411c1869",
            "disasm": "mov rax, [r15]"
          },
          {
            "addr": "0x1411c186c",
            "disasm": "mov rcx, [rax+18h]"
          },
          {
            "addr": "0x1411c1879",
            "disasm": "mov rdi, [rax+10h]"
          },
          {
            "addr": "0x1411c1886",
            "disasm": "mov r15, [rax+18h]"
          },
          {
            "addr": "0x1411c189b",
            "disasm": "mov rax, [r15]"
          },
          {
            "addr": "0x1411c189e",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c18a1",
            "disasm": "mov rcx, r15"
          },
          {
            "addr": "0x1411c18b3",
            "disasm": "mov rax, [r15]"
          },
          {
            "addr": "0x1411c18b6",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c18ba",
            "disasm": "mov rcx, r15"
          },
          {
            "addr": "0x1411c18dc",
            "disasm": "mov al, 1"
          },
          {
            "addr": "0x1411c18f6",
            "disasm": "mov [rbp+310h+var_198], rcx"
          },
          {
            "addr": "0x1411c18fd",
            "disasm": "mov qword ptr [rbp+310h+var_190], r12"
          },
          {
            "addr": "0x1411c1904",
            "disasm": "mov qword ptr [rbp+310h+var_190+8], r14"
          },
          {
            "addr": "0x1411c191c",
            "disasm": "mov [rbp+310h+var_198], rcx"
          },
          {
            "addr": "0x1411c1923",
            "disasm": "mov qword ptr [rbp+310h+var_190], r12"
          },
          {
            "addr": "0x1411c192a",
            "disasm": "mov qword ptr [rbp+310h+var_190+8], r14"
          },
          {
            "addr": "0x1411c1931",
            "disasm": "mov qword ptr [rbp+310h+var_180], rdi"
          },
          {
            "addr": "0x1411c1938",
            "disasm": "mov qword ptr [rbp+310h+var_180+8], r15"
          },
          {
            "addr": "0x1411c1946",
            "disasm": "mov rax, [r15]"
          },
          {
            "addr": "0x1411c1949",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c194d",
            "disasm": "mov rcx, r15"
          },
          {
            "addr": "0x1411c1962",
            "disasm": "mov rax, [r14]"
          },
          {
            "addr": "0x1411c1965",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1969",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1972",
            "disasm": "mov [rbp+310h+var_1F8], 0"
          },
          {
            "addr": "0x1411c1984",
            "disasm": "mov [rbp+310h+var_200], rax"
          },
          {
            "addr": "0x1411c198b",
            "disasm": "mov rcx, cs:off_1538E3BF8"
          },
          {
            "addr": "0x1411c1992",
            "disasm": "mov rax, [rcx]"
          },
          {
            "addr": "0x1411c1995",
            "disasm": "mov rax, [rax+8]"
          },
          {
            "addr": "0x1411c1999",
            "disasm": "mov edx, 58h ; 'X'"
          },
          {
            "addr": "0x1411c19a5",
            "disasm": "mov r15, rax"
          },
          {
            "addr": "0x1411c19b8",
            "disasm": "mov rax, qword ptr [rbp+310h+var_1B0+8]"
          },
          {
            "addr": "0x1411c19c8",
            "disasm": "mov rax, qword ptr [rbp+310h+var_1B0+8]"
          },
          {
            "addr": "0x1411c19d3",
            "disasm": "mov rcx, qword ptr [rbp+310h+var_1B0]"
          },
          {
            "addr": "0x1411c19da",
            "disasm": "mov [r15], rcx"
          },
          {
            "addr": "0x1411c19dd",
            "disasm": "mov [r15+8], rax"
          },
          {
            "addr": "0x1411c19e1",
            "disasm": "mov rax, [rbp+310h+var_1A0]"
          },
          {
            "addr": "0x1411c19e8",
            "disasm": "mov [r15+10h], rax"
          },
          {
            "addr": "0x1411c1a0a",
            "disasm": "mov rax, [rbp+310h+var_198]"
          },
          {
            "addr": "0x1411c1a16",
            "disasm": "mov rdx, r15"
          },
          {
            "addr": "0x1411c1a1d",
            "disasm": "mov rax, [rax]"
          },
          {
            "addr": "0x1411c1a20",
            "disasm": "mov rcx, r14"
          },
          {
            "addr": "0x1411c1a29",
            "disasm": "mov rax, [rbp+310h+var_198]"
          },
          {
            "addr": "0x1411c1a34",
            "disasm": "mov [rbp+310h+var_198], 0"
          }
        ],
        "count": 300,
        "cursor": {
          "next": 300
        },
        "scanned": 675,
        "truncated": false,
        "next_start": null,
        "error": null
      }
    ]
  }
]
```
