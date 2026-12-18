# NetherNet assembly 0x142974550 offset 0

Windows Client 26.70.i64; AMD64; session ab1c78d6; 2026-12-18. Actual lines 240; declared 240.

```json
{
  "addr": "0x142974550",
  "asm": {
    "name": "sub_142974550",
    "start_ea": "0x142974550",
    "segment": ".text",
    "lines": [
      {
        "addr": "142974550",
        "instruction": "push rbp",
        "label": "sub_142974550"
      },
      {
        "addr": "142974551",
        "instruction": "push r15"
      },
      {
        "addr": "142974553",
        "instruction": "push r14"
      },
      {
        "addr": "142974555",
        "instruction": "push r13"
      },
      {
        "addr": "142974557",
        "instruction": "push r12"
      },
      {
        "addr": "142974559",
        "instruction": "push rsi"
      },
      {
        "addr": "14297455a",
        "instruction": "push rdi"
      },
      {
        "addr": "14297455b",
        "instruction": "push rbx"
      },
      {
        "addr": "14297455c",
        "instruction": "sub rsp, 3E8h"
      },
      {
        "addr": "142974563",
        "instruction": "lea rbp, [rsp+80h]"
      },
      {
        "addr": "14297456b",
        "instruction": "movaps [rbp+3A0h+var_50], xmm6"
      },
      {
        "addr": "142974572",
        "instruction": "mov [rbp+3A0h+var_58], 0FFFFFFFFFFFFFFFEh"
      },
      {
        "addr": "14297457d",
        "instruction": "mov [rbp+3A0h+var_68], r9"
      },
      {
        "addr": "142974584",
        "instruction": "mov rsi, r8"
      },
      {
        "addr": "142974587",
        "instruction": "mov [rbp+3A0h+var_88], rdx"
      },
      {
        "addr": "14297458e",
        "instruction": "lea rax, off_150270BF0",
        "refs": [
          {
            "addr": "0x150270bf0",
            "name": "off_150270BF0"
          }
        ]
      },
      {
        "addr": "142974595",
        "instruction": "mov [rbp+3A0h+var_78], rcx"
      },
      {
        "addr": "14297459c",
        "instruction": "mov [rcx], rax"
      },
      {
        "addr": "14297459f",
        "instruction": "mov rcx, cs:off_1538E3BF8",
        "refs": [
          {
            "addr": "0x1538e3bf8",
            "name": "off_1538E3BF8"
          }
        ]
      },
      {
        "addr": "1429745a6",
        "instruction": "mov rax, [rcx]"
      },
      {
        "addr": "1429745a9",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "1429745ad",
        "instruction": "mov edx, 18h",
        "label": "loc_1429745AD"
      },
      {
        "addr": "1429745b2",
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
        "addr": "1429745b8",
        "instruction": "nop"
      },
      {
        "addr": "1429745b9",
        "instruction": "mov rdi, rax"
      },
      {
        "addr": "1429745bc",
        "instruction": "test rax, rax"
      },
      {
        "addr": "1429745bf",
        "instruction": "jz loc_142975D95",
        "refs": [
          {
            "addr": "0x142975d95",
            "name": "loc_142975D95"
          }
        ]
      },
      {
        "addr": "1429745c5",
        "instruction": "mov rax, 100000001h",
        "label": "loc_1429745C5"
      },
      {
        "addr": "1429745cf",
        "instruction": "mov [rdi+8], rax"
      },
      {
        "addr": "1429745d3",
        "instruction": "lea rax, off_150270C00",
        "refs": [
          {
            "addr": "0x150270c00",
            "name": "off_150270C00"
          }
        ]
      },
      {
        "addr": "1429745da",
        "instruction": "mov [rdi], rax"
      },
      {
        "addr": "1429745dd",
        "instruction": "mov rax, rdi"
      },
      {
        "addr": "1429745e0",
        "instruction": "add rax, 10h"
      },
      {
        "addr": "1429745e4",
        "instruction": "mov byte ptr [rdi+10h], 1"
      },
      {
        "addr": "1429745e8",
        "instruction": "mov rcx, [rbp+3A0h+var_78]"
      },
      {
        "addr": "1429745ef",
        "instruction": "mov [rcx+8], rax"
      },
      {
        "addr": "1429745f3",
        "instruction": "mov [rcx+10h], rdi"
      },
      {
        "addr": "1429745f7",
        "instruction": "lea rax, off_1503B4750",
        "refs": [
          {
            "addr": "0x1503b4750",
            "name": "off_1503B4750"
          }
        ]
      },
      {
        "addr": "1429745fe",
        "instruction": "mov [rcx], rax"
      },
      {
        "addr": "142974601",
        "instruction": "xorps xmm6, xmm6"
      },
      {
        "addr": "142974604",
        "instruction": "movups xmmword ptr [rcx+18h], xmm6"
      },
      {
        "addr": "142974608",
        "instruction": "mov rax, [rbp+3A0h+var_88]"
      },
      {
        "addr": "14297460f",
        "instruction": "mov rax, [rax+20h]"
      },
      {
        "addr": "142974613",
        "instruction": "test rax, rax"
      },
      {
        "addr": "142974616",
        "instruction": "jz short loc_14297461C",
        "refs": [
          {
            "addr": "0x14297461c",
            "name": "loc_14297461C"
          }
        ]
      },
      {
        "addr": "142974618",
        "instruction": "lock inc dword ptr [rax+8]"
      },
      {
        "addr": "14297461c",
        "instruction": "mov rcx, [rbp+3A0h+var_88]",
        "label": "loc_14297461C"
      },
      {
        "addr": "142974623",
        "instruction": "mov rax, [rcx+18h]"
      },
      {
        "addr": "142974627",
        "instruction": "mov rdi, [rbp+3A0h+var_78]"
      },
      {
        "addr": "14297462e",
        "instruction": "mov [rdi+18h], rax"
      },
      {
        "addr": "142974632",
        "instruction": "mov rax, [rcx+20h]"
      },
      {
        "addr": "142974636",
        "instruction": "mov [rdi+20h], rax"
      },
      {
        "addr": "14297463a",
        "instruction": "mov rax, [rcx+28h]"
      },
      {
        "addr": "14297463e",
        "instruction": "mov [rdi+28h], rax"
      },
      {
        "addr": "142974642",
        "instruction": "lea rax, off_1503B2FF0",
        "refs": [
          {
            "addr": "0x1503b2ff0",
            "name": "off_1503B2FF0"
          }
        ]
      },
      {
        "addr": "142974649",
        "instruction": "mov [rdi], rax"
      },
      {
        "addr": "14297464c",
        "instruction": "lea rax, off_1503B3040",
        "refs": [
          {
            "addr": "0x1503b3040",
            "name": "off_1503B3040"
          }
        ]
      },
      {
        "addr": "142974653",
        "instruction": "mov [rdi+30h], rax"
      },
      {
        "addr": "142974657",
        "instruction": "lea rax, off_1503B30F0",
        "refs": [
          {
            "addr": "0x1503b30f0",
            "name": "off_1503B30F0"
          }
        ]
      },
      {
        "addr": "14297465e",
        "instruction": "mov [rdi+38h], rax"
      },
      {
        "addr": "142974662",
        "instruction": "lea rax, off_1503B3100",
        "refs": [
          {
            "addr": "0x1503b3100",
            "name": "off_1503B3100"
          }
        ]
      },
      {
        "addr": "142974669",
        "instruction": "mov [rdi+40h], rax"
      },
      {
        "addr": "14297466d",
        "instruction": "mov dword ptr [rdi+48h], 1"
      },
      {
        "addr": "142974674",
        "instruction": "mov qword ptr [rdi+50h], 0"
      },
      {
        "addr": "14297467c",
        "instruction": "movups xmm0, xmmword ptr [rsi]"
      },
      {
        "addr": "14297467f",
        "instruction": "movups xmmword ptr [rdi+58h], xmm0"
      },
      {
        "addr": "142974683",
        "instruction": "mov rax, [rsi+10h]"
      },
      {
        "addr": "142974687",
        "instruction": "mov [rdi+68h], rax"
      },
      {
        "addr": "14297468b",
        "instruction": "lea rcx, [rdi+80h]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "142974692",
        "instruction": "movups xmmword ptr [rdi+88h], xmm6"
      },
      {
        "addr": "142974699",
        "instruction": "movups xmmword ptr [rdi+98h], xmm6"
      },
      {
        "addr": "1429746a0",
        "instruction": "movups xmmword ptr [rdi+0A8h], xmm6"
      },
      {
        "addr": "1429746a7",
        "instruction": "movups xmmword ptr [rdi+0B8h], xmm6"
      },
      {
        "addr": "1429746ae",
        "instruction": "mov qword ptr [rdi+0C8h], 0"
      },
      {
        "addr": "1429746b9",
        "instruction": "movups xmmword ptr [rdi+70h], xmm6"
      },
      {
        "addr": "1429746bd",
        "instruction": "mov dword ptr [rdi+80h], 0"
      },
      {
        "addr": "1429746c7",
        "instruction": "mov edx, 2; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "1429746cc",
        "instruction": "call _Mtx_init_in_situ",
        "refs": [
          {
            "addr": "0x1500ca900",
            "name": "_Mtx_init_in_situ"
          }
        ]
      },
      {
        "addr": "1429746d1",
        "instruction": "lea rcx, [rdi+0D0h]; _Mtx_t",
        "comments": [
          "_Mtx_t"
        ]
      },
      {
        "addr": "1429746d8",
        "instruction": "mov dword ptr [rdi+0D0h], 0"
      },
      {
        "addr": "1429746e2",
        "instruction": "movups xmmword ptr [rdi+0D8h], xmm6"
      },
      {
        "addr": "1429746e9",
        "instruction": "movups xmmword ptr [rdi+0E8h], xmm6"
      },
      {
        "addr": "1429746f0",
        "instruction": "movups xmmword ptr [rdi+0F8h], xmm6"
      },
      {
        "addr": "1429746f7",
        "instruction": "movups xmmword ptr [rdi+108h], xmm6"
      },
      {
        "addr": "1429746fe",
        "instruction": "mov qword ptr [rdi+118h], 0"
      },
      {
        "addr": "142974709",
        "instruction": "mov edx, 2; int",
        "comments": [
          "int"
        ]
      },
      {
        "addr": "14297470e",
        "instruction": "call _Mtx_init_in_situ",
        "refs": [
          {
            "addr": "0x1500ca900",
            "name": "_Mtx_init_in_situ"
          }
        ]
      },
      {
        "addr": "142974713",
        "instruction": "lea rcx, [rdi+120h]"
      },
      {
        "addr": "14297471a",
        "instruction": "mov [rbp+3A0h+var_218], rcx"
      },
      {
        "addr": "142974721",
        "instruction": "call sub_140078C70",
        "refs": [
          {
            "addr": "0x140078c70",
            "name": "sub_140078C70"
          }
        ]
      },
      {
        "addr": "142974726",
        "instruction": "nop"
      },
      {
        "addr": "142974727",
        "instruction": "mov rdx, [rbp+3A0h+var_78]"
      },
      {
        "addr": "14297472e",
        "instruction": "mov byte ptr [rdx+2C0h], 0"
      },
      {
        "addr": "142974735",
        "instruction": "mov rcx, [rbp+3A0h+var_68]"
      },
      {
        "addr": "14297473c",
        "instruction": "movzx eax, byte ptr [rcx+0C71h]"
      },
      {
        "addr": "142974743",
        "instruction": "mov [rdx+2C1h], al"
      },
      {
        "addr": "142974749",
        "instruction": "movups xmm0, xmmword ptr [rcx+0C78h]"
      },
      {
        "addr": "142974750",
        "instruction": "movups xmm1, xmmword ptr [rcx+0C88h]"
      },
      {
        "addr": "142974757",
        "instruction": "movups xmm2, xmmword ptr [rcx+0C98h]"
      },
      {
        "addr": "14297475e",
        "instruction": "movups xmm3, xmmword ptr [rcx+0CA8h]"
      },
      {
        "addr": "142974765",
        "instruction": "movups xmmword ptr [rdx+2C8h], xmm0"
      },
      {
        "addr": "14297476c",
        "instruction": "movups xmmword ptr [rdx+2D8h], xmm1"
      },
      {
        "addr": "142974773",
        "instruction": "movups xmmword ptr [rdx+2E8h], xmm2"
      },
      {
        "addr": "14297477a",
        "instruction": "movups xmmword ptr [rdx+2F8h], xmm3"
      },
      {
        "addr": "142974781",
        "instruction": "lea rcx, [rdx+338h]"
      },
      {
        "addr": "142974788",
        "instruction": "xorps xmm0, xmm0"
      },
      {
        "addr": "14297478b",
        "instruction": "movups xmmword ptr [rdx+308h], xmm0"
      },
      {
        "addr": "142974792",
        "instruction": "movups xmmword ptr [rdx+318h], xmm0"
      },
      {
        "addr": "142974799",
        "instruction": "movups xmmword ptr [rdx+328h], xmm0"
      },
      {
        "addr": "1429747a0",
        "instruction": "call sub_14007BD50",
        "refs": [
          {
            "addr": "0x14007bd50",
            "name": "sub_14007BD50"
          }
        ]
      },
      {
        "addr": "1429747a5",
        "instruction": "nop"
      },
      {
        "addr": "1429747a6",
        "instruction": "mov rax, [rbp+3A0h+var_68]"
      },
      {
        "addr": "1429747ad",
        "instruction": "mov eax, [rax+0C68h]"
      },
      {
        "addr": "1429747b3",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "1429747b5",
        "instruction": "test eax, eax"
      },
      {
        "addr": "1429747b7",
        "instruction": "cmovg ecx, eax"
      },
      {
        "addr": "1429747ba",
        "instruction": "mov rax, [rbp+3A0h+var_78]"
      },
      {
        "addr": "1429747c1",
        "instruction": "mov [rax+340h], rcx"
      },
      {
        "addr": "1429747c8",
        "instruction": "lea rcx, [rbp+3A0h+var_3D8]"
      },
      {
        "addr": "1429747cc",
        "instruction": "call sub_140078C70",
        "refs": [
          {
            "addr": "0x140078c70",
            "name": "sub_140078C70"
          }
        ]
      },
      {
        "addr": "1429747d1",
        "instruction": "nop"
      },
      {
        "addr": "1429747d2",
        "instruction": "mov r14, [rbp+3A0h+var_68]",
        "label": "loc_1429747D2"
      },
      {
        "addr": "1429747d9",
        "instruction": "cmp byte ptr [r14+0C70h], 1"
      },
      {
        "addr": "1429747e1",
        "instruction": "jnz short loc_1429747EA",
        "refs": [
          {
            "addr": "0x1429747ea",
            "name": "loc_1429747EA"
          }
        ]
      },
      {
        "addr": "1429747e3",
        "instruction": "or [rbp+3A0h+var_266], 2"
      },
      {
        "addr": "1429747ea",
        "instruction": "mov [rbp+3A0h+var_3B8], 1",
        "label": "loc_1429747EA"
      },
      {
        "addr": "1429747f1",
        "instruction": "mov [rbp+3A0h+var_380], 1"
      },
      {
        "addr": "1429747f8",
        "instruction": "movzx eax, word ptr [r14+0C6Ch]"
      },
      {
        "addr": "142974800",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142974802",
        "instruction": "jz short loc_142974825",
        "refs": [
          {
            "addr": "0x142974825",
            "name": "loc_142974825"
          }
        ]
      },
      {
        "addr": "142974804",
        "instruction": "mov [rbp+3A0h+var_270], eax"
      },
      {
        "addr": "14297480a",
        "instruction": "movzx eax, word ptr [r14+0C6Eh]"
      },
      {
        "addr": "142974812",
        "instruction": "xor ecx, ecx"
      },
      {
        "addr": "142974814",
        "instruction": "cmp ax, 1"
      },
      {
        "addr": "142974818",
        "instruction": "sbb ecx, ecx"
      },
      {
        "addr": "14297481a",
        "instruction": "or ecx, eax"
      },
      {
        "addr": "14297481c",
        "instruction": "movzx eax, cx"
      },
      {
        "addr": "14297481f",
        "instruction": "mov [rbp+3A0h+var_26C], eax"
      },
      {
        "addr": "142974825",
        "instruction": "mov rdi, [rbp+3A0h+var_250]",
        "label": "loc_142974825"
      },
      {
        "addr": "14297482c",
        "instruction": "mov rbx, [rbp+3A0h+var_248]"
      },
      {
        "addr": "142974833",
        "instruction": "cmp rdi, rbx"
      },
      {
        "addr": "142974836",
        "instruction": "jnz short loc_142974849",
        "refs": [
          {
            "addr": "0x142974849",
            "name": "loc_142974849"
          }
        ]
      },
      {
        "addr": "142974838",
        "instruction": "jmp short loc_14297488D",
        "refs": [
          {
            "addr": "0x14297488d",
            "name": "loc_14297488D"
          }
        ]
      },
      {
        "addr": "142974840",
        "instruction": "add rdi, 10h",
        "label": "loc_142974840"
      },
      {
        "addr": "142974844",
        "instruction": "cmp rdi, rbx"
      },
      {
        "addr": "142974847",
        "instruction": "jz short loc_14297487F",
        "refs": [
          {
            "addr": "0x14297487f",
            "name": "loc_14297487F"
          }
        ]
      },
      {
        "addr": "142974849",
        "instruction": "mov rsi, [rdi+8]",
        "label": "loc_142974849"
      },
      {
        "addr": "14297484d",
        "instruction": "test rsi, rsi"
      },
      {
        "addr": "142974850",
        "instruction": "jz short loc_142974840",
        "refs": [
          {
            "addr": "0x142974840",
            "name": "loc_142974840"
          }
        ]
      },
      {
        "addr": "142974852",
        "instruction": "lock dec dword ptr [rsi+8]"
      },
      {
        "addr": "142974856",
        "instruction": "jnz short loc_142974840",
        "refs": [
          {
            "addr": "0x142974840",
            "name": "loc_142974840"
          }
        ]
      },
      {
        "addr": "142974858",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "14297485b",
        "instruction": "mov rax, [rax]"
      },
      {
        "addr": "14297485e",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142974861",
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
        "addr": "142974867",
        "instruction": "lock dec dword ptr [rsi+0Ch]"
      },
      {
        "addr": "14297486b",
        "instruction": "jnz short loc_142974840",
        "refs": [
          {
            "addr": "0x142974840",
            "name": "loc_142974840"
          }
        ]
      },
      {
        "addr": "14297486d",
        "instruction": "mov rax, [rsi]"
      },
      {
        "addr": "142974870",
        "instruction": "mov rax, [rax+8]"
      },
      {
        "addr": "142974874",
        "instruction": "mov rcx, rsi"
      },
      {
        "addr": "142974877",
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
        "addr": "14297487d",
        "instruction": "jmp short loc_142974840",
        "refs": [
          {
            "addr": "0x142974840",
            "name": "loc_142974840"
          }
        ]
      },
      {
        "addr": "14297487f",
        "instruction": "mov rax, [rbp+3A0h+var_250]",
        "label": "loc_14297487F"
      },
      {
        "addr": "142974886",
        "instruction": "mov [rbp+3A0h+var_248], rax"
      },
      {
        "addr": "14297488d",
        "instruction": "mov eax, [r14+0C08h]",
        "label": "loc_14297488D"
      },
      {
        "addr": "142974894",
        "instruction": "test eax, eax"
      },
      {
        "addr": "142974896",
        "instruction": "jle loc_142974C5B",
        "refs": [
          {
            "addr": "0x142974c5b",
            "name": "loc_142974C5B"
          }
        ]
      },
      {
        "addr": "14297489c",
        "instruction": "mov rcx, [rbp+3A0h+var_68]"
      },
      {
        "addr": "1429748a3",
        "instruction": "lea r12, [rcx+608h]"
      },
      {
        "addr": "1429748aa",
        "instruction": "lea r14, [rbp+3A0h+var_B0]"
      },
      {
        "addr": "1429748b1",
        "instruction": "xor r15d, r15d"
      },
      {
        "addr": "1429748b4",
        "instruction": "lea rbx, off_1502747D8",
        "refs": [
          {
            "addr": "0x1502747d8",
            "name": "off_1502747D8"
          }
        ]
      },
      {
        "addr": "1429748bb",
        "instruction": "xorps xmm6, xmm6"
      },
      {
        "addr": "1429748be",
        "instruction": "lea r13, [rbp+3A0h+var_210]"
      },
      {
        "addr": "1429748c5",
        "instruction": "jmp short loc_1429748F2",
        "refs": [
          {
            "addr": "0x1429748f2",
            "name": "loc_1429748F2"
          }
        ]
      },
      {
        "addr": "1429748c7",
        "instruction": "add rax, 28h ; '('",
        "label": "loc_1429748C7"
      },
      {
        "addr": "1429748cb",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429748ce",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1429748d1",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429748D1",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429748d6",
        "instruction": "mov rax, [rbp+3A0h+var_68]",
        "label": "loc_1429748D6"
      },
      {
        "addr": "1429748dd",
        "instruction": "mov eax, [rax+0C08h]"
      },
      {
        "addr": "1429748e3",
        "instruction": "inc r15",
        "label": "loc_1429748E3"
      },
      {
        "addr": "1429748e6",
        "instruction": "movsxd rcx, eax"
      },
      {
        "addr": "1429748e9",
        "instruction": "cmp r15, rcx"
      },
      {
        "addr": "1429748ec",
        "instruction": "jge loc_142974C5B",
        "refs": [
          {
            "addr": "0x142974c5b",
            "name": "loc_142974C5B"
          }
        ]
      },
      {
        "addr": "1429748f2",
        "instruction": "lea rdi, [r15+r15*2]",
        "label": "loc_1429748F2"
      },
      {
        "addr": "1429748f6",
        "instruction": "shl rdi, 5"
      },
      {
        "addr": "1429748fa",
        "instruction": "movzx ecx, word ptr [r12+rdi+2Ah]"
      },
      {
        "addr": "142974900",
        "instruction": "cmp cx, [r12+rdi+28h]"
      },
      {
        "addr": "142974906",
        "instruction": "jb short loc_1429748E3",
        "refs": [
          {
            "addr": "0x1429748e3",
            "name": "loc_1429748E3"
          }
        ]
      },
      {
        "addr": "142974908",
        "instruction": "add rdi, r12"
      },
      {
        "addr": "14297490b",
        "instruction": "mov [rbp+3A0h+var_B8], rbx"
      },
      {
        "addr": "142974912",
        "instruction": "movups xmmword ptr [r14], xmm6"
      },
      {
        "addr": "142974916",
        "instruction": "mov dword ptr [r14+10h], 0"
      },
      {
        "addr": "14297491e",
        "instruction": "mov rcx, rdi; Src",
        "label": "loc_14297491E",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "142974921",
        "instruction": "mov rdx, r13; void *",
        "comments": [
          "void *"
        ]
      },
      {
        "addr": "142974924",
        "instruction": "lea r8, a0000_4; \"0.0.0.0\"",
        "refs": [
          {
            "addr": "0x150b42796",
            "name": "a0000_4",
            "string": "0.0.0.0"
          }
        ]
      },
      {
        "addr": "14297492b",
        "instruction": "call sub_140A9CD10",
        "refs": [
          {
            "addr": "0x140a9cd10",
            "name": "sub_140A9CD10"
          }
        ]
      },
      {
        "addr": "142974930",
        "instruction": "nop"
      },
      {
        "addr": "142974931",
        "instruction": "cmp [rbp+3A0h+var_1F8], 10h"
      },
      {
        "addr": "142974939",
        "instruction": "mov rax, r13"
      },
      {
        "addr": "14297493c",
        "instruction": "jb short loc_142974945",
        "refs": [
          {
            "addr": "0x142974945",
            "name": "loc_142974945"
          }
        ]
      },
      {
        "addr": "14297493e",
        "instruction": "mov rax, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142974945",
        "instruction": "mov rcx, [rbp+3A0h+var_200]",
        "label": "loc_142974945"
      },
      {
        "addr": "14297494c",
        "instruction": "mov qword ptr [rbp+3A0h+var_140], rax"
      },
      {
        "addr": "142974953",
        "instruction": "mov qword ptr [rbp+3A0h+var_140+8], rcx"
      },
      {
        "addr": "14297495a",
        "instruction": "lea rcx, [rbp+3A0h+var_140]",
        "label": "loc_14297495A"
      },
      {
        "addr": "142974961",
        "instruction": "lea rdx, [rbp+3A0h+var_B8]"
      },
      {
        "addr": "142974968",
        "instruction": "call sub_140073D00",
        "refs": [
          {
            "addr": "0x140073d00",
            "name": "sub_140073D00"
          }
        ]
      },
      {
        "addr": "14297496d",
        "instruction": "nop"
      },
      {
        "addr": "14297496e",
        "instruction": "test al, al"
      },
      {
        "addr": "142974970",
        "instruction": "jz loc_142974BB0",
        "refs": [
          {
            "addr": "0x142974bb0",
            "name": "loc_142974BB0"
          }
        ]
      },
      {
        "addr": "142974976",
        "instruction": "lea rcx, [rbp+3A0h+var_B8]"
      },
      {
        "addr": "14297497d",
        "instruction": "call sub_140073220",
        "refs": [
          {
            "addr": "0x140073220",
            "name": "sub_140073220"
          }
        ]
      },
      {
        "addr": "142974982",
        "instruction": "nop"
      },
      {
        "addr": "142974983",
        "instruction": "mov esi, eax"
      },
      {
        "addr": "142974985",
        "instruction": "mov rax, [rbp+3A0h+var_1F8]"
      },
      {
        "addr": "14297498c",
        "instruction": "cmp rax, 10h"
      },
      {
        "addr": "142974990",
        "instruction": "jb short loc_1429749CA",
        "refs": [
          {
            "addr": "0x1429749ca",
            "name": "loc_1429749CA"
          }
        ]
      },
      {
        "addr": "142974992",
        "instruction": "mov rcx, qword ptr [rbp+3A0h+var_210]"
      },
      {
        "addr": "142974999",
        "instruction": "lea rdx, [rax+1]"
      },
      {
        "addr": "14297499d",
        "instruction": "cmp rdx, 1000h"
      },
      {
        "addr": "1429749a4",
        "instruction": "jb short loc_1429749C5",
        "refs": [
          {
            "addr": "0x1429749c5",
            "name": "loc_1429749C5"
          }
        ]
      },
      {
        "addr": "1429749a6",
        "instruction": "mov r8, [rcx-8]"
      },
      {
        "addr": "1429749aa",
        "instruction": "add rcx, 0FFFFFFFFFFFFFFF8h"
      },
      {
        "addr": "1429749ae",
        "instruction": "sub rcx, r8"
      },
      {
        "addr": "1429749b1",
        "instruction": "cmp rcx, 20h ; ' '"
      },
      {
        "addr": "1429749b5",
        "instruction": "jnb loc_142975E2A",
        "refs": [
          {
            "addr": "0x142975e2a",
            "name": "loc_142975E2A"
          }
        ]
      },
      {
        "addr": "1429749bb",
        "instruction": "add rax, 28h ; '('"
      },
      {
        "addr": "1429749bf",
        "instruction": "mov rdx, rax"
      },
      {
        "addr": "1429749c2",
        "instruction": "mov rcx, r8"
      },
      {
        "addr": "1429749c5",
        "instruction": "call sub_1500BAE10",
        "label": "loc_1429749C5",
        "refs": [
          {
            "addr": "0x1500bae10",
            "name": "sub_1500BAE10"
          }
        ]
      },
      {
        "addr": "1429749ca",
        "instruction": "test sil, sil",
        "label": "loc_1429749CA"
      },
      {
        "addr": "1429749cd",
        "instruction": "jnz loc_1429748D6",
        "refs": [
          {
            "addr": "0x1429748d6",
            "name": "loc_1429748D6"
          }
        ]
      },
      {
        "addr": "1429749d3",
        "instruction": "mov [rbp+3A0h+var_100], rbx"
      },
      {
        "addr": "1429749da",
        "instruction": "lea rax, [rbp+3A0h+var_F8]"
      },
      {
        "addr": "1429749e1",
        "instruction": "movups xmmword ptr [rax], xmm6"
      },
      {
        "addr": "1429749e4",
        "instruction": "mov dword ptr [rax+10h], 0"
      },
      {
        "addr": "1429749eb",
        "instruction": "lea rcx, [rdi+30h]; Src",
        "comments": [
          "Src"
        ]
      },
      {
        "addr": "1429749ef",
        "instruction": "mov rdx, r13; void *",
        "label": "loc_1429749EF",
        "comments": [
          "void *"
        ]
      }
    ],
    "stack_frame": [
      {
        "name": "Reserved",
        "offset": "0x78",
        "size": "0x8",
        "type": "uintptr_t"
      },
      {
        "name": "var_3F8",
        "offset": "0x80",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3F0",
        "offset": "0x88",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_3E8",
        "offset": "0x90",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3E0",
        "offset": "0x98",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D8",
        "offset": "0xa0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3D0",
        "offset": "0xa8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3C8",
        "offset": "0xb0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_3B8",
        "offset": "0xc0",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_380",
        "offset": "0xf8",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_270",
        "offset": "0x208",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_26C",
        "offset": "0x20c",
        "size": "0x4",
        "type": "_DWORD"
      },
      {
        "name": "var_266",
        "offset": "0x212",
        "size": "0x1",
        "type": "_BYTE"
      },
      {
        "name": "var_250",
        "offset": "0x228",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_248",
        "offset": "0x230",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_240",
        "offset": "0x238",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_238",
        "offset": "0x240",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_230",
        "offset": "0x248",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_228",
        "offset": "0x250",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_220",
        "offset": "0x258",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_218",
        "offset": "0x260",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_210",
        "offset": "0x268",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_200",
        "offset": "0x278",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1F8",
        "offset": "0x280",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1D8",
        "offset": "0x2a0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C8",
        "offset": "0x2b0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1C0",
        "offset": "0x2b8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1B8",
        "offset": "0x2c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A8",
        "offset": "0x2d0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_1A0",
        "offset": "0x2d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_140",
        "offset": "0x338",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_130",
        "offset": "0x348",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_120",
        "offset": "0x358",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_108",
        "offset": "0x370",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_100",
        "offset": "0x378",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_F8",
        "offset": "0x380",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_E8",
        "offset": "0x390",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_E0",
        "offset": "0x398",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_D0",
        "offset": "0x3a8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_B8",
        "offset": "0x3c0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_B0",
        "offset": "0x3c8",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "var_A0",
        "offset": "0x3d8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_98",
        "offset": "0x3e0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_90",
        "offset": "0x3e8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_88",
        "offset": "0x3f0",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_80",
        "offset": "0x3f8",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_78",
        "offset": "0x400",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_70",
        "offset": "0x408",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_68",
        "offset": "0x410",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_60",
        "offset": "0x418",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_58",
        "offset": "0x420",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "var_50",
        "offset": "0x428",
        "size": "0x10",
        "type": "_OWORD"
      },
      {
        "name": "__saved_registers",
        "offset": "0x478",
        "size": "0x8",
        "type": "_QWORD"
      },
      {
        "name": "__return_address",
        "offset": "0x480",
        "size": "0x8",
        "type": "_UNKNOWN *"
      },
      {
        "name": "arg_8",
        "offset": "0x490",
        "size": "0x8",
        "type": "_QWORD"
      }
    ],
    "return_type": "__int64",
    "arguments": [
      {
        "name": "arg0",
        "type": "_QWORD *"
      },
      {
        "name": "arg1",
        "type": "__int64"
      },
      {
        "name": "arg2",
        "type": "__int64"
      },
      {
        "name": "arg3",
        "type": "__int64"
      }
    ]
  },
  "instruction_count": 240,
  "total_instructions": 1944,
  "cursor": {
    "next": 240
  }
}
```
