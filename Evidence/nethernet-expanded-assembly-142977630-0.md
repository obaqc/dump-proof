# NetherNet assembly 0x142977630 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x142977630",
  "asm": {
    "name": "sub_142977630",
    "start_ea": "0x142977630",
    "segment": ".text",
    "lines": [
      {
        "addr": "142977630",
        "instruction": "push rbp",
        "label": "sub_142977630"
      },
      {
        "addr": "142977631",
        "instruction": "push r15"
      },
      {
        "addr": "142977633",
        "instruction": "push r14"
      },
      {
        "addr": "142977635",
        "instruction": "push r13"
      },
      {
        "addr": "142977637",
        "instruction": "push r12"
      },
      {
        "addr": "142977639",
        "instruction": "push rsi"
      },
      {
        "addr": "14297763a",
        "instruction": "push rdi"
      },
      {
        "addr": "14297763b",
        "instruction": "push rbx"
      },
      {
        "addr": "14297763c",
        "instruction": "sub rsp, 78h"
      },
      {
        "addr": "142977640",
        "instruction": "lea rbp, [rsp+70h]"
      },
      {
        "addr": "142977645",
        "instruction": "mov [rbp+40h+var_40], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14297764d",
        "instruction": "mov rbx, r9"
      },
      {
        "addr": "142977650",
        "instruction": "mov rsi, r8"
      },
      {
        "addr": "142977653",
        "instruction": "mov rdi, rdx"
      },
      {
        "addr": "142977656",
        "instruction": "mov r14, rcx"
      },
      {
        "addr": "142977659",
        "instruction": "lea r12, [rcx+50h]"
      },
      {
        "addr": "14297765d",
        "instruction": "mov rcx, r12; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977660",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "142977665",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142977667",
        "instruction": "jnz loc_1429778E1",
        "refs": [
          {
            "addr": "0x1429778e1",
            "name": "loc_1429778E1"
          }
        ]
      },
      {
        "addr": "14297766d",
        "instruction": "cmp dword ptr [r14+9Ch], 7FFFFFFFh"
      },
      {
        "addr": "142977678",
        "instruction": "jz loc_1429778EB",
        "refs": [
          {
            "addr": "0x1429778eb",
            "name": "loc_1429778EB"
          }
        ]
      },
      {
        "addr": "14297767e",
        "instruction": "mov r14, [r14+40h]"
      },
      {
        "addr": "142977682",
        "instruction": "mov rax, [rdi+10h]"
      },
      {
        "addr": "142977686",
        "instruction": "mov [rbp+40h+var_70], rax"
      },
      {
        "addr": "14297768a",
        "instruction": "movups xmm0, xmmword ptr [rdi]"
      },
      {
        "addr": "14297768d",
        "instruction": "movaps [rbp+40h+var_80], xmm0"
      },
      {
        "addr": "142977691",
        "instruction": "lea rdi, [r14+30h]"
      },
      {
        "addr": "142977695",
        "instruction": "mov rcx, rdi; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977698",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "14297769d",
        "instruction": "test eax, eax"
      },
      {
        "addr": "14297769f",
        "instruction": "jnz loc_142977901",
        "refs": [
          {
            "addr": "0x142977901",
            "name": "loc_142977901"
          }
        ]
      },
      {
        "addr": "1429776a5",
        "instruction": "cmp dword ptr [r14+7Ch], 7FFFFFFFh"
      },
      {
        "addr": "1429776ad",
        "instruction": "jz loc_142977910",
        "refs": [
          {
            "addr": "0x142977910",
            "name": "loc_142977910"
          }
        ]
      },
      {
        "addr": "1429776b3",
        "instruction": "lea rcx, [r14+80h]"
      },
      {
        "addr": "1429776ba",
        "instruction": "lea rdx, [rbp+40h+var_80]"
      },
      {
        "addr": "1429776be",
        "instruction": "call sub_1429A8F20",
        "refs": [
          {
            "addr": "0x1429a8f20",
            "name": "sub_1429A8F20"
          }
        ]
      },
      {
        "addr": "1429776c3",
        "instruction": "cmp rax, [r14+80h]"
      },
      {
        "addr": "1429776ca",
        "instruction": "jz short loc_142977710",
        "refs": [
          {
            "addr": "0x142977710",
            "name": "loc_142977710"
          }
        ]
      },
      {
        "addr": "1429776cc",
        "instruction": "mov rcx, [rax+38h]"
      },
      {
        "addr": "1429776d0",
        "instruction": "mov rax, [rax+40h]"
      },
      {
        "addr": "1429776d4",
        "instruction": "cmp rcx, rax"
      },
      {
        "addr": "1429776d7",
        "instruction": "jz short loc_142977710",
        "refs": [
          {
            "addr": "0x142977710",
            "name": "loc_142977710"
          }
        ]
      },
      {
        "addr": "1429776d9",
        "instruction": "mov [rbp+40h+var_58], rdi"
      },
      {
        "addr": "1429776dd",
        "instruction": "mov r15, [rbp+40h+arg_28]"
      },
      {
        "addr": "1429776e1",
        "instruction": "mov edi, dword ptr [rbp+40h+Size]"
      },
      {
        "addr": "1429776e4",
        "instruction": "nop word ptr [rax+rax+00000000h]"
      },
      {
        "addr": "1429776f0",
        "instruction": "mov r13, [rcx]",
        "label": "loc_1429776F0"
      },
      {
        "addr": "1429776f3",
        "instruction": "mov rdx, [r13+60h]"
      },
      {
        "addr": "1429776f7",
        "instruction": "cmp [rdx+80h], rsi"
      },
      {
        "addr": "1429776fe",
        "instruction": "jz short loc_142977717",
        "refs": [
          {
            "addr": "0x142977717",
            "name": "loc_142977717"
          }
        ]
      },
      {
        "addr": "142977700",
        "instruction": "add rcx, 8"
      },
      {
        "addr": "142977704",
        "instruction": "cmp rcx, rax"
      },
      {
        "addr": "142977707",
        "instruction": "jnz short loc_1429776F0",
        "refs": [
          {
            "addr": "0x1429776f0",
            "name": "loc_1429776F0"
          }
        ]
      },
      {
        "addr": "142977709",
        "instruction": "xor esi, esi"
      },
      {
        "addr": "14297770b",
        "instruction": "jmp loc_1429778A5",
        "refs": [
          {
            "addr": "0x1429778a5",
            "name": "loc_1429778A5"
          }
        ]
      },
      {
        "addr": "142977710",
        "instruction": "xor esi, esi",
        "label": "loc_142977710"
      },
      {
        "addr": "142977712",
        "instruction": "jmp loc_1429778A9",
        "refs": [
          {
            "addr": "0x1429778a9",
            "name": "loc_1429778A9"
          }
        ]
      },
      {
        "addr": "142977717",
        "instruction": "lea r14, [r13+148h]",
        "label": "loc_142977717"
      },
      {
        "addr": "14297771e",
        "instruction": "mov rcx, r14; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142977721",
        "instruction": "call _Mtx_lock",
        "refs": [
          {
            "addr": "0x1500caa80",
            "name": "_Mtx_lock"
          }
        ]
      },
      {
        "addr": "142977726",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142977728",
        "instruction": "mov [rbp+40h+var_50], r12"
      },
      {
        "addr": "14297772c",
        "instruction": "jnz loc_142977927",
        "refs": [
          {
            "addr": "0x142977927",
            "name": "loc_142977927"
          }
        ]
      },
      {
        "addr": "142977732",
        "instruction": "cmp dword ptr [r13+194h], 7FFFFFFFh"
      },
      {
        "addr": "14297773d",
        "instruction": "jz loc_142977932",
        "refs": [
          {
            "addr": "0x142977932",
            "name": "loc_142977932"
          }
        ]
      },
      {
        "addr": "142977743",
        "instruction": "mov r12, [r13+1B8h]"
      },
      {
        "addr": "14297774a",
        "instruction": "test r12, r12"
      },
      {
        "addr": "14297774d",
        "instruction": "setnz sil"
      },
      {
        "addr": "142977751",
        "instruction": "jz loc_142977838",
        "refs": [
          {
            "addr": "0x142977838",
            "name": "loc_142977838"
          }
        ]
      },
      {
        "addr": "142977757",
        "instruction": "mov [rbp+40h+var_60], r14"
      },
      {
        "addr": "14297775b",
        "instruction": "mov eax, edi"
      },
      {
        "addr": "14297775d",
        "instruction": "mov rcx, [r13+1A8h]"
      },
      {
        "addr": "142977764",
        "instruction": "dec rcx"
      },
      {
        "addr": "142977767",
        "instruction": "and rcx, [r13+1B0h]"
      },
      {
        "addr": "14297776e",
        "instruction": "mov rdx, [r13+1A0h]"
      },
      {
        "addr": "142977775",
        "instruction": "mov r14, [rdx+rcx*8]"
      },
      {
        "addr": "142977779",
        "instruction": "mov rdx, [r14]; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14297777c",
        "instruction": "mov rdi, [r14+8]"
      },
      {
        "addr": "142977780",
        "instruction": "sub rdi, rdx"
      },
      {
        "addr": "142977783",
        "instruction": "cmp rdi, rax"
      },
      {
        "addr": "142977786",
        "instruction": "cmovnb rdi, rax"
      },
      {
        "addr": "14297778a",
        "instruction": "mov rcx, rbx; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14297778d",
        "instruction": "mov r8, rdi; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142977790",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "142977795",
        "instruction": "mov rcx, [r14]; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142977798",
        "instruction": "mov r8, [r14+8]"
      },
      {
        "addr": "14297779c",
        "instruction": "mov rax, r8"
      },
      {
        "addr": "14297779f",
        "instruction": "sub rax, rcx"
      },
      {
        "addr": "1429777a2",
        "instruction": "cmp rdi, rax"
      },
      {
        "addr": "1429777a5",
        "instruction": "jnz loc_14297783A",
        "refs": [
          {
            "addr": "0x14297783a",
            "name": "loc_14297783A"
          }
        ]
      },
      {
        "addr": "1429777ab",
        "instruction": "mov rax, [r13+1B0h]"
      },
      {
        "addr": "1429777b2",
        "instruction": "mov rcx, [r13+1A0h]"
      },
      {
        "addr": "1429777b9",
        "instruction": "mov rdx, [r13+1A8h]"
      },
      {
        "addr": "1429777c0",
        "instruction": "dec rdx"
      },
      {
        "addr": "1429777c3",
        "instruction": "and rdx, rax"
      },
      {
        "addr": "1429777c6",
        "instruction": "mov rbx, [rcx+rdx*8]"
      },
      {
        "addr": "1429777ca",
        "instruction": "mov rcx, [rbx]"
      },
      {
        "addr": "1429777cd",
        "instruction": "test rcx, rcx"
      },
      {
        "addr": "1429777d0",
        "instruction": "lea r14, [r13+148h]"
      },
      {
        "addr": "1429777d7",
        "instruction": "jz short loc_14297781F",
        "refs": [
          {
            "addr": "0x14297781f",
            "name": "loc_14297781F"
          }
        ]
      },
      {
        "addr": "1429777d9",
        "instruction": "mov rdx, [rbx+10h]"
      },
      {
        "addr": "1429777dd",
        "instruction": "sub rdx, rcx"
      },
      {
        "addr": "1429777e0",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429777e7",
        "instruction": "jb short loc_142977805",
        "refs": [
          {
            "addr": "0x142977805",
            "name": "loc_142977805"
          }
        ]
      },
      {
        "addr": "1429777e9",
        "instruction": "mov rax, [rcx-8]"
      },
      {
        "addr": "1429777ed",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429777f1",
        "instruction": "sub rcx, rax"
      },
      {
        "addr": "1429777f4",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429777f8",
        "instruction": "jnb loc_142977948",
        "refs": [
          {
            "addr": "0x142977948",
            "name": "loc_142977948"
          }
        ]
      },
      {
        "addr": "1429777fe",
        "instruction": "add rdx, 27h ; '''"
      },
      {
        "addr": "142977802",
        "instruction": "mov rcx, rax"
      },
      {
        "addr": "142977805",
        "instruction": "call sub_1500BAE10",
        "label": "loc_142977805",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "14297780a",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14297780d",
        "instruction": "movups xmmword ptr [rbx], xmm0"
      },
      {
        "addr": "142977810",
        "instruction": "mov qword ptr [rbx+10h], 0"
      },
      {
        "addr": "142977818",
        "instruction": "mov rax, [r13+1B0h]"
      },
      {
        "addr": "14297781f",
        "instruction": "inc rax",
        "label": "loc_14297781F"
      },
      {
        "addr": "142977822",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "142977824",
        "instruction": "dec qword ptr [r13+1B8h]"
      },
      {
        "addr": "14297782b",
        "instruction": "cmovnz rcx, rax"
      },
      {
        "addr": "14297782f",
        "instruction": "mov [r13+1B0h], rcx"
      },
      {
        "addr": "142977836",
        "instruction": "jmp short loc_142977889",
        "refs": [
          {
            "addr": "0x142977889",
            "name": "loc_142977889"
          }
        ]
      },
      {
        "addr": "142977838",
        "instruction": "jmp short loc_142977889",
        "label": "loc_142977838",
        "refs": [
          {
            "addr": "0x142977889",
            "name": "loc_142977889"
          }
        ]
      },
      {
        "addr": "14297783a",
        "instruction": "lea rdx, [rcx+rdi]; Src",
        "label": "loc_14297783A",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "14297783e",
        "instruction": "sub r8, rdx; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "142977841",
        "instruction": "call memmove",
        "refs": [
          {
            "addr": "0x1500cbe70",
            "name": "memmove"
          }
        ]
      },
      {
        "addr": "142977846",
        "instruction": "mov rbx, [r14]"
      },
      {
        "addr": "142977849",
        "instruction": "mov rcx, [r14+8]; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "14297784d",
        "instruction": "mov rax, rcx"
      },
      {
        "addr": "142977850",
        "instruction": "sub rax, rbx"
      },
      {
        "addr": "142977853",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "142977856",
        "instruction": "sub rdx, rdi"
      },
      {
        "addr": "142977859",
        "instruction": "cmp rdx, rax"
      },
      {
        "addr": "14297785c",
        "instruction": "jnb short loc_142977867",
        "refs": [
          {
            "addr": "0x142977867",
            "name": "loc_142977867"
          }
        ]
      },
      {
        "addr": "14297785e",
        "instruction": "add rbx, rdx"
      },
      {
        "addr": "142977861",
        "instruction": "mov [r14+8], rbx",
        "label": "loc_142977861"
      },
      {
        "addr": "142977865",
        "instruction": "jmp short loc_142977885",
        "refs": [
          {
            "addr": "0x142977885",
            "name": "loc_142977885"
          }
        ]
      },
      {
        "addr": "142977867",
        "instruction": "cmp rax, rdi",
        "label": "loc_142977867"
      },
      {
        "addr": "14297786a",
        "instruction": "jnb short loc_142977885",
        "refs": [
          {
            "addr": "0x142977885",
            "name": "loc_142977885"
          }
        ]
      },
      {
        "addr": "14297786c",
        "instruction": "mov rax, [r14+10h]"
      },
      {
        "addr": "142977870",
        "instruction": "sub rax, rbx"
      },
      {
        "addr": "142977873",
        "instruction": "cmp rdx, rax"
      },
      {
        "addr": "142977876",
        "instruction": "jbe short loc_1429778CC",
        "refs": [
          {
            "addr": "0x1429778cc",
            "name": "loc_1429778CC"
          }
        ]
      },
      {
        "addr": "142977878",
        "instruction": "lea r8, [rbp+40h+var_41]",
        "label": "loc_142977878"
      },
      {
        "addr": "14297787c",
        "instruction": "mov rcx, r14"
      },
      {
        "addr": "14297787f",
        "instruction": "call sub_140BA0200",
        "refs": [
          {
            "addr": "0x140ba0200",
            "name": "sub_140BA0200"
          }
        ]
      },
      {
        "addr": "142977884",
        "instruction": "nop"
      },
      {
        "addr": "142977885",
        "instruction": "mov r14, [rbp+40h+var_60]",
        "label": "loc_142977885"
      },
      {
        "addr": "142977889",
        "instruction": "mov rcx, r14; _Mtx_t",
        "label": "loc_142977889",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "14297788c",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977891",
        "instruction": "test r15, r15"
      },
      {
        "addr": "142977894",
        "instruction": "jz short loc_1429778A1",
        "refs": [
          {
            "addr": "0x1429778a1",
            "name": "loc_1429778A1"
          }
        ]
      },
      {
        "addr": "142977896",
        "instruction": "xor eax, eax"
      },
      {
        "addr": "142977898",
        "instruction": "test r12, r12"
      },
      {
        "addr": "14297789b",
        "instruction": "cmovz edi, eax"
      },
      {
        "addr": "14297789e",
        "instruction": "mov [r15], edi"
      },
      {
        "addr": "1429778a1",
        "instruction": "mov r12, [rbp+40h+var_50]",
        "label": "loc_1429778A1"
      },
      {
        "addr": "1429778a5",
        "instruction": "mov rdi, [rbp+40h+var_58]",
        "label": "loc_1429778A5"
      },
      {
        "addr": "1429778a9",
        "instruction": "mov rcx, rdi; _Mtx_t",
        "label": "loc_1429778A9",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429778ac",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "1429778b1",
        "instruction": "mov rcx, r12; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429778b4",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "1429778b9",
        "instruction": "mov eax, esi"
      },
      {
        "addr": "1429778bb",
        "instruction": "add rsp, 78h"
      },
      {
        "addr": "1429778bf",
        "instruction": "pop rbx"
      },
      {
        "addr": "1429778c0",
        "instruction": "pop rdi"
      },
      {
        "addr": "1429778c1",
        "instruction": "pop rsi"
      },
      {
        "addr": "1429778c2",
        "instruction": "pop r12"
      },
      {
        "addr": "1429778c4",
        "instruction": "pop r13"
      },
      {
        "addr": "1429778c6",
        "instruction": "pop r14"
      },
      {
        "addr": "1429778c8",
        "instruction": "pop r15"
      },
      {
        "addr": "1429778ca",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429778cb",
        "instruction": "retn"
      },
      {
        "addr": "1429778cc",
        "instruction": "mov r8, rdi",
        "label": "loc_1429778CC"
      },
      {
        "addr": "1429778cf",
        "instruction": "neg r8; Size",
        "comments": [
          "Size"
        ]
      },
      {
        "addr": "1429778d2",
        "instruction": "mov rbx, rcx"
      },
      {
        "addr": "1429778d5",
        "instruction": "sub rbx, rdi"
      },
      {
        "addr": "1429778d8",
        "instruction": "xor edx, edx; Val",
        "comments": [
          "Val"
        ]
      },
      {
        "addr": "1429778da",
        "instruction": "call memset",
        "refs": [
          {
            "addr": "0x1500cbf40",
            "name": "memset"
          }
        ]
      },
      {
        "addr": "1429778df",
        "instruction": "jmp short loc_142977861",
        "refs": [
          {
            "addr": "0x142977861",
            "name": "loc_142977861"
          }
        ]
      },
      {
        "addr": "1429778e1",
        "instruction": "mov ecx, 5; int",
        "label": "loc_1429778E1",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429778e6",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "1429778eb",
        "instruction": "mov dword ptr [r14+9Ch], 7FFFFFFEh",
        "label": "loc_1429778EB"
      },
      {
        "addr": "1429778f6",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429778fb",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142977900",
        "instruction": "nop"
      },
      {
        "addr": "142977901",
        "instruction": "mov [rbp+40h+var_50], r12",
        "label": "loc_142977901"
      },
      {
        "addr": "142977905",
        "instruction": "mov ecx, 5; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "14297790a",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "14297790f",
        "instruction": "nop"
      },
      {
        "addr": "142977910",
        "instruction": "mov [rbp+40h+var_50], r12",
        "label": "loc_142977910"
      },
      {
        "addr": "142977914",
        "instruction": "mov dword ptr [r14+7Ch], 7FFFFFFEh"
      },
      {
        "addr": "14297791c",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142977921",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142977926",
        "instruction": "nop"
      },
      {
        "addr": "142977927",
        "instruction": "mov ecx, 5; int",
        "label": "loc_142977927",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "14297792c",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142977931",
        "instruction": "nop"
      },
      {
        "addr": "142977932",
        "instruction": "mov dword ptr [r13+194h], 7FFFFFFEh",
        "label": "loc_142977932"
      },
      {
        "addr": "14297793d",
        "instruction": "mov ecx, 6; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "142977942",
        "instruction": "call ?_Throw_Cpp_error@std@@YAXH@Z; std::_Throw_Cpp_error(int)",
        "refs": [
          {
            "addr": "0x1500caa90",
            "name": "?_Throw_Cpp_error@std@@YAXH@Z"
          }
        ]
      },
      {
        "addr": "142977947",
        "instruction": "nop"
      },
      {
        "addr": "142977948",
        "instruction": "mov [rsp+0B0h+Reserved], 0; Reserved",
        "label": "loc_142977948",
        "comments": [
          "Reserved"
        ]
      },
      {
        "addr": "142977951",
        "instruction": "xor ecx, ecx; Expression",
        "comments": [
          "Expression"
        ]
      },
      {
        "addr": "142977953",
        "instruction": "xor edx, edx; FunctionName",
        "comments": [
          "FunctionName"
        ]
      },
      {
        "addr": "142977955",
        "instruction": "xor r8d, r8d; FileName",
        "comments": [
          "FileName"
        ]
      },
      {
        "addr": "142977958",
        "instruction": "xor r9d, r9d; LineNo",
        "comments": [
          "LineNo"
        ]
      },
      {
        "addr": "14297795b",
        "instruction": "call cs:_invoke_watson",
        "refs": [
          {
            "addr": "0x150cce8d0",
            "name": "_invoke_watson"
          }
        ]
      },
      {
        "addr": "142977970",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_142977970"
      },
      {
        "addr": "142977975",
        "instruction": "push rbp"
      },
      {
        "addr": "142977976",
        "instruction": "push r15"
      },
      {
        "addr": "142977978",
        "instruction": "push r14"
      },
      {
        "addr": "14297797a",
        "instruction": "push r13"
      },
      {
        "addr": "14297797c",
        "instruction": "push r12"
      },
      {
        "addr": "14297797e",
        "instruction": "push rsi"
      },
      {
        "addr": "14297797f",
        "instruction": "push rdi"
      },
      {
        "addr": "142977980",
        "instruction": "push rbx"
      },
      {
        "addr": "142977981",
        "instruction": "sub rsp, 28h"
      },
      {
        "addr": "142977985",
        "instruction": "lea rbp, [rdx+70h]"
      },
      {
        "addr": "142977989",
        "instruction": "mov rcx, [rbp+40h+var_60]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "14297798d",
        "instruction": "call _Mtx_unlock",
        "refs": [
          {
            "addr": "0x1500caaa0",
            "name": "_Mtx_unlock"
          }
        ]
      },
      {
        "addr": "142977992",
        "instruction": "nop"
      },
      {
        "addr": "142977993",
        "instruction": "add rsp, 28h"
      },
      {
        "addr": "142977997",
        "instruction": "pop rbx"
      },
      {
        "addr": "142977998",
        "instruction": "pop rdi"
      },
      {
        "addr": "142977999",
        "instruction": "pop rsi"
      },
      {
        "addr": "14297799a",
        "instruction": "pop r12"
      },
      {
        "addr": "14297799c",
        "instruction": "pop r13"
      },
      {
        "addr": "14297799e",
        "instruction": "pop r14"
      },
      {
        "addr": "1429779a0",
        "instruction": "pop r15"
      },
      {
        "addr": "1429779a2",
        "instruction": "pop rbp"
      },
      {
        "addr": "1429779a3",
        "instruction": "retn"
      },
      {
        "addr": "1429779b0",
        "instruction": "mov [rsp-8+arg_8], rdx",
        "label": "loc_1429779B0"
      },
      {
        "addr": "1429779b5",
        "instruction": "push rbp"
      },
      {
        "addr": "1429779b6",
        "instruction": "push r15"
      },
      {
        "addr": "1429779b8",
        "instruction": "push r14"
      },
      {
        "addr": "1429779ba",
        "instruction": "push r13"
      },
      {
        "addr": "1429779bc",
        "instruction": "push r12"
      },
      {
        "addr": "1429779be",
        "instruction": "push rsi"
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
        "name": "var_80",
        "offset": "0x30",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_70",
        "offset": "0x40",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x50",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_58",
        "offset": "0x58",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_50",
        "offset": "0x60",
        "size": "0x8",
        "type": "_Mtx_t"
      },
      {
        "name": "var_41",
        "offset": "0x6f",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_40",
        "offset": "0x70",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0xb8",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0xc8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "Size",
        "offset": "0xe0",
        "size": "0x8",
        "type": "size_t"
      },
      {
        "name": "arg_28",
        "offset": "0xe8",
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
        "type": "__int128 *"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "void *"
      },
      {
        "name": "Size",
        "type": "unsigned int"
      },
      {
        "name": "arg5",
        "type": "_DWORD *"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 281,
  "cursor": {
    "next": 240
  }
}
```
