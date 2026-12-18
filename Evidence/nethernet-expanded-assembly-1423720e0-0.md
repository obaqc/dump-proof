# NetherNet assembly 0x1423720E0 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x1423720E0",
  "asm": {
    "name": "sub_1423720E0",
    "start_ea": "0x1423720e0",
    "segment": ".text",
    "lines": [
      {
        "addr": "1423720e0",
        "instruction": "push rbp",
        "label": "sub_1423720E0"
      },
      {
        "addr": "1423720e1",
        "instruction": "push r15"
      },
      {
        "addr": "1423720e3",
        "instruction": "push r14"
      },
      {
        "addr": "1423720e5",
        "instruction": "push r13"
      },
      {
        "addr": "1423720e7",
        "instruction": "push r12"
      },
      {
        "addr": "1423720e9",
        "instruction": "push rsi"
      },
      {
        "addr": "1423720ea",
        "instruction": "push rdi"
      },
      {
        "addr": "1423720eb",
        "instruction": "push rbx"
      },
      {
        "addr": "1423720ec",
        "instruction": "sub rsp, 208h"
      },
      {
        "addr": "1423720f3",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "1423720fb",
        "instruction": "movaps [rbp+1C0h+var_50], xmm7"
      },
      {
        "addr": "142372102",
        "instruction": "movaps [rbp+1C0h+var_60], xmm6"
      },
      {
        "addr": "142372109",
        "instruction": "mov [rbp+1C0h+var_68], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "142372114",
        "instruction": "mov [rbp+1C0h+var_1B0], r9"
      },
      {
        "addr": "142372118",
        "instruction": "mov r15, r8"
      },
      {
        "addr": "14237211b",
        "instruction": "mov [rbp+1C0h+var_1A8], rdx"
      },
      {
        "addr": "14237211f",
        "instruction": "mov rbx, rcx"
      },
      {
        "addr": "142372122",
        "instruction": "lea rcx, [rbp+1C0h+var_180]"
      },
      {
        "addr": "142372126",
        "instruction": "call sub_142373DB0",
        "refs": [
          {
            "addr": "0x142373db0",
            "name": "sub_142373DB0"
          }
        ]
      },
      {
        "addr": "14237212b",
        "instruction": "mov rdi, qword ptr [rbp+1C0h+var_180]"
      },
      {
        "addr": "14237212f",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "142372136",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "142372139",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14237213d",
        "instruction": "mov edx, 48h ; 'H'",
        "label": "loc_14237213D"
      },
      {
        "addr": "142372142",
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
        "addr": "142372148",
        "instruction": "nop"
      },
      {
        "addr": "142372149",
        "instruction": "mov r13, rax",
        "label": "loc_142372149"
      },
      {
        "addr": "14237214c",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14237214f",
        "instruction": "jz loc_142372B22",
        "refs": [
          {
            "addr": "0x142372b22",
            "name": "loc_142372B22"
          }
        ]
      },
      {
        "addr": "142372155",
        "instruction": "mov rsi, [rdi+10h]",
        "label": "loc_142372155"
      },
      {
        "addr": "142372159",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "14237215c",
        "instruction": "jz short loc_1423721C6",
        "refs": [
          {
            "addr": "0x1423721c6",
            "name": "loc_1423721C6"
          }
        ]
      },
      {
        "addr": "14237215e",
        "instruction": "mov rdi, [rdi+8]"
      },
      {
        "addr": "142372162",
        "instruction": "lock inc dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142372166",
        "instruction": "lea r14, [rsi+0Ch]"
      },
      {
        "addr": "14237216a",
        "instruction": "lea rcx, [rsi+8]"
      },
      {
        "addr": "14237216e",
        "instruction": "mov eax, [rsi+8]"
      },
      {
        "addr": "142372171",
        "instruction": "xor r12d, r12d"
      },
      {
        "addr": "142372174",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "142372180",
        "instruction": "test eax, eax",
        "label": "loc_142372180"
      },
      {
        "addr": "142372182",
        "instruction": "jz short loc_1423721CD",
        "refs": [
          {
            "addr": "0x1423721cd",
            "name": "loc_1423721CD"
          }
        ]
      },
      {
        "addr": "142372184",
        "instruction": "lea edx, [rax+1]"
      },
      {
        "addr": "142372187",
        "instruction": "lock cmpxchg [rcx], edx"
      },
      {
        "addr": "14237218b",
        "instruction": "jnz short loc_142372180",
        "refs": [
          {
            "addr": "0x142372180",
            "name": "loc_142372180"
          }
        ]
      },
      {
        "addr": "14237218d",
        "instruction": "lock inc dword ptr [r14]"
      },
      {
        "addr": "142372191",
        "instruction": "lock dec dword ptr [rcx]"
      },
      {
        "addr": "142372194",
        "instruction": "jnz short loc_1423721BB",
        "refs": [
          {
            "addr": "0x1423721bb",
            "name": "loc_1423721BB"
          }
        ]
      },
      {
        "addr": "142372196",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372199",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14237219c",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14237219f",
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
        "addr": "1423721a5",
        "instruction": "lock dec dword ptr [r14]"
      },
      {
        "addr": "1423721a9",
        "instruction": "jnz short loc_1423721BB",
        "refs": [
          {
            "addr": "0x1423721bb",
            "name": "loc_1423721BB"
          }
        ]
      },
      {
        "addr": "1423721ab",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1423721ae",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1423721b2",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1423721b5",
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
        "addr": "1423721bb",
        "instruction": "mov r12, rsi",
        "label": "loc_1423721BB"
      },
      {
        "addr": "1423721be",
        "instruction": "lock dec dword ptr [r14]"
      },
      {
        "addr": "1423721c2",
        "instruction": "jz short loc_1423721D5",
        "refs": [
          {
            "addr": "0x1423721d5",
            "name": "loc_1423721D5"
          }
        ]
      },
      {
        "addr": "1423721c4",
        "instruction": "jmp short loc_1423721E5",
        "refs": [
          {
            "addr": "0x1423721e5",
            "name": "loc_1423721E5"
          }
        ]
      },
      {
        "addr": "1423721c6",
        "instruction": "xor edi, edi",
        "label": "loc_1423721C6"
      },
      {
        "addr": "1423721c8",
        "instruction": "xor r12d, r12d"
      },
      {
        "addr": "1423721cb",
        "instruction": "jmp short loc_1423721E5",
        "refs": [
          {
            "addr": "0x1423721e5",
            "name": "loc_1423721E5"
          }
        ]
      },
      {
        "addr": "1423721cd",
        "instruction": "xor edi, edi",
        "label": "loc_1423721CD"
      },
      {
        "addr": "1423721cf",
        "instruction": "lock dec dword ptr [r14]"
      },
      {
        "addr": "1423721d3",
        "instruction": "jnz short loc_1423721E5",
        "refs": [
          {
            "addr": "0x1423721e5",
            "name": "loc_1423721E5"
          }
        ]
      },
      {
        "addr": "1423721d5",
        "instruction": "mov rax, [rsi]",
        "label": "loc_1423721D5"
      },
      {
        "addr": "1423721d8",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1423721dc",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1423721df",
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
        "addr": "1423721e5",
        "instruction": "lea rax, off_1503928A0",
        "label": "loc_1423721E5",
        "refs": [
          {
            "addr": "0x1503928a0",
            "name": "off_1503928A0"
          }
        ]
      },
      {
        "addr": "1423721ec",
        "instruction": "mov [r13+0], rax"
      },
      {
        "addr": "1423721f0",
        "instruction": "mov rax, r13"
      },
      {
        "addr": "1423721f3",
        "instruction": "add rax, 8"
      },
      {
        "addr": "1423721f7",
        "instruction": "lea rcx, off_150392F10",
        "refs": [
          {
            "addr": "0x150392f10",
            "name": "off_150392F10"
          }
        ]
      },
      {
        "addr": "1423721fe",
        "instruction": "mov [r13+8], rcx"
      },
      {
        "addr": "142372202",
        "instruction": "mov [r13+10h], rdi"
      },
      {
        "addr": "142372206",
        "instruction": "mov [r13+18h], r12"
      },
      {
        "addr": "14237220a",
        "instruction": "mov [r13+40h], rax"
      },
      {
        "addr": "14237220e",
        "instruction": "lea rdi, [rbx+98h]"
      },
      {
        "addr": "142372215",
        "instruction": "mov rcx, rdi; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142372218",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "14237221d",
        "instruction": "test eax, eax"
      },
      {
        "addr": "14237221f",
        "instruction": "jnz loc_142372B75",
        "refs": [
          {
            "addr": "0x142372b75",
            "name": "loc_142372B75"
          }
        ]
      },
      {
        "addr": "142372225",
        "instruction": "cmp dword ptr [rbx+0E4h], 7FFFFFFFh"
      },
      {
        "addr": "14237222f",
        "instruction": "jz loc_142372B87",
        "refs": [
          {
            "addr": "0x142372b87",
            "name": "loc_142372B87"
          }
        ]
      },
      {
        "addr": "142372235",
        "instruction": "lea rax, aJsonrpcResulta_1; \"JsonRpc::ResultAsync<ResultType> __cdec\"...",
        "refs": [
          {
            "addr": "0x15098df64",
            "name": "aJsonrpcResulta_1",
            "string": "JsonRpc::ResultAsync<ResultType> __cdecl JsonRpc::JsonRpcProvider::_registerAsyncResponseHandler(const Message &, JsonRpc::AsyncSendResult &&) [Message = JsonRpc::JsonWebRtcMessage, ResultType = Json::Value]"
          }
        ]
      },
      {
        "addr": "14237223c",
        "instruction": "mov [rbp+1C0h+var_170], rax"
      },
      {
        "addr": "142372240",
        "instruction": "mov [rbp+1C0h+var_168], 0CFh"
      },
      {
        "addr": "142372248",
        "instruction": "lea rax, aDAWork1SSrcEng_0; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\src\\\\engine\\\\JsonRp\"...",
        "refs": [
          {
            "addr": "0x1508a3ccb",
            "name": "aDAWork1SSrcEng_0",
            "string": "D:\\a\\_work\\1\\s\\src\\engine\\JsonRpc\\include\\JsonRpc/JsonRpcProvider.h"
          }
        ]
      },
      {
        "addr": "14237224f",
        "instruction": "mov [rbp+1C0h+var_160], rax"
      },
      {
        "addr": "142372253",
        "instruction": "mov [rbp+1C0h+var_158], 43h ; 'C'"
      },
      {
        "addr": "14237225b",
        "instruction": "movaps xmm0, cs:xmmword_150390D10",
        "refs": [
          {
            "addr": "0x150390d10",
            "name": "xmmword_150390D10"
          }
        ]
      },
      {
        "addr": "142372262",
        "instruction": "movups [rbp+1C0h+var_150], xmm0"
      },
      {
        "addr": "142372266",
        "instruction": "mov [rbp+1C0h+var_140], 0"
      },
      {
        "addr": "14237226d",
        "instruction": "mov [rbp+1C0h+var_138], 0"
      },
      {
        "addr": "142372278",
        "instruction": "mov r14, [rbx+1C8h]"
      },
      {
        "addr": "14237227f",
        "instruction": "call _Query_perf_frequency",
        "refs": [
          {
            "addr": "0x1500ca9b0",
            "name": "_Query_perf_frequency"
          }
        ]
      },
      {
        "addr": "142372284",
        "instruction": "mov rsi, rax"
      },
      {
        "addr": "142372287",
        "instruction": "call _Query_perf_counter",
        "refs": [
          {
            "addr": "0x1500ca9c0",
            "name": "_Query_perf_counter"
          }
        ]
      },
      {
        "addr": "14237228c",
        "instruction": "cmp rsi, 16E3600h"
      },
      {
        "addr": "142372293",
        "instruction": "mov [rbp+1C0h+var_88], r13"
      },
      {
        "addr": "14237229a",
        "instruction": "mov [rbp+1C0h+var_1A0], rdi"
      },
      {
        "addr": "14237229e",
        "instruction": "jz short loc_1423722B2",
        "refs": [
          {
            "addr": "0x1423722b2",
            "name": "loc_1423722B2"
          }
        ]
      },
      {
        "addr": "1423722a0",
        "instruction": "cmp rsi, 989680h"
      },
      {
        "addr": "1423722a7",
        "instruction": "jnz short loc_14237230A",
        "refs": [
          {
            "addr": "0x14237230a",
            "name": "loc_14237230A"
          }
        ]
      },
      {
        "addr": "1423722a9",
        "instruction": "imul rdx, rax, 64h ; 'd'"
      },
      {
        "addr": "1423722ad",
        "instruction": "jmp loc_14237234E",
        "refs": [
          {
            "addr": "0x14237234e",
            "name": "loc_14237234E"
          }
        ]
      },
      {
        "addr": "1423722b2",
        "instruction": "mov r9, 0B2F4FC0794908CF3h",
        "label": "loc_1423722B2"
      },
      {
        "addr": "1423722bc",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "1423722bf",
        "instruction": "imul r9"
      },
      {
        "addr": "1423722c2",
        "instruction": "mov r8, rdx"
      },
      {
        "addr": "1423722c5",
        "instruction": "add r8, rcx"
      },
      {
        "addr": "1423722c8",
        "instruction": "mov rax, r8"
      },
      {
        "addr": "1423722cb",
        "instruction": "shr rax, 3Fh"
      },
      {
        "addr": "1423722cf",
        "instruction": "sar r8, 18h"
      },
      {
        "addr": "1423722d3",
        "instruction": "add r8, rax"
      },
      {
        "addr": "1423722d6",
        "instruction": "imul rax, r8, 16E3600h"
      },
      {
        "addr": "1423722dd",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1423722e0",
        "instruction": "imul rcx, 3B9ACA00h"
      },
      {
        "addr": "1423722e7",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "1423722ea",
        "instruction": "imul r9"
      },
      {
        "addr": "1423722ed",
        "instruction": "imul rax, r8, 3B9ACA00h"
      },
      {
        "addr": "1423722f4",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "1423722f7",
        "instruction": "mov rcx, rdx"
      },
      {
        "addr": "1423722fa",
        "instruction": "shr rcx, 3Fh"
      },
      {
        "addr": "1423722fe",
        "instruction": "sar rdx, 18h"
      },
      {
        "addr": "142372302",
        "instruction": "add rdx, rcx"
      },
      {
        "addr": "142372305",
        "instruction": "add rdx, rax"
      },
      {
        "addr": "142372308",
        "instruction": "jmp short loc_14237234E",
        "refs": [
          {
            "addr": "0x14237234e",
            "name": "loc_14237234E"
          }
        ]
      },
      {
        "addr": "14237230a",
        "instruction": "mov rcx, rax",
        "label": "loc_14237230A"
      },
      {
        "addr": "14237230d",
        "instruction": "or rcx, rsi"
      },
      {
        "addr": "142372310",
        "instruction": "shr rcx, 20h"
      },
      {
        "addr": "142372314",
        "instruction": "jz short loc_14237231D",
        "refs": [
          {
            "addr": "0x14237231d",
            "name": "loc_14237231D"
          }
        ]
      },
      {
        "addr": "142372316",
        "instruction": "cqo"
      },
      {
        "addr": "142372318",
        "instruction": "idiv rsi"
      },
      {
        "addr": "14237231b",
        "instruction": "jmp short loc_142372321",
        "refs": [
          {
            "addr": "0x142372321",
            "name": "loc_142372321"
          }
        ]
      },
      {
        "addr": "14237231d",
        "instruction": "xor edx, edx",
        "label": "loc_14237231D"
      },
      {
        "addr": "14237231f",
        "instruction": "div esi"
      },
      {
        "addr": "142372321",
        "instruction": "imul rcx, rax, 3B9ACA00h",
        "label": "loc_142372321"
      },
      {
        "addr": "142372328",
        "instruction": "imul rax, rdx, 3B9ACA00h"
      },
      {
        "addr": "14237232f",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142372332",
        "instruction": "or rdx, rsi"
      },
      {
        "addr": "142372335",
        "instruction": "shr rdx, 20h"
      },
      {
        "addr": "142372339",
        "instruction": "jz short loc_142372345",
        "refs": [
          {
            "addr": "0x142372345",
            "name": "loc_142372345"
          }
        ]
      },
      {
        "addr": "14237233b",
        "instruction": "cqo"
      },
      {
        "addr": "14237233d",
        "instruction": "idiv rsi"
      },
      {
        "addr": "142372340",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142372343",
        "instruction": "jmp short loc_14237234B",
        "refs": [
          {
            "addr": "0x14237234b",
            "name": "loc_14237234B"
          }
        ]
      },
      {
        "addr": "142372345",
        "instruction": "xor edx, edx",
        "label": "loc_142372345"
      },
      {
        "addr": "142372347",
        "instruction": "div esi"
      },
      {
        "addr": "142372349",
        "instruction": "mov edx, eax"
      },
      {
        "addr": "14237234b",
        "instruction": "add rdx, rcx",
        "label": "loc_14237234B"
      },
      {
        "addr": "14237234e",
        "instruction": "add rdx, r14",
        "label": "loc_14237234E"
      },
      {
        "addr": "142372351",
        "instruction": "mov [rbp+1C0h+var_138], rdx"
      },
      {
        "addr": "142372358",
        "instruction": "mov r12, [rbx+1A8h]"
      },
      {
        "addr": "14237235f",
        "instruction": "mov qword ptr [rbp+1C0h+var_E0], rbx"
      },
      {
        "addr": "142372366",
        "instruction": "lea rsi, [r15+20h]"
      },
      {
        "addr": "14237236a",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14237236d",
        "instruction": "movups xmmword ptr [rbp+1C0h+var_E0+8], xmm0"
      },
      {
        "addr": "142372374",
        "instruction": "movups [rbp+1C0h+var_C8], xmm0"
      },
      {
        "addr": "14237237b",
        "instruction": "mov r13, [r15+30h]"
      },
      {
        "addr": "14237237f",
        "instruction": "cmp qword ptr [r15+38h], 10h"
      },
      {
        "addr": "142372384",
        "instruction": "mov r14, rsi"
      },
      {
        "addr": "142372387",
        "instruction": "jb short loc_14237238D",
        "refs": [
          {
            "addr": "0x14237238d",
            "name": "loc_14237238D"
          }
        ]
      },
      {
        "addr": "142372389",
        "instruction": "mov r14, [r15+20h]"
      },
      {
        "addr": "14237238d",
        "instruction": "test r13, r13",
        "label": "loc_14237238D"
      },
      {
        "addr": "142372390",
        "instruction": "js loc_142372BA3",
        "refs": [
          {
            "addr": "0x142372ba3",
            "name": "loc_142372BA3"
          }
        ]
      },
      {
        "addr": "142372396",
        "instruction": "lea rdi, [rbp+1C0h+var_E0+8]"
      },
      {
        "addr": "14237239d",
        "instruction": "cmp r13, 0Fh"
      },
      {
        "addr": "1423723a1",
        "instruction": "ja short loc_1423723C1",
        "refs": [
          {
            "addr": "0x1423723c1",
            "name": "loc_1423723C1"
          }
        ]
      },
      {
        "addr": "1423723a3",
        "instruction": "mov qword ptr [rbp+1C0h+var_C8], r13"
      },
      {
        "addr": "1423723aa",
        "instruction": "mov qword ptr [rbp+1C0h+var_C8+8], 0Fh"
      },
      {
        "addr": "1423723b5",
        "instruction": "movups xmm0, xmmword ptr [r14]"
      },
      {
        "addr": "1423723b9",
        "instruction": "movups xmmword ptr [rdi], xmm0"
      },
      {
        "addr": "1423723bc",
        "instruction": "jmp loc_142372476",
        "refs": [
          {
            "addr": "0x142372476",
            "name": "loc_142372476"
          }
        ]
      },
      {
        "addr": "1423723c1",
        "instruction": "mov rdx, r13",
        "label": "loc_1423723C1"
      },
      {
        "addr": "1423723c4",
        "instruction": "or rdx, 0Fh"
      },
      {
        "addr": "1423723c8",
        "instruction": "cmp rdx, 17h"
      },
      {
        "addr": "1423723cc",
        "instruction": "mov r15d, 16h"
      },
      {
        "addr": "1423723d2",
        "instruction": "cmovnb r15, rdx"
      },
      {
        "addr": "1423723d6",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1423723dd",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1423723e0",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1423723e4",
        "instruction": "cmp rdx, 0FFFh"
      },
      {
        "addr": "1423723eb",
        "instruction": "jb short loc_142372427",
        "refs": [
          {
            "addr": "0x142372427",
            "name": "loc_142372427"
          }
        ]
      },
      {
        "addr": "1423723ed",
        "instruction": "lea r9, [r15+28h]"
      },
      {
        "addr": "1423723f1",
        "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "1423723f8",
        "instruction": "mov rdx, [rbp+1C0h+var_88]"
      },
      {
        "addr": "1423723ff",
        "instruction": "mov [rbp+1C0h+var_90], rdx"
      },
      {
        "addr": "142372406",
        "instruction": "mov rdx, r9",
        "label": "loc_142372406"
      },
      {
        "addr": "142372409",
        "instruction": "call r8 ; _guard_dispatch_icall_nop",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          }
        ]
      },
      {
        "addr": "14237240c",
        "instruction": "nop"
      },
      {
        "addr": "14237240d",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142372410",
        "instruction": "jz loc_142372B32",
        "refs": [
          {
            "addr": "0x142372b32",
            "name": "loc_142372B32"
          }
        ]
      },
      {
        "addr": "142372416",
        "instruction": "mov rcx, rax",
        "label": "loc_142372416"
      },
      {
        "addr": "142372419",
        "instruction": "add rax, 27h ; '''"
      },
      {
        "addr": "14237241d",
        "instruction": "and rax, 0FFFFFFFFFFFFFFE0h"
      },
      {
        "addr": "142372421",
        "instruction": "mov [rax-8], rcx"
      },
      {
        "addr": "142372425",
        "instruction": "jmp short loc_142372450",
        "refs": [
          {
            "addr": "0x142372450",
            "name": "loc_142372450"
          }
        ]
      },
      {
        "addr": "142372427",
        "instruction": "lea r9, [r15+1]",
        "label": "loc_142372427"
      },
      {
        "addr": "14237242b",
        "instruction": "mov r8, cs:__guard_dispatch_icall_fptr",
        "refs": [
          {
            "addr": "0x150cc7010",
            "name": "__guard_dispatch_icall_fptr"
          }
        ]
      },
      {
        "addr": "142372432",
        "instruction": "mov rdx, [rbp+1C0h+var_88]"
      },
      {
        "addr": "142372439",
        "instruction": "mov [rbp+1C0h+var_90], rdx"
      },
      {
        "addr": "142372440",
        "instruction": "mov rdx, r9"
      },
      {
        "addr": "142372443",
        "instruction": "call r8 ; _guard_dispatch_icall_nop",
        "refs": [
          {
            "addr": "0x1500ca380",
            "name": "_guard_dispatch_icall_nop"
          }
        ]
      },
      {
        "addr": "142372446",
        "instruction": "nop"
      },
      {
        "addr": "142372447",
        "instruction": "test rax, rax",
        "label": "loc_142372447"
      },
      {
        "addr": "14237244a",
        "instruction": "jz loc_142372B56",
        "refs": [
          {
            "addr": "0x142372b56",
            "name": "loc_142372B56"
          }
        ]
      },
      {
        "addr": "142372450",
        "instruction": "mov qword ptr [rbp+1C0h+var_E0+8], rax",
        "label": "loc_142372450"
      },
      {
        "addr": "142372457",
        "instruction": "mov qword ptr [rbp+1C0h+var_C8], r13"
      },
      {
        "addr": "14237245e",
        "instruction": "mov qword ptr [rbp+1C0h+var_C8+8], r15"
      },
      {
        "addr": "142372465",
        "instruction": "inc r13"
      },
      {
        "addr": "142372468",
        "instruction": "mov rcx, rax; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14237246b",
        "instruction": "mov rdx, r14; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14237246e",
        "instruction": "mov r8, r13; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142372471",
        "instruction": "call memcpy",
        "refs": [
          {
            "addr": "0x1500cbf30",
            "name": "memcpy"
          }
        ]
      },
      {
        "addr": "142372476",
        "instruction": "xorps xmm6, xmm6",
        "label": "loc_142372476"
      },
      {
        "addr": "142372479",
        "instruction": "movaps [rbp+1C0h+var_F0], xmm6"
      },
      {
        "addr": "142372480",
        "instruction": "mov rax, [r12]"
      },
      {
        "addr": "142372484",
        "instruction": "mov rax, [rax+48h]"
      },
      {
        "addr": "142372488",
        "instruction": "mov rcx, r12",
        "label": "loc_142372488"
      },
      {
        "addr": "14237248b",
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
        "addr": "142372491",
        "instruction": "nop"
      },
      {
        "addr": "142372492",
        "instruction": "mov qword ptr [rbp+1C0h+var_130], rbx"
      },
      {
        "addr": "142372499",
        "instruction": "movups xmm0, xmmword ptr [rdi]"
      },
      {
        "addr": "14237249c",
        "instruction": "movups xmm1, xmmword ptr [rdi+10h]"
      },
      {
        "addr": "1423724a0",
        "instruction": "movups [rbp+1C0h+var_130+8], xmm0"
      },
      {
        "addr": "1423724a7",
        "instruction": "movups [rbp+1C0h+var_118], xmm1"
      },
      {
        "addr": "1423724ae",
        "instruction": "mov qword ptr [rbp+1C0h+var_C8], 0"
      },
      {
        "addr": "1423724b9",
        "instruction": "mov qword ptr [rbp+1C0h+var_C8+8], 0Fh"
      },
      {
        "addr": "1423724c4",
        "instruction": "mov [rbp+1C0h+var_E0+8], 0"
      },
      {
        "addr": "1423724cb",
        "instruction": "lea rcx, off_150392F40",
        "refs": [
          {
            "addr": "0x150392f40",
            "name": "off_150392F40"
          }
        ]
      },
      {
        "addr": "1423724d2",
        "instruction": "mov [rbp+1C0h+var_1F0], rcx"
      },
      {
        "addr": "1423724d6",
        "instruction": "mov qword ptr [rbp+1C0h+var_1E8], rbx"
      },
      {
        "addr": "1423724da",
        "instruction": "movups xmmword ptr [rbp+1C0h+var_1E8+8], xmm0"
      },
      {
        "addr": "1423724de",
        "instruction": "movups [rbp+1C0h+var_1D0], xmm1"
      },
      {
        "addr": "1423724e2",
        "instruction": "mov qword ptr [rbp+1C0h+var_118], 0"
      },
      {
        "addr": "1423724ed",
        "instruction": "mov qword ptr [rbp+1C0h+var_118+8], 0Fh"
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
        "name": "var_218",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x98",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0xa8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1F0",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1E8",
        "offset": "0xc0",
        "size": "0x18",
        "type": "_BYTE[24]"
      },
      {
        "name": "var_1D0",
        "offset": "0xd8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_1B0",
        "offset": "0xf8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x100",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x108",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_198",
        "offset": "0x110",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_190",
        "offset": "0x118",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_180",
        "offset": "0x128",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_170",
        "offset": "0x138",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_168",
        "offset": "0x140",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_160",
        "offset": "0x148",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_158",
        "offset": "0x150",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_150",
        "offset": "0x158",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_140",
        "offset": "0x168",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_138",
        "offset": "0x170",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_130",
        "offset": "0x178",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x188",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_118",
        "offset": "0x190",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_100",
        "offset": "0x1a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_F0",
        "offset": "0x1b8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x1c8",
        "size": "0x18",
        "type": "_BYTE[24]"
      },
      {
        "name": "var_C8",
        "offset": "0x1e0",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x1f8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_98",
        "offset": "0x210",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x218",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x220",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x228",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_68",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x248",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_50",
        "offset": "0x258",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x2a8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "_OWORD *",
    "arguments": [
      {
        "name": "arg0",
        "type": "__int64"
      },
      {
        "name": "arg1",
        "type": "_OWORD *"
      },
      {
        "name": "arg2",
        "type": "_QWORD *"
      },
      {
        "name": "arg3",
        "type": "__int128 *"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 986,
  "cursor": {
    "next": 240
  }
}
```
