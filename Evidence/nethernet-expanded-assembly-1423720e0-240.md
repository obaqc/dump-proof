# NetherNet assembly 0x1423720E0 offset 240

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
        "addr": "1423724f8",
        "instruction": "mov byte ptr [rbp+1C0h+var_130+8], 0"
      },
      {
        "addr": "1423724ff",
        "instruction": "movaps xmm0, [rbp+1C0h+var_F0]"
      },
      {
        "addr": "142372506",
        "instruction": "movaps [rbp+1C0h+var_100], xmm0"
      },
      {
        "addr": "14237250d",
        "instruction": "movaps [rbp+1C0h+var_F0], xmm6"
      },
      {
        "addr": "142372514",
        "instruction": "lea rcx, [rbp+1C0h+var_1F0]",
        "label": "loc_142372514"
      },
      {
        "addr": "142372518",
        "instruction": "mov [rsp+240h+var_218], rcx"
      },
      {
        "addr": "14237251d",
        "instruction": "mov byte ptr [rsp+240h+Reserved], al"
      },
      {
        "addr": "142372521",
        "instruction": "lea rcx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "142372528",
        "instruction": "lea r8, [rbp+1C0h+var_170]"
      },
      {
        "addr": "14237252c",
        "instruction": "lea r9, [rbp+1C0h+var_100]"
      },
      {
        "addr": "142372533",
        "instruction": "mov rdx, r12"
      },
      {
        "addr": "142372536",
        "instruction": "call sub_140A3B000",
        "refs": [
          {
            "addr": "0x140a3b000",
            "name": "sub_140A3B000"
          }
        ]
      },
      {
        "addr": "14237253b",
        "instruction": "nop"
      },
      {
        "addr": "14237253c",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14237253f",
        "instruction": "movaps [rbp+1C0h+var_B0], xmm0"
      },
      {
        "addr": "142372546",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "14237254d",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142372550",
        "instruction": "jz short loc_14237255F",
        "refs": [
          {
            "addr": "0x14237255f",
            "name": "loc_14237255F"
          }
        ]
      },
      {
        "addr": "142372552",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "142372556",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "14237255d",
        "instruction": "jmp short loc_142372561",
        "refs": [
          {
            "addr": "0x142372561",
            "name": "loc_142372561"
          }
        ]
      },
      {
        "addr": "14237255f",
        "instruction": "xor eax, eax",
        "label": "loc_14237255F"
      },
      {
        "addr": "142372561",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_80]",
        "label": "loc_142372561"
      },
      {
        "addr": "142372568",
        "instruction": "mov qword ptr [rbp+1C0h+var_B0], rcx"
      },
      {
        "addr": "14237256f",
        "instruction": "mov qword ptr [rbp+1C0h+var_B0+8], rax"
      },
      {
        "addr": "142372576",
        "instruction": "lea rdx, [rbp+1C0h+var_B0]",
        "label": "loc_142372576"
      },
      {
        "addr": "14237257d",
        "instruction": "mov rcx, r12"
      },
      {
        "addr": "142372580",
        "instruction": "call sub_14110A7C0",
        "refs": [
          {
            "addr": "0x14110a7c0",
            "name": "sub_14110A7C0"
          }
        ]
      },
      {
        "addr": "142372585",
        "instruction": "nop"
      },
      {
        "addr": "142372586",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_80]",
        "label": "loc_142372586"
      },
      {
        "addr": "14237258d",
        "instruction": "mov rdi, qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "142372594",
        "instruction": "lea r15, [rax+90h]"
      },
      {
        "addr": "14237259b",
        "instruction": "test rax, rax"
      },
      {
        "addr": "14237259e",
        "instruction": "cmovz r15, rax"
      },
      {
        "addr": "1423725a2",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_118+8]"
      },
      {
        "addr": "1423725a9",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "1423725ad",
        "instruction": "mov r12, [rbp+1C0h+var_88]"
      },
      {
        "addr": "1423725b4",
        "instruction": "jb short loc_1423725EE",
        "refs": [
          {
            "addr": "0x1423725ee",
            "name": "loc_1423725EE"
          }
        ]
      },
      {
        "addr": "1423725b6",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_130+8]"
      },
      {
        "addr": "1423725bd",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "1423725c1",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1423725c8",
        "instruction": "jb short loc_1423725E9",
        "refs": [
          {
            "addr": "0x1423725e9",
            "name": "loc_1423725E9"
          }
        ]
      },
      {
        "addr": "1423725ca",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "1423725ce",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1423725d2",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "1423725d5",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1423725d9",
        "instruction": "jnb loc_142372BB7",
        "refs": [
          {
            "addr": "0x142372bb7",
            "name": "loc_142372BB7"
          }
        ]
      },
      {
        "addr": "1423725df",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "1423725e3",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1423725e6",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1423725e9",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1423725E9",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1423725ee",
        "instruction": "mov r14, qword ptr [rbp+1C0h+var_F0+8]",
        "label": "loc_1423725EE"
      },
      {
        "addr": "1423725f5",
        "instruction": "test r14, r14"
      },
      {
        "addr": "1423725f8",
        "instruction": "jz short loc_142372627",
        "refs": [
          {
            "addr": "0x142372627",
            "name": "loc_142372627"
          }
        ]
      },
      {
        "addr": "1423725fa",
        "instruction": "lock dec dword ptr [r14+8]"
      },
      {
        "addr": "1423725ff",
        "instruction": "jnz short loc_142372627",
        "refs": [
          {
            "addr": "0x142372627",
            "name": "loc_142372627"
          }
        ]
      },
      {
        "addr": "142372601",
        "instruction": "mov rax, [r14]"
      },
      {
        "addr": "142372604",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142372607",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "14237260a",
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
        "addr": "142372610",
        "instruction": "lock dec dword ptr [r14+0Ch]"
      },
      {
        "addr": "142372615",
        "instruction": "jnz short loc_142372627",
        "refs": [
          {
            "addr": "0x142372627",
            "name": "loc_142372627"
          }
        ]
      },
      {
        "addr": "142372617",
        "instruction": "mov rax, [r14]"
      },
      {
        "addr": "14237261a",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14237261e",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "142372621",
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
        "addr": "142372627",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_C8+8]",
        "label": "loc_142372627"
      },
      {
        "addr": "14237262e",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142372632",
        "instruction": "jb short loc_14237266C",
        "refs": [
          {
            "addr": "0x14237266c",
            "name": "loc_14237266C"
          }
        ]
      },
      {
        "addr": "142372634",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_E0+8]"
      },
      {
        "addr": "14237263b",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "14237263f",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "142372646",
        "instruction": "jb short loc_142372667",
        "refs": [
          {
            "addr": "0x142372667",
            "name": "loc_142372667"
          }
        ]
      },
      {
        "addr": "142372648",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "14237264c",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "142372650",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "142372653",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "142372657",
        "instruction": "jnb loc_142372BB7",
        "refs": [
          {
            "addr": "0x142372bb7",
            "name": "loc_142372BB7"
          }
        ]
      },
      {
        "addr": "14237265d",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "142372661",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142372664",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "142372667",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142372667",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14237266c",
        "instruction": "lea rcx, [rbx+0E8h]",
        "label": "loc_14237266C"
      },
      {
        "addr": "142372673",
        "instruction": "mov [rbp+1C0h+var_1F0], r12"
      },
      {
        "addr": "142372677",
        "instruction": "mov qword ptr [rbp+1C0h+var_1E8], r15"
      },
      {
        "addr": "14237267b",
        "instruction": "mov qword ptr [rbp+1C0h+var_1E8+8], rdi"
      },
      {
        "addr": "14237267f",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "142372682",
        "instruction": "movaps [rbp+1C0h+var_190], xmm0"
      },
      {
        "addr": "142372686",
        "instruction": "lea rdx, [rbp+1C0h+var_130]",
        "label": "loc_142372686"
      },
      {
        "addr": "14237268d",
        "instruction": "lea r15, [rbp+1C0h+var_1F0]"
      },
      {
        "addr": "142372691",
        "instruction": "mov r8, rsi"
      },
      {
        "addr": "142372694",
        "instruction": "mov r9, r15"
      },
      {
        "addr": "142372697",
        "instruction": "call sub_14236B7B0",
        "refs": [
          {
            "addr": "0x14236b7b0",
            "name": "sub_14236B7B0"
          }
        ]
      },
      {
        "addr": "14237269c",
        "instruction": "nop"
      },
      {
        "addr": "14237269d",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_1E8+8]",
        "label": "loc_14237269D"
      },
      {
        "addr": "1423726a1",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "1423726a4",
        "instruction": "lea rdi, aJsonrpcResulta_1; \"JsonRpc::ResultAsync<ResultType> __cdec\"...",
        "refs": [
          {
            "addr": "0x15098df64",
            "name": "aJsonrpcResulta_1",
            "string": "JsonRpc::ResultAsync<ResultType> __cdecl JsonRpc::JsonRpcProvider::_registerAsyncResponseHandler(const Message &, JsonRpc::AsyncSendResult &&) [Message = JsonRpc::JsonWebRtcMessage, ResultType = Json::Value]"
          }
        ]
      },
      {
        "addr": "1423726ab",
        "instruction": "jz short loc_1423726D8",
        "refs": [
          {
            "addr": "0x1423726d8",
            "name": "loc_1423726D8"
          }
        ]
      },
      {
        "addr": "1423726ad",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "1423726b1",
        "instruction": "jnz short loc_1423726D8",
        "refs": [
          {
            "addr": "0x1423726d8",
            "name": "loc_1423726D8"
          }
        ]
      },
      {
        "addr": "1423726b3",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1423726b6",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "1423726b9",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1423726bc",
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
        "addr": "1423726c2",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "1423726c6",
        "instruction": "jnz short loc_1423726D8",
        "refs": [
          {
            "addr": "0x1423726d8",
            "name": "loc_1423726D8"
          }
        ]
      },
      {
        "addr": "1423726c8",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "1423726cb",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1423726cf",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "1423726d2",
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
        "addr": "1423726d8",
        "instruction": "mov rcx, [rbp+1C0h+var_1F0]",
        "label": "loc_1423726D8"
      },
      {
        "addr": "1423726dc",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1423726df",
        "instruction": "lea r14, [rbx+98h]"
      },
      {
        "addr": "1423726e6",
        "instruction": "jz short loc_1423726F9",
        "refs": [
          {
            "addr": "0x1423726f9",
            "name": "loc_1423726F9"
          }
        ]
      },
      {
        "addr": "1423726e8",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1423726eb",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "1423726ee",
        "instruction": "mov edx, 1"
      },
      {
        "addr": "1423726f3",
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
        "addr": "1423726f9",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_190+8]",
        "label": "loc_1423726F9"
      },
      {
        "addr": "1423726fd",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142372700",
        "instruction": "jz short loc_14237272D",
        "refs": [
          {
            "addr": "0x14237272d",
            "name": "loc_14237272D"
          }
        ]
      },
      {
        "addr": "142372702",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142372706",
        "instruction": "jnz short loc_14237272D",
        "refs": [
          {
            "addr": "0x14237272d",
            "name": "loc_14237272D"
          }
        ]
      },
      {
        "addr": "142372708",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "14237270b",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14237270e",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372711",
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
        "addr": "142372717",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "14237271b",
        "instruction": "jnz short loc_14237272D",
        "refs": [
          {
            "addr": "0x14237272d",
            "name": "loc_14237272D"
          }
        ]
      },
      {
        "addr": "14237271d",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372720",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142372724",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372727",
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
        "addr": "14237272d",
        "instruction": "mov rcx, r14; _Mtx_t",
        "label": "loc_14237272D",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142372730",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142372735",
        "instruction": "mov rsi, [rbx+1A8h]"
      },
      {
        "addr": "14237273c",
        "instruction": "mov [rbp+1C0h+var_170], rdi"
      },
      {
        "addr": "142372740",
        "instruction": "mov [rbp+1C0h+var_168], 0CFh"
      },
      {
        "addr": "142372748",
        "instruction": "lea rbx, aDAWork1SSrcEng_0; \"D:\\\\a\\\\_work\\\\1\\\\s\\\\src\\\\engine\\\\JsonRp\"...",
        "refs": [
          {
            "addr": "0x1508a3ccb",
            "name": "aDAWork1SSrcEng_0",
            "string": "D:\\a\\_work\\1\\s\\src\\engine\\JsonRpc\\include\\JsonRpc/JsonRpcProvider.h"
          }
        ]
      },
      {
        "addr": "14237274f",
        "instruction": "mov [rbp+1C0h+var_160], rbx"
      },
      {
        "addr": "142372753",
        "instruction": "mov [rbp+1C0h+var_158], 43h ; 'C'"
      },
      {
        "addr": "14237275b",
        "instruction": "movaps xmm0, cs:xmmword_150390D20",
        "refs": [
          {
            "addr": "0x150390d20",
            "name": "xmmword_150390D20"
          }
        ]
      },
      {
        "addr": "142372762",
        "instruction": "movups [rbp+1C0h+var_150], xmm0"
      },
      {
        "addr": "142372766",
        "instruction": "mov [rbp+1C0h+var_140], 0"
      },
      {
        "addr": "14237276d",
        "instruction": "mov [rbp+1C0h+var_138], 0"
      },
      {
        "addr": "142372778",
        "instruction": "mov rax, [rbp+1C0h+var_1B0]"
      },
      {
        "addr": "14237277c",
        "instruction": "movups xmm0, xmmword ptr [rax]"
      },
      {
        "addr": "14237277f",
        "instruction": "movups xmmword ptr [rax], xmm6"
      },
      {
        "addr": "142372782",
        "instruction": "mov qword ptr [rbp+1C0h+var_1E8], 0"
      },
      {
        "addr": "14237278a",
        "instruction": "lea rax, off_150392F58",
        "refs": [
          {
            "addr": "0x150392f58",
            "name": "off_150392F58"
          }
        ]
      },
      {
        "addr": "142372791",
        "instruction": "mov [rbp+1C0h+var_1F0], rax"
      },
      {
        "addr": "142372795",
        "instruction": "movaps [rbp+1C0h+var_80], xmm0"
      },
      {
        "addr": "14237279c",
        "instruction": "movaps [rbp+1C0h+var_B0], xmm6"
      },
      {
        "addr": "1423727a3",
        "instruction": "mov [rsp+240h+var_218], r15",
        "label": "loc_1423727A3"
      },
      {
        "addr": "1423727a8",
        "instruction": "mov byte ptr [rsp+240h+Reserved], 1"
      },
      {
        "addr": "1423727ad",
        "instruction": "lea rcx, [rbp+1C0h+var_E0]"
      },
      {
        "addr": "1423727b4",
        "instruction": "lea r8, [rbp+1C0h+var_170]"
      },
      {
        "addr": "1423727b8",
        "instruction": "lea r9, [rbp+1C0h+var_80]"
      },
      {
        "addr": "1423727bf",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "1423727c2",
        "instruction": "call sub_142367BB0",
        "refs": [
          {
            "addr": "0x142367bb0",
            "name": "sub_142367BB0"
          }
        ]
      },
      {
        "addr": "1423727c7",
        "instruction": "nop"
      },
      {
        "addr": "1423727c8",
        "instruction": "movaps [rbp+1C0h+var_100], xmm6"
      },
      {
        "addr": "1423727cf",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_E0+8]"
      },
      {
        "addr": "1423727d6",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1423727d9",
        "instruction": "jz short loc_1423727E8",
        "refs": [
          {
            "addr": "0x1423727e8",
            "name": "loc_1423727E8"
          }
        ]
      },
      {
        "addr": "1423727db",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "1423727df",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_E0+8]"
      },
      {
        "addr": "1423727e6",
        "instruction": "jmp short loc_1423727EA",
        "refs": [
          {
            "addr": "0x1423727ea",
            "name": "loc_1423727EA"
          }
        ]
      },
      {
        "addr": "1423727e8",
        "instruction": "xor eax, eax",
        "label": "loc_1423727E8"
      },
      {
        "addr": "1423727ea",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_E0]",
        "label": "loc_1423727EA"
      },
      {
        "addr": "1423727f1",
        "instruction": "mov qword ptr [rbp+1C0h+var_100], rcx"
      },
      {
        "addr": "1423727f8",
        "instruction": "mov qword ptr [rbp+1C0h+var_100+8], rax"
      },
      {
        "addr": "1423727ff",
        "instruction": "lea rdx, [rbp+1C0h+var_100]",
        "label": "loc_1423727FF"
      },
      {
        "addr": "142372806",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372809",
        "instruction": "call sub_14110A7C0",
        "refs": [
          {
            "addr": "0x14110a7c0",
            "name": "sub_14110A7C0"
          }
        ]
      },
      {
        "addr": "14237280e",
        "instruction": "nop"
      },
      {
        "addr": "14237280f",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_E0]",
        "label": "loc_14237280F"
      },
      {
        "addr": "142372816",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_E0+8]"
      },
      {
        "addr": "14237281d",
        "instruction": "lea rdx, [rax+90h]"
      },
      {
        "addr": "142372824",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142372827",
        "instruction": "cmovz rdx, rax"
      },
      {
        "addr": "14237282b",
        "instruction": "mov qword ptr [rbp+1C0h+var_130], rdx"
      },
      {
        "addr": "142372832",
        "instruction": "mov qword ptr [rbp+1C0h+var_130+8], rcx"
      },
      {
        "addr": "142372839",
        "instruction": "mov [rbp+1C0h+var_120], rsi"
      },
      {
        "addr": "142372840",
        "instruction": "mov rsi, qword ptr [rbp+1C0h+var_B0+8]"
      },
      {
        "addr": "142372847",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "14237284a",
        "instruction": "jz short loc_142372877",
        "refs": [
          {
            "addr": "0x142372877",
            "name": "loc_142372877"
          }
        ]
      },
      {
        "addr": "14237284c",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142372850",
        "instruction": "jnz short loc_142372877",
        "refs": [
          {
            "addr": "0x142372877",
            "name": "loc_142372877"
          }
        ]
      },
      {
        "addr": "142372852",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142372855",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "142372858",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "14237285b",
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
        "addr": "142372861",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "142372865",
        "instruction": "jnz short loc_142372877",
        "refs": [
          {
            "addr": "0x142372877",
            "name": "loc_142372877"
          }
        ]
      },
      {
        "addr": "142372867",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "14237286a",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "14237286e",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142372871",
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
        "addr": "142372877",
        "instruction": "movaps xmm0, [rbp+1C0h+var_180]",
        "label": "loc_142372877"
      },
      {
        "addr": "14237287b",
        "instruction": "movaps [rbp+1C0h+var_180], xmm6"
      },
      {
        "addr": "14237287f",
        "instruction": "mov [rbp+1C0h+var_170], rdi"
      },
      {
        "addr": "142372883",
        "instruction": "mov [rbp+1C0h+var_168], 0CFh"
      },
      {
        "addr": "14237288b",
        "instruction": "mov [rbp+1C0h+var_160], rbx"
      },
      {
        "addr": "14237288f",
        "instruction": "mov [rbp+1C0h+var_158], 43h ; 'C'"
      },
      {
        "addr": "142372897",
        "instruction": "movaps xmm1, cs:xmmword_150390D30",
        "refs": [
          {
            "addr": "0x150390d30",
            "name": "xmmword_150390D30"
          }
        ]
      },
      {
        "addr": "14237289e",
        "instruction": "movups [rbp+1C0h+var_150], xmm1"
      },
      {
        "addr": "1423728a2",
        "instruction": "mov [rbp+1C0h+var_140], 0"
      },
      {
        "addr": "1423728a9",
        "instruction": "mov [rbp+1C0h+var_138], 0"
      },
      {
        "addr": "1423728b4",
        "instruction": "mov rsi, [rbp+1C0h+var_120]"
      },
      {
        "addr": "1423728bb",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_130]"
      },
      {
        "addr": "1423728c2",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_130+8]"
      },
      {
        "addr": "1423728c9",
        "instruction": "movaps [rbp+1C0h+var_130], xmm6"
      },
      {
        "addr": "1423728d0",
        "instruction": "movaps [rbp+1C0h+var_200], xmm6"
      },
      {
        "addr": "1423728d4",
        "instruction": "lea rdx, off_150393020",
        "refs": [
          {
            "addr": "0x150393020",
            "name": "off_150393020"
          }
        ]
      },
      {
        "addr": "1423728db",
        "instruction": "mov [rbp+1C0h+var_1F0], rdx"
      },
      {
        "addr": "1423728df",
        "instruction": "movups xmmword ptr [rbp+1C0h+var_1E8], xmm0"
      },
      {
        "addr": "1423728e3",
        "instruction": "movaps xmmword ptr [rbp+1C0h+var_E0], xmm6"
      },
      {
        "addr": "1423728ea",
        "instruction": "mov qword ptr [rbp+1C0h+var_100], rax"
      },
      {
        "addr": "1423728f1",
        "instruction": "mov qword ptr [rbp+1C0h+var_100+8], rcx"
      },
      {
        "addr": "1423728f8",
        "instruction": "movaps [rbp+1C0h+var_210], xmm6"
      },
      {
        "addr": "1423728fc",
        "instruction": "mov [rsp+240h+var_218], r15",
        "label": "loc_1423728FC"
      },
      {
        "addr": "142372901",
        "instruction": "mov byte ptr [rsp+240h+Reserved], 1"
      },
      {
        "addr": "142372906",
        "instruction": "lea rcx, [rbp+1C0h+var_80]"
      },
      {
        "addr": "14237290d",
        "instruction": "lea r8, [rbp+1C0h+var_170]"
      },
      {
        "addr": "142372911",
        "instruction": "lea r9, [rbp+1C0h+var_100]"
      },
      {
        "addr": "142372918",
        "instruction": "mov rdx, rsi"
      },
      {
        "addr": "14237291b",
        "instruction": "call sub_142374C00",
        "refs": [
          {
            "addr": "0x142374c00",
            "name": "sub_142374C00"
          }
        ]
      },
      {
        "addr": "142372920",
        "instruction": "nop"
      },
      {
        "addr": "142372921",
        "instruction": "movaps [rbp+1C0h+var_B0], xmm6"
      },
      {
        "addr": "142372928",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "14237292f",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142372932",
        "instruction": "mov rdi, [rbp+1C0h+var_1A8]"
      },
      {
        "addr": "142372936",
        "instruction": "jz short loc_142372945",
        "refs": [
          {
            "addr": "0x142372945",
            "name": "loc_142372945"
          }
        ]
      },
      {
        "addr": "142372938",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "14237293c",
        "instruction": "mov rax, qword ptr [rbp+1C0h+var_80+8]"
      },
      {
        "addr": "142372943",
        "instruction": "jmp short loc_142372947",
        "refs": [
          {
            "addr": "0x142372947",
            "name": "loc_142372947"
          }
        ]
      },
      {
        "addr": "142372945",
        "instruction": "xor eax, eax",
        "label": "loc_142372945"
      },
      {
        "addr": "142372947",
        "instruction": "mov rcx, qword ptr [rbp+1C0h+var_80]",
        "label": "loc_142372947"
      },
      {
        "addr": "14237294e",
        "instruction": "mov qword ptr [rbp+1C0h+var_B0], rcx"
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
    "next": 480
  }
}
```
